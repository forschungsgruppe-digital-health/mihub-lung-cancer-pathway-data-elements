#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Erzeugt die Excel-Mappe für die fachliche Abnahme der Datenelemente (Verfahren: docs/acceptance-procedure.md).

Liest `elements/`, `registry/`, `NOTICE.md` und die Einstellungen in `templates/acceptance/` (Stellen, Themen,
Texte, Fragen). Ändert keine Datenelemente und setzt keinen Status.

Aufruf:
  python scripts/build-acceptance-workbook.py                 # Vorlage mit allen Phasen -> templates/datenelement-abnahme.xlsx
  python scripts/build-acceptance-workbook.py --out derived/abnahme/gesamt.xlsx --copies --due 15.01.2027
                                                              # Runde: Gesamtdatei und je Stelle eine Kopie im selben Ordner
  python scripts/build-acceptance-workbook.py --phase initialentry --out derived/abnahme/probelauf/gesamt.xlsx \
      --copies --due 15.01.2027                               # Probelauf mit einer Phase

Die ausgefüllten Kopien führt `scripts/merge-acceptance-workbooks.py` in der Gesamtdatei derselben Runde zusammen.
Benötigt PyYAML und openpyxl. Kopien und Rückmeldungen liegen unter `derived/` (von Git ignoriert).
"""
from __future__ import annotations

import argparse
import datetime
import glob
import io
import re
import subprocess
import sys
import zipfile
from pathlib import Path

import yaml
from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font as _Font, PatternFill, Protection, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.workbook.protection import WorkbookProtection
from openpyxl.worksheet.datavalidation import DataValidation

import _acceptance as A

REPO = "https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements"
NOT_MAPPED = "kein Schritt hinterlegt"
MISSING = "im Katalog nicht angegeben"

BLUE, STRONG, PALE, YELLOW, GREY_TEXT = "1A5DAB", A.STRONG, "EAF2FB", "FFF9E5", "475467"
RED, GREEN, AMBER, LIME, GREY = "F8C9C4", "CDEBD3", "FFF1C2", "E6F4D7", "E4E7EC"
_line = Side(style="thin", color="D0D5DD")
BOX = Border(left=_line, right=_line, top=_line, bottom=_line)
WRAP = Alignment(wrap_text=True, vertical="top")
CENTER = Alignment(wrap_text=True, vertical="center", horizontal="center")
OPEN = Protection(locked=False)

DATATYPE = {
    "boolean": "Ja/Nein", "integer": "Ganze Zahl", "decimal": "Zahl", "date": "Datum",
    "dateTime": "Datum, bei Bedarf mit Uhrzeit", "Period": "Zeitraum von–bis", "CodeableConcept": "Auswahl",
    "Coding": "Auswahl", "code": "Auswahl", "Range": "Wertebereich von–bis", "Ratio": "Verhältnis zweier Werte",
    "Attachment": "Datei", "Annotation": "Kommentar", "string": "Freitext", "Quantity": "Zahl mit Einheit", "Reference": "Verweis auf Dokument oder Eintrag"}
CARDINALITY = {
    "1..1": "muss vorliegen, genau einmal", "0..1": "kann fehlen, höchstens einmal",
    "1..*": "muss vorliegen, mehrfach möglich", "0..*": "kann fehlen, mehrfach möglich"}
FREQUENCY = {
    "per-encounter": "bei jedem Kontakt", "per-event": "bei jedem Ereignis", "ad-hoc": "bei Bedarf", "once": "einmal",
    "per-imaging-event": "bei jeder Bildgebung", "scheduled": "nach Zeitplan", "per-update": "bei jeder Aktualisierung",
    "once-per-treatment-completion": "einmal bei Therapieabschluss", "per-line": "je Therapielinie",
    "ongoing": "fortlaufend", "per-encounter-if-indicated": "bei Kontakt, falls angezeigt",
    "per-procedure": "bei jeder Untersuchung oder jedem Eingriff", "per-cycle": "je Therapiezyklus",
    "once-per-line": "einmal je Therapielinie", "once-per-transition": "einmal je Übergang"}
REPEATED = {"per-encounter", "per-line", "ongoing", "per-event", "scheduled", "per-update", "per-imaging-event",
            "per-procedure", "per-cycle"}
BINDING = {"required": "Auswahl (feste Liste)", "extensible": "Auswahl (weitere Werte möglich)",
           "preferred": "Auswahl (weitere Werte möglich)"}
UNITS = {"{score}": "Punkte", "/d": "pro Tag", "a": "Jahre", "d": "Tage", "mo": "Monate", "mm3": "mm³",
         "{PackYears}": "Packungsjahre", "kg/m2": "kg/m²", "1": ""}
CODE_ONLY = {"icd-o-3": "ICD-O-3", "icf": "ICF", "kdl": "KDL"}          # Anzeigetexte zurückgehalten (NOTICE.md)
SHOW_CODE = {"loinc": "LOINC", "icd-10-gm": "ICD-10-GM", "ops": "OPS"}  # LOINC: Code neben dem Namen ist Lizenzbedingung
PERIOD = {"H": ("Stunde", "Stunden", "Stunden"), "D": ("Tag", "Tage", "Tagen"), "W": ("Woche", "Wochen", "Wochen"),
          "M": ("Monat", "Monate", "Monaten"), "Y": ("Jahr", "Jahre", "Jahren")}      # Einzahl, Mehrzahl, nach „nach“
EVERY_ONE = {"H": "stündlich", "D": "täglich", "W": "wöchentlich", "M": "monatlich", "Y": "jährlich"}
NOTICE_SECTIONS = ["SNOMED CT", "LOINC", "ICD-10-GM und OPS", "ICD-O-3 (deutsche Ausgabe)"]
WORDS = {1: "einem", 2: "zwei", 3: "drei", 4: "vier", 5: "fünf", 6: "sechs", 7: "sieben", 8: "acht"}


def font(**kwargs):
    return _Font(name="Calibri", **kwargs)


def fill(color: str) -> PatternFill:
    return PatternFill("solid", fgColor=color)


def load_yaml(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(A.ROOT), *args], capture_output=True, text=True).stdout.strip()


# --------------------------------------------------------------------------------------------- Katalog lesen
class Catalog:
    """Elemente, Themen, Nummern und Fragen; gemeinsam für Gesamtdatei und Kopien."""

    def __init__(self):
        self.cfg = load_yaml(A.CONFIG)
        self.questions = load_yaml(A.QUESTIONS)
        self.roles = {r["id"]: r["label_de"] for r in load_yaml(A.ROOT / "registry/roles.yaml")["roles"]}
        self.sources = {s["id"]: s["label"] for s in load_yaml(A.ROOT / "registry/sources.yaml")["sources"]}
        self.notice = (A.ROOT / "NOTICE.md").read_text(encoding="utf-8")
        self.commit = git("log", "-1", "--format=%h", "--", "elements") or "main"
        date = git("log", "-1", "--format=%cs", "--", "elements")
        self.date = datetime.date.fromisoformat(date) if date else datetime.date.today()
        self.elements: dict[str, list[dict]] = {}
        for f in sorted(glob.glob(str(A.ROOT / "elements/*/*.yaml"))):
            path = Path(f).relative_to(A.ROOT)
            if any(part.startswith("_") for part in path.parts):
                continue
            d = load_yaml(Path(f))
            d["_path"] = str(path)
            self.elements.setdefault(d["phase"], []).append(d)
        self.warnings: list[str] = []
        self._check()
        self.rows = {p: self._sorted(p) for p in self.cfg["phasen"]}
        self.numbers = {d["name"]: (f"{self.cfg['phasen'][p]['kuerzel']}{i:02d}", d["label_de"])
                        for p, rows in self.rows.items() for i, (_, d) in enumerate(rows, 1)}

    def _check(self) -> None:
        if git("status", "--porcelain", "--", "elements"):
            self.warnings.append("elements/ enthält nicht eingecheckte Änderungen; die Mappe nennt trotzdem den letzten Commit")
        missing = set(self.elements) - set(self.cfg["phasen"])
        if missing:
            raise SystemExit(f"FEHLER: Phasen ohne Eintrag in {A.CONFIG.name}: {', '.join(sorted(missing))}")
        self.warnings += [f"Phase {p} hat noch keine Elemente und wird ausgelassen" for p in self.cfg["phasen"] if p not in self.elements]
        names = {d["name"]: d for ds in self.elements.values() for d in ds}
        for name, q in self.questions.items():
            if name not in names:
                self.warnings.append(f"Frage zu unbekanntem Element {name}")
                continue
            state = {i["id"]: i["status"] for i in names[name].get("issues") or []}
            closed = [i for i in q["issues"] if state.get(i) != "open"]
            if closed:
                self.warnings.append(f"Frage zu {name}: offener Punkt {', '.join(closed)} ist geschlossen oder fehlt")
        named = [n for p in self.cfg["phasen"].values() for t in p["themen"] for n in t.get("elemente", [])]
        for key in ("eintrag", "eintrag_bereich", "eintrag_mit_datum", "eintrag_beispiele", "eintrag_vorsatz", "zeitplan_zeigen"):
            named += list(self.cfg[key])
        named += [n for v in self.cfg["zusatzfragen"].values() for n in v]
        self.warnings += [f"{A.CONFIG.name} nennt unbekanntes Element {n}" for n in sorted(set(named) - set(names))]

    def question(self, d: dict) -> str:
        return (self.questions.get(d["name"]) or {}).get("frage", "")

    def topic(self, d: dict) -> dict:
        topics = self.cfg["phasen"][d["phase"]]["themen"]
        for test in (lambda t: d["name"] in t.get("elemente", []), lambda t: d.get("category") in t.get("kategorien", []),
                     lambda t: t.get("rest")):
            for t in topics:
                if test(t):
                    return t
        raise SystemExit(f"FEHLER: kein Thema für {d['name']} ({d['phase']}, {d.get('category')})")

    def _sorted(self, phase: str) -> list[tuple[dict, dict]]:
        order = {t["name"]: i for i, t in enumerate(self.cfg["phasen"][phase]["themen"])}
        rows = [(self.topic(d), d) for d in self.elements.get(phase, [])]
        return sorted(rows, key=lambda r: (order[r[0]["name"]], not self.question(r[1]), r[1]["label_de"].lower()))

    # --- Zelltexte ---
    def entry(self, d: dict) -> str:
        """Was wird eingetragen? Datentyp, Einheit, Auswahlwerte und Kardinalität in Alltagssprache."""
        cfg, name = self.cfg, d["name"]
        out = DATATYPE[d["datatype"]]
        units = [u for u in (UNITS.get(x, x) for x in d.get("units") or []) if u]
        if units:
            out += f" ({' oder '.join(units)})"
        value_set, care = d.get("value_set") or {}, d.get("care_process") or {}
        codings = [c for c in value_set.get("codings", []) if c.get("role") == "value"]
        coded = d["datatype"] in ("CodeableConcept", "Coding", "code")
        if name in cfg["eintrag"]:
            out = cfg["eintrag"][name]
        elif codings:
            prefix = cfg["eintrag_vorsatz"].get(name, {})
            values = [prefix.get(c["code"], "") + self._value(c) for c in codings]
            if d["datatype"] == "Reference":
                out = "Eigener Eintrag oder Dokument, darin"
            elif coded:
                out = "Beispiele" if name in cfg["eintrag_beispiele"] else BINDING.get(value_set.get("binding_strength"), "Auswahl")
            out += ":\n" + ("; ".join(values) if len(values) > 12 else "• " + "\n• ".join(values))
        elif coded:
            self.warnings.append(f"{name}: keine Auswahlwerte im Katalog; bitte Text unter `eintrag` in {A.CONFIG.name} ergänzen")
            out = "Auswahl; Werteliste im Katalog noch nicht festgelegt."
        if name in cfg["eintrag_bereich"]:
            out += "; " + cfg["eintrag_bereich"][name]
        if name in cfg["eintrag_mit_datum"]:
            first, *rest = out.split("\n")
            out = "\n".join([first.rstrip(":") + ", jeweils mit Datum" + (":" if first.endswith(":") else ""), *rest])
        patterns, context = set((care.get("frequency") or {}).get("patterns", [])), d.get("cardinality_context")
        if d["cardinality"].endswith("..1") and not context and REPEATED & patterns:
            need = "muss vorliegen" if d["cardinality"][0] == "1" else "kann fehlen"
            return f"{out}\n[{need}, im Katalog nur ein Wert; ob jeder neue Wert gespeichert wird, klärt die Medizininformatik]"
        per = {"per-event": " je Untersuchung" if "per-imaging-event" in patterns else " je Ereignis",
               "per-episode": " je Teilnahme oder Abklärung", "per-encounter": " je Kontakt"}.get(context, "")
        return f"{out}\n[{CARDINALITY.get(d['cardinality'], d['cardinality'])}{per}]"

    @staticmethod
    def _value(c: dict) -> str:
        if not c.get("display"):
            return f"{CODE_ONLY.get(c['system'], c['system'])} {c['code']}"
        return c["display"] + (f" ({SHOW_CODE[c['system']]} {c['code']})" if c["system"] in SHOW_CODE else "")

    def readable(self, value: str) -> str:
        """Ersetzt technische Elementnamen durch Bezeichnung und Nummer."""
        for name, (number, label) in self.numbers.items():
            pattern = rf"['„\"]?\b{name}\b['“\"]?" if re.search("[A-Z]", name) else rf"['„]{name}['“]"
            value = re.sub(pattern, f"„{label}“ ({number})", value)
        return value

    def when(self, d: dict) -> str:
        care = d.get("care_process") or {}
        trigger = self.readable(care.get("trigger") or MISSING)
        patterns = (care.get("frequency") or {}).get("patterns", [])
        if len(trigger) > 900:
            cut = trigger.rfind("; ", 0, 900)
            trigger = trigger[:cut if cut > 0 else 900] + " … (gekürzt, vollständig in der Quelldatei)"
        out = (f"Verantwortlich: {' / '.join(self.roles[r] for r in care.get('responsible_roles', [])) or MISSING}\nWann: {trigger}\n"
               f"Häufigkeit: {', '.join(FREQUENCY[p] for p in patterns) or MISSING}")
        return out + (self._schedule(care) if patterns and d["name"] in self.cfg["zeitplan_zeigen"] else "")

    def _schedule(self, care: dict) -> str:
        lines = []
        for s in care["frequency"].get("schedules") or []:
            scope = ", ".join(x for x in ["/".join(s.get("applies_to") or []), s.get("condition") or "",
                                          self.sources[s["source"]] if s.get("source") else ""] if x)
            steps = [every(i["every"], i.get("every_max")) + (f" bis {point(i['to'])}" if i.get("to") else "")
                     for i in s.get("intervals", [])]
            if s.get("at"):
                steps.append(re.sub(r", Monat (?=\d)", ", ", ", ".join(point(x) for x in s["at"])))
            note = f" [{s['notes']}]" if s.get("notes") else ""
            lines.append(f"• {scope + ': ' if scope else ''}{', dann '.join(steps)}{note}")
        return "\nZeitplan:\n" + "\n".join(lines) if lines else ""

    def pathway(self, d: dict) -> str:
        """Schritte im BPMN-Modell (`care_process.pathway_refs`); Schritte anderer Modelle mit deren Namen."""
        own, names, steps = self.cfg["phasen"][d["phase"]].get("modell"), self.cfg["modelle"], []
        for ref in (d.get("care_process") or {}).get("pathway_refs") or []:
            label = " ".join((ref.get("label") or ref["element_id"]).split()).replace(", Lane ", ", ")     # „Lane“ ist BPMN-Fachsprache
            if ref["model"] not in names:
                self.warnings.append(f"Pfadmodell {ref['model']} hat keinen Namen; bitte unter `modelle` in {A.CONFIG.name} ergänzen")
            steps.append(label + ("" if ref["model"] == own else f" ({names.get(ref['model'], ref['model'])})"))
        steps = list(dict.fromkeys(steps))      # zwei Aktivitäten im Modell können gleich heißen
        return NOT_MAPPED if not steps else steps[0] if len(steps) == 1 else "• " + "\n• ".join(steps)

    def evidence(self, d: dict) -> str:
        grades: dict[str, list[str]] = {}
        for ref in (d.get("evidence") or {}).get("guideline_references", []):
            seen = grades.setdefault(self.sources[ref["source"]], [])
            grade = ref.get("recommendation_grade")
            if grade and grade not in ("n/a", "none", *seen):
                seen.append(grade)
        out = []
        for source, found in grades.items():
            real = [g for g in found if g.lower() != "statement"]
            parts = ([f"Grad {', '.join(real)}"] if real else []) + (["Statement"] if len(real) < len(found) else [])
            out.append(source + (f" ({'; '.join(parts)})" if parts else ""))
        return "\n".join(out)

    def workload(self, partner: str, phases) -> tuple[int, int]:
        """Zahl der Elemente mit und ohne Frage, für die die Stelle zuständig ist."""
        mine = [d for p in phases for t, d in self.rows[p] if partner in t["pruefen"]]
        asked = sum(bool(self.question(d)) for d in mine)
        return asked, len(mine) - asked


def duration(value: str) -> list[tuple[int, str]]:
    """ISO-8601-Dauer in Teile zerlegen: P1Y6M -> [(1, "Y"), (6, "M")]."""
    return [(int(n), unit) for n, unit in re.findall(r"(\d+)([HDWMY])", value)]


def spoken(value: str, after: bool = False) -> str:
    """P1Y6M -> „1 Jahr und 6 Monate“, hinter „nach“ mit after=True „1 Jahr und 6 Monaten“."""
    return " und ".join(f"{n} {PERIOD[unit][0 if n == 1 else 2 if after else 1]}" for n, unit in duration(value))


def every(low: str, high: str | None = None) -> str:
    """Abstand: P3M -> „alle 3 Monate“, P6W/P9W -> „alle 6–9 Wochen“, P6M/P1Y -> „alle 6 Monate bis 1 Jahr“."""
    first, last = duration(low), duration(high or low)
    if first != last and len(first) == len(last) == 1 and first[0][1] == last[0][1]:
        return f"alle {first[0][0]}–{spoken(high)}"
    if first != last:
        return f"alle {spoken(low)} bis {spoken(high)}"
    return EVERY_ONE[first[0][1]] if len(first) == 1 and first[0][0] == 1 else f"alle {spoken(low)}"


def point(value: str) -> str:
    """Zeitpunkt: P2Y -> „Jahr 2“, P3M -> „Monat 3“, sonst „nach 72 Stunden“."""
    parts = duration(value)
    if len(parts) == 1 and parts[0][1] in "MY":
        return f"{PERIOD[parts[0][1]][0]} {parts[0][0]}"
    return f"nach {spoken(value, after=True)}"


# --------------------------------------------------------------------------------------------- Mappe schreiben
class AcceptanceWorkbook:
    def __init__(self, catalog: Catalog, phases: list[str], partner: str | None = None, due: str = ""):
        self.cat, self.cfg, self.phases, self.me, self.due = catalog, catalog.cfg, phases, partner, due
        self.wb = Workbook()
        self.start = self.wb.active
        self.start.title = "Start"
        self._lists()
        self.meta = {p: self._phase(p) for p in phases}
        self._overview()
        self._texts()
        self._finish()

    # --- Bausteine ---
    def _lists(self) -> None:
        ws = self.wb.create_sheet("Listen")
        for c, values in enumerate((A.VOTES, A.RESULTS, A.YES_NO), 1):
            for r, v in enumerate(values, 1):
                ws.cell(r, c, v)
        ws.sheet_state = "hidden"

    @staticmethod
    def _dropdown(ws, cells: str, column: str, values: list[str]) -> None:
        dv = DataValidation(type="list", formula1=f"=Listen!${column}$1:${column}${len(values)}", allow_blank=True,
                            showErrorMessage=True, errorStyle="stop", errorTitle="Bitte aus der Liste wählen",
                            error=" · ".join(values))
        ws.add_data_validation(dv)
        dv.add(cells)

    @staticmethod
    def _header(ws, row: int, labels: list[str], height: float) -> None:
        for c, label in enumerate(labels, 1):
            x = ws.cell(row, c, label)
            x.fill, x.font, x.alignment, x.border = fill(BLUE), font(bold=True, color="FFFFFF", size=10), CENTER, BOX
        ws.row_dimensions[row].height = height

    @staticmethod
    def _page(ws, paper: int) -> None:
        ws.page_setup.orientation, ws.page_setup.paperSize = "landscape", paper
        ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True

    # --- Phasenblatt ---
    def _phase(self, phase: str) -> dict:
        cat, cfg, me = self.cat, self.cfg["phasen"][phase], self.me
        partners, n = cfg["stellen"], len(cfg["stellen"])
        heads = A.FIXED + partners + A.TAIL
        col = {h: L(i) for i, h in enumerate(heads, 1)}
        votes = [col[p] for p in partners]
        ws = self.wb.create_sheet(cfg["blatt"])
        ws["A1"], ws["A2"] = cfg["titel"], self.cfg["zeile2_kopie" if me else "zeile2"]
        ws["A1"].font = font(bold=True, size=14, color=BLUE)
        ws["A2"].font, ws["A3"].font = font(size=10, color=GREY_TEXT), font(size=10, italic=True, color=GREY_TEXT)
        self._header(ws, A.HEAD, heads, 48)
        widths = [6, 15, 25, 50, 36, 34, 28, 38] + [13] * n + [38, 16, 15, 30, 18, 26, 11]
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[L(i)].width = w

        rows, extra = cat.rows[phase], self.cfg["zusatzfragen"].get(me, [])
        first, last = A.HEAD + 1, A.HEAD + len(rows)
        for r, (topic, d) in enumerate(rows, first):
            self._element_row(ws, r, topic, d, partners, col, widths)
            if me and me not in topic["pruefen"] and d["name"] not in extra:
                ws.row_dimensions[r].hidden = True
        ws["A3"] = self._hint(phase, rows, extra)

        # Fragen zur ganzen Phase
        r = last + 2
        ws.cell(r, 1, "Zum Schluss: soweit Sie es aus Ihren Themen beurteilen können").font = font(bold=True, size=12, color=BLUE)
        q_first = r + 1
        for letter, (title, statement) in zip("XYZ", self.cfg["phasenfragen"]):
            r += 1
            for c in range(1, len(heads) + 1):
                ws.cell(r, c).border = BOX
            ws.cell(r, 1, f"{cfg['kuerzel']}-{letter}").alignment = CENTER
            for c, value in ((3, title), (4, statement)):
                x = ws.cell(r, c, value)
                x.font, x.alignment = font(size=10, bold=c == 3), WRAP
            for p, v in zip(partners, votes):
                x = ws[f"{v}{r}"]
                x.fill = fill(STRONG if any(p in t["pruefen"] for t in cfg["themen"]) else PALE)
                x.protection, x.alignment, x.font = OPEN, CENTER, font(size=10)
            for h in (A.ANTWORT, A.ERGEBNIS, A.AUFLAGE, A.WER):
                ws[f"{col[h]}{r}"].protection, ws[f"{col[h]}{r}"].alignment = OPEN, WRAP
            ws[f"{col[A.ANTWORT]}{r}"].number_format = "@"
            ws.row_dimensions[r].height = 44
        q_last = r

        # Leere Zeilen für neue Elemente (Gesamtdatei: Platz für fünf je Stelle)
        r += 2
        ws.cell(r, 1, "Fehlt etwas? Hier eintragen (Bezeichnung, wozu, wer erfasst es)").font = font(bold=True, size=12, color=BLUE)
        new_first, writable = r + 1, {col[h] for h in (*A.NEU_SPALTEN, A.ANTWORT)}
        for i in range(1, (5 if me else 5 * n) + 1):
            r += 1
            for c in range(1, len(heads) + 1):
                x = ws.cell(r, c)
                x.border = BOX
                if L(c) in writable:
                    x.protection, x.alignment, x.fill, x.number_format = OPEN, WRAP, fill(PALE), "@"
            ws.cell(r, 1, f"neu {i}").alignment = CENTER
            ws.row_dimensions[r].height = 30
        new_last = r

        self._rules(ws, col, votes, first, last, q_first, q_last)
        ws.freeze_panes = ws.cell(first, 4)
        ws.print_area = f"A1:{col[A.ANTWORT]}{ws.max_row}"
        ws.print_title_rows = f"{A.HEAD}:{A.HEAD}"
        self._page(ws, 8)
        ws.sheet_view.zoomScale, ws.sheet_properties.tabColor = 90, cfg["farbe"]
        if me:
            for p, v in zip(partners, votes):
                ws.column_dimensions[v].hidden = p != me
            for h in (A.STAND, A.ERGEBNIS, A.AUFLAGE, A.WER):
                ws.column_dimensions[col[h]].hidden = True
            if not any(me in t["pruefen"] for t in cfg["themen"]):
                ws.sheet_state = "hidden"
        else:
            ws.auto_filter.ref = f"A{A.HEAD}:{L(len(heads))}{last}"
        ws.protection.sheet = ws.protection.objects = True
        ws.protection.autoFilter = ws.protection.formatColumns = ws.protection.formatRows = False
        return dict(sheet=f"'{cfg['blatt']}'", col=col, first=first, last=last, questions=f"${votes[0]}${q_first}:${votes[-1]}${q_last}",
                    new=f"${col[A.ELEMENT]}${new_first}:${col[A.ELEMENT]}${new_last}", topics=cfg["themen"], partners=partners)

    def _element_row(self, ws, r: int, topic: dict, d: dict, partners, col, widths) -> None:
        cat, question = self.cat, self.cat.question(d)
        label = d["label_de"]
        if not self.me and any(i["type"] == "privacy" and i["status"] == "open" for i in d.get("issues") or []):
            label += "\n(Datenschutz wird noch geklärt)"
        values = [cat.numbers[d["name"]][0], topic["name"], label, d["definition_de"], cat.entry(d), cat.when(d),
                  cat.pathway(d), question or None]
        for c, value in enumerate(values, 1):
            x = ws.cell(r, c, value)
            x.alignment, x.border, x.font = CENTER if c == 1 else WRAP, BOX, font(size=10, bold=c == 3)
        if values[6] == NOT_MAPPED:
            ws.cell(r, 7).font = font(size=10, italic=True, color=GREY_TEXT)
        if question:
            ws.cell(r, len(values)).fill = fill(YELLOW)
        for p in partners:
            x = ws[f"{col[p]}{r}"]
            x.border, x.alignment, x.protection, x.font = BOX, CENTER, OPEN, font(size=10)
            x.fill = fill(STRONG if p in topic["pruefen"] else PALE)
        for h in A.TAIL:
            x = ws[f"{col[h]}{r}"]
            x.border, x.alignment, x.font = BOX, CENTER if h in (A.STAND, A.ERGEBNIS) else WRAP, font(size=10)
            if h in (A.ANTWORT, A.ERGEBNIS, A.AUFLAGE, A.WER):
                x.protection = OPEN
        ws[f"{col[A.ANTWORT]}{r}"].number_format = "@"      # sonst wird aus „6-8“ ein Datum
        ws[f"{col[A.STAND]}{r}"] = self._state(r, topic, partners, col)
        sources = cat.evidence(d)
        ws[f"{col[A.QUELLE]}{r}"] = sources
        link = ws[f"{col[A.DATEI]}{r}"]
        link.value, link.hyperlink = "öffnen", f"{REPO}/blob/{cat.commit}/{d['_path']}"
        link.font = font(size=10, underline="single", color=BLUE)
        height = max([A.line_count(v, widths[c] - 1) for c, v in enumerate(values)] + [A.line_count(sources, 25)])
        ws.row_dimensions[r].height = min(A.MAX_HEIGHT, max(30, 13 * height + 4))

    @staticmethod
    def _state(r: int, topic: dict, partners, col) -> str:
        """Zählhilfe für die Koordination; das Ergebnis trägt ein Mensch ein."""
        votes = f"{col[partners[0]]}{r}:{col[partners[-1]]}{r}"
        ok = "(" + "+".join(f'COUNTIF({col[p]}{r},"OK*")' for p in topic["pruefen"]) + ")"
        asked, answer = f"${col[A.FRAGE]}{r}<>\"\"", f"TRIM({col[A.ANTWORT]}{r})"
        known = "+".join(f'COUNTIF({votes},"{v}")' for v in ("OK", "OK, Hinweis", "Nicht mein Gebiet"))
        return (f'=IF(COUNTIF({votes},"*Ändern*")+COUNTIF({votes},"*Nicht nötig*")>0,"besprechen",'
                f'IF(COUNTA({votes})>{known},"Eingabe prüfen",'
                f'IF({ok}=0,"offen",IF({ok}=1,"2. Stimme fehlt",'
                f'IF(AND({asked},{answer}=""),"Antwort fehlt",'
                f'IF(OR({asked},{answer}<>"",COUNTIF({votes},"OK, Hinweis")>0),"Antworten prüfen","einig"))))))')

    def _hint(self, phase: str, rows, extra) -> str:
        cfg, me = self.cfg["phasen"][phase], self.me
        if not me:
            n = len(cfg["themen"])
            return cfg["hinweis"].replace("{N}", str(len(rows))).replace("{THEMEN}", WORDS.get(n, str(n)))
        mine = sum(me in t["pruefen"] for t, _ in rows)
        asked = [self.cat.numbers[d["name"]][0] for t, d in rows if me not in t["pruefen"] and d["name"] in extra]
        parts = [f"Sie prüfen hier {mine} Element{'e' if mine != 1 else ''}."]
        if asked:
            listed = asked[0] if len(asked) == 1 else f"{', '.join(asked[:-1])} und {asked[-1]}"
            parts.append(f"Bei {listed} (hellblau) bitte nur die gelbe Frage beantworten, eine Stimme ist dort freiwillig.")
        special = cfg.get("hinweis_kopie", {})
        parts.append(special.get(me, special.get("*", "")))
        return " ".join(p for p in parts if p)

    def _rules(self, ws, col, votes, first, last, q_first, q_last) -> None:
        area = f"{votes[0]}{first}:{votes[-1]}{last}"
        self._dropdown(ws, area, "A", A.VOTES)
        self._dropdown(ws, f"{votes[0]}{q_first}:{votes[-1]}{q_last}", "C", A.YES_NO)
        self._dropdown(ws, f"{col[A.ERGEBNIS]}{first}:{col[A.ERGEBNIS]}{last}", "B", A.RESULTS)
        for value, color in zip(A.VOTES, (GREEN, GREEN, RED, RED, GREY)):
            ws.conditional_formatting.add(area, FormulaRule(formula=[f'{votes[0]}{first}="{value}"'],
                                                            fill=PatternFill("solid", bgColor=color), stopIfTrue=True))
        state = col[A.STAND]
        for value, color in (("besprechen", RED), ("einig", GREEN), ("Antworten prüfen", LIME), ("2. Stimme fehlt", AMBER),
                             ("Antwort fehlt", AMBER), ("Eingabe prüfen", AMBER)):
            ws.conditional_formatting.add(f"{state}{first}:{state}{last}", FormulaRule(
                formula=[f'{state}{first}="{value}"'], fill=PatternFill("solid", bgColor=color)))

    # --- Übersicht ---
    def _overview(self) -> None:
        ws = self.wb.create_sheet("Übersicht", 1)
        ws["A1"], ws["A2"] = "Übersicht: Stand je Phase", "Für die Koordination, nach dem Zusammenführen der Rückmeldungen. Zählt sich selbst."
        ws["A1"].font, ws["A2"].font = font(bold=True, size=14, color=BLUE), font(size=10, color=GREY_TEXT)
        self._header(ws, 4, ["Phase", "Elemente", "mit offener Frage", "einig", "Antworten prüfen", "besprechen", "noch offen",
                             "Ergebnis eingetragen", "ganze Phase: nein oder teilweise", "neue Vorschläge"], 50)
        r = 4
        for phase, m in self.meta.items():
            r += 1
            area = lambda h: f"{m['sheet']}!${m['col'][h]}${m['first']}:${m['col'][h]}${m['last']}"
            formulas = [f"=COUNTA({area(A.ELEMENT)})", f"=COUNTA({area(A.FRAGE)})"]
            formulas += [f'=COUNTIF({area(A.STAND)},"{s}")' for s in ("einig", "Antworten prüfen", "besprechen")]
            whole = f"{m['sheet']}!{m['questions']}"
            formulas += [f"=B{r}-D{r}-E{r}-F{r}", f"=COUNTA({area(A.ERGEBNIS)})",
                         f'=COUNTIF({whole},"nein")+COUNTIF({whole},"teilweise")', f"=COUNTA({m['sheet']}!{m['new']})"]
            for c, value in enumerate([self.cfg["phasen"][phase]["titel"], *formulas], 1):
                ws.cell(r, c, value)
        ws.cell(r + 1, 1, "Summe")
        for c in range(2, 11):
            ws.cell(r + 1, c, f"=SUM({L(c)}5:{L(c)}{r})")
        r += 1
        for row in range(5, r + 1):
            ws.row_dimensions[row].height = 30
            for c in range(1, 11):
                x = ws.cell(row, c)
                x.border, x.font, x.alignment = BOX, font(size=10, bold=row == r or c == 1), WRAP if c == 1 else CENTER

        r += 3
        ws.cell(r, 1, "Aufwand je Stelle (Vorschlag)").font = font(bold=True, size=12, color=BLUE)
        minutes = self.cfg["minuten"]
        for label, value in (("Annahme: Minuten je Element mit offener Frage", minutes["mit_frage"]),
                             ("Annahme: Minuten je Element ohne Frage", minutes["ohne_frage"])):
            r += 1
            ws.cell(r, 1, label).font = font(size=10)
            x = ws.cell(r, 2, value)
            x.protection, x.fill, x.border, x.alignment = OPEN, fill(YELLOW), BOX, CENTER
        with_q, without_q = f"$B${r - 1}", f"$B${r}"
        ws.cell(r, 3, self.cfg["aufwand_hinweis"]).font = font(size=10, italic=True, color=GREY_TEXT)
        r += 2
        self._header(ws, r, ["Stelle", "mit Frage", "ohne Frage", "Minuten gesamt", "Stunden", "davon beantwortet", "nötig",
                             A.MINUTEN_GEMELDET], 36)
        for partner in self.cfg["stellen"]:
            asked, plain = self.cat.workload(partner, self.phases)
            if not asked + plain:
                continue
            r += 1
            counts = "+".join(
                f"COUNTIFS({m['sheet']}!${m['col'][A.THEMA]}${m['first']}:${m['col'][A.THEMA]}${m['last']},\"{t['name']}\","
                f"{m['sheet']}!${m['col'][partner]}${m['first']}:${m['col'][partner]}${m['last']},\"<>\")"
                for m in self.meta.values() for t in m["topics"] if partner in t["pruefen"])
            for c, value in enumerate([partner, asked, plain, f"=B{r}*{with_q}+C{r}*{without_q}", f"=ROUND(D{r}/60,1)",
                                       f"={counts}", f"=B{r}+C{r}", None], 1):
                x = ws.cell(r, c, value)
                x.border, x.font, x.alignment = BOX, font(size=10, bold=c == 1), WRAP if c == 1 else CENTER
            ws.cell(r, 8).protection = OPEN
        for i, w in enumerate([46, 12, 12, 12, 13, 13, 13, 14, 15, 13], 1):
            ws.column_dimensions[L(i)].width = w
        self._page(ws, 9)
        ws.sheet_view.showGridLines, ws.freeze_panes = False, "B5"
        ws.protection.sheet, ws.protection.formatColumns = True, False
        self.overview = ws

    # --- Textblätter ---
    def _fill_in(self, value: str) -> str:
        total = sum(len(ds) for ds in self.cat.elements.values())
        value = value.replace("{ANZAHL}", str(total)).replace("{COMMIT}", self.cat.commit).replace("{DATUM}", f"{self.cat.date:%d.%m.%Y}")
        if self.me:
            asked, plain = self.cat.workload(self.me, self.phases)
            hours = round((asked * self.cfg["minuten"]["mit_frage"] + plain * self.cfg["minuten"]["ohne_frage"]) / 30) / 2 or 0.5
            effort = "1 Stunde" if hours == 1 else f"{hours:g} Stunden".replace(".", ",")
            value = value.replace("{STELLE}", self.me).replace("{ZEIT}", effort)
        return value

    def _sheet(self, ws, widths: list[int], blocks: list[tuple[str, list[str]]]) -> None:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[L(i)].width = w
        size = 11 if ws is self.start else 10
        for r, (kind, cells) in enumerate(blocks, 1):
            if kind == "head":
                self._header(ws, r, cells + [""] * (len(widths) - len(cells)), 30)
                continue
            for c, value in enumerate(cells, 1):
                x = ws.cell(r, c, self._fill_in(value))
                x.alignment, x.font = WRAP, font(size=size)
                if kind in ("title", "h"):
                    x.alignment = Alignment(vertical="center")
                    x.font = font(bold=True, size=16 if kind == "title" else 12, color=BLUE)
                elif kind in ("row", "in"):
                    x.font, x.border = font(size=size, bold=c == 1), BOX
                    if kind == "in" and c == 2:
                        x.fill, x.protection = fill(YELLOW), OPEN
            if kind in ("p", "quelle"):
                ws.merge_cells(start_row=r, end_row=r, start_column=1 if kind == "p" else 2, end_column=len(widths))
            values = [ws.cell(r, c).value for c in range(1, len(cells) + 1)]
            if kind in ("title", "h"):
                height = 28
            elif kind == "p":
                height = 15.5 * A.line_count(values[0], sum(widths) - 2) + 4
            elif kind == "quelle":
                height = 15 * max(A.line_count(values[0], widths[0] - 6), A.line_count(values[1], sum(widths[1:]) - 4)) + 2
            else:
                height = 15.5 * max(A.line_count(v, widths[c] - 1) for c, v in enumerate(values)) + 5
            ws.row_dimensions[r].height = min(A.MAX_HEIGHT, height)
        ws.sheet_view.showGridLines = False
        self._page(ws, 9)
        ws.protection.sheet, ws.protection.formatColumns = True, False

    @staticmethod
    def _blocks(items: list[dict]) -> list[tuple[str, list[str]]]:
        return [(kind, [cells] if isinstance(cells, str) else list(cells)) for item in items for kind, cells in item.items()]

    def _texts(self) -> None:
        blocks = []
        for kind, cells in self._blocks(self.cfg["start"]):
            if kind in ("kopie", "gesamt"):
                if (kind == "kopie") != bool(self.me):
                    continue
                kind = "row" if len(cells) == 2 else "p"
            elif kind == "in" and cells[0] == A.FELD_FRIST:
                cells, kind = [cells[0], self.due or "trägt die Koordination vor dem Versand ein"], "row" if self.me else "in"
            elif kind == "in" and not self.me:
                continue
            elif kind == "in" and cells[0] == A.FELD_STELLE:
                cells, kind = [cells[0], self.me], "row"
            blocks.append((kind, cells))
        self._sheet(self.start, [30, 100], blocks)
        self.start.sheet_properties.tabColor = BLUE

        partners = self.wb.create_sheet("Stellen")
        blocks = [("title", ["Stellen und Zuordnung (Vorschlag, bitte bestätigen)"]), ("p", [self.cfg["partner_text"]]),
                  ("head", ["Kürzel", "Organisation", "Fachsicht", "Woher die Zuordnung kommt"])]
        blocks += [("row", [k, *v]) for k, v in self.cfg["stellen"].items()]
        here = {d["name"] for p in self.phases for _, d in self.cat.rows[p]}
        extra = {p: sorted(self.cat.numbers[n][0] for n in names if n in here) for p, names in self.cfg["zusatzfragen"].items()}
        if any(extra.values()):
            blocks.append(("row", ["Zusätzlich gefragt", "; ".join(f"{p}: {', '.join(x)}" for p, x in extra.items() if x), "nur die gelbe Frage",
                                   "Die Frage betrifft diese Stelle, obwohl sie dort nicht zuständig ist. Die Zeilen sind in ihrer Kopie sichtbar."]))
        blocks += [("h", ["Wer prüft was?"]), ("head", ["Phase", "Thema (Zahl der Elemente)", "Erste Stimme", "Zweite Stimme"])]
        for phase in self.phases:
            for t in self.cfg["phasen"][phase]["themen"]:
                n = sum(topic is t for topic, _ in self.cat.rows[phase])
                blocks.append(("row", [self.cfg["phasen"][phase]["titel"], f"{t['name']} ({n})", *t["pruefen"]]))
        self._sheet(partners, [30, 58, 34, 62], blocks)
        self._sheet(self.wb.create_sheet("Kriterien"), [28, 62, 34, 60], self._blocks(self.cfg["kriterien"]))

        rights = [("title", ["Rechte Dritter"]), ("p", [self.cfg["rechte"]])]
        rights += [("row", [name, self._notice(name)]) for name in NOTICE_SECTIONS] + [("row", list(r)) for r in self.cfg["rechte_weitere"]]
        self._sheet(self.wb.create_sheet("Rechte Dritter"), [26, 130], rights)

    def _notice(self, name: str) -> str:
        """Pflichtvermerk unverändert aus NOTICE.md (die eingerückten Zitatblöcke des Abschnitts)."""
        section = re.search(rf"^### {re.escape(name)}[^\n]*\n(.*?)(?=^##)", self.cat.notice, re.S | re.M)
        blocks, current = [], []
        for line in (section.group(1).split("\n") if section else []) + [""]:
            if line.strip().startswith(">"):
                current.append(line.strip().lstrip("> ").strip())
            elif current:
                blocks.append(" ".join(current))
                current = []
        if not blocks:
            raise SystemExit(f"FEHLER: kein Vermerk zu {name} in NOTICE.md")
        return ("Nur Codes ohne Bezeichnung.\n" if name.startswith("ICD-O") else "") + "\n".join(blocks)

    def _finish(self) -> None:
        names = [self.cfg["phasen"][p]["blatt"] for p in self.phases]
        self.wb._sheets = [self.wb[n] for n in ["Start", "Übersicht", *names, "Stellen", "Kriterien", "Rechte Dritter", "Listen"]]
        self.wb.active = 0
        if self.me:
            self.overview.sheet_state = self.wb["Stellen"].sheet_state = "hidden"
            self.wb.security = WorkbookProtection(lockStructure=True)      # Blätter nicht umbenennen oder löschen
        props = self.wb.properties
        props.title, props.creator, props.lastModifiedBy = "Abnahme der Datenelemente – Entwurf", "MiHUB", "MiHUB"
        props.created = datetime.datetime.combine(self.cat.date, datetime.time())

    def save(self, path: Path) -> Path:
        """Speichert mit dem Datum des Katalogstands statt der Uhrzeit: gleicher Inhalt ergibt dieselbe Datei."""
        buffer, day = io.BytesIO(), self.cat.date
        self.wb.save(buffer)
        path.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(buffer) as source, zipfile.ZipFile(path, "w") as target:
            for name in source.namelist():
                data = source.read(name)
                if name == "docProps/core.xml":
                    data = re.sub(rb"(<dcterms:modified[^>]*>)[^<]*", rb"\g<1>" + f"{day}T00:00:00Z".encode(), data)
                info = zipfile.ZipInfo(name, (day.year, day.month, day.day, 0, 0, 0))
                target.writestr(info, data, zipfile.ZIP_DEFLATED)
        return path


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=A.WORKBOOK, help="Gesamtdatei")
    ap.add_argument("--copies", action="store_true", help="zusätzlich je Stelle eine vorgefilterte Kopie erzeugen")
    ap.add_argument("--copies-dir", type=Path, help="Ordner der Kopien (ohne Angabe: neben der Gesamtdatei)")
    ap.add_argument("--phase", action="append", help="nur diese Phase (mehrfach möglich), z. B. für den Probelauf")
    ap.add_argument("--due", default="", help="Frist für das Blatt „Start“, z. B. 15.01.2027")
    args = ap.parse_args()

    catalog = Catalog()
    for w in catalog.warnings:
        print(f"WARNUNG: {w}", file=sys.stderr)
    known = len(catalog.warnings)
    phases = args.phase or [p for p in catalog.cfg["phasen"] if catalog.rows[p]]
    unknown = {p for p in phases if not catalog.rows.get(p)}
    if unknown:
        ap.error(f"Phase unbekannt oder ohne Elemente: {', '.join(sorted(unknown))} "
                 f"(möglich: {', '.join(p for p, rows in catalog.rows.items() if rows)})")
    if (args.phase or args.copies or args.due) and args.out.resolve() == A.WORKBOOK.resolve():
        ap.error("--phase, --copies und --due brauchen --out mit einem anderen Ziel, damit die Vorlage erhalten bleibt")
    if args.copies and not args.due:
        ap.error("--copies braucht --due: In den Kopien ist das Feld „Rückmeldung bis“ gesperrt")
    targets = {args.out: None}
    if args.copies:
        folder = args.copies_dir or args.out.parent
        targets |= {folder / f"abnahme-{p}.xlsx": p for p in catalog.cfg["stellen"] if sum(catalog.workload(p, phases))}
    existing = [str(t) for t in targets if t.exists() and t.resolve() != A.WORKBOOK.resolve()]
    if existing:
        ap.error(f"gibt es schon: {', '.join(existing)}. Bitte je Runde einen neuen Ordner nehmen, damit keine Rückmeldung verloren geht")
    outputs = [AcceptanceWorkbook(catalog, phases, partner, args.due).save(path) for path, partner in targets.items()]
    for path in outputs:
        print(f"Geschrieben: {path}")
    print(f"{sum(len(catalog.rows[p]) for p in phases)} Elemente, Stand {catalog.commit} vom {catalog.date:%d.%m.%Y}")
    for w in dict.fromkeys(catalog.warnings[known:]):
        print(f"WARNUNG: {w}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
