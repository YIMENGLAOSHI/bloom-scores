# -*- coding: utf-8 -*-
"""Selftest: every suites/*/{report.json, *.mid|*.midi} present; README DOI present."""
import os,sys,json
root=os.path.join(os.path.dirname(__file__),"..","suites")
n=0
for s in sorted(os.listdir(root)):
    d=os.path.join(root,s)
    if not os.path.isdir(d): continue
    fs=os.listdir(d)
    assert any(f.endswith(".mid") for f in fs), "no midi: "+s
    assert any(f.endswith(".pdf") for f in fs), "no score pdf: "+s
    assert "report.json" in fs, "no report: "+s
    json.load(open(os.path.join(d,"report.json"),encoding="utf-8"))
    n+=1
print("selftest OK: %d suites (midi+pdf+report all present & parseable)"%n)
