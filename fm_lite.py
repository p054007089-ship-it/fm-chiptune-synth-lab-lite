#!/usr/bin/env python3
"""FM / Chiptune Synth Patch Lab Lite (MIT) - 2-op patch validator & JSON inspector.

  fm_lite.py presets
  fm_lite.py validate PATCH.json

Reads and validates 2-operator "fmsynth-patch-1" JSON files (Python 3.9+ stdlib only).
4-op FM algorithms, 18 extra presets, and batch seamless WAV rendering are included in Pro.
"""

from __future__ import annotations

import argparse
import json
import os
import sys

FORMAT = "fmsynth-patch-1"
ALLOWED_ALGOS = ("2op_serial", "2op_parallel")
WAVES = ("sine", "triangle", "saw", "pulse", "noise")


def validate_patch(doc: dict):
    err = []
    if doc.get("format") != FORMAT:
        return ["unsupported format: %r" % (doc.get("format"),)]
    if doc.get("algo") not in ALLOWED_ALGOS:
        err.append("Lite supports 2-op algorithms only (%s)" % ", ".join(ALLOWED_ALGOS))
    ops = doc.get("ops", [])
    if len(ops) < 2:
        err.append("need at least 2 operators")
    for i, op in enumerate(ops[:2]):
        if op.get("wave") not in WAVES:
            err.append("op%d invalid wave: %r" % (i + 1, op.get("wave")))
        if float(op.get("ratio", 0)) <= 0:
            err.append("op%d ratio must be > 0" % (i + 1))
    return err


def cmd_presets(_a):
    pdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "presets")
    for f in sorted(os.listdir(pdir)):
        if f.endswith(".json"):
            with open(os.path.join(pdir, f), encoding="utf-8") as fh:
                d = json.load(fh)
            print("%-20s %-14s bpm=%s" % (d["id"], d["algo"], d["bpm"]))
    return 0


def cmd_validate(a):
    with open(a.patch, encoding="utf-8") as fh:
        doc = json.load(fh)
    errs = validate_patch(doc)
    for e in errs:
        print("ERROR " + e)
    print("%s: %d errors" % (doc.get("id", "patch"), len(errs)))
    return 1 if errs else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("presets").set_defaults(fn=cmd_presets)
    p = sub.add_parser("validate")
    p.add_argument("patch")
    p.set_defaults(fn=cmd_validate)
    a = ap.parse_args(argv)
    try:
        return a.fn(a)
    except (FileNotFoundError, json.JSONDecodeError, ValueError, KeyError) as exc:
        print("ERROR " + str(exc))
        return 2


if __name__ == "__main__":
    sys.exit(main())
