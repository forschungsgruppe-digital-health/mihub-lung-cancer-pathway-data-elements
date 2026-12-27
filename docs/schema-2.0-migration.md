# Schema 2.0 — Änderungen und Migration (2026-12-21)

Schema 2.0 setzt die Vorschläge aus der Schema-Prüfung um
([`docs/reviews/2026-12-21-schema-pruefung.md`](reviews/2026-12-21-schema-pruefung.md), Befunde 2.1–2.12).
Alle 112 Elemente wurden mit [`scripts/migrations/schema_2_0.py`](../scripts/migrations/schema_2_0.py) migriert.
Dabei wurde nur die Struktur geändert, kein Inhalt. Die Version der Elemente bleibt gleich. In
`provenance.history` steht je Element ein Eintrag zur Migration. Audit-Trail: [`audit-log.md`](audit-log.md) §32.

Neu ist das Pflichtfeld `schema_version: "2.0"`. Daran erkennen Werkzeuge, nach welcher Fassung ein Element
geschrieben ist.

**Schema 2.1 (2026-12-25):** Eine Neben-Version ohne Migration. Neu sind die Phase `initialentry` (Konventioneller
Einstieg, Ordner `elements/initial-entry/`) und vier Rollen der Früherkennung (`first-reader`, `second-reader`,
`reporting-physician`, `radiation-protection-responsible`). `schema_version` darf `"2.0"` oder `"2.1"` sein. Neue
Elemente tragen `"2.1"`, die 112 vorhandenen bleiben bei `"2.0"`. Audit-Trail: [`audit-log.md`](audit-log.md) §35.
Die Zahlen unten beschreiben den Stand der Migration vom 2026-12-21.

## 1 Verzeichnisse unter `registry/`

| Datei | Inhalt | Verweis aus den Elementen |
| --- | --- | --- |
| [`registry/sources.yaml`](../registry/sources.yaml) | 19 Quellen mit Kurzname, Titel, Version, Herausgeber, Typ, URL und Evidenzskala | `evidence.guideline_references[].source`, `care_process.frequency.schedules[].source` |
| [`registry/roles.yaml`](../registry/roles.yaml) | 29 Rollen mit deutscher Bezeichnung | `care_process.responsible_roles[]`, `care_process.data_flows[].actor_roles[]` (Schema-Enum) |
| [`registry/verification-runs.yaml`](../registry/verification-runs.yaml) | 13 Prüfläufe mit Datum, Methode und Bericht | `provenance.verification[].run` |

`scripts/validate.py` prüft, dass jeder Verweis auf einen Eintrag zeigt. Eine neue Quelle wird zuerst in
`sources.yaml` eingetragen, eine neue Rolle in `roles.yaml` und im Schema-Enum.

## 2 Feldänderungen

| Schema 1.x | Schema 2.0 | Befund |
| --- | --- | --- |
| `value_set.codings[]` ohne Rolle | Pflichtfeld `role`: `concept` (bezeichnet das Element), `value` (möglicher Wert), `encounter-type`, `document-class`, `reason` | 2.1 |
| `value_set.binding_strength` für alle Codes | `binding_strength` nur für den Wertebereich (Codes der Rolle `value` oder `uri`); neu `concept_binding_strength` für den Code des Elements (Rollen `concept`, `encounter-type`, `document-class`) | 2.1 |
| `care_process.frequency_pattern` (Freitext, z. B. `Q3M-Y1-Y2;Q6M-Y3-Y5`) | `care_process.frequency`: `patterns[]` (Enum) und bei `scheduled` die `schedules[]` mit Quelle, Abschnitt, Entität, Intervallen (`every`, `from`, `to`) oder Zeitpunkten (`at`, `at_optional`) als ISO-8601-Dauer; `notes` | 2.2 |
| `care_process.responsible_role` (Zeichenkette) | `responsible_roles[]` (ids aus `roles.yaml`, primär verantwortliche zuerst) und `role_notes` | 2.3 |
| `data_flows[].actor_role` (Zeichenkette) | `data_flows[].actor_roles[]` | 2.3 |
| — | `care_process.pathway_refs[]` (`model`, `element_id`, `label`): Verweis auf den BPMN-Schritt aus AP3; bei der Migration leer, seit v0.3 befüllt (306 von 320 Elementen, `audit-log.md` §39 und §41) | 2.4 |
| `provenance.history[]` mit `change` (alle Änderungen einer Version in einem Text) | `history[].changes[]` mit `date` und `change` je Änderung, `reference` je Version | 2.5 |
| `issues[]` als Texte | `issues[]` als Objekte: `id` (I1 …), `type`, `status` (`open`, `decided`, `wontfix`), `text`, `ref`, `raised`, `resolved`, `resolution` | 2.6 |
| `guideline_references[].source` (Name oder `andere`) und `version`, `url` je Angabe | `source` = id aus `sources.yaml`; Version und URL stehen dort (`url` im Element nur noch, wenn sie von der Quelle abweicht) | 2.7 |
| `evidence_level` (Text) | `evidence_level: {value, scale}`; Skala laut `sources.yaml` | 2.7 |
| `recommendation_grade: n/a`, `evidence_level: n/a` | Feld fehlt, wenn die Quelle nichts vergibt (307 Angaben) | 2.7 |
| `provenance.created_by` | entfällt; stand in allen Elementen gleichlautend in `iso13972_metadata.authors` | 2.8 |
| `provenance.git_commit` | entfällt; war in allen Elementen leer (die Fassung ergibt sich aus der Git-Historie) | 2.8 |
| `unit` | `units[]`; ergänzt bei ECOG (`{score}`) und `therapyLineNumber` (`1`) | 2.9 |
| `datatype: text` | entfällt; die vier Elemente haben jetzt `string` | 2.9 |
| — | `reference_targets[]` (Pflicht bei `datatype: Reference`, 10 Elemente), `cardinality_context` (optional) | 2.9 |
| `tumor_entity` mit `lung_cancer_any` | nur `NSCLC` und `SCLC`; `lung_cancer_any` (38 Elemente) wurde zu `[NSCLC, SCLC]` | 2.10 |
| wenige Regeln | Regeln im Schema: `binding_strength` nur mit Werten, `schedules` bei `scheduled`, `resolution` bei `decided`/`wontfix`, `reference_targets` bei `Reference`, `quote` nur bei den Quellen `mihub-erhebung-…` | 2.11 |
| `verification[]` mit Datum, Methode, Bericht je Element | `verification[]`: `run` (id aus `verification-runs.yaml`), `scope`, `result`, `notes` | 2.12 |

Unverändert bleiben `publisher`, `endorsing_authority`, `license` und `language` im Element (Entscheidung der
Maintainer:in); die Beschreibung von `license` im Schema wurde präzisiert.

## 3 Ergebnis der Migration

| Bereich | Ergebnis |
| --- | --- |
| Codings | 440: 207 `value`, 145 `concept`, 81 `document-class`, 5 `encounter-type`, 2 `reason` |
| Bindungsstärken | 43 Elemente mit `binding_strength`, 63 mit `concept_binding_strength`; bei 5 Elementen ohne Codes und ohne `uri` entfiel die Bindungsstärke (sie hatte keinen Gegenstand) |
| Frequenz | 112 Elemente mit Muster, 18 davon `scheduled` mit 40 Zeitplänen |
| Quellen | alle Quellenangaben verweisen auf `sources.yaml`; 54 Evidenzlevel mit Skala (27 Oxford 2011, 18 SIGN, 4 Oxford 2009, 4 GRADE, 1 AGIHO/ESCMID) |
| Offene Punkte | 160 Punkte, alle `open`; Art maschinell vorbelegt (76 mapping, 25 source, 25 terminology, 12 clinical, 9 scope, 8 modelling, 5 privacy) |
| Prüfläufe | 830 Einträge, die auf 13 Läufe verweisen |

Prüfung: Ein Abgleich mit dem Stand vor der Migration ergab keinen verlorenen Text (Definitionen, Hinweise,
Historie, offene Punkte, Verweise). Das Skript reproduziert den migrierten Bestand aus dem alten Stand exakt;
`python scripts/migrations/schema_2_0.py --check` meldet 0 zu migrierende Dateien.

### Im Review zu prüfen

- **Rolle je Coding:** maschinell nach Codesystem, semantischem SNOMED-Tag
  ([`schema_2_0_sct_tags.yaml`](../scripts/migrations/schema_2_0_sct_tags.yaml), von tx.fhir.org am 2026-12-21)
  und Datentyp vergeben; Ausnahmen je Element stehen in `ROLE_OVERRIDES` im Skript.
- **Art der offenen Punkte:** nach Stichwörtern vorbelegt.
- **Zeitpläne:** aus den Freitexten übersetzt; die ursprüngliche Lesart steht in `frequency.notes`, wo sie mehr
  sagt als die Struktur.

## 4 Was nicht migriert wurde

Die Entwürfe unter `docs/` (`docs/screening/entwuerfe/`, `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/`)
bleiben bei Schema 1.x. Sie werden nicht von der CI validiert. Wird ein Entwurf übernommen, wandelt ihn das
Skript um:

```bash
python scripts/migrations/schema_2_0.py pfad/zum/entwurf.yaml
```

Kennt das Skript eine Frequenz, Rolle oder Quelle nicht, bricht es mit einer Meldung ab. Dann die Zuordnung im
Skript (`FREQUENCY`, `ROLE_WORDS`, `source_id`) oder in `registry/` ergänzen.

Prüfberichte, Audit-Log und ältere Release-Notes beschreiben den Stand ihrer Zeit und verwenden die Feldnamen
aus Schema 1.x.

## 5 Angepasste Werkzeuge

| Werkzeug | Änderung |
| --- | --- |
| `scripts/validate.py` | prüft die Verweise auf `registry/` und die Eindeutigkeit der Issue-ids |
| `scripts/build-catalog.py` | Spalten `units`, `concept_binding_strength`, `frequency` und `responsible_roles` als Klartext (34 Spalten); `codings.csv` mit Spalte `role`; Version und URL der Quellen aus `sources.yaml` |
| `scripts/build-fhir-logical-models.py` | Logical Model mit Rolle je Coding, beiden Bindungsstärken, Frequenz, Rollen-Codes, Evidenzskala, strukturierten Issues; CodeSystem der Quellen aus `sources.yaml`; ohne `createdBy`, `gitCommit`, `lung_cancer_any`; SUSHI: 0 Fehler, 0 Warnungen |
| `scripts/import-elicitation-workbook.py`, `scripts/_elicitation.py` | Excel-Import erzeugt Entwürfe nach Schema 2.0 (seit 2026-12-25: 2.1); nicht zuordenbare Frequenzen, Rollen und Quellen landen als offene Punkte |
| `templates/datenelement-erhebung.xlsx` | neu erzeugt: Quellen und Rollen aus `registry/`, ohne `lung_cancer_any` und `n/a` |
| `scripts/check-license-privacy.py`, `scripts/verify-quotes.py` | erkennen die eigenen Erhebungen an den ids `mihub-erhebung-…` |
| `schemas/TEMPLATE.element.yaml`, `docs/howto-add-element.md` | auf Schema 2.0 umgestellt |
