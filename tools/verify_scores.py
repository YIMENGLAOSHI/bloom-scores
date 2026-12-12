# -*- coding: utf-8 -*-
"""Selftest: suites/{report.json + .mid} required; score PDF recommended (dian has none in source)."""
import os, json
root = os.path.join(os.path.dirname(__file__), "..", "suites")
n = 0; nopdf = []
for s in sorted(os.listdir(root)):
    d = os.path.join(root, s)
    if not os.path.isdir(d):
        continue
    fs = os.listdir(d)
    assert any(f.lower().endswith(".mid") for f in fs), "no midi: " + s
    assert "report.json" in fs, "no report: " + s
    json.load(open(os.path.join(d, "report.json"), encoding="utf-8"))
    if not any(f.lower().endswith(".pdf") for f in fs):
        nopdf.append(s)
    n += 1
print("selftest OK: %d suites; pdf-missing (known): %s" % (n, nopdf or "none"))
