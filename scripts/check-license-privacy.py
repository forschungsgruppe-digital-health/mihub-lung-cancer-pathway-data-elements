#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Prüft das Repository auf Lizenz- und Datenschutzprobleme (deterministischer Teil des Skills
`license-privacy-check`).

Geprüft werden alle von Git verwalteten Text-, YAML-, JSON- und Excel-Dateien (ohne `catalog/`, das
erzeugt wird, und ohne `CHANGELOG.md`):

  FEHLER   E-Mail-Adresse, die nicht auf der Positivliste steht (ALLOWED_EMAILS)
  FEHLER   `quote` in einer Quellenangabe, deren `source` nicht die eigene Erhebung ist
  FEHLER   MedDRA-Codings (System `meddra`), die das Repository nicht mehr führt
  FEHLER   Anzeigetext bei KDL, ICD-O-3 oder ICF (vorläufig entfernt, bis die Rechteinhaber geantwortet haben;
           NOTICE.md, Audit-Log §33)
  FEHLER   fehlender LOINC- oder SNOMED-GPS-Pflichtvermerk in `NOTICE.md` bzw. den Markdown-Sichten
  WARNUNG  Telefonnummern, Initialen-Muster („Kontakt AB“, Dateinamen mit `_ab.xlsx`)
  WARNUNG  lange Passagen in Anführungszeichen in Markdown (mögliches Zitat, von Hand prüfen)
  WARNUNG  Passagen in Anführungszeichen in YAML/JSON-Texten, z. B. Mapping-Notizen (mögliches
           Zitat; ausgenommen Anzeigetexte von Codings und `quote` der eigenen Erhebung)
  WARNUNG  SNOMED-CT-Anzeigetext mit deutschen Umlauten (das GPS deckt nur englische Bezeichnungen)
  WARNUNG  ATC-Anzeigetext, der nicht wie ein Name des WHO-Zentrums aussieht (Umlaute, deutsche Endungen)

Aufruf:
  python scripts/check-license-privacy.py            # Bericht, Exit-Code 1 bei Fehlern
  python scripts/check-license-privacy.py --strict   # Exit-Code 1 auch bei Warnungen
  python scripts/check-license-privacy.py --json bericht.json
  python scripts/check-license-privacy.py --write-baseline   # geprüfte Warnungen als bekannt speichern

Warnungen, die von Hand geprüft und als zulässig eingestuft sind (z. B. Formulartitel, eigene Sätze),
stehen in `.github/license-privacy-baseline.json` (Datei, Prüfung, Text). Sie werden nur gezählt,
nicht einzeln ausgegeben. Fehler können nicht in die Liste aufgenommen werden.

Nur Standardbibliothek + PyYAML (+ openpyxl für Excel, optional). Schreibt nichts ins Repository.
Regeln: CONTRIBUTING.md (Abschnitte „Allgemeine Regeln“, „Zitate und Fundstellen“), NOTICE.md.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SURVEY = "Expert:innen-Erhebung MiHUB"  # Schema 1.x (Entwürfe)
SURVEY_PREFIX = "mihub-erhebung-"      # Schema 2.0: ids der eigenen Erhebungen in registry/sources.yaml
# Anzeigetexte vorläufig nicht veröffentlichen (Klärung mit DVMD und BfArM offen, Audit-Log §33)
WITHHELD = {"kdl", "icd-o-3", "icf", "http://dvmd.de/fhir/codesystem/kdl", "http://terminology.hl7.org/codesystem/icd-o-3",
            "http://hl7.org/fhir/sid/icf"}


def own_survey(source) -> bool:
    return source == SURVEY or str(source or "").startswith(SURVEY_PREFIX)
ALLOWED_EMAILS = {
    "digital-health@tu-dresden.de",   # Team-Adresse (CITATION.cff)
    "marcel.susky@tu-dresden.de",     # Maintainer:in
    "noreply@anthropic.com",          # Commit-Trailer
}
ALLOWED_EMAIL_PATTERNS = [re.compile(r"^(vorname\.nachname|name|user|example)@", re.I),
                          re.compile(r"@example\.(org|com)$", re.I)]
SKIP_PREFIXES = ("catalog/", ".git/")
STRUCT_SKIP = ("schemas/",)  # Schema-Definitionen sind keine Daten
SKIP_FILES = {"CHANGELOG.md", "scripts/check-license-privacy.py", ".github/license-privacy-baseline.json"}
BASELINE = ROOT / ".github" / "license-privacy-baseline.json"
LOINC_NOTE = "This material contains content from LOINC"
GPS_NOTE = "SNOMED CT Global Patient Set"

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?:\+\d{2}[\s/-]?\(?\d{2,5}\)?[\s/-]?\d{3,}[\s/-]?\d{0,6})|(?i:\b(?:tel\.?|telefon|fax|mobil)\s*:?\s*0\d{2,5}[\s/-]?\d{3,8})")
INITIALS = re.compile(r"Kontakt [A-ZÄÖÜ]{2,3}\b|_[a-z]{2,3}\.(?:xlsx|docx|pdf)\b")
INITIALS_OK = {"Kontakt PS"}  # oBDS-Feld „Kontakt Psychoonkologie/Psychosozial“, keine Person
LONGQUOTE = re.compile(r"„([^“„]{80,}?)“|»([^«»]{80,}?)«")
MARKER = re.compile(r"Zitat entfernt|Wortlaut nicht wiedergegeben")
QUOTED = re.compile(
    r"(?:^|(?<=[\s(\[:;,–—=]))(?:'(?P<a>[^'\s][^'\n]{38,}?[^'\s])'|\"(?P<b>[^\"\s][^\"\n]{38,}?[^\"\s])\""
    r"|„(?P<c>[^“„\n]{40,}?)“|‘(?P<d>[^’\n]{40,}?)’|»(?P<e>[^«»\n]{40,}?)«)(?=$|[\s).,;:\]!?–—])")
# Namen statt Sätze: LOINC-Langnamen mit [Eigenschaft], SNOMED-FSN mit (Semantic Tag)
NAME_LIKE = re.compile(r"\[[^\]]+\]|\((?:[a-z]+(?:[ /][a-z]+)*)\)$")
NAME_KEYS = {"quote", "display", "source", "title", "section", "path", "resource", "label",
             "name", "profile_or_url"}
KEEP_QUOTE = re.compile(r"(?i)copyright|©|this material contains|this product includes|LOINC|SNOMED CT Global")


def tracked() -> list[str]:
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout
    return [f for f in out.splitlines() if not f.startswith(SKIP_PREFIXES) and f not in SKIP_FILES]


def email_ok(addr: str) -> bool:
    a = addr.lower()
    return a in ALLOWED_EMAILS or any(p.search(a) for p in ALLOWED_EMAIL_PATTERNS)


def walk_refs(obj, path=""):
    """Liefert (pfad, dict) für jedes Objekt mit `source` und `quote`."""
    if isinstance(obj, dict):
        if "quote" in obj and "source" in obj:
            yield path, obj
        for k, v in obj.items():
            yield from walk_refs(v, f"{path}.{k}" if path else str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk_refs(v, f"{path}[{i}]")


def walk_codings(obj):
    if isinstance(obj, dict):
        if "system" in obj and "code" in obj:
            yield obj
        for v in obj.values():
            yield from walk_codings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from walk_codings(v)


def norm(t: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", t.lower())).strip()


def strings(obj):
    if isinstance(obj, dict):
        for v in obj.values():
            yield from strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from strings(v)
    elif isinstance(obj, str):
        yield obj


def keyed_strings(obj, key=""):
    """Liefert (schlüssel, text) für jeden Text; `key` ist der letzte Schlüssel davor."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from keyed_strings(v, str(k))
    elif isinstance(obj, list):
        for v in obj:
            yield from keyed_strings(v, key)
    elif isinstance(obj, str):
        yield key, obj


def display_corpus(files: list[str]) -> set[str]:
    """Anzeigetexte aller Codings: in Anführungszeichen genannt sind sie Namen, keine Zitate."""
    out: set[str] = set()
    for f in files:
        if f.endswith((".yaml", ".yml", ".json")) and not f.startswith(STRUCT_SKIP):
            try:
                t = (ROOT / f).read_text(encoding="utf-8")
                d = json.loads(t) if f.endswith(".json") else yaml.safe_load(t)
            except Exception:
                continue
            out |= {norm(str(c.get("display"))) for c in walk_codings(d) if c.get("display")}
    return out


def quoted_passages(text: str):
    """Passagen in Anführungszeichen, die nach Satz und nicht nach Name aussehen."""
    for m in QUOTED.finditer(text):
        q = next(g for g in m.groups() if g).strip()
        if len(q.split()) < 6 or q.count("(") != q.count(")") or "://" in q or "`" in q or "mihub.lung." in q:
            continue
        if MARKER.search(q) or KEEP_QUOTE.search(q) or NAME_LIKE.search(q):
            continue
        yield q


def own_corpus(files: list[str]) -> str:
    """Eigene Texte und Anzeigetexte der Codings: ein Zitat daraus ist kein fremdes Zitat."""
    parts = []
    for f in files:
        if f.startswith("elements/") and f.endswith(".yaml") or f == "docs/reviews/2026-10-13-erhebungen.md":
            t = (ROOT / f).read_text(encoding="utf-8")
            parts += list(strings(yaml.safe_load(t))) if f.endswith(".yaml") else [t]
        elif f.endswith((".yaml", ".json")) and f.startswith("docs/"):
            try:
                t = (ROOT / f).read_text(encoding="utf-8")
                d = json.loads(t) if f.endswith(".json") else yaml.safe_load(t)
            except Exception:
                continue
            parts += [str(c.get("display")) for c in walk_codings(d) if c.get("display")]
    return " || ".join(norm(p) for p in parts)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--strict", action="store_true", help="Warnungen wie Fehler behandeln")
    ap.add_argument("--json", help="Bericht als JSON speichern")
    ap.add_argument("--write-baseline", action="store_true", help="aktuelle Warnungen als geprüft speichern")
    a = ap.parse_args()
    rows: list[dict] = []

    def add(level, f, line, check, text):
        rows.append({"level": level, "file": f, "line": line, "check": check, "text": text[:160]})

    files = tracked()
    corpus = own_corpus(files)
    displays = display_corpus(files)
    for f in files:
        p = ROOT / f
        if f.endswith(".xlsx"):
            try:
                import openpyxl
            except ImportError:
                continue
            wb = openpyxl.load_workbook(p, read_only=True)
            for ws in wb:
                for row in ws.iter_rows():
                    for c in row:
                        v = c.value
                        if isinstance(v, str):
                            for m in EMAIL.finditer(v):
                                if not email_ok(m.group(0)):
                                    add("FEHLER", f, f"{ws.title}!{c.coordinate}", "E-Mail", m.group(0))
                            if INITIALS.search(v):
                                add("WARNUNG", f, f"{ws.title}!{c.coordinate}", "Initialen", v)
            continue
        if not f.endswith((".md", ".yaml", ".yml", ".json", ".csv", ".txt", ".cff", ".py", ".toml")):
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, FileNotFoundError):
            continue
        for n, line in enumerate(text.splitlines(), 1):
            for m in EMAIL.finditer(line):
                if not email_ok(m.group(0)):
                    add("FEHLER", f, n, "E-Mail", m.group(0))
            if not f.endswith(".py"):
                for m in PHONE.finditer(line):
                    add("WARNUNG", f, n, "Telefonnummer", m.group(0))
                for m in INITIALS.finditer(line):
                    before = line[:m.start()]
                    if m.group(0) in INITIALS_OK or re.search(r"https?://\S*$", before):
                        continue
                    add("WARNUNG", f, n, "Initialen", m.group(0))
            if f.endswith(".md"):
                for m in LONGQUOTE.finditer(line):
                    q = next(g for g in m.groups() if g)
                    if (not MARKER.search(q) and not KEEP_QUOTE.search(q) and "mihub.lung." not in q
                            and "`" not in q and norm(q) not in corpus):
                        add("WARNUNG", f, n, "Zitat?", q)
        if f.endswith((".yaml", ".yml", ".json")) and not f.startswith(STRUCT_SKIP):
            try:
                doc = json.loads(text) if f.endswith(".json") else yaml.safe_load(text)
            except Exception:
                continue
            for path, r in walk_refs(doc):
                if not own_survey(r.get("source")) and r.get("quote"):
                    add("FEHLER", f, path, "Zitat aus fremder Quelle", str(r.get("quote")))
            seen = set()
            for k, v in ([] if f.startswith(".github/") else keyed_strings(doc)):
                if k in NAME_KEYS:
                    continue
                for q in quoted_passages(v):
                    if norm(q) not in displays and q not in seen:
                        seen.add(q)
                        add("WARNUNG", f, k, "Zitat? (Text in YAML/JSON)", q)
            for c in walk_codings(doc):
                sys_ = str(c.get("system", "")).lower()
                disp = str(c.get("display") or "")
                if "meddra" in sys_:
                    add("FEHLER", f, c.get("code"), "MedDRA", disp)
                elif sys_ in WITHHELD and disp:
                    add("FEHLER", f, c.get("code"), "Anzeigetext vorläufig gesperrt", disp)
                elif sys_ in ("snomed-ct", "http://snomed.info/sct") and re.search(r"[äöüÄÖÜß]", disp):
                    add("WARNUNG", f, c.get("code"), "SNOMED-Anzeigetext deutsch?", disp)
                elif sys_ in ("atc", "http://www.whocc.no/atc") and disp and (
                        re.search(r"[äöüÄÖÜß]", disp) or re.search(r"(?i)(laxanzien|gruppe|inhibitoren|antagonisten|\bund\b|opioide\b)", disp)):
                    add("WARNUNG", f, c.get("code"), "ATC-Name nicht WHO?", disp)

    notice = (ROOT / "NOTICE.md").read_text(encoding="utf-8") if (ROOT / "NOTICE.md").exists() else ""
    for note, label in ((LOINC_NOTE, "LOINC-Vermerk"), (GPS_NOTE, "SNOMED-GPS-Vermerk")):
        if note not in notice:
            add("FEHLER", "NOTICE.md", "-", label, "fehlt")
    for md in sorted((ROOT / "catalog").glob("*.md")):
        t = md.read_text(encoding="utf-8")
        if re.search(r"\b\d{3,6}-\d\b", t) and LOINC_NOTE not in t:
            add("FEHLER", str(md.relative_to(ROOT)), "-", "LOINC-Vermerk", "fehlt in einer Sicht mit LOINC-Codes")

    key = lambda r: f"{r['file']}|{r['check']}|{r['text']}"
    if a.write_baseline:
        keys = sorted({key(r) for r in rows if r["level"] == "WARNUNG"})
        BASELINE.write_text(json.dumps(keys, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{len(keys)} Warnungen als geprüft gespeichert: {BASELINE.relative_to(ROOT)}")
    known = set(json.loads(BASELINE.read_text(encoding="utf-8"))) if BASELINE.exists() else set()
    for r in rows:
        if r["level"] == "WARNUNG" and key(r) in known:
            r["level"] = "BEKANNT"
    counts: dict[str, int] = {}
    for r in rows:
        counts[r["level"]] = counts.get(r["level"], 0) + 1
        if r["level"] != "BEKANNT":
            print(f"{r['level']:<8} {r['check']:<26} {r['file']}:{r['line']}  {r['text']}")
    print("Zusammenfassung: " + (", ".join(f"{k}={v}" for k, v in sorted(counts.items())) or "keine Befunde"))
    if a.json:
        Path(a.json).write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    return 1 if counts.get("FEHLER") or (a.strict and counts.get("WARNUNG")) else 0


if __name__ == "__main__":
    sys.exit(main())
