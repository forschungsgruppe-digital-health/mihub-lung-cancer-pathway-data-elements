#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Vergleicht `.zenodo.json` mit `CITATION.cff`.

Zenodo liest beim Release `.zenodo.json` und ignoriert dann `CITATION.cff`. Beide Dateien nennen Titel,
Autor:innen, Schlagwörter und die Lizenz; sie müssen gleich bleiben. Aufruf: `python scripts/check-zenodo-metadata.py`
(Exit-Code 1 bei Abweichung). Benötigt nur PyYAML.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    zen = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    cff = yaml.safe_load((ROOT / "CITATION.cff").read_text(encoding="utf-8"))
    errs: list[str] = []

    def same(what: str, a, b) -> None:
        if a != b:
            errs.append(f"{what}: .zenodo.json {a!r} / CITATION.cff {b!r}")

    same("Titel", zen.get("title"), cff.get("title"))
    same("Lizenz", str(zen.get("license", "")).lower(), str(cff.get("license", "")).lower())
    same("Schlagwörter", zen.get("keywords"), cff.get("keywords"))
    same("Autor:innen (Reihenfolge, Name, ORCID, Einrichtung)",
         [(c.get("name"), c.get("orcid"), c.get("affiliation")) for c in zen.get("creators", [])],
         [(f"{a.get('family-names')}, {a.get('given-names')}",
           str(a.get("orcid", "")).rsplit("/", 1)[-1] or None, a.get("affiliation"))
          for a in cff.get("authors", [])])
    for e in errs:
        print("FAIL ", e)
    if not errs:
        print("OK    .zenodo.json und CITATION.cff stimmen überein")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
