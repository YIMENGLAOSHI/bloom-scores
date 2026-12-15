# -*- coding: utf-8 -*-
"""Selftest: 每个套件必须有 report.json + 恰好一个 .mid（MThd 头）；
总谱 PDF 为推荐项（`电` 在源里就没有），但同一套件内不允许逐字节相同的重复 PDF。"""
import hashlib
import json
import os

ROOT = os.path.join(os.path.dirname(__file__), "..", "suites")
REQUIRED_REPORT_KEYS = {"form_spec", "aesthetics", "defect_codes", "defects_final"}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


suites = 0
nopdf = []
dupes = []
for name in sorted(os.listdir(ROOT)):
    d = os.path.join(ROOT, name)
    if not os.path.isdir(d):
        continue
    suites += 1
    files = os.listdir(d)
    mids = sorted(f for f in files if f.lower().endswith(".mid"))
    assert len(mids) == 1, "%s: expected exactly 1 midi, got %s" % (name, mids)
    with open(os.path.join(d, mids[0]), "rb") as fh:
        assert fh.read(4) == b"MThd", "%s: bad MIDI header" % name
    assert "report.json" in files, "%s: no report.json" % name
    with open(os.path.join(d, "report.json"), encoding="utf-8") as fh:
        report = json.load(fh)
    missing = REQUIRED_REPORT_KEYS - set(report)
    assert not missing, "%s: report missing %s" % (name, sorted(missing))
    pdfs = sorted(f for f in files if f.lower().endswith(".pdf"))
    if not pdfs:
        nopdf.append(name)
    by_hash = {}
    for f in pdfs:
        by_hash.setdefault(sha256(os.path.join(d, f)), []).append(f)
    for group in by_hash.values():
        if len(group) > 1:
            dupes.append("%s: %s" % (name, group))

assert not dupes, "byte-identical PDFs: " + "; ".join(dupes)
print("selftest OK: %d suites; pdf-missing (known): %s" % (suites, nopdf or "none"))
