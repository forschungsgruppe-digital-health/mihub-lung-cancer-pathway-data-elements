# HOWTO — Ein neues Datenelement aufnehmen

Diese Anleitung erklärt **Schritt für Schritt**, wie ein neu identifiziertes Datenelement in eine bestehende oder neue Versorgungsphase aufgenommen wird. Es gibt **drei gleichwertige Wege** — wählen Sie den für Sie passenden (Vergleichstabelle: [`../CONTRIBUTING.md`](../CONTRIBUTING.md)):

- **🟢 Klinik-Spur · Issue (niederschwellig):** Sie befüllen ein Web-Formular auf GitHub. Das MI-Team übernimmt die technische Umsetzung. → **Abschnitt A** unten.
- **🟡 Klinik-Spur · Excel (viele Elemente, auch offline/Workshop):** Sie füllen eine Excel-Mappe aus; das MI-Team importiert sie automatisch. → **Abschnitt A2** unten.
- **🔵 MI-Spur · YAML (vollständig):** Sie editieren das YAML direkt, validieren lokal und öffnen einen Pull Request. → **Abschnitt B** unten.

Welcher Weg genutzt wurde, ist im PR-Template festgehalten — **alle drei** sind legitim. Vor der
Aufnahme prüft das MI-Team neue Kandidaten auf **Dubletten** (`scripts/check-duplicates.py` bzw.
Skill [`check-duplicate-data-element`](../skills/check-duplicate-data-element/SKILL.md)).

---

## A · Klinik-Spur (ohne YAML, ohne Git)

**Voraussetzung:** GitHub-Account (kostenfrei). Sonst nichts.

### Schritt A1 — Issue „Neues Datenelement vorschlagen" anlegen

Im Repository **„Issues" → „New Issue" → Vorlage „📋 Neues Datenelement vorschlagen"** wählen. Es öffnet sich ein Web-Formular mit Pflichtfeldern:

- **Phase** (Auswahlliste: Früherkennung / Konventioneller Einstieg / Diagnostik / Therapie / Nachsorge / Surveillance / Palliativ / Hausärztliche Versorgung / *neue Phase*) und optional eine **Kategorie** (Befund, Bildgebung, Assessment, …)
- **Bezeichnung (Deutsch)** — z. B. „Schluckbeschwerden (NRS)"
- **Klinische Definition** — Freitext, 1–3 Sätze
- **Tumorentität(en)** — NSCLC / SCLC / unspezifisch
- **Datentyp (laienverständlich)** — Auswahl: Ja/Nein, Skalenwert, Datum, Codierter Begriff, Freitext, Dosis, Verweis auf Dokument
- **Wann/wer erfasst es?** — Trigger + Frequenz + verantwortliche Rolle
- **Leitlinien-Bezug** — Quelle + Kapitel/Empfehlungs-Nummer (Pflicht!)
- **Optional:** Codierungs-Wunsch (SNOMED/LOINC/ICD), Beziehungen zu anderen Elementen, Hinweis auf MII/oBDS/MIO

### Schritt A2 — Triage durch MI-Team

Das MI-Team sichtet neue Issues (Label `needs-triage`) und weist sie zu; CODEOWNERS wirkt nur bei Pull Requests. Es prüft Vollständigkeit, fragt nach, sucht passende Codes (SNOMED/LOINC/ICD), legt Standard-Mappings fest.

### Schritt A3 — Konvertierung Issue → YAML → PR

Das MI-Team konvertiert das Issue in ein valides YAML (siehe §B), öffnet einen PR, **markiert die Klinik-Spur-Person als Reviewer:in für inhaltliche Bestätigung**. Sie reviewen den Klartext-Diff, geben „Approve". Fertig.

> **Aufwand für Klinik-Person: 10–20 min pro Element (Formular ausfüllen + späteres Approve im PR).** Kein YAML, kein `git`, keine CLI.

---

## A2 · Excel-Spur (ohne Git, viele Elemente)

**Voraussetzung:** Excel, LibreOffice Calc oder Numbers. Kein GitHub-Account nötig.

Ideal, wenn Sie **mehrere Datenelemente am Stück** erheben (z. B. in einem Stakeholder-Workshop)
oder lieber offline arbeiten.

### Schritt A2.1 — Vorlage holen

`templates/datenelement-erhebung.xlsx` herunterladen (siehe [`../templates/README.md`](../templates/README.md)).
Die Dropdown-Listen sind aus dem Schema erzeugt — Sie wählen also immer gültige Werte.

### Schritt A2.2 — Ausfüllen

- Blatt **»Anleitung«** lesen. Jedes Blatt hat oben eine **grau-kursive Beispielzeile**
  (lokale ID = `BEISPIEL`), die eine vollständige Erfassung zeigt und **beim Import ignoriert wird**
  (überschreiben oder löschen). Spalten-Erklärungen erscheinen als Kommentar in der Kopfzeile.
- Blatt **»Datenelemente«**: eine Zeile je Element; Pflichtspalten sind rosa hinterlegt und mit `*`
  markiert; Dropdowns nutzen. Vergeben Sie je Zeile eine kurze **lokale ID** (z. B. `DE-001`).
- Blatt **»Datennutzung«**: WO (System) · WER (Rolle) · WIE (Nutzung) — mehrere Zeilen je
  Datenelement, verknüpft über die lokale ID. Beispiel »Rauchstatus«: PVS · Hausärzt:in · erfasst;
  KIS · Onkolog:in · gelesen; Forschungs-DWH · Forscher:in · Forschung.
- Blatt **»Codes«** (optional): bekannte Codes je Element — **Terminologie-System** (SNOMED CT,
  LOINC, ICD-10-GM …) als Dropdown, dazu Code + Anzeigetext.
- Felder, die Sie nicht kennen (z. B. SNOMED-Codes, Standard-Mapping), dürfen leer bleiben.

### Schritt A2.3 — Abgeben

Mappe an `digital-health@tu-dresden.de` senden oder an ein GitHub-Issue anhängen.

### Schritt A2.4 — MI-Team: Import (technisch)

```bash
pip install openpyxl
python scripts/import-elicitation-workbook.py ausgefuellt.xlsx --validate   # -> elements/_incoming/*.yaml (Entwürfe)
python scripts/check-duplicates.py --candidates elements/_incoming/         # Dubletten prüfen
```

Die Entwürfe (`publication_status: AuthorDraft`) werden vom MI-Team um Codes/Mappings ergänzt,
dann nach `elements/<phase>/` verschoben und wie in §B per PR auf `dev` eingebracht.

> **Aufwand für Klinik-Person:** Mappe ausfüllen — kein `git`, kein YAML, keine CLI.

---

## B · MI-Spur (YAML + Git + PR)

**Voraussetzung:** Git-Grundlagen, Editor mit YAML-Highlighting (z. B. VS Code), Python ≥ 3.10.

### Schritt B1 — Repository klonen + Python-Umgebung einrichten

```bash
git clone https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements
cd mihub-lung-cancer-pathway-data-elements

# einmaliges Setup einer isolierten Python-Umgebung (.venv ist gitignored)
python3 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt      # pyyaml + jsonschema (+ openpyxl für die Excel-Vorlage)
```

Bei späteren Terminal-Sessions reicht `source .venv/bin/activate`.

### Schritt B2 — Branch anlegen

```bash
git checkout -b feat/<phase>/<elementName>
# Beispiel: git checkout -b feat/palliative/dysphagiaIntensity
```

### Schritt B3 — Vorlage kopieren

```bash
cp schemas/TEMPLATE.element.yaml elements/<phase>/<elementName>.yaml
```

`<phase>` ist der Ordner `screening`, `initial-entry`, `diagnostics`, `treatment`, `follow-up`, `surveillance`, `palliative`, `primary-care` (oder eine neue Phase, siehe §D).
`<elementName>` ist der camelCase-Name aus dem Schema-Pattern, z. B. `dysphagiaIntensity`.

Die **erste Zeile** der Vorlage nennt Status und KI-Nutzung; sie bleibt stehen. Fehlt sie oder ändert sich der Status, setzt
`python scripts/_marking.py` sie neu. `validate.py` meldet eine fehlende oder veraltete Zeile als Fehler.

### Schritt B4 — Felder befüllen

Pflichtfelder (Schema `required`, im CSV mit `*` markiert):

| Feld | Was eintragen |
| --- | --- |
| `id` | `mihub.lung.<phase>.<elementName>.v0.1` |
| `uuid` | mit `uuidgen` neu erzeugen (Konvention; das Schema erzwingt das Feld nicht, im CSV daher mit `+` markiert; `validate.py` prüft die Eindeutigkeit). Einmal vergeben, bleibt die `uuid` des Elements gleich — auch wenn sich Version und `id` ändern (siehe §C) |
| `name` | technischer camelCase-Name (identisch mit Dateiname ohne `.yaml`) |
| `label_de` | klinisch verständliche deutsche Bezeichnung |
| `definition_de` | semantische Definition (1–3 Sätze) |
| `phase` | `screening`, `initialentry`, `diagnostics`, `treatment`, `followup`, `surveillance`, `palliative` oder `primarycare` |
| `category` (optional) | klinische Kategorie aus dem Schema-Enum (z. B. `befund`, `bildgebung`, `assessment`; siehe `GLOSSARY.md` §20) |
| `datatype` | aus dem Schema-Enum (z. B. `integer`, `CodeableConcept`, `Quantity`) |
| `cardinality` | `0..1`, `1..1`, `0..*`, `1..*` |
| `iso13972_metadata.version_number` | `0.1.0` für Erstanlage |
| `iso13972_metadata.creation_date` | heutiges Datum, ISO-Format `YYYY-MM-DD` |
| `iso13972_metadata.publication_status` | `AuthorDraft` für Erstanlage |
| `iso13972_metadata.publisher` | `MiHUB Konsortium AP8` |
| `iso13972_metadata.language` | `[de]` — Sprache der Inhalte. `en` erst ergänzen, wenn die englischen Inhalte gepflegt sind (derzeit `label_en`; `validate.py` prüft das) |
| `schema_version` | `"2.1"` (Elemente nach `"2.0"` bleiben gültig) |
| `iso13972_metadata.authors` | Ihr Name bzw. die Arbeitsgruppe (bis Schema 1.x `provenance.created_by`) |

Empfohlene Felder (im CSV mit `+` markiert):

- `tumor_entity` (NSCLC und/oder SCLC; beide, wenn das Element nicht entitätsspezifisch ist)
- `value_set` mit mind. einem Beispiel-Coding (SNOMED CT bevorzugt; LOINC für Skalen; ICD-10-GM für Diagnosen); je Coding `role`: `concept` für den Code, der das Element bezeichnet, `value` für einen möglichen Wert (außerdem `encounter-type`, `document-class`, `reason`). `binding_strength` gilt für den Wertebereich (nur mit `uri` oder Codings der Rolle `value`), `concept_binding_strength` für den Code des Elements
- `standard_mappings` — mind. ein Eintrag (`fhir-mii-kds`, `fhir-r4-base`, `obds`, `kbv-mio`, `openehr-archetype`, …)
- `care_process`: `trigger`, `frequency` (`patterns`, bei `scheduled` zusätzlich `schedules` mit Quelle und Intervallen bzw. Zeitpunkten als ISO-8601-Dauer, z. B. `P3M`), `responsible_roles` (ids aus [`registry/roles.yaml`](../registry/roles.yaml)), optional `pathway_refs` (Schritt im BPMN-Modell)
- `care_process.data_flows[]` — **WO/WER/WIE**: je Eintrag `system` (PVS/KIS/…), `actor_roles` (ids aus `registry/roles.yaml`), `usage_type` (capture/read/…), optional `sector`/`mandatory`. Mehrere Einträge je Element (z. B. Hausarzt erfasst im PVS, Onkolog:in liest im KIS). Beispiel: `elements/follow-up/smokingStatus.yaml`.
- `evidence.guideline_references` mit mind. einer Quelle + Kapitel/Empfehlungs-Nr.; `source` ist die id aus [`registry/sources.yaml`](../registry/sources.yaml) (Titel, Version, URL und Evidenzskala stehen dort; eine neue Quelle wird zuerst dort eingetragen), `evidence_level` als `{value, scale}`
- `iso13972_metadata.type` (`observation`, `procedure`, `evaluation`, `plan`, `condition`, `medication`, `social`)

### Schritt B5 — Lokal validieren

```bash
python scripts/validate.py elements/<phase>/<elementName>.yaml
```

Ergebnis muss `OK` sein. Bei `FAIL` zeigt das Skript den Pfad und die Schema-Verletzung.

### Schritt B6 — Catalog regenerieren

```bash
python scripts/build-catalog.py
```

Aktualisiert alle generierten Sichten: `catalog/data-dictionary.csv` (flache Sicht) und ihren Markdown-Spiegel,
`catalog/codings.csv`, `catalog/mappings.csv`, `catalog/references.csv`, `catalog/statistics.md`, `catalog/README.md` und
`docs/phases-overview.md`. **Alle geänderten Dateien gehören in den Commit** — die CI bricht sonst ab.
Nur prüfen, ohne zu schreiben: `python scripts/build-catalog.py --check`.

### Schritt B6.5 — Dubletten prüfen

```bash
python scripts/check-duplicates.py --candidates elements/<phase>/<elementName>.yaml
```

### Schritt B6.6 — Codings an zwei Terminologieservern prüfen (optional, empfohlen)

```bash
python scripts/verify-terminology.py --base-url https://tx.fhir.de/fhir elements/<phase>/<elementName>.yaml
python scripts/verify-terminology.py --cert client.crt --key client.key elements/<phase>/<elementName>.yaml
```

Prüft jedes Coding per `$lookup` und zeigt nicht auffindbare/inaktive Codes sowie abweichende Anzeigetexte. Der erste Aufruf nutzt tx.fhir.de (HL7 Deutschland, öffentlich, ohne Zertifikat), der zweite den MII TermServ (mTLS; Zertifikat **nicht** ins Repo). Beide Läufe gehören zusammen (Querprüfung); ohne Zertifikat bitte im PR vermerken, dass der zweite fehlt. Konvention: `display` = Anzeigetext des Servers.

| Codesystem (Stand 2026-12-20) | tx.fhir.de | MII TermServ | tx.fhir.org (nur Suche) |
| --- | --- | --- | --- |
| SNOMED CT, LOINC, ATC | ja | ja | ja (SNOMED CT International, englisch) |
| ICD-10-GM, OPS | ja | ja | nein |
| KDL | ja (2026) | ja (2025; am 2026-11-25 nicht abrufbar) | nein |
| ICD-O-3 | unvollständig, `NOT-FOUND` ist hier kein Fehler | ja | unvollständig |
| ICF | nein | nein | ja, als `http://hl7.org/fhir/sid/icf` |
| RadLex, DICOM, NCIt, ICD-11 | nicht geprüft | nicht geprüft | ja |
| MedDRA | nein | nein | nein |

**Passenden Code suchen:** per `$expand` mit Suchwort, an tx.fhir.de auch auf Deutsch, an tx.fhir.org (HL7 International, öffentlich) auf Englisch:

```bash
curl -s -H 'Accept: application/fhir+json' 'https://tx.fhir.de/fhir/ValueSet/$expand?url=http%3A%2F%2Fsnomed.info%2Fsct%3Ffhir_vs&filter=Strahlenpneumonitis&activeOnly=true&displayLanguage=de&count=20'
curl -s -H 'Accept: application/fhir+json' 'https://tx.fhir.org/r4/ValueSet/$expand?url=http%3A%2F%2Fsnomed.info%2Fsct%3Ffhir_vs&filter=radiation%20pneumonitis&activeOnly=true&count=20'
```

Für LOINC `url=http%3A%2F%2Floinc.org%2Fvs`. Für ICF, RadLex oder DICOM an tx.fhir.org die Werteliste per `POST` mitschicken (`compose.include[].system`). Ein gefundener Code wird vor der Aufnahme an tx.fhir.de und am MII TermServ geprüft.

Die öffentlichen Server bitte schonend abfragen; tx.fhir.de ist laut Betreiber nicht für Massenabrufe gedacht.

Bei Einstufung `DUBLETTE`/`NAH-DUBLETTE`: bestehendes Element verfeinern statt neu anlegen; bei
`VERWANDT`: per `related_elements[]` verlinken — `target` ist die vollständige Element-ID
(z. B. `mihub.lung.followup.ctThoraxScan.v0.1`); `scripts/validate.py` prüft, dass das Ziel existiert.
(Heuristik — Letztentscheidung beim Menschen.)

### Schritt B7 — Commit & Push & PR (gegen `dev`)

```bash
git add elements/<phase>/<elementName>.yaml catalog/ docs/phases-overview.md
git commit -m "feat(<phase>): add <elementName> (Quelle: <LL>)"
git push -u origin feat/<phase>/<elementName>
```

Auf GitHub einen **Pull Request gegen den `dev`-Branch** öffnen (nicht `main`), PR-Template
ausfüllen, klinische:n Reviewer:in markieren. **`main`** ist die Release-Branch.

---

## C · Bestehendes Element ändern (Versionierung)

Jedes Element trägt eine SemVer-Version (`iso13972_metadata.version_number`, ISO 13972 Metadatum #8); das ID-Suffix
`v<major>.<minor>` entspricht immer Major und Minor dieser Version (`scripts/validate.py` prüft das). Bezugspunkt für einen
Versionssprung ist die **zuletzt veröffentlichte Fassung des Elements** (Git-Tag bzw. Zenodo-Archiv); mehrere Änderungen
zwischen zwei Katalog-Releases ergeben einen Sprung. Elemente, die noch in keinem Release enthalten waren, bleiben bei `0.1.0`.

| Änderung gegenüber der veröffentlichten Fassung | Entwurf (`0.x`, `AuthorDraft`/`CommitteeDraft`) | freigegeben (`≥ 1.0`) |
| --- | --- | --- |
| **nicht brechend:** Tippfehler; Präzisierung der Definition ohne Bedeutungsänderung; Quellen/Referenzen, Hinweise, `issues`, Standard-Mappings; Anzeigetexte; zusätzliche Codes; Codes korrigiert oder entfernt bei Bindung `example`/`preferred`/`extensible`; Kardinalität gelockert | **Patch** `0.1.0 → 0.1.1`, ID unverändert | **Patch** `1.0.0 → 1.0.1`, ID unverändert |
| **brechend:** Datentyp oder Einheit; Kardinalität eingeschränkt; Bindung verschärft; Codes entfernt oder ersetzt bei Bindung `required`; **Bedeutungsänderung** (ein nach der alten Definition erfasster Wert würde umgedeutet, unzulässig oder mehrdeutig) | **Minor** `0.1.x → 0.2.0`, ID-Suffix `v0.2`; frühere ID in `provenance.history[].id` | **Major** `1.x → 2.0.0`: neues Element mit ID `v2.0`; das alte bleibt als `Superseded` bestehen und wird mit `related_elements: [{relation: supersededBy, target: <neue Element-ID>}]` verlinkt |
| **Erstfreigabe** nach klinischem Review (`publication_status` ≥ `ApprovedForTesting`) | `→ 1.0.0`, ID `v1.0` | — |

Warum so: Im Entwurfsstadium (Major 0) sind brechende Änderungen nach SemVer ein Minor-Sprung; die ID ändert sich mit,
damit Daten, die gegen eine veröffentlichte Fassung erfasst wurden, eindeutig auf diese Fassung verweisen. Nicht brechende
Änderungen lassen die ID stabil. Ob eine geänderte Definition brechend ist, entscheidet die Frage „Würde ein bereits
erfasster Wert umgedeutet?“ — im Zweifel brechend.

**Welcher Schlüssel bleibt stabil?** `uuid` und `name` eines Elements bleiben über alle Patch- und Minor-Sprünge gleich und
werden nicht neu vergeben. Die `id` enthält die Version und wechselt bei brechenden Änderungen. Für Verweise, die über diese
Versionen hinweg gelten sollen (z. B. Fremdschlüssel in einer Datenbank), die `uuid` nehmen; für Verweise auf genau eine
Fassung die `id`. Die flache CSV führt beide. Ausnahme ist der Major-Sprung ab `1.0`: Der Nachfolger ist ein eigenes Element
mit eigener `uuid` und eigenem `name` (beide sind katalogweit eindeutig); die Verbindung läuft über
`related_elements` (`supersedes` / `supersededBy`).

Jeder Sprung wird in `provenance.history[]` festgehalten (Version, Datum, `changes[]` mit Datum und Änderung, Verweis auf
Audit-Log/PR); nicht brechende Änderungen innerhalb einer Version kommen als weiterer Eintrag in `changes[]`. Prüfläufe
stehen in `provenance.verification[]` (`run` = id aus [`registry/verification-runs.yaml`](../registry/verification-runs.yaml)). Beispiel: [`elements/surveillance/adverseEventCtcaeGrade.yaml`](../elements/surveillance/adverseEventCtcaeGrade.yaml).

---

## D · Neue Versorgungsphase aufnehmen

Wenn z. B. eine Phase „Rehabilitation" oder „Sektorenübergang" ergänzt werden soll, sind **zehn Stellen** zu ändern (Beispiel: PR „Phase `primarycare`", 2026-10):

1. `schemas/data-element.schema.json` — Enum `phase` ergänzen, ID-Pattern erweitern (ggf. `tumor_entity`).
2. `elements/<neue-phase>/` Ordner anlegen (bei zusammengesetzten Namen Ordner mit Bindestrich, Enum-Wert ohne: `primary-care` ↔ `primarycare`).
3. `scripts/build-catalog.py` — Konstante `PHASES` (Ordner, phase-Wert, Titel, Beschreibung) ergänzen; daraus entstehen `docs/phases-overview.md` und die Phasen-Tabellen in `catalog/statistics.md`.
4. `scripts/_elicitation.py` — `PHASE_LAYMEN` (Excel-Dropdown) ergänzen und `templates/datenelement-erhebung.xlsx` neu erzeugen.
5. `.github/ISSUE_TEMPLATE/new-data-element.yml` — Phase-Dropdown ergänzen.
6. `scripts/build-fhir-logical-models.py` — `PhasesCS` ergänzen (nur für die FSH-Ableitung).
7. `.github/CODEOWNERS` — Reviewer:in für die neue Phase eintragen.
8. `README.md`, `AGENTS.md`, `docs/methodology.md` §5 — Phasenlisten/Zähler aktualisieren.
9. `scripts/validate.py` (`PHASE_DIRS`) und `scripts/build-fhir-logical-models.py` (`phase_dir`) — Zuordnung Ordner ↔ Enum-Wert ergänzen, wenn der Ordnername vom Enum-Wert abweicht (sonst meldet `validate.py` „Ordner passt nicht zu phase“).
10. `schemas/TEMPLATE.element.yaml` — Phasenliste in `id` und `phase` ergänzen.

Schritt 1 ist die einzige Stelle, an der das Schema selbst betroffen ist — daher ist eine Phasen-Erweiterung eine **Minor-Schema-Version** (alle alten YAMLs bleiben gültig).

---

## E · Hilfsmittel & Tipps

- **VS Code mit YAML-Erweiterung:** Im YAML oben eine Zeile `# yaml-language-server: $schema=../../schemas/data-element.schema.json` ergänzen — VS Code zeigt dann Tooltips, Validierung in Echtzeit und Autocomplete für Enums.
- **Beispiel-Element als Vorlage:** Der einfachste Einstieg ist `cp elements/follow-up/smokingStatus.yaml elements/<phase>/<neu>.yaml` und dann anpassen — das Element ist „typisch" und enthält alle wichtigen Strukturen.
- **Codes nachschlagen:** SNOMED CT via [browser.ihtsdotools.org](https://browser.ihtsdotools.org/) (Edition: Germany), LOINC via [loinc.org/search](https://loinc.org/search/), ICD-10-GM via [BfArM](https://www.bfarm.de/DE/Kodiersysteme/Klassifikationen/ICD/ICD-10-GM/_node.html).
- **Bei Unsicherheit „extensible" wählen:** Das `binding_strength` `extensible` ist die robusteste Default-Wahl, wenn kein etabliertes ValueSet exakt passt.

---

## F · Was passiert, wenn ich es trotzdem nicht hinkriege?

→ Issue eröffnen mit der Klinik-Spur-Vorlage (§A). Das MI-Team übernimmt. Es ist **keine** Schande, die Klinik-Spur zu nutzen — sie ist explizit für klinische Expertise gedacht, nicht für YAML-Akrobatik.
