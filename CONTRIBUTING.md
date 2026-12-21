# Mitwirken am MiHUB-Patientenpfad-Datenelement-Repository

Vielen Dank für Ihr Interesse, das Datenelement-Repository mit Ihrer klinischen oder
methodischen Expertise zu erweitern.

> Dieses Repository ist die **inhaltliche Ergänzung/Erweiterung** des BPMN-Pfad-Repositorys
> [`mihub-lung-cancer-pathway`](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway)
> (AP3): Der Pfad legt fest *wann und durch wen* etwas geschieht, die Datenelemente legen fest
> *was dabei dokumentiert und ausgetauscht wird*.

Es gibt **drei gleichwertige Wege** beizutragen — wählen Sie den, der zu Ihnen passt. Alle drei
landen am Ende als Pull Request auf dem `dev`-Branch und werden dort fachlich und technisch geprüft.

## Welcher Weg passt zu mir?

| Weg | Für wen? | Was Sie brauchen | Aufwand | Sie liefern … |
| --- | --- | --- | --- | --- |
| 🟢 **1. GitHub-Issue-Formular** | Klinische Expert:innen, einzelne Vorschläge | nur einen (kostenlosen) GitHub-Account | 10–20 min / Element | ein ausgefülltes Web-Formular |
| 🟡 **2. Excel-Vorlage** | Klinische Expert:innen, **viele** Elemente am Stück, auch offline / im Workshop | Excel/LibreOffice/Numbers | je nach Menge | eine ausgefüllte `.xlsx`-Mappe |
| 🔵 **3. YAML + Pull Request** | Medizininformatiker:innen / technisch Versierte | Git, Editor, Python ≥ 3.10 | variabel | fertige YAML-Datei(en) + PR |

> **Rückmeldung zu einem bestehenden Element** (Definition, Werte, Quelle, offener Punkt): Issue-Formular
> „✏️ Änderung / Rückmeldung zu bestehendem Element“ — ebenfalls ohne Git/YAML.
>
> **Kein YAML, kein Git, keine Programmierung nötig für Weg 1 und 2.** Das MI-Team übernimmt die
> technische Umsetzung (Codes, FHIR-Mappings) und bittet Sie am Ende, das Ergebnis inhaltlich zu
> bestätigen. Es ist **keine Schande**, einen niederschwelligen Weg zu nutzen — sie sind genau
> dafür gedacht.

---

### 🟢 Weg 1 — GitHub-Issue-Formular (niederschwellig, online)

→ [Issues → New Issue → „📋 Neues Datenelement vorschlagen"](../../issues/new/choose).
Ein Web-Formular mit Auswahllisten führt Sie durch alle Felder (Phase, Definition, Datentyp,
Trigger, Rolle, **Datennutzung WO/WER/WIE**, Leitlinien-Bezug). Felder, die das MI-Team selbst
recherchiert (z. B. SNOMED-Codes), dürfen leer bleiben. Nach dem Absenden prüft eine
automatische **Dubletten-Prüfung** den Vorschlag und kommentiert mögliche Treffer.

### 🟡 Weg 2 — Excel-Vorlage (viele Elemente, auch im Workshop)

→ [`templates/datenelement-erhebung.xlsx`](templates/README.md) herunterladen, das Blatt
**„Anleitung"** lesen und ausfüllen. Eine Zeile je Datenelement (optional mit **Kategorie**); die Datennutzung (System ·
Rolle · Nutzung) tragen Sie im zweiten Blatt ein. Mappe an `digital-health@tu-dresden.de`
senden oder an ein Issue anhängen. Das MI-Team importiert sie automatisch
(`scripts/import-elicitation-workbook.py`) zu YAML-Entwürfen und prüft auf Dubletten.

### 🔵 Weg 3 — YAML + Pull Request (technisch)

→ Ausführliche Schritt-für-Schritt-Anleitung in [`docs/howto-add-element.md`](docs/howto-add-element.md) (§B).

```bash
git clone https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements
cd mihub-lung-cancer-pathway-data-elements
python3 -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt                       # pyyaml + jsonschema (+ openpyxl für die Excel-Vorlage)

python scripts/validate.py                            # YAML gegen das JSON-Schema prüfen
python scripts/build-catalog.py                       # CSV + Markdown + Phasen-Übersicht regenerieren
python scripts/check-duplicates.py --candidates <neu.yaml>   # vor Aufnahme: Dubletten prüfen
python scripts/check-license-privacy.py   # Lizenzen, Zitate, personenbezogene Daten
python scripts/verify-terminology.py --base-url https://tx.fhir.de/fhir <neu.yaml>   # optional: Codings gegen tx.fhir.de prüfen (ohne Zertifikat)
python scripts/verify-terminology.py --cert <crt> --key <key> <neu.yaml>   # optional: Querprüfung gegen den MII TermServ (mTLS)
```

---

## Allgemeine Regeln (alle Wege)

- Pro Pull Request möglichst **ein** Datenelement (atomare Reviews).
- Jedes Element braucht **mindestens eine Leitlinien-/Quellen-Referenz** (`evidence.guideline_references`).
- Alle Pflichtfelder (im CSV mit `*` markiert) müssen befüllt sein, bevor der PR gemergt wird.
- **Dubletten vermeiden:** neue Kandidaten vor Aufnahme gegen den Bestand prüfen
  (`scripts/check-duplicates.py` bzw. Skill [`check-duplicate-data-element`](skills/check-duplicate-data-element/SKILL.md)).
- Statuswechsel (`AuthorDraft → CommitteeDraft → ApprovedForTesting → ApprovedForProductionUse`; alle Werte in
  `GLOSSARY.md` §21) erfolgen je Element einzeln und nur im klinischen Review.
- Versions-Bumps folgen SemVer (siehe `docs/howto-add-element.md` §C).
- **Branching:** Beiträge gehen per Pull Request gegen **`dev`** (Integrations-/Review-Branch).
  **`main`** ist die Release-Branch — nicht direkt auf `main` pushen.
- **KI-Nutzung im Commit:** Commits mit KI-Anteil tragen den Trailer
  `Co-Authored-By: Claude <Modell> <noreply@anthropic.com>` (ältere Commits: `Assisted-by:`).
  KI-Agenten setzen kein `Signed-off-by:`. Details: [`AI_USAGE.md`](AI_USAGE.md) §5.
- **Drittinhalte:** Codes fremder Terminologien nur mit dem offiziellen Anzeigetext, unverändert
  (bei LOINC immer mit dem LOINC-Namen); keine SNOMED-CT-Übersetzungen, keine MedDRA-Codes. Was
  wofür gilt: [`NOTICE.md`](NOTICE.md).
- **Zitate:** siehe den folgenden Abschnitt.

## Zitate und Fundstellen

Aus fremden Quellen werden **keine wörtlichen Zitate** übernommen, weder in Datenelementen noch in
Berichten, Entwürfen, Excel-Mappen, Issues oder Pull Requests. Das gilt für Leitlinien,
Onkopedia, Publikationen, Websites, Formulare, Lizenztexte und auch für Gesetze und Richtlinien.

Stattdessen gilt:

1. **Fundstelle angeben:** Quelle (`source`), Version oder Stand (`version`), Kapitel, Empfehlung,
   Tabelle oder Paragraf (`section`), wenn vorhanden Seite oder Zeile, Adresse (`url`) und das
   Datum der Prüfung (`accessed`).
2. **Inhalt in eigenen Worten:** Was die Quelle sagt, steht in eigenen Sätzen in Definition,
   Hinweis oder Bericht, mit Verweis auf die Fundstelle. Keine Satzfolgen nachbilden und keine
   Tabellen abschreiben; Termine oder Zahlen aus einer Tabelle als eigene Darstellung.
3. **Erlaubt sind** kurze Bezeichnungen, ohne die eine Fundstelle nicht auffindbar ist: Titel,
   Kapitel- und Tabellenüberschriften, Namen von Feldern, Skalen und Instrumenten, Codes mit dem
   Anzeigetext, den die Lizenz der Terminologie vorschreibt (z. B. LOINC-Name), und
   Pflichtvermerke der Rechteinhaber (siehe [`NOTICE.md`](NOTICE.md)).
4. **Eigene Erhebungen:** Der Wortlaut aus den MiHUB-Erhebungsmappen darf im Feld `quote` stehen
   (nur bei den Quellen `mihub-erhebung-…` aus `registry/sources.yaml`). Namen, Initialen und Kontaktdaten der
   Teilnehmenden werden nicht übernommen.

`python scripts/validate.py` weist ein `quote` bei jeder anderen Quelle als Fehler aus.

## Verhaltenskodex & Lizenz

Es gilt der [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md). Beiträge erfolgen unter **CC BY 4.0**
(Inhalte) bzw. **Apache 2.0** (Skripte unter `scripts/`); Codes und Anzeigetexte fremder
Terminologien und Bezeichnungen aus fremden Quellen sind davon ausgenommen (siehe [`NOTICE.md`](NOTICE.md)). Bitte **keine** personenbezogenen oder
realen Patientendaten eintragen, auch keine Namen, Initialen oder E-Mail-Adressen Dritter — nur die abstrakte Datenelement-Definition. Sensible klinische
Sachverhalte (z. B. Todeswunsch, Sterbephase, Suizidalität) werden mit besonderer Sorgfalt und
vertraulich behandelt. Zweckbestimmung/Haftung: [`DISCLAIMER.md`](DISCLAIMER.md).

## Bei Fragen

→ Issue „❓ Frage". Ein Direktkontakt über `.github/CODEOWNERS` folgt, sobald die Reviewer-Teams angelegt sind (Issue #26).
