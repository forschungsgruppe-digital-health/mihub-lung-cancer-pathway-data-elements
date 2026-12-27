# Audit-Log — Quellen-Verifikation und Iterations-Protokoll

Dieses Dokument bündelt zwei Audit-Funktionen:

1. **Quellen-Verifikation** der erhobenen Datenelemente gegen die zitierten Primärquellen — nachvollziehbar belegen, dass jede `evidence.guideline_references[]`-Angabe einem Belegtext in der zitierten Leitlinie / Onkopedia / OCP / Veröffentlichung entspricht (§§1–7).
2. **Iterations-Protokoll** der ausgeführten Pflege-Aktionen (Analyzer-/Validator-Läufe, Doku-Anpassungen, strukturelle Repository-Änderungen) — pro Iteration mit Datum, Auslöser, betroffenen Dateien und Verifikations-Ergebnissen (ab §8).

Beide Funktionen erfüllen gemeinsam die Audit-Pflicht aus `AGENTS.md` §3 und dienen als operative Evidenz menschlicher Aufsicht im Sinne der EU-AI-Act-Transparenzpflichten (siehe `AI_USAGE.md` §4).

Stand: 2026-12-27 · Iteration v0.3.0 (zuletzt Diagnostik und Therapie aufgenommen, §41) · **320 Datenelemente** (112 aus v0.2 + 63 neu, §35, + 145 neu, §41). Stand v0.2 (2026-12-21): 112 Datenelemente (51 aus v0.1 + 61 aus Klinik-Erhebungen und Leitlinien-Abgleich 2026-10; siehe §13). Historischer Stand v0.1 (2026-05-04): 51 Datenelemente (44 Erhebungs- + 7 Ergebnis-Artefakte).

## 1 Vorgehen

Für jedes Element wurde:

1. die zitierte Quelle geöffnet (PDF im Wissensbestand bzw. Onkopedia online),
2. die zitierte Sektion / Empfehlungs-Nr. / Tabelle aufgesucht,
3. der Belegtext mit der `definition_de` und dem `value_set`/`care_process` abgeglichen,
4. bei Abweichung die Quelle korrigiert oder ergänzt.

## 2 Ergebnisse je Phase

### Phase „Onkologische Nachsorge" (`elements/follow-up/`)

| Element | Quelle | Belegtext (Zitat-Eigenanteil) | Status |
| --- | --- | --- | --- |
| `structuredFollowUpPlan` | S3-LL Lung 4.0, Empf. 16.1 (EK) | „Nach Abschluss einer multimodalen Therapie ... sollte für jeden Patienten ein strukturierter Nachsorgeplan erstellt werden ... geeignet, Rezidive, Zweitkarzinome, Komplikationen ... zu erkennen." | belegt |
| `firstFollowUpVisitDate` | S3-LL Lung 4.0, Empf. 16.4 (EK) + 16.5 (B, 1a) | „Erste klinische Vorstellung nach Abschluss der Strahlentherapie soll innerhalb von 8 Wochen erfolgen." | belegt |
| `followUpInterval` | S3-LL Lung 4.0, Empf. 16.7 (EK) + Onkopedia NSCLC Tab. 12 + SCLC Tab. 9 | „in den ersten 2 Jahren vierteljährlich (alle 3 Monate), ab dem 3. Jahr halbjährlich ... nach 5 Jahren in ein Screeningprogramm" | belegt |
| `ctThoraxScan` | S3-LL Lung 4.0, Tab. 42 + Empf. 16.6 (A, 1a) | „Nach lokal ablativer Therapie des NSCLC im Stadium III soll zum Ausschluss einer Progression ein CT-Thorax durchgeführt werden" | belegt |
| `brainMriHighRisk` | S3-LL Lung 4.0, Empf. 16.8 (EK) + Onkopedia SCLC Tab. 9 | „Bei Hochrisikopatienten (z.B. EGF-R+, ALK+, ROS-1+, Adenokarzinome mit Stadium III) sollte ... regelmäßig ein Schädel-MRT durchgeführt werden." | belegt |
| `pulmonaryFunctionTest` | S3-LL Lung 4.0, Tab. 42 + Onkopedia NSCLC | „Lungenfunktionsprüfung, CO-Diffusionskapazität: Lungenfunktionseinschränkung, Pneumonitis." | belegt |
| `postTherapyComplication` | S3-LL Lung 4.0, Empf. 16.4/16.5 + Kap. 16.3.1 | „posttherapeutische Komplikationen ... erfasst und behandelt werden ... Pneumonitis, Ösophagitis, Strahlenfibrose ..." | belegt |
| `recurrenceOrSecondPrimary` | S3-LL Lung 4.0, Empf. 16.1 + Kap. 16.3.4 | „Rezidive, Zweitkarzinome, Komplikationen ... zu erkennen." | belegt |
| `smokingStatus` | S3-LL Lung 4.0, Empf. 16.3 (B, 2b) + S3-LL Tabakentw. | „Patienten mit Lungenkarzinom sollten nachhaltig motiviert werden, mit dem Tabakrauchen aufzuhören." | belegt |
| `tobaccoCessationCounselling` | S3-LL Lung 4.0, Empf. 16.3 (B) + S3-LL Tabakentw. | „Zur Unterstützung sollten die Patienten wirksame Hilfen zur Raucherentwöhnung erhalten." | belegt |
| `ecogPerformanceStatus` | **korrigiert** — neu: Onkopedia NSCLC Kap. 5.6 (Allgemeinzustand und Komorbidität) + S3-LL Palliativ Tab. 6 | „Der individuelle Allgemeinzustand wird in der Onkologie üblicherweise mit dem ECOG Performance Score (PS) angegeben." | korrigiert |
| `psychoOncologyReferral` | S3-LL Lung 4.0, Empf. 16.1 (EK) | „Bedarf an Psychoonkologie und Sozialberatung zu erkennen" | belegt |
| `distressThermometerScore` | S3-LL Palliativ Tab. 6 + OCP Principle 4 | „Distress-Thermometer mit Problemliste" | belegt |
| `survivorshipCarePlan` | AG LONKO; Klein 2026 | „Anamnese, Abschlussstatus, Epikrise, Spätfolgen, weiteres Prozedere, Diagnostik, Format" | belegt |

### Phase „Verlaufsbeobachtung / Surveillance" (`elements/surveillance/`)

| Element | Quelle | Status |
| --- | --- | --- |
| `systemicTherapyRegimen` | S3-LL Lung Empf. 16.9 + Onkopedia NSCLC Kap. 6 | belegt |
| `therapyLineNumber` | S3-LL Lung Kap. 16.1 (real-world vs. Studie) | belegt |
| `recistResponse` | S3-LL Lung Empf. 16.9 | belegt; **mCODE-Mapping ergänzt** (`CancerDiseaseStatus`) |
| `restagingImagingDate` | S3-LL Lung Empf. 16.9 | belegt |
| `adverseEventCtcae` | S3-LL Lung Empf. 16.9 | belegt |
| `immuneRelatedAdverseEvent` | S3-LL Lung Kap. 16.3.1 | belegt |
| `brainMriUnderTherapy` | S3-LL Lung Kap. 16.3.4 (NSCLC EGFR/ALK/ROS1; SCLC ED Watch-and-Wait, japanische Studie) | belegt |
| `patientReportedSymptomWeb` | Onkopedia NSCLC Kap. 8.2 (Denis 2017) | belegt |
| `qolEortcQlqC30` | **erweitert** — neu: OCP Step 5.4.1 + S3-LL Palliativ Tab. 9 (EORTC QLQ-C15-Pal) als zusätzliche Belege; S3-LL Lung Kap. 16.6 (Forschungsbedarf) zur Einordnung | korrigiert |
| `earlyPalliativeReferral` | S3-LL Palliativ Kap. 5.5 (Gleichzeitigkeit) + OCP Step 6 | belegt |
| `ecogPerformanceStatusSurveillance` | S3-LL Lung Empf. 16.9 | belegt |
| `weightChangePercent` | OCP Section 5.4 (malnutrition) | belegt |
| `molecularRetestingCtdna` | OCP Step 6.1 (re-biopsy / ctDNA) | belegt |

### Phase „Palliativversorgung" (`elements/palliative/`)

| Element | Quelle | Status |
| --- | --- | --- |
| `palliativeCareTier` | S3-LL Palliativ Kap. 5.4 (PBP/APV/SPV) | belegt |
| `complexityLevel` | S3-LL Palliativ Kap. 5.3 + Tab. 6 | belegt |
| `illnessPhase` | S3-LL Palliativ Kap. 5.3 + Tab. 6 (stabil/instabil/verschlechternd/sterbend) | belegt |
| `functionalStatus` | S3-LL Palliativ Tab. 6 (AKPS, ECOG, ADL, Barthel) | belegt |
| `symptomAssessmentInstrument` | S3-LL Palliativ Tab. 6 (MIDOS2, ESAS-r, IPOS, POS, Distress-Thermometer) | belegt |
| `dyspneaIntensityNrs` | S3-LL Palliativ Empf. 9.1 (A) + Tab. 9 (Dimensionen Atemnot) | belegt |
| `painIntensityNrs` | **klargestellt** — Kap. 10.2 als Hauptbeleg (Selbsteinschätzung NRS); Empf. 10.1 (A) explizit als Sonderfall Fremdeinschätzung getrennt | korrigiert |
| `painType` | S3-LL Palliativ Kap. 10.2 (Basisdiagnostik Schmerz) | belegt |
| `opioidDailyOmme` | S3-LL Palliativ Kap. 10.4 + 10.6 | belegt |
| `phq9DepressionScore` | S3-LL Palliativ Kap. 18.3 | belegt |
| `anxietyHadsScore` | S3-LL Palliativ Kap. 17.2 | belegt |
| `advanceCarePlanning` | S3-LL Palliativ Kap. 6.5 | belegt |
| `wishToDie` | S3-LL Palliativ Kap. 20.3 | belegt |
| `dyingPhaseDiagnosed` | S3-LL Palliativ Kap. 21.2 | belegt |
| `caregiverBurden` | S3-LL Palliativ Kap. 7.4 + Tab. 6 | belegt |
| `spiritualNeedsAssessment` | S3-LL Palliativ Kap. 19.3 + 19.5 | belegt |
| `advanceDirectiveDocument` | S3-LL Palliativ Kap. 6.5 | belegt |

## 3 Korrekturen v0.1 → v0.1.1

Drei Elemente wurden präzisiert (bei sonst unverändertem Inhalt — daher Patch-Version):

1. **`ecogPerformanceStatus.yaml` (followup)** — Hauptbeleg auf Onkopedia NSCLC Kap. 5.6 *Allgemeinzustand und Komorbidität* umgestellt; S3-LL Palliativ Tab. 6 als sekundärer Beleg behalten.
2. **`qolEortcQlqC30.yaml` (surveillance)** — OCP Step 5.4.1 und S3-LL Palliativ Tab. 9 (EORTC QLQ-C15-Pal) als Hauptbelege ergänzt; S3-LL Lung Kap. 16.6 (Forschungsbedarf) bleibt zur Einordnung.
3. **`painIntensityNrs.yaml` (palliative)** — Trennung der zwei Sachverhalte: §10.2 für Selbsteinschätzung NRS (Statement); Empf. 10.1 (A) ausdrücklich als Sonderfall „Fremdeinschätzung bei kognitiver/körperlicher Einschränkung".

Außerdem wurde **`recistResponse.yaml` (surveillance)** im Rahmen der Standards-Recherche um Multi-Standard-Mappings ergänzt (`obds`, `fhir-mii-kds`, `mcode`, `omop-cdm`).

## 4 v0.1.2 — Audit Ergebnisartefakte (Result-Datenelemente)

Audit entlang Akteur/Ziel-Achse identifizierte sieben Lücken bei Ergebnisartefakten — die zugehörigen Prozeduren waren erfasst, das Ergebnis fehlte. Sieben neue Datenelemente wurden ergänzt (Schema unverändert):

| Neu | Phase | Datentyp | Begründung |
| --- | --- | --- | --- |
| `ctThoraxFinding` | followup | CodeableConcept | Befundkategorie zum CT Thorax (stable / recurrent / second primary / inconclusive) |
| `brainMriFinding` | followup | CodeableConcept | Befundkategorie zur Schädel-MRT (Hirnmet vorhanden / stabil / kein Befund / unklar) |
| `fev1PercentPredicted` | followup | decimal % | FEV1 als % vom Soll — Ergebnis der Lungenfunktionsprüfung |
| `dlcoPercentPredicted` | followup | decimal % | DLCO als % vom Soll — Pneumonitis-Marker |
| `molecularResistanceFinding` | surveillance | CodeableConcept | Resistenz-Mutation (T790M, KRAS G12C u. a.) — Ergebnis ctDNA/Re-Biopsie |
| `adverseEventCtcaeGrade` | surveillance | integer 1–5 | CTCAE-Grad zum Adverse Event |
| `caregiverBurdenScore` | palliative | integer | Score-Wert zum Instrument (Zarit ZBI 0–88) |

Alle ergänzenden Elemente verlinken via `related_elements: specializes` zum jeweiligen prozeduralen Element.

## 5 Codings-Verifikation (v0.1.2)

Stichproben-Audit der SNOMED-CT- und LOINC-Codes; eine Korrektur und eine Display-Verfeinerung notwendig:

| Element | Befund | Aktion |
| --- | --- | --- |
| `fev1PercentPredicted` | SNOMED 50834005 ist *Forced vital capacity* (FVC), **nicht FEV1** | Code korrigiert auf SNOMED **59328004** *Forced expired volume in 1 second (observable entity)* |
| `ctThoraxFinding` | LOINC 59776-5 — Display war "Procedure findings Document"; korrekt ist "Procedure findings Narrative" | Display-String korrigiert |
| `adverseEventCtcaeGrade` | SNOMED 442452003 *Life threatening severity (qualifier value)* — verifiziert | OK |
| Übrige SNOMED-/LOINC-Codings (44 vorhandene + 5 neue) | nicht stichprobenweise verifiziert; im Augenmaß plausibel, da aus etablierten Standardrefsets | **offen** — vollständige Terminologie-Server-Validierung in nachfolgender Iteration |

**Methodischer Hinweis:** Eine vollständige Code-Validierung (alle 75+ Codings) braucht einen aktiven SNOMED-CT-Browser (Snowstorm/IHTSDO) bzw. LOINC-Lookup. In der aktuellen Iteration wurden nur die hochrisikoreichen oder neu hinzugefügten Codes punktuell verifiziert. Die im YAML notierten Codes sind als Author-Draft-Vorschläge zu betrachten und im klinischen Review zu validieren.

## 6 v0.1.3 — KDL-Mapping (Klinische Dokumentenklassen-Liste)

KDL ist seit 01.01.2024 verbindlich für die einheitliche Klassifikation klinischer Dokumente in Deutschland (DVMD; OID `urn:oid:1.2.276.0.76.5.451`; gematik TI-Terminologie). Sie ist nicht für jedes Datenelement sinnvoll — nur dort, wo das Element ein Dokument *ist* oder klar in einem typisierten Bericht *enthalten ist*.

**20 Datenelemente erhielten ein zusätzliches `kdl`-Coding** in `value_set.codings[]` neben den bestehenden SNOMED/LOINC/ICD-Codings. Schema unverändert.

| KDL-Code | Bezeichnung | Anzahl Elemente | Beispiel-Element |
| --- | --- | --- | --- |
| `DG020103` | — | 3 | `ctThoraxFinding` |
| `DG020107` | — | 3 | `brainMriFinding` |
| `DG060108` | — | 3 | `fev1PercentPredicted` |
| `PT130102` | — | 2 | `molecularResistanceFinding` |
| `AD060106` | Tumorkonferenzprotokoll | 2 | `recistResponse` |
| `SD150101` | — | 2 | `survivorshipCarePlan` |
| `AM160104` | — | 1 | `advanceDirectiveDocument` |
| `SD110105` | — | 3 | `palliativeCareTier` |
| `VL010103` | — | 1 | `painIntensityNrs` |

**Quellen:**

- DVMD KDL 2024: <https://simplifier.net/kdl>
- gematik TI-Terminologie KDL CodeSystem 2024: <https://gemspec.gematik.de/ig/fhir/terminology/1.0.5/CodeSystem-kdl-cs-2024.html>
- Implementierungsleitfaden: <https://simplifier.net/guide/KDL-Implementierungsleitfaden-2024/>

Der KDL-Code spielt im FHIR-Mapping in `DocumentReference.type` bzw. `Composition.type` und ist die offizielle DE-Konvention für IHE XDS classCode. Damit ist die `ihe-xds`-Mapping-Brücke implizit etabliert.

**Wichtig — KDL und FHIR-Resource-Trennung:** Bei Datenelementen, die *Werte* in einem Dokument sind (z. B. FEV1-Wert im Lungenfunktionsbefund), bezieht sich der KDL-Code auf das *enthaltende Dokument*. Im FHIR-Mapping wird der KDL-Code dort als `DocumentReference.type` gesetzt, während der FEV1-Wert selbst eine `Observation` mit LOINC `20150-9` ist. Diese Mehrebenenlogik ist im Logical Model durch das Coexistieren mehrerer Codings im selben `value_set.codings[]`-Array sauber abgebildet.

## 7 v0.1.4 — ICD-O-3 + ICF aufgenommen, Bestandselemente geprüft

Auf explizite Nachfrage zur Klassifikations-Abdeckung wurden zwei zusätzliche Coding-Systeme registriert und punktuell auf passende Bestandselemente angewendet:

### Neu registriert (in `scripts/build-fhir-logical-models.py` SYSTEM_URL)

| System | Kanonische URL | Begründung |
| --- | --- | --- |
| `icd-o-3` | `urn:oid:2.16.840.1.113883.6.43.1` | Onkologische Histologie/Topographie. **Pflicht im oBDS** für Tumor-Histologie (M-Codes) und Topographie (T-Codes). |
| `icf` | `http://fhir.de/CodeSystem/bfarm/icf` | Funktion / Aktivität / Partizipation. Anwendbar bei Funktions- und Symptom-Elementen. |

**Nicht aufgenommen:** ICD-11 — in DE nicht produktiv (oBDS bleibt mittelfristig auf ICD-10/ICD-O-3); aktuelle Aufnahme würde Verwirrung erzeugen.

### Bindings auf Bestandselemente (Auswahl-Logik: nur direkte fachliche Anwendbarkeit)

| Element | Phase | Neu ergänzte Codings |
| --- | --- | --- |
| `recurrenceOrSecondPrimary` | followup | ICD-O-3 M-Codes 8140/3 (Adeno), 8070/3 (Plattenepithel), 8041/3 (Kleinzeller), 8012/3 (Großzelliges); ICD-O-3 T-Code C34.9 (Topographie) |
| `functionalStatus` | palliative | ICF d4, d5 |
| `dyspneaIntensityNrs` | palliative | ICF b440 |
| `painIntensityNrs` | palliative | ICF b280 |
| `dyingPhaseDiagnosed` | palliative | ICD-10-GM Z51.5 (Palliativbehandlung) |
| `palliativeCareTier` | palliative | ICD-10-GM Z51.5 (Palliativbehandlung) |
| `tobaccoCessationCounselling` | followup | ICD-10-GM Z71.6 (Beratung bei Tabakkonsum) |

### Bewusst nicht aufgenommen

- `painType` (nozizeptiv/neuropathisch): ICD-10-GM-Diagnosen (M79.2, R52, F45.4) wären semantisch ein anderes Konzept (Diagnose vs. Klassifikation des Schmerztyps).
- `phq9DepressionScore`: PHQ-9 ist Score-Wert, nicht F32-Diagnose; ICD-10-GM nicht direkt anwendbar.
- ECOG/Karnofsky/Barthel: keine direkten ICF-Codes verfügbar.
- Symptom-/PROM-Elemente ohne direkten ICF-Bezug: keine künstlichen Mappings.

### Auswirkung auf Schema und Pipeline

- **Schema unverändert** (Felder bleiben gleich; `value_set.codings.system` ist `string`, nicht enum-restringiert).
- `SYSTEM_URL` im FSH-Generator erweitert; alle FSH-Instances tragen die korrekten kanonischen URLs.
- CSV + Markdown-Mirror neu erzeugt.

## 8 v0.1.5 — Analyzer-Lauf gegen LL Lungenkarzinom v5.01 (Konsultationsfassung)

**Lauf:** `data-element-analyzer` (`.claude/agents/data-element-analyzer.md`) · **Eingabe:** S3-LL Lungenkarzinom Langversion 5.01, Konsultationsfassung 04/2026 (AWMF 020-007OL, Kommentarfrist bis 2026-05-02) · **Datum:** 2026-05-05.

**Aktualitäts-Check:** v5.01 ist die aktuelle Konsultationsfassung; KDL/mCODE/oBDS unverändert seit letztem Lauf.

### Identifizierte Änderungen — User-Konsultation pro Element

| Element-ID(s) | Quelle (LL v5.01) | Vorschlag | User-Entscheidung |
| --- | --- | --- | --- |
| `structuredFollowUpPlan`, `firstFollowUpVisitDate`, `followUpInterval`, `brainMriHighRisk`, `postTherapyComplication`, `recurrenceOrSecondPrimary`, `restagingImagingDate`, `recistResponse` | Empf. 16.1, 16.4, 16.7, 16.8, 16.9 — geprüft/modifiziert 2025; **Aufwertung EK → B** | `recommendation_grade: EK → B` | **angenommen** — alle 8 Elemente updaten |
| 14 Elemente mit `evidence.guideline_references.source = S3-LL Lungenkarzinom` | LL-Versionssprung v4.0 → v5.01 | `version: "4.0 (April 2025)" → "5.01 (Konsultationsfassung 04/2026)"` | **angenommen** — auf v5.01 (Konsultationsfassung) aktualisieren |
| `smokingStatus` | Empf. 4.1 v5.01 modifiziert: aktives Rauchen + E-Zigarette + Passivrauch | Definition erweitern; Codings ergänzen: SNOMED 722497008 (Vaping), 43381005 (Passive smoker) | **angenommen** — Definition + Codings erweitern |
| `tobaccoCessationCounselling` | Empf. 4.3/4.4 v5.01: ABC-Schema + DiGA + pharmakologische Therapie | Definition erweitern; Coding SNOMED 386516008 (Brief intervention); Hinweis auf DiGA in `instruction_de` | **angenommen** — Codings + Definition erweitern |
| `earlyPalliativeReferral` | Empf. 8.6 v5.01 modifiziert 2026: standardisiertes Symptomassessment + frühzeitige Palliativberatung | Definition erweitern; `related_elements: dependsOn → symptomAssessmentInstrument` | **angenommen** — Definition + related_elements |
| (kein Element) | Empf. 4.5 NEU 2026: Tabakentwöhnung im LDCT-Screening (opt-out) | Hinweis-Eintrag — Element wird bei Befüllung Phase `screening` berücksichtigt | **angenommen** — Audit-Hinweis, keine Element-Anlage in v0.1 |

### Delegation an Validator-Agent

Die eigentlichen Schreib-Operationen wurden gemäß §6 der Analyzer-Agent-Spec **an den `data-element-validator`-Agenten delegiert**. Dieser führt aus:

1. Patch der 14+ YAMLs (recommendation_grade-Updates, evidence.version-Bump, Codings-Erweiterungen smokingStatus + tobaccoCessationCounselling, earlyPalliativeReferral-Definition + related_elements)
2. Schema-Validierung
3. Codings-Re-Verifikation (insbesondere SNOMED 722497008, 43381005, 386516008)
4. CSV + Markdown-Mirror regenerieren
5. FHIR Logical Model regenerieren
6. Methodology §7 Iterations-Log: Eintrag „v0.1 LL-v5.01-Sync"
7. README Quellen-Liste: v5.01-Erwähnung
8. Audit-Eintrag-Erweiterung in diesem Abschnitt mit Validator-Lauf-Details

### Validator-Lauf-Ergebnisse (Datum 2026-05-05)

| Aktion | Anzahl | Details |
| --- | --- | --- |
| `recommendation_grade: EK → B` | 7 Elemente | structuredFollowUpPlan, followUpInterval, brainMriHighRisk, recurrenceOrSecondPrimary, restagingImagingDate, recistResponse, ctThoraxFinding |
| `evidence.guideline_references[].version` v4.0 → v5.01 | 25 Elemente | alle YAMLs, die `S3-LL Lungenkarzinom` referenzieren |
| `section`-Text rewrite | 6 Elemente | „(EK)" → „(B, geprüft 2025)" / „(B, modifiziert 2025)" für die aufgewerteten Empfehlungen |
| `smokingStatus.definition_de` | 1 Element | Erweiterung um E-Zigarette + Passivrauchexposition |
| `smokingStatus.value_set.codings` | 1 Element | +SNOMED 722498003 (Smokes electronic cigarettes), +SNOMED 43381005 (Passive smoker) |
| `tobaccoCessationCounselling.definition_de` | 1 Element | Erweiterung um ABC-Schema + DiGA |
| `tobaccoCessationCounselling.value_set.codings` | 1 Element | +SNOMED 386516008 (Tobacco use cessation education) |
| `tobaccoCessationCounselling.instruction_de` | 1 Element | DiGA-Hinweis (BfArM-DiGA-Verzeichnis) |
| `earlyPalliativeReferral.definition_de` | 1 Element | Erweiterung um „standardisiertes Symptomassessment regelmäßig" |
| `earlyPalliativeReferral.related_elements` | 1 Element | dependsOn → symptomAssessmentInstrument |
| Schema-Validierung | 51/51 OK | nach allen Patches |
| `catalog/data-dictionary.csv` + `data-dictionary.md` | regeneriert | 51 Zeilen |
| `derived/fhir-logical-model/` (FSH) | regeneriert | Logical Model + 51 Instances |
| `README.md` §6 Quellenbasis | aktualisiert | Eintrag jetzt v5.01-Konsultationsfassung statt v4.0 |
| `docs/methodology.md` §7 Iterations-Log | aktualisiert | neue Zeile „v0.1 LL-v5.01-Sync (Analyzer + Validator)" |
| `docs/methodology.md` §9 Quellen | aktualisiert | Lungenkarzinom-Eintrag auf v5.01 umgeschrieben mit Hinweis auf Tab. 48 (Übersicht der Änderungen) |

**Codings-Verifikations-Hinweis:** Die neu hinzugefügten SNOMED-Codes (722498003, 43381005, 386516008) wurden via `WebSearch` im SNOMED-Browser-Ökosystem geprüft. Codes 722498003 und 43381005 sind in HL7-FHIR-US-Core-ValueSets sowie ISP-Coding-Empfehlungen referenziert (plausibel). 386516008 ist als „Tobacco use cessation education" geläufig. Eine **vollständige Terminologie-Server-Validierung** (Snowstorm/IHTSDO) bleibt im klinischen Review nachzuholen.

### Hinweise zur Konsultationsfassung

- v5.01 ist **nicht final** — Kommentarfrist bis 2026-05-02. Die Quellenangabe `(Konsultationsfassung 04/2026)` macht das transparent.
- Erneuter Analyzer-Lauf nach Veröffentlichung der finalen v5 ist empfohlen — insbesondere zur Prüfung, ob Empf. 4.5 (Screening + Tabakentwöhnung) zusammen mit der Phase `screening` befüllt wird.
- Empfehlungsnummern in v5.01 haben sich teilweise verschoben (z. B. 8.11→8.10) — semantisch wurde die Empfehlung erhalten; Sektion-Referenzen bleiben gültig, sind aber im Validator-Lauf zu prüfen.

## 9 v0.1.6 — README-Neufassung (Projektkontext-Anpassung)

Datum: 2026-05-06 · Auslöser: Nutzer-Anweisung zur Angleichung an die README-Struktur des Schwester-Repositorys [`mihub-lung-cancer-pathway`](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway) und Auswertung des MiHUB-Projektantrags (`MiHUB_final.pdf`).

### 9.1 Geänderte Datei

| Datei | Änderungs-Typ | Begründung |
| --- | --- | --- |
| `README.md` | Komplettüberarbeitung | Strukturelle Angleichung an das Pathway-Repo; explizite Verankerung im MiHUB-Projektantrag (drei strategische Use Cases, Palliativ-Anchor in AP3/AP7/AP8); Entfernung aller schnell veraltenden „Bezug zu diesem Repository"-Inhalte (konkrete Element-Listen, Phasen-Stückzahlen, hartcodierte YAML-Pfade) |
| `README.proposal.md` | gelöscht | Zwischenstand für Review; nach Freigabe in `README.md` übernommen |

### 9.2 Inhaltliche Verifikation gegen MiHUB-Projektantrag (`MiHUB_final.pdf`, 61 S.)

| Aussage in der README | Antrags-Beleg |
| --- | --- |
| Drei strategische Use Cases | §3 Overall Objectives: „Prevention/Lung Cancer Screening, Cooperative Cancer Care (including palliative care), Follow-up/Long-Term Survivors (including palliative care)" |
| Palliativversorgung in AP7 (kooperativ) | §8.8 WP7: „patients in **advanced and palliative** lung cancer care"; Task 7.2 „palliative care requirements"; Task 7.3 „focusing on palliative care" |
| Palliativversorgung in AP8 (Nachsorge) | Abbildung 1: „Aftercare > Palliative Care"; §8.9 Task 8.1 „through stakeholder workshops (with WP9)" |
| Palliativversorgung als Phase im AP3-Pfad | §8.4 WP3: Pfad umfasst „screening, treatment, follow-up, **palliative**, and primary care" |
| Konsortialpartner | §1.2: TUD/ZMI · MUL Carl Thiem Cottbus · Klinikum Chemnitz · HSMW Mittweida |
| Cross-Hub Use Case Lungenkrebs | §8.1 + Abbildung 1: „Cross-Hub Use Case: Digital Support in Complex Patient Journeys — Lung Cancer" |
| Deliverables D6.2, D7.1–7.3, D8.1–8.5 | §§8.7–8.9 entsprechend; Fälligkeiten verifiziert (M9, M12, M24, M32, M36) |
| AP9-Klammer (User-Centered Design / ISO 9241-210) | §8.10 WP9; AP8 Task 8.1 „with WP9" |

### 9.3 Bewusst nicht aus dem Antrag übernommen

- **Förderkennzeichen `01ZZ2506A`** — im Antrag nicht enthalten (wird erst nach Bewilligung vergeben). Aus dem Pathway-Repo-README übernommen; Bestätigung durch das Konsortium ausstehend.
- **Repo-Name** — als Platzhalter `<repo-name>` belassen, da der finale Repo-Name auf der MiHUB-GitHub-Organisation noch nicht festgelegt ist.

### 9.4 Wartungs-Hinweis

Die README ist nun bewusst **frei von zustandsabhängigen Inhalten** (Element-Anzahl, Phasen-Stückzahlen, konkrete YAML-Beispielpfade, einzelne Score-Namen pro AP). Aktuelle Element-Bestände finden Reviewer:innen über die generierten Sichten:

- `docs/phases-overview.md` (lesefreundlich, autogeneriert)
- `catalog/data-dictionary.csv` und `.md` (vollständig, autogeneriert)

Damit reduziert sich der README-Pflegebedarf bei künftigen Datenelement-Änderungen auf null — Updates fließen automatisch in die generierten Sichten.

## 10 v0.1.7 — Audit-Log-Rename + neuer Sub-Agent `ai-usage-curator`

Datum: 2026-05-06 · Auslöser: Nutzer-Anweisungen zur Begriffsangleichung und zur Separation of Concerns für KI-Nutzungs-Disklosure.

### 10.1 Rename `verification-log.md` → `audit-log.md`

| Aktion | Anzahl Treffer |
| --- | --- |
| Datei umbenannt | 1 (`docs/verification-log.md` → `docs/audit-log.md`) |
| Referenz-Updates in 8 Dateien | `README.md`, `AGENTS.md`, `DISCLAIMER.md`, `GLOSSARY.md`, `AI_USAGE.proposal.md`, `docs/methodology.md`, `.claude/agents/data-element-analyzer.md`, `.claude/agents/data-element-validator.md` |
| H1-Überschrift angepasst | „Quellen-Verifikation — Stichprobenprotokoll" → „Audit-Log — Quellen-Verifikation und Iterations-Protokoll" |
| Untertitel | erweitert um Doppelfunktion (1) Quellen-Verifikation, (2) Iterations-Protokoll; expliziter Verweis auf `AGENTS.md` §3 und `AI_USAGE.md` §4 |

**Begründung:** Der bisherige Titel deckte den faktischen Inhalt nicht mehr vollständig ab — das Dokument hat sich von einem reinen Quellen-Belegtext-Audit zu einem allgemeinen Iterations- und Pflege-Audit entwickelt (Validator-Läufe, README-Anpassungen, Glossar-Patches, strukturelle Repository-Änderungen). Der neutralere Name `audit-log.md` ist besser anschlussfähig an die Compliance-Sprache (EU AI Act §50, COPE).

### 10.2 Neuer Sub-Agent `ai-usage-curator`

| Aktion | Beleg |
| --- | --- |
| Datei `.claude/agents/ai-usage-curator.md` neu angelegt | YAML-Frontmatter + System-Prompt; Format konsistent mit Analyzer/Validator |
| `AGENTS.md` aktualisiert | „zwei" → „drei" Sub-Agenten; neue Tabellenzeile; neuer Abschnitt „Trennung der Konzerne (Separation of Concerns)" mit disjunkter Zuständigkeits-Matrix |
| `.claude/agents/data-element-analyzer.md` ergänzt | neue Sektion „Verknüpfung mit `ai-usage-curator`" — leichter Hinweis-Mechanismus, kein automatischer Aufruf |
| `.claude/agents/data-element-validator.md` ergänzt | analoge Sektion |

**Begründung (Separation of Concerns):**

- **Unterschiedliche Trigger-Ereignisse:** Analyzer/Validator reagieren auf klinisch-inhaltliche Quellen (LL-/Onkopedia-Updates); Curator reagiert auf werkzeug-/governance-bezogene Ereignisse (Modell-Releases, Maintainer-Wechsel, EU-Guidance, Backlog-Erledigung).
- **Unterschiedliche Audit-Ebenen:** Analyzer/Validator-Audit ist element-/iterations-spezifisch; Curator-Audit ist repo-weit-strukturell. Eine Vermischung würde die Konsultations-Disziplin der bestehenden Agenten verwässern.
- **Spezialisiertes Compliance-Wissen:** Curator muss EU AI Act Art. 50, COPE, ICMJE, Linux-Kernel-/Red-Hat-Konventionen kennen — diese Last bleibt von den klinisch-inhaltlichen Agenten getrennt.

**Verknüpfungs-Mechanismus:** Analyzer und Validator dürfen am Ende eines Laufs einen `**Curator-Hinweis:**`-Eintrag in ihren Bericht aufnehmen, wenn sie ein werkzeug-/governance-bezogenes Trigger-Ereignis bemerken. Ein automatischer Curator-Lauf erfolgt nicht — die Entscheidung bleibt bei der Nutzer:in.

### 10.3 Konsistenz-Check

| Datei | Status |
| --- | --- |
| `README.md` | aktualisiert (Verweis auf Audit-Log) |
| `AGENTS.md` | aktualisiert (drei Agenten + Trennungs-Abschnitt) |
| `DISCLAIMER.md` | aktualisiert (Verweis auf Audit-Log) |
| `GLOSSARY.md` | aktualisiert (Verweis auf Audit-Log) |
| `AI_USAGE.proposal.md` | aktualisiert (Verweis auf Audit-Log) |
| `docs/methodology.md` | aktualisiert (Verweis auf Audit-Log) |
| `.claude/agents/data-element-analyzer.md` | aktualisiert (Verweis + Curator-Hinweis-Sektion) |
| `.claude/agents/data-element-validator.md` | aktualisiert (Verweis + Curator-Hinweis-Sektion) |

Letzter Repo-weiter Grep auf `verification-log`: **0 Treffer**.

## 11 v0.1.8 — `AI_USAGE.md` final übernommen + `DISCLAIMER.md` entfernt

Datum: 2026-05-06 · Auslöser: Nutzer-Anweisung zur finalen Übernahme der `AI_USAGE.proposal.md` und Entfernung redundanter, ausschließlich referenzierender Dokumente. Erledigt damit das Backlog-Item §11.3 aus dem AI_USAGE-Vorschlag.

### 11.1 Geänderte Dateien

| Aktion | Datei | Beleg |
| --- | --- | --- |
| `AI_USAGE.md` final überschrieben | `AI_USAGE.md` | aus `AI_USAGE.proposal.md` übernommen; §10 (DISCLAIMER-Subsumierungs-Tabelle) und §11.3 (DISCLAIMER-Backlog-Item) entfernt, da nicht mehr aktuell; Pflege-Hinweis im Header auf `ai-usage-curator`-Sub-Agent verweist |
| `DISCLAIMER.md` gelöscht | `DISCLAIMER.md` | inhaltlich vollständig in `AI_USAGE.md` aufgegangen — siehe Subsumierungs-Mapping aus dem Proposal-Stand v1 |
| `AI_USAGE.proposal.md` gelöscht | `AI_USAGE.proposal.md` | Zwischenstand für Review, nach Übernahme nicht mehr benötigt |
| `README.md` Badge umgelinkt | `README.md` | `[![Erstellung: KI-gestützt](…)](DISCLAIMER.md)` → `(AI_USAGE.md)`; Subtitle-Text analog |
| `AGENTS.md` Disclaimer-Sektion neu | `AGENTS.md` | Heading „Disclaimer" → „KI-Nutzungs-Disklosure"; Verweis auf `AI_USAGE.md` + `ai-usage-curator`; Curator-Tabellenzeile von DISCLAIMER-Cross-Konsistenz-Erwähnung bereinigt |
| `ai-usage-curator.md` bereinigt | `.claude/agents/ai-usage-curator.md` | Frontmatter-Description, §2 Konsultations-Pflicht und §3 Cross-Konsistenz: alle DISCLAIMER-Erwähnungen entfernt; README-Badge-Bullet vereinfacht („zeigt auf AI_USAGE.md") |

### 11.2 Konsistenz-Befund (Repo-weiter Grep)

| Pattern | Treffer | Status |
| --- | --- | --- |
| `verification-log` (lebende Refs) | 0 | ✓ vollständig migriert (siehe §10) |
| `DISCLAIMER` in Live-Doku | 0 | ✓ entfernt |
| `DISCLAIMER` in Audit-Log (historisch) | 3 | ✓ bewusst belassen (§10 Iterationshistorie, §11 vorliegender Eintrag) |
| `AI_USAGE.proposal` | 0 | ✓ entfernt |

### 11.3 Backlog-Stand `AI_USAGE.md` §11

| # | Maßnahme | Status nach diesem Lauf |
| --- | --- | --- |
| ehem. 3 | DISCLAIMER.md auf AI_USAGE.md umlenken oder entfernen | **erledigt** — Backlog-Item entfernt |
| 1 (neu) | PR-Template KI-Disclosure-Feld | offen |
| 2 (neu) | `Assisted-by:`-Commit-Trailer in CONTRIBUTING.md | offen |
| 3 (neu) | GitHub-Repo-Topic `ai-assisted` | offen |
| 4 (neu) | Datei-Header-Konvention für Markdown | offen |
| 5 (neu) | `git notes`-Rückannotation prüfen | offen |
| 6 (neu) | Klinisches Review-Board konstituieren | offen |
| 7 (neu) | EU-Guidance Q2 2026 gegenprüfen | laufend |

## 12 v0.1.9 — Datennutzung (`data_flows`), Erhebungs-/Dubletten-Tooling, vendor-neutrale Skills, Go-public-Artefakte

**Datum:** 2026-06-30 · **Auslöser:** Maintainer-Auftrag (Vorbereitung Veröffentlichung privat → öffentlich) · **KI-Unterstützung:** Claude Code (Opus 4.8).

**Schema (additive Minor-Erweiterung; alle 51 YAMLs bleiben gültig):**

| Änderung | Detail |
| --- | --- |
| `care_process.data_flows[]` | je Datenelement WO (System) · WER (Rolle) · WIE (`usage_type`) + optional `sector`/`mandatory`/`notes`; kontrollierte Vokabulare (System-Klassen, Nutzungsarten, Sektoren) im Schema-Enum + `GLOSSARY.md` §19 |
| Beispiel-Befüllung | `elements/follow-up/smokingStatus.yaml`: PVS/Hausärzt:in/capture · KIS/Onkolog:in/read · KIS/Pflege/update · DIZ/Forscher:in/secondary-use |
| Catalog | `build-catalog.py`: neue Spalte `care_process_data_flows` (CSV nun **24 Spalten**); Spaltenzahl in den generierten Doku-Texten dynamisch (`len(HEADER)`) — behebt einen bestehenden „22 Spalten"-Off-by-one |
| Issue-Formular | `.github/ISSUE_TEMPLATE/new-data-element.yml`: Feld „Datennutzung (WO/WER/WIE)" |

**Werkzeuge / Governance:**

| Artefakt | Zweck |
| --- | --- |
| `scripts/build-elicitation-workbook.py` + `import-elicitation-workbook.py` + `templates/datenelement-erhebung.xlsx` + `scripts/_elicitation.py` | Excel-Erhebungs-Vorlage (Klinik-Spur, Weg 2, schema-getrieben) + Import zu YAML-Entwürfen (`elements/_incoming/`, gitignored) |
| `scripts/check-duplicates.py` + Skill `check-duplicate-data-element` (+ `.github/workflows/duplicate-check.yml`) | Dubletten-/Ähnlichkeitsprüfung neuer Kandidaten vor Aufnahme |
| `skills/` als einzige Quelle + `.claude/skills`/`.claude/agents`/`.codex/skills`-Symlinks + `.github/copilot-instructions.md` + `.github/scripts/validate-agent-skills.py` + `skill-lint.yml`; `AGENTS.md` als vendor-neutraler Katalog | werkzeug-unabhängige Skill-/Sub-Agent-Bereitstellung; die 3 bestehenden Agenten nach `skills/` migriert |
| `DISCLAIMER.md`, `LICENSE` (CC BY 4.0), `LICENSE-APACHE-2.0.txt`, `CITATION.cff`, `CODE_OF_CONDUCT.md`, `.gitattributes`, `docs/go-public-checklist.md` | fehlende Go-public-Artefakte ergänzt (Disclaimer **DRAFT**, ausstehend Justiziariat/DPO) |
| Branches `dev` (Integration) / `main` (Release) | Beitrags-/Release-Workflow |

**Verifikation:** `validate.py` (51/51 OK), `build-catalog.py` (Drift-frei), `skill-lint` (4 Skills + 4 Agenten OK), Excel-Round-trip (Vorlage → Import → valides YAML), `check-duplicates.py` (bekannte Dublette „Rauchstatus"→`smokingStatus` NAH-DUBLETTE; Negativfall EIGENSTÄNDIG).

**Doku-Konsistenz:** README, CONTRIBUTING, `docs/howto-add-element.md`, `docs/github-workflow.md`, `docs/methodology.md`, `GLOSSARY.md`, `AI_USAGE.md` aktualisiert (3 Beitrags-Wege, 24 Spalten, `dev`/`main`, Skills, Disclaimer/Lizenz/Zitat).

## 13 v0.2.0 — Leitlinien-Resync (S3 5.1, Onkopedia 04/2025 + 08/2026), Terminologie-Verifikation (MII TermServ), Klinik-Erhebungen (Nachsorge-WG + Allgemeinmedizin), neue Phase `primarycare`

**Datum:** 2026-10-13 · **Auslöser:** Maintainer-Auftrag (Acht-Punkte-Prüfung: Repo-Stand, Excel-Erhebungen, MII-Repos/TermServ/MCP, Excel-Abdeckung, Leitlinien-Abdeckung, Zertifikat-Nutzbarkeit, Terminologie-Abgleich, Umsetzung + PR) · **KI-Unterstützung:** Claude Code (Fable 5.1) mit drei Read-only-Recherche-Agenten (je Leitlinie) · **Werkzeuge:** MII TermServ (Ontoserver, FHIR-API, mTLS mit TU-Dresden-Funktionszertifikat) und AskMIIAnything MCP-Server v0.9.0 (Live-Test der Werkzeuge `lookup_code`, `validate_code`, `expand_valueset` über stdio).

Der zusammengeführte Updateplan (A Excel-Erhebung → Repo · B Leitlinien-Abdeckung · C Terminologie) wurde in einem Pull Request gegen `dev` umgesetzt; die vollständigen Recherche-Berichte liegen als Momentaufnahmen unter [`docs/reviews/2026-10-13-leitlinien-abgleich/`](reviews/2026-10-13-leitlinien-abgleich/) und [`docs/reviews/2026-10-13-terminologie-verifikation.md`](reviews/2026-10-13-terminologie-verifikation.md).

### 13.1 Erratum zu §8 — Empfehlungsgrade und Versionsablösung der S3-LL Lungenkarzinom

- **Aktuell publiziert ist die Langversion 5.1 (Juli 2026, AWMF 020-007OL)**; sie löst die Konsultationsfassung 5.01 (04/2026, Konsultation 03.04.–02.05.2026, laut Leitlinienreport 5.0 nur redaktionelle Korrekturen) und die Erstfassung 5.0 (Juni 2026) ab. 5.0 → 5.1 änderte ausschließlich Arzneimittelzulassungen (Lurbinectedin, Tarlatamab) und URLs; **Kap. 15 und 16 sind in 5.0 und 5.1 zeichenidentisch** und seit v4.0 inhaltlich unverändert (Tab. 48 enthält keine 16.x-Zeile). Neuer Versions-Pin in allen 25 S3-referenzierenden YAMLs: `5.1 (Juli 2026, AWMF 020-007OL)`.
- **Die in §8 angenommene „Aufwertung EK → B“ der Empf. 16.1/16.4/16.7/16.8/16.9 ist nicht belegt:** in v4.0, 5.0 und 5.1 sind 16.1, 16.2, 16.4, 16.7, 16.8 und 16.9 Konsensbasierte Empfehlungen (EK); 16.3 B/LoE 3, 16.5 A/B/LoE 2, 16.6 A/LoE 2 (Evidenzlevel-Notation in 5.x von Oxford-2009-Buchstaben auf Oxford-2011-Ziffern umgestellt). Die Fehlzuordnung erklärt sich vermutlich aus der „sollte“-Formulierung (≙ B-Stärke) der EK-Empfehlungen. **Korrigiert:** Grad B → EK in `structuredFollowUpPlan`, `followUpInterval`, `brainMriHighRisk`, `recurrenceOrSecondPrimary`, `ctThoraxFinding`, `recistResponse`, `restagingImagingDate`; LoE 1a → 2 bzw. 2b → 3 in `firstFollowUpVisitDate` (jetzt 16.4 EK + 16.5 A/2 getrennt), `postTherapyComplication`, `ctThoraxScan` (16.6 nur noch für das einmalige CT NSCLC Stadium III vor Durvalumab; Nachsorge-Rhythmus über 16.7/Tab. 44), `smokingStatus`, `tobaccoCessationCounselling`.
- **Tabellen-Umnummerierung:** die Nachsorge-Indikationstabelle ist in 5.x **Tab. 44** (v4.0/5.01: Tab. 42; „Tab. 42“ bezeichnet in 5.x die Atemnot-Instrumente in Kap. 14) → korrigiert in `ctThoraxFinding`, `ctThoraxScan`, `pulmonaryFunctionTest`, `fev1PercentPredicted`, `dlcoPercentPredicted` (Lungenfunktions-Trio zusätzlich Grad EK → n/a, da Indikationstabelle ohne Grad).
- **Kap. 15 Rehabilitation** ist in 5.1 „wegen laufender Überarbeitung ausgesetzt“ (Empf. 15.1–15.5 „ausgesetzt 2026“) — Reha-Referenzen als vorläufig gekennzeichnet; **Kap. 4.2 Tabakrauchen** vollständig überarbeitet (Empf. 4.1–4.4 modifiziert, 4.5 neu; alle A/LoE 1) → Empf. 4.2 (Erfassung), 4.3 (ABC-Schema/DiGA) und 4.4 (Pharmakotherapie) als Primärbelege an `smokingStatus` bzw. `tobaccoCessationCounselling`; G-BA-Erstattung NET/Vareniclin seit 20.08.2025 in `instruction_de`.
- **Onkopedia-Pins:** NSCLC `Stand 03/2026` existiert online nicht (weder gültig noch archiviert) → `Stand April 2025` (7 YAMLs + Doku); SCLC `Stand 09/2025` → `Stand August 2026` (Kap. 0 nennt nur Therapieänderungen; Kap. 9/10, Tab. 9 unverändert; Archiv nicht gedifft → UNSICHER). Die Behauptung in §13-alt/Limitationen, NSCLC Tab. 12 habe eine Monatsspalte 9, war falsch (nur SCLC Tab. 9).

### 13.2 Leitlinien-Abdeckung (Nachsorge/Surveillance) — Bilanz und umgesetzte Änderungen

| Leitlinie (Stand) | Items geprüft | COVERED | PARTIAL | MISSING | Bericht |
| --- | --- | --- | --- | --- | --- |
| S3-LL Lungenkarzinom 5.1 (Juli 2026) | Empf. 16.1–16.9, Tab. 44, Kap. 4.2, 15, 11, Stmt. 8.6, Empf. 8.77 | 15 | 12 | 12 | [`s3-lungenkarzinom-5.1.md`](reviews/2026-10-13-leitlinien-abgleich/s3-lungenkarzinom-5.1.md) |
| Onkopedia NSCLC (April 2025) | 19 (Kap. 7, 8.1, 8.2, Tab. 12, 6.1.6.2.1.1, 6.2.2.1) | 4 | 12 | 3 | [`onkopedia-nsclc-2025-04.md`](reviews/2026-10-13-leitlinien-abgleich/onkopedia-nsclc-2025-04.md) |
| Onkopedia SCLC (August 2026) | 19 (Kap. 9, 10.2, Tab. 9, 6.1.1.3/6.1.1.5/8.2.2) | 6 | 8 | 4 (+2 kein LL-Item) | [`onkopedia-sclc-2026-08.md`](reviews/2026-10-13-leitlinien-abgleich/onkopedia-sclc-2026-08.md) |

Umgesetzt (Bestandselemente): quellenspezifische Intervalle statt eines gemischten Rasters (`ctThoraxScan`, `pulmonaryFunctionTest`, `brainMriHighRisk`, `followUpInterval` — S3 Q3M/Q6M vs. Onkopedia NSCLC Tab. 12 vs. Onkopedia SCLC Tab. 9 mit 9 Zeitpunkten), Onkopedia-Kapitel als Zusatzreferenzen (NSCLC 8.1/8.2/6.1.6.2.1.1/6.2.2.1/7; SCLC 10.2/6.1.2.1/6.1.1.5/8.2.2/6.1.1.4.1.7/9), Pneumonitis-Risikofenster 6–24 Monate (`constraints_de`), ALK+-MRT-Raster 3–6 Monate, zyklusbasierte SCLC-Ansprechensbeurteilung, Population der PRO-Web-Nachsorge (Denis 2017), Psychoonkologie-/Palliativ-Referenzen (Empf. 16.2, 8.77, Stmt. 8.6, Kap. 11), Defekt `Q6-9M` → `Q6-9W` behoben. **Lücken → neue Elemente** (§13.5): Nachsorgetermin/Anamnese/körperliche Untersuchung, PCI-Status (Steuerbedingung „LD ohne PCI“), kurative Therapiemodalität (Steuerbedingung „nach RT“), ZNS-Risikoprofil, kuratives Rezidivpotenzial (6–8-Wochen-Intervall), Reha-/Sozialberatung + Reha-Maßnahme, Screening-Übergang nach Jahr 5, strukturierter Verlaufsplan Stadium IV (16.2), Basisevaluation nach Induktion (16.9), Verlaufskontroll-Visite 3–6 Wochen, Kontaktform (Video), Basislabor unter Systemtherapie, konditionale Nachsorge-Untersuchungen aus Tab. 44 (Röntgen Thorax, Sonografie Abdomen, Bronchoskopie, PET-CT, Abdomen-CT, Labor).

### 13.3 Terminologie-Verifikation gegen den MII TermServ

**Zugang:** Das Funktionszertifikat (GÉANT S/MIME, EKU TLS Web Client Authentication, gültig bis 2028-07-16) ist für die mTLS-Authentifizierung am MII TermServ (`https://ontoserver.mii-termserv.de/fhir`) nutzbar — `metadata`, `CodeSystem/$lookup`, `ValueSet/$expand` (POST mit Inline-ValueSet + Textfilter) funktionieren; die implizite Expansion `?fhir_vs` nur für SNOMED CT. Verfügbare Systeme: SNOMED CT 20260701, LOINC 2.83, ICD-10-GM 2026, OPS 2026, ATC 2026, KDL, ICD-O-3 (deutsche Displays); **nicht verfügbar:** ICF, MedDRA, HL7-Core-ValueSets (z. B. `smoking-status`). Der MCP-Server **AskMIIAnything v0.9.0** (`medizininformatik-initiative/AskMIIAnything`) wurde mit demselben Zertifikat (`TERMINOLOGY_CLIENT_CERT`/`_KEY`) erfolgreich gegen den TermServ getestet; er pinnt `mcp[cli]>=1.0.0`, importiert aber `mcp.server.fastmcp` (in mcp 2.x umbenannt) — lauffähig nur mit `mcp<2` (Upstream-Befund). In der MII-GitLab-Gruppe `mii-termserv` (96 Projekte: Terminologie-NPM-Pakete, `txq`-Browser, Packager) existiert **kein** MCP-Server/-Client.

**Ergebnis (vor dem Update, 51 Elemente, 141 Codings):** 94 gefunden · 2 inaktiv (KDL AD060106 → Nachfolger SD150103) · 38 nicht auffindbar · 7 nicht verifizierbar (ICF, MedDRA). Davon **13 semantisch falsche Codes** (existierender Code mit anderer Bedeutung), u. a. 385763009 = „Hospice care“ (`psychoOncologyReferral`), 410429000 = „Cardiac arrest“ (`painType`), 89283-6 = CT-Untersuchung (`dyspneaIntensityNrs`), 233604007 = „Pneumonia“ (Pneumonitis), 85756007 = „Body tissue structure“ (Fernmetastase), 736378000 = „Medication management plan“ (Survivorship Care Plan), 419099009 = „Dead“ (Sterbephase), 190787008 = „Abetalipoproteinemia“ (Autoimmunhepatitis), 182840001 = „Drug treatment stopped“ (Complete Response), 73831-0 = Depressionsscreening Jugendliche (EORTC QLQ-C30), 8341-0 = Trockengewicht (Gewichtsverlust). **ATC 2024-Restrukturierung** (L01XC → L01FF, L01XE → L01E) betraf 6 Codes; OPS-Fehler: 1-712 = Spiroergometrie (→ 1-710 Ganzkörperplethysmographie), 3-225 = CT Abdomen mit KM (Region ergänzt), 3-820 = MRT Schädel mit KM (+ 3-800 nativ).

**Umgesetzt (85 Coding-Änderungen: 48 ersetzt, 24 ergänzt, 13 entfernt; 34 Anzeigetexte synchronisiert — vollständige Tabelle im Review-Dokument):** alle nicht auffindbaren/falschen Codes durch verifizierte Konzepte ersetzt; `recistResponse` auf das mCODE-ValueSet ConditionStatusTrend (SNOMED CT) umgestellt; Display-Texte auf die TermServ-Anzeigetexte gesetzt (Regel: `display` = Anzeigetext des Servers, Stand 2026-10-13). **Ohne Standard-Code** (Status `pending-mapping` + `notes`): NCCN Distress-Thermometer, Zarit-Score, Atemnot-NRS (LOINC kennt nur PROMIS-T-Score/MRC-Grad), MIDOS2/ESAS-r; ohne Konzept: AKPS, oMME, Mischschmerz, PCI-Prozedur, Vorsorgevollmacht-Dokumentklasse (SNOMED 425393008 als Ersatz). ICF- und MedDRA-Codes bleiben unverändert mit Vermerk „nicht verifizierbar“.

**Ergebnis nach dem Update (112 Elemente, 408 Codings):** 369 OK · 32 lokal · 7 nicht verifizierbar · **0 nicht auffindbar · 0 inaktiv** (`scripts/verify-terminology.py`, neu).

### 13.4 Excel-Erhebungen — Abgleich und Entscheidungen

| Mappe | Zeilen | Bestand bestätigt | zusammengeführt (Dublette) | neu |
| --- | --- | --- | --- | --- |
| Nachsorge-WG (Erhebungsmappe der Nachsorge-WG, 2026-07-30; Vorlage um Spalte »Kategorie (optional)« erweitert, Definitionsspalte entfernt) | 78 | 51 (DE-001…018, 027…041, 047…064 — Labels identisch mit dem Katalog; Zusatzreferenzen waren bereits vorhanden; Kategorie je Element übernommen) | DE-044/045/046 → `restagingImagingDate` (CT Thorax/Abdomen/Becken), DE-067 → `painIntensityNrs`, DE-068 → `dyspneaIntensityNrs` (je S3-LL-Lungenkarzinom-Referenz Kap. 14 ergänzt, Wortlaut-Verifikation ausstehend), DE-011 → Label-Ergänzung „Schmerz“ bereits in `definition_de` enthalten | 22 Zeilen → 22 Elemente (DE-019/020 + DE-042/043 → Visite/Anamnese/Untersuchung je Phase; DE-021…026 → 6 konditionale Untersuchungen; DE-065/066 → 2 Palliativ-Elemente; DE-069…078 „Übergreifende Datenelemente — LoTeCaS-GP“ → Phase `primarycare`) |
| Allgemeinmedizin (`datenelement-erhebung (1)-Amed.xlsx`, 2026-10-13) | 38 (DE-001…039 ohne DE-024) | — (hausärztliche Perspektive, bislang nicht im Katalog) | Befund/Bildgebung/Diagnostik → `diagnosticReportDocument`; Therapiebarkeit/Tumorboard/Therapieplanung → `tumorBoardDecision` + `treatmentIntent`; Komplikationen/Nebenwirkungen → `treatmentSideEffectOrComplication`; Laborwerte/Auffälligkeiten → `laboratoryResultsReport`; Stammdaten/Kontakt → 4 Stammdaten-Elemente (gemeinsam mit LoTeCaS-GP) | 38 Elemente in `elements/primary-care/` |

Tooling-Befund: beide Mappen wichen von der Vorlage ab (eingefügte Spalte, fehlende Definitionsspalte, leere Definitionen) → Importer und Dubletten-Check ordnen Spalten jetzt **über die Kopfzeile** zu (robust gegen eingefügte/umsortierte Spalten; Klammerzusätze wie „(optional)“ ignoriert) und erzeugen bei fehlender Definition einen Entwurf mit Platzhalter + `issues`-Hinweis statt die Zeile zu verwerfen. Round-trip verifiziert: WG-Mappe → 78 Entwürfe (Kategorien erkannt), Allgemeinmedizin → 38 Entwürfe, Vorlage → 0 (nur Beispielzeile).

### 13.5 Neue Elemente (61) — Übersicht

| Phase | name | Bezeichnung | Kategorie | Quellen |
| --- | --- | --- | --- | --- |
| followup | `followUpVisitDate` | Nachsorgetermin — Datum (Anamnese und körperliche Untersuchung) | kontakt-visite | S3-LL Lungenkarzinom; Onkopedia NSCLC; Onkopedia SCLC; Expert:innen-Erhebung MiHUB |
| followup | `followUpHistoryFinding` | Nachsorge-Anamnese — Befund | befund | S3-LL Lungenkarzinom; Onkopedia NSCLC; Onkopedia SCLC; Expert:innen-Erhebung MiHUB |
| followup | `physicalExaminationFinding` | Körperliche Untersuchung — Befund | befund | S3-LL Lungenkarzinom; Onkopedia NSCLC; Onkopedia SCLC; Expert:innen-Erhebung MiHUB |
| followup | `curativeTreatmentModality` | Kurative Therapiemodalität (Eingangsgröße des Nachsorgeplans) | prozedur | Onkopedia NSCLC; S3-LL Lungenkarzinom |
| followup | `brainMetastasisRiskProfile` | Individuelles Risiko für zerebrale Metastasierung | assessment | S3-LL Lungenkarzinom; Onkopedia NSCLC |
| followup | `curativeRecurrencePotential` | Kuratives Potenzial bei Rezidiv / Zweitkarzinom | versorgungsplanung | Onkopedia NSCLC; Onkopedia SCLC |
| followup | `rehabilitationAndSocialCounselling` | Information/Beratung zu Rehabilitation und sozialrechtlichen Ansprüchen | mitbetreuung | Onkopedia NSCLC; Onkopedia SCLC; S3-LL Lungenkarzinom |
| followup | `rehabilitationMeasure` | Rehabilitationsmaßnahme (Setting, onkologischer Schwerpunkt) | prozedur | Onkopedia NSCLC; S3-LL Lungenkarzinom |
| followup | `prophylacticCranialIrradiationStatus` | Prophylaktische Schädelbestrahlung (PCI) — Status | prozedur | Onkopedia SCLC; S3-LL Lungenkarzinom |
| followup | `screeningProgramEnrolment` | Übergang in ein Lungenkrebs-Früherkennungsprogramm | versorgungsplanung | S3-LL Lungenkarzinom |
| followup | `chestXRayFollowUp` | Röntgen Thorax in der Nachsorge | bildgebung | S3-LL Lungenkarzinom; Expert:innen-Erhebung MiHUB |
| followup | `abdominalUltrasoundFollowUp` | Sonografie Abdomen in der Nachsorge | bildgebung | S3-LL Lungenkarzinom; Expert:innen-Erhebung MiHUB |
| followup | `bronchoscopyFollowUp` | Bronchoskopie in der Nachsorge | prozedur | S3-LL Lungenkarzinom; Onkopedia SCLC; Expert:innen-Erhebung MiHUB |
| followup | `petCtFollowUp` | PET-CT in der Nachsorge | bildgebung | S3-LL Lungenkarzinom; Onkopedia SCLC; Expert:innen-Erhebung MiHUB |
| followup | `ctAbdomenFollowUp` | CT Abdomen in der Nachsorge | bildgebung | S3-LL Lungenkarzinom; Expert:innen-Erhebung MiHUB |
| followup | `laboratoryTestFollowUp` | Laborparameter in der Nachsorge | laborbefund | S3-LL Lungenkarzinom; Expert:innen-Erhebung MiHUB |
| surveillance | `surveillanceVisit` | Verlaufskontroll-Visite unter Systemtherapie (Anamnese und körperliche Untersuchung) | kontakt-visite | S3-LL Lungenkarzinom; Onkopedia NSCLC; Expert:innen-Erhebung MiHUB |
| surveillance | `postInductionEvaluationDate` | Basisevaluation nach Abschluss der Induktionsbehandlung | kontakt-visite | S3-LL Lungenkarzinom; Onkopedia SCLC |
| surveillance | `consultationModality` | Kontaktform der Verlaufskontrolle (Präsenz / Video / Telefon) | kontakt-visite | Onkopedia NSCLC |
| surveillance | `laboratoryPanelSurveillance` | Basislabor unter Systemtherapie | laborbefund | Onkopedia NSCLC; S3-LL Lungenkarzinom |
| surveillance | `structuredSurveillancePlan` | Strukturierter Verlaufsplan vorhanden (Stadium IV) | versorgungsplanung | S3-LL Lungenkarzinom |
| palliative | `qualityOfLifeScore` | Lebensqualität (Selbsteinschätzung) in der Palliativversorgung | prom | S3-LL Lungenkarzinom; S3-LL Palliativmedizin; Expert:innen-Erhebung MiHUB |
| palliative | `treatmentDecisionDocumentation` | Dokumentation der Entscheidungen und Maßnahmen zur Behandlung | dokument | S3-LL Lungenkarzinom; S3-LL Palliativmedizin; Expert:innen-Erhebung MiHUB |
| primarycare | `patientName` | Name der Patient:in | stammdaten | Expert:innen-Erhebung MiHUB; Expert:innen-Erhebung MiHUB |
| primarycare | `birthYear` | Geburtsjahr | stammdaten | Expert:innen-Erhebung MiHUB |
| primarycare | `administrativeGender` | Geschlecht | stammdaten | Expert:innen-Erhebung MiHUB |
| primarycare | `patientContactMasterData` | Kontakt-, Adress- und Sprachangaben der Patient:in | stammdaten | Expert:innen-Erhebung MiHUB |
| primarycare | `lastPracticeContactDate` | Letzter Kontakt in der Hausarztpraxis | kontakt-visite | Expert:innen-Erhebung MiHUB |
| primarycare | `plannedFollowUpAppointment` | Geplante Wiedervorstellung / Verlaufskontrolle | kontakt-visite | Expert:innen-Erhebung MiHUB |
| primarycare | `cancerDiagnosis` | Krebsdiagnose(n) | diagnose | Expert:innen-Erhebung MiHUB; Expert:innen-Erhebung MiHUB; andere Empfehlungen |
| primarycare | `tumorLocalisation` | Tumorlokalisation | diagnose | Expert:innen-Erhebung MiHUB |
| primarycare | `tumorHistology` | Histologie | befund | Expert:innen-Erhebung MiHUB |
| primarycare | `tnmStage` | TNM-Stadium / UICC-Stadiengruppe | befund | Expert:innen-Erhebung MiHUB |
| primarycare | `currentTumorStatus` | Aktueller Tumorstatus | befund | Expert:innen-Erhebung MiHUB; andere Empfehlungen |
| primarycare | `comorbidity` | Komorbiditäten / weitere Diagnosen | diagnose | Expert:innen-Erhebung MiHUB; Expert:innen-Erhebung MiHUB |
| primarycare | `acuteIntercurrentIllness` | Akute (interkurrente) Erkrankung | diagnose | Expert:innen-Erhebung MiHUB |
| primarycare | `cancerTreatmentHistory` | Erfolgte Tumortherapie | prozedur | Expert:innen-Erhebung MiHUB; Expert:innen-Erhebung MiHUB; andere Empfehlungen |
| primarycare | `treatmentStatus` | Therapiestatus | versorgungskontext | Expert:innen-Erhebung MiHUB |
| primarycare | `immunizationStatus` | Impfstatus | medikation | Expert:innen-Erhebung MiHUB |
| primarycare | `currentMedicationPlan` | Aktuelle Medikation / Medikationsplan (BMP/eMP) | medikation | Expert:innen-Erhebung MiHUB; Expert:innen-Erhebung MiHUB |
| primarycare | `coTreatingProviderContact` | Kontaktdaten der Mitbehandler:innen | administrativ | Expert:innen-Erhebung MiHUB; Expert:innen-Erhebung MiHUB |
| primarycare | `ongoingSupportiveServices` | Laufende Therapien und Anbindungen (Physio, Ergo, Pflegedienst, SAPV …) | mitbetreuung | Expert:innen-Erhebung MiHUB |
| primarycare | `diagnosticReportDocument` | Befundbericht Diagnostik (Bildgebung, Endoskopie, Biopsie) | dokument | Expert:innen-Erhebung MiHUB; andere Empfehlungen |
| primarycare | `dischargeOrVisitReport` | Entlassbrief / Arztbrief | dokument | Expert:innen-Erhebung MiHUB; andere Empfehlungen |
| primarycare | `tumorBoardDecision` | Tumorboardbeschluss (inkl. Therapiebarkeit und Therapieplanung) | versorgungsplanung | Expert:innen-Erhebung MiHUB |
| primarycare | `treatmentIntent` | Therapieintention | versorgungsplanung | Expert:innen-Erhebung MiHUB |
| primarycare | `recommendationsForPrimaryCare` | Empfehlungen / weiteres Prozedere für die Hausarztpraxis | versorgungsplanung | Expert:innen-Erhebung MiHUB; andere Empfehlungen |
| primarycare | `patientGoalsAndPreferences` | Zielsetzungen und Wünsche der Patient:in | versorgungsplanung | Expert:innen-Erhebung MiHUB |
| primarycare | `psychoOncologyContact` | Psychoonkologische Gespräche / Unterstützung | mitbetreuung | Expert:innen-Erhebung MiHUB |
| primarycare | `mentalHealthStatus` | Mentale und psychische Situation | assessment | Expert:innen-Erhebung MiHUB |
| primarycare | `referralOrder` | Überweisung | administrativ | Expert:innen-Erhebung MiHUB |
| primarycare | `reasonForEncounter` | Beratungsanlass / Symptome | befund | Expert:innen-Erhebung MiHUB |
| primarycare | `historyTakingPrimaryCare` | Hausärztliche Anamnese | prozedur | Expert:innen-Erhebung MiHUB |
| primarycare | `laboratoryResultsReport` | Laborbefund (inkl. Auffälligkeiten) | laborbefund | Expert:innen-Erhebung MiHUB |
| primarycare | `treatmentSideEffectOrComplication` | Nebenwirkung / Komplikation der Tumortherapie (als Diagnose) | diagnose | Expert:innen-Erhebung MiHUB |
| primarycare | `socialSituation` | Soziale Situation | sozialanamnese | Expert:innen-Erhebung MiHUB |
| primarycare | `standardizedAssessmentScore` | Standardisiertes Assessment (Score) | assessment | Expert:innen-Erhebung MiHUB |
| primarycare | `responsiblePrimaryCarePhysician` | Zuständige Hausarztpraxis | administrativ | Expert:innen-Erhebung MiHUB |
| primarycare | `workIncapacityCertificate` | Arbeitsunfähigkeit (AU) | administrativ | Expert:innen-Erhebung MiHUB |
| primarycare | `riskFactorAndAlert` | Risikofaktoren / Warnhinweise | diagnose | Expert:innen-Erhebung MiHUB |
| primarycare | `bodyMassIndex` | Body-Mass-Index (BMI) | messwert | Expert:innen-Erhebung MiHUB |

Alle neuen Elemente: `publication_status: AuthorDraft`, `version_number: 0.1.0`, `creation_date: 2026-10-13`, Codings gegen den MII TermServ verifiziert (lokale Platzhalter nur bei `no-standard-found`), `related_elements` zu den Bestandselementen gesetzt. Klinik-elizitierte Elemente tragen die Quelle `Expert:innen-Erhebung MiHUB` mit Mappe + Zeilen-ID (`DE-0xx`) in `section`; Elemente mit Kliniker-Fundstellen, deren Wortlaut nicht gegengeprüft wurde (S3 Kap. 14.x, Empf. 14.7/14.8), sind entsprechend gekennzeichnet.

### 13.6 Schema und Tooling

| Änderung | Detail |
| --- | --- |
| `phase` Enum + ID-Pattern | + `primarycare` (Hausärztliche Versorgung / sektorenübergreifende Basisdaten); Ordner `elements/primary-care/`; `build-catalog.py`, FSH-Generator (PhasesCS), CODEOWNERS (`@mihub-ap8/lead-primarycare`), Issue-Formular, Excel-Vorlage nachgezogen |
| `category` (optional) | 17 klinische Kategorien der Nachsorge-WG (befund, bildgebung, assessment, messwert, kontakt-visite, versorgungsplanung, mitbetreuung, prozedur, diagnose, sozialanamnese, dokument, laborbefund, prom, medikation, versorgungskontext, stammdaten, administrativ); in allen 112 Elementen gesetzt; CSV-Spalte `category` (jetzt **25 Spalten**), Phasen-Übersicht 9 Spalten, FSH `category` + CategoryCS/VS, Excel-Spalte »Kategorie«, Issue-Dropdown; `GLOSSARY.md` §20 |
| `evidence.guideline_references[].source` | + `Expert:innen-Erhebung MiHUB` (Klinik-/Hausarzt-Erhebungen ohne Leitlinienbeleg) |
| `scripts/verify-terminology.py` | neu: `$lookup` je Coding gegen einen FHIR-Terminologieserver (Default MII TermServ, mTLS per `--cert/--key`), Statusbericht + JSON; Exit-Code ≠ 0 bei NOT-FOUND/INACTIVE |
| `scripts/_elicitation.py`, `import-elicitation-workbook.py`, `check-duplicates.py` | kopfzeilenbasierte Spaltenzuordnung (`rows_by_header`), Platzhalter bei fehlender Definition, Kategorie-Mapping |

### 13.7 Verifikation

`validate.py` 112/112 OK · `build-catalog.py` drift-frei (CSV 25 Spalten, 112 Zeilen; Phasen-Übersicht 4 Phasen) · `verify-terminology.py`: 369 OK / 32 lokal / 7 nicht verifizierbar / 0 nicht auffindbar · Excel-Round-trip (beide Kliniker-Mappen + Vorlage) · `check-duplicates.py` Self-Mode (Treffer ausschließlich über gemeinsame KDL-Dokumentklassen bzw. beabsichtigte Phasen-Pendants, z. B. `ecogPerformanceStatus` ↔ `ecogPerformanceStatusSurveillance`) · `skill-lint` 4 Skills + 4 Agenten OK · FSH-Generator 112 Instanzen (lokal, gitignored).

### 13.8 Offene Punkte (für das klinische Review)

1. Wortlaut-Verifikation der Kliniker-Fundstellen S3-LL Lungenkarzinom Kap. 14.1 / 14.3.2 / Empf. 14.7 / 14.8 (Palliativ-Elemente).
2. Bedeutung von „(X)“ in Onkopedia Tab. 12/Tab. 9 ist in den Leitlinien nicht legendiert (Lesart: fakultativ).
3. S3-LL Palliativmedizin: Pin `3.01 (Konsultationsfassung 03/2026)` — Finalisierung noch zu prüfen (außerhalb dieses Laufs). → **erledigt 2026-10-14:** finale Fassung 3.0 (Juli 2026), siehe §14.1.
4. Nachsorge **nach** PCI (MRT? Neurokognition?) — Onkopedia SCLC macht keine Vorgabe; `postTherapyComplication` enthält den Spätfolgen-Code.
5. Röntgen Thorax / Sonografie Abdomen in der Nachsorge: S3-Option (Empf. 16.7), von Onkopedia nicht vorgesehen — Aufnahme auf Wunsch der Nachsorge-WG, klinisch zu bestätigen.
6. Kodierungslücken (Distress-Thermometer, Zarit, Atemnot-NRS, AKPS, oMME, Mischschmerz, PCI, „verwandte Tabakprodukte“) → SNOMED-CT-/LOINC-Anträge oder lokales ValueSet im `mihub`-Namensraum.
7. Dubletten-Heuristik gewichtet gemeinsame KDL-Dokumentklassen-Codes hoch (viele NAH-DUBLETTE-Treffer im Self-Mode) — Gewichtung prüfen.
8. Die 38 `primarycare`-Elemente stammen aus einer Einzelerhebung (Allgemeinmedizin) — Konsentierung mit weiteren Hausärzt:innen / LoTeCaS-GP ausstehend; Datenschutz-Hinweis für Stammdaten (personenbezogen) ist als `constraints_de` vermerkt.

## 14 v0.2.0 (Fortsetzung) — Zweitprüfung gegen die Primärquellen, Mapping-Audit, Konsistenzprüfungen

**Datum:** 2026-10-14/15 · **Auslöser:** Maintainer-Auftrag „Datenelemente zur Nachsorge (aftercare, palliativ, long term survivors) nochmals anhand der Primärquellen verifizieren und ggf. korrigieren; auf semantische Korrektheit achten“ sowie Vorbereitung des Nachsorge-Releases · **KI-Unterstützung:** Claude Code (Opus 5.5) mit Multi-Agenten-Workflows (Verifizierer, je zwei Skeptiker mit unterschiedlicher Linse, Zusammenführung) · **Werkzeuge:** MII TermServ (mTLS, `$lookup`/`$expand`), lokal entpackte FHIR-Pakete (MII KDS 2025–2027-Ballot, ISiK 6.0.0, KBV MIO/eAU, gematik ePA, mCODE STU4, Genomics Reporting STU3), oBDS-XSD 3.0.5. Bericht mit Kennzahlen, Befunden und Änderungstabelle je Element: [`docs/reviews/2026-10-14-zweitpruefung.md`](reviews/2026-10-14-zweitpruefung.md).

### 14.1 Quellen und Pins

| Quelle | Ergebnis |
| --- | --- |
| S3-LL Palliativmedizin | Pin `3.01 (Konsultationsfassung 03/2026)` → **`3.0 (Juli 2026, AWMF 128-001OL)`** (final, gültig bis 20.07.2031). Kap.-10-Empfehlungsnummern ab 10.2 um +1 verschoben; Konsensempfehlungen in 3.0 als EK. Erledigt damit §13.8 Nr. 3. |
| S3-LL Rauchen und Tabakabhängigkeit | Version „1.0“ nicht belegt → **3.1** (Stand 01/2021, Langversion 03/2021; Gültigkeit bis 31.12.2025 abgelaufen, Aktualisierung angemeldet 12/2024). |
| AG LONKO / Klein 2026 | In `survivorshipCarePlan` vermengt → getrennte Referenzen; „2022“ nicht belegt (AG-LONKO-Papiere Stand 17./18.06.2021). Klein-Titel in README/Methodik vervollständigt. |
| S3-LL Lungenkarzinom 5.1, Onkopedia NSCLC 04/2025 und SCLC 08/2026, OCP 2nd ed. (Update 07/2025) | Pins bestätigt (aktuell). OCP-Referenzen zeigen auf das Dokument statt auf die Übersichtsseite. |
| Nicht graduierende Quellen | AWMF-Grade („Statement“, LoE) bei Onkopedia, OCP und AG LONKO entfernt (`n/a`). |
| Neu (je ein Element, Quelle `andere`) | S3-LL Psychoonkologie 2.1 (`distressThermometerScore`), Onkopedia „Impfungen bei malignen Erkrankungen“ (`immunizationStatus`), EORTC QLQ-C30 Scoring Manual (`qolEortcQlqC30`). |

### 14.2 Inhaltliche Zweitprüfung (alle 112 Elemente)

687 Änderungsvorschläge aus 22 Verifizierer-Gruppen; 88 von mindestens einer Linse widerlegt und verworfen; 599 von beiden Linsen bestätigt, davon 216 mit Teilkorrektur zusammengeführt (206 korrigiert übernommen, 7 unverändert, 3 verworfen). **597 Änderungen angewendet** (Referenzen 129 ergänzt/74 präzisiert, 140 Felder, Codings 42 ersetzt/48 ergänzt/26 entfernt, 80 offene Punkte, Beziehungen 46/12); jede Code-Änderung beim Schreiben live am MII TermServ geprüft (0 abgelehnt). Modelländerungen: `curativeTreatmentModality` 1..*, `adverseEventCtcaeGrade` CodeableConcept, `qolEortcQlqC30` decimal, `responsiblePrimaryCarePhysician` 0..1. Manuell: Zeilenverweise lokaler Textfassungen aus zwei Issue-Texten entfernt, überholter Kurz-Issue in `painType` durch den zusammengeführten Issue ersetzt, Folgeänderung `value_set.notes` in `anxietyHadsScore`.

### 14.3 Standard-Mappings

Zentrale Prüfung aller 115 Mapping-Einträge (26 distinkte Ziele) gegen die publizierten Pakete: 7 Ziele existierten nicht (MII Onkologie/Bildgebung unter `core/` statt `ext/`, Profil „imagingstudy“, MII-Profil „Raucher“, oBDS-Seite `/feldbeschreibung`), weitere zeigten auf HTML-/IG-Startseiten oder semantisch unpassende Profile. 151 Operationen formuliert und gegen die lokalen Pakete gegengeprüft (2 widerlegt, 4 beim Zusammenführen verworfen) → **145 angewendet** in 57 Elementen (74 ersetzt, 38 ergänzt, 33 offene Punkte zu Repräsentationsunterschieden). Jede geschriebene FHIR-Canonical existiert als StructureDefinition-`url` in den Paketen (maschinell geprüft). Mapping-Einträge 115 → 153, distinkte Ziele 26 → 57. Nur-Ballot-Profile gekennzeichnet. 9 offene Punkte, die eine Mapping-Korrektur verlangten, aufgelöst bzw. reduziert.

### 14.4 Schema, Validator und Verweise

| Änderung | Detail |
| --- | --- |
| `related_elements[].target` | Konvention vereinheitlicht: vollständige Element-ID (`mihub.lung.<phase>.<name>.v<maj>.<min>`); Schema-Pattern; bisher 98 Ziele als bloßer Name, 13 als ID → alle normalisiert (134 Namen umgestellt, 0 unaufgelöst). |
| `scripts/validate.py` | Katalogweite Konsistenz: `id` beginnt mit `mihub.lung.<phase>.<name>.v`, Dateiname = `name`, Ordner passt zur Phase, Verweisziele existieren (keine Selbstverweise), `id`/`name`/`uuid` katalogweit eindeutig. |
| `CITATION.cff`, README | Zenodo-Concept-DOI 10.5281/zenodo.21083229 und Versions-DOIs der Release Candidates eingetragen. |

### 14.5 Verifikation

`validate.py` (inkl. neuer Konsistenzprüfungen) 112/112 OK · `build-catalog.py` neu erzeugt (CSV 25 Spalten, 112 Zeilen) · `verify-terminology.py` gegen den MII TermServ: 430 Codings — 392 OK, 31 lokal, 7 nicht verifizierbar (ICF, MedDRA), 0 nicht auffindbar, 0 inaktiv, keine Anzeigetext-Abweichung · MedDRA-Codes gegen das MII-ValueSet `mii-vs-onko-nebenwirkung-art` (CTCAE v4.03) geprüft · `check-duplicates.py` Self-Mode: 57 eigenständig, 54 Nah-Dublette, 1 verwandt (vorher 52/57/3; Treffer weiterhin über gemeinsame KDL-Klassen und Phasen-Pendants, keine neue Dublette) · `skill-lint` 4 Skills + 4 Agenten OK · FSH-Generator 112 Instanzen · `dependsOn`-Zyklen 7 → 4.

### 14.6 Offene Punkte (für das klinische Review)

1. 80 neue `issues[]` aus der Zweitprüfung und 33 aus dem Mapping-Audit (Repräsentation in den nationalen Profilen); Schwerpunkte im Bericht, Abschnitt 5.
2. 88 verworfene Vorschläge sind nicht angewendet; sie können im Review erneut aufgegriffen werden (Liste in den Arbeitsdaten der Prüfung).
3. Modelländerung `responsiblePrimaryCarePhysician` 0..1 klinisch rückbestätigen (Erhebung Allgemeinmedizin hatte Pflichtangabe gesetzt).
4. Nur-Ballot-Profile (MII Lungenfunktion, Soziodemographie, Kardiologie 2027-Ballot) sind als solche gekennzeichnet; bei Release der Module erneut prüfen.
5. **Element-Versionierung:** Nach `docs/howto-add-element.md` §C wären die Datentyp-Änderungen (`adverseEventCtcaeGrade`, `qolEortcQlqC30`) Major- und die Kardinalitätsänderungen mindestens Minor-Änderungen; im AuthorDraft-Stadium wurde die Regel bisher nicht angewendet (alle Elemente `0.1.0`). → **erledigt 2026-10-15:** Regel neu gefasst und angewendet, siehe §14.7.
6. **`dependsOn`-Zyklen:** vier Zyklen um `recurrenceOrSecondPrimary` und die Bildgebung; Semantik von `dependsOn` (Auslöser vs. Datengrundlage) festlegen.

### 14.7 Element-Versionierung

Die Regeln in `docs/howto-add-element.md` §C waren in sich widersprüchlich (ID-Suffix `v<major>.<minor>`, aber Minor-Sprung ohne neue ID; `1.0.0` schon für Entwürfe) und wurden im Entwurfsstadium nie angewendet (alle 112 Elemente `0.1.0`, auch nach den Änderungen seit `v0.1.0-rc.2`). Neu gefasst: Bezugspunkt ist die zuletzt veröffentlichte Fassung; im Entwurfsstadium (`0.x`) nicht brechend → Patch (ID gleich), brechend → Minor mit neuem ID-Suffix; ab der Erstfreigabe `1.0.0` gelten Major-Sprünge mit neuem Element. `validate.py` prüft, dass ID-Suffix und `version_number` übereinstimmen und der letzte `provenance.history`-Eintrag der aktuellen Version entspricht.

Anwendung auf die 51 in `v0.1.0-rc.1/-rc.2` veröffentlichten Elemente (Vergleich gegen den Tag `v0.1.0-rc.2`):

| Ergebnis | Elemente |
| --- | --- |
| **brechend nach fester Regel** (Datentyp; Codes aus `required`-Bindung entfernt/ersetzt) → `0.2.0`, ID `v0.2` | `adverseEventCtcaeGrade`, `anxietyHadsScore`, `distressThermometerScore`, `dyspneaIntensityNrs`, `painType`, `qolEortcQlqC30`, `recistResponse`, `smokingStatus` |
| **brechend nach Urteil** (Definition geändert; zwei unabhängige Prüfer, Linsen klinische Bedeutung und Datenkompatibilität; einig oder bei geteiltem Urteil konkrete Umdeutung bestehender Werte) → `0.2.0`, ID `v0.2` | `brainMriFinding`, `brainMriUnderTherapy`, `caregiverBurdenScore`, `ctThoraxFinding`, `molecularResistanceFinding`, `psychoOncologyReferral`, `spiritualNeedsAssessment`, `structuredFollowUpPlan` |
| nicht brechend → `0.1.1`, ID unverändert | 35 Elemente (u. a. 16, deren Definition die Prüfer übereinstimmend als Präzisierung einstuften) |
| neu seit dem letzten Release → `0.1.0` (Erstveröffentlichung mit 0.2.0-rc.1) | 61 Elemente |

Die früheren IDs der 16 Elemente stehen in `provenance.history[0].id`; Verweise im Katalog zeigen auf die neuen IDs.

### 14.8 Herkunft und Nachprüfbarkeit je Element

Bisher ließ sich eine Fundstelle nur durch eigenes Suchen in der Quelle nachprüfen; Entstehung, Versionen und Prüfläufe eines Elements standen nur im Audit-Log. Neu (optionale Schemafelder, Minor-Schema-Änderung):

| Feld | Inhalt | Stand |
| --- | --- | --- |
| `evidence.guideline_references[].quote` | wörtliches Kurzzitat, das die Fundstelle belegt | **328/328** Referenzen; maschinell gegen die Textfassungen der Quellen (S3-LL Lungenkarzinom 5.1, S3-LL Palliativmedizin 3.0, S3-LL Tabak 3.1, Onkopedia NSCLC/SCLC, OCP, AG LONKO, Klein 2026, S3-LL Psychoonkologie 2.1, Onkopedia Impfungen, EORTC-Manual) bzw. den Mappen-Auszug geprüft — 328 gefunden |
| `…[].locator`, `…[].accessed` | präziser Fundort (Kapitel/Empfehlung/Tabelle/Seite) bzw. Anker im Mappen-Auszug; Prüfdatum | alle Referenzen |
| `provenance.origin` | Herkunftsart (Erstbefüllung aus Leitlinien, Leitlinien-Abgleich, Expert:innen-Erhebung mit Mappe und Zeile, Quellenrecherche), Datum, Verweis | alle 112 Elemente |
| `provenance.history` | Versionen mit Datum, Änderung und Verweis (frühere ID bei brechenden Änderungen) | alle 112 Elemente |
| `provenance.verification` | Prüfläufe (Terminologie 2026-10-13 und -15, Zweitprüfung, Mapping-Audit, Zitatprüfung) mit Ergebnis je Element und Bericht | alle 112 Elemente |

Neu: [`docs/reviews/2026-10-13-erhebungen.md`](reviews/2026-10-13-erhebungen.md) — Auszug der beiden Klinik-Erhebungsmappen (116 Zeilen, ohne Kontaktspalte) mit Ankern je Zeile als Herkunftsnachweis der 56 Referenzen `Expert:innen-Erhebung MiHUB`. Neu: `scripts/verify-quotes.py` — prüft die Zitate gegen eigene Textfassungen der Quell-PDFs (die Quellen liegen urheberrechtlich nicht im Repo); Toleranz nur für Silbentrennung und eingeschobenen Spaltentext des PDF-Layouts.

## 15 Limitationen

- Seit 2026-10-15 trägt jede Quellenangabe ein wörtliches Kurzzitat, das maschinell gegen Textfassungen der Quellen geprüft wird (§14.8, §16). Geprüft ist damit die Fundstelle, nicht, ob das Element die Aussage klinisch angemessen abbildet — das bleibt Teil des klinischen Reviews.
- **Onkopedia** ändert online schrittweise — die Versionen-Pins (seit 2026-10-13: NSCLC `Stand April 2025`, SCLC `Stand August 2026`) müssen bei nächster Re-Verifikation gegen die dann aktuelle Online-Fassung erneut geprüft werden; die SCLC-Archivfassung 09/2025 wurde nicht gegen 08/2026 gedifft (Kap. 0 nennt keine Nachsorge-Änderung).
- Die **Onkopedia-Tabellen** wurden 2026-10-13 aus dem HTML-Markup verifiziert: NSCLC Tab. 12 hat die Monatsspalten 3/6/12/18/24/36/48/60 (**keine** Spalte 9 — frühere Angabe korrigiert), SCLC Tab. 9 die Spalten 3/6/9/12/18/24/36/48/60; „(X)“ ist in beiden Leitlinien nicht legendiert.
- Die hier gewählten **Empfehlungsgrade/Evidenzlevel** spiegeln die formal in der Leitlinie ausgewiesenen Werte; bei Konsensbasierten Empfehlungen (EK) ist kein Evidenzlevel zugeordnet — als `n/a` codiert.
- **Konsultationsfassungen** (z. B. S3-LL 5.01) sind nach Finalisierung nicht mehr abrufbar; Annahmen über ihren Inhalt bleiben UNSICHER — daher werden nur finale Fassungen gepinnt (§13.1).
- **Terminologie-Verifikation** belegt die Existenz und den Anzeigetext eines Codes, nicht die klinische Eignung der Zuordnung; ICF und MedDRA sind auf dem MII TermServ nicht verfügbar (MedDRA-Codes nur gegen das MII-ValueSet `mii-vs-onko-nebenwirkung-art` geprüft), die KDL seit 11/2026 ebenfalls nicht (§16).
- Die **Kliniker-Fundstellen** der Excel-Erhebung (S3-LL Kap. 14.x, Empf. 14.7/14.8) wurden zunächst ohne Wortlautprüfung übernommen; seit 2026-10-15 sind sie mit wörtlichem Zitat belegt und gegen die S3-LL Lungenkarzinom 5.1 geprüft (§14.8).
- Die **Zweitprüfung vom 2026-10-14** ist KI-gestützt (Verifizierer und je zwei Skeptiker); die konservative Regel „verwerfen, sobald eine Linse widerlegt“ kann berechtigte Korrekturen verworfen haben (88 Vorschläge, nicht angewendet). Die Primärquellen lagen als Textfassungen der PDFs vor; Tabellen- und Spaltenzuordnungen bleiben eine mögliche Fehlerquelle.
- **Mapping-Ziele** wurden gegen lokal geladene Paketstände geprüft (MII KDS bis 2027-Ballot, ISiK 6.0.0 u. a.); neuere Paketversionen können Canonicals oder Bindungen ändern.

## 16 v0.2.0 (Fortsetzung) — Aktualität der Primärquellen, oBDS 3.1.0, neue Quellen, Repo-Review

**Datum:** 2026-11-25 · **Auslöser:** Maintainer-Auftrag „Aktualität der Primärquellen recherchieren, neue Primärquellen aufnehmen und die Datenelemente abgleichen; über den MII TermServ Codes vorschlagen; danach das gesamte Repo prüfen, aufräumen und offene Punkte anzeigen“ · **KI-Unterstützung:** Claude Code (Opus 5.5) mit Read-only-Recherche- und Prüfagenten · **Werkzeuge:** MII TermServ (mTLS; `$lookup`/`$expand`, SNOMED CT 20260701 und Germany Edition 20261115), oBDS-XSD 3.0.5 und 3.1.0, `pdftotext`-Fassungen der neuen Quellen, `scripts/verify-quotes.py`, `scripts/verify-terminology.py`. Bericht: [`docs/reviews/2026-11-25-quellen-aktualitaet.md`](reviews/2026-11-25-quellen-aktualitaet.md).

### 16.1 Quellen und Pins

Alle klinischen Pins sind aktuell (S3-LL Lungenkarzinom 5.1, Palliativmedizin 3.0, Psychoonkologie 2.1, Onkopedia NSCLC 04/2025, SCLC 08/2026, Impfungen 05/2026, OCP 2nd ed./07/2025); die S3-LL Rauchen und Tabakabhängigkeit hat keine Nachfolgefassung. Neu: **oBDS-XML-Schema 3.1.0** (14.10.2026; Annahme ab 01.04.2027). ICD-10-GM 2026 gilt laut BfArM voraussichtlich bis Ende 2028; OPS 2027 ist veröffentlicht, aber noch nicht auf dem MII TermServ. Nicht verifizierbar waren die Versionsstände von mCODE/Genomics Reporting und KBV MIO (Seiten ohne Inhalt bzw. nicht abrufbar). Details: Bericht §2.

### 16.2 Neue Quellen (Freigabe der Maintainer:in, je Element bestätigt)

| Quelle | Elemente | Änderungstyp |
| --- | --- | --- |
| S3-LL Supportive Therapie 2.1 (Juni 2026, AWMF 032-054OL), Kap. 13 und 11.11 | `immuneRelatedAdverseEvent`, `adverseEventCtcae`, `adverseEventCtcaeGrade`, `treatmentSideEffectOrComplication`, `laboratoryPanelSurveillance`, `postTherapyComplication` | Quellen; bei `immuneRelatedAdverseEvent` zusätzlich Definition, Auslöser und 3 Codes; bei `laboratoryPanelSurveillance` offener Punkt |
| G-BA KFE-RL Abschnitt D III, § 38 (in Kraft 12.03.2026) | `screeningProgramEnrolment`, `followUpInterval` | Quelle, offene Punkte (Konflikt mit S3 Empf. 16.7) |
| STIKO-Empfehlungen 2026 (Epid Bull 4/2026) | `immunizationStatus` | Quelle, Definition (+ RSV), offene Punkte zusammengeführt |

11 neue Quellenangaben mit wörtlichem Zitat, 11/11 maschinell gegen die Quelltexte bestätigt. Quellenangaben im Katalog: 328 → 339.

### 16.3 oBDS 3.1.0

XSD-Vergleich 3.0.5 ↔ 3.1.0: CTCAE-Version 6.0 (15.3), `Morphologie_ICD_O_4` (Histologie, Tumorzuordnung), Topographie-Version 40, `TNM_Typ` mit `LV`, `B` und UICC `IB3`; alle übrigen referenzierten Felder unverändert. 18 Elemente mit oBDS-Mapping angepasst (Verweis auf XSD 3.1.0; inhaltliche Hinweise in `adverseEventCtcaeGrade`, `tumorHistology`, `tumorLocalisation`, `tnmStage`); zusätzlich offener Punkt in `adverseEventCtcae`.

### 16.4 Terminologie

434 Codings: 338 OK, 31 lokal, 65 nicht verifizierbar (KDL 58, ICF 4, MedDRA 3), 0 nicht gefunden, 0 inaktiv. **Die KDL ist auf dem MII TermServ nicht mehr abrufbar** (am 2026-10-15 noch verifiziert); die Codings bleiben unverändert. Alle SNOMED-Codes sind auch in der Germany Edition 20261115 aktiv. Ergänzt: 736252007 (`structuredFollowUpPlan`), 1360081003, 72527006, 439990003 (`immuneRelatedAdverseEvent`); Hinweis auf Teilentsprechungen in `palliativeCareTier`. `value_set.uri` der CTCAE-Elemente auf https://dctd.cancer.gov/research/ctep-trials/for-sites/adverse-events umgestellt.

### 16.5 Repo-Review und Aufräumen

28 Elemente geändert (Liste: Bericht §6), keine Versionssprünge (nicht brechend, innerhalb des unveröffentlichten Sprungs seit `v0.1.0-rc.2`). Doku: 86 Korrekturen in 19 Dateien, Glossar-Ergänzungen (Freigabe: Regelwerke + Kodierstandards; Lesehilfe §21), neues Issue-Formular `change-data-element.yml`, README-Hinweise „Schnellstart“/„Reifegrad“, CI-Drift-Check über `catalog/` und `docs/phases-overview.md`, Excel-Vorlage neu erzeugt. Verifikation: `validate.py` 112/112 OK, Katalog neu gebaut, `skill-lint` OK, Dubletten 57/54/1 (unverändert), offene Punkte im Katalog 120 → 122.

### 16.6 Offene Punkte

**Fachlich (klinisches Review)**

1. `screeningProgramEnrolment`/`followUpInterval`: Zugang zum LDCT-Screening nach fünf Jahren Nachsorge — KFE-RL § 38 Abs. 3 („Behandlung oder Nachbehandlung“ → kurative Versorgung) vs. S3 Empf. 16.7; Statusangabe im Element.
2. `laboratoryPanelSurveillance`: ICI-spezifisches Monitoring (S3-LL Supportive Therapie Tab. 99) in die Definition aufnehmen oder als eigenes Element führen.
3. `immunizationStatus`: therapiebedingte Besonderheiten (Lebendimpfungen, Impfzeitpunkt vor Immunsuppression) im Element oder in `recommendationsForPrimaryCare`/`riskFactorAndAlert`.
4. Weiterhin offen aus §14.6: 125 `issues[]` im Katalog (Stand nach §16.8), verworfene Vorschläge der Zweitprüfung, `responsiblePrimaryCarePhysician` 0..1, Nur-Ballot-Profile, `dependsOn`-Semantik (vier Zyklen), Rolle der KDL-Codings in Code-Elementen (`complexityLevel`, `illnessPhase`, `palliativeCareTier`, `recistResponse`, `structuredFollowUpPlan`).

**Terminologie und Standards**

5. KDL fehlt auf dem MII TermServ — Rückfrage beim TermServ-Betrieb bzw. bei der DVMD; bis dahin 58 Codings unverifiziert.
6. OPS 2027 (gültig ab 01.01.2027): die 18 OPS-Codes prüfen, sobald die Version auf dem MII TermServ liegt.
7. Versionsstände mCODE/Genomics Reporting und KBV MIO (Patientenkurzakte, Impfpass) bei Erreichbarkeit nachprüfen.
8. ICD-O-4: Umstellung von `tumorHistology`/`tumorLocalisation` erst nach abgestimmter deutscher Übersetzung; CTCAE 6.0 in MII KDS (Ballot kennt nur 4/4.03/5.0) beim nächsten Release prüfen.
9. S3-LL Rauchen und Tabakabhängigkeit (Gültigkeit abgelaufen): Neufassung beobachten.

**Repository**

10. Größere Verständlichkeits-Verbesserungen (nicht umgesetzt): generierte Liste aller offenen Punkte (`docs/open-issues.md`), Spalten Definition/Status/Link in `docs/phases-overview.md` und der CSV, Steckbrief-Seiten je Element, deutsche Feldreferenz aus dem Schema, CSV-Exporte aller Mappings und Codings, englische Kurzfassung bzw. `label_en` (0/112), UTF-8-BOM oder Importhinweis für die CSV, Excel-Vorlage mit Blatt „Bestand“.
11. `.gitattributes` schließt CONTRIBUTING, RUNNERS, `.github/` u. a. vom Zenodo-Archiv aus; Links darauf sind im Archiv tot.
12. AGENTS.md Regel 6 („keine git-Operationen“) widerspricht `git status`/`git log` in den Skills `data-element-validator` und `ai-usage-curator` — lesende git-Aufrufe erlauben oder aus den Skills entfernen.
13. `.github/CODEOWNERS` enthält nur Platzhalter-Teams; klinische Reviewer:innen benennen (AI_USAGE §11 Nr. 6).
14. `provenance.git_commit` ist in 112/112 Elementen leer; `endorsing_authority` „MiHUB Konsortium AP8“ auch bei Hausarzt-Elementen; das JSON-Schema trägt keine Versionsnummer.
15. Branch-Schutz und Sichtbarkeit des Repos sind in `docs/github-workflow.md`, `RUNNERS.md` und der go-public-Checkliste unterschiedlich beschrieben.
16. `ai-usage-curator`-Lauf empfehlenswert (EU-Leitlinien zu Art. 50, angekündigt für Q2 2026; Nutzungsprotokoll 2026-11-25 nur knapp ergänzt).
17. Release 0.2.0-rc.1: PR #15 (→ `dev`) und gestapelter PR #16 (Screening-Vorbereitung) offen; die Änderungen dieses Prüflaufs liegen seit 2026-11-26 in einem eigenen, auf #15 gestapelten Draft-PR (§16.8).
18. Datenschutz: Der Mappen-Auszug `docs/reviews/2026-10-13-erhebungen.md` (als unveränderliche Momentaufnahme gekennzeichnet) nennt in der Spalte „Anmerkungen/Beziehungen“ der Nachsorge-WG (5 Zeilen) den Namen der kommentierenden Person; entscheiden, ob eine Rollenangabe genügt (§16.7).
19. Merge-Abstimmung PR #15/#16: #16 legt ebenfalls `GLOSSARY.md` §21 an, nummeriert im Audit-Log „Limitationen“ auf §16 um und führt die Quellenwerte `G-BA KFE-RL`/`LuKrFrühErkV` ein — kollidiert mit §21 „Lesehilfe“, §16 dieses Prüflaufs und der Quelle `andere` in `screeningProgramEnrolment`.

**GitHub-Issues (angelegt 2026-11-25, einheitliches Schema Problembeschreibung · Fundorte · Lösungsvorschläge/Optionen, ohne personenbezogene Angaben; Entwurf und Gegenprüfung je Issue durch zwei Agenten):**

| Issue | Thema | Bezug |
| --- | --- | --- |
| [#17](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/17) | Übergang Nachsorge → LDCT-Früherkennung (KFE-RL § 38 Abs. 3 vs. S3 Empf. 16.7) | Nr. 1 |
| [#18](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/18) | ICI-Labormonitoring (`laboratoryPanelSurveillance`) | Nr. 2 |
| [#19](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/19) | KDL nicht mehr auf dem MII TermServ | Nr. 5 |
| [#20](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/20) | Rolle der KDL-Codings in Code-Elementen | Nr. 4 |
| [#21](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/21) | `dependsOn`-Semantik, vier Zyklen | Nr. 4 |
| [#22](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/22) | Beobachtungsliste Standards/Terminologien | Nr. 6–9 |
| [#23](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/23) | Kodierungslücken (lokale Codes, pending-mapping) | Nr. 4 |
| [#24](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/24) | Lesbare generierte Sichten | Nr. 10 |
| [#25](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/25) | AGENTS.md Regel 6 vs. git in Skills | Nr. 12 |
| [#26](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/26) | Klinisches Review-Board, CODEOWNERS | Nr. 13, 15 |
| [#27](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/27) | Merge-Abstimmung PR #15/#16 | Nr. 17, 19 |
| [#28](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/28) | `followUpInterval`: flexibles Raster (WG-Kommentar) | §16.7 |
| [#29](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/29) | Komplikation der auslösenden Therapie zuordnen | §16.7 |
| [#30](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/30) | Datenerhebung in der Sterbephase | §16.7 |
| [#31](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/31) | `recurrenceOrSecondPrimary` aufteilen | §16.7 |
| [#32](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/32) | Pflegegrad (SGB XI) als eigenes Element | §16.7 |

Nicht als Issue angelegt (Entscheidung der Maintainer:in bzw. geringe Tragweite): Nr. 3 (Impfstatus-Besonderheiten), Nr. 11 (Zenodo-Archiv, tote Links), Nr. 14 (`git_commit`, `endorsing_authority`, Schema-Version), Nr. 16 (Curator-Lauf), Nr. 18 (Personenbezug im Erhebungsauszug).

**Offene PRs (geprüft 2026-11-25, nicht gemergt):** #15 und #16 sind technisch mergebar (CI grün), haben aber keine Reviews und enthalten offene Punkte, die eine menschliche Entscheidung brauchen (#15: klinische Review-Checkliste, `dependsOn`-Semantik, Hinweis „Nicht mergen ohne Review“; #16: Entscheidungsfragen E1–E24, DPIA, gestapelt auf #15). Zudem untersagt AGENTS.md Agenten das Selbst-Mergen und git-Operationen, und die Änderungen dieses Prüflaufs lagen zu diesem Zeitpunkt noch nicht im PR (seit 2026-11-26 eigener Draft-PR, §16.8).

### 16.7 Abgleich der Erhebungsunterlagen (TU-Datashare)

**Auftrag (2026-11-25):** prüfen, inwieweit die Elemente und Kommentare der auf dem TU-Datashare abgelegten Unterlagen im Katalog berücksichtigt sind. Geprüft (read-only, Kopie nur im Sitzungs-Scratchpad): `datenelement-erhebung (1)-Amed.xlsx`, Erhebungsmappe der Nachsorge-WG und kommentiertes Word-Dokument der Nachsorge-WG (kommentierte Fassung der Phasen-Übersicht v0.1 mit nachverfolgten Ergänzungen und fünf Reviewer-Kommentaren vom 2026-06-12; die Word-Datei selbst war im Repo nicht erwähnt, ihre Inhalte hat die WG in die Erhebungsmappe übernommen).

| Befund | Ergebnis |
| --- | --- |
| Excel-Mappen | inhaltlich identisch mit dem Auszug `docs/reviews/2026-10-13-erhebungen.md` (116 Zeilen, 0 Abweichungen; Allgemeinmedizin DE-040…060 leer); keine Zellkommentare, aber die fünf Word-Kommentare stehen in der Spalte „Anmerkungen/Beziehungen“ der WG-Mappe (DE-010, -011, -014, -015, -047) und damit auch im Auszug; Blätter Datennutzung/Codes nur Beispielzeilen |
| Zeilen → Katalog | vollständig zugeordnet: Nachsorge-WG 51 bestätigt, 5 zusammengeführt, 22 neue Elemente; Allgemeinmedizin 38 Zeilen in `primary-care` (§13.4) |
| Word: Ergänzungen (Zeilen, Absatz „Weitere Aspekte“) | Zeilen in die WG-Mappe übernommen und berücksichtigt; der Absatz „Weitere Aspekte“ steht nur im Word-Dokument; „Pflegebedarf/-grad“ nur allgemein in `socialSituation` („Pflege-/Unterstützungsbedarf“), Pflegegrad nach SGB XI nicht als eigene Angabe |
| Word-Kommentar zu `smokingStatus` („Definieren“) | berücksichtigt (Definition 2026-10 neu gefasst, Version 0.2.0) |
| Word-Kommentar zu `recurrenceOrSecondPrimary` (Rezidiv und Zweittumor getrennt, Lokalisation) | als offener Punkt geführt (Trennung nach MII/oBDS, Lokalisation), Entscheidung offen |
| Word-Kommentar zu `postTherapyComplication` (für die Hausarztpraxis zu allgemein; Zuordnung zu OP/Chemo/RT; Beratungsanlass z. B. Müdigkeit) | teilweise: `reasonForEncounter` und `treatmentSideEffectOrComplication` (Phase `primarycare`) decken den Beratungsanlass bzw. die Diagnose ab; eine Zuordnung der Komplikation zur auslösenden Therapie fehlt |
| Word-Kommentar zu `followUpInterval` (flexibel; anfangs wöchentlich/monatlich, später jährlich) | nicht berücksichtigt (weicht von S3 Empf. 16.7 und Onkopedia ab; als klinische Frage offen) |
| Word-Kommentar zur Palliativversorgung (Datenerhebung vs. Respekt vor dem Sterbenden) | nicht als offener Punkt geführt (nur allgemein: sensible Elemente, Methodik §4.2) |

Wortlaut der Reviewer-Kommentare (Word-Fassung der Phasen-Übersicht v0.1, Nachsorge-WG, 2026-06-12; in der Erhebungsmappe Spalte „Anmerkungen/Beziehungen“). Beim Abgleich am 2026-10-13 (§13.4) wurden die zugehörigen Zeilen als „Bestand bestätigt“ geführt; die Kommentare selbst wurden dabei nicht als offene Punkte umgesetzt. Der Auszug enthält in dieser Spalte den Namen der kommentierenden Person (Datenschutz prüfen, siehe §16.6).

| Bezug | Kommentar |
| --- | --- |
| `followUpInterval` | „Flexibel gestalten. Zu Beginn der Nachsorge eher 1x wöchentlich oder monatlich. Später 1x jährlich“ |
| `postTherapyComplication` | „Für Hausarzt sehr allgemein. Komplikation zuordnen zu Operation/Chemo/Strahlentherapie. Wenn das überhaupt möglich ist. Patient kommt mit Beratungsanlass Müdigkeit.“ |
| `recurrenceOrSecondPrimary` | „Zwei unterschiedliche Dinge. Eher getrennt auflisten. Ebenso ist die Lokalisation relevant“ |
| `smokingStatus` | „Definieren“ |
| Phase Palliativversorgung | „Wie letztens diskutiert. Datenerhebung vs. Respekt vor dem Sterbenden“ |

**Umsetzung (Freigabe der Maintainer:in, 2026-11-25):** Die drei nicht bzw. nur teilweise berücksichtigten Kommentare sind als offene Punkte (`issues`) eingetragen in `followUpInterval`, `postTherapyComplication`, `dyingPhaseDiagnosed` und `illnessPhase` (Querverweis wegen „täglich in Sterbephase“). Die Texte wurden je Kommentar entworfen und von zwei unabhängigen Prüfern (Treue zum Kommentar/Dubletten; Quellenbeleg) gegengeprüft und zusammengeführt. Leitlinienabweichende Wünsche sind als solche gekennzeichnet, nicht übernommen. Umsetzungsvorschläge: `docs/reviews/2026-11-25-umsetzungsvorschlag-wg-kommentare.md`. Offene Punkte im Katalog: 122 → 126.

### 16.8 Commit und Review-PR (2026-11-26)

**Auftrag der Maintainer:in (2026-11-26):** die Änderungen vom 2026-11-25 committen und als PR zur Review vorlegen. Für diesen Schritt gilt die ausdrückliche Anweisung anstelle der Regel „keine `git`-Operationen durch Agenten“ (AGENTS.md Nr. 6); gemergt wird nicht.

- Branch `feat/source-check-2026-11-25`, abgezweigt von `feat/guideline-resync-terminology-primarycare` (PR #15, Stand `0b18f6f`).
- Sechs Commits: Tooling (Issue-Formulare, Element-Vorlage, CI-Drift-Check, Skripte, Skills) · 30 Elemente · Audit-Log, Berichte und Glossar · Doku-Aufräumen · neu erzeugter Katalog · Korrekturen aus der Gegenprüfung (unten).
- Draft-PR gegen `feat/guideline-resync-terminology-primarycare`, damit die Review nur die Änderungen dieses Prüflaufs zeigt; nach Freigabe fließen sie in PR #15 ein.
- Vorab lokal geprüft: `validate.py` 112/112 OK, `build-catalog.py` ohne Drift, `validate-agent-skills.py` OK; Zitate der neuen Quellen 11/11 gefunden (die übrigen 328 Zitate ohne lokale Textfassung, in diesem Lauf nicht erneut geprüft); relative Links der geänderten Markdown-Dateien geprüft; Diff vor dem Push auf Personenbezug und Zugangsdaten geprüft.

- **Gegenprüfung vor dem Push:** fünf unabhängige Prüfer (Commit-Nachrichten, PR-Text, Datenschutz und Zugangsdaten, inhaltliche Review-Risiken), deren Befunde je ein weiterer Prüfer zu widerlegen versuchte; 25 Befunde, davon 18 bestätigt, kein Datenschutzbefund. Commit-Nachrichten und PR-Text danach korrigiert (u. a. oBDS-Umstellung in 18 statt 17 Elementen).
- **Korrekturen mit Freigabe der Maintainer:in (2026-11-26):** Zählung der oBDS-Umstellung 17 → 18 in §16.3, `docs/methodology.md` und im Prüfbericht (dort zusätzlich „12 weitere“ → 14 Elemente); KDL-Status in `docs/methodology.md` §2 und `AI_USAGE.md` §3; Hilfetext der Evidenzlevel in `scripts/_elicitation.py` (Erhebungsmappe neu erzeugt); Aufzählung der CodeSystems im Docstring von `scripts/build-fhir-logical-models.py`.
- **`adverseEventCtcaeGrade`:** erledigten offenen Punkt zur `value_set.uri` entfernt (die URI wurde am 2026-11-25 umgestellt; im Schwester-Element `adverseEventCtcae` war der Hinweis schon entfernt); offene Punkte im Katalog 126 → 125 (README, Release-Notes, §16.6 Nr. 4, Umsetzungsvorschlag).
- **`immuneRelatedAdverseEvent`:** Einstufung der erweiterten Definition („unter oder nach“ ICI-Therapie, offene Organliste) als nicht brechend bestätigt; Begründung im history-Eintrag 0.1.1 ergänzt. Die Regel im Umsetzungsvorschlag ist angeglichen: Minor-Sprung nur bei Verengung oder Umdeutung bereits erfasster Werte.
- **GitHub-Labels** `data-element`, `element-feedback`, `klinik-spur`, `needs-triage` im Repo angelegt (Freigabe 2026-11-26). Die Issue-Formulare vergeben sie, sie existierten aber nicht; ohne `data-element` startete der Dubletten-Check (`.github/workflows/duplicate-check.yml`) bei Formular-Issues nie.
- **Issues #17–#32** (Freigabe der Maintainer:in, 2026-11-26): Branch-Hinweis auf `feat/source-check-2026-11-25` (Draft-PR #33) aktualisiert; in #24 und #28 zusätzlich der Zähler offener Punkte 126 → 125; die übrigen Texte unverändert.

### 16.9 Entbehrliche Dateien (2026-11-27)

**Auftrag der Maintainer:in (2026-11-26):** das Repo auf entbehrliche und ungenutzte Dateien prüfen und zur Prüfung auflisten. Durchsucht wurden alle 193 versionierten Dateien (Stand Branch `feat/source-check-2026-11-25`) und die lokalen, nicht versionierten Dateien. Vier Prüfer suchten aus verschiedenen Blickwinkeln, je ein weiterer versuchte jeden Kandidaten zu widerlegen, zum Schluss folgte eine Lückensuche.

**Entfernt (Freigabe der Maintainer:in, 2026-11-27):**

- `RUNNERS.md` — Anleitung für self-hosted Runner als Notlösung, solange das Repo privat war. Das Repo ist öffentlich, kein self-hosted Runner ist registriert, alle sechs Workflows laufen auf `ubuntu-latest` (geprüft 2026-11-27). Verweise angepasst:
  - `.gitattributes` (Eintrag `export-ignore` entfernt);
  - `docs/go-public-checklist.md` §5 (Runner-Punkt als erledigt markiert, Sicherheitshinweis zu Fork-PRs übernommen) und §7 (Hinweis auf geblockte Runner entfernt);
  - `docs/github-workflow.md` §3 (Runner-Hinweis mit demselben Sicherheitshinweis);
  - Kommentar in `.github/workflows/release-please.yml`.

  Damit sind §16.6 Nr. 11 (für `RUNNERS.md`) und Nr. 15 zum Teil erledigt; die älteren Einträge bleiben unverändert.
- Lokal, nicht versioniert: `.DS_Store` und `derived/fhir-logical-model/_schema/MiHUBDataElement.fsh` (veraltete Ausgabe vom 2026-05-04 mit einem zweiten, alten Logical Model; der Generator räumt seinen Ausgabeordner nicht auf).

**Nicht umgesetzt (Befunde zur Entscheidung):**

- `skills/SKILLS_SETUP.md` in `skills/README.md` zusammenführen.
- Excel-Spur nur einmal beschreiben (`templates/README.md` vs. howto §A2; „zweites Blatt“ in `CONTRIBUTING.md` ist das dritte).
- `docs/go-public-checklist.md`: offene Punkte in Issues überführen, §7 nach `docs/github-workflow.md`, danach entfernen.
- `.codex/skills` nach `.agents/skills` umziehen (Herstellerangaben vorher prüfen).
- `docs/github-workflow.md`: Branch-Schutz und CODEOWNERS-Kopie korrigieren.
- Dubletten-Check schreibt bei jedem `opened`/`edited`/`labeled` einen neuen Kommentar. Seit es die Labels gibt (§16.8), kommen so mehrere gleiche Kommentare je Formular-Issue zustande. → erledigt, §16.10.
- `link-check.yml` von GitHub wegen Inaktivität deaktiviert.
- `.github/CODEOWNERS` ohne Wirkung (unbekannte Owner); `docs/howto-add-element.md` schreibt CODEOWNERS fälschlich die Zuweisung von Issues zu.
- Pfadfilter in `validate.yml` ohne `catalog/**` und `docs/phases-overview.md`.
- Lücken in `.gitignore` (Office-Sperrdateien, Zertifikate/Schlüssel, Prüfberichte, Leitlinien-Textfassungen).
- `elements/_incoming/` wird von den Skripten nicht ausgeschlossen.
- Uneinheitliches Pinning der Actions (für `duplicate-check.yml` erledigt, §16.10); zwei vermutlich tote relative Links in Vorlagen.

Einzelbelege: Antwort an die Maintainer:in vom 2026-11-26.

### 16.10 Dubletten-Check repariert (2026-11-27)

**Auftrag der Maintainer:in (2026-11-27):** den Dubletten-Check reparieren. Freigegeben wurden außerdem: genau ein Kommentar je Issue, der bei Bearbeitung ersetzt wird; Actions auf die aktuellen Versionen heben und per Commit-SHA fixieren.

**Fehler:** `.github/workflows/duplicate-check.yml` lief bei `opened`, `edited` und jedem `labeled`, und jeder Lauf schrieb einen neuen Kommentar. Das Formular „Neues Datenelement“ vergibt drei Labels, ein neues Issue hätte also bis zu vier gleiche Kommentare bekommen und jede Bearbeitung einen weiteren. Bisher ist das nie aufgetreten, weil die Labels fehlten (alle 67 Läufe übersprungen).

**Änderung** (nur `.github/workflows/duplicate-check.yml`):

- `labeled` löst nur noch beim Label `data-element` aus; die Labelprüfung vergleicht exakt statt per Teilzeichenkette.
- Der Kommentar trägt eine unsichtbare Markierung. Spätere Läufe suchen ihn (Markierung und Konto `github-actions[bot]`) und ersetzen ihn, statt einen weiteren anzulegen.
- Läufe je Issue laufen nacheinander (`concurrency`), damit `opened` und `labeled` beim Anlegen nicht beide einen Kommentar anlegen.
- Der Issue-Text wird zur Laufzeit frisch gelesen, nicht aus dem Ereignis übernommen.
- Exit-Code 1 des Skripts bedeutet „Dublette gefunden“ und gilt als fertiger Bericht. Nur ein Bericht ohne Schlusszeile oder ein anderer Exit-Code gilt als Fehler: Dann steht ein Hinweis im Kommentar, und der Lauf wird als fehlgeschlagen markiert.
- Das Token sehen nur noch die zwei Schritte, die GitHub aufrufen; `persist-credentials: false`.
- `actions/checkout` v4 → v7.0.1 (`3d3c42e5aac5ba805825da76410c181273ba90b1`) und `actions/setup-python` v5 → v7.1.0 (`6d4fd22b20465ccc0f7354476588e8df7c9ca0e0`), beide per Commit-SHA fixiert. Die SHAs sind über die GitHub-API gegen die Tags geprüft; laut Release-Notes betreffen die v7-Änderungen die genutzten Eingaben nicht.

Doku: `docs/github-workflow.md` §3 Nr. 3.

**Prüfung:**

- Lokal: YAML gültig, `shellcheck` ohne Befund.
- Probeläufe mit nachgebildetem `gh` für vier Fälle:
  - Kommentar neu anlegen;
  - vorhandenen Kommentar ersetzen;
  - Dublette (Exit-Code 1, Bericht bleibt sichtbar);
  - Absturz (Hinweis im Kommentar, Lauf rot).
- Gegenprüfung durch vier unabhängige Prüfer (GitHub-Semantik, Sicherheit, Shell/`gh`/`jq`, Zielerfüllung), deren Befunde je ein weiterer Prüfer zu widerlegen versuchte, dazu eine Lückensuche. Bestätigt und eingearbeitet:
  - die Behandlung von Exit-Code 1 (im ersten Entwurf als Fehler gewertet);
  - der Zuschnitt des Tokens auf die zwei GitHub-Schritte.
- Ein Testlauf auf GitHub steht aus: Issue-Ereignisse nutzen die Workflow-Datei auf `main`, die Änderung wirkt also erst nach dem Merge dorthin.

**Offen:**

- Verglichen wird mit dem Stand auf `main`, nicht mit `dev`. Dort liegen derzeit 51 Elemente, die übrigen 61 nur in PR #15 (geprüft 2026-11-27); `ref: dev` beim Checkout wäre eine eigene Entscheidung.
- Bis zum Merge nach `main` gilt dort der alte Stand mit dem Mehrfachkommentar.
- Nicht dokumentiert ist, ob ein übersprungener Job die Warteschlange der `concurrency`-Gruppe berührt. Ausnahmefall: Ein nicht passendes Label direkt nach einer Bearbeitung könnte die Aktualisierung des Kommentars ausfallen lassen.

**Commit und Push (Auftrag der Maintainer:in, 2026-11-27):** die Änderungen aus §16.9 und §16.10 als ein Commit (`fda8c99`) auf `feat/source-check-2026-11-25`, am selben Tag auf Anweisung gepusht; Draft-PR #33 zeigt ihn als Commit 8, die PR-Beschreibung ist um ihn ergänzt (Freigabe 2026-11-27). Für diese Schritte gilt die ausdrückliche Anweisung anstelle der Regel „keine `git`-Operationen durch Agenten“ (AGENTS.md Nr. 6).

## 17 v0.2.0 (Fortsetzung) — Umsetzung der Nutzbarkeitsprüfung (2026-11-28 bis 2026-12-03)

**Auftrag der Maintainer:in (2026-11-28)**, je Paket der Nutzbarkeitsprüfung vom 2026-11-27 (Bericht `docs/reviews/2026-11-27-nutzbarkeit.md`, bisher nur auf dem lokalen Branch `docs/usability-review-2026-11-27`): 2 vervollständigen · 3 einfachen Vorschlag erarbeiten · 4 im Pfad-Repo prüfen und die Kategorien der Zuordnung hinterfragen · 5 Adresse auf `mihub.digital` anpassen, Verbesserungen vorschlagen bzw. umsetzen · 6 Mappings prüfen und angeben · 7 Lizenzbedingungen prüfen und anwenden · 8 Sprache Deutsch, Alternativen für Zenodo prüfen · 9 und 10 Vorschläge erarbeiten · 11 Skripte korrigieren. Paket 1 (veröffentlichter Stand) war nicht Teil des Auftrags.

**KI-Unterstützung:** Claude Code (Fable 5.2) mit KI-Sub-Agenten. Je Paket ein Agent für Recherche und Entwurf, ein zweiter für die Gegenprüfung; die Änderungen an Skripten, Schema und Doku hat ein eigener Review-Lauf geprüft (§17.8). Keine Person hat die Inhalte fachlich oder rechtlich geprüft. Stand 2026-12-03, vor dem Commit: Alle Änderungen lagen nur im Arbeitsbaum von `feat/source-check-2026-11-25`.

### 17.1 Generierte Sichten (Paket 2)

- `scripts/build-catalog.py` neu gefasst. `catalog/data-dictionary.csv` ist eine flache Sicht mit 33 Spalten (bisher 25): Listenfelder (Codings, Mappings, Quellen) sind vollständig und mit ` | ` getrennt; neu sind `uuid`, `definition_de`, `publication_status` und Zähler. Die bisherigen Spalten mit nur dem ersten Eintrag entfallen (`value_set_system`, `value_set_code_example`, `standard_mapping_primary`, `standard_mapping_resource`, `guideline_source`, `guideline_section`, `recommendation_grade`, `evidence_level`); an ihre Stelle treten die vollständigen Spalten.
- Neu: `catalog/codings.csv`, `catalog/mappings.csv`, `catalog/references.csv` (Langformat, eine Zeile je Eintrag; das wörtliche Zitat steht nur im YAML) und `catalog/statistics.md` (Kennzahlen).
- `docs/phases-overview.md`: 10 Spalten; alle Codings, Standards und Quellen je Element in Kurzform (Quellen mit Fundstelle und Empfehlungsgrad), Name als Link auf die YAML, Zeile mit Mapping-Abdeckung je Phase. Die Sammelquelle `andere` erscheint mit dem Kurztitel aus `version`.
- Doku angepasst: `README.md` („Vollsicht“ und „REDCap-kompatibel“ ersetzt, neue Dateien), `docs/methodology.md` §4.1 und §7, `docs/howto-add-element.md`, `AGENTS.md`, `.github/copilot-instructions.md`, `skills/data-element-validator/SKILL.md`, `docs/releases/v0.2.0-rc.1.md`.

### 17.2 Skripte und CI (Paket 11)

- `scripts/build-catalog.py`: `--help`, `--check` (schreibt nichts, Exit-Code 1 bei Abweichung), `--out DIR`; Reihenfolge der Elemente unabhängig vom Betriebssystem.
- `scripts/validate.py`: `--help`, Ordner als Argument, Prüfung der Formate `date` und `uuid`, lesbare Meldung bei nicht lesbaren Dateien, Ausgabe immer in UTF-8, Regel zur Sprachangabe (§17.4).
- `scripts/check-duplicates.py`: Ausgabe immer in UTF-8; Exit-Codes 0 = keine Dublette, 1 = Dublette, 2 = technischer Fehler; die eigene Datei wird aus dem Vergleich ausgenommen (Schritt B6.5 der Anleitung meldete sonst jedes Element als Dublette seiner selbst).
- `.github/workflows/validate.yml`: Drift-Prüfung über `build-catalog.py --check` (erkennt auch nie eingecheckte Sichten); `docs/github-workflow.md` §3 Nr. 1 entsprechend angepasst.
- `schemas/TEMPLATE.element.yaml`: Datumsangaben in Anführungszeichen (die Vorlage validierte nach dem Ausfüllen nicht).

### 17.3 Basisadresse und FHIR-Ableitung (Paket 5)

- Basisadresse auf Anweisung der Maintainer:in von `mihub.de` auf `mihub.digital` umgestellt: `$id` des Schemas (`https://mihub.digital/schemas/data-element.schema.json`) und Default `--namespace-base` des FHIR-Generators (`https://mihub.digital/fhir`). Die Domain ist erreichbar (geprüft 2026-11-28); unter der Schema-Adresse liegt noch keine Datei (HTTP 404).
- `scripts/build-fhir-logical-models.py`: Codes und Einheiten mit Schrägstrich bleiben unverändert (z. B. ICD-O-3 `8140/3`, UCUM `kg/m2`; bisher zu `8140-3`, `kg-m2` verfälscht); Kurztexte für alle Elemente des Logical Model; neue Ausgabe `sushi-config.yaml`; das erzeugte README ist mit dem aktuellen SUSHI-Aufruf neu gefasst; `definition_en` wird ausgegeben; der Generator liest die geschriebenen Codes zurück und bricht bei Abweichung ab. Geprüft mit SUSHI 3.20.0: 0 Fehler, 0 Warnungen (vorher 60 Fehler).
- Neu `scripts/_codesystems.py`: gemeinsame Tabelle Codesystem-Kürzel → System-URI für FHIR-Generator und `verify-terminology.py`. Geändert im Generator: KDL `http://dvmd.de/fhir/CodeSystem/kdl`, ICD-O-3 `http://terminology.hl7.org/CodeSystem/icd-o-3`, MedDRA `https://www.meddra.org` (bisher OIDs); in `verify-terminology.py`: MedDRA (bisher `…/CodeSystem/mdr`). Beleg: Pakete `dvmd.kdl.r4#2026.0.0` und `hl7.terminology.r4#7.5.0`. `GLOSSARY.md`: KDL-Kennung berichtigt (URI; die OID wechselt je Jahrgang, 2026: `1.2.276.0.76.5.562`). Schema: Beschreibung von `value_set.uri` berichtigt (Beispiel einer ValueSet-URL statt KDL-OID, Verweis auf `scripts/_codesystems.py`).
- `docs/howto-add-element.md` §C: welcher Schlüssel stabil bleibt (`uuid`, `name`; Ausnahme Major-Sprung).
- Nicht umgesetzt, als Vorschlag im Prüfbericht: Rolle je Coding (Element, Antwortwert, Kontext), Bezugsrahmen der Kardinalität, Vokabular für `frequency_pattern`, deutsche Anzeigetexte je Coding, CodeSystem für die lokalen Codes (Issue #23), CI-Lauf mit SUSHI.

### 17.4 Sprachangabe (Paket 8)

- `iso13972_metadata.language` in allen 112 Elementen von `[de, en]` auf `[de]` gesetzt (Anweisung der Maintainer:in; Inhalte liegen nur auf Deutsch vor, `label_en` ist in keinem Element gefüllt). Kein Versionssprung: Die 51 veröffentlichten Elemente tragen schon eine noch nicht veröffentlichte Version, die 61 neuen bleiben bei `0.1.0`; der Vermerk steht im letzten Eintrag von `provenance.history`.
- Schema-Beschreibung, Vorlage, Anleitung und Excel-Import angeglichen; `validate.py` lässt `en` nur zu, wenn die englischen Inhalte gepflegt sind.

### 17.5 Lizenzhinweise (Paket 7)

- `README.md`: Abschnitt „Lizenz und Drittinhalte“ (eigene Lizenzen je Ordner, soweit festgelegt; Hinweise zu LOINC, SNOMED CT, BfArM-Klassifikationen, KDL, MedDRA, UCUM, HL7; wörtliche Zitate sind Zitate nach § 51 UrhG und nicht von CC BY erfasst). Neu `NOTICE.md` (Hinweise je Rechteinhaber mit Quelle, gelesen 2026-11-28). `DISCLAIMER.md` § 8 (DE/EN) ergänzt. `CITATION.cff`: Kommentar zur Lizenzangabe. `.github/scripts/validate-agent-skills.py`: SPDX-Kopf. `.gitattributes`: `NOTICE.md` in der Liste des Release-Archivs.
- Bewusst nicht gesetzt: jede Aussage über eine vorhandene Lizenz oder Erlaubnis (kein „used by permission“). Als „in Klärung“ gekennzeichnet: SNOMED CT (Affiliate-Lizenz), MedDRA (3 Codings), ATC (11), KDL (58), ICD-O-3/ICF (deutsche Fassungen nur für Deutschland bestimmt; 3 von 4 ICF-Anzeigetexten weichen vom amtlichen Titel ab).

### 17.6 Standard-Mappings (Paket 6)

Geprüft wurden alle Mappings der Phasen Nachsorge, Surveillance und Palliativ, die 15 MII-Mappings ohne Version und 8 Hausarzt-Mappings als Stichprobe (Berichte `docs/reviews/2026-11-28-nutzbarkeit-umsetzung/06a-mappings-palliativ.md`, `06b-mappings-surveillance.md`, `06c-mappings-nachsorge.md`; je Eintrag ID, Ziel, Beleg). Kein vorhandenes Mapping war falsch.

**Freigabe der Maintainer:in (2026-12-03), je Gruppe mit Nennung der Elemente; 118 Änderungen an 115 Einträgen in 70 Elementen (82 neue, 33 geänderte Einträge; bei `patientContactMasterData`, `reasonForEncounter` und `responsiblePrimaryCarePhysician` treffen Versionsangabe und formale Korrektur denselben Eintrag), Mappings 153 → 235:**

| Gruppe | Änderungen | Elemente |
| --- | --- | --- |
| formale Korrektur vorhandener Einträge (Profil-URL, eine Ressource je Eintrag, Pfad) | 22 | `abdominalUltrasoundFollowUp`, `advanceDirectiveDocument`, `chestXRayFollowUp`, `consultationModality`, `ctAbdomenFollowUp`, `ctThoraxScan`, `firstFollowUpVisitDate`, `followUpHistoryFinding`, `followUpVisitDate`, `patientContactMasterData`, `petCtFollowUp`, `qualityOfLifeScore`, `reasonForEncounter`, `rehabilitationAndSocialCounselling`, `rehabilitationMeasure`, `responsiblePrimaryCarePhysician`, `screeningProgramEnrolment`, `structuredFollowUpPlan`, `structuredSurveillancePlan`, `survivorshipCarePlan`, `treatmentDecisionDocumentation` |
| Versionsangabe ergänzt (MII Basis 2026.0.1, Laborbefund 2026.0.3) | 15 | `acuteIntercurrentIllness`, `birthYear`, `bronchoscopyFollowUp`, `cancerDiagnosis`, `comorbidity`, `followUpVisitDate`, `laboratoryTestFollowUp`, `lastPracticeContactDate`, `patientContactMasterData`, `patientName`, `postInductionEvaluationDate`, `reasonForEncounter`, `responsiblePrimaryCarePhysician`, `surveillanceVisit`, `treatmentSideEffectOrComplication` |
| neues spezifisches Ziel (oBDS 3.1.0, MII KDS, KBV-Basisprofil, KBV PIO Überleitungsbogen) | 37 | `adverseEventCtcae`, `advanceDirectiveDocument`, `brainMriFinding`, `brainMriHighRisk`, `brainMriUnderTherapy`, `ctAbdomenFollowUp`, `ctThoraxFinding`, `ctThoraxScan`, `distressThermometerScore`, `ecogPerformanceStatusSurveillance`, `functionalStatus`, `immuneRelatedAdverseEvent`, `molecularResistanceFinding`, `molecularRetestingCtdna`, `painIntensityNrs`, `petCtFollowUp`, `phq9DepressionScore`, `postTherapyComplication`, `pulmonaryFunctionTest`, `qolEortcQlqC30`, `recistResponse`, `restagingImagingDate`, `symptomAssessmentInstrument`, `systemicTherapyRegimen`, `therapyLineNumber`, `tobaccoCessationCounselling` |
| generisches Ziel, weil ein eigenes Profil oder Feld für das Merkmal fehlt (21 × FHIR R4, 4 × allgemeines MII-Profil, 1 × ISiK) | 26 | `anxietyHadsScore`, `caregiverBurden`, `caregiverBurdenScore`, `complexityLevel`, `distressThermometerScore`, `dyingPhaseDiagnosed`, `dyspneaIntensityNrs`, `earlyPalliativeReferral`, `followUpInterval`, `functionalStatus`, `illnessPhase`, `painIntensityNrs`, `painType`, `palliativeCareTier`, `phq9DepressionScore`, `psychoOncologyReferral`, `spiritualNeedsAssessment`, `symptomAssessmentInstrument`, `tobaccoCessationCounselling`, `weightChangePercent`, `wishToDie` |
| Näherung, im Text als solche gekennzeichnet | 7 | `molecularRetestingCtdna`, `postTherapyComplication`, `psychoOncologyReferral`, `rehabilitationAndSocialCounselling`, `restagingImagingDate` |
| internationales Ziel (mCODE, OMOP, HL7 IPS, HL7 Genomics Reporting) oder generisches FHIR R4 neben einem nationalen Profil (`S19`, `S22`, `S29`) | 11 | `advanceDirectiveDocument`, `ecogPerformanceStatus`, `ecogPerformanceStatusSurveillance`, `functionalStatus`, `molecularRetestingCtdna`, `postInductionEvaluationDate`, `qolEortcQlqC30`, `surveillanceVisit`, `systemicTherapyRegimen`, `therapyLineNumber` |

- Kein Versionssprung (Standard-Mappings sind nicht brechend; howto §C). Je Element: Vermerk im letzten Eintrag von `provenance.history` und ein Eintrag in `provenance.verification` mit Verweis auf den Bericht.
- Nicht übernommen (15 Einträge, laut Berichten nicht empfohlen): `V01`, `V05`, `V10`, `V14`, `V21`, `V27`, `V31`, `V42` (u. a. Hospiz- und Palliativregister: Datensatzfassung nicht bestätigt), `S07`, `S20`, `Y-11`, `Y-19c`, `Y-27`, `M-14`, `M-15`.
- Formale Ergänzung über die Bausteine hinaus: bei sechs `fhir-r4-base`-Einträgen der Surveillance (`S06`, `S19`, `S22`, `S27`, `S29`, `S34`) die Core-URL der Ressource als `profile_or_url`, bei dreien (`S19`, `S22`, `S29`) der Hinweis „FHIR R4 (4.0.1), ohne Profil.“ — wie bei den formalen Korrekturen.
- Reihenfolge der Einträge: unverändert, Neues nach der Hausordnung eingefügt. Nicht umgesetzt, weil eigene Entscheidung: Umsortieren in `treatmentDecisionDocumentation` und `molecularResistanceFinding`.
- Codings unverändert. Vorgeschlagene neue Codes (z. B. SNOMED `1284857008` für `painIntensityNrs`, MII-Katalogcode für MIDOS2) brauchen erst die Prüfung am MII TermServ.
- Folge für die Kennzahlen: Jedes der 112 Elemente hat jetzt mindestens einen Mapping-Eintrag; 28 davon nur ein generisches FHIR-R4-Ziel (`catalog/statistics.md`): 18 in Nachsorge, Surveillance und Palliativ, für die am 2026-11-28 kein spezifisches Ziel gefunden wurde, und 10 in der Hausarzt-Phase, die darauf nicht geprüft wurde.

### 17.7 Vorschläge (Pakete 3, 4, 8, 9, 10)

Ohne Umsetzung, je Dokument mit Kurzfassung, Entscheidungen und Belegen unter `docs/reviews/2026-11-28-nutzbarkeit-umsetzung/`: `03-methodik.md` (Methodenteil in acht Schritten, 15 Fragen ans Team), `04-bpmn-bezug.md` (Inventar des Pfad-Repos; Zuordnung als eigene Datei statt als Feld; für `surveillance` und `primarycare` gibt es kein Modell), `07-lizenzen.md` (Bedingungen je Rechteinhaber, Entscheidungen für das Justiziariat), `08-zenodo-sprache.md` (Typ „Dataset“ über `.zenodo.json`, Ergänzungen zu Zenodo), `09-einstieg-recherche.md` (Nutzungsanleitung, Phasen-Glossar, Schlagworte, offene Punkte), `10-datenschutz-pflege.md` (Datenschutz-Merkmale, Daten Dritter, Prüfregel, DISCLAIMER).

### 17.8 Prüfungen

- `validate.py` 112/112 OK; `build-catalog.py --check`: alle 7 Sichten aktuell; `validate-agent-skills.py` OK; SUSHI 3.20.0 ohne Fehler.
- Review der Änderungen an Skripten, Schema und Doku durch vier KI-Prüfer mit je einem Gegenprüfer: 34 bestätigte Befunde, alle eingearbeitet (u. a. Sortierung unter Windows, unabhängige Code-Prüfung im FHIR-Generator, unerfüllbare Sprachregel, Datumsangaben der Vorlage, Exit-Codes).
- Recherche: 9 Entwürfe, 8 davon mit Gegenprüfung jeder Angabe (Paket 9 ohne). Mapping-Listen zweimal gegen Berichte, YAML und Schema geprüft, Probelauf auf Kopien vor dem Schreiben.

### 17.9 Offene Punkte

1. Abschnitt, Elemente und Berichte verweisen aufeinander: `docs/reviews/2026-11-28-nutzbarkeit-umsetzung/` und `NOTICE.md` müssen mit eingecheckt werden.
2. Schema unter `https://mihub.digital/schemas/data-element.schema.json` ablegen oder weiterleiten (derzeit HTTP 404).
3. ~~ICF: Die System-URI `http://fhir.de/CodeSystem/bfarm/icf` ist nicht gegen ein Paket belegt; HL7 Terminology nennt `http://hl7.org/fhir/sid/icf` (4 Codings in 3 Elementen).~~ Erledigt 2026-12-20, siehe §19.6 Nr. 9.
4. `definition_en` fehlt im Schema (das Logical Model kennt `definitionEn`); Entscheidung der Maintainer:in.
5. Lizenz für `schemas/`, `templates/`, `skills/`, `.github/` und Konfigurationsdateien festlegen; Rechtsfragen aus §17.5 an das Justiziariat.
6. ~~`AI_USAGE.md`: Modell Fable 5.2 und die Läufe vom 2026-11-27/28 nachtragen; Liste der generierten Sichten angleichen~~ erledigt 2026-12-20, siehe §23.
7. Glossar: neue Kürzel aus den Mappings und Lizenzhinweisen (z. B. MTB, PRO, SPDX, GPS) nach Rückfrage ergänzen (Regel 5).
8. `docs/go-public-checklist.md` nennt noch den README-Abschnitt „Lizenz“.
9. Paket 1 der Nutzbarkeitsprüfung (veröffentlichter Stand auf `main` und Zenodo) ist unbearbeitet.
10. Offene Punkte der Elemente nachziehen (Freigabe je Element): Diese Texte nennen ein Mapping als fehlend oder offen, das seit 2026-12-03 eingetragen ist: `adverseEventCtcae`, `brainMriFinding`, `ctThoraxFinding`, `qualityOfLifeScore` (Mapping-Teil erledigt, Datentyp offen), `qolEortcQlqC30` (`value_set.notes`). Bei `followUpHistoryFinding` verlangt der offene Punkt Encounter in `resource`; der Eintrag nennt seit der formalen Korrektur nur noch Observation.
11. Die 10 Hausarzt-Elemente mit nur generischem FHIR-R4-Ziel sind nicht auf ein spezifisches Standard-Ziel geprüft; 8 dieser Einträge haben keine `notes`.

## 18 Vorbereitung der Phase `screening` (Datenelement-Erhebung)

**Datum:** 2026-10-14/15 · **Auslöser:** Maintainer-Auftrag „Screening-Episode für die Datenelementerhebung vorbereiten; passende Quellen suchen“ (Ausgangspunkt: Arbeitsnotiz „Vorarbeiten für das Teilmodul Früherkennung: Raucheranamnese und Eignungsprüfung“, Stand 06.10.2026) · **KI-Unterstützung:** Claude Code (Opus 5.5), Multi-Agenten-Recherche mit Gegenprüfung · **Ergebnis:** [`docs/screening/`](screening/).

### 18.1 Quellenrecherche und Kandidaten

Sechs Recherche-Perspektiven (Recht, Leitlinien, Befundung, Standards, Evidenz, Prozess entlang des BPMN-Modells `lung-cancer-screening-pathway`) lieferten 309 Kandidaten und rund 160 Quellenfunde; die Konsolidierung ergab 77 Kandidaten in 13 Prozessgruppen und 40 Quellen. Je Kandidat prüften ein Quellen-Skeptiker (Fundstelle, Wortlaut, Verbindlichkeit) und ein Dubletten-/Scope-Skeptiker (Abgleich mit den 112 Bestandselementen): **53 behalten, 24 verworfen** (21 Dublette/Scope, 1 Quelle, 2 beide). Verbindlichkeit der behaltenen Kandidaten nach Gegenprüfung: 16 Pflicht nach Norm, 7 bedingt, 6 mittelbar, 1 Soll-Vorschrift, 1 geteilt, 13 Leitlinie, 9 keine. Zehn Kandidaten sollen Bestandselemente spezialisieren (u. a. `smokingStatus`, `referralOrder`, `ctThoraxScan`), statt sie zu duplizieren.

### 18.2 Umgesetzt (dieser Schritt)

| Änderung | Detail |
| --- | --- |
| Phase `screening` | Schema-Enum + ID-Pattern, Ordner `elements/screening/` (noch leer), `build-catalog.py`, Excel-Dropdown, FSH `PhasesCS`, Issue-Formular, CODEOWNERS (`@mihub-ap8/lead-screening`) — Minor-Schema-Änderung |
| Quellen-Enum | + `LuKrFrühErkV`, `G-BA KFE-RL` (Minimalvariante; erweiterte Variante = Entscheidung E23 im Dossier) |
| `docs/screening/` | Dossier (Quellen, Prozessmatrix, 53 Einzelblätter, verworfene Kandidaten, Umsetzungsvorschlag U1–U10, Entscheidungsfragen E1–E24), vorbefüllte Erhebungsmappe (DE-S01 … DE-S53; Round-trip über den Importer für alle 53 Zeilen validiert), `quellen.json`, Einstiegsseite |
| GLOSSARY §22 | Screening-Begriffe wörtlich aus LuKrFrühErkV §§ 1–5 (Packungsjahr, Zulässigkeit, Befundkategorien, Erst-/Zweitbefundung u. a.) |

### 18.3 Codes, Profile und Herkunft der Kandidaten (2026-10-15)

Je Gruppe ermittelte ein Agent die Codes am MII TermServ, ein zweiter die Profilziele über alle Standards (MII KDS, ISiK, IPS, KBV, Basisprofil DE, gematik, mCODE, DICOM SR, IHE, openEHR); je eine Skeptiker:in prüfte Codes bzw. Profile (314/317 Codes und 293/300 Ziele bestätigt, 122 Teilkorrekturen), ein dritter Schritt führte die Korrekturen zusammen. Ergebnis: 53 schema-valide Entwürfe unter `docs/screening/entwuerfe/` (nicht im Katalog). Abschließende maschinelle Prüfung: 294/294 Standard-Codes am MII TermServ gefunden und aktiv (61 lokale Platzhalter), 214/214 FHIR-Canonicals in den Paketen, 151/151 Zitate wörtlich in den beschafften Quelltexten (ein als Zitat ausgewiesener paraphrasierter Satz wurde durch den Wortlaut des Whitepaper-Supplements ersetzt). `scripts/verify-terminology.py` kennt jetzt DICOM DCM, RadLex, NCIt und vollständige System-URLs. Vorbefüllte Mappe neu aus den Entwürfen erzeugt (Round-trip 53/53). Prüfprotokoll: `docs/screening/pruefprotokoll.json`.

### 18.4 Offene Punkte

1. Entscheidungsfragen E1–E24 (Dossier, Abschnitt 7) mit Praxis, Radiologie, Datenschutz/Justiziariat und MI-Team klären — mindestens E1–E3 (Raucheranamnese, Packungsjahre), E12 (Lung-RADS neben den §-Kategorien), E21–E23 (Modellierung).
2. ~~Codes gegen den MII TermServ prüfen~~ → erledigt 2026-10-15 (§18.3); offen bleiben die 61 lokalen Platzhalter (Konzeptbedarf).
3. DPIA-Berührungspunkte (Einwilligungen, Portal-Selbstauskunft, Rückkanal aus der Abklärung) vor der Aufnahme der Gruppen G5/G11/G12 klären.
4. Befunde am BPMN-Screeningmodell (Dossier, Abschnitt 8.4) an die Modellierer:innen des Pfad-Repositorys geben.

## 19 v0.2.0 (Fortsetzung) — Nachprüfung der Nachsorge-Elemente, Merge der offenen PRs (2026-12-20)

**Auftrag der Maintainer:in (2026-12-20):** Nachsorge-Elemente nochmals gegen DKG, Onkopedia und die S3-Leitlinien (Lungenkarzinom, Tabak) prüfen; offene Punkte, Issues und PRs zeigen; Korrekturen einzeln vorlegen; alle offenen PRs in `dev` mergen. **KI-Unterstützung:** Claude Code (Opus 5.5) mit KI-Sub-Agenten, je Gruppe ein Agent für Prüfung bzw. Entwurf und einer für die Gegenprüfung. Keine Person hat die Inhalte klinisch geprüft.

### 19.1 Ergebnis der Prüfung

Die Stände der geprüften Quellen sind aktuell; die S3-LL Rauchen und Tabakabhängigkeit 3.1 ist seit 31.12.2025 abgelaufen und in Überarbeitung. Nicht geprüft sind die im Bericht genannten weiteren Quellen. Neu gegenüber dem bisherigen Stand sind der DKG-Erhebungsbogen K1 (11.12.2026) und das Datenblatt K1.1 (Datei vom 15.12.2026). Von 68 Befunden wurden 38 bestätigt, 28 teilweise bestätigt und 2 widerlegt: 46 an 20 bestehenden Elementen, 11 Lücken, 9 an nicht freigegebenen Entwürfen. Bericht mit allen Befunden: `docs/reviews/2026-12-20-nachsorge-nachpruefung.md`.

### 19.2 Freigegebene Änderungen je Element

Je Element einzeln vorgelegt und von der Maintainer:in freigegeben (24 von 24, 2026-12-20); Nr. 23 und 24 sind Geschwister-Elemente anderer Phasen mit demselben Fehler. Keine Änderung ist brechend, IDs und Versionen bleiben gleich (howto §C).

| Nr. | Element | Änderung | weiter offen |
| --- | --- | --- | --- |
| 1 | `recurrenceOrSecondPrimary` | Kardinalität 0..1 → 0..* mit Datum je Ereignis; Zweitkarzinom jeder Entität mit Verweis auf `cancerDiagnosis`; S3-Fundstelle in Empfehlung (EK) und Hintergrundtext geteilt; DKG-EB 10.6.1 und 10.3.2 neu | Aufteilung in eigene Elemente und Lokalisation (Issue #31); eigener Wert für das regionäre Lymphknotenrezidiv; Zählregeln der DKG-Kennzahlen 1b/1c nicht aufgenommen |
| 2 | `postTherapyComplication` | Definition um bleibende oder anhaltende Toxizitäten der Systemtherapie erweitert und gegen irAE und CTCAE-Ereignisse abgegrenzt; Code 767659008 neu; Onkopedia-Fundstellen ergänzt, 6–24 Monate neutral gefasst | Ototoxizität (275482009) und Nierenschaden (53556002) als Werte; Zuordnung zur auslösenden Therapie (Issue #29) |
| 3 | `brainMriHighRisk` | Label „Schädel-MRT in der Nachsorge“; anlassbezogene MRT (Verdacht; SCLC LD vor Resektion des Primärtumors) in Definition und Trigger; S3 Empf. 9.37 neu | Raster für Mischtumoren und SCLC mit PCI; Zuständigkeit für die MRT nach alleiniger Radiochirurgie |
| 4 | `tobaccoCessationCounselling` | Trigger um Folgekontakte nach Rauchstopp erweitert; Bupropion mit Code 719509001; Statusregel angeboten/durchgeführt/abgelehnt (Festlegung des Projekts); 3 Fundstellen neu, Seiten ergänzt | Motivational Interviewing als Wert; eigenes Element für die Phase `treatment` |
| 5 | `curativeTreatmentModality` | Wert 1255831008 (zielgerichtete Therapie) nur als Komponente neben lokaler Therapie; S3 Empf. 8.21, 8.46–8.48 und 8.69 neu | Zählt eine noch laufende Systemtherapie zur abgeschlossenen kurativen Therapie? |
| 6 | `curativeRecurrencePotential` | Kardinalität 0..1 → 0..* (eine Einschätzung je Ereignis); Rezidivdiagnostik schon bei Verdacht; 6–8 Wochen nur Onkopedia NSCLC Kap. 8.1; Fundstelle „Text nach Tab. 9“ | 6–8-Wochen-Intervall klinisch klären (bestand schon) |
| 7 | `distressThermometerScore` | Kardinalität 0..1 → 0..*; Visitenraster als Festlegung des Projekts gekennzeichnet | Bezugsrahmen der Kardinalität (katalogweit, §17.3) |
| 8 | `ecogPerformanceStatus` | Kardinalität 0..1 → 0..*; LOINC-Antwortcodes LA9622-7 bis LA9626-8 berichtigt | Datentyp gegenüber dem MII-Profil (bestand schon) |
| 9 | `smokingStatus` | Definition: „ehemals“ gilt zum Zeitpunkt der Erhebung; DKG-EB 2.1.2 neu | Konsummenge und -zeiten; Produktart des Tabakrauchens |
| 10 | `petCtFollowUp` | Trigger und Definition: PET-CT vor Resektion des persistierenden oder progredienten Primärtumors (SCLC LD); Fundstellen berichtigt; Verweis `dependsOn` auf `curativeRecurrencePotential` entfernt, weil das PET-CT schon bei Rezidivverdacht und damit vor der Einschätzung liegt | – |
| 11 | `ctThoraxScan` | Trigger nach dem Wortlaut von S3 Empf. 16.6; „einmalig“ entfernt | – |
| 12 | `prophylacticCranialIrradiationStatus` | Trigger: Einteilung VLD/LD und PCI nach operierter LD; S3 Empf. 9.11 neu; Empf. 9.26 auf S. 443 berichtigt; S3-Aussage zur MRT nach PCI ergänzt | T1–2 N1 (Stadium IIB): VLD oder LD? |
| 13 | `rehabilitationMeasure` | Trigger: Operation, Strahlentherapie, medikamentöse Tumortherapie, auch kombiniert | – |
| 14 | `pulmonaryFunctionTest` | „(6–24 Monate)“ als Ende des Pneumonitis-Risikos aus der Frequenz gestrichen | – |
| 15 | `laboratoryTestFollowUp` | Hinweis und Fundstelle: Tumormarker auch in der Rezidivdiagnostik nicht routinemäßig (S3 Kap. 6.2, S. 113) | – |
| 16 | `brainMriFinding` | gebündelte S3-Fundstelle geteilt: Empf. 9.26 (A, LoE 2) als eigene Referenz | – |
| 17 | `dlcoPercentPredicted` | Fundstelle Onkopedia NSCLC Kap. 6.2.2.1 neutral gefasst | – |
| 18 | `psychoOncologyReferral` | Geltungsbereich von S3 Empf. 8.77 ergänzt | – |
| 19 | `ctThoraxFinding` | nur offener Punkt | Befund vor Durvalumab ohne Wert für lokale Progression (Entscheidung D43) |
| 20 | `brainMetastasisRiskProfile` | nur offener Punkt | kleinzellige Karzinome und Mischtumoren bei tumor_entity NSCLC |
| 21 | `firstFollowUpVisitDate` | nur offener Punkt | Bezugsdatum der 8-Wochen-Frist |
| 22 | `rehabilitationAndSocialCounselling` | nur offener Punkt | Rehabilitations-Information vor Therapieende; Sozialdienstberatung bei Rezidiv (Kennzahl 6) |
| 23 | `ecogPerformanceStatusSurveillance` | LOINC-Antwortcodes in der Mapping-Notiz berichtigt | – |
| 24 | `laboratoryResultsReport` | Hinweis: Tumormarker auch in der Rezidivdiagnostik nicht empfohlen | – |

Bilanz: 3 Codings ergänzt (434 → 437), 13 Quellenangaben mehr (339 → 352), 10 offene Punkte mehr (125 → 135), 4 Kardinalitäten gelockert, 1 Verweis ergänzt, 1 Verweis entfernt. Den Verweis in `petCtFollowUp` (Nr. 10) hat erst die Gegenprüfung nach der Übernahme gefunden; die Maintainer:in hat das Entfernen am 2026-12-20 gesondert freigegeben. Zu §13.8 Nr. 4 (MRT nach PCI): Die S3 nennt im Hintergrundtext zum ED-SCLC (Kap. 9.6.3.1, S. 443), dass sich nach PCI regelmäßige Schädel-MRT erübrigen; für SCLC LD mit PCI bleibt das Raster offen (`brainMriHighRisk`).

### 19.3 Merge der offenen PRs

Auf Anweisung der Maintainer:in, Umfang „nur PR-Stand“: #15 (`8aa6012`), #33 (`3bc542d`) und #16 (`aed1424`) in `dev` gemergt, Branches erhalten, `main` unverändert. Die Konflikte von #16 sind nach Issue #27, Option 1, gelöst (Commit `767b6a4`): Screening-Glossar §22, Screening-Abschnitt im Audit-Log §18. Für keinen der PRs gab es eine Review auf GitHub; die klinische Review steht aus. Die Änderungen aus §17, aus diesem Abschnitt und der Arbeitsstand der Quellen-Extraktion (§20) folgen mit einem eigenen PR gegen `dev`, auf Anweisung der Maintainer:in vom selben Tag. Beim Zusammenführen mit #16 sind beide Seiten erhalten: Phase `screening` neben `diagnostics` und `treatment`, Codesystem-Kürzel `dicom-dcm`, `radlex` und `ncit` in `scripts/_codesystems.py`, §18 vor §19; Erhebungsmappe und Sichten neu erzeugt.

### 19.4 Doku

`GLOSSARY.md`: DKG-EB (§17) und Motivational Interviewing (§7), je mit Freigabe. Die neue Quelle DKG-EB und die Zähler in `README.md`, `docs/methodology.md` (§9 und Iterations-Log) und `docs/releases/v0.2.0-rc.1.md`; SNOMED-Stand in `README.md` und `NOTICE.md`; generierte Sichten neu erzeugt. `docs/phases-overview.md` und `catalog/statistics.md` zeigen jetzt auch die im Schema angelegten, noch leeren Phasen `diagnostics` und `treatment`.

**Terminologiequelle:** Die Maintainer:in hat tx.fhir.de am 2026-12-20 als weitere Quelle bestimmt, die Verankerung im Repo freigegeben und die Querprüfung jedes Codes an beiden Servern zur Regel gemacht. Eingetragen in den Skills `data-element-validator` und `data-element-analyzer`, `AGENTS.md`, `CONTRIBUTING.md`, `docs/howto-add-element.md` (B6.6), `docs/methodology.md` (§2 Nr. 4, §9, Iterations-Log), `README.md`, `GLOSSARY.md` (KDL, §18), den Release-Notes und der Hilfe von `scripts/verify-terminology.py` (nur Text, kein geändertes Verhalten). Am selben Tag hat die Maintainer:in nach dem Merge von PR #34 **tx.fhir.org** (HL7 International) als dritten Server für die Code-Suche bestimmt; eingetragen an denselben Stellen außer `CONTRIBUTING.md`. Die Querprüfung bleibt beim MII TermServ und tx.fhir.de.

### 19.5 Prüfungen

- `validate.py` 112/112 OK; `build-catalog.py --check`: alle 7 Sichten aktuell.
- Zitate der 34 Nachsorge-Elemente und der 2 Geschwister-Elemente maschinell geprüft: 108 gefunden, darunter alle neuen; 15 ohne Textfassung; 3 nicht wörtlich gefunden (unverändert; 2 S3-LL Palliativmedizin, weil nur die Kurzversion vorlag, 1 Onkopedia NSCLC wegen der Tabellentrennung).
- Neue Codes 767659008, 1255831008 und 719509001 am MII TermServ geprüft (SNOMED CT International 20261201): vorhanden, aktiv, in der erwarteten Hierarchie.
- Gegenprüfung nach der Übernahme (2 KI-Agenten, nur lesend): Die 24 Dateien entsprechen der Freigabe. Gefundene Fehler in der Doku sind korrigiert; der Vermerk in `postTherapyComplication` nennt jetzt auch die neutral gefassten 6–24 Monate.
- **Querprüfung aller 437 Codings** am MII TermServ (SNOMED CT International 20261201, LOINC 2.83, ICD-10-GM/OPS/ATC 2026, ICD-O-3, KDL 2025) und an `https://tx.fhir.de/fhir` (HL7 Deutschland, öffentlich; SNOMED CT Germany Edition 20261115, LOINC 2.83, ICD-10-GM/OPS/ATC 2026, KDL 2026.0.0): 390 an beiden vorhanden und aktiv, 9 ICD-O-3-Codes nur am MII TermServ (auf tx.fhir.de unvollständig), 31 lokal, 7 an keinem der beiden prüfbar (ICF 4, MedDRA 3); kein Code fehlt oder ist inaktiv, jeder Anzeigetext entspricht dem eines Servers. Die 4 ICF-Codes (b280, b440, d4, d5) sind an tx.fhir.org vorhanden (ICF 2017a), dort nur unter `http://hl7.org/fhir/sid/icf`; nicht prüfbar bleiben die 3 MedDRA-Codes. **Die KDL ist auf dem MII TermServ wieder abrufbar** (§16: am 2026-11-25 nicht), als Jahrgang 2025; alle 58 KDL-Codings stimmen an beiden Servern überein.

### 19.6 Offene Punkte

1. Lücken ohne Element (Bericht, Abschnitt 2), am wichtigsten Vitalstatus und Tumorstatus in der Nachsorge; entscheiden zusammen mit der Quellen-Extraktion.
2. Entwürfe der Quellen-Extraktion an DKG-Erhebungsbogen K1 und Datenblatt K1.1 anpassen (46 Dateien zitieren noch ältere Fassungen) und die 9 Korrekturen aus Abschnitt 3 des Berichts einarbeiten.
3. ~~`screeningProgramEnrolment`: KFE-RL-Fundstelle auf `source: G-BA KFE-RL` umstellen~~ Erledigt 2026-12-20 (§21.5, quer-23); Issue #27 schließt die Maintainer:in.
4. MII melden: Die ConceptMap `mii-cm-onko-allgemeiner-leistungszustand-ecog-loinc` (MII KDS Onkologie 2026.0.3) führt LOINC-Antwortcodes mit falschen Prüfziffern.
5. Die 228 Entwürfe und Kopien der Quellen-Extraktion nennen `docs/audit-log.md` §18 als ihren Abschnitt. Diese Nummer trägt auf `dev` die Phase `screening`: bei der Übernahme auf §20 umstellen.
6. Elf Ergänzungskopien der Quellen-Extraktion beruhen auf dem Stand vor dieser Nachprüfung: `brainMriFinding`, `curativeTreatmentModality`, `distressThermometerScore`, `ecogPerformanceStatus`, `ecogPerformanceStatusSurveillance`, `postTherapyComplication`, `prophylacticCranialIrradiationStatus`, `psychoOncologyReferral`, `recurrenceOrSecondPrimary`, `rehabilitationAndSocialCounselling`, `smokingStatus`. Vor der Übernahme die Änderungen aus §19.2 dort nachziehen, sonst gehen sie verloren.
7. ~~`AI_USAGE.md`: Lauf vom 2026-12-20 und tx.fhir.de als Prüfwerkzeug nachtragen~~ erledigt 2026-12-20, siehe §23.
8. Issue #19 (KDL nicht mehr auf dem MII TermServ) ist durch die Querprüfung erledigt und kann geschlossen werden; Entscheidung der Maintainer:in.
9. ICF-Kennung (§17.9 Nr. 3): Keiner der drei Server kennt `http://fhir.de/CodeSystem/bfarm/icf`; tx.fhir.org und HL7 Terminology führen `http://hl7.org/fhir/sid/icf`. **Erledigt 2026-12-20** nach Freigabe der Maintainer:in: `scripts/_codesystems.py` verwendet jetzt die HL7-Kennung. Sie wirkt auf FHIR-Ausgabe und Prüfskript, nicht auf die YAML-Dateien.

## 20 Quellen-Extraktion (2026-12-03/04) — Arbeitsstand, nicht freigegeben

**Auftrag der Maintainer:in (2026-12-03):** Für die Lungenkrebsversorgung relevante Datenelemente aus S3-Leitlinien, Onkopedia, Früherkennungs-Regelungen, Tumordokumentation und internationalen Quellen extrahieren. **KI-Unterstützung:** Claude Code (Fable 5.2 für die Teile 01–06, Opus 5.5 ab 2026-12-04, wie in den Berichten angegeben; berichtigt 2026-12-20, §23) mit KI-Sub-Agenten und KI-Gegenprüfung; keine klinische Review.

**Stand:** 451 Kandidaten aus acht Teilen, daraus 186 Entwürfe neuer Elemente und 42 Ergänzungen bestehender Elemente. Die Maintainer:in hat am 2026-12-04 über Zuschnitt und Regeln entschieden (`10-gesamtpruefung/01-entscheidungen.md`), die Entwürfe selbst aber **nicht freigegeben**; die Fragen D1–D86 und F1–F5 (`10-gesamtpruefung/03-offene-punkte.md`) sind offen. Am Datenbestand unter `elements/` wurde nichts geändert. Im Schema sind die Phasen `diagnostics` und `treatment` angelegt, noch ohne Elemente.

**Ablage:** Am 2026-12-20 auf Wunsch der Maintainer:in als Arbeitsstand unter `docs/reviews/2026-12-03-quellen-extraktion/` aufgenommen; die `README.md` dort nennt, was vor einer Übernahme zu tun ist.

## 21 v0.2.0 (Fortsetzung) — Tiefenprüfung aller Elemente (2026-12-20)

**Auftrag der Maintainer:in (2026-12-20):** Nach dem Merge in `dev` alle Elemente des Katalogs auf Probleme, Inkonsistenzen, Widersprüche und Unvollständigkeiten prüfen, alle Codes erneut an beiden Terminologieservern querprüfen und abschließend prüfen, was im Repo aufgeräumt werden kann.

**Vorgehen:** Sechs KI-Prüfer für je eine Elementgruppe, ein Prüfer für den ganzen Katalog und einer für das Aufräumen, jeder mit einer KI-Gegenprüfung (nur lesend). Grundlage: Textfassungen der S3-LL Lungenkarzinom 5.1, S3-LL Palliativmedizin 3.0 (nur Kurzversion), S3-LL Tabak 3.1, Onkopedia NSCLC/SCLC, DKG-Erhebungsbogen K1 und Datenblatt K1.1; Codestatus aus der Querprüfung vom selben Tag (§19.5). Nicht am Wortlaut prüfbar: u. a. OCP Lung, Klein et al. 2026, AG-LONKO-Papiere, S3-LL Supportive Therapie und Psychoonkologie, Langversion der S3-LL Palliativmedizin. Die Prüfung wurde durch einen Sitzungswechsel unterbrochen und mit den gesicherten Ergebnissen fortgesetzt.

**Ergebnis:** 173 Befunde und 3 Nachträge der Gegenprüfung; keiner ganz widerlegt, 52 teilweise bestätigt (Schwere oder Vorschlag berichtigt), 13 bereits bekannt. Nach der Gegenprüfung: 0 hoch, 24 mittel (davon 5 Aufräumen), 118 niedrig im Katalog, 24 Aufräumpunkte. Keines der 112 Elemente ist doppelt, abgelöst oder ungültig.

### 21.1 Freigegeben und umgesetzt (Freigabe je Befund am 2026-12-20)

| Befund | Element(e) | Änderung | brechend |
| --- | --- | --- | --- |
| palliativ-01 | `earlyPalliativeReferral` | Regel wahr/falsch: wahr = Mitbetreuung angefordert oder begonnen; Angebot allein oder abgelehnt = falsch; `authoredOn` = Zeitpunkt der Anforderung; `instruction_de` neu; Ergänzungskopie und Verweis im Entwurf `palliativeCareOfferDate` angeglichen | nein |
| palliativ-02 | `wishToDie`, `spiritualNeedsAssessment`, `dyingPhaseDiagnosed` | Kardinalität 0..1 → 0..* | nein |
| palliativ-02 | `complexityLevel`, `illnessPhase`, `palliativeCareTier` | Kardinalität 1..1 → 1..* | nein |
| palliativ-04 | `complexityLevel`, `illnessPhase` | Kriterien der Stufen bzw. Phasen nach S3-LL Palliativmedizin 3.0, Kap. 5.3 in `instruction_de` | nein |
| assessment-02/-03 | `psychoOncologyReferral` | 428997004 (Beratung) entfernt, nur 309625004; Kardinalität 0..1 → 0..*; Bedeutung von „nein“ in `instruction_de` (im unveröffentlichten Sprung auf v0.2 enthalten); Ergänzungskopie und Entwurf `psychosocialCounsellingOffer` angeglichen | nein |
| assessment-05 | `qualityOfLifeScore` | `constraints_de`: Instrument und Skala angeben, Richtung nach Instrument | nein |
| assessment-06 | `mentalHealthStatus` | ICD-10-GM F32.9 entfernt; offener Punkt zu den Antwortwerten | nein |
| therapie-01 | `systemicTherapyRegimen` | Trigger und Häufigkeit um den Regimewechsel innerhalb der Linie ergänzt | nein |
| therapie-02 | `adverseEventCtcae`, `postInductionEvaluationDate` | Trigger um die Evaluation einen Monat nach Therapieende (S3 Empf. 16.9); `hasPart` → `adverseEventCtcae` | nein |
| therapie-03 | `opioidDailyOmme` | offener Punkt zur Rechenregel (Faktor parenteral, nicht abgedeckte Opioide) | nein |
| therapie-06 | `treatmentIntent` | offener Punkt zu Symptomlinderung und „unbekannt“ | nein |
| therapie-07 | `treatmentStatus` | offener Punkt um fehlende Werte erweitert | nein |
| bildgebung-01/-04 | `ctThoraxFinding` | 445150007 kein Rezidivnachweis und 314954002 Lokalrezidiv neu; 359746009 nur noch unveränderter Restbefund; 128462008 → 399409002 wie in `recurrenceOrSecondPrimary`; Zuordnung je Kategorie in `instruction_de`; offener Punkt 2 angepasst. Engere Bedeutung von 359746009, im unveröffentlichten Sprung auf v0.2 enthalten | gegenüber 0.1.0 ja, Version bleibt 0.2.0 |
| bildgebung-02 | `prophylacticCranialIrradiationStatus` | Wert `declined` entfernt; Ablehnung als Grund der Nicht-Durchführung (`Procedure.statusReason`); Definition, `instruction_de`, `value_set.notes`, offener Punkt angepasst (Element unveröffentlicht) | nein |
| visiten-02 | `surveillanceVisit`, `postInductionEvaluationDate` | Regel: Evaluation einen Monat nach Induktion zählt als Visite und wird zusätzlich als eigenes Datum erfasst | nein |
| diagnose-01 | `tnmStage` | oBDS-Pfad um y-, r-, a-, m-Symbol (8.3, 8.4, 8.5, 8.10; Namen gegen XSD 3.1.0 geprüft), MII-Pfad um die Symbol-Profile (MII Onkologie 2026.0.3 geprüft) | nein |
| diagnose-03 | `cancerDiagnosis` | offener Punkt zu C34.x und Z85.1 | nein |
| diagnose-05 | `molecularResistanceFinding` | offener Punkt zum Negativergebnis erweitert; Hinweis auf `tumorHistology` bei Transformation | nein |
| diagnose-06 | `molecularRetestingCtdna` | `category` laborbefund → prozedur; `value_set.notes`; offener Punkt zum Wert | nein |
| quer-01 (mit assessment-01, palliativ-x1, therapie-08, quer-18) | `GLOSSARY.md` | 13 Zeilen mit 14 veralteten Codes auf die Codes der Elemente umgestellt (KRAS ohne Code, irAE mit Verweis auf das Element); CTCAE v6.0 als veröffentlicht (NCI, 22.07.2025) | — |
| quer-19 | `survivorshipCarePlan`, `docs/methodology.md` | offener Punkt: kein passendes KBV-MIO (siehe 21.2); Methodik berichtigt | nein |
| quer-02 | `treatmentDecisionDocumentation` | LOINC 56447-6 als veraltet gekennzeichnet, einziger Kandidat 74156-1; Ergänzungskopie angeglichen | nein |

Alle neuen Codes (445150007, 314954002, 399409002) sind am MII TermServ und an tx.fhir.de aktiv (§19.5); 314954002 und 399409002 nutzt `recurrenceOrSecondPrimary` schon. Jedes geänderte Element hat einen Vermerk in `provenance.history` und `provenance.verification`. Zähler danach: 436 Codings (390 an beiden Servern, 9 ICD-O-3 nur am MII TermServ, 30 lokal, 4 ICF, 3 MedDRA), 141 offene Punkte; README und Release-Notes nachgezogen.

### 21.2 Anders entschieden

- therapie-12 (niedrig): nicht übernommen; `cancerTreatmentHistory` behält generalizes `systemicTherapyRegimen`.
- quer-19 (`docs/methodology.md` nennt für `survivorshipCarePlan` ein KBV-MIO-Mapping, das es nicht gibt): Die Maintainer:in wünschte statt der bloßen Textkorrektur eine Recherche nach einem `kbv-mio`-Mapping. Ergebnis (Pakete auf Simplifier und mio.kbv.de, 2026-12-20): kein passendes MIO. Patientenkurzakte 1.0.0 nur NFD/DPE; KH-Entlassbrief 1.0.0 (kbv.mio.kh-entlassbrief 1.0.0-update) alle Profile im Status draft und fest auf die Krankenhausentlassung; Telemedizinisches Monitoring 1.0.0 nur Herzinsuffizienz. Entscheidung: kein Mapping, offener Punkt in `survivorshipCarePlan` mit Wiedervorlage; Satz in `docs/methodology.md` ersetzt.

### 21.3 Prüfungen

- Gegenprüfung der Umsetzung (2 KI-Agenten, nur lesend): 14 Befunde zu eigenen Umsetzungsfehlern, behoben: Trigger von `adverseEventCtcae` war ungewollt auf Systemtherapie eingeengt (zurückgenommen); Prüfvermerke verwiesen auf einen nicht abgelegten Bericht (jetzt §21, `scope` je Element); zwei nicht freigegebene Zusatzsätze mit Verweisen auf Entwürfe entfernt (`earlyPalliativeReferral`, `treatmentStatus`); Zuordnung von 1259237005 in `ctThoraxFinding` an `recurrenceOrSecondPrimary` angeglichen; zwei Kriterien in `complexityLevel` näher an der Leitlinie; „1..1“ in drei offenen Punkten auf „1..*“; CT-Zeile im Glossar präzisiert; Kommafehler. Belassen und hiermit vermerkt: KRAS im Glossar ohne Code (kein Element führt einen KRAS-Code); im Entwurf `psychosocialCounsellingOffer` auch der offene Punkt zur Abgrenzung an den neuen Code angepasst; die Erhebungsmappe ist neu erzeugt (nur Zeitstempel geändert).

- `validate.py` 112/112 OK; Sichten, FHIR Logical Model und Erhebungsmappe neu erzeugt; `validate-agent-skills.py` OK.
- `verify-terminology.py --base-url https://tx.fhir.de/fhir` für `ctThoraxFinding`, `psychoOncologyReferral`, `mentalHealthStatus`: 13/13 OK.

### 21.4 Offen

1. ~~118 Befunde niedriger Schwere~~ entschieden und umgesetzt, siehe §21.5; offen bleiben die dort als zurückgestellt oder offener Punkt markierten Teile sowie die 7 bereits bekannten Punkte. Die Maintainer:in hat entschieden, keinen eigenen Bericht abzulegen; die vollständige Befundliste liegt nur als Arbeitsdatei der Sitzung vor.
2. 24 Aufräumpunkte (Branches, Issues, Dateien, `.gitignore`, `export-ignore` für die nicht freigegebenen Entwürfe vor dem nächsten Release, Dubletten-Skript); nichts gelöscht oder geschlossen.
3. Diese Ergänzungskopien der Quellen-Extraktion enthalten die Änderungen aus §21.1 noch nicht (vgl. §19.6 Nr. 6): `wishToDie`, `spiritualNeedsAssessment`, `palliativeCareTier` (Kardinalität), `prophylacticCranialIrradiationStatus` (Wert `declined`), `adverseEventCtcae` und `systemicTherapyRegimen` (Trigger), `opioidDailyOmme`, `cancerDiagnosis`, `treatmentIntent` (neue offene Punkte). Nach §21.5 weichen außerdem ab (nicht mitgezogen, weil die Vorschläge es nicht verlangten): `brainMriFinding` (709137006, isPartOf), `recurrenceOrSecondPrimary` (C34.9), `recistResponse` (Fundstelle, Trigger, Q6-8W), `coTreatingProviderContact` (Datenfluss PVS), `tumorHistology` (dependsOn), `adverseEventCtcae` (frequency_pattern), `systemicTherapyRegimen` (Fundstellen S. 498/499), `curativeTreatmentModality`, `laboratoryPanelSurveillance`, `qolEortcQlqC30` (273446001), `prophylacticCranialIrradiationStatus` (Kap. 9.7.2); in allen Kopien die Rollennamen (quer-15) und `standard_binding_status` (quer-09). Bei Übernahme einer Kopie mit dem Bestand zusammenführen.
4. Begründung von D80 in `docs/reviews/2026-12-03-quellen-extraktion/10-gesamtpruefung/03-offene-punkte.md` stützt sich auf die alte Mapping-Notiz von `earlyPalliativeReferral`; bei der Entscheidung über D80 berücksichtigen.

### 21.5 Niedrige Befunde (Entscheidung in neun Themenrunden am 2026-12-20)

Die Maintainer:in hat die 118 niedrigen Befunde in neun Themenrunden entschieden (fachlich gekoppelte Befunde je Frage, sonst einzeln) und danach angewiesen, alles nach Empfehlung ohne weitere Rückfragen umzusetzen, abschließend gegen die Primärquellen zu validieren und Abweichungen selbst zu beheben. Umsetzung durch fünf KI-Agenten mit getrennten Dateien und einen Agenten für die querschnittlichen Befunde; alle Änderungen nicht brechend, Versionen unverändert. Jedes geänderte Element hat einen Vermerk in `provenance.history` und `provenance.verification` (Verweis §21).

**Grundsatzentscheidungen:** Teil-Ganzes- und Ober-/Unterbegriff-Beziehungen werden beidseitig gepflegt (quer-03/-04; 27 Gegenrichtungen in 21 Elementen ergänzt; `scripts/validate.py` meldet fehlende Gegenrichtungen als Fehler, zwei begründete Ausnahmen in `RECIPROCITY_PENDING`). Ergebnis-Elemente stehen mit `isPartOf` an ihrer Untersuchung (quer-05/diagnose-08; löst die Festlegung in §4 ab, Regel in `docs/methodology.md` §3.2). Rollennamen sind vereinheitlicht (quer-15, 20 Elemente, Vorlage und Schema-Texte). `standard_binding_status` ist in 13 Elementen ergänzt (quer-09). Die Phase Nachsorge schließt die OMD nach lokal ablativer Therapie ein (visiten-06; Definition `followUpVisitDate`, Phasenbeschreibung in `scripts/build-catalog.py`; Phasentitel unverändert).

**Neue Codes**, alle an MII TermServ und tx.fhir.de geprüft: SNOMED CT 1284857008, 410082002, 223433009, 709137006 (in `brainMriFinding` statt 419984006); LOINC 58410-2, 24326-1, 75773-2 (Mapping); OPS 3-202, 3-206, 3-207, 5-325, 5-328. **Entfernt:** 419984006, ICD-10-GM C34.9 aus `recurrenceOrSecondPrimary` (bleibt Beispiel im Mapping), 273446001 aus `qualityOfLifeScore` und `qolEortcQlqC30` (jetzt Observation.method). palliativ-06 löst den Vorschlag aus §17.6 ein.

| Befund | Elemente | Thema | Umsetzung |
| --- | --- | --- | --- |
| assessment-04 | qualityOfLifeScore | Beziehung „specializes“ zu qolEortcQlqC30 ist verkehrt herum | umgesetzt wie vorgeschlagen |
| assessment-07 | standardizedAssessmentScore | Instrumentenangabe wird verlangt, ist im Element aber nicht vorgesehen | umgesetzt wie vorgeschlagen |
| assessment-08 | ecogPerformanceStatus, ecogPerformanceStatusSurveillance | ECOG-Elemente erklären die Grade 0 bis 4 nicht | umgesetzt wie vorgeschlagen |
| assessment-09 | socialSituation | Für den aktuellen Aufenthalt ist nur das Heim kodiert | nur offener Punkt; Codes erst nach Serverprüfung und Entscheidung zur Aufteilung |
| assessment-10 | rehabilitationAndSocialCounselling | Kein Code für die Information über Rehabilitation; offener Punkt ist jetzt lösbar | umgesetzt wie vorgeschlagen |
| assessment-12 | qualityOfLifeScore, qolEortcQlqC30 | Instrument-Code steht in der Werteliste, obwohl die eigene Notiz das ausschließt | umgesetzt wie vorgeschlagen |
| assessment-13 | ecogPerformanceStatus | Offener Punkt fordert eine Mapping-Korrektur, die schon umgesetzt ist | umgesetzt wie vorgeschlagen |
| assessment-14 | workIncapacityCertificate | Hinweis „eAU lokal nicht verifiziert“ ist durch das geprüfte Mapping überholt | umgesetzt wie vorgeschlagen |
| assessment-15 | patientReportedSymptomWeb | Definition enthält eine Wirksamkeitsaussage und passt nicht zum eigenen Trigger | umgesetzt wie vorgeschlagen |
| assessment-16 | patientReportedSymptomWeb | Element hat keine Beziehung zu den anderen Symptom- und PROM-Elementen | umgesetzt wie vorgeschlagen |
| assessment-17 | distressThermometerScore | Leere Werteliste mit Bindung required und falschem Status pending-mapping | umgesetzt wie vorgeschlagen |
| assessment-18 | anxietyHadsScore | HADS-A ohne Schwellenwert, obwohl PHQ-9 und Distress-Thermometer einen nennen | Schwellen nach der Originalarbeit präzisiert (0–7 / 8–10 grenzwertig / ≥ 11 auffällig), Glossar ebenso |
| assessment-19 | ecogPerformanceStatus, distressThermometerScore | Empfehlungen 5.4 und 5.2 sind zitiert, aber der Grad steht auf n/a | umgesetzt wie vorgeschlagen |
| assessment-20 | standardizedAssessmentScore | Geltungsbereich der Palliativ-Empfehlungen ist nicht genannt | umgesetzt wie vorgeschlagen |
| assessment-21 | rehabilitationMeasure | § 9 SGB IX ohne den Hinweis auf die heutige Fundstelle § 8 SGB IX | umgesetzt wie vorgeschlagen |
| bildgebung-03 | brainMriFinding, ctThoraxFinding | 'Unklarer Befund' ist in den beiden Befund-Elementen verschieden kodiert | umgesetzt wie vorgeschlagen |
| bildgebung-05 | brainMriFinding, ctThoraxFinding | Codes zum Patientenzustand stehen als Bildbefund im Befundbericht | umgesetzt wie vorgeschlagen |
| bildgebung-06 | prophylacticCranialIrradiationStatus, recistResponse | Nenner von QI 15 wird auf das falsche Ansprechen-Element verwiesen | umgesetzt wie vorgeschlagen |
| bildgebung-07 | recurrenceOrSecondPrimary | ICD-Code C34.9 trennt Rezidiv und Zweitkarzinom nicht | umgesetzt wie vorgeschlagen |
| bildgebung-09 | recistResponse, brainMriFinding | Notiz rechnet 260415000 zum mCODE-ValueSet, das eigene Mapping verneint das | umgesetzt wie vorgeschlagen |
| bildgebung-10 | recistResponse, restagingImagingDate | Beurteilung einen Monat nach Behandlungsende fehlt in Auslöser bzw. Rhythmus | umgesetzt wie vorgeschlagen |
| bildgebung-11 | brainMetastasisRiskProfile | Keine Regel, wenn beide Hochrisiko-Kriterien zutreffen | umgesetzt wie vorgeschlagen |
| bildgebung-12 | ctThoraxFinding | Prüfauftrag zu Clinical findings ist beantwortbar | umgesetzt wie vorgeschlagen |
| bildgebung-13 | restagingImagingDate, brainMriUnderTherapy | Vermerk 'nicht am Terminologieserver geprüft' ist überholt | umgesetzt wie vorgeschlagen |
| bildgebung-14 | ctThoraxScan, brainMriHighRisk, brainMriUnderTherapy | Datumselemente, deren Definition kein Datum nennt | umgesetzt wie vorgeschlagen |
| bildgebung-15 | ctThoraxScan | Verweis auf den Nachsorgetermin fehlt | zurückgestellt bis zur Entscheidung zu Issue #21 (dependsOn als Auslöser), kein dependsOn eingetragen |
| bildgebung-16 | chestXRayFollowUp | '2 Ebenen' ist nicht durch die zitierten Nachsorge-Stellen belegt | umgesetzt wie vorgeschlagen |
| bildgebung-17 | brainMriUnderTherapy, prophylacticCranialIrradiationStatus, curativeRecurrencePotential | Seitenangaben fehlen oder das Kapitel ist zu grob | umgesetzt wie vorgeschlagen |
| bildgebung-18 | abdominalUltrasoundFollowUp, petCtFollowUp, diagnosticReportDocument | Verantwortliche Rollen kommen in den Datenflüssen nicht als erfassend vor | Datenflüsse ergänzt; ob Sonografie hausärztlich/pneumologisch erbracht wird, als offener Punkt zu bestätigen |
| bildgebung-19 | recurrenceOrSecondPrimary | Datenfluss zur Tumordokumentation fehlt trotz zitierter DKG-Anforderung | umgesetzt wie vorgeschlagen |
| bildgebung-20 | diagnosticReportDocument | Definition nennt Sonografie und Zytologie nicht, die Werteliste schon | umgesetzt wie vorgeschlagen |
| bildgebung-21 | restagingImagingDate | Nur OPS-Codes mit Kontrastmittel, anders als bei den Nachsorge-CTs | OPS 3-202, 3-206, 3-207 ergänzt (an beiden Servern geprüft); Gültigkeit in OPS 2027 noch zu prüfen |
| diagnose-02 | administrativeGender | Pflichtbindung an administrative-gender, gelistet sind aber nur Fragecodes | umgesetzt wie vorgeschlagen |
| diagnose-04 | tumorHistology | Werteliste ohne Karzinoide, LCNEC, adenosquamöse und kombinierte Karzinome | Notiz ergänzt; zusätzliche ICD-O-3-Beispiele erst nach $lookup an beiden Servern (nicht aufgenommen) |
| diagnose-07 | molecularRetestingCtdna | Rückverweis auf das Ergebnis, Empf. 6.65 und eine Indikation fehlen | umgesetzt wie vorgeschlagen |
| diagnose-08 | fev1PercentPredicted, dlcoPercentPredicted, pulmonaryFunctionTest, … | „specializes“ verbindet Messwerte und Befunde mit Datum oder Untersuchung | umgesetzt wie vorgeschlagen |
| diagnose-09 | bodyMassIndex, weightChangePercent | BMI hängt angeblich von der Gewichtsänderung ab; Gewicht und Größe fehlen | umgesetzt wie vorgeschlagen |
| diagnose-10 | weightChangePercent | Bezugswert „Therapiebeginn“ ist bei mehreren Therapielinien mehrdeutig | umgesetzt wie vorgeschlagen |
| diagnose-11 | historyTakingPrimaryCare | Überschneidung mit Beratungsanlass und Patientenzielen ohne Abgrenzung | umgesetzt wie vorgeschlagen |
| diagnose-12 | tumorHistology | Histologie hängt angeblich vom molekularen Resistenzbefund ab | umgesetzt wie vorgeschlagen |
| diagnose-13 | molecularResistanceFinding | Grad EK steht bei einem Zitat aus dem Hintergrundtext | umgesetzt wie vorgeschlagen |
| diagnose-14 | molecularResistanceFinding | LOINC 82155-3 hat nur Versuchsstatus; die Notes sagen das nicht | umgesetzt wie vorgeschlagen |
| diagnose-15 | tumorLocalisation | Häufigkeit „once“ passt nicht zu 0..* und zu Zweittumoren | umgesetzt wie vorgeschlagen |
| diagnose-16 | cancerDiagnosis, comorbidity, patientName | Herkunft nennt Zeilen der falschen Erhebungsmappe | umgesetzt wie vorgeschlagen |
| diagnose-17 | patientName | Zweite Fundstelle DE-035 nennt keinen Namen | umgesetzt wie vorgeschlagen |
| diagnose-18 | patientContactMasterData | Label ohne Beruf/Arbeitgeber; Dolmetschbedarf ist nicht erfassbar | umgesetzt wie vorgeschlagen |
| diagnose-19 | comorbidity | Bindung „extensible“, Text verlangt aber ICD-10-GM; Fundstelle nennt fremde Datei | umgesetzt wie vorgeschlagen |
| diagnose-20 | riskFactorAndAlert, historyTakingPrimaryCare, acuteIntercurrentIllness | Mappings ohne Pfad und mit mehreren Ressourcen in einem Eintrag | umgesetzt wie vorgeschlagen |
| diagnose-21 | riskFactorAndAlert | Werte decken „schwere“ Allergie und junge Patient:innen nicht ab | umgesetzt wie vorgeschlagen |
| diagnose-23 | smokingStatus | Onkologie soll erheben, liest laut Datenfluss aber nur; offener Punkt 1 überholt | capture für die Onkologie gesetzt; fachliche Bestätigung als offener Punkt |
| diagnose-24 | tobaccoCessationCounselling | 719509001 Bupropion therapy drückt allein keine Tabakentwöhnung aus | umgesetzt wie vorgeschlagen |
| diagnose-25 | dlcoPercentPredicted | „Bei Strahlentherapie verlaufsentscheidend“ ist nicht belegt | umgesetzt wie vorgeschlagen |
| palliativ-03 | treatmentDecisionDocumentation | Zurückgezogener LOINC-Code 56447-6 wird als Kandidat vorgeschlagen | bereits in §21.1 erledigt |
| palliativ-05 | dyspneaIntensityNrs, painIntensityNrs | Verbindliche Bindung an Codes, die das Messergebnis nicht bezeichnen | umgesetzt wie vorgeschlagen |
| palliativ-06 | painIntensityNrs | SNOMED 1284857008 für die Schmerz-NRS kann jetzt ergänzt werden | umgesetzt wie vorgeschlagen |
| palliativ-08 | caregiverBurdenScore | Label nennt CAREPAL, die Definition sieht dort keinen Summenscore | umgesetzt wie vorgeschlagen |
| palliativ-09 | caregiverBurdenScore, dyspneaIntensityNrs, GLOSSARY.md | Status „pending-mapping“ trotz Aussage, dass es keinen Code gibt | umgesetzt wie vorgeschlagen |
| palliativ-10 | palliativeCareTier, spiritualNeedsAssessment | Erfassungstakt passt nicht zur eigenen Anweisung und zur Leitlinie | umgesetzt wie vorgeschlagen |
| palliativ-11 | symptomAssessmentInstrument | POS und Distress-Thermometer stehen in der Definition, aber nicht in der Werteliste | umgesetzt wie vorgeschlagen |
| palliativ-12 | treatmentDecisionDocumentation, advanceDirectiveDocument | Offene Prüffragen zum SNOMED-Dokumenttyp sind jetzt weitgehend beantwortet | advanceDirectiveDocument: Prüfauftrag erledigt; treatmentDecisionDocumentation: 307851007 liegt nicht unter 229059009 ($subsumes MII TermServ: not-subsumed), SNOMED-Code im Dokumenttyp weggelassen |
| palliativ-13 | advanceCarePlanning, palliativeCareTier | Offene Punkte beschreiben Inhalte, die es im Bestand nicht mehr gibt | umgesetzt wie vorgeschlagen |
| palliativ-14 | functionalStatus | Kein Verweis auf die beiden ECOG-Elemente, obwohl der ECOG dreifach erfassbar ist | umgesetzt wie vorgeschlagen |
| palliativ-15 | patientGoalsAndPreferences | Mapping auf Goal hat keinen Platz für die angegebenen Codes | umgesetzt wie vorgeschlagen |
| palliativ-16 | dyingPhaseDiagnosed, docs/methodology.md | Sterbephase ist nicht als schutzbedürftig markiert, obwohl die Methodik das behauptet | umgesetzt wie vorgeschlagen |
| quer-03 | adverseEventCtcaeGrade, coTreatingProviderContact, followUpInterval, … | 13 Teil-Ganzes-Beziehungen stehen nur in einem der beiden Elemente | umgesetzt wie vorgeschlagen |
| quer-04 | cancerTreatmentHistory, currentTumorStatus, dischargeOrVisitReport, … | 15 Beziehungen zwischen Ober- und Unterbegriff ohne Gegenrichtung | umgesetzt wie vorgeschlagen |
| quer-05 | brainMriFinding, ctThoraxFinding, dlcoPercentPredicted, fev1PercentPredicted, … | Ergebnis-Elemente sind als Spezialfall der Untersuchung verknüpft statt als deren Teil | umgesetzt wie vorgeschlagen |
| quer-06 | qualityOfLifeScore, qolEortcQlqC30 | Richtung verkehrt: allgemeine Lebensqualität als Spezialfall des QLQ-C30 | umgesetzt wie vorgeschlagen |
| quer-07 | laboratoryTestFollowUp, laboratoryResultsReport | Laborbefund der Hausarztpraxis gilt als Spezialfall des Nachsorge-Labors, ist aber weiter | umgesetzt wie vorgeschlagen |
| quer-08 | functionalStatus, ecogPerformanceStatus | Funktionsstatus enthält den ECOG, ist mit den ECOG-Elementen aber nicht verknüpft | umgesetzt wie vorgeschlagen |
| quer-09 | ecogPerformanceStatus, firstFollowUpVisitDate, psychoOncologyReferral, … | 13 Elemente mit Standard-Codes haben keinen standard_binding_status | umgesetzt wie vorgeschlagen |
| quer-10 | dyspneaIntensityNrs, distressThermometerScore | Verbindliche Bindung „required“, obwohl das Mapping offen ist | umgesetzt wie vorgeschlagen |
| quer-11 | schemas/data-element.schema.json; diagnosticReportDocument, adverseEventCtcae | Schema zählt KDL und MedDRA nicht zu den Terminologien, die „mapped“ begründen | umgesetzt wie vorgeschlagen |
| quer-12 | postTherapyComplication, adverseEventCtcae, immuneRelatedAdverseEvent, … | Komplikationen und Nebenwirkungen stehen teils unter „befund“, teils unter „diagnose“ | nur offener Punkt in `treatmentSideEffectOrComplication` und Glossar „Komplikation, wenn als Diagnose notiert“; Kategorie mit der Nachsorge-WG klären |
| quer-14 | GLOSSARY.md; phq9DepressionScore, caregiverBurden, caregiverBurdenScore, … | Frequenz-Codes im Glossar fehlen oder passen nicht zur Verwendung | umgesetzt wie vorgeschlagen |
| quer-15 | distressThermometerScore, ecogPerformanceStatus, firstFollowUpVisitDate, … | Dieselbe Rolle heißt „Onkologe“ und „Onkolog:in“, „Hausarzt“ und „Hausärzt:in“ | umgesetzt wie vorgeschlagen |
| quer-16 | therapyLineNumber, curativeRecurrencePotential | Evidenzgrad zitierter Literatur steht als Evidenzlevel der Leitlinienstelle | umgesetzt wie vorgeschlagen |
| quer-17 | functionalStatus, painIntensityNrs, dyspneaIntensityNrs | ICF-Codes gelten als nicht prüfbar, sind inzwischen aber an tx.fhir.org bestätigt | umgesetzt wie vorgeschlagen |
| quer-18 | GLOSSARY.md | Glossar nennt CTCAE v6.0 „geplant“, die Elemente verwenden sie als veröffentlicht | bereits in §21.1 erledigt |
| quer-20 | docs/methodology.md | Lückenanalyse zum MII-Kerndatensatz passt nicht mehr zu den Mappings der Elemente | umgesetzt wie vorgeschlagen |
| quer-21 | README.md | README nennt Mappings auf openEHR, im Katalog gibt es keines | umgesetzt wie vorgeschlagen |
| quer-22 | docs/methodology.md | Methodik: Stand, angelegte Phasen und Screening-Angabe nicht nachgezogen | umgesetzt wie vorgeschlagen |
| quer-23 | screeningProgramEnrolment | KFE-RL-Fundstelle kann jetzt von „andere“ auf „G-BA KFE-RL“ umgestellt werden | umgesetzt wie vorgeschlagen |
| therapie-04 | immuneRelatedAdverseEvent | Codes für neurologische und rheumatische irAE fehlen, Sammelcode zeigt keine Immunursache | umgesetzt wie vorgeschlagen |
| therapie-05 | laboratoryTestFollowUp | Wertebereich enthält nach eigener Angabe keinen einzigen Antwortwert | umgesetzt wie vorgeschlagen |
| therapie-08 | GLOSSARY.md (Eintrag irAE), immuneRelatedAdverseEvent | Glossar nennt für irAE einen SNOMED-Code, den der Server nicht kennt | bereits in §21.1 erledigt |
| therapie-09 | currentMedicationPlan, opioidDailyOmme | Abhängigkeit zwischen Medikationsplan und oMME zeigt in die falsche Richtung | umgesetzt wie vorgeschlagen |
| therapie-10 | laboratoryTestFollowUp, laboratoryResultsReport | Laboruntersuchung „generalisiert“ Laborbefund, obwohl der Befund der weitere Begriff ist | umgesetzt wie vorgeschlagen |
| therapie-11 | treatmentSideEffectOrComplication | Definition „nach einer Tumorbehandlung“ schließt Ereignisse während der Therapie aus | umgesetzt wie vorgeschlagen |
| therapie-12 | cancerTreatmentHistory, systemicTherapyRegimen | „Erfolgte Tumortherapie“ ist kein Oberbegriff des „aktuellen“ Regimes | nicht übernommen (Entscheidung der Maintainer:in); `cancerTreatmentHistory` behält generalizes `systemicTherapyRegimen` |
| therapie-13 | treatmentStatus | Mapping setzt LOINC 59557-9 fest, die eigenen Hinweise halten ihn für kaum geeignet | umgesetzt wie vorgeschlagen |
| therapie-14 | immuneRelatedAdverseEvent, adverseEventCtcaeGrade | Verweis auf den CTCAE-Grad fehlt bei der irAE | umgesetzt wie vorgeschlagen |
| therapie-15 | adverseEventCtcae, immuneRelatedAdverseEvent, adverseEventCtcaeGrade | Ereignis und zugehöriger Grad haben verschiedene Frequenzen | umgesetzt wie vorgeschlagen |
| therapie-17 | laboratoryPanelSurveillance | Offener Punkt diskutiert ein Mapping, das längst ersetzt ist | umgesetzt wie vorgeschlagen |
| therapie-18 | laboratoryPanelSurveillance | Laborpanel gilt auch für SCLC, ist aber nur mit der NSCLC-Leitlinie belegt | umgesetzt wie vorgeschlagen |
| therapie-19 | systemicTherapyRegimen, therapyLineNumber | Grad und Evidenzstufe stehen an Zitaten, die nur Hintergrundtext sind | umgesetzt wie vorgeschlagen |
| therapie-20 | curativeTreatmentModality | OPS-Codes für erweiterte Lobektomie und erweiterte Pneumonektomie fehlen | umgesetzt wie vorgeschlagen |
| therapie-21 | curativeTreatmentModality | Wert „Immuntherapie“ hat keine eigene Fundstelle, zielgerichtete Therapie schon | umgesetzt wie vorgeschlagen |
| therapie-22 | laboratoryResultsReport | S3 Kap. 6.2 wird in constraints_de genutzt, fehlt aber als Fundstelle | umgesetzt wie vorgeschlagen |
| therapie-23 | tumorBoardDecision | Empf. 8.26 ist genannt, aber ohne Seite und Zitat | umgesetzt wie vorgeschlagen |
| therapie-24 | immuneRelatedAdverseEvent | Offene Frage zur Zulässigkeit der SNOMED-Codes ist inzwischen beantwortbar | umgesetzt wie vorgeschlagen |
| therapie-26 | opioidDailyOmme | Angabe zum Standardbezug des Wertebereichs fehlt | umgesetzt wie vorgeschlagen |
| therapie-27 | currentMedicationPlan | Apotheke ist als verantwortlich genannt, kommt im Datenfluss aber nicht vor | umgesetzt wie vorgeschlagen |
| visiten-01 | structuredSurveillancePlan, structuredFollowUpPlan | Verlaufsplan Stadium IV ist als Spezialfall des kurativen Nachsorgeplans modelliert | umgesetzt wie vorgeschlagen |
| visiten-03 | surveillanceVisit (ebenso recistResponse, restagingImagingDate) | 6–8-Wochen-Intervall: Abweichung von der aktuellen S3-LL ist nicht vermerkt | umgesetzt wie vorgeschlagen |
| visiten-04 | postInductionEvaluationDate | Onkopedia-SCLC-Quelle belegt eine Kontrolle, die das Element selbst ausschließt | umgesetzt wie vorgeschlagen |
| visiten-05 | postInductionEvaluationDate | Kardinalität 0..1 passt nicht zur Häufigkeit „einmal je Therapielinie“ | umgesetzt wie vorgeschlagen |
| visiten-06 | followUpVisitDate | followUpVisitDate verlangt kurative Absicht, Nachsorgeplan und Erstvorstellung nicht | umgesetzt wie vorgeschlagen |
| visiten-07 | firstFollowUpVisitDate | Abweichung > 8 Wochen soll dokumentiert werden, es gibt aber kein Feld dafür | umgesetzt wie vorgeschlagen |
| visiten-08 | followUpInterval | frequency_pattern nennt den Visitenrhythmus statt der Erhebungshäufigkeit | umgesetzt wie vorgeschlagen |
| visiten-09 | consultationModality | Definition enthält ein Studienergebnis statt nur die Kontaktform zu beschreiben | Definition neu; Profil-URL bei fhir-r4-base nicht ergänzt (laut Vorschlag nur einheitlich für alle 17 Elemente) |
| visiten-10 | coTreatingProviderContact, responsiblePrimaryCarePhysician | Hausarztpraxis wird in zwei Elementen erfasst, ohne Regel, welches führt | umgesetzt wie vorgeschlagen |
| visiten-11 | coTreatingProviderContact, responsiblePrimaryCarePhysician | Hausarztpraxis ist verantwortlich, darf laut Datenfluss aber nur lesen | umgesetzt wie vorgeschlagen |
| visiten-12 | coTreatingProviderContact (ebenso cancerDiagnosis, cancerTreatmentHistory, comorbidity, … | Herkunftsangabe ordnet eine Zeile der falschen Erhebungsmappe zu | umgesetzt wie vorgeschlagen |
| visiten-13 | survivorshipCarePlan | Abschlussbericht ist mit keinem der Elemente verknüpft, die er enthalten soll | umgesetzt wie vorgeschlagen |
| visiten-14 | plannedFollowUpAppointment | Termine unter Systemtherapie sind zitiert, aber nicht verknüpft | umgesetzt wie vorgeschlagen |
| visiten-15 | docs/methodology.md (followUpInterval) | Methodik nennt Onkopedia als Quelle für den S3-Code Q3M-Y1-Y2 | umgesetzt wie vorgeschlagen |
| visiten-16 | docs/methodology.md (survivorshipCarePlan) | Methodik nennt ein KBV-MIO-Mapping, das survivorshipCarePlan nicht hat | Z. 183 bereits in §21.1/§21.2 erledigt; Z. 88 mit quer-22 |

**Validierungslauf gegen die Primärquellen** (4 KI-Agenten, nur lesend; S3-LL Lungenkarzinom 5.1, S3-LL Palliativmedizin 3.0, Onkopedia NSCLC/SCLC, S3-LL Tabak 3.1, DKG-EB K1; Codes an tx.fhir.de, tx.fhir.org und MII TermServ): 20 Hinweise, behoben: ICF-Hinweise in drei Elementen und Doku berichtigt (ICF liegt seit der URI-Umstellung auch am MII TermServ vor, BfArM-ICF 2005 ohne Anzeigetexte); HADS-Schwellen nach der Originalarbeit; Anzeigetext 74156-1 „Oncology Plan of Care and Summary Note“; Fundstelle Kap. 8.5.2 in `curativeTreatmentModality`; Fundstelle S3 Kap. 6.2 in `laboratoryPanelSurveillance`; zwei bedingte Datenflüsse als offene Punkte (`abdominalUltrasoundFollowUp`, `smokingStatus`); Glossarzeilen CR, Distress-Thermometer, Q1M; Zähler. Vollständige Terminologie-Querprüfung danach: MII TermServ OK=410, LOCAL=30, UNVERIFIABLE=3 (MedDRA); tx.fhir.de OK=397, NOT-FOUND=9 (ICD-O-3, bekannt), UNVERIFIABLE=7 (ICF, MedDRA); kein Code inaktiv. Zähler danach: 443 Codings, 157 offene Punkte.

**Für die Maintainer:in (GitHub, nicht von Agenten ausgeführt):** #20 um `painIntensityNrs` und die Beispielwerte in `laboratoryTestFollowUp` ergänzen; #21 Kommentar zu den geänderten dependsOn-Kanten und zu bildgebung-15; #23 Zahlen berichtigen (pending-mapping nur noch `symptomAssessmentInstrument`); #27 schließen (quer-23 umgesetzt, vgl. §19.6 Nr. 3); #28 Vermerk zu visiten-08/-15; #31 Vermerk zu bildgebung-07. Nachsorge-WG: Abweichung von DE-032 (therapie-15), Kategorie befund/diagnose (quer-12), OMD und Phasentitel (visiten-06). Allgemeinmedizin-Gruppe: Abgrenzung `historyTakingPrimaryCare` (diagnose-11).

### 21.6 Offene GitHub-Issues geprüft (2026-12-20)

Alle 16 offenen Issues (#17 bis #32) lesend gegen den lokalen Stand geprüft (KI-Agent; keine GitHub-Aktion, keine Kommentare gepostet). Umgesetzt wurden nur Änderungen ohne fachliche Entscheidung, die die Maintainer:in am 2026-12-20 freigegeben hat. Je Issue: Status · lokal geändert · offen.

- **#17** (offen, Entscheidung nötig) · nichts geändert · klinisches Review zu „Nachbehandlung“ nach KFE-RL § 38 Abs. 3 und Modellierung von `screeningProgramEnrolment`; Stand-Kommentar auf GitHub durch die Maintainer:in.
- **#18** (offen, Entscheidung nötig) · nichts geändert · Option 1 bis 3 für das ICI-Monitoring in `laboratoryPanelSurveillance` (klinisches Review).
- **#19** (teilweise erledigt) · `scripts/verify-terminology.py`: ein sonst geführtes Codesystem, das ganz fehlt (alle Codes NOT-FOUND), meldet das Skript jetzt als SYSTEM-MISSING mit Exit-Code 1; als fehlend erwartet sind MedDRA überall und ICF an tx.fhir.de (weiter UNVERIFIABLE); ein nur teilweise vorhandenes System (ICD-O-3 an tx.fhir.de) bleibt NOT-FOUND. Kontrolllauf an tx.fhir.de unverändert: OK=397, NOT-FOUND=9 (ICD-O-3), UNVERIFIABLE=7, LOCAL=30. `AI_USAGE.md` (Werkzeugtabelle, Abschnitt Grenzen) und `docs/methodology.md` (MII TermServ) zur Verfügbarkeit von KDL und ICF berichtigt: KDL am 2026-11-25 nicht abrufbar, seit 2026-12-20 wieder als Jahrgang 2025 (tx.fhir.de: KDL 2026.0.0); ICF am MII TermServ seit dem URI-Wechsel auf `http://hl7.org/fhir/sid/icf` als BfArM-ICF 2005 ohne Anzeigetexte, an tx.fhir.de nicht, an tx.fhir.org als ICF 2017a; MedDRA an keinem Server. Der historische Eintrag §15 bleibt unverändert. · **Kann geschlossen werden** (§19.6 Nr. 8); der vollständige Curator-Lauf zu `AI_USAGE.md` (§19.6 Nr. 7) steht weiter aus.
- **#20** (offen, Entscheidung nötig) · `structuredSurveillancePlan`: offener Punkt zur Rolle des KDL-Codings SD150101 (Dokument- statt Wertebene) ergänzt · Konvention für KDL-Codings (Option 1 bis 5) durch die Maintainer:in; auf GitHub `painIntensityNrs` und `laboratoryTestFollowUp` im Issue ergänzen (§21.5).
- **#21** (offen, Entscheidung nötig) · `docs/methodology.md` §3.2 nennt jetzt alle sieben Relationen; `scripts/validate.py` meldet Zyklen über `dependsOn` als Hinweis (heute 3: bronchoscopyFollowUp ↔ recurrenceOrSecondPrimary; petCtFollowUp ↔ recurrenceOrSecondPrimary; ctAbdomenFollowUp → followUpVisitDate → followUpInterval → curativeRecurrencePotential → recurrenceOrSecondPrimary → ctAbdomenFollowUp) · Bedeutung von `dependsOn` (Option 1 bis 4); danach Zyklenprüfung auf Fehler umstellen und `RECIPROCITY_PENDING` (tumorBoardDecision) klären.
- **#22** (offen, Entscheidung nötig) · nichts geändert · Form der Standards-Beobachtungsliste (Option 1 bis 4).
- **#23** (offen, Entscheidung nötig) · `scripts/validate.py` meldet einen lokalen Code (`local-no-standard-binding`) bei `standard_binding_status` ungleich `no-standard-found` als Hinweis (heute 1: `symptomAssessmentInstrument`/MIDOS2 bei pending-mapping) · Strategie (Option 1 bis 5) und Regel für gemischte Wertebereiche; danach ggf. zum Fehler hochstufen; Zahlen im Issue-Text auf GitHub berichtigen.
- **#24** (teilweise erledigt) · nichts geändert · Freigabe von Option 3 (open-issues.md, Feldreferenz) und ggf. Spalten in `phases-overview`.
- **#25** (offen, Entscheidung nötig) · nichts geändert · Governance-Entscheidung zu git-Befehlen der Agenten (AGENTS.md Regel 6, Option 1 bis 3).
- **#26** (offen, Entscheidung nötig) · Doku berichtigt: `docs/howto-add-element.md` (Zuweisung über `needs-triage`, CODEOWNERS nur bei PRs), `docs/github-workflow.md` §1 (Branch-Protection vorgesehen, noch nicht aktiv; CODEOWNERS-Teams `@mihub-ap8/*` sind Platzhalter), `CONTRIBUTING.md` (Direktkontakt über CODEOWNERS erst nach Anlage der Teams), `docs/methodology.md` §4.2 (Governance noch nicht eingerichtet) · Benennung des Review-Boards durch das Konsortium, Option 1 bis 3, Branch-Protection auf GitHub einrichten.
- **#27** (erledigt) · nichts weiter geändert (quer-23 in §21.5) · **Schließen, sobald die Änderung an `screeningProgramEnrolment` in `dev` liegt.**
- **#28** (offen, Entscheidung nötig) · nichts geändert · Nachsorge-WG zu Kontakten, Raster und Kardinalität von `followUpInterval`.
- **#29** (offen, Entscheidung nötig) · `treatmentSideEffectOrComplication`: offener Punkt zur nicht erfassbaren auslösenden Therapie ergänzt (gemeinsam mit `postTherapyComplication`) · Option 1 bis 3 und Erfassungsrolle der Hausarztpraxis (Nachsorge-WG, Allgemeinmedizin).
- **#30** (offen, Entscheidung nötig) · nichts geändert · Ergebnis der WG-Diskussion zur Sterbephase, Option 1 bis 3.
- **#31** (teilweise erledigt) · `recurrenceOrSecondPrimary`: 1. offener Punkt verweist auf den Reviewer-Kommentar der Nachsorge-WG (getrennt auflisten, Lokalisation relevant; `docs/reviews/2026-10-13-erhebungen.md#wg-de-014`) · Aufteilung (Option 1 bis 3), danach `RECIPROCITY_PENDING` (currentTumorStatus) auflösen.
- **#32** (offen, Entscheidung nötig) · `socialSituation`: offener Punkt zum Pflegegrad nach § 15 SGB XI (HL7-DE-Basisprofil observation-de-pflegegrad) ergänzt, ohne Codes oder Bindung (Zwischenlösung nach Option 2) · eigenes Element oder Teilaspekt (Klinik, Maintainer:in).

**Element-Änderungen** (`structuredSurveillancePlan`, `treatmentSideEffectOrComplication`, `recurrenceOrSecondPrimary`, `socialSituation`): je Vermerk in `provenance.history[-1].change`, Versionen unverändert (nur offene Punkte). Zähler danach: 443 Codings, 160 offene Punkte (vorher 157; +3 aus #20, #29, #32). Prüfungen: `validate.py` 112/112 OK (neue Hinweise: 3 dependsOn-Zyklen, 1 lokaler Code bei pending-mapping), `build-catalog.py --check` aktuell, `build-fhir-logical-models.py` und `validate-agent-skills.py` ohne Fehler.

## 22 Lizenzprüfung der Terminologien (2026-12-20)

**Auftrag der Maintainer:in (2026-12-20):** Lizenzbedingungen der genutzten Terminologien in einem separaten Agenten prüfen, Verstöße feststellen und beheben; Forschungs- und nicht-kommerzieller Kontext; Disclaimer und Lizenzen nach Bedarf aktualisieren; alles in einem eigenen Branch und PR. Branch `docs/terminology-license-compliance` (von `dev`, `dbe4172`). Für Branch, Commit, Push und PR gilt die ausdrückliche Anweisung anstelle von AGENTS.md Regel 6.

**Bericht:** `docs/reviews/2026-12-20-lizenzpruefung.md` (KI-Sub-Agent, nur lesend; Gegenprüfung der tragenden Klauseln an den Primärquellen in Abschnitt 9). Keine Rechtsberatung.

### 22.1 Ergebnis

| Terminologie | Befund | Behebung |
| --- | --- | --- |
| LOINC | Verstoß: Codes ohne LOINC-Namen in den erzeugten Sichten und in Hinweistexten; vier Dritthinweise fehlten | Generator gibt `system:code (Anzeigetext)` aus; LOINC-Namen in 44 Elementen ergänzt; Dritthinweise in `NOTICE.md` |
| ICF | Verstoß: drei Anzeigetexte wichen vom amtlichen Titel ab | b440, d4, d5 berichtigt |
| RadLex (nur `docs/screening/`) | Verstoß: Hinweis fehlte | Abschnitt in `NOTICE.md` |
| SNOMED CT | Risiko: Grundlage nicht genannt, eine deutsche Bezeichnung der Germany Edition | Global Patient Set (CC BY-ND 4.0) als Grundlage mit Vermerk; deutsche Bezeichnung entfernt |
| MedDRA | Risiko: Weitergabe beschränkt | alle MedDRA-Codes entfernt |
| ATC, KDL, ICD-O-3 | Risiko: Genehmigungs- bzw. Nutzungsfragen offen | unverändert, als „in Klärung“ geführt; Quellenangaben vervollständigt |
| ICD-10-GM, OPS, UCUM, HL7 FHIR | konform | Quellenangaben wörtlich (BfArM), UCUM-Lizenz 1.2 |

### 22.2 Freigegebene Änderungen an Elementen

Freigabe der Maintainer:in je Element bzw. Gruppe am 2026-12-20. Keine Änderung ist brechend (howto §C: Anzeigetexte, Hinweise, Codes entfernt bei Bindung `extensible`); alle betroffenen Elemente tragen seit dem letzten Release bereits eine neue Patch- oder Minor-Version, daher kein weiterer Sprung. Vermerk je Element im letzten Eintrag von `provenance.history` und in `provenance.verification`.

| Element | Änderung |
| --- | --- |
| `adverseEventCtcae` | 3 MedDRA-Codings entfernt, MedDRA-Codes aus Hinweisen, Mapping-Notizen und offenem Punkt entfernt; CTCAE-Begriffe mit Quelle NCI; `standard_binding_status` mapped → pending-mapping |
| `dyspneaIntensityNrs` | ICF b440 (statt „Funktionen der Atmung“), auch im offenen Punkt |
| `functionalStatus` | ICF d4, d5 (Zusatz „(Aktivität & Partizipation)“ entfernt) |
| `palliativeCareTier` | deutsche Bezeichnung der SNOMED CT Germany Edition aus dem Hinweis entfernt |
| 44 Elemente | offizieller LOINC-Name (Long Common Name, LOINC 2.83, tx.fhir.de) hinter 131 LOINC-Codes in Hinweis-, Mapping- und Prüftexten ergänzt; Versionsgeschichte unverändert |

Gleiche Änderungen in den Entwürfen der Quellen-Extraktion (`entwuerfe/ergaenzungen/…/adverseEventCtcae.yaml`, `dyspneaIntensityNrs.yaml`, `palliativeCareTier.yaml`; `entwuerfe/neu/treatment/adverseEventCtcaeTreatment.yaml`: 2 MedDRA-Codings entfernt). MedDRA-Codes in fünf Berichten unter `docs/reviews/` durch „[MedDRA-Code entfernt]“ ersetzt. Die Git-Historie und die Releases bis `v0.1.0-rc.2` enthalten die Codes weiter.

Bilanz: Codings 437 → 434 (`catalog/statistics.md`).

### 22.3 Doku und Werkzeuge

- `NOTICE.md`: SNOMED CT (Grundlage GPS, Vermerk, Grenzen), LOINC (Namenspflicht, sieben Dritthinweise mit LOINC-Namen, offene Stellen), BfArM-Quellenangaben für ICD-10-GM, OPS, ICD-O-3 und ICF wörtlich aus dem Anhang der Downloadbedingungen, KDL 2026.0.0, MedDRA (keine Codes mehr), UCUM 1.2, neue Abschnitte RadLex, NCI Thesaurus, DICOM und Terminologieserver.
- `README.md`: Badge „Lizenz eigene Inhalte“ (Link auf den Abschnitt „Lizenz und Drittinhalte“), Terminologie-Tabelle, SNOMED-CT-Vermerk, Stände, „In Klärung“ auf Stand 2026-12-20.
- `DISCLAIMER.md` § 8 (EN/DE): Terminologieliste, Hinweispflicht, SNOMED CT über GPS, MedDRA, offene Punkte. Der Text bleibt ein Entwurf für das Justiziariat.
- `schemas/data-element.schema.json`: Beschreibung für `iso13972_metadata.license`; Hinweis bei `meddra`.
- `scripts/build-catalog.py`: Codings mit Anzeigetext, Hinweis auf Drittinhalte in den Markdown-Sichten; Sichten neu erzeugt.
- `scripts/build-elicitation-workbook.py`: Hinweis auf Drittinhalte und LOINC-Vermerk im Blatt „Anleitung“; `templates/datenelement-erhebung.xlsx` neu erzeugt.
- `GLOSSARY.md` (§13, mit Freigabe): GPS, CC BY-ND 4.0, RadLex, NCIt; deutsche Beispielbezeichnung bei „SNOMED CT Germany Edition“ entfernt; LOINC-Namen bei vier Einträgen.
- `docs/methodology.md` (Limitationen, Iterations-Log), `docs/releases/v0.2.0-rc.1.md` (Zähler, Abschnitt „Drittinhalte“, Checkliste), Verweis im Bericht `07-lizenzen.md` auf den Nachfolger.

### 22.4 Prüfungen

- `validate.py` 112/112 OK; `build-catalog.py --check`: alle 7 Sichten aktuell; `validate-agent-skills.py` OK.
- Alle 85 LOINC-Codes der Hinweistexte per `$lookup` an tx.fhir.de geprüft (LOINC 2.83), Namen von dort übernommen.
- Gegenprüfung an den Primärquellen: LOINC-Lizenz (Namenspflicht), LOINC-Detailseiten (Dritthinweise), SNOMED GPS, CC BY-ND 4.0, UCUM 1.2, BfArM-Downloadbedingungen (Anhänge wörtlich). Bericht Abschnitt 9.1.

### 22.5 Offene Punkte

1. SNOMED CT: Abgleich der Codes mit der GPS-Datei (Download verlangt eine persönliche Registrierung); Einordnung Sammlung oder abgeleitetes Material nach CC BY-ND 4.0 (Justiziariat).
2. Anfragen an Rechteinhaber: AOK-Bundesverband/WIdO (ATC), DVMD (KDL), BfArM (ICD-O-3, ICF: weltweiter Abruf, Genehmigung für akademische Einrichtungen). Nur durch die Maintainer:in.
3. ~~LOINC-Namen und Dritthinweise in `docs/reviews/` und `docs/screening/`~~ erledigt 2026-12-20, siehe §22.6.
4. ~~Screening-Erhebungsmappe: Hinweis auf Drittinhalte und LOINC-Vermerk~~ erledigt 2026-12-20, siehe §22.6.
5. RadLex: ~~Link oder Kopie der Lizenz~~ Kopie beigelegt 2026-12-20 (§22.8). ~~Anzeigetexte von RadLex, NCIt und DICOM in den Entwürfen gegen die Quellen prüfen~~ erledigt 2026-12-21, siehe §24. Offen: EBM, RadElement und openEHR nicht geprüft.
6. Veröffentlichte Stände (`main`, `v0.1.0-rc.1`, `-rc.2`, Zenodo): Text „Drittinhalte“ in die Zenodo-Beschreibungen und GitHub-Release-Notizen übernehmen, Zugang zu den Dateien von rc.1/rc.2 sperren; korrigierter Stand mit dem nächsten Release. Git-Historie nicht umschreiben. Schritte jetzt in der Release-Checkliste `docs/releases/v0.2.0-rc.1.md` Nr. 4–8 (§22.8). Nur durch die Maintainer:in.
7. ~~Glossar, inhaltlich: 4 SNOMED-CT-Codes, 7 LOINC-Codes mit ungültiger Prüfziffer, 2 LOINC-Codes mit falscher Bedeutung~~ erledigt 2026-12-20, siehe §22.7.
8. ~~`AI_USAGE.md`: diesen Lauf nachtragen~~ erledigt 2026-12-20, siehe §23.

### 22.6 Nachtrag: LOINC-Namen in Berichten und Screening-Unterlagen (2026-12-20)

Auftrag der Maintainer:in (Chat, 2026-12-20): „LOINC-Namen auch in docs/reviews und docs/screening ergänzen“. Kein Element unter `elements/` geändert, daher keine Versionsänderung und keine neuen Einträge in `provenance`.

| Änderungstyp | Ort | Quelle | Begründung |
| --- | --- | --- | --- |
| LOINC-Namen ergänzt (764 Stellen in 133 Dateien) | `docs/reviews/**` (Markdown, YAML-Entwürfe, JSON-Extraktionen), `docs/screening/` (Dossier, Entwürfe, `pruefprotokoll.json`, `quellen.json`) | `$lookup` an tx.fhir.de (LOINC 2.83), 269 verschiedene Codes, alle gefunden | LOINC-Lizenz: Code nur zusammen mit einem LOINC-Namen |
| Hinweis auf Drittinhalte und LOINC-Vermerk ergänzt | `docs/screening/datenelement-erhebung-screening.xlsx`, Blatt „Anleitung“ (eine Zeile nach dem CC-BY-Hinweis; übrige Blätter unverändert; im Blatt „Codes“ trugen alle 25 LOINC-Codes schon den Namen) | LOINC-Lizenz, NOTICE.md | Pflichtvermerk und Abgrenzung der eigenen Lizenz |
| Hinweise Dritter für 8 weitere Codes | `NOTICE.md`, Abschnitt LOINC (55757-9, 55758-7, 70274-6, 70726-5, 52495-9, 101807-6, 89204-2, 45670-7) | Detailseiten `https://loinc.org/<Code>/`, gelesen 2026-12-20; für alle 269 Codes abgefragt, 15 tragen einen Hinweis | `EXTERNAL_COPYRIGHT_NOTICE` ist weiterzugeben |

Verfahren: Name hinter dem ersten Vorkommen je Code und Absatz bzw. Textfeld, Format `CODE „Name“`; ausgelassen, wo der Name dort schon stand. In YAML und JSON nur Textfelder; `code`, `system`, `display` und Kennungen blieben unverändert. YAML und JSON wurden vorab auf byte-gleiche Rückschreibung geprüft. Die Namen bekannter Fehlcodes (z. B. 73831-0, 89200-0) zeigen jetzt die tatsächliche LOINC-Bedeutung; die Stellen waren dort schon als falsch markiert. 45670-7 (interRAI) ist auf nicht-kommerzielle Nutzung beschränkt und kommt nur im Screening-Prüfprotokoll vor; vor einer Übernahme klären. Berichte bleiben sonst unveränderte Momentaufnahmen.

### 22.7 Nachtrag: Codes im Glossar korrigiert (2026-12-20)

Auftrag der Maintainer:in (Chat, 2026-12-20): „Codierungen korrigieren“. Freigabe per Rückfrage: alle neun Ersatzcodes wie in den Elementen, PD mit 271299001, irAE mit 62014003 und Hinweis auf spezifische Begriffe, als Commit in PR #35. Geändert ist nur `GLOSSARY.md` (Spalte „Quelle“). Die Elemente führten die richtigen Codes schon seit der Terminologie-Verifikation vom 2026-10-13 (`docs/reviews/2026-10-13-terminologie-verifikation.md`); das Glossar war damals nicht nachgezogen worden. Berichte bleiben unveränderte Momentaufnahmen.

| Begriff | Alt | Neu | Begründung |
| --- | --- | --- | --- |
| EORTC QLQ-C30 | LOINC 73831-0 | SNOMED 273446001 | 73831-0 = „Adolescent depression screening assessment“; LOINC führt das Instrument nicht |
| IPOS | Hinweis „LOINC 89200-0 war ein Fehlcode“ | Hinweis gestrichen | SNOMED 718975008 stand schon da |
| HADS | LOINC 62106-6 | SNOMED 273524006, 401319005, 401320004 | 62106-6 ungültige Prüfziffer; LOINC führt die HADS nicht |
| PD | SNOMED 271879005 | SNOMED 271299001 | 271879005 existiert nicht; Konvention von mCODE wie `recistResponse` |
| irAE | SNOMED 1217138004 | SNOMED 62014003 und Beispiele 1345085000, 1406968007 | 1217138004 existiert nicht; kein Sammelbegriff in SNOMED CT |
| ACP | SNOMED 713600000 | SNOMED 713603004 | wie `advanceCarePlanning` |
| EGFR | LOINC 21678-9 | LOINC 21665-5 | ungültige Prüfziffer; wie `molecularResistanceFinding` |
| KRAS | LOINC 81238-6 | LOINC 21702-6 | ungültige Prüfziffer; Bericht 2026-10-13 |
| ctDNA | LOINC 84141-0 | LOINC 107453-3 | ungültige Prüfziffer; wie `molecularRetestingCtdna` |
| CT | LOINC 30688-4 | LOINC 24627-2, SNOMED 169069000 | ungültige Prüfziffer; wie `ctThoraxScan` |
| Barthel-Index | LOINC 65488-5 | LOINC 96761-2, SNOMED 725594005 | ungültige Prüfziffer; wie `functionalStatus` |
| DLCO / TLCO | LOINC 17129-7, SNOMED 252464004 | LOINC 98130-8, SNOMED 36421003 | ungültige Prüfziffer bzw. nicht existent; wie `dlcoPercentPredicted` |

Prüfung: Alle neuen Codes sind am MII TermServ (SNOMED CT International 20260701, LOINC 2.83) und an tx.fhir.de aktiv, mit gleichem Anzeigetext; die Suche nach Alternativen (irAE, HADS, EORTC, PD) lief zusätzlich an tx.fhir.org. Danach alle 12 LOINC- und 22 SNOMED-Codes des Glossars an beiden Servern geprüft: keine weiteren Fehler. Zusätzlich die LOINC-Namen bei 24590-2 (MRT) und 20150-9 (FEV1) ergänzt; damit tragen alle LOINC-Codes im Glossar ihren Namen. LOINC-Codes stehen mit LOINC-Namen, SNOMED-Codes mit dem englischen Preferred Term der International Edition.

### 22.8 Nachtrag: unabhängige Nachprüfung, Zenodo und Umsetzung (2026-12-20)

Auftrag der Maintainer:in (Chat, 2026-12-20): „Nochmals prüfen, ob alle Lizenzthemen geprüft wurden und korrekt im Repo kenntlich gemacht wurden und umgesetzt sind. Prüfen, wie eine Veröffentlichung bei Zenodo ohne Lizenzverletzung möglich ist.“ Zwei KI-Sub-Agenten, nur lesend: eine unabhängige Nachprüfung des ganzen Baums (ohne die Befunde der ersten Prüfung als Vorgabe) und eine Recherche zu Zenodo. Die tragenden Befunde hat die Hauptsitzung nachgeprüft; einer traf nicht zu (89283-6 in `dyspneaIntensityNrs` steht nur im Versionsverlauf als entfernter Code). Freigabe per Rückfrage: alle vier Lücken schließen, `.zenodo.json` mit Checkliste, `templates/` und `schemas/` unter CC BY 4.0.

| Element-ID / Ort | Änderungstyp | Quelle | Begründung |
| --- | --- | --- | --- |
| `mihub.lung.followup.ecogPerformanceStatus.v0.1`, `mihub.lung.surveillance.ecogPerformanceStatusSurveillance.v0.1` | Antworttexte zu LOINC-Antwortcodes LA9622-7 bis LA9626-8 und zur Antwortliste LL529-9 ergänzt (Hinweis- und Mapping-Texte), Vermerk im Versionsverlauf; keine Versionsänderung (Anzeigetext, nicht brechend) | tx.fhir.de und tx.fhir.org, `$lookup` | LOINC-Lizenz: Code nur mit LOINC-Namen |
| `docs/reviews/`, `docs/screening/` | Antworttexte bei 60 LOINC-Antwortcodes bzw. Antwortlisten (LA/LL) ergänzt; die fünf nicht existierenden Codes LA9622-2 bis LA9626-3 bleiben als dokumentierte Fehlcodes ohne Namen | tx.fhir.de | wie oben |
| `smokingStatus`, `functionalStatus`, `treatmentStatus`, `recistResponse` | zunächst nicht geändert (nicht freigegeben); umgesetzt nach Freigabe, siehe §22.9 | — | datenelementweise Freigabe |
| `scripts/build-catalog.py`, `catalog/README.md` (neu, erzeugt), Markdown-Sichten | LOINC-Pflichtvermerk in den Köpfen aller Markdown-Sichten; neuer Begleittext `catalog/README.md` mit Lizenz, Drittinhalten, LOINC- und SNOMED-Pflichtvermerk, gilt auch für die CSV-Dateien | LOINC-Lizenz, NOTICE.md | CSV-Dateien tragen keinen Kopf |
| `NOTICE.md` §2 | Zitatquellen der Screening-Entwürfe und des DKG-Erhebungsbogens aufgenommen; NHS England mit Vermerk nach Open Government Licence v3.0 (Nutzungsbedingungen von NHS England gelesen 2026-12-20); Gesetze und Verordnungen als amtliche Werke (§ 5 Abs. 1 UrhG) | Nachprüfung, Befund 3 und 5 | Kennzeichnung fehlte |
| `docs/screening/RadLex-License-2.1.pdf` (neu), `docs/screening/README.md`, `docs/screening/dossier.md`, `NOTICE.md` RadLex | Kopie der RadLex License 2.1 (geladen von rsna.org, 7 Seiten; Fassung vom 2025-01-06) beigelegt; Abschnitt „Lizenz und Drittinhalte“ mit LOINC-, RadLex- und OGL-Vermerk; Lizenzzeile im Dossier | RadLex License 2.1, Abschnitt 3(a) | Kopie der Lizenz an Empfänger |
| `README.md` | `schemas/` und `templates/` unter CC BY 4.0 (Entscheidung der Maintainer:in); RadLex-PDF als Ausnahme; `catalog/README.md` in der Liste der Sichten | Maintainer:in | Widerspruch README – Mappe behoben |
| `.zenodo.json` (neu), `CITATION.cff` (Kommentar), `docs/releases/v0.2.0-rc.1.md` Nr. 4–8 | Zenodo-Metadaten mit allen sechs Autor:innen wie `CITATION.cff`, Lizenz `cc-by-4.0` für eigene Inhalte, Beschreibung mit Ausnahme für Drittinhalte, LOINC-, SNOMED-GPS-, BfArM- und RadLex-Vermerk; Release-Checkliste: Test im Zenodo-Sandbox, weitere Rechte in der Weboberfläche, Beschreibungen von rc.1/rc.2 ergänzen und deren Dateien sperren, Restrisiko entscheiden | Zenodo-Hilfe und Entwicklerdoku (`.zenodo.json` hat Vorrang vor `CITATION.cff`; Lizenzfeld ein Wert; Metadaten änderbar, Dateien nicht), CC-FAQ zu Sammlungen, gelesen 2026-12-20 durch den Sub-Agenten | Zenodo übernahm bisher „CC BY 4.0“ für das ganze Archiv |
| `AGENTS.md`, `docs/howto-add-element.md`, `skills/data-element-validator/SKILL.md` | `catalog/README.md` in den Listen der erzeugten Dateien | — | Doku-Konsistenz |
| `CONTRIBUTING.md` | Regeln zu Commit-Trailer und Drittinhalten; Ausnahme der Drittinhalte bei der Beitragslizenz | Entscheidung §23, NOTICE.md | Doku-Konsistenz |

Nachprüfung, in Ordnung befunden (Auszug): keine MedDRA-Codes im heutigen Baum; alle LOINC-Anzeigetexte im Katalog gleich dem Long Common Name; die 15 LOINC-Codes mit Hinweis Dritter stimmen mit `NOTICE.md` überein; 175 SNOMED-CT-Codes ohne deutsche Bezeichnungen; ICD-10-GM- und OPS-Texte wortgleich mit tx.fhir.de; keine Itemtexte von Fragebögen; keine Bilder, Schriften oder fremden Skripte.

Offen (nur Maintainer:in, Justiziariat oder Rechteinhaber):

1. Umfang der Leitlinienzitate (Stand 2026-12-21: aus der Quellen-Extraktion entfernt, siehe §24; offen für `elements/`, Berichte und `docs/screening/`): 1 306 Zitate mit zusammen rund 77 800 Zeichen aus der S3-LL Lungenkarzinom, deren Rechtevermerk jede Vervielfältigung an die Zustimmung der OL-Redaktion bindet. Ob § 51 UrhG das trägt, juristisch prüfen oder die Erlaubnis einholen; hilfsweise kürzen.
2. ICD-O-3 und ICF bei weltweitem Abruf (BfArM), ATC (WIdO), KDL (DVMD), SNOMED International zum öffentlichen Archiv: Anfragen wie §22.5 Nr. 2.
3. ~~LOINC-Antwortcodes ohne Antworttext in `smokingStatus`, `functionalStatus`, `treatmentStatus` und `recistResponse`~~ erledigt 2026-12-20, siehe §22.9.
4. Bedingungen der Herausgeber in NOTICE §2, die als „nicht geprüft“ markiert sind (u. a. ACR, Thieme, KBV, DKG, Fachartikel).
5. Einwilligung der Beitragenden der Erhebungen in CC BY 4.0 dokumentieren.
6. Zenodo: Test im Sandbox, Rechte in der Weboberfläche, Bearbeitung und Sperre von rc.1/rc.2 (Release-Checkliste Nr. 4–8).

Prüfungen: `validate.py` 112/112 OK; `build-catalog.py --check`: alle 8 Sichten aktuell; `.zenodo.json` gültiges JSON, Autorenliste gleich `CITATION.cff`.

## 23 AI-Usage-Curator-Lauf (2026-12-20)

**Auslöser:** offene Nachträge §17.9 Nr. 6, §19.6 Nr. 7, §22.5 Nr. 8. Trigger: neues Modell (Fable 5.2), neue Werkzeuge (tx.fhir.de, tx.fhir.org, integrierter Browser, allgemeine Sub-Agenten), neue Artefakte (Quellen-Extraktion, Lizenzprüfung, `NOTICE.md`, `.zenodo.json`), EU-Guidance zu Art. 50. Der `ai-usage-curator` lief als Sub-Agent (Sonnet 5.5) nur mit Vorschlägen; die Hauptsitzung (Opus 5.5) hat die Angaben nachgeprüft (Commit-Trailer per `git log`, Modell der Quellen-Extraktion in den Berichten, Wortlaut von Art. 50 Abs. 2 und 4) und nach Freigabe umgesetzt.
**Freigabe der Maintainer:in (Rückfrage, 2026-12-20):** alle Vorschläge, Trailer `Co-Authored-By: Claude …` als Standard.
**Geänderte Dateien:** `AI_USAGE.md` (§1, §2, §3, §4, §5.1, §6, §7, §8, §9, §10, §11), `CONTRIBUTING.md`, `docs/audit-log.md` (§17.9, §19.6, §20, §22.5).
**Nicht übernommen:** die Zeile zum Digital Omnibus on AI (nur Sekundärquellen, Amtsblatt nicht gelesen).
**Cross-Konsistenz-Befund:** README-Badge, PR-Template und `AGENTS.md` konsistent. Abweichung beim Commit-Trailer (Doku `Assisted-by:`, Praxis überwiegend `Co-Authored-By: Claude …`; in den letzten 60 Commits 46 zu 15) durch die Entscheidung behoben. Berichtigt: Die Ausnahme bei menschlicher Prüfung und redaktioneller Verantwortung steht in Art. 50 Abs. 4 Unterabs. 2, nicht in Abs. 2 (Wortlaut gelesen 2026-12-20 auf artificialintelligenceact.eu). §20 nannte für die Quellen-Extraktion nur Opus 5.5; die Berichte nennen Fable 5.2 für die Teile 01–06.
**Web-Befunde:** Code of Practice final seit 2026-06-10; Guidelines-Seite der Kommission zuletzt aktualisiert 2026-12-01; COPE ohne neue Fassung; ICMJE Januar 2026 mit Abschnitt zu KI.

### 22.9 Nachtrag: Antworttexte in vier weiteren Elementen (2026-12-20)

Freigabe der Maintainer:in (Chat, 2026-12-20, Antwort „Ja“ auf die Frage, die Antworttexte auch in den vier übrigen Elementen zu ergänzen). Gleiches Verfahren wie §22.8; Namen von tx.fhir.de. Je Element ein Vermerk im letzten Eintrag von `provenance.history`; keine Versionsänderung (Anzeigetext, nicht brechend).

| Element-ID | Ergänzt bei | Feld |
| --- | --- | --- |
| `mihub.lung.followup.smokingStatus.v0.2` | LA18976-3, LA18977-1, LA18978-9, LA18979-7, LA18980-5, LA18981-3, LA18982-1 | Mapping-Hinweis |
| `mihub.lung.palliative.functionalStatus.v0.1` | LL529-9 | Mapping-Hinweis |
| `mihub.lung.primarycare.treatmentStatus.v0.1` | LL916-8 | `value_set.notes` |
| `mihub.lung.surveillance.recistResponse.v0.2` | LL4721-8 (die Antwortcodes LA28366-5 u. a. trugen ihre Texte schon) | offener Punkt |

Danach tragen alle LOINC-Antwortcodes und -listen in `elements/` ihren Antworttext. Prüfungen: `validate.py` 112/112 OK; `build-catalog.py --check`: alle 8 Sichten aktuell.

## 24 Dritte Gesamtprüfung der Lizenzen (2026-12-21)

**Auftrag der Maintainer:in (Chat, 2026-12-21):** „Prüfe nochmals das komplette Repo nach Lizenzproblemen.“ Unabhängige, nur lesende Prüfung aller 545 eingecheckten Dateien durch einen allgemeinen Sub-Agenten (Claude Code, Opus 5.5). Er hat alle LOINC- und SNOMED-artigen Codes per `$lookup` an tx.fhir.org geprüft, die deutschen Klassifikationen an tx.fhir.de, dazu die Primärquellen Contributor-Covenant-Repository, NCI-EVS-Nutzungsbedingungen und RadLex-Lizenz. Die Befunde habe ich gegengeprüft. Freigabe der Maintainer:in per Rückfrage am 2026-12-21: alle vorgeschlagenen Korrekturen, `skills/` unter CC BY 4.0.

### 24.1 Änderungen

| Element-ID / Ort | Änderungstyp | Quelle | Begründung |
| --- | --- | --- | --- |
| `docs/reviews/2026-12-03-quellen-extraktion/` (JSON, 184 Entwürfe, Berichte) | 2 072 Zitate aus den JSON-Dateien und Entwürfen und 718 Zitatstellen aus den Berichten entfernt; Fundstellen bleiben; Hinweis in der README des Ordners | S3-LL Lungenkarzinom Kap. 1.5/1.7; Onkopedia-Nutzungsbedingungen | Sammlung von rund 13 000 Wörtern Leitlinientext ohne eigenen Zitatzweck; wörtlich bleiben nur Gesetze und Verordnungen (§ 5 UrhG) und die eigenen Erhebungen |
| `mihub.lung.followup.curativeTreatmentModality.v0.1` | Zitat einer Zeile aus Onkopedia Tab. 12 auf den Satz aus dem Text gekürzt, Tabellenzeilen als Fundstelle (`section`); Vermerk im Versionsverlauf; keine Versionsänderung | Onkopedia NSCLC, Stand April 2025, Kap. 8.1 | Onkopedia erlaubt Kopien nur zum privaten Gebrauch |
| `mihub.lung.followup.physicalExaminationFinding.v0.1` | offener Punkt: 282332003 mit der SNOMED-Vorzugsbezeichnung statt der eigenen deutschen Umschreibung; Vermerk im Versionsverlauf | tx.fhir.org (SNOMED CT INT) | GPS deckt nur unveränderte englische Bezeichnungen |
| `NOTICE.md` | Stand; `skills/`, Schema, Vorlagen bei den eigenen Inhalten; SNOMED-Codes in `scripts/_elicitation.py`; `docs/audit-log.md` und `scripts/_elicitation.py` unter „Betroffen“; LOINC-Geltungsbereich; Edition des Glossar-Codes 1406968007; HL7-THO-Vermerk (CC0) und MII-Consent-Codes; Ergebnis des Vergleichs RadLex/NCIt/DICOM; Zitat-Absatz (Extraktion, Prüfprotokoll); Gesetzeszeile (SGB VII, BKRG, BGB, SächsKRegG); Code of Conduct (Hippocratic License 3.0 im Upstream-Repository) | tx.fhir.org; FHIR-Paket MII Consent 2026.0.0; github.com/EthicalSource/contributor_covenant | Befunde 3, 4, 5, 6, 10, 12, 14, 15, 17 |
| `README.md` | SNOMED-Vermerk wortgleich mit NOTICE; INA und CraNE: nur verlinkt, Lizenzangaben laut den Seiten; `skills/` CC BY 4.0; Zitate auch in `docs/screening/`, Extraktion nur Fundstellen; Edition 1406968007 | ina.gematik.de, crane4health.eu (gelesen 2026-12-21) | Befunde 8, 9, 13 |
| `CODE_OF_CONDUCT.md` | Hinweis korrigiert: Datei nicht unter CC BY 4.0, Lizenzlage der Vorlage offen | wie oben | Befund 5 |
| `scripts/build-catalog.py`, `catalog/data-dictionary.md`, `catalog/statistics.md`, `catalog/README.md`, `docs/phases-overview.md` | SNOMED-GPS-Vermerk als Konstante `SNOMED_GPS_NOTE` in allen Markdown-Sichten | SNOMED GPS | Befund 13 |
| `scripts/build-elicitation-workbook.py`, `templates/datenelement-erhebung.xlsx`, `docs/screening/datenelement-erhebung-screening.xlsx` | Blatt „Anleitung“: SNOMED-GPS-Vermerk; Screening-Mappe zusätzlich RadLex-Vermerk mit Hinweis, beim Versand die Lizenz beizulegen | SNOMED GPS; RadLex License 2.1 §3(a) | Befund 7 |
| `GLOSSARY.md` | Drittinhalte-, LOINC- und SNOMED-GPS-Vermerk im Kopf | LOINC-Lizenz; SNOMED GPS | Befund 13 |
| `.github/ISSUE_TEMPLATE/change-data-element.yml`, `.github/PULL_REQUEST_TEMPLATE.md` | Bestätigung der Lizenz eingehender Beiträge | CC BY 4.0 | Befund 16 |
| `docs/screening/pruefprotokoll.json`, `docs/screening/entwuerfe/noduleMalignancyProbability.yaml` | LOINC-Namen bzw. Part-Namen zu 42349-1 „Reason for referral (narrative)“, 44697-1 „Lesion size.maximum dimension in Skin“, 63924-5 „What was the longest length of time you stopped smoking because you were trying to quit [PLCO]“, 64004-5 „Tobacco product [PhenX]“, LP248771-0 „Clinical terms not yet categorized“, LP405112-6 „Chest | Computed tomography | Radiology“, LP416790-6 „Consent | {Setting} | Document ontology“, LP416850-8 „Note | {Setting} | Document ontology“, 101444-8 „Solitary lung nod malignancy risk [Scale] Qualitative by Calculated.Nodify XL2“; SNOMED 1217294009 mit Vorzugsbezeichnung | tx.fhir.org (LOINC 2.83, SNOMED CT INT) | Befunde 10, 11 |
| `docs/reviews/2026-12-03-quellen-extraktion/09-entwuerfe/n6.md`, `ng2.md` | SNOMED-Bezeichnungen 1148692008, 183948000, 171001002 durch die Vorzugsbezeichnung ersetzt | tx.fhir.org | Befund 11 |

### 24.2 Geprüft, ohne Änderung

- RadLex RID50142: Der Name „incidental imaging finding“ ist richtig. Der RadLex Term Browser zeigt ihn in Version 4.4, mit dem Vermerk, dass der Name seit Version 4.0 so lautet; tx.fhir.org führt mit RadLex 4.1.0 noch den alten Namen. Die übrigen 12 RIDs, 2 NCIt- und 23 DICOM-Codes stimmen mit den Servern.
- `docs/reviews/2026-10-13-terminologie-verifikation.md`, Spalte „Display alt“: alte, eigene Anzeigetexte als Protokoll der Korrektur; bleiben stehen. `ng3.md` nennt FSNs (vom GPS gedeckt).
- 89283-6 in `dyspneaIntensityNrs` steht nur im Verlauf eines entfernten Fehlcodes (wie §22.8).
- `CITATION.cff`, `.zenodo.json`, `LICENSE`, `LICENSE-APACHE-2.0.txt`, SPDX-Kopfzeilen (11/11), `license: CC-BY-4.0` in allen YAML: in Ordnung.

### 24.3 LOINC-Namen der in diesem Protokoll genannten Codes

Das Protokoll nennt diese Codes ohne Namen im Text; die Long Common Names (bei LL/LP-Codes der Listen- bzw. Part-Name) stehen hier (LOINC 2.83, tx.fhir.org).

| LOINC | Name |
| --- | --- |
| 101807-6 | Malnutrition risk screen results indicator |
| 107453-3 | Circulating tumor DNA [Interpretation] Narrative |
| 21665-5 | EGFR gene mutations found [Identifier] in Blood or Tissue by Targeted gene mutation analysis Nominal |
| 21702-6 | KRAS gene mutations found [Identifier] in Blood or Tissue by Targeted gene mutation analysis Nominal |
| 24590-2 | MR Brain |
| 24627-2 | CT Chest |
| 45670-7 | Emphysema or COPD [Minimum Data Set] |
| 52495-9 | Confusion Assessment Method (CAM) |
| 55757-9 | Patient Health Questionnaire 2 item (PHQ-2) [Reported] |
| 55758-7 | Patient Health Questionnaire 2 item (PHQ-2) total score [Reported] |
| 70274-6 | Generalized anxiety disorder 7 item (GAD-7) total score [Reported.PHQ] |
| 70726-5 | Functional Assessment of Chronic Illness Therapy-Fatigue Questionnaire - version 4 (FACIT-F) |
| 8341-0 | Dry body weight Measured |
| 89200-0 | Phenotypic lab test method used to determine resistance [Identifier] in Isolate |
| 89204-2 | Patient Health Questionnaire-9: Modified for Teens total score [Reported.PHQ.Teen] |
| 89283-6 | CT Neck+Chest+Abdomen+Pelvis W contrast IV |
| 96761-2 | Total score Barthel Index |
| 98130-8 | Diffusion capacity.carbon monoxide/Predicted |
| LA18976-3 | Current every day smoker |
| LA18977-1 | Current some day smoker |
| LA18978-9 | Never smoker |
| LA18979-7 | Smoker, current status unknown |
| LA18980-5 | Unknown if ever smoked |
| LA18981-3 | Heavy tobacco smoker |
| LA18982-1 | Light tobacco smoker |
| LA9622-7 | Fully active, able to carry on all pre-disease performance without restriction |
| LA9626-8 | Completely disabled. Cannot carry on any selfcare. Totally confined to bed or chair |
| LL4721-8 | Complete&#124;Partial&#124;Stable&#124;Progressive&#124;Not assessed |
| LL529-9 | ECOG_Performance status |
| LL916-8 | NAACCR_1285 |

### 24.4 Offen

1. Wie Tabelle 12 aus Onkopedia NSCLC in `docs/reviews/2026-10-13-leitlinien-abgleich/onkopedia-nsclc-2025-04.md` („wörtlich rekonstruiert“) und das Tabellenzitat in `ctThoraxScan` behandelt werden sollen (Rückfrage an die Maintainer:in).
2. Zitate in `elements/`, den übrigen Berichten und `docs/screening/` weiter wie §22.8 Nr. 1.
3. Lizenz der Contributor-Covenant-2.1-Vorlage (Hippocratic License 3.0?) und Bedingungen von INA und CraNE.
4. MII-Consent-Codes: im Paket keine Lizenz angegeben, bei der MII nachfragen.
5. Personenbezug: erledigt 2026-12-21 (§25.1).

Prüfungen: siehe Commit.

## 25 Personenbezug und Zitate entfernt, Zitat-Regel (2026-12-21)

**Auftrag (2026-12-21, Maintainer:in):** E-Mail-Adressen und personenbezogene Daten außer denen
der Maintainer:in und der Autor:innen entfernen; Zitate immer und überall durch Fundstellen oder
eigenen Text ersetzen; Regel für Zitate in die Beitragsregeln aufnehmen; prüfen, wie mit
Katalogeinträgen umzugehen ist, deren Lizenz die Veröffentlichung einschränkt, und Optionen
vorlegen. Die Anweisung „immer und überall“ gilt als Zustimmung für alle betroffenen Elemente.
KI-gestützt (Claude Opus 5.5), Branch `docs/terminology-license-compliance`, PR #35.

### 25.1 Personenbezug

| Was | Wo | Änderung |
| --- | --- | --- |
| Dritt-E-Mail-Adressen (WIdO, BfArM-Klassifikationen, SNOMED International) | `docs/audit-log.md`, `docs/reviews/2026-12-20-lizenzpruefung.md` | durch „Kontakt laut Impressum“ bzw. „Kontaktweg laut Website“ ersetzt |
| Initialen einer Erhebungsteilnehmerin (Kontaktvermerk, 34-mal) | `elements/primary-care/` u. a., `docs/audit-log.md` | entfernt |
| Dateinamen mit Initialen (Erhebungsmappe und Word-Dokument der Nachsorge-WG) | Elemente (Herkunft), `docs/audit-log.md`, `docs/reviews/2026-10-13-erhebungen.md`, `catalog/` | „Erhebungsmappe der Nachsorge-WG“ bzw. „kommentiertes Word-Dokument der Nachsorge-WG“ |

Geblieben: die Team-Adresse `digital-health@tu-dresden.de`, die Adresse der Maintainer:in, die
Autor:innen nach `CITATION.cff`, `noreply@anthropic.com` im Commit-Trailer, der Platzhalter
`vorname.nachname@…` und bibliografische Autorennamen veröffentlichter Quellen. Keine weiteren
Namen, Telefonnummern oder Adressen Dritter gefunden (Suche über alle Text-, JSON-, YAML- und
Excel-Dateien). Die Git-Historie enthält die alten Angaben weiter; sie wird nicht umgeschrieben.

### 25.2 Zitate durch Fundstellen ersetzt

| Bereich | Änderung |
| --- | --- |
| `elements/` (112), Entwürfe, `docs/screening/pruefprotokoll.json`, `quellen.json`, Extraktions-JSON | Feld `quote` bei allen Quellen außer `Expert:innen-Erhebung MiHUB` entfernt: 982 Zitate in 192 Dateien. Fundstelle (`source`, `version`, `section`, `url`, `accessed`, `locator`) unverändert |
| Text der Elemente (Definitionen, Hinweise, Offene Punkte) | wörtliche Wendungen aus Leitlinien in rund 35 Elementen in eigene Worte gefasst, ohne inhaltliche Änderung |
| `provenance.history` aller 112 Elemente | Vermerk ergänzt („wörtliche Zitate aus fremden Quellen durch die Fundstelle ersetzt, Kontaktangaben ohne Initialen“, Verweis §25); keine Versionsänderung |
| Berichte unter `docs/reviews/`, `docs/screening/dossier.md` | 508 Zitate in 51 Dateien durch „[Zitat entfernt, siehe Fundstelle]“ ersetzt (Abgleich mit den 1.129 bekannten Zitaten des Katalogs, dazu die Leitlinien-Abgleiche, Lizenztexte und Extraktionsberichte) |
| Onkopedia NSCLC Tab. 12 und SCLC Tab. 9 | als „eigene Darstellung der Termine“ gekennzeichnet; Legenden, Fußnoten und Einleitungstexte nicht mehr wörtlich |

Geblieben, weil sie Teil der Fundstelle oder lizenzrechtlich vorgeschrieben sind: Titel,
Überschriften, Namen von Feldern, Skalen und Instrumenten, LOINC-Namen und andere amtliche
Anzeigetexte, Pflichtvermerke der Rechteinhaber, der Wortlaut der eigenen Erhebungen.

### 25.3 Regel und Prüfung

- `CONTRIBUTING.md`: neuer Abschnitt „Zitate und Fundstellen“; Hinweis zu Namen, Initialen und
  E-Mail-Adressen Dritter.
- `schemas/data-element.schema.json`: `quote` nur bei `source: Expert:innen-Erhebung MiHUB`
  (if/then-Regel; `validate.py` meldet einen Verstoß als Fehler, getestet); Beschreibung von
  `accessed` angepasst.
- `schemas/TEMPLATE.element.yaml`, Issue-Formulare, PR-Vorlage: Regel ergänzt.
- `scripts/verify-quotes.py`: meldet Zitate aus fremden Quellen als UNZULAESSIG; `--history` für
  ältere Fassungen.
- `NOTICE.md` §2, `README.md` (Drittinhalte, Dateiliste), `DISCLAIMER.md` (EN/DE), `AI_USAGE.md`:
  auf den neuen Stand gebracht.

### 25.4 Einträge mit eingeschränkter Lizenz

Optionen A–F mit Empfehlung in `docs/reviews/2026-12-20-lizenzpruefung.md` §9.7. Nicht umgesetzt;
Entscheidung der Maintainer:in offen.

Prüfungen: `validate.py` 112/112 OK, `build-catalog.py --check` 8/8 aktuell,
`validate-agent-skills.py` OK, `check-duplicates.py` ohne Befund, alle geänderten JSON/YAML lesbar,
`verify-quotes.py` ohne UNZULAESSIG.

## 26 Lizenz-Optionen umgesetzt, Skill `license-privacy-check` (2026-12-21)

**Auftrag (2026-12-21, Maintainer:in):** „Empfehlungen umsetzen“ (Lizenzprüfung §9.7: C, B für
ATC, F für ICD-O-3, ICF und KDL) und einen Skill zur Prüfung von Lizenzbedingungen und
personenbezogenen Daten anlegen. Die Freigabe gilt für alle betroffenen Elemente.
KI-gestützt (Claude Opus 5.5), PR #35.

### 26.1 ATC auf die Namen des WHO-Zentrums (Option B)

| Bereich | Änderung |
| --- | --- |
| `elements/palliative/opioidDailyOmme.yaml`, `elements/surveillance/systemicTherapyRegimen.yaml` | 11 ATC-Anzeigetexte von der deutschen amtlichen Fassung (WIdO) auf die englischen Namen des WHO Collaborating Centre (ATC/DDD Index, abgerufen 2026-12-21); Vermerk in `provenance.history`; keine Versionsänderung, keine Bedeutungsänderung |
| 8 Entwürfe unter `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/` | dieselbe Umstellung, zusammen 39 verschiedene Codes (61 Codings) |
| Entwurfsberichte (`09-entwuerfe/*.md`), `docs/reviews/2026-10-13-terminologie-verifikation.md`, `docs/phases-overview.md` (erzeugt) | deutsche ATC-Namen hinter Codes ersetzt (20 Zeilen) |
| `NOTICE.md` (ATC), `README.md` (Tabelle, In Klärung), `DISCLAIMER.md` | Rechteinhaber, Quellenangabe und Bedingungen des WHO-Zentrums; ATC aus den offenen Punkten genommen |

Hinweis: A04AD12 heißt beim WHO-Zentrum nur „aprepitant“; die deutsche Fassung führte
Fosaprepitant im Namen mit. Gruppennamen stehen in der Schreibweise des Index (z. B. N02A OPIOIDS).

### 26.2 Anfragen (Option C) und Risikoabwägung (Option F)

- Entwürfe an AOK-Bundesverband/WIdO (ATC), BfArM (ICD-O-3, ICF) und DVMD (KDL) in
  `docs/reviews/2026-12-21-anfragen-rechteinhaber.md`, ohne Kontaktadressen Dritter; Versand durch
  die Maintainer:in, Status-Tabelle dort.
- ICD-O-3, ICF und KDL bleiben; Risikoabwägung in `NOTICE.md` je System und in der
  Lizenzprüfung §9.7 vermerkt.

### 26.3 Skill und Prüfskript

| Datei | Inhalt |
| --- | --- |
| `skills/license-privacy-check/SKILL.md` (+ Symlinks `.claude/skills/`, `.codex/skills/`, `.claude/agents/`) | Ablauf: automatische Prüfung, Terminologien je System, Zitate, personenbezogene Daten, Aktualität der Bedingungen, Veröffentlichung; read-only-Default |
| `scripts/check-license-privacy.py` | FEHLER: fremde E-Mail-Adressen, `quote` bei fremden Quellen, MedDRA, fehlende Pflichtvermerke; WARNUNG: Telefonnummern, Initialen, lange Zitate in Markdown, deutsche SNOMED- und ATC-Namen; prüft auch Excel-Zellen |
| `.github/license-privacy-baseline.json` | 112 von Hand geprüfte Warnungen (Formular- und Gesetzestitel, eigene Sätze, LOINC-Antworttexte); nur Warnungen, keine Fehler |
| `.github/workflows/license-privacy.yml` | CI-Lauf bei Push auf `main`/`dev` und bei jedem PR |
| `AGENTS.md`, `CLAUDE.md`, `README.md`, `CONTRIBUTING.md`, `AI_USAGE.md`, `skills/README.md`, `skills/SKILLS_SETUP.md`, `.github/copilot-instructions.md` | Skill und Skript eingetragen |

Beim ersten Lauf fand das Skript zwei Stellen in §25.1 dieses Logs, die die entfernten Initialen
selbst nannten; sie sind neutral umschrieben. Fehlalarme („_bf“ in BMG-Adressen = barrierefrei,
oBDS-Feld „Kontakt PS“) sind im Skript ausgenommen.

Prüfungen: `validate.py` 112/112 OK, `build-catalog.py --check` 8/8 aktuell,
`validate-agent-skills.py` OK (5 Skills, 5 Agenten), `check-duplicates.py` ohne Befund,
`check-license-privacy.py` ohne Fehler und ohne neue Warnungen.

## 27 Merge von `dev` (Tiefenprüfung, PR #36) in den Lizenz-Branch (2026-12-21)

**Anlass:** PR #36 (Tiefenprüfung, §21) ist in `dev` gemergt; PR #35 hatte danach Konflikte. Auf Bitte der Sitzung, die die offenen PRs im Auftrag der Maintainer:in mergt: `origin/dev` (`10c71b7`) in `docs/terminology-license-compliance` gemergt, beide Änderungsstränge erhalten.

| Änderungstyp | Ort | Begründung |
| --- | --- | --- |
| Abschnitte umnummeriert | Lizenz-Abschnitte §21–§25 dieses Logs jetzt §22–§26, Verweise darauf in allen Dateien angepasst (eigener Commit vor dem Merge) | §21 ist in `dev` die Tiefenprüfung |
| Elemente dreiwegig zusammengeführt | 103 YAML-Dateien (100 Elemente, 3 Entwürfe); Basis `dbe4172` | Feldweise: Änderungen der Tiefenprüfung übernommen, eigene Änderungen (Zitate entfernt, LOINC-Namen, Versionsvermerke, Initialen entfernt) erhalten; `provenance.history` und `provenance.verification` mit den Einträgen beider Seiten |
| Zitate entfernt | 10 Quellenangaben in 9 Elementen (`curativeTreatmentModality`, `laboratoryResultsReport`, `tumorBoardDecision`, `laboratoryPanelSurveillance`, `molecularResistanceFinding`, `molecularRetestingCtdna`, `surveillanceVisit`, `systemicTherapyRegimen`, `therapyLineNumber`) | von der Tiefenprüfung neu gefasste Quellenangaben trugen wörtliche Zitate; Zitat-Regel (§25), Fundstelle bleibt |
| LOINC-Namen ergänzt | 34 Stellen in 15 Elementen (Texte der Tiefenprüfung, auch in `provenance.history`), `GLOSSARY.md` (10 Einträge), `docs/methodology.md` | LOINC-Lizenz: Code nur mit LOINC-Namen; Namen aus der Abfrage an tx.fhir.de (LOINC 2.83) |
| Doku zusammengeführt | `README.md`, `AI_USAGE.md`, `GLOSSARY.md`, `docs/methodology.md`, `docs/releases/v0.2.0-rc.1.md`, `schemas/data-element.schema.json` | Texte der Tiefenprüfung übernommen; Lizenzhinweise (MedDRA, Fundstellen statt Kurzzitat) erhalten; Zähler neu |
| Neu erzeugt | `catalog/`, `docs/phases-overview.md`, `derived/`, `templates/datenelement-erhebung.xlsx` | generierte Dateien nicht von Hand gemergt |

**Prüfungen:** `validate.py` 112/112 OK; `build-catalog.py --check` 8/8 aktuell; `build-fhir-logical-models.py` OK; `validate-agent-skills.py` OK; `check-license-privacy.py` ohne Fehler (BEKANNT=153). Terminologie: 440 Codings (443 der Tiefenprüfung abzüglich der 3 entfernten MedDRA-Codings); MII TermServ OK=410, lokal 30; tx.fhir.de OK=397, ICD-O-3 9 nicht gefunden (Server unvollständig), ICF 4 nicht prüfbar.

**Offen:** keine neuen Punkte; die Befunde des Laufs von `license-privacy-check` vom selben Tag (`.zenodo.json`, LOINC-Namen im Audit-Log §24.1 und in `dyspneaIntensityNrs`, ECOG-Vermerk in `NOTICE.md`, ältere Releases) warten auf die Entscheidung der Maintainer:in.

## 28 Befunde des Laufs von `license-privacy-check` behoben (2026-12-21)

Lauf des Skills über das ganze Repository am 2026-12-21 (nur lesend); Freigabe der Maintainer:in für die Befunde 1–3 im Chat („Ja“). Befund 4 (Zenodo-Einträge und GitHub-Releases von `v0.1.0-rc.1`/`-rc.2` ohne Hinweis auf Drittinhalte und LOINC-Vermerk) bleibt bei der Maintainer:in, siehe §22.5 Nr. 6.

| Änderungstyp | Ort | Quelle | Begründung |
| --- | --- | --- | --- |
| Beschreibung berichtigt | `.zenodo.json` (`description`, Absatz Licences) | Zitat-Regel (§25) | nannte noch wörtliche Zitate aus Leitlinien als Drittinhalt; der Katalog enthält keine mehr |
| LOINC-Namen ergänzt | dieses Log §24.1 (9 Codes), `dyspneaIntensityNrs` (`provenance.history`, 89283-6) | tx.fhir.de, LOINC 2.83 | LOINC-Lizenz: Code nur mit LOINC-Namen; Text ohne Bedeutungsänderung, keine Versionsänderung |
| Abschnitt ergänzt | `NOTICE.md` §3: Ausnahme LOINC-Namen und -Antworttexte mit Fragen- bzw. Stufenwortlaut (PROMIS 75261-8, ECOG LA9622-7 bis LA9626-8); Angaben zur ECOG Performance Status Scale (Name, Originalquelle Oken et al. 1982, PMID 7165009, Urhebervermerk) | ECOG-ACRIN, ECOG Performance Status (gelesen 2026-12-21) | der Satz „keine Fragebogentexte“ traf nicht ganz zu; ECOG-ACRIN erbittet die Angaben bei gedruckten Materialien |

**Prüfungen:** `validate.py` 112/112 OK; `build-catalog.py --check` 8/8 aktuell; `validate-agent-skills.py` OK; `check-license-privacy.py` ohne Fehler.

## 29 Risiko-Issues, Abgleich SNOMED CT, Prüfung weiterer Bedingungen (2026-12-21)

Auftrag der Maintainer:in (Chat, 2026-12-21) zu den offenen Punkten der Lizenzprüfung: Anleitung zum Zurückziehen der älteren Releases (nur im Chat, keine Änderung), Abgleich der SNOMED-CT-Bezeichnungen, neue Issue-Vorlage „Risiko“, offene Punkte als Risiko-Issues mit Entwurf, Prüfung der Terminologieserver und der Systeme EBM, RadElement und openEHR.

| Änderungstyp | Ort | Quelle | Begründung |
| --- | --- | --- | --- |
| Abgleich SNOMED CT | alle 942 Codes, 1 485 Codings in `elements/`, `docs/` (YAML, JSON) | tx.fhir.org, International Edition 20260701, `$lookup` mit Bezeichnungen | Ersatz für den Abgleich mit der GPS-Datei: Elemente 213/213 und weitere 1 185 Codings tragen die englische Vorzugsbezeichnung; 69 ohne Anzeigetext, 16 Nennungen inaktiver und 1 Code einer nationalen Erweiterung nur als verworfene Kandidaten im Screening-Prüfprotokoll |
| Anzeigetext berichtigt | `docs/screening/pruefprotokoll.json` (1290027009: Synonym „Consultation for smoking cessation“ → Vorzugsbezeichnung „Smoking cessation consultation“) | wie oben | GPS deckt nur Vorzugsbezeichnung und FSN; die Gegenprüfung im Protokoll hatte die Korrektur schon verlangt |
| Issue-Vorlage neu | `.github/ISSUE_TEMPLATE/risk.yml`, Label `risiko`; Hinweis in `docs/github-workflow.md` | Auftrag | Risiken mit Einstufung, Maßnahmen und Entwurf verfolgen; ohne personenbezogene Daten und Lizenznummern |
| Risiko-Issues | #38 ATC (WIdO), #39 ICD-O-3/ICF (BfArM), #40 KDL (DVMD), #41 Terminologieserver, #42 Contributor Covenant/INA/CraNE/MII-Consent, #43 openEHR/RadElement/EBM in den Screening-Entwürfen; Verweise in `docs/reviews/2026-12-21-anfragen-rechteinhaber.md` | Lizenzprüfung §9.7, Prüfung vom 2026-12-21 | offene Punkte nachverfolgbar; Entwürfe der Anfragen im Issue |
| Prüfung Terminologieserver | — (Ergebnis in #41) | mii-termserv.de/licenses und Zugangsseite, tx.fhir.de/de/terms und /de/licenses, tx.fhir.org (gelesen 2026-12-21) | kein Server gibt ein eigenes Veröffentlichungsrecht; MII: Nutzungsvereinbarung nicht im Repo; tx.fhir.de: kein Bulk-Download, Absprache bei hohem Volumen; tx.fhir.org: keine Bedingungen gefunden |
| Prüfung EBM, RadElement, openEHR | — (Ergebnis in #43) | openehr.org/governance (klinische Modelle CC BY-SA), radelement.org/about/license (CC BY-ND 4.0), kbv.de/impressum | Vermerke in `NOTICE.md` fehlen; 5 wörtliche Textstellen aus Archetypen in 4 Screening-Entwürfen |

Die Prüfung der SNOMED-CT-Affiliate-Lizenz der Maintainer:in ist nur im Chat berichtet; Lizenznummer und Kontaktdaten gehören nicht in das Repository.

**Prüfungen:** `validate.py` 112/112 OK; `build-catalog.py --check` 8/8 aktuell; `check-license-privacy.py` ohne Fehler; JSON des Prüfprotokolls lesbar.

## 30 GPS-Abgleich mit der RF2-Datei, Vermerke openEHR/RadElement/EBM, Rückzug der alten Releases vorbereitet (2026-12-21)

Auftrag der Maintainer:in (Chat, 2026-12-21): Abgleich mit der heruntergeladenen GPS-Datei, Vermerke aus Issue #43 umsetzen, Schritte zum Rückzug der älteren Releases vorbereiten.

| Änderungstyp | Ort | Quelle | Begründung |
| --- | --- | --- | --- |
| Abgleich SNOMED CT GPS | — (Ergebnis in `NOTICE.md`, SNOMED CT) | GPS RF2 Refset package, Oktober 2025 (International Edition 2025-07-01), aus dem MLDS; SNOMED International, Meldung vom 2026-03-11 | Das Paket enthält nur die Mitgliederliste (29 577 aktive Konzepte), keine Bezeichnungen. 80 der 175 Codes der Elemente stehen darin, 95 erst im erweiterten GPS, das seit 2026-03-11 alle Inhalte der International Edition umfasst. Die Bezeichnungen waren schon gegen die International Edition 2026-07-01 geprüft (§29). Die Datei bleibt außerhalb des Repositorys. |
| Vermerke ergänzt | `NOTICE.md` (openEHR-Archetypen, RadElement, EBM; Satz „Nicht geprüft …“ gestrichen; Überschrift erweitert), `DISCLAIMER.md` (EN/DE), `.zenodo.json` (Beschreibung) | Issue #43; openehr.org/governance, radelement.org/about/license, kbv.de/impressum; EBA 87. Sitzung | Pflicht zur Namensnennung bei CC BY-SA und CC BY-ND, Quellenangabe EBM |
| Anleitung neu | `docs/releases/v0.1-zurueckziehen.md`; Verweise in `docs/releases/v0.2.0-rc.1.md` (Checkliste Nr. 7, Abschnitt „Drittinhalte“) | Zenodo-Hilfe (manage records, files, versions) | Reihenfolge, Texte für Zenodo, Befehle für GitHub; Ausführung durch die Maintainer:in |
| Release-Notes berichtigt | `docs/releases/v0.2.0-rc.1.md`, Zeile „Herkunft“ | §25, §27 | sprach noch von wörtlichen Zitaten je Quellenangabe |

Die alten Stände enthalten keine personenbezogenen Daten Dritter (geprüft an den Tags: nur Adressen der Gruppe und von Autor:innen). Offen aus #43: 5 wörtliche Textstellen aus Archetypen in 4 Screening-Entwürfen.

### 30.1 Zitate aus openEHR-Archetypen und Lung-RADS ersetzt (2026-12-21)

Auftrag der Maintainer:in (Chat, 2026-12-21: „Ja, ersetzen“), Maßnahme aus Issue #43, Zitat-Regel in `CONTRIBUTING.md`.

| Ort | Ersetzt | Neu |
| --- | --- | --- |
| `docs/screening/entwuerfe/creditableSmokingDurationYears.yaml` (openEHR `tobacco_smoking_summary.v2`, at0093) | Elementbeschreibung (en) | Fundstelle at0093 und eigene Umschreibung |
| `docs/screening/entwuerfe/otherTobaccoNicotineProductUse.yaml` (`tobacco_smoking_summary.v2` misuse; `smokeless_tobacco_summary.v1` purpose/use) | 2 Textstellen (en) | Fundstelle und eigene Umschreibung |
| `docs/screening/entwuerfe/priorScreeningImagesAvailability.yaml` (`imaging_exam_result.v1` at0093; ACR Lung-RADS v2022 Note 9) | 2 Textstellen (en) | Fundstelle und eigene Umschreibung; Kategoriename bleibt als Bezeichnung |
| `docs/screening/entwuerfe/tobaccoCessationOfferScreening.yaml` (`health_education.v1` purpose, de) | Zweckangabe | Fundstelle und eigene Umschreibung |
| `docs/screening/pruefprotokoll.json` (6 Prüfvermerke) | dieselben Textstellen | eigene Umschreibung |

Bezeichnungen von Archetyp-Elementen (z. B. „Comparison study details“) bleiben als Namen stehen. Neben den 5 Stellen aus #43 fand sich eine Textstelle aus ACR Lung-RADS. Die Erweiterung von `scripts/check-license-privacy.py` um wörtliche Textstellen in Mapping-Notizen bleibt offen (#43).

### 30.2 Prüfskript: Zitate in YAML- und JSON-Texten (2026-12-21)

Auftrag der Maintainer:in (Chat, 2026-12-21: „Ja, erweitern“), Maßnahme aus Issue #43.

| Änderungstyp | Ort | Begründung |
| --- | --- | --- |
| Prüfung neu | `scripts/check-license-privacy.py`: Warnung „Zitat? (Text in YAML/JSON)“ für Passagen ab sechs Wörtern in Anführungszeichen; ausgenommen Anzeigetexte von Codings, `quote`, Namensfelder, LOINC-Langnamen, SNOMED-FSN, `.github/` | wörtliche Textstellen in Notizen wurden bisher nicht erkannt; Gegenprobe: alle 6 Stellen aus §30.1 in der alten Fassung erkannt |
| Doku | `skills/license-privacy-check/SKILL.md` (Ablauf Nr. 1; openEHR, RadElement, EBM in Nr. 2) | Skill beschreibt die neue Warnung |
| Zitate ersetzt | `docs/screening/pruefprotokoll.json`: 6 weitere Stellen aus openEHR-Archetypen (`tobacco_smoking_summary.v2` at0023, at0017, at0074; `substance_use_screening.v1` purpose; Rest der Zweckangabe von `health_education.v1`) | vom neuen Check gefunden; gleicher Auftrag wie §30.1 |
| Bestandsaufnahme | `docs/reviews/2026-12-21-zitatpruefung-yaml-json.md` | 252 Treffer in 76 Dateien, gruppenweise eingeordnet; nicht in die Baseline übernommen |

Offen (Zustimmung nötig, im Katalog datenelementweise): Sätze aus Onkopedia in der Quellen-Extraktion, aus Gesetzen, Richtlinien und Spezifikationen sowie aus ACR, NCIt, DICOM und FHIR in Screening-Entwürfen und Prüfprotokoll durch Fundstellen ersetzen; danach Namen und eigene Texte als geprüft speichern.

### 30.3 Zitate außerhalb des Katalogs ersetzt (2026-12-21)

Auftrag der Maintainer:in (Chat, 2026-12-21: „Ja, ersetzen“) zur Bestandsaufnahme `docs/reviews/2026-12-21-zitatpruefung-yaml-json.md`.

| Änderungstyp | Ort | Quelle der Zitate | Begründung |
| --- | --- | --- | --- |
| 76 Zitate durch Umschreibung mit Fundstelle ersetzt | `docs/screening/pruefprotokoll.json`; `docs/screening/entwuerfe/` (eligibilityReport, incidentalFinding, ldctReferral, noduleVolumeDoublingTime, participationDecision, pulmonaryNoduleFinding, resultTransmissionConsentReferrer, structuredScreeningReport); `docs/reviews/2026-12-03-quellen-extraktion/` (03-…, 05-onkopedia-nsclc-sclc.json, kandidaten.json, Entwürfe prophylacticCranialIrradiationStatus, recistResponse) | Onkopedia, oBDS, KFE-RL, LuKrFrühErkV, EBM, G-BA-Versicherteninformation, S3-LL, KDL, IHE-D, NCIt, RadLex, ACR, DICOM, HL7, OMOP CDM, IHE AIR, openEHR | Zitat-Regel in `CONTRIBUTING.md` |
| Baseline | `.github/license-privacy-baseline.json` (178 neue Einträge, 1 nicht mehr auftretender entfernt) | — | verbleibende Treffer sind Namen, Titel, Werte, eigene Texte und Aussagen der eigenen Erhebung |

YAML und JSON wurden geparst, geändert und mit unveränderter Formatierung zurückgeschrieben (Round-Trip vorher geprüft). Die Screening-Erhebungsmappe enthält keine der Stellen. Offen: `mihub.lung.followup.prophylacticCranialIrradiationStatus`, `notes` (oBDS-XSD-Annotation), Zustimmung für das Element ausstehend.

### 30.4 oBDS-Satz im Element ersetzt (2026-12-21)

Zustimmung der Maintainer:in für dieses Element (Chat, 2026-12-21: „Ja, ersetzen“).

| Element-ID | Änderungstyp | Quelle | Begründung |
| --- | --- | --- | --- |
| `mihub.lung.followup.prophylacticCranialIrradiationStatus.v0.1` | `standard_mappings[oBDS].notes`: Satz aus der XSD-Annotation zur Intention der Strahlentherapie durch eigene Umschreibung mit Fundstelle ersetzt; Eintrag in `provenance.history` (Version 0.1.0 unverändert, keine inhaltliche Änderung) | oBDS 3.1.0, XSD | Zitat-Regel in `CONTRIBUTING.md`; letzte Meldung der Prüfung „Zitat? (Text in YAML/JSON)“ |

`catalog/` neu erzeugt (`mappings.csv`). Damit meldet `check-license-privacy.py` keine Warnung mehr.

## 31 `.mailmap`, Schema-Prüfung, Release-Vorbereitung (2026-12-21)

Auftrag der Maintainer:in (Chat, 2026-12-21). Keine Änderung an Elementen oder am Schema.

| Bereich | Änderungstyp | Datei | Begründung |
| --- | --- | --- | --- |
| Autorenangaben | neu: `.mailmap` ordnet die Adresse `noreply@anthropic.com` und die GitHub-noreply-Adresse der Maintainer:in zu; Hinweis in `AI_USAGE.md` §5.1 | `.mailmap`, `AI_USAGE.md` | Wunsch der Maintainer:in; `git shortlog` zählt danach nur Personen. GitHub wertet `.mailmap` nicht aus, der Trailer bleibt sichtbar |
| Schema | kritische Prüfung des Schemas gegen die 112 Elemente; 12 Befunde mit Vorschlägen (u. a. Konzeptcode und Werte vermischt, `frequency_pattern` und `responsible_role` als Freitext mit mehreren Angaben, Versionshistorie und `issues` ohne Struktur, `license` im Element missverständlich) | `docs/reviews/2026-12-21-schema-pruefung.md` | Auftrag; Umsetzung nur nach Zustimmung, empfohlen als gebündelter Schemasprung nach `v0.2.0-rc.1` |
| Release | Release-Notes: Verweis auf §30 und die neue Zitatprüfung; Texte zum Einfügen für die GitHub-Release-Seite, die Zenodo-Rechteangaben und die Nacharbeiten nach dem Zurückziehen | `docs/releases/v0.2.0-rc.1.md` | Auftrag; `.zenodo.json` und `CITATION.cff` geprüft (Titel, Autor:innen, Schlagwörter gleich) |
| Alte Releases | **nicht ausgeführt**: Sperre auf Zenodo und Löschung auf GitHub setzen das neue Release voraus (Reihenfolge in `docs/releases/v0.1-zurueckziehen.md`); das neue Release braucht den Merge von PR #37, `dev` → `main` und den Release-PR (Maintainer:in) | — | Reihenfolge laut Auftrag |

## 32 Schema 2.0 und Migration aller Elemente (2026-12-21)

Auftrag der Maintainer:in (Chat, 2026-12-21: Schema 2.0 nach den Vorschlägen der Schema-Prüfung umsetzen, ggf.
Datenelemente migrieren; Umfang: alle Befunde; `tumor_entity` nur `[NSCLC, SCLC]`; feste Metadatenfelder bleiben im
Element; eigener PR auf Basis von PR #37). Glossar-Ergänzungen freigegeben (AskUserQuestion, 2026-12-21).

| Bereich | Änderungstyp | Datei | Quelle / Begründung |
| --- | --- | --- | --- |
| Schema | Version 2.0: Rolle je Coding, `concept_binding_strength`, `frequency`, `responsible_roles`/`actor_roles`, `pathway_refs`, Quellen-ids, `evidence_level` mit Skala, `history[].changes[]`, `issues` als Objekte, `verification[].run`, `units`, `reference_targets`, `cardinality_context`; entfernt: `text`, `created_by`, `git_commit`, `lung_cancer_any`, `n/a` | `schemas/data-element.schema.json` | `docs/reviews/2026-12-21-schema-pruefung.md` Befunde 2.1–2.12 |
| Verzeichnisse | neu: 19 Quellen, 29 Rollen, 13 Prüfläufe | `registry/sources.yaml`, `roles.yaml`, `verification-runs.yaml` | Befunde 2.3, 2.7, 2.12 |
| Elemente | alle 112 migriert, nur Struktur, Version unverändert; je Element ein Eintrag in `provenance.history` mit Verweis auf diesen Abschnitt | `elements/**/*.yaml` | `scripts/migrations/schema_2_0.py`; Abgleich mit dem Vorstand: kein Text verloren; Skript reproduziert den Bestand exakt |
| Bindungsstärke | bei 63 Elementen von `binding_strength` nach `concept_binding_strength` verschoben (Code des Elements bzw. Dokumentklasse); bei 5 Elementen ohne Codes und ohne `uri` entfallen | 68 Elemente | ohne Codes hat die Angabe keinen Gegenstand |
| Werkzeuge | Validator (Verweise auf `registry/`), Katalog (34 Spalten, Rolle je Coding), FHIR Logical Model (SUSHI 0 Fehler), Excel-Import und -Vorlage, Lizenz- und Zitatprüfung | `scripts/`, `templates/datenelement-erhebung.xlsx` | Schema 2.0 |
| Doku | Migrationsbeschreibung; Vorlage, Howto, Methodik, README, CONTRIBUTING, NOTICE, AI_USAGE, Validator- und Lizenz-Skill, Issue-Formular, Release-Notes; Umsetzungsstand im Prüfbericht | `docs/schema-2.0-migration.md` u. a. | Doku-Konsistenz-Pflicht |
| Glossar | §11 `scheduled` und ISO-8601-Dauern (Q…-Codes als Lesart aus 1.x), §16 Skalen-ids, §21 Coding-Rollen und `concept_binding_strength`, neu §23 Rollen und offene Punkte | `GLOSSARY.md` | Freigabe der Maintainer:in |

Nicht migriert: die Entwürfe unter `docs/` (Schema 1.x, nicht CI-validiert; Umwandlung bei Übernahme mit dem
Skript). Im Review zu prüfen: Rolle je Coding und Art der offenen Punkte (maschinell vergeben).

## 33 Offene Punkte vor dem Release geklärt (2026-12-21)

Entscheidungen der Maintainer:in (AskUserQuestion, 2026-12-21): Release als RC ohne vorherige klinische Review;
Anzeigetexte von KDL, ICD-O-3 und ICF vorläufig überall entfernen; `.zenodo.json` lokal gegen das Zenodo-Schema
prüfen statt im Sandbox; Prüftabelle für die 16 neuen IDs und die Rolle je Coding.

| Bereich | Änderungstyp | Datei | Quelle / Begründung |
| --- | --- | --- | --- |
| Anzeigetexte | 133 `display`-Felder entfernt (73 in 46 Elementen: 58 KDL, 11 ICD-O-3, 4 ICF; 42 in Entwürfen; 18 im Screening-Prüfprotokoll); Bezeichnungen neben Codes in Hinweis-, Mapping- und Prüftexten entfernt bzw. umschrieben (Elemente, Entwürfe, Prüfberichte, Dossier, Methodik, NOTICE, dieses Audit-Log); 19 Zellen der Screening-Mappe geleert; Codes unverändert; je Element ein Eintrag in `provenance.history` | `elements/`, `docs/`, `NOTICE.md` | Restrisiko §22.5 Nr. 2: weltweite Abrufbarkeit und Genehmigung (BfArM), fehlende Nutzungsbedingungen (DVMD). Strukturierte Änderung mit Abgleich je Datei (geparster Inhalt nur um diese Felder verringert) |
| Sperre | `check-license-privacy.py` meldet einen Anzeigetext bei KDL, ICD-O-3 oder ICF als FEHLER; der Excel-Import übernimmt keine | `scripts/check-license-privacy.py`, `scripts/import-elicitation-workbook.py` | damit die Texte nicht wieder hineinkommen |
| Nicht geändert | ICD-10-GM-Titel (auch C34.x im Glossar), eigene Formulierungen wie „Dokumentklasse des Laborbefunds“; ATC (englische Namen des WHO-Zentrums seit §30) | — | nicht von der Klärung betroffen |
| Zenodo | `.zenodo.json` gegen die Vokabulare der Zenodo-API geprüft (`dataset`, `cc-by-4.0`, `deu`, `isSupplementTo`, ORCID-Prüfziffern): gültig; Typ des verknüpften BPMN-Eintrags `software` → `dataset` (Zenodo führt ihn als Dataset), in `CITATION.cff` `software` → `data` (cffconvert: gültig nach Schema 1.2.0); Beschreibung um den Hinweis auf die fehlenden Anzeigetexte ergänzt | `.zenodo.json`, `CITATION.cff` | Release-Checkliste Schritt 4 |
| Prüftabelle | 16 neue IDs mit früherer ID und Grund; Rolle je Coding mit 32 auffälligen Elementen und 36 auffälligen Codings zum Gegenlesen | `docs/reviews/2026-12-21-pruefung-ids-und-coding-rollen.md` | Release-Checkliste Schritt 0; Schema 2.0 |
| Release-Notes | Checkliste Schritte 0, 1, 4 und 8 mit den Entscheidungen; Abschnitt „Drittinhalte“ | `docs/releases/v0.2.0-rc.1.md` | — |

Offen: Freigabe der Prüftabelle durch die Maintainer:in; Antworten von BfArM und DVMD (danach Anzeigetexte wieder
aufnehmen); Einordnung des SNOMED-CT-Auszugs (Justiziariat).

## 34 Release `v0.2.0-rc.1` veröffentlicht, alte Stände zurückgezogen (2026-12-21)

Freigabe der Maintainer:in am 2026-12-21 („Approved, publish“) nach Durchsicht der Prüftabelle
(`docs/reviews/2026-12-21-pruefung-ids-und-coding-rollen.md`; alle Zeilen ohne Korrektur freigegeben).

| Schritt | Ergebnis | Verweis |
| --- | --- | --- |
| Schema 2.0 nach `dev` | PR #44 gemergt | §32, §33 |
| `dev` → `main` | PR #45 gemergt, Footer `Release-As: 0.2.0-rc.1` | Release-Checkliste Schritt 2 |
| Release-PR | PR #46 (release-please) mit `date-released: 2026-12-21` in `CITATION.cff` gemergt; Tag `v0.2.0-rc.1`, GitHub-Prerelease | Schritt 3, 5 |
| GitHub-Release-Seite | Block „Author draft“ und „Third-party content“ (LOINC-, SNOMED-Vermerk; ICD-O-3, ICF und KDL nur mit Codes) über den Changelog gesetzt | Schritt 5 |
| Zenodo, neue Version | Eintrag 25485290, DOI 10.5281/zenodo.25485290 unter dem Konzept-DOI 10.5281/zenodo.21083229; Metadaten aus `.zenodo.json` übernommen (Dataset, CC BY 4.0, Sprache, Relation, sechs ORCIDs, Pflichtvermerke); unter „Rights“ ergänzt: Apache-2.0, CC BY-ND 4.0, eigene Angabe „Third-party terminology content – see NOTICE.md“ | Schritt 6 |
| Zenodo, alte Versionen | 21106995 (`v0.1.0-rc.2`) und 21083230 (`v0.1.0-rc.1`): Dateien „Restricted“, Eintrag öffentlich; Hinweis „Superseded“ mit LOINC-Vermerk vor die Beschreibung, „Notes“ ersetzt; DOIs unverändert | Schritt 7; `docs/releases/v0.1-zurueckziehen.md` §2 |
| GitHub, alte Releases | `v0.1.0-rc.1` und `v0.1.0-rc.2` samt Tags gelöscht; Commits bleiben in der Historie | Schritt 7; `v0.1-zurueckziehen.md` §3 |
| Doku | README (Zitation) und `CITATION.cff` (Kommentar) mit neuem Versions-DOI und Rückzugsvermerk | `v0.1-zurueckziehen.md` „Nach dem Zurückziehen“ |

Werkzeug: Projekt-venv — `cffconvert` am 2026-12-21 kurzzeitig installiert und wieder entfernt, weil es
`jsonschema` auf eine alte Version zurücksetzte; `jsonschema` 4.26 wiederhergestellt.
Offen: klinische Review am veröffentlichten Stand; Antworten von BfArM und DVMD; Einordnung des SNOMED-CT-Auszugs.

## 35 Früherkennung und konventioneller Einstieg in den Katalog aufgenommen (2026-12-25)

Auftrag der Maintainer:in (Chat, 2026-12-25): die Phase Früherkennung und den konventionellen Einstieg über Hausarztpraxis
oder Zufallsbefund aufnehmen, dazu die Lungenkrebs-Früherkennungs-Verordnung und die Richtlinie des G-BA auswerten,
danach Release und Aufräumen. Modell der Hauptsitzung und der allgemeinen KI-Agenten: Claude Opus 5.6.

### 35.1 Rechtslage und Quellen (Abruf 2026-12-25)

| Quelle | Stand | Änderung seit dem Dossier (2026-10-14) |
| --- | --- | --- |
| LuKrFrühErkV | 15.05.2024, BGBl. 2024 I Nr. 162, in Kraft 01.07.2024 | keine |
| KFE-RL | zuletzt geändert 18.12.2025, in Kraft 12.03.2026 | keine in §§ 1–3 und 37–46. Ab 01.01.2027 gilt formal eine neue Fassung (zweite Stufe des Mammographie-Beschlusses vom 16.10.2025); der Beschluss vom 15.10.2026 ist noch nicht in Kraft. Abschnitt D.III ist in beiden Fällen unberührt |
| StrlSchG | zuletzt geändert 22.10.2026, BGBl. 2026 I Nr. 318 | heutiger Wortlaut der §§ 5, 83, 84, 85 gelesen; ob die Änderung sie betraf, ist nicht geprüft |
| StrlSchV | zuletzt geändert 23.10.2024 | keine |
| EBM GOP 01871–01881 | EBA 87. Sitzung (Wirkung 01.04.2026), BA 854. Sitzung (01.10.2026) | kein späterer Beschluss gefunden (nur Web-Suche) |
| QS-Vereinbarung Strahlendiagnostik | Fassung ab 01.04.2026 | keine |
| BMV-Ä | Fassung vom 01.11.2026 | neue Fassung gelesen: § 13 Abs. 4 (Überweisung zur Radiologie und zur Abklärung), § 24 Abs. 4 Nr. 4 (Zweitbefundung) |
| BGB §§ 630d–630f, BKV Anlage 1 | Online-Fassung vom 25.12.2026; BKV zuletzt geändert 16.07.2026 | gelesen; Berufskrankheit 4116 (Passivrauch am Arbeitsplatz) aufgenommen |
| S3-LL Lungenkarzinom | 5.1, Juli 2026 | keine |
| ACR Lung-RADS | v2022 | Die ACR hat im November 2026 eine neue Fassung veröffentlicht (Original nicht gelesen). Der Katalog bleibt bei v2022, weil die S3-Leitlinie (Empf. 5.9) die Fassung 2022 mit integrierter Volumenverdopplungszeit (V-Lung-RADS) verlangt |

Kernpunkte der Auswertung: Verordnung und Richtlinie gelten nur für symptomfreie Personen (§ 38 Abs. 3 KFE-RL); der
konventionelle Einstieg liegt außerhalb und stützt sich auf die S3-Leitlinie, Kap. 6. Je Person gibt es keine
Programm-Dokumentation; Pflicht sind der Bericht der zuweisenden Praxis, die Patientenakte und die Aufzeichnung nach
Strahlenschutzrecht. Eine personenbezogene Auswertung ist bis Ende 2028 angekündigt (§ 46 Abs. 2 KFE-RL).

### 35.2 Entscheidungen der Maintainer:in (2026-12-25, je Element)

| Gegenstand | Entscheidung |
| --- | --- |
| Konventioneller Einstieg | neue Phase `initialentry` (Ordner `elements/initial-entry/`), Schema 2.1 |
| Rundherd-Elemente und Packungsjahre | je Angabe ein Element in `screening`, gültig auch für Zufallsbefunde und den konventionellen Einstieg (weicht von der Entscheidung vom 2026-12-04 ab, die getrennte Elemente vorsah) |
| 51 Entwürfe aus `docs/screening/entwuerfe/` | aufgenommen in `screening` |
| `eligibilityProfileReviewDueDate` | zusammengeführt: Merkmal in `medicalSuitabilityProfile` |
| `ldctAcquisitionParameters` | zurückgestellt; der Entwurf bleibt. `ldctExamination` hält fest, ob die technischen Vorgaben der Anlage eingehalten sind |
| 9 Entwürfe aus der Quellen-Extraktion (2026-12-03, Ordner `diagnostics`) | aufgenommen in `initialentry`; drei umbenannt: `ecogPerformanceStatusDiagnostics` → `ecogPerformanceStatusInitialEntry`, `chestXRayAtDiagnosis` → `chestXRayInitialEntry`, `stagingCtThoraxAbdomen` → `ctThoraxInitialEntry` (erste CT bei Verdacht; Staging bleibt einer späteren Phase vorbehalten) |
| `pathwayEntryRoute`, `initialChestImagingFinding`, `initialEntryOutcome` | neu; der Kandidat `lungCancerDetectionMode` geht in `pathwayEntryRoute` auf, der Wert „Zufallsbefund“ in `presentingSymptom` entfällt |
| Als freiwillig gekennzeichnet | `otherTobaccoNicotineProductUse`, `screeningInvitation`, `decisionAidResponse`, `screeningDataUseConsent`, `participantExperienceFeedback`, `workupOutcome` |
| Bestand | Gegenverweise in 7 Elementen, zwei Fundstellen in `comorbidity` (35.4) |
| Register, Glossar, Lizenzhinweise | Quellen, Rollen, Glossarbegriffe und `NOTICE.md` ergänzen |

### 35.3 Vorgehen und Gegenprüfung

1. Recherche und Auswertung der Quellen; Vorlage an die Maintainer:in; Freigabe je Element (35.2).
2. Überarbeitung in sechs Gruppen durch KI-Sub-Agenten (Opus 5.6). Ausgangspunkt waren die Entwürfe, umgewandelt mit
   `scripts/migrations/schema_2_0.py` und auf Schema 2.1 gesetzt.
3. Unabhängige Gegenprüfung aller 63 Elemente am Wortlaut der Quellen durch drei weitere KI-Agenten:
   38 eindeutige Fehler berichtigt, 35 weitere Punkte gemeldet, davon einer mit hoher Schwere (`recommendedManagement` war fälschlich Spezialisierung von `recommendationsForPrimaryCare`; behoben).
4. Bearbeitung dieser Punkte in der Hauptsitzung (35.4); der Rest steht als offener Punkt im Element.
5. Schlussprüfung der zentralen Änderungen, der Doku, des Glossars und der Lizenzhinweise durch vier weitere KI-Agenten:
   69 Befunde, keiner mit hoher Schwere; alle bearbeitet.

Ein Zwischenfall: Ein Agent überschrieb während der Arbeit eigene Entwurfsfassungen und stellte sie wieder her. IDs, UUIDs
und Versionshistorie wurden danach mit dem Ausgangsstand verglichen; es ging nichts verloren.

### 35.4 Änderungen

| Bereich | Änderungstyp | Datei | Quelle / Begründung |
| --- | --- | --- | --- |
| 51 Elemente | neu, Version 0.1.0 | `elements/screening/` | LuKrFrühErkV, KFE-RL §§ 37–46, Tragende Gründe, S3-LL Kap. 5; Liste in `docs/phases-overview.md` |
| 12 Elemente | neu, Version 0.1.0 | `elements/initial-entry/` | S3-LL Kap. 3 und 6, Onkopedia, StrlSchG, BKV |
| `ctThoraxScan` 0.1.2, `ecogPerformanceStatus` 0.1.2, `smokingStatus` 0.2.1, `tobaccoCessationCounselling` 0.1.2, `diagnosticReportDocument` 0.1.1, `referralOrder` 0.1.1, `tumorBoardDecision` 0.1.1 | Gegenverweise auf die neuen Elemente; nicht brechend | `elements/follow-up/`, `elements/primary-care/` | Beziehungen müssen in beide Richtungen stehen |
| `comorbidity` 0.1.1 | zwei Fundstellen ergänzt | `elements/primary-care/` | Freigabe 35.2 |
| Beziehungen | Berichtsteile hängen an `structuredScreeningReport` bzw. `eligibilityReport`; `eligibilityCheckResult` hängt vom Bericht ab, statt Teil davon zu sein; `recommendedManagement` ist keine Spezialisierung von `recommendationsForPrimaryCare` mehr | 20 Elemente | Gegenprüfung (35.3 Nr. 3) |
| `ldctInformedConsent` | mehrere Einträge möglich, lokaler Wert „widerrufen“ | `elements/screening/` | BGB § 630d Abs. 3: Die Einwilligung ist jederzeit formlos widerrufbar |
| `ldctReferral` | zwei Untersuchungscodes aus der Codeliste in die Hinweise verschoben | `elements/screening/` | sie bezeichnen die Untersuchung, nicht die Überweisung |
| `ctdiVol` | Rolle `radiologist` → `first-reader` | `elements/screening/` | Rollen der Verordnung |
| `incidentalFinding` | Definition und Auslöser geöffnet, damit Koronarkalk und Emphysem darunterfallen | `elements/screening/` | Freigabe: beide sind Ausprägungen dieses Elements |
| `lastQualifyingChestCtDate` | Regel für „keine geeignete CT bekannt“, neuer offener Punkt I5 | `elements/screening/` | StrlSchV § 119 Abs. 3: Befragung ist Pflicht |
| `priorScreeningImagesAvailability` | Regel, wann „vorliegend“ gilt; zwei Abhängigkeiten entfernt | `elements/screening/` | LuKrFrühErkV § 4 Abs. 2 S. 1 Nr. 1 und 2, KFE-RL § 41 Abs. 1 |
| `clarificationReferral`, `secondReadingRequest`, `ldctReferral` | Fundstellen im BMV-Ä | `elements/screening/` | BMV-Ä § 13 Abs. 4, § 24 Abs. 4 Nr. 4 (Fassung 01.11.2026) |
| `patientInformationLeafletProvided`, `decisionAidResponse`, `participationDecision` | Fundstelle ergänzt, offene Punkte zur Quelle geschlossen | `elements/screening/` | Tragende Gründe des G-BA vom 18.12.2025 |
| `lungRadsCategory` | Fundstelle ergänzt | `elements/screening/` | Vorgaben der Bundesärztekammer nach § 43 KFE-RL, Kap. 3 und 4 |
| `presentingSymptom`, `initialClinicalEvaluation` | Wert Verwirrtheit (SNOMED CT 286933003 Confusional state); Abgrenzung, welche Zeichen wo stehen | `elements/initial-entry/` | S3-LL Kap. 6.1.4 |
| `occupationalCarcinogenExposure` | Berufskrankheit 4116 mit ihren Voraussetzungen | `elements/initial-entry/` | BKV Anlage 1 |
| `screeningInvitation` | Beziehung zu `plannedFollowUpAppointment` entfernt | `elements/screening/` | passt fachlich nicht: Termin der Nachsorge |
| `screeningReadingEvent` | Hinweis zur Zweitbefundung in eigenen Worten | `elements/screening/` | keine wörtlichen Übernahmen (Zitatregel) |
| `ldctReferral` | KDL-Bezeichnung aus Hinweis und Mapping entfernt | `elements/screening/` | KDL-Anzeigetexte bleiben bis zur Antwort des DVMD zurück |
| `pathwayEntryRoute` | Fundstelle ergänzt | `elements/initial-entry/` | übergreifendes BPMN-Modell |
| `emphysemaSeverity` | Grenzen gering unter 25 %, mäßig 25–50 %, schwer über 50 % der Lunge (visuell) | `elements/screening/` | O’Dowd et al. 2023; NHS England, Quality assurance standards, Version 3 |
| `coronaryArteryCalcification` | vier visuelle Stufen, keine Zahlengrenzen | `elements/screening/` | dieselben Quellen nennen keine Grenzen |
| `noduleVolumeDoublingTime` | Bindung `mapped` | `elements/screening/` | NCIt C113268 am MII TermServ bestätigt |
| Schema 2.1 | Phase `initialentry`, vier Rollen | `schemas/`, `registry/roles.yaml`, `scripts/` | [`schema-2.0-migration.md`](schema-2.0-migration.md) |
| Register | 25 neue Quellen (jetzt 44), 7 Prüfläufe; zwei freigegebene Einträge (`obds-2021`, `dkg-datenblatt-lunge-j2`) wieder entfernt | `registry/`, `docs/screening/quellen.json` | Fundstellen der neuen Elemente; die zwei entfernten nennt kein Element |
| Lizenzhinweise | RadLex, NCI Thesaurus und DICOM stehen jetzt auch in `elements/` und `catalog/`; Quellentabelle; SNOMED-Abgleich | `NOTICE.md`, `README.md`, `DISCLAIMER.md`, `scripts/build-catalog.py` | bisher nur in `docs/screening/`; Aussagen zu Anzeigetexten von KDL, ICD-O-3 und ICF berichtigt (sie sind seit 2026-12-21 entfernt) |
| Zenodo-Archiv | Entwürfe, Prüfprotokoll und Arbeitsberichte der Quellen-Extraktion ausgenommen; Beschreibung ergänzt | `.gitattributes`, `.zenodo.json` | Entscheidung zur Zenodo-Auswahl; das Archiv von `v0.2.0-rc.1` enthält diese Dateien noch |
| Glossar | §22 erweitert, neuer Abschnitt „Konventioneller Einstieg“, FHIR-Begriffe | `GLOSSARY.md` | Glossar-Pflicht |
| KI-Nutzung | Modell Opus 5.6 und die 63 Elemente nachgetragen, ohne eigenen Curator-Lauf | `AI_USAGE.md` | Modellwechsel |
| Release-Notes, Excel-Vorlage | neu geschrieben bzw. neu erzeugt (neue Phase in den Auswahllisten) | `docs/releases/v0.3.0-rc.1.md`, `templates/datenelement-erhebung.xlsx` | Release-Vorbereitung |
| Doku | Zähler, Phasen, Quellen | `README.md`, `AGENTS.md`, `docs/methodology.md`, `docs/howto-add-element.md`, `docs/screening/README.md`, Phasen-READMEs, Issue-Vorlage, `CODEOWNERS` | Doku-Konsistenz |

Abweichungen vom freigegebenen Wortlaut:

- `ecogPerformanceStatusInitialEntry` heißt „ECOG-Status bei erstem Verdacht“ (freigegeben: „bei Erstdiagnose“),
  `ctThoraxInitialEntry` „CT des Thorax bei erstem Verdacht“; beides folgt aus der Phase.
- `baselineLaboratoryPanel` enthält Harnsäure, NSE und CEA nicht mehr, weil die Quellen sie an dieser Stelle nicht stützen.
- `pathwayEntryRoute` und `initialEntryOutcome` gelten je Episode.
- Vier Quellen kamen nach der Freigabe hinzu: BKV, Vorgaben der Bundesärztekammer nach § 43 KFE-RL, Tragende Gründe vom
  18.12.2025 und das übergreifende BPMN-Modell.

### 35.5 Prüfergebnisse

| Prüfung | Ergebnis |
| --- | --- |
| `scripts/validate.py` | 175 von 175 Elementen gültig |
| MII TermServ (ganzer Katalog, 724 Codings) | 623 bestätigt, 101 lokal, 0 nicht gefunden |
| tx.fhir.de (ganzer Katalog) | 596 bestätigt, 101 lokal; 14 aus Systemen, die der Server nicht führt (DICOM, RadLex, NCIt, FHIR-Episodenstatus); 9 ICD-O-3 und 4 ICF wie bisher dort nicht prüfbar |
| tx.fhir.org für diese 14 | 12 bestätigt; die zwei NCIt-Codes nur am MII TermServ |
| RadLex, NCIt, DICOM in Hinweisen und Mappings | alle 52 verschiedenen Codes am MII TermServ bestätigt |
| SNOMED CT | alle 278 verschiedenen Codes der 175 Elemente und 170 weitere aus Hinweistexten aktiv in der International Edition 20260701, Namen gleich |
| LOINC | keine neuen Hinweise Dritter bei den Codes der neuen Elemente |
| Dubletten (`scripts/check-duplicates.py`) | keine Dublette; 59 ähnliche Paare mit einem neuen Element (gemeinsame Codes; `--top 400`), davon 10 als Spezialisierung verknüpft |
| Lizenz und Datenschutz (`scripts/check-license-privacy.py`) | keine neuen Meldungen |
| Generierte Sichten, FHIR-Modell | neu erzeugt, 175 Elemente |

### 35.6 Offen

- **Klinische Review** aller 63 Elemente; 315 offene Punkte stehen in den Elementen (264 `screening`, 51 `initialentry`).
- **Nicht am Original geprüft:** Vorlagen der KV Baden-Württemberg und, bei
  `creditableSmokingDurationYears` und `symptomAndLungCancerCareStatus`, der KV Brandenburg, Whitepaper Blum et al., S3-LL
  Tabakentwöhnung Empf. 3.3.3.1, ACR Lung-RADS Note 9, ACR LCSR Data Dictionary,
  BfS-35/21 Kap. 3.7.1; die Pfade der
  Standard-Mappings stammen aus den Entwürfen vom Oktober und Dezember.
- **Beziehungen:** Gleiche Konzepte in verschiedenen Phasen ohne Verweis aufeinander, zum Beispiel `ctThoraxInitialEntry` und
  `ctThoraxScan`, `chestXRayInitialEntry` und `chestXRayFollowUp`, `baselineLaboratoryPanel` und
  `laboratoryPanelSurveillance`: im Review klären, ob eine Spezialisierung passt.
- **Fachlich:** `pulmonaryNoduleFinding` mischt Dichte und Sonderformen in einer Werteliste; `screeningCaseConference`
  enthält den Wert Kontrolle, den Empf. 5.12 nicht deckt; `secondReadingRequest` hat nur einen angenäherten Code.
- **Lung-RADS:** neue Fassung der ACR (November 2026) lesen, sobald die S3-Leitlinie sie übernimmt.
- **KFE-RL:** Stand im Register nach dem 01.01.2027 aktualisieren.
- GitHub-Issues #17 (Übergang Nachsorge → Früherkennung) und #23 (Kodierungslücken) betreffen jetzt auch Elemente im Katalog.

## 36 Release `v0.3.0-rc.1` veröffentlicht, Repository aufgeräumt (2026-12-25)

Auftrag der Maintainer:in: nach der Aufnahme der Elemente (§35) Release, anschließend aufräumen. Git- und GitHub-Schritte
führte die Hauptsitzung in diesem Auftrag aus (Claude Code, Opus 5.6).

### 36.1 Release

| Schritt | Ergebnis |
| --- | --- |
| Elemente nach `dev` | PR #48 gemergt |
| `dev` → `main` | PR #49 gemergt, Footer `Release-As: 0.3.0-rc.1` |
| Release-PR | PR #50 (release-please) mit `date-released: 2026-12-25` in `CITATION.cff` gemergt; Tag `v0.3.0-rc.1`, GitHub-Prerelease |
| GitHub-Release-Seite | Textblock mit „Author draft“ und den Pflichtvermerken (LOINC, SNOMED CT, BfArM, RadLex, NCI Thesaurus, RadElement) über den Changelog gesetzt |
| Zenodo | Eintrag 25619458, DOI 10.5281/zenodo.25619458 unter dem Konzept-DOI 10.5281/zenodo.21083229; Metadaten und Archivdatei geprüft (175 Elemente, ohne Entwürfe). Rechteangaben (Apache-2.0, CC BY-ND 4.0, „Third-party terminology content – see NOTICE.md“) am 2026-12-25 nachgetragen, siehe §37.8 |

### 36.2 Aufräumen

| Was | Änderung | Grund |
| --- | --- | --- |
| `docs/go-public-checklist.md` | entfernt; offene Punkte in Issue #51 (Freigabe des Disclaimers, Topics, Secret Scanning) und #26 (Branch-Schutz, Teams); Release-Ablauf nach `docs/github-workflow.md` §4 | Repository ist seit Langem öffentlich |
| `docs/audit-log.md` §17 | doppelten Commit-Vermerk entfernt | stand zweimal im Log |
| `elements/diagnostics/`, `elements/treatment/` | je eine README | Ordner waren leer und fehlten auf GitHub |
| `scripts/check-zenodo-metadata.py` | neu, läuft in `citation-validate.yml` | `.zenodo.json` und `CITATION.cff` müssen gleiche Angaben nennen |
| `scripts/migrations/schema_2_0.py` | Lizenzvermerk Apache-2.0 ergänzt | fehlte als einziges Skript |
| `.gitignore` | `.github/modernize/` | lokale Dateien eines anderen Werkzeugs; nicht gelöscht |
| Branches | gelöscht, lokal und auf GitHub: `docs/contribution-paths`, `docs/go-public-artifacts`, `feat/guideline-resync-terminology-primarycare`, `feat/screening-episode-preparation`, `feat/catalog-corrections-2026-12-20` | vollständig in `main` enthalten; Freigabe der Maintainer:in |

**Prüfungen:** Git-Historie mit `gitleaks` geprüft (88 Commits, keine Zugangsdaten); Inhalt des Release-Archivs geprüft
(264 Dateien, ohne Entwürfe und Arbeitsberichte); `validate.py` 175/175 OK.

## 37 Quellen und Standard-Mappings erneut geprüft, Befunde umgesetzt (2026-12-25)

Auftrag der Maintainer:in vom 2026-12-25: Quellen und Standard-Mappings erneut prüfen; danach alle Befunde umsetzen, auch die
Hinweise. Git- und GitHub-Schritte führte die Hauptsitzung in diesem Auftrag aus (Claude Code, Opus 5.6).

### 37.1 Vorgehen

1. **Prüfung** (nur lesend) der 44 Quellen im Register und der 542 Standard-Mappings durch sieben KI-Agenten, danach
   Gegenprüfung durch zwei weitere. Mappings auf FHIR-Profile wurden an den veröffentlichten Paketen geprüft, die übrigen an der
   jeweiligen Spezifikation. Ergebnis: 107 Befunde, kein Befund widerlegt; 32 Punkte waren nicht prüfbar.
2. **Freigabe** aller Befunde durch die Maintainer:in; vier ältere Fehler, die erst bei der Gegenprüfung auffielen, gab sie am selben
   Tag gesondert frei.
3. **Umsetzung** als Einzeländerungen je Element durch sechs KI-Agenten mit getrennten Elementgruppen; ein Skript trug sie nur
   dann ein, wenn der bisherige Wert genau übereinstimmte. Quellenregister und Doku änderte die Hauptsitzung.
4. **Unabhängige Gegenprüfung** der Umsetzung durch sechs weitere KI-Agenten (37.6).

### 37.2 Ergebnis der Prüfung

| Art der Befunde | Anzahl | Wichtigste Punkte |
| --- | --- | --- |
| Falsche Angaben | 14 | Evidenzskala an sieben Fundstellen der S3-LL Palliativmedizin (Oxford 2011 statt SIGN), Adresse zu Prokop et al. führte auf einen anderen Artikel, Adresse der ACR zu Lung-RADS nicht mehr erreichbar, einzelne Pfade und Codes in Mappings |
| Neue Fassung ändert den Inhalt | 18 | MII-Module Bildgebung, Laborbefund, Lungenfunktion und Symptom 2027 (stabil seit Dezember 2026); STIKO-Empfehlung zu COVID-19 (Epid Bull 28/2026); Lung-RADS 2026 gelesen, maßgeblich bleibt V-Lung-RADS 2022 |
| Nur Versionsangabe überholt | 24 | S3-LL Palliativmedizin 3.0 → 3.1 (48 Fundstellen), MII-Basismodule 2027.0.0, Dokument 2027.0.1, KBV-Basisprofile 1.10.0, ePA MHD 1.2.0, ACR Data Dictionary vom 21.12.2026 |
| Ungenaue Angaben | 23 | Pfade, Bindungen und Fundstellen genauer gefasst |
| Hinweise | 28 | Ergänzungen, vier neue Mappings, abgeschlossene offene Punkte |

### 37.3 Änderungen an zentralen Dateien

| Datei | Änderung | Grund |
| --- | --- | --- |
| `registry/sources.yaml` | 18 Einträge berichtigt, darunter `s3-palliativmedizin-3.0`, jetzt `s3-palliativmedizin-3.1` | neue Fassungen, falsche oder umgezogene Adressen, genaue Titel und Stände |
| `registry/verification-runs.yaml` | Prüflauf `2026-12-25-quellen-mappings` | Nachweis je Element in `provenance.verification[]` |
| `docs/screening/quellen.json` | Q13, Q18 und Q20: Adressen, Stand, zitierende Elemente | wie Register |
| `README.md`, `GLOSSARY.md`, `docs/methodology.md`, `NOTICE.md` | Fassung 3.1 der S3-LL Palliativmedizin, Evidenzskalen, STIKO mit Epid Bull 28/2026, Adresse der DKG-Erhebungsbögen, Zahl der DICOM-Codes | Doku-Konsistenz |
| `catalog/`, `docs/phases-overview.md` | neu erzeugt | Änderung der Elemente |

### 37.4 Änderungen je Element

129 Elemente, je eine Patch-Version (nicht brechend, IDs unverändert). Definitionen änderten sich nur in der genannten Leitlinienfassung;
Datentypen, Kardinalitäten, Wertelisten, Codings und Empfehlungsgrade blieben gleich. Was am Original geprüft wurde, steht je
Element in `provenance.verification[]`.

**Konventioneller Einstieg** (`elements/initial-entry/`, 7 Elemente)

| Element | Version | Änderung |
| --- | --- | --- |
| `baselineLaboratoryPanel` | 0.1.1 | Abbildung auf das MII-Modul Labor (Laborbefund 2027.0.1) ergänzt; FHIR R4 ohne Profil ist jetzt Rückfallziel. Der offene Punkt dazu ist entschieden. |
| `chestXRayInitialEntry` | 0.1.1 | Prozedur-Mapping auf die MII-Basismodule 2027.0.0 aktualisiert; die Aussage zum fehlenden OPS-Kode gilt jetzt nur für die native Röntgenaufnahme des Thorax. |
| `ctThoraxInitialEntry` | 0.1.1 | Prozedur-Mapping auf die MII-Basismodule 2027.0.0 aktualisiert; das Profil Bildgebungsprozedur aus MII Bildgebung 2027.0.0 ist als geprüfte Alternative beschrieben. |
| `familyHistoryOfCancer` | 0.1.1 | Adresse und Fassung des MII-Profils zur Familienanamnese auf 2026.0.4 aktualisiert; im FHIR-R4-Mapping steht jetzt, wie Aussagen zur ganzen Familie abzubilden sind. |
| `initialChestImagingFinding` | 0.1.1 | Nationales Mapping auf das Profil Radiologische Beobachtung (MII Bildgebung 2027.0.0) ergänzt. |
| `pathwayEntryRoute` | 0.1.1 | Offener Punkt zur ENCR-Empfehlung entschieden: Sie ordnet nur den Bezug zum organisierten Screening und ersetzt die Werteliste nicht. Zwei offene Punkte zur Werteliste nennen sie jetzt als Vergleich. |
| `presentingSymptom` | 0.1.1 | Nationales Mapping auf das MII-Modul Symptom 2027.0.0 ergänzt; FHIR R4 ohne Profil ist jetzt Rückfallziel. |

**Früherkennung** (`elements/screening/`, 45 Elemente)

| Element | Version | Änderung |
| --- | --- | --- |
| `abnormalResultDiscussion` | 0.1.1 | Fassung des MII-Basismoduls im Mapping auf 2027.0.0 aktualisiert. |
| `cadAnalysisReport` | 0.1.1 | Mappings auf das MII-Modul Bildgebung 2027.0.0 aktualisiert; das Messprofil ist dort stabil, und seine Beschreibung ist berichtigt. Stand der KDL auf 2026 gesetzt. |
| `cigaretteConsumptionPeriod` | 0.1.1 | Revision des openEHR-Archetyps zum Tabakrauchen auf 2.0.2 aktualisiert. |
| `cigarettesPerDayInPeriod` | 0.1.1 | Mapping auf das MII-Modul Kardiologie berichtigt: Die Komponente ist wiederholbar, hat aber keinen Zeitraum. Beim openEHR-Archetyp Revision 2.0.2 und die Grenze des Felds at0023 vermerkt. |
| `clarificationReferral` | 0.1.1 | Mapping auf die KBV-Archiv- und Wechselschnittstelle berichtigt: Es zeigt jetzt auf das Profil für die ausgestellte statt für die erhaltene Überweisung. Fassung des MII-Moduls Bildgebung auf 2027.0.0 aktualisiert. |
| `coronaryArteryCalcification` | 0.1.1 | Mappings auf das MII-Modul Bildgebung 2027.0.0 aktualisiert; im Messprofil ist für den Agatston-Score nur ein lokaler Code möglich. Stand des ACR-Datenwörterbuchs auf den 21.12.2026 gesetzt. Ein offener Punkt nennt jetzt das gemeinte MII-Profil. |
| `creditableSmokingDurationYears` | 0.1.1 | Fundstellen in den Berichtsvorlagen der Kassenärztlichen Vereinigungen Brandenburg und Baden-Württemberg genau angegeben; der offene Punkt dazu ist entschieden. Revision des openEHR-Archetyps auf 2.0.2 aktualisiert. |
| `ctdiVol` | 0.1.1 | Mapping auf das MII-Modul Bildgebung 2027.0.0 aktualisiert; Code und Text der Einheit ergänzt. |
| `eligibilityReport` | 0.1.1 | Fassungen der Mappings (MII-Modul Dokument 2027.0.1, ePA MHD 1.2.0, KBV-Basisprofile 1.10.0) und der KDL (2026) aktualisiert. Beim offenen Punkt zur Berichtsvorlage sind veröffentlichte Beispiele genannt. |
| `emphysemaSeverity` | 0.1.1 | Fassung des MII-Moduls Bildgebung auf 2027.0.0 und Stand des ACR-Datenwörterbuchs auf den 21.12.2026 aktualisiert. |
| `incidentalFinding` | 0.1.1 | Mappings auf das MII-Modul Bildgebung und das Basismodul 2027.0.0 aktualisiert; SNOMED CT 1381861002 ist dort jetzt zulässig. Fundstelle der BfS-Bewertung mit Adresse und Seiten ergänzt, der offene Punkt dazu ist entschieden. |
| `invasiveWorkupProcedure` | 0.1.1 | Fassungen der Mappings (MII-Basismodul 2027.0.0, KBV-Basisprofile 1.10.0) aktualisiert. Beim US-Register die Teile des Formulars je Feld richtig angegeben; der offene Punkt dazu ist entschieden. |
| `justifyingIndication` | 0.1.1 | DICOM-Mapping berichtigt: Die Indikation kann im Befundbericht auch codiert stehen. Beim EU-Profil die Extension reason ergänzt und die Fassung des MII-Moduls Bildgebung auf 2027.0.0 aktualisiert. |
| `lastQualifyingChestCtDate` | 0.1.1 | Mappings auf aktuelle Fassungen gebracht (MII-Modul Bildgebung 2027.0.0, KBV-Basisprofile 1.10.0, ACR-Datenwörterbuch 21.12.2026, KDL 2026). Für fremde CT sind die Pflichtverweise der MII-Profile und die Ausweichziele genannt; Angaben zum litauischen Leitfaden und zum openEHR-Archetyp berichtigt. |
| `ldctExamination` | 0.1.1 | Mappings auf das MII-Modul Bildgebung 2027.0.0 und die KBV-Basisprofile 1.10.0 aktualisiert; im EU-Profil den Zeitpunkt der Untersuchung ergänzt, Stand der KDL auf 2026 gesetzt. Die offene Frage zum LOINC-ValueSet ist geklärt und aus I5 entfernt. |
| `ldctInformedConsent` | 0.1.1 | Fassungen der Mappings aktualisiert (MII-Basismodul 2027.0.0, MII-Modul Dokument 2027.0.1, ePA MHD 1.2.0, KBV-Basisprofile 1.10.0). Beim Consent-Mapping die Pflichtangabe zur Regelgrundlage ergänzt. |
| `ldctReferral` | 0.1.1 | Mapping auf die MII-Bildgebungsanforderung berichtigt: Der Bericht der Praxis wird über reasonReference statt über supportingInfo verknüpft. Fassung auf 2027.0.0 und Beleg zum LOINC-Code in I5 aktualisiert. |
| `lungRadsCategory` | 0.1.1 | Mappings auf das MII-Modul Bildgebung 2027.0.0 aktualisiert, mit der neuen Pflicht zur CodeSystem-Adresse bei lokalen Codes. Im offenen Punkt zu Lung-RADS 2026 steht jetzt das Ergebnis der Durchsicht. |
| `medicalSuitabilityProfile` | 0.1.1 | In den FHIR-R4-Mappings ist beschrieben, wie Vorerkrankungen als Belege verknüpft werden. Fundstelle im Whitepaper von Blum et al. 2026 durch die passenderen Stellen ersetzt; Angaben zum litauischen Leitfaden und zum ACR-Datenwörterbuch aktualisiert. |
| `noduleMalignancyProbability` | 0.1.1 | Fassung des MII-Moduls Bildgebung auf 2027.0.0 aktualisiert und die Pfade im openEHR-Archetyp genauer angegeben. Der offene Punkt zu Lung-RADS 2026 ist entschieden. |
| `noduleSizeMeasurement` | 0.1.1 | Hauptziel ist jetzt das seit 2027.0.0 stabile MII-Messprofil, das Profil Radiologische Beobachtung ist Alternative; zulässige Codes sind berichtigt. DICOM-Pfad genauer angegeben; die offenen Punkte zu den Befundcodes und zu Lung-RADS 2026 sind entschieden. |
| `noduleVolumeDoublingTime` | 0.1.1 | Hauptziel ist jetzt das seit 2027.0.0 stabile MII-Messprofil, das Profil Radiologische Beobachtung ist Alternative. DICOM-Pfad für abgeleitete Messwerte berichtigt; der offene Punkt zu Lung-RADS 2026 ist entschieden. |
| `otherTobaccoNicotineProductUse` | 0.1.1 | Fundstelle der S3-Leitlinie zu Rauchen und Tabakabhängigkeit eingegrenzt: Für andere Produkte als Tabak gilt dort nur ein Konsenspunkt; Erfassungshinweis und offener Punkt I3 angepasst. Revision des openEHR-Archetyps aktualisiert. |
| `packYearsCalculated` | 0.1.1 | openEHR-Zuordnung aktualisiert (Revision 2.0.2) und um den Hinweis ergänzt, dass die beiden Felder nur ganze Zahlen aufnehmen. |
| `patientInformationLeafletProvided` | 0.1.1 | Fassungen der Zuordnungen aktualisiert: MII-Basismodul 2027.0.0, MII-Modul Dokument 2027.0.1, KBV-Basisprofile 1.10.0 und ePA MHD 1.2.0; Inhalt unverändert. |
| `priorScreeningImagesAvailability` | 0.1.1 | Adresse und Fundstelle zu ACR Lung-RADS v2022 berichtigt und am Original bestätigt, offener Punkt I6 abgeschlossen. Fassung des MII-Moduls Bildgebung aktualisiert (2027.0.0) und Zuordnung zum europäischen Bildgebungsprofil genauer beschrieben. |
| `pulmonaryNoduleFinding` | 0.1.1 | Zuordnungen an MII Bildgebung 2027.0.0 und MII-Basismodul 2027.0.0 angepasst, überholtes Mapping auf die Ballot-Fassung gelöscht, openEHR-Cluster für die Bildgebung statt für die körperliche Untersuchung eingetragen und Ausschlussregel im IPS-Profil ergänzt. Offener Punkt I6 zur Lung-RADS-Fassung 2026 abgeschlossen. |
| `readerAssessmentCategory` | 0.1.1 | Fassungen der Zuordnungen aktualisiert (MII Bildgebung 2027.0.0, KBV-Basisprofile 1.10.0) und Hinweis ergänzt, dass der lokale Kategoriecode ab 2027.0.0 eine CodeSystem-Adresse braucht. |
| `recommendedControlInterval` | 0.1.1 | Fassungen der Zuordnungen aktualisiert (MII Bildgebung 2027.0.0, ACR Data Dictionary vom 21.12.2026) und openEHR-Zuordnung berichtigt: Ein Abstand in Monaten ist dort als Text möglich. |
| `recommendedManagement` | 0.1.1 | Zuordnungen berichtigt: Im IPS-Profil und im DICOM-Befundbericht kann die Empfehlung auch codiert stehen, der Code DCM 121074 ist zurückgezogen; Fassung MII Bildgebung 2027.0.0 eingetragen. Offener Punkt I6 zur Lung-RADS-Fassung 2026 abgeschlossen. |
| `resultCommunicationToPatient` | 0.1.1 | Hinweis ergänzt, dass das Profil ISiKNachricht aus ISiK Stufe 4 stammt und in de.gematik.isik 5.2.0 und 6.0.0 nicht mehr enthalten ist; Fassung von ePA MHD auf 1.2.0 aktualisiert. |
| `resultTransmissionConsentReferrer` | 0.1.1 | Pfad im IHE-Einwilligungsprofil berichtigt (iData statt rData) und Pflichtangabe zur Regelgrundlage in FHIR R4 Consent ergänzt; Fassung MII Dokument auf 2027.0.1 aktualisiert. |
| `screeningCaseConference` | 0.1.1 | Hinweise zu den Zuordnungen ergänzt: Pflichtfeld category im MII-Profil zur Tumorkonferenz und Ausschluss von detail und reference in FHIR R4 CarePlan; Fassung MII Dokument auf 2027.0.1 aktualisiert. |
| `screeningDataUseConsent` | 0.1.1 | Zuordnungen zum MII-Modul Consent auf die stabile Fassung 2026.0.0 umgestellt, Pflichtangaben in FHIR R4 Consent ergänzt und als IHE-Muster das einfachere Profil consentIntermediate eingetragen. |
| `screeningExaminationType` | 0.1.1 | Hinweis zur MII-Zuordnung berichtigt: Die Extension zur Durchführungsabsicht ist an neun Codes gebunden, nicht nur an die präventive Absicht; Fassung MII Bildgebung auf 2027.0.0 aktualisiert. |
| `screeningInformationConsultation` | 0.1.1 | Fassungen der Zuordnungen aktualisiert: MII-Basismodul 2027.0.0 und KBV-Basisprofile 1.10.0; Inhalt unverändert. |
| `screeningReadingEvent` | 0.1.1 | Zuordnungen auf MII Bildgebung 2027.0.0 aktualisiert und überholtes Mapping auf die Ballot-Fassung gelöscht; das Mapping auf dasselbe Profil deckt beide Fassungen ab. |
| `screeningResultCategory` | 0.1.1 | Zuordnungen berichtigt: Der DICOM-Befundbericht lässt neben Text auch Codes zu, die europäische Extension erlaubt vier Zieltypen, und ab MII Bildgebung 2027.0.0 braucht der lokale Code eine CodeSystem-Adresse. Fassungen aktualisiert. |
| `secondReadingRequest` | 0.1.1 | Fassungsangaben aktualisiert: MII Bildgebung 2027.0.0 und KDL 2026; Zuordnung und Codes unverändert. |
| `smokingInterruptionPeriod` | 0.1.1 | Revision des openEHR-Archetyps zum Tabakrauchen auf 2.0.2 aktualisiert; Inhalt unverändert. |
| `smokingStatusScreening` | 0.1.1 | Revision des openEHR-Archetyps zum Tabakrauchen auf 2.0.2 aktualisiert; Inhalt unverändert. |
| `structuredScreeningReport` | 0.1.1 | Zulässigkeit der beiden Berichtscodes in den MII-ValueSets geklärt und offenen Punkt I5 abgeschlossen. Fassungen der Zuordnungen aktualisiert und DICOM-Zuordnung berichtigt (Text oder Code). |
| `symptomAndLungCancerCareStatus` | 0.1.1 | Zuordnungen auf stabile Fassungen aktualisiert (MII Symptom 2027.0.0, MII-Basismodul 2027.0.0, KBV-Basisprofile 1.10.0, ACR Data Dictionary vom 21.12.2026). Fundstelle im Musterbericht der KV Brandenburg eingegrenzt und offener Punkt I3 abgeschlossen. |
| `tobaccoCessationOfferScreening` | 0.1.1 | IPS-Zuordnung berichtigt: Eine Ablehnung ist dort über Status und Statusgrund abbildbar. Empfehlung 4.7.3.8 der S3-Leitlinie zu Rauchen und Tabakabhängigkeit als Fundstelle ergänzt und Fassungen aktualisiert. |
| `workupOutcome` | 0.1.1 | Fassungen der Zuordnungen aktualisiert (MII-Basismodul 2027.0.0, KBV-Basisprofile 1.10.0, ACR Data Dictionary vom 21.12.2026); Hinweis auf die fehlende Prüfung des US-Registers aus dem offenen Punkt I6 entfernt. |

**Nachsorge** (`elements/follow-up/`, 21 Elemente)

| Element | Version | Änderung |
| --- | --- | --- |
| `abdominalUltrasoundFollowUp` | 0.1.1 | Versionsangabe im Mapping auf MII KDS Bildgebung auf 2027.0.0 aktualisiert; Aussagen unverändert. |
| `brainMriFinding` | 0.2.1 | Mapping auf MII KDS Bildgebung auf 2027.0.0 aktualisiert und ValueSet der Befundcodes ergänzt (zusätzlich Imaging observables); offener Punkt zur Abbildung der Befundkategorien angeglichen. Offener Punkt I1 abgeschlossen: Beide geprüften MII-Profile der Onkologie sind bereits als Mappings eingetragen. |
| `brainMriHighRisk` | 0.1.2 | Versionsangaben in den Mappings auf MII KDS Bildgebung und MII KDS Prozedur (Paket base) auf 2027.0.0 aktualisiert; Aussagen unverändert. |
| `bronchoscopyFollowUp` | 0.1.1 | Versionsangabe im Mapping auf MII KDS Prozedur (Paket base) auf 2027.0.0 aktualisiert; Aussagen unverändert. |
| `chestXRayFollowUp` | 0.1.1 | Versionsangabe im Mapping auf MII KDS Bildgebung auf 2027.0.0 aktualisiert; Aussagen unverändert. |
| `ctAbdomenFollowUp` | 0.1.1 | Versionsangaben in den Mappings auf MII KDS Bildgebung und MII KDS Prozedur (Paket base) auf 2027.0.0 aktualisiert; Aussagen unverändert. |
| `ctThoraxFinding` | 0.2.1 | Mapping auf MII KDS Bildgebung auf 2027.0.0 aktualisiert und ValueSet der Befundcodes ergänzt (zusätzlich Imaging observables). Offener Punkt I1 berichtigt: Das MII-Profil Onkologie Verlauf ist bereits als Mapping eingetragen; offen bleiben die Abbildungsregeln. |
| `ctThoraxScan` | 0.1.3 | Versionsangaben in den Mappings auf MII KDS Bildgebung und MII KDS Prozedur (Paket base) auf 2027.0.0 aktualisiert; Aussagen unverändert. |
| `distressThermometerScore` | 0.2.1 | Leitlinienbeleg auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt; Empfehlung, Tabelle und Seite unverändert. |
| `dlcoPercentPredicted` | 0.1.2 | Mapping auf das stabile MII-Modul Lungenfunktion 2027.0.0 umgestellt (neue Canonical, festes Muster der Komponente, partOf); Notiz zum FHIR-R4-Mapping und offener Punkt angeglichen. |
| `ecogPerformanceStatus` | 0.1.3 | Leitlinienbeleg und offener Punkt zum Trigger auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt; Empfehlung, Tabelle und Seite unverändert. |
| `fev1PercentPredicted` | 0.1.2 | Mapping auf das stabile MII-Modul Lungenfunktion 2027.0.0 umgestellt (neue Canonical, partOf) und berichtigt: Die Komponente verlangt dort SNOMED CT 313223002, LOINC ist nur zusätzlich möglich. Notiz zum FHIR-R4-Mapping und offener Punkt angeglichen. |
| `firstFollowUpVisitDate` | 0.1.2 | Versionsangabe im Mapping auf MII KDS Fall (Paket base) auf 2027.0.0 aktualisiert; Aussagen unverändert. |
| `followUpHistoryFinding` | 0.1.1 | Mapping auf das stabile MII-Modul Symptom 2027.0.0 aktualisiert; offener Punkt zur Darstellung der Symptome um das Beispiel für einen verneinten Befund ergänzt. |
| `followUpVisitDate` | 0.1.1 | Versionsangabe im Mapping auf MII KDS Fall (Paket base) auf 2027.0.0 aktualisiert; Aussagen unverändert. |
| `laboratoryTestFollowUp` | 0.1.1 | Mapping auf MII KDS Laborbefund 2027.0.1 umgestellt und berichtigt: Bindung am Slice code.coding:loinc, Kategorie nur noch laboratory, effective[x] auch als Period; Hinweis zum Wertebereich angeglichen. |
| `petCtFollowUp` | 0.1.1 | Versionsangaben in den Mappings auf MII KDS Bildgebung und MII KDS Prozedur (Paket base) auf 2027.0.0 aktualisiert; Aussagen unverändert. |
| `postTherapyComplication` | 0.1.2 | Mapping auf MII KDS Diagnose (Paket base) auf 2027.0.0 umgestellt und berichtigt: Die auslösende Therapie ist dort über extension:Ursache abbildbar, onset[x] erlaubt auch Range. Offener Punkt zur auslösenden Therapie angeglichen. |
| `pulmonaryFunctionTest` | 0.1.2 | Mappings auf das stabile MII-Modul Lungenfunktion 2027.0.0 (neue Canonicals) und MII KDS Prozedur im Paket base 2027.0.0 umgestellt; offener Punkt zu den Prozedurcodes angeglichen. Verweis auf einen nicht vorhandenen offenen Punkt in I1 entfernt. |
| `survivorshipCarePlan` | 0.1.2 | Versionsangabe im Mapping auf MII KDS Dokument auf 2027.0.1 aktualisiert; Aussagen unverändert. |
| `tobaccoCessationCounselling` | 0.1.3 | Versionsangabe im Mapping auf MII KDS Prozedur (Paket base) auf 2027.0.0 aktualisiert; Aussagen unverändert. |

**Surveillance** (`elements/surveillance/`, 12 Elemente)

| Element | Version | Änderung |
| --- | --- | --- |
| `brainMriUnderTherapy` | 0.2.1 | Mappings auf die MII-Basismodule 2027.0.0 und MII Bildgebung 2027.0.0 aktualisiert; Hinweis auf die im OPS-ValueSet enthaltenen Jahrgänge ergänzt. |
| `consultationModality` | 0.1.1 | Encounter-Mapping auf die MII-Basismodule 2027.0.0 aktualisiert. |
| `earlyPalliativeReferral` | 0.1.2 | Drei Fundstellen auf die S3-Leitlinie Palliativmedizin 3.1 umgestellt und die Evidenzskala der Empf. 5.7 berichtigt (Oxford 2011 statt SIGN). In der Definition ändert sich nur die Versionsangabe. |
| `immuneRelatedAdverseEvent` | 0.1.2 | Diagnose-Mapping auf die MII-Basismodule 2027.0.0 aktualisiert. |
| `laboratoryPanelSurveillance` | 0.1.1 | Mapping auf MII Laborbefund 2027.0.1 aktualisiert; als Kategorie verlangt das Profil dort nur noch v2-0074 LAB. Verweis berichtigt: baselineLaboratoryPanel ist kein Entwurf mehr, sondern ein Element des Katalogs. |
| `postInductionEvaluationDate` | 0.1.1 | Encounter-Mapping auf die MII-Basismodule 2027.0.0 aktualisiert. |
| `qolEortcQlqC30` | 0.2.1 | Fundstelle Tab. 9 auf die S3-Leitlinie Palliativmedizin 3.1 umgestellt (jetzt S. 157). |
| `recistResponse` | 0.2.1 | OMOP-Mapping um den Stand der neuesten Fassung CDM v5.5 ergänzt. |
| `restagingImagingDate` | 0.1.2 | Mappings auf die MII-Basismodule 2027.0.0 und MII Bildgebung 2027.0.0 aktualisiert; Hinweis auf die im OPS-ValueSet enthaltenen Jahrgänge ergänzt. |
| `surveillanceVisit` | 0.1.1 | Encounter-Mapping auf die MII-Basismodule 2027.0.0 aktualisiert. |
| `systemicTherapyRegimen` | 0.1.2 | Seitenangabe der Empf. 9.19 der S3-Leitlinie Lungenkarzinom berichtigt (S. 431). |
| `weightChangePercent` | 0.1.2 | Aussage zum fehlenden nationalen Profil auf die MII-Basismodule 2027.0.0 bezogen. |

**Palliativ** (`elements/palliative/`, 20 Elemente)

| Element | Version | Änderung |
| --- | --- | --- |
| `advanceCarePlanning` | 0.1.2 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt, Seiten angepasst; Evidenzskala zu Empf. 6.11 und 6.14 auf Oxford 2011 berichtigt. MII-Basismodul im Mapping auf 2027.0.0 aktualisiert. |
| `advanceDirectiveDocument` | 0.1.2 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt, Seiten angepasst. MII KDS Dokument im Mapping auf 2027.0.1 aktualisiert. |
| `anxietyHadsScore` | 0.2.1 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt, Seiten angepasst. |
| `caregiverBurden` | 0.1.2 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt (Fundstelle und Zeitplan), Seite angepasst. |
| `caregiverBurdenScore` | 0.2.1 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt (Fundstelle und Zeitplan), Seite angepasst. |
| `complexityLevel` | 0.1.2 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt; Evidenzskala zu Empf. 5.7 auf Oxford 2011 berichtigt. MII-Basismodule in der Mapping-Notiz auf 2027.0.0 aktualisiert. Stand der KDL im offenen Punkt auf 2026 gesetzt. |
| `dyingPhaseDiagnosed` | 0.1.2 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt (Fundstellen und Zeitplan), Seiten angepasst. MII-Basismodul in der Mapping-Notiz auf 2027.0.0 aktualisiert. |
| `dyspneaIntensityNrs` | 0.2.1 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt, Seiten angepasst. |
| `functionalStatus` | 0.1.2 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt. Mapping auf das MII-Profil für Assessments der Funktionsfähigkeit (Modul Symptom 2027.0.0) ergänzt, Notiz zum FHIR-R4-Mapping angepasst. |
| `illnessPhase` | 0.1.2 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt. MII-Basismodule in der Mapping-Notiz auf 2027.0.0 aktualisiert. |
| `opioidDailyOmme` | 0.1.2 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt, Seiten angepasst. |
| `painIntensityNrs` | 0.1.2 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt, Seiten angepasst. |
| `painType` | 0.2.1 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt, Seiten angepasst. Im Mapping MII-Basismodul auf 2027.0.0 aktualisiert; das Modul Symptom 2027.0.0 ist als Alternative jetzt stabil. |
| `palliativeCareTier` | 0.1.2 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt; Evidenzskala zu Empf. 5.7 auf Oxford 2011 berichtigt. MII-Basismodule in der Mapping-Notiz auf 2027.0.0 aktualisiert. |
| `phq9DepressionScore` | 0.1.2 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt, Seiten angepasst. Im offenen Punkt ist ein Kapitel berichtigt und ein wörtliches Zitat durch eigene Worte ersetzt. |
| `qualityOfLifeScore` | 0.1.1 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt, Seite zu Tab. 9 angepasst. Der Verweis auf das Glossar im offenen Punkt ist an dessen heutigen Stand angepasst. |
| `spiritualNeedsAssessment` | 0.2.1 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt, Seiten angepasst; Evidenzskala zu Empf. 19.3 auf Oxford 2011 berichtigt. MII-Basismodul im Mapping auf 2027.0.0 aktualisiert. |
| `symptomAssessmentInstrument` | 0.1.2 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt. |
| `treatmentDecisionDocumentation` | 0.1.1 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt, Seiten angepasst. Mapping-Notizen auf ePA MHD Service 1.2.0 (weitere LOINC-Codes, Einstellen, Aktualisieren und Löschen) und MII KDS Dokument 2027.0.1 aktualisiert. |
| `wishToDie` | 0.1.2 | Leitlinienbezug auf S3-LL Palliativmedizin 3.1 (Dezember 2026) umgestellt, Seite und Abbildungsnummer angepasst; Evidenzskala zu Empf. 20.3 auf Oxford 2011 berichtigt. |

**Hausärztliche Versorgung** (`elements/primary-care/`, 24 Elemente)

| Element | Version | Änderung |
| --- | --- | --- |
| `acuteIntercurrentIllness` | 0.1.1 | Versionsangabe im Mapping auf MII KDS Diagnose auf base 2027.0.0 aktualisiert; Ziel und Pfad unverändert. |
| `administrativeGender` | 0.1.1 | Versionsangabe im Mapping auf MII KDS Person auf base 2027.0.0 aktualisiert; Ziel und Pfad unverändert. |
| `birthYear` | 0.1.1 | Versionsangabe im Mapping auf MII KDS Person auf base 2027.0.0 aktualisiert; Ziel und Pfad unverändert. |
| `cancerDiagnosis` | 0.1.1 | Versionsangabe im Mapping auf MII KDS Diagnose auf base 2027.0.0 aktualisiert; Ziel und Pfad unverändert. |
| `cancerTreatmentHistory` | 0.1.1 | Versionsangabe im Mapping auf MII KDS Prozedur auf base 2027.0.0 aktualisiert; Ziel und Pfad unverändert. |
| `comorbidity` | 0.1.2 | Versionsangaben zu MII KDS Diagnose im Mapping und im Hinweis zur Werteliste auf base 2027.0.0 aktualisiert; Ziel, Pfad und Bindung unverändert. |
| `currentMedicationPlan` | 0.1.1 | Paketangaben in den Mappings aktualisiert: Das Profil emp-medication-request liegt seit 1.4.0 im Paket de.gematik.epa, die Operationen bleiben in de.gematik.epa.medication; Modul Medikation jetzt 2027.0.0. |
| `diagnosticReportDocument` | 0.1.2 | Notiz zum ePA MHD Service auf 1.2.0 berichtigt (jetzt auch Einstellen, Aktualisieren und Löschen); Versionsangaben zu den MII-Modulen Dokument (2027.0.1) und Bildgebung (2027.0.0) aktualisiert. |
| `dischargeOrVisitReport` | 0.1.1 | Notiz zum ePA MHD Service auf 1.2.0 berichtigt (jetzt auch Einstellen, Aktualisieren und Löschen); Arztbrief Plus auf Version 3.15 mit neuer Adresse aktualisiert. |
| `immunizationStatus` | 0.1.1 | COVID-19-Indikation der STIKO nach Epid Bull 28/2026 nachgeführt (jährlich bei malignen neoplastischen Krankheiten, ohne den Zusatz „aktiv“); Fundstelle und offener Punkt I1 angepasst. |
| `laboratoryResultsReport` | 0.1.1 | Versionsangabe im Mapping auf MII KDS Laborbefund auf 2027.0.1 aktualisiert; Ziel und Pfad unverändert. |
| `lastPracticeContactDate` | 0.1.1 | Versionsangabe im Mapping auf MII KDS Fall auf base 2027.0.0 aktualisiert; Ziel und Pfad unverändert. |
| `mentalHealthStatus` | 0.1.1 | Fundstellen der S3-Leitlinie Palliativmedizin auf Fassung 3.1 (Dezember 2026) mit neuen Seitenzahlen umgestellt; Versionsangabe im offenen Punkt I2 nachgezogen. |
| `ongoingSupportiveServices` | 0.1.1 | Fundstelle der S3-Leitlinie Palliativmedizin auf Fassung 3.1 (Dezember 2026) umgestellt; Seite unverändert. |
| `patientContactMasterData` | 0.1.1 | Versionsangaben zu MII KDS Person (base 2027.0.0) und zum MII-Modul Soziodemographie (2027.0.0) in den Mappings aktualisiert; Ziele und Pfade unverändert. |
| `patientGoalsAndPreferences` | 0.1.1 | Fundstelle der S3-Leitlinie Palliativmedizin auf Fassung 3.1 (Dezember 2026) mit neuen Seitenzahlen umgestellt. |
| `patientName` | 0.1.1 | Versionsangabe im Mapping auf MII KDS Person auf base 2027.0.0 aktualisiert; Ziel und Pfad unverändert. |
| `reasonForEncounter` | 0.1.1 | Versionsangabe im Mapping auf MII KDS Fall auf base 2027.0.0 aktualisiert; Ziel und Pfad unverändert. |
| `recommendationsForPrimaryCare` | 0.1.1 | Mapping auf den Arztbrief Plus von Version 3.12 auf 3.15 mit neuer Adresse aktualisiert; Sektion und Code unverändert. |
| `responsiblePrimaryCarePhysician` | 0.1.1 | Versionsangabe im Mapping auf MII KDS Person auf base 2027.0.0 aktualisiert; Ziel und Pfad unverändert. |
| `socialSituation` | 0.1.1 | Mappings auf das MII-Modul Soziodemographie an das Release 2027.0.0 angepasst (neuer Code der Betreuungssituation, Versionsangaben, offener Punkt I2); Fundstelle der S3-Leitlinie Palliativmedizin auf Fassung 3.1 umgestellt. |
| `standardizedAssessmentScore` | 0.1.1 | Fundstellen der S3-Leitlinie Palliativmedizin auf Fassung 3.1 (Dezember 2026) mit neuen Seitenzahlen umgestellt. |
| `treatmentSideEffectOrComplication` | 0.1.1 | Versionsangabe im Mapping auf MII KDS Diagnose auf base 2027.0.0 aktualisiert; offener Punkt I3 berichtigt, weil das Profil die auslösende Therapie jetzt über extension:Ursache abbildet. |
| `tumorBoardDecision` | 0.1.2 | Versionsangabe im Mapping auf MII Dokument auf 2027.0.1 aktualisiert; Ziel und Pfad unverändert. |

### 37.5 Entscheidungen, bei denen der Vorschlag Spielraum ließ

- **Messwerte in der Bildgebung** (`noduleSizeMeasurement`, `noduleVolumeDoublingTime`): Hauptziel ist jetzt das seit 2027.0.0 stabile
  MII-Profil Radiologische Messung; die Radiologische Beobachtung bleibt Alternative und bei 2026.0.0 das einzige Ziel.
- **Lungenfunktion** (`fev1PercentPredicted`, `dlcoPercentPredicted`): Das FHIR-R4-Mapping bleibt neben dem stabilen MII-Modul bestehen.
  Ob der Wert als Komponente oder als eigene Observation geführt wird, bleibt offener Punkt.
- **Neue Mappings:** `presentingSymptom` und `functionalStatus` (MII-Modul Symptom), `initialChestImagingFinding` (MII-Modul Bildgebung),
  `baselineLaboratoryPanel` (MII-Modul Labor).
- **Entfernte Mappings:** je ein Eintrag in `pulmonaryNoduleFinding` und `screeningReadingEvent`, der nur die Ballot-Fassung
  beschrieb; der Eintrag auf dasselbe Profil deckt beide Fassungen ab.
- **`resultCommunicationToPatient`:** Das Mapping auf ISiKNachricht bleibt, gekennzeichnet als Profil aus ISiK Stufe 4, das in
  de.gematik.isik 5.2.0 und 6.0.0 nicht mehr enthalten ist.
- **`otherTobaccoNicotineProductUse`:** Empfehlungsgrad A bleibt; die Fundstelle sagt jetzt, dass er für Tabak gilt und verwandte Produkte
  nur ein Konsenspunkt nennt. Das Schema hat keinen eigenen Wert für klinische Konsenspunkte.
- **RadLex:** Die Angabe „RadLex 4.2“ bleibt, sie nennt den Stand der Zuordnung.
- **Ältere Fehler, gesondert freigegeben:** `laboratoryPanelSurveillance` nannte `baselineLaboratoryPanel` noch „Entwurf“;
  I1 in `pulmonaryFunctionTest` verwies auf einen offenen Punkt, den es nicht gibt; I1 in `ctThoraxFinding` fragte nach einem Mapping, das
  schon eingetragen ist. I1 in `brainMriFinding` ist aus demselben Grund abgeschlossen; die Abbildungsregel für oBDS 17.5 bleibt dort unter I2 offen.

### 37.6 Prüfergebnisse

| Prüfung | Ergebnis |
| --- | --- |
| `scripts/validate.py` | 175 von 175 Elementen gültig |
| Feldvergleich alt/neu, maschinell | Codings, Datentypen, Kardinalitäten, Bindungen und Empfehlungsgrade in allen 129 Elementen unverändert; sieben Definitionen nennen nur die neue Leitlinienfassung; frühere Einträge der Versionsgeschichte unverändert |
| Mapping-Pfade gegen die FHIR-Pakete | 429 der 544 Mappings maschinell geprüft; keine neue Auffälligkeit gegenüber dem Stand vor der Änderung |
| Neu genannte Codes | SNOMED CT und LOINC am MII TermServ und an tx.fhir.de gültig, Namen gleich; DICOM 126011 und 121074 am MII TermServ und an tx.fhir.org (tx.fhir.de führt das System nicht) |
| S3-LL Palliativmedizin 3.1 | Titelseite, Gültigkeit (Kap. 2.1.3) und alle zitierten Kapitel und Empfehlungen am PDF bestätigt |
| Lizenz und Datenschutz (`scripts/check-license-privacy.py`) | keine neuen Meldungen |
| Zenodo-Metadaten, Agent-Skills, generierte Sichten | ohne Befund |
| Unabhängige Gegenprüfung (sechs KI-Agenten) | 22 Punkte (2 mittel, 20 gering), keiner mit hoher Schwere, alle behoben; vier davon waren ältere Fehler, siehe 37.5 |

### 37.7 Offen

- **Klinische Review** aller Elemente; 460 offene Punkte stehen in den Elementen.
- **Nicht prüfbar** (Bot-Schutz, Anmeldung oder Wartung der Anbieter): Status der S3-LL Tabakentwöhnung im AWMF-Register; BfS-Bewertung in der
  Fassung 2023 samt Nummer; Volltext Klein et al. 2026; Volltexte zu `drg-dgp-dgt-ldct-2024`; mögliche Version 4 von NHS England; OMOP-Concept-IDs (Athena);
  Inhalt von RadLex 4.3 und 4.4; einzelne IHE-Codes in den ePA-Wertelisten; die ENCR-Empfehlung nur im Sammelband der IARC gelesen.
- **Register:** Die Kennung `acr-lcsr-dictionary-2026-05` trägt noch das alte Datum; der Eintrag nennt den Stand 21.12.2026. Kein Element zitiert sie.
- **KFE-RL:** Fassung, Adresse und Seiten nach dem 01.01.2027 anpassen; Hinweis steht im Register.
- **OPS 2027:** Die MII-Wertelisten führen Jahrgänge nur bis 2026.
- **V-Lung-RADS:** Umstellung auf die ACR-Fassung 2026 erst, wenn die S3-Leitlinie sie übernimmt (`lungRadsCategory`).
- **Entwürfe** in `docs/screening/entwuerfe/` und das Dossier sind Arbeitsstände und wurden nicht nachgezogen.

### 37.8 Zenodo: Rechteangaben zu `v0.3.0-rc.1`

Auftrag der Maintainer:in vom 2026-12-25; angemeldet hat sich die Maintainer:in selbst, die Eingabe über die Weboberfläche führte die
Hauptsitzung aus. Zum Eintrag 25619458 (DOI 10.5281/zenodo.25619458) kamen unter „Licenses“ drei Angaben hinzu, wie beim Eintrag
25485290 (`v0.2.0-rc.1`): Apache-2.0, CC BY-ND 4.0 und „Third-party terminology content – see NOTICE.md“ mit Link auf die `NOTICE.md`
des Tags `v0.3.0-rc.1`. Vor dem Veröffentlichen mit dem öffentlichen Stand verglichen: keine andere Angabe geändert. Danach ohne
Anmeldung über die Zenodo-API bestätigt; Archivdatei und DOI unverändert. Die Checkliste in `docs/releases/v0.3.0-rc.1.md` ist nachgezogen.

## 38 Abnahmeverfahren vorgeschlagen: Beschreibung, Excel-Mappe, Skripte (2026-12-25)

Auftrag der Maintainer:in vom 2026-12-25: ein einfaches, wenig förmliches Abnahmeverfahren vorschlagen und Methoden sowie Kriterien recherchieren; nach Vorlage
des Entwurfs die Freigabe „Ja, einreichen“ für einen Pull Request gegen `dev`. **Kein Datenelement und kein Status wurde geändert.**

| Datei | Inhalt |
| --- | --- |
| `docs/acceptance-procedure.md` | Ablauf, Kriterien, Regeln, Stellen, Methodenvergleich, Befehle; als Vorschlag gekennzeichnet |
| `templates/datenelement-abnahme.xlsx` | Gesamtdatei mit 175 Elementen in sechs Phasenblättern; Katalogstand `fd5fd9f` |
| `templates/acceptance/config.yaml`, `questions.yaml` | Stellen, Themen, Namen der Pfadmodelle, Texte; Fragen zu 137 Elementen, abgeleitet aus offenen Punkten (`issues`) |
| `scripts/build-acceptance-workbook.py`, `merge-acceptance-workbooks.py`, `_acceptance.py` | Mappe und Kopien erzeugen, Rückmeldungen zusammenführen |
| `README.md`, `templates/README.md`, `requirements.txt`, `.gitattributes` | Verweise und Kommentare nachgezogen |

**Auf Nachfrage der Maintainer:in ergänzt:** Spalte „Schritt im Pfadmodell“ aus `care_process.pathway_refs`.

**An die Pfadschritte aus §39 angepasst** (Freigabe „Ja, anpassen“, 2026-12-25): `dev` übernommen, §38 vor §39 eingeordnet und die Mappe mit dem Katalogstand
`fd5fd9f` neu erzeugt. 165 von 175 Elementen zeigen jetzt einen Schritt, vorher 56. Bei den übrigen zehn steht „kein Schritt hinterlegt“ statt „noch nicht
zugeordnet“, weil sie geprüft sind und kein Schritt passt. Schritte aus anderen Modellen tragen deren deutschen Namen in Klammern; ohne diese Änderung
hätte bei 65 Elementen ein Dateiname in der Mappe gestanden. Eine Gegenprüfung durch zwei KI-Agenten fand keinen Fehler in den Schritten, aber vier
kleinere Punkte: Erklärung im Blatt „Start“, knappe Zeilenhöhen, das Fachwort „Lane“ in der Anzeige und ein ersatzlos gestrichener Punkt in §39.6;
alle behoben.

**Geprüft:** alle 175 Elemente genau einmal enthalten, Bezeichnung und Definition wortgleich mit dem YAML; Durchlauf mit sieben ausgefüllten Kopien; Abbruch ohne
Schreiben bei falscher, doppelter, unlesbarer oder schon verwendeter Datei; unabhängige Gegenprüfung durch drei KI-Agenten mit 26 Befunden (zwei schwer: Rückmeldungen
konnten beim Zusammenführen still verloren gehen oder unter einer geänderten Frage landen), alle behoben bis auf den Eintrag in `AI_USAGE.md`; Nachprüfung durch zwei weitere Agenten mit acht kleineren Befunden, ebenfalls behoben; keine Personennamen, E-Mail-Adressen oder lokalen Pfade in den Dateien. Mit LibreOffice geprüft,
nicht mit Microsoft Excel.

**Offen:** Zuordnung der Stellen, Fristen, Wirkung auf den Status, Benennung von PRAXIS und PALL, Probelauf, klinische Prüfung der Pfadschritte, Eintrag in `AI_USAGE.md`
(nur nach Zustimmung der Maintainer:in).

## 39 Schritte der Pfadmodelle bei 109 Datenelementen eingetragen (2026-12-25)

Auftrag der Maintainer:in vom 2026-12-25: den 119 Datenelementen ohne `care_process.pathway_refs` die passenden Schritte der BPMN-Modelle
zuordnen und zur Freigabe vorlegen. Die Vorschläge lagen je Element mit Begründung und Einschätzung vor; Freigabe am selben Tag für alle
109 Vorschläge („Ja, alle eintragen“). Die neuen Texte zweier offener Punkte (39.3) wurden danach mit Wortlaut vorgelegt und am selben Tag
eigens freigegeben („Ja, berichtigen“). Git- und GitHub-Schritte führte die Hauptsitzung in diesem Auftrag aus (Claude Code, Opus 5.6).
§38 gehört zum Vorschlag für das Abnahmeverfahren und liegt in einem eigenen Pull Request.

### 39.1 Vorgehen

1. **Quelle:** acht der neun Pfadmodelle aus `mihub-lung-cancer-pathway`, `v0.7.0-rc.3` (Commit `288f678`), am 2026-12-25 die neueste
   Fassung. Nicht einbezogen ist der Studieneinschluss, weil er nur Teilnehmende eines Forschungsprogramms betrifft. Ausgewertet
   wurden Beschriftungen, Rollen, Reihenfolge, Verzweigungen, Anmerkungen und die Dokumente an den Schritten.
2. **Vorhandene Verweise:** Die 130 Verweise der übrigen 56 Elemente zeigen alle auf vorhandene Schritte. Bei zehn weicht nur die
   Schreibweise oder ein erklärender Zusatz der Beschriftung ab; nichts geändert.
3. **Zuordnung** in zwei unabhängigen Durchgängen durch KI-Agenten, danach zwei Prüfrunden gegen Definition, Auslöser, Rolle und
   Modellablauf. Eine klinische Prüfung hat nicht stattgefunden.
4. **Regeln:** höchstens vier Schritte je Element, der wichtigste zuerst; Verzweigungen nur, wenn sie über die Angabe entscheiden;
   bei Untersuchungen Durchführung und Anforderung. Passt kein Schritt, bleibt das Element ohne Verweis.

### 39.2 Ergebnis

| Phase | Elemente | sicher | wahrscheinlich | grob | ohne Schritt |
| --- | --- | --- | --- | --- | --- |
| Früherkennung | 7 | 0 | 3 | 1 | 3 |
| Nachsorge | 34 | 25 | 8 | 1 | 0 |
| Verlaufskontrolle Stadium IV | 20 | 5 | 4 | 10 | 1 |
| Palliativversorgung | 20 | 15 | 4 | 1 | 0 |
| Hausärztliche Versorgung | 38 | 16 | 10 | 6 | 6 |
| **Summe** | **119** | **61** | **29** | **19** | **10** |

- **sicher:** Beschriftung, Anmerkung oder Dokument am wichtigsten Schritt nennt die Angabe oder genau diese Tätigkeit.
- **wahrscheinlich:** Die Angabe gehört fachlich üblicherweise zu dem Schritt, wird dort aber nicht genannt.
- **grob:** Nur ein weiter Sammelschritt passt, oder ein wesentlicher Teil der Angabe selbst hat keinen Schritt (zum Beispiel Arztbriefe nach
  ambulanten Vorstellungen).

Maßgeblich ist der wichtigste Schritt. Fehlen daneben nur einzelne Situationen, steht das in der Begründung. Nennt der Schritt ein Verfahren
nur allgemein (CT, MRT, Sonografie), gilt es als genannt, wenn das Modell die Körperregion an einem anderen Schritt angibt.

Damit haben 165 von 175 Elementen einen Verweis, zusammen 356 Verweise (vorher 56 Elemente mit 130 Verweisen).

### 39.3 Änderungen

| Datei | Änderung |
| --- | --- |
| 109 Dateien unter `elements/` | `care_process.pathway_refs` ergänzt (226 Verweise), Eintrag in `provenance.history`. 34 Elemente erhalten eine neue Patch-Version; 75 hatten seit `v0.3.0-rc.1` schon eine, dort kommt nur ein Eintrag hinzu (`howto-add-element.md` §C) |
| `elements/screening/invasiveWorkupProcedure.yaml` | zusätzlich offener Punkt I1: Der letzte Halbsatz nennt jetzt den Verweis auf den Diagnostikpfad statt eines fehlenden Verweises |
| `elements/screening/screeningCaseConference.yaml` | nur offener Punkt I5: Grund für den fehlenden Verweis ist jetzt, dass die Modelle keine Fallkonferenz zum Befund der Früherkennung zeigen, nicht mehr ein fehlender Rückweg. Eintrag in der Versionsgeschichte, Version bleibt 0.1.1 |
| `elements/screening/workupOutcome.yaml` | zusätzlich offener Punkt I2: nennt jetzt die Nachricht vom Tumorboard an die zuweisende Einrichtung (Diagnostikpfad) statt eines fehlenden Weges; eine eigene Rückmeldung an die Früherkennung fehlt weiterhin. Version bleibt 0.1.1 |
| `catalog/data-dictionary.csv`, `.md` | neu erzeugt (Versionsnummern) |
| `README.md`, `docs/methodology.md`, `docs/schema-2.0-migration.md` | Zahl der Elemente mit Verweis, Eintrag im Iterationsprotokoll, überholte Aussage „noch nicht befüllt“ ersetzt |

Beschriftungen folgen dem Modell; Trennstriche aus dem Layout und ein Schreibfehler („Anbebot“) sind bereinigt, gleichnamige Schritte tragen
einen Zusatz.

### 39.4 Zuordnung je Element

„neu“ kennzeichnet eine in diesem Schritt erhöhte Version. Quelle ist bei allen Zeilen das genannte Pfadmodell, Datum 2026-12-25.

**Früherkennung** (`elements/screening/`, 7 Elemente, 4 mit Schritt)

| Element | Version | Zugeordnete Schritte (Modell) | Einschätzung | Begründung |
| --- | --- | --- | --- | --- |
| `decisionAidResponse` | unverändert | — | ohne Schritt | Die Person füllt die Entscheidungshilfe freiwillig selbst aus, vor oder nach dem Gespräch in der Praxis. Dafür zeigt das Modell auf ihrer Seite keinen Schritt; das Aufklärungsgespräch selbst führt die Praxis. Lücke im Modell: Es fehlt ein Schritt bei der versicherten Person, an dem sie die Entscheidungshilfe vor oder nach dem Aufklärungsgespräch ausfüllt. |
| `invasiveWorkupProcedure` | 0.1.1 | Gewebeentnahme durchführen, Lane Pneumologie (Diagnostik); Gewebeentnahme durchführen, Lane Radiologie (Diagnostik) | grob | Das Früherkennungsmodell endet vor dem Eingriff. Im Diagnostikpfad führen Pneumologie und Radiologie die Gewebeentnahme durch; eine Operation zur Abklärung ist dort nicht abgebildet. Lücke im Modell: Im Diagnostikpfad fehlt ein Schritt für die diagnostische Operation durch die Thoraxchirurgie. |
| `participantExperienceFeedback` | unverändert | — | ohne Schritt | Nach der Mitteilung des Ergebnisses sieht das Modell keine Befragung der Teilnehmenden vor. Schritte mit dem Wort „Rückmeldung“ betreffen den Befund oder die Teilnahme, nicht das Erleben der Früherkennung. Lücke im Modell: Es fehlt ein freiwilliger Schritt bei der versicherten Person, an dem sie nach der Besprechung des Ergebnisses die Früherkennung bewertet. |
| `screeningCaseConference` | 0.1.1 | — | ohne Schritt | Für eine Fallkonferenz zu Befunden der Früherkennung zeigen die Modelle keinen eigenen Schritt. Ein Tumorboard vor Beginn der Abklärung ist nur für die Region Cottbus eingezeichnet, sonst folgt es erst nach den Untersuchungen. Lücke im Modell: Es fehlt eine Fallkonferenz vor Beginn der Abklärung für alle Regionen, mit Bezug zum Befund der Früherkennung. |
| `screeningDataUseConsent` | 0.1.1 | Aufklärungsgespräch (§2 Abs.1 Nr.4) (Früherkennung); Aufklärung Niedrigdosis-CT durchführen (Früherkennung) | wahrscheinlich | Die Einwilligung wird beim Aufklärungsgespräch in der Praxis oder bei der Aufklärung vor der CT eingeholt. Beide Schritte nennen sie nicht; der vorhandene Einwilligungsschritt gilt nur für die Übermittlung des Befunds. Lücke im Modell: Es fehlt ein Schritt zum Einholen und Widerrufen der Einwilligungen in zentrale Speicherung, Registerabgleich und Forschung. |
| `screeningEpisode` | 0.1.1 (neu) | Zulässigkeitsvoraussetzungen prüfen (§2) (Früherkennung); Teilnahme nicht möglich (Früherkennung); Keine Teilnahme (Entscheidung dokumentiert) (Früherkennung) | wahrscheinlich | Die Teilnahme beginnt mit der Prüfung der Voraussetzungen; sie endet, wenn diese fehlen oder die Person ablehnt. Ein weiteres Ende im Modell, der Übergang in die Abklärung, ist nicht zugeordnet. Ein Aussetzen der Teilnahme zeigt das Modell nicht. Lücke im Modell: Es fehlt ein Schritt, an dem die Teilnahme ausgesetzt oder nach mehreren Runden aus anderen Gründen beendet wird. |
| `workupOutcome` | 0.1.1 | Patient:in im Lungentumorboard besprechen (nach den Untersuchungen) (Diagnostik); Lungenkarzinom gesichert? (Gesamtpfad) | wahrscheinlich | Das Tumorboard bespricht die Befunde der Abklärung und hält die Diagnose im Bericht fest; danach fragt der Gesamtpfad, ob Lungenkrebs gesichert ist. Ergebnisse wie „ungeklärt“ oder „nicht erfolgt“ sieht er nicht vor. Lücke im Modell: Das Tumorboard benachrichtigt nur allgemein die zuweisende Einrichtung; eine Rückmeldung des Ergebnisses an die Praxis der Früherkennung ist nicht eigens gezeigt. |

**Nachsorge** (`elements/follow-up/`, 34 Elemente, 34 mit Schritt)

| Element | Version | Zugeordnete Schritte (Modell) | Einschätzung | Begründung |
| --- | --- | --- | --- | --- |
| `abdominalUltrasoundFollowUp` | 0.1.1 | Diagnostik durchführen und befunden (Nachsorge); Bildgebung anfordern (Nachsorge) | sicher | Die Praxis fordert die Sonografie als Bildgebung an, die mitbehandelnden Einrichtungen führen sie durch und befunden sie. Schallt die Praxis selbst, zeigt das Modell dafür keinen eigenen Schritt. |
| `brainMetastasisRiskProfile` | 0.1.1 (neu) | Entlassungsgespräch durchführen (nach Ende der Therapie) (Gesamtpfad); Untersuchungsumfang bestimmen (Nachsorge); Thorax-Onkologisches Tumorboard durchführen (Behandlung) | wahrscheinlich | Das Risiko wird mit dem Nachsorgeplan eingestuft, der beim Entlassungsgespräch entsteht, und bestimmt später mit, ob ein Schädel-MRT vorgesehen wird. Die Einstufung selbst zeigt kein Schritt; das Tumorboard steht für die gemeinsame Festlegung. Lücke im Modell: Im Modell fehlt ein Schritt, in dem das Risiko für Hirnmetastasen eingestuft wird. |
| `brainMriFinding` | 0.2.1 | Diagnostik durchführen und befunden (Nachsorge); radiologische Verlaufskontrolle durchführen (Behandlung); Bildgebung auffällig? (Nachsorge) | sicher | Der Befund entsteht, wenn die Radiologie das MRT auswertet, in der Nachsorge ebenso wie bei der Verlaufskontrolle unter Therapie. In der Nachsorge entscheidet er mit darüber, ob weiter abgeklärt wird. |
| `brainMriHighRisk` | 0.1.2 | Diagnostik durchführen und befunden (Nachsorge); Bildgebung anfordern (Nachsorge); Symptombezogene Diagnostik anfordern (Nachsorge) | sicher | Das MRT wird am geplanten Termin oder wegen neuer Beschwerden angefordert; das Datum entsteht bei der Durchführung in der Radiologie. Das MRT vor einer erwogenen Operation beim kleinzelligen Karzinom zeigt das Modell nicht eigens. |
| `bronchoscopyFollowUp` | 0.1.1 | Diagnostik durchführen und befunden (Nachsorge); Symptombezogene Diagnostik anfordern (Nachsorge); Bestätigungsdiagnostik anfordern (Nachsorge); Untersuchungsumfang bestimmen (Nachsorge) | sicher | Das Datum entsteht bei der Durchführung in der Pneumologie. Angefordert wird die Bronchoskopie bei auffälliger Bildgebung oder verdächtigen Beschwerden; bei hohem Lokalrezidivrisiko wird sie mit dem Untersuchungsumfang festgelegt. Lücke im Modell: Am regulären Nachsorgetermin fehlt ein Schritt, in dem die Bronchoskopie angefordert wird. |
| `chestXRayFollowUp` | 0.1.1 | Diagnostik durchführen und befunden (Nachsorge); Bildgebung anfordern (Nachsorge) | sicher | Das Röntgen wird am Nachsorgetermin angefordert; das Datum entsteht bei der Aufnahme in der Radiologie. In den Stadien I und II lässt das Modell je nach Schema Röntgen oder CT zu. |
| `ctAbdomenFollowUp` | 0.1.1 | Diagnostik durchführen und befunden (Nachsorge); Bildgebung anfordern (Nachsorge); Bestätigungsdiagnostik anfordern (Nachsorge); Symptombezogene Diagnostik anfordern (Nachsorge) | wahrscheinlich | Das CT wird am Nachsorgetermin, bei verdächtigen Beschwerden oder nach auffälliger Bildgebung angefordert; das Datum entsteht bei der Durchführung in der Radiologie. Das Nachsorgemodell nennt das CT allgemein und das CT des Thorax, das CT des Bauchraums aber an keiner Stelle. |
| `ctThoraxFinding` | 0.2.1 | Diagnostik durchführen und befunden (Nachsorge); Bildgebung auffällig? (Nachsorge) | sicher | Der Befund entsteht, wenn die Radiologie das CT auswertet. Nach der Besprechung in der Praxis entscheidet er mit darüber, ob eine Bestätigungsdiagnostik angefordert wird. |
| `ctThoraxScan` | 0.1.3 | Diagnostik durchführen und befunden (Nachsorge); Bildgebung anfordern (Nachsorge) | sicher | Das CT wird nach dem Nachsorgeplan angefordert und in der Radiologie durchgeführt. Das Datum entsteht bei der Untersuchung, nicht schon bei der Anforderung. |
| `curativeRecurrencePotential` | 0.1.1 (neu) | Tumorboard (Behandlungsplanung) | wahrscheinlich | Ob ein Rezidiv oder Zweitkarzinom mit dem Ziel der Heilung behandelt werden kann, schätzt das Tumorboard bei der erneuten Behandlungsplanung ein. Das Modell nennt diese Frage nicht; der Nachsorgepfad endet mit der veranlassten Vorstellung. |
| `curativeTreatmentModality` | 0.1.1 (neu) | Entlassungsgespräch durchführen (nach Ende der Therapie) (Gesamtpfad); Patient:in in Nachsorge übernehmen (Nachsorge) | wahrscheinlich | Die Art der abgeschlossenen Behandlung wird beim Entlassungsgespräch dokumentiert und bei der Übernahme in die Nachsorge aus den Unterlagen übernommen. Das Modell nennt dort Entlassungsdokumentation und Nachsorgeplan, aber nicht diese Angabe. |
| `distressThermometerScore` | 0.2.1 | Anamnese durchführen (Nachsorge) | wahrscheinlich | Der Fragebogen wird bei jeder Nachsorgevisite ausgefüllt und passt deshalb zur Anamnese, in der die Angaben der Patient:innen erhoben werden. Das Modell nennt die Erfassung der psychosozialen Belastung nicht. Lücke im Modell: Im Nachsorgepfad fehlt ein Schritt, in dem die psychosoziale Belastung erfasst wird. |
| `dlcoPercentPredicted` | 0.1.2 | Diagnostik durchführen und befunden (Nachsorge) | sicher | Der Messwert entsteht bei der Lungenfunktionsprüfung, die eine mitbehandelnde Einrichtung wie die Pneumologie durchführt und befundet. Die Anforderung in der Praxis löst die Messung nur aus. |
| `ecogPerformanceStatus` | 0.1.3 | Anamnese durchführen (Nachsorge); Symptomanamnese durchführen (Nachsorge) | wahrscheinlich | Der ECOG-Status wird bei jeder Visite im Gespräch eingeschätzt, bei vorgezogenen Terminen in der Symptomanamnese. Das Nachsorgemodell nennt ihn nicht; die körperliche Untersuchung findet dort nur bei Bedarf statt. |
| `fev1PercentPredicted` | 0.1.2 | Diagnostik durchführen und befunden (Nachsorge) | sicher | Der Messwert entsteht bei der Lungenfunktionsprüfung, die eine mitbehandelnde Einrichtung wie die Pneumologie durchführt und befundet. Die Anforderung in der Praxis löst die Messung nur aus. |
| `firstFollowUpVisitDate` | 0.1.2 | Patient:in in Nachsorge übernehmen (Nachsorge); Erster Nachsorgetermin? (Nachsorge) | sicher | Das Modell fragt, ob es der erste Nachsorgetermin ist, und führt dann zur Übernahme in die Nachsorge; an diesem Tag entsteht das Datum. Die Terminvereinbarung davor liefert nur das geplante Datum. |
| `followUpHistoryFinding` | 0.1.1 | Anamnese durchführen (Nachsorge); Symptomanamnese durchführen (Nachsorge) | sicher | Die Angaben entstehen im Anamnesegespräch, das nach Beschwerden, Komplikationen und Medikamenten seit dem letzten Besuch fragt. Für vorgezogene Termine hat das Modell eine eigene Symptomanamnese. |
| `followUpInterval` | 0.1.2 (neu) | Nächsten Nachsorgetermin bestimmen (Nachsorge); Entlassungsgespräch durchführen (nach Ende der Therapie) (Gesamtpfad) | sicher | Das Intervall steht im Nachsorgeplan, der beim Entlassungsgespräch entsteht, und bestimmt danach jeden weiteren Termin. Das Modell zeigt nur die Anwendung des Schemas, nicht die einmalige Festlegung; Abweichungen beim kleinzelligen Karzinom fehlen. |
| `followUpVisitDate` | 0.1.1 | Anamnese durchführen (Nachsorge); Körperliche Untersuchung durchführen (Nachsorge) | sicher | Das Datum ist der Tag, an dem Anamnese und körperliche Untersuchung stattfinden; die Terminvereinbarung liefert nur das geplante Datum. Die körperliche Untersuchung erfolgt im Modell nur bei Bedarf. |
| `laboratoryTestFollowUp` | 0.1.1 | Labordiagnostik anfordern (Nachsorge); Symptombezogene Diagnostik anfordern (Nachsorge); Diagnostik durchführen und befunden (Nachsorge) | sicher | Die Praxis fordert die Laborwerte nach Bedarf an, am regulären Termin oder bei der Abklärung neuer Beschwerden. Bestimmt und befundet werden sie danach im Labor. |
| `petCtFollowUp` | 0.1.1 | Diagnostik durchführen und befunden (Nachsorge); Bildgebung anfordern (Nachsorge); Bestätigungsdiagnostik anfordern (Nachsorge); Bildgebende Staging-Untersuchungen, Lane Nuklearmedizin (Diagnostik) | sicher | Das PET-CT wird vor einer erneuten Operation oder bei Rezidivverdacht angefordert und danach durchgeführt. Ist das Rezidiv schon festgestellt und die Nachsorge beendet, läuft die Untersuchung im Diagnostikpfad. |
| `physicalExaminationFinding` | 0.1.1 (neu) | Körperliche Untersuchung durchführen (Nachsorge); Symptombezogene Untersuchung durchführen (Nachsorge); Monitoring (während Immun-(Kombinations-)Therapie) durchführen (Behandlung) | sicher | Der Befund entsteht bei der körperlichen Untersuchung, am regulären Nachsorgetermin nur bei Bedarf, am vorgezogenen Termin immer. Für Verlaufskontrollen unter Therapie zeigt das Modell nur das Monitoring und nennt die Untersuchung nicht. Lücke im Modell: Im Behandlungspfad fehlt die körperliche Untersuchung bei der Verlaufskontrolle. |
| `postTherapyComplication` | 0.1.2 | Anamnese durchführen (Nachsorge); Symptomanamnese durchführen (Nachsorge); Körperliche Untersuchung durchführen (Nachsorge); Komplikation oder Toxizität vorhanden? (Nachsorge) | sicher | Komplikationen werden in der Anamnese erfragt und bei der körperlichen Untersuchung festgestellt. Die eigene Verzweigung dazu folgt erst nach der Befundbesprechung, also nur, wenn Diagnostik angefordert wurde. |
| `prophylacticCranialIrradiationStatus` | 0.1.1 (neu) | Radiotherapie durchführen [LC SoS 6.1] (Behandlung); Thorax-Onkologisches Tumorboard durchführen (Behandlung) | wahrscheinlich | Die vorbeugende Schädelbestrahlung wird als Strahlentherapie durchgeführt; ob sie erfolgt, wird im Tumorboard beraten. Das Modell nennt nur die Strahlentherapie allgemein, nicht die Schädelbestrahlung beim kleinzelligen Karzinom. Lücke im Modell: Im Behandlungspfad fehlt die Entscheidung über die vorbeugende Schädelbestrahlung beim kleinzelligen Karzinom. |
| `psychoOncologyReferral` | 0.2.1 (neu) | Therapie verordnen (Nachsorge) | sicher | Die nachsorgende Praxis verordnet bei Bedarf weitere Behandlungen; das Modell nennt dabei die psychoonkologische Therapie als Beispiel. Die Vermittlung an eine Beratungsstelle ohne Verordnung ist nicht eigens gezeigt. |
| `pulmonaryFunctionTest` | 0.1.2 | Diagnostik durchführen und befunden (Nachsorge); Lungenfunktionsprüfung anfordern (Nachsorge) | sicher | Die Praxis fordert die Lungenfunktionsprüfung an, die Pneumologie führt sie durch. Das Datum entsteht bei der Messung, nicht schon bei der Anforderung. |
| `recurrenceOrSecondPrimary` | 0.1.2 (neu) | Rezidiv oder Neubildung vorhanden? (Nachsorge) | sicher | Nach der Befundbesprechung stellt die nachsorgende Praxis an dieser Verzweigung fest, ob ein Rezidiv oder eine Neubildung vorliegt. Das Tumorboard, das fachlich zuständig ist, wird im Modell erst danach einbezogen. |
| `rehabilitationAndSocialCounselling` | 0.1.1 (neu) | Entlassungsgespräch durchführen (nach Ende der Therapie) (Gesamtpfad); Patient:in in Nachsorge übernehmen (Nachsorge) | grob | Die Beratung gehört zum Therapieabschluss, spätestens zum ersten Nachsorgetermin; dafür stehen Entlassungsgespräch und Übernahme in die Nachsorge. Beide Schritte nennen die Beratung nicht, und der Sozialdienst kommt im Modell nicht vor. Lücke im Modell: Es fehlt ein Schritt für die Beratung zu Rehabilitation und Sozialleistungen. |
| `rehabilitationMeasure` | 0.1.1 (neu) | Rehabilitation durchführen (Gesamtpfad) | sicher | Die Rehabilitation hat nur im Gesamtpfad einen eigenen Schritt, und zwar neben der Behandlung statt danach. Antrag und Ablehnung, die hier ebenfalls erfasst werden, zeigt das Modell nicht. Lücke im Modell: Es fehlt ein Schritt für den Antrag auf Rehabilitation und dessen Ergebnis. |
| `screeningProgramEnrolment` | 0.1.1 (neu) | Screening und Versorgung Langzeitüberlebender (Nachsorge) | sicher | Nach fünf Jahren endet die Nachsorge, und eines der beiden Enden nennt das Screening für Langzeitüberlebende. Im Modell führt dorthin die Antwort, dass eine Weiterbehandlung nötig ist; die beiden Ausgänge wirken vertauscht. |
| `smokingStatus` | 0.2.2 (neu) | Anamnese durchführen (Nachsorge); Anamnese & körperl. Untersuchung durchführen (Initialer Einstieg); Hohes Risiko vorhanden (z. B. aktiver Raucher)? (Nachsorge) | sicher | Der Rauchstatus wird in der Anamnese erhoben, beim Erstkontakt und wieder am Nachsorgetermin. Danach entscheidet er mit darüber, ob eine Lebensstilberatung folgt; E-Zigaretten und Passivrauch nennt das Modell nicht. |
| `structuredFollowUpPlan` | 0.2.1 (neu) | Entlassungsgespräch durchführen (nach Ende der Therapie) (Gesamtpfad); Patient:in in Nachsorge übernehmen (Nachsorge) | sicher | Der Nachsorgeplan entsteht im Gesamtpfad beim Entlassungsgespräch nach Therapieende. Bei der Übernahme in die Nachsorge liegt er der Praxis vor. |
| `survivorshipCarePlan` | 0.1.2 | Nachsorge dokumentieren (Nachsorge); Abschluss der spezialfachärztlichen Nachsorge und Übergang in die ausschließlich primärärztliche Versorgung (Nachsorge) | wahrscheinlich | Der Bericht wird mit der letzten Dokumentation der Nachsorge erstellt und beim Übergang an die Hausarztpraxis übergeben. Das Modell nennt nur den fortgeschriebenen Nachsorgeplan, keinen eigenen Abschlussbericht. Lücke im Modell: Im Nachsorgepfad fehlt der Abschlussbericht an die Hausarztpraxis beim regulären Ende der Nachsorge. |
| `tobaccoCessationCounselling` | 0.1.3 | Lebensstilberatung durchführen (Nachsorge) | sicher | Wer raucht, erhält nach der Anamnese eine Lebensstilberatung; das Modell nennt dort die Rauchentwöhnung ausdrücklich. Medikamente zur Entwöhnung sind nicht erwähnt. |

**Verlaufskontrolle Stadium IV** (`elements/surveillance/`, 20 Elemente, 19 mit Schritt)

| Element | Version | Zugeordnete Schritte (Modell) | Einschätzung | Begründung |
| --- | --- | --- | --- | --- |
| `adverseEventCtcae` | 0.1.2 (neu) | Monitoring (während Immun-(Kombinations-)Therapie) durchführen (Behandlung) | grob | Nebenwirkungen werden bei den Kontrollen unter Therapie erfragt, untersucht und dokumentiert. Das Modell zeigt diese Überwachung nur für die Immuntherapie und ihre Kombinationen, nicht für Chemotherapie oder zielgerichtete Therapie allein. Lücke im Modell: Im Behandlungspfad fehlt eine ärztliche Verlaufskontrolle, die für jede Systemtherapie gilt. |
| `adverseEventCtcaeGrade` | 0.2.1 (neu) | Monitoring (während Immun-(Kombinations-)Therapie) durchführen (Behandlung) | grob | Der Schweregrad wird zusammen mit der Nebenwirkung bei der Kontrolle unter Therapie festgelegt. Auch hier zeigt das Modell die Überwachung nur für die Immuntherapie und ihre Kombinationen. Lücke im Modell: Im Behandlungspfad fehlt eine ärztliche Verlaufskontrolle, die für jede Systemtherapie gilt. |
| `brainMriUnderTherapy` | 0.2.1 | radiologische Verlaufskontrolle durchführen (Behandlung) | sicher | Zur radiologischen Verlaufskontrolle gehört auch die MRT des Schädels; die Anmerkung am Schritt nennt sie für die zielgerichtete Therapie. Die MRT bei Verdacht und die Überwachung beim kleinzelligen Karzinom sind nicht eigens genannt. |
| `consultationModality` | 0.1.1 | Monitoring (während Immun-(Kombinations-)Therapie) durchführen (Behandlung); an Kontroll-/Monitoringtermin(en) teilnehmen (Behandlung) | grob | Ob der Kontakt vor Ort, per Video oder am Telefon stattfindet, wird beim Kontrolltermin dokumentiert. Das Modell unterscheidet diese Kontaktformen nicht, und der Schritt in der Klinik nennt nur die Immuntherapie. Lücke im Modell: Im Behandlungspfad fehlt eine ärztliche Verlaufskontrolle für jede Systemtherapie, bei der auch die Kontaktform festgelegt wird. |
| `earlyPalliativeReferral` | 0.1.2 | Angebot von Palliativberatung und -versorgung (Palliativversorgung); Patient:in nimmt Angebot an? (Palliativversorgung) | sicher | Onkologie oder Pneumologie bietet die palliative Mitbetreuung in den ersten zwei Monaten nach der Diagnose an. Erst mit der Zusage der Patient:in kommt sie zustande; deshalb ist auch diese Verzweigung zugeordnet. |
| `ecogPerformanceStatusSurveillance` | 0.1.2 (neu) | Monitoring (während Immun-(Kombinations-)Therapie) durchführen (Behandlung) | grob | Der Allgemeinzustand wird bei der Kontrolle eingeschätzt, bevor über den nächsten Therapiezyklus entschieden wird. Der Schritt nennt den ECOG-Status nicht und gilt nur für die Immuntherapie und ihre Kombinationen. Lücke im Modell: Im Behandlungspfad fehlt eine ärztliche Verlaufskontrolle, die für jede Systemtherapie gilt. |
| `immuneRelatedAdverseEvent` | 0.1.2 | Monitoring (während Immun-(Kombinations-)Therapie) durchführen (Behandlung) | wahrscheinlich | Bei der Überwachung unter Immuntherapie fallen immunvermittelte Nebenwirkungen auf und werden dokumentiert. Der Schritt nennt sie nicht ausdrücklich, und Nebenwirkungen nach dem Therapieende deckt er nicht ab. |
| `laboratoryPanelSurveillance` | 0.1.1 | Monitoring (während Immun-(Kombinations-)Therapie) durchführen (Behandlung) | grob | Die Blutwerte werden üblicherweise bei den Kontrollen unter Therapie bestimmt, meist vor jedem Zyklus. Einen eigenen Laborschritt hat der Behandlungspfad nicht, und der Kontrollschritt gilt nur für die Immuntherapie und ihre Kombinationen. Lücke im Modell: Im Behandlungspfad fehlt ein Schritt für die Laborkontrolle unter Systemtherapie. |
| `molecularResistanceFinding` | 0.2.1 (neu) | umfassende Resistenztestung durchführen (Behandlung) | sicher | Bei der Resistenztestung wird aus Gewebe oder Blut bestimmt, warum die zielgerichtete Therapie nicht mehr wirkt; dort entsteht dieses Ergebnis. Der Schritt steht bei Klinik/Zentrum, die Pathologie wird nur in der Anmerkung genannt. |
| `molecularRetestingCtdna` | 0.1.2 (neu) | umfassende Resistenztestung durchführen (Behandlung) | sicher | Der Schritt ist genau diese erneute Testung von Gewebe oder Blut bei Fortschreiten unter zielgerichteter Therapie. Im Modell folgt er nur, wenn die bisherige Systemtherapie nicht fortgesetzt wird. |
| `patientReportedSymptomWeb` | 0.1.2 (neu) | Symptom- und Bedürfniserhebung (Palliativversorgung) | grob | Die Anmerkung am Schritt nennt die Selbsteinschätzung der Patient:innen als besten Weg, Symptome zu erfassen. Die wöchentliche Online-Meldung von zu Hause und ihre Sichtung durch die Onkologie zeigt kein Modell. Lücke im Modell: Es fehlt ein Schritt, in dem Patient:innen ihre Symptome regelmäßig online melden und die Onkologie die Meldungen sichtet. |
| `postInductionEvaluationDate` | 0.1.1 | Monitoring (während Immun-(Kombinations-)Therapie) durchführen (Behandlung); radiologische Verlaufskontrolle durchführen (Behandlung); an Kontroll-/Monitoringtermin(en) teilnehmen (Behandlung) | grob | Die Evaluation besteht aus Kontrolltermin und Bildgebung; das Modell zeigt beides als getrennte Schritte. Den festen Zeitpunkt einen Monat nach Abschluss der Induktion bildet es nicht ab. Lücke im Modell: Im Behandlungspfad fehlt die Evaluation einen Monat nach Abschluss der Induktionsbehandlung. |
| `qolEortcQlqC30` | 0.2.1 | Monitoring (während Immun-(Kombinations-)Therapie) durchführen (Behandlung) | grob | Der Fragebogen wird beim Restaging ausgefüllt, am ehesten also bei der Kontrolle unter Therapie. Kein Schritt im Behandlungspfad nennt Lebensqualität oder Fragebogen, und der Kontrollschritt gilt nur für die Immuntherapie und ihre Kombinationen. Lücke im Modell: Im Behandlungspfad fehlt ein Schritt, in dem die Lebensqualität beim Restaging per Fragebogen erhoben wird. |
| `recistResponse` | 0.2.1 | radiologische Verlaufskontrolle durchführen (Behandlung) | wahrscheinlich | Das Ansprechen wird anhand der Bilder aus der radiologischen Verlaufskontrolle beurteilt. Der Schritt nennt nur die Untersuchung, nicht die Bewertung nach RECIST; einen eigenen Schritt für die Befundung hat das Modell nicht. |
| `restagingImagingDate` | 0.1.2 | radiologische Verlaufskontrolle durchführen (Behandlung) | sicher | Das Datum entsteht, wenn die CT zur Verlaufskontrolle durchgeführt wird; genau diese Untersuchung beschreibt der Schritt. Die therapiefreie Beobachtung nach der Erstlinie zeigt das Modell nicht eigens. |
| `structuredSurveillancePlan` | unverändert | — | ohne Schritt | Kein Modell zeigt, dass der Verlaufsplan zu Beginn der Systemtherapie erstellt oder beim Linienwechsel angepasst wird. Das Entlassungsgespräch verweist zwar auf einen Verlaufsplan, liegt aber erst nach dem Ende der Therapie. Lücke im Modell: Im Behandlungspfad fehlt ein Schritt, in dem der Verlaufsplan zu Beginn der Systemtherapie erstellt und bei Linienwechsel aktualisiert wird. |
| `surveillanceVisit` | 0.1.1 | Monitoring (während Immun-(Kombinations-)Therapie) durchführen (Behandlung); an Kontroll-/Monitoringtermin(en) teilnehmen (Behandlung) | grob | Die Visite ist der Kontrolltermin, den das Modell einmal bei Klinik/Zentrum und einmal bei der Patient:in zeigt. Der Schritt in der Klinik nennt nur die Immuntherapie; die therapiefreie Beobachtung ist nicht eigens dargestellt. Lücke im Modell: Im Behandlungspfad fehlt eine ärztliche Verlaufskontrolle, die für jede Systemtherapie gilt. |
| `systemicTherapyRegimen` | 0.1.2 | Chemotherapie durchführen (Behandlung); Immuntherapie durchführen (Behandlung); zielgerichtete Therapie durchführen (Behandlung) | wahrscheinlich | Das Regime wird üblicherweise dokumentiert, wenn die Therapie beginnt oder geändert wird. Das Modell hat je einen Schritt für Chemotherapie, Immuntherapie und zielgerichtete Therapie, nennt aber weder Regime noch Wirkstoffe. Bei Kombinationen gelten mehrere Schritte zugleich. |
| `therapyLineNumber` | 0.1.2 (neu) | Chemotherapie durchführen (Behandlung); Immuntherapie durchführen (Behandlung); zielgerichtete Therapie durchführen (Behandlung); weitere Therapiephase / -linie? (Klinik/Zentrum) (Behandlung) | wahrscheinlich | Die Nummer der Linie wird beim Start der jeweiligen Systemtherapie festgehalten. Ob eine weitere Linie folgt, entscheidet die Verzweigung am Ende der Behandlungsrunde; sie gilt aber auch für weitere Phasen derselben Linie. |
| `weightChangePercent` | 0.1.2 | Monitoring (während Immun-(Kombinations-)Therapie) durchführen (Behandlung) | grob | Das Gewicht wird bei der Visite gemessen und mit dem Wert bei Therapiebeginn verglichen. Der Kontrollschritt nennt das Gewicht nicht und gilt nur für die Immuntherapie und ihre Kombinationen. Lücke im Modell: Im Behandlungspfad fehlt eine ärztliche Verlaufskontrolle, die für jede Systemtherapie gilt. |

**Palliativversorgung** (`elements/palliative/`, 20 Elemente, 20 mit Schritt)

| Element | Version | Zugeordnete Schritte (Modell) | Einschätzung | Begründung |
| --- | --- | --- | --- | --- |
| `advanceCarePlanning` | 0.1.2 | Vorausschauende Versorgungsplanung (ACP) (Palliativversorgung) | sicher | Bei der vorausschauenden Versorgungsplanung werden Wünsche für künftige Situationen, Behandlungsgrenzen und eine bevollmächtigte Person besprochen. Das Therapieziel wird im Modell in einem eigenen Schritt festgelegt. |
| `advanceDirectiveDocument` | 0.1.2 | Vorausschauende Versorgungsplanung (ACP) (Palliativversorgung) | wahrscheinlich | Bei der vorausschauenden Versorgungsplanung wird eine bevollmächtigte Person benannt. Ob eine Patientenverfügung oder Vorsorgevollmacht vorliegt, wird dabei üblicherweise geklärt; diese Dokumente nennt das Modell nicht. |
| `anxietyHadsScore` | 0.2.1 | Symptom- und Bedürfniserhebung (Palliativversorgung) | sicher | Der Fragebogen zur Angst wird bei der Symptom- und Bedürfniserhebung ausgefüllt, die ausdrücklich auch die psychische Seite und validierte Instrumente umfasst. Die Psychoonkologie hat im Modell keine eigene Rolle. |
| `caregiverBurden` | 0.1.2 | Komplexität einstufen (Palliativversorgung); Symptom- und Bedürfniserhebung (Palliativversorgung) | sicher | Beim Einstufen der Komplexität nennt das Modell die Belastung der Angehörigen ausdrücklich. Erhoben wird sie üblicherweise schon davor, zusammen mit den Bedürfnissen der Patient:in. |
| `caregiverBurdenScore` | 0.2.1 | Komplexität einstufen (Palliativversorgung); Symptom- und Bedürfniserhebung (Palliativversorgung) | sicher | Der Punktwert fließt in das Einstufen der Komplexität ein; dort nennt das Modell die Belastung der Angehörigen ausdrücklich. Der Fragebogen selbst wird üblicherweise bei der Symptom- und Bedürfniserhebung ausgefüllt. |
| `complexityLevel` | 0.1.2 | Komplexität einstufen (Palliativversorgung); Komplexität der Gesamtsituation? (Palliativversorgung) | sicher | Die Komplexität wird in einem eigenen Schritt eingestuft. Ist eine allgemeine oder spezialisierte Palliativversorgung angezeigt, richtet sich das weitere Vorgehen an einer Verzweigung nach mittlerer oder hoher Komplexität. |
| `dyingPhaseDiagnosed` | 0.1.2 | Diagnostizieren der Sterbephase (Palliativversorgung); Sterbephase eingetreten? (Palliativversorgung) | sicher | Das Modell hat einen eigenen Schritt zum Feststellen der Sterbephase und direkt danach die Frage, ob sie eingetreten ist. Erreicht wird dieser Schritt im Modell allerdings nur bei hoher Komplexität. |
| `dyspneaIntensityNrs` | 0.2.1 | Symptom- und Bedürfniserhebung (Palliativversorgung) | sicher | Die Stärke der Atemnot wird bei der Symptom- und Bedürfniserhebung von der Patient:in selbst eingeschätzt. Die erneute Messung nach einer Therapieanpassung läuft über die Re-Evaluation wieder in diesen Schritt. |
| `functionalStatus` | 0.1.2 | Komplexität einstufen (Palliativversorgung) | sicher | Der Funktionsstatus ist beim Einstufen der Komplexität ausdrücklich als Teil der Beurteilung genannt. Einen eigenen Schritt für die Messung bei jeder Visite zeigt das Modell nicht. |
| `illnessPhase` | 0.1.2 | Komplexität einstufen (Palliativversorgung) | sicher | Beim Einstufen der Komplexität wird auch die Krankheitsphase beurteilt; das Modell nennt dort alle vier Phasen von stabil bis sterbend. Für das Feststellen der Sterbephase gibt es zusätzlich einen eigenen Schritt. |
| `opioidDailyOmme` | 0.1.2 | Symptommanagement (Palliativversorgung) | wahrscheinlich | Die Tagesdosis wird berechnet, wenn beim Symptommanagement ein Opioid eingestellt oder gewechselt wird. Das Modell beschreibt diesen Schritt nur allgemein und erwähnt weder Opioide noch die Umrechnung. |
| `painIntensityNrs` | 0.1.2 | Symptom- und Bedürfniserhebung (Palliativversorgung) | sicher | Die Schmerzstärke wird bei der Symptom- und Bedürfniserhebung erfragt, möglichst als Selbsteinschätzung. Kontrollmessungen nach einer Schmerzbehandlung laufen über die Re-Evaluation wieder in diesen Schritt. |
| `painType` | 0.2.1 | Symptom- und Bedürfniserhebung (Palliativversorgung) | wahrscheinlich | Die Einordnung als nozizeptiver, neuropathischer oder gemischter Schmerz gehört zur Schmerzanamnese und damit zur Symptomerhebung. Das Modell nennt diese ärztliche Beurteilung dort nicht ausdrücklich. |
| `palliativeCareTier` | 0.1.2 | Einbeziehung APV und/oder SPV indiziert? (Palliativversorgung); Komplexität der Gesamtsituation? (Palliativversorgung) | sicher | Zwei Verzweigungen legen die Stufe fest: Zuerst wird gefragt, ob eine allgemeine oder spezialisierte Palliativversorgung nötig ist, dann entscheidet die Komplexität, welche. Sonst bleibt es bei der Basisversorgung. |
| `phq9DepressionScore` | 0.1.2 | Symptom- und Bedürfniserhebung (Palliativversorgung) | sicher | Der Fragebogen zur Depressivität wird bei der Symptom- und Bedürfniserhebung ausgefüllt, die ausdrücklich auch die psychische Seite und validierte Instrumente umfasst. Die Psychoonkologie hat im Modell keine eigene Rolle. |
| `qualityOfLifeScore` | 0.1.1 | Symptom- und Bedürfniserhebung (Palliativversorgung) | wahrscheinlich | Der Fragebogen zur Lebensqualität passt zur Symptom- und Bedürfniserhebung, die eine Selbsteinschätzung mit validierten Instrumenten vorsieht. Die Lebensqualität selbst ist dort nicht genannt. |
| `spiritualNeedsAssessment` | 0.2.1 | Symptom- und Bedürfniserhebung (Palliativversorgung) | sicher | Die Symptom- und Bedürfniserhebung umfasst im Modell ausdrücklich auch die spirituelle Seite; hier wird festgehalten, ob diese Bedürfnisse erfasst wurden. Die Seelsorge hat im Modell keine eigene Rolle. |
| `symptomAssessmentInstrument` | 0.1.2 | Symptom- und Bedürfniserhebung (Palliativversorgung) | sicher | Bei der Symptom- und Bedürfniserhebung wird das Instrument ausgewählt und angewendet. Das Modell sieht dort validierte Instrumente für mehrere Bereiche vor, bevorzugt als Selbsteinschätzung. |
| `treatmentDecisionDocumentation` | 0.1.1 | Partizipative Therapiezielfindung und -dokumentation (Palliativversorgung); Therapieplanung und -durchführung (Palliativversorgung); Moderation einer differenzierten Therapiezielfindung (Palliativversorgung) | sicher | Therapieziel, Indikation und Einwilligung werden gemeinsam festgelegt und dokumentiert; danach werden die Maßnahmen geplant und durchgeführt. Bei mittlerer Komplexität kommt eine moderierte Therapiezielfindung hinzu. |
| `wishToDie` | 0.1.2 | Symptom- und Bedürfniserhebung (Palliativversorgung) | grob | Am nächsten liegt die Symptom- und Bedürfniserhebung, weil dort im Verlauf auch psychische Belastungen erfragt werden. Todeswünsche und ihre vertiefte Klärung nennt das Modell an keiner Stelle. Lücke im Modell: Es fehlt ein Schritt, an dem Todeswünsche aktiv angesprochen und bei Bedarf vertieft geklärt werden, einschließlich der Frage nach Suizidalität. |

**Hausärztliche Versorgung** (`elements/primary-care/`, 38 Elemente, 32 mit Schritt)

| Element | Version | Zugeordnete Schritte (Modell) | Einschätzung | Begründung |
| --- | --- | --- | --- | --- |
| `acuteIntercurrentIllness` | 0.1.1 | hausärztliche Mitbetreuung durchführen (Behandlung) | grob | Infekte und andere akute Erkrankungen während der Tumortherapie erkennt und behandelt die Hausarztpraxis im Rahmen der Mitbetreuung. Der Schritt ist weit gefasst und nennt akute Erkrankungen nicht ausdrücklich. Lücke im Modell: Es fehlt ein Schritt, in dem die Hausarztpraxis während der Tumortherapie eine akute Erkrankung feststellt und behandelt. |
| `administrativeGender` | unverändert | — | ohne Schritt | Das Geschlecht wird bei der Aufnahme in der Praxis als Stammdatum erfasst. Diese Aufnahme zeigt kein Pfadmodell. Lücke im Modell: Es fehlt ein Schritt, in dem die Hausarztpraxis Patient:innen aufnimmt und ihre Stammdaten erfasst. |
| `birthYear` | unverändert | — | ohne Schritt | Das Geburtsjahr wird bei der Aufnahme in der Praxis als Stammdatum erfasst, und diese Aufnahme zeigt kein Pfadmodell. Die Altersprüfung in der Früherkennung nutzt die Angabe nur. Lücke im Modell: Es fehlt ein Schritt, in dem die Hausarztpraxis Patient:innen aufnimmt und ihre Stammdaten erfasst. |
| `bodyMassIndex` | 0.1.1 (neu) | Körperliche Untersuchung durchführen (Nachsorge); Anamnese & körperl. Untersuchung durchführen (Initialer Einstieg) | grob | Wiegen und Messen gehören üblicherweise zur körperlichen Untersuchung, die Schritte nennen den BMI aber nicht. In der Nachsorge kann die Untersuchung entfallen, und während der Tumortherapie ist sie in der Hausarztpraxis nicht dargestellt. |
| `cancerDiagnosis` | 0.1.1 | Patient:in im Lungentumorboard besprechen (nach den Untersuchungen) (Diagnostik); Lungenkarzinom gesichert? (Gesamtpfad); Material untersuchen (Diagnostik) | sicher | Das Tumorboard fasst Gewebebefund und Bildgebung zusammen; danach steht fest, ob ein Lungenkarzinom gesichert ist. Der Bericht enthält die Diagnose, ihre Übernahme in die Hausarztakte ist aber nicht dargestellt. Lücke im Modell: Es fehlt ein Schritt, in dem die Hausarztpraxis die Diagnose in ihre Akte übernimmt. |
| `cancerTreatmentHistory` | 0.1.1 | Behandlung durchführen (Gesamtpfad); Entlassungsgespräch durchführen (nach Ende der Therapie) (Gesamtpfad) | wahrscheinlich | Die Angaben entstehen, wenn die Behandlung durchgeführt wird, und werden üblicherweise bei der Entlassung für die Weiterbetreuung zusammengefasst. Schema und Zeitraum nennen die Schritte nicht ausdrücklich. Lücke im Modell: Es fehlt ein Schritt, in dem der Abschlussbericht zur Tumortherapie erstellt und an die Hausarztpraxis übermittelt wird. |
| `comorbidity` | 0.1.2 | Anamnese durchführen (Nachsorge); Anamnese & körperl. Untersuchung durchführen (Initialer Einstieg); Komorbiditäten klinisch bewerten (Behandlungsplanung) | sicher | Begleiterkrankungen werden in der Anamnese erfragt und bei den regulären Nachsorgeterminen aktualisiert; dort sind sie ausdrücklich genannt. Vor der Therapie bewertet sie zusätzlich die Klinik. |
| `coTreatingProviderContact` | unverändert | — | ohne Schritt | Kontaktdaten werden erfasst, wenn eine Praxis oder Einrichtung in die Mitbehandlung einsteigt. Einen solchen Schritt gibt es nicht; spätere Schritte wie die Abstimmung der Weiterbetreuung nutzen die Angaben nur. Lücke im Modell: Es fehlt ein Schritt, in dem mitbehandelnde Praxen und Einrichtungen mit ihren Kontaktdaten erfasst werden. |
| `currentMedicationPlan` | 0.1.1 | Anamnese durchführen (Nachsorge); Patient:in in Nachsorge übernehmen (Nachsorge); Befunde und Überweisung übermitteln (Initialer Einstieg); hausärztliche Mitbetreuung durchführen (Behandlung) | sicher | Der Medikationsplan liegt der Praxis bei der Übernahme in die Nachsorge und bei der Anamnese vor und wird dort abgefragt; bei der Überweisung gehört er zu den Unterlagen. Die hausärztliche Mitbetreuung während der Therapie nennt ihn nicht. Lücke im Modell: Es fehlt ein Schritt, in dem der Medikationsplan nach jeder Änderung aktualisiert und zwischen Onkologie und Hausarztpraxis abgeglichen wird. |
| `currentTumorStatus` | 0.1.1 (neu) | Thorax-Onkologisches Tumorboard durchführen (Behandlung); radiologische Verlaufskontrolle durchführen (Behandlung); Rezidiv oder Neubildung vorhanden? (Nachsorge) | wahrscheinlich | Während der Therapie bewertet das Tumorboard die Ergebnisse, auch die der Bildgebung; in der Nachsorge wird entschieden, ob ein Rückfall oder eine Neubildung vorliegt. Eine Gesamtbeurteilung für die Hausarztpraxis nennt kein Schritt. Lücke im Modell: Es fehlt ein Schritt, in dem die Klinik der Hausarztpraxis den aktuellen Tumorstatus mitteilt. |
| `diagnosticReportDocument` | 0.1.2 | Befund erstellen (Initialer Einstieg); Bildgebende Staging-Untersuchungen, Lane Radiologie (Diagnostik); Material untersuchen (Diagnostik); Diagnostik durchführen und befunden (Nachsorge) | sicher | Befundberichte entstehen dort, wo untersucht und befundet wird: beim Röntgen, bei weiterer Bildgebung, in der Pathologie und in der Nachsorge. Einzelne Untersuchungen wie die erste CT oder die Nuklearmedizin sind nicht eigens aufgeführt. |
| `dischargeOrVisitReport` | 0.1.1 | Entlassungsgespräch durchführen (nach Ende der Therapie) (Gesamtpfad); Entlassungsgespräch durchführen (ohne tumorgerichtete Therapie) (Gesamtpfad) | grob | Beim Entlassungsgespräch entsteht die Entlassungsdokumentation, zu der üblicherweise der Entlassbrief gehört. Für Arztbriefe an die Hausarztpraxis nach ambulanten Vorstellungen gibt es keinen Schritt; in der Nachsorge entsteht ein Arztbrief nur beim Anordnen der Weiterbehandlung. Lücke im Modell: Es fehlt ein Schritt, in dem nach einer ambulanten Vorstellung der Arztbrief erstellt und an die Hausarztpraxis gesendet wird. |
| `historyTakingPrimaryCare` | 0.1.1 (neu) | Anamnese & körperl. Untersuchung durchführen (Initialer Einstieg); Anamnese durchführen (Nachsorge); Symptomanamnese durchführen (Nachsorge) | sicher | Alle drei Schritte sind Anamnesen: bei der Erstvorstellung, beim regulären Nachsorgetermin und beim vorgezogenen Termin wegen Beschwerden. Für Konsultationen während der Tumortherapie ist keine eigene Anamnese dargestellt. |
| `immunizationStatus` | 0.1.1 | Anamnese & körperl. Untersuchung durchführen (Initialer Einstieg); Anamnese durchführen (Nachsorge); hausärztliche Mitbetreuung durchführen (Behandlung) | wahrscheinlich | Der Impfstatus wird üblicherweise in der Anamnese erfragt und bei Impfungen in der hausärztlichen Mitbetreuung ergänzt. Keiner der Schritte nennt Impfungen, und eine gezielte Prüfung vor Therapiebeginn ist nicht dargestellt. Lücke im Modell: Es fehlt ein Schritt, in dem die Hausarztpraxis vor Therapiebeginn den Impfstatus prüft und fehlende Impfungen nachholt. |
| `laboratoryResultsReport` | 0.1.1 | Diagnostik durchführen und befunden (Nachsorge); Labordiagnostik anfordern (Nachsorge); Symptombezogene Diagnostik anfordern (Nachsorge); Basislabor veranlassen (Initialer Einstieg) | sicher | Die Praxis fordert Laborwerte beim regulären Nachsorgetermin, bei neuen Beschwerden und bei der Erstvorstellung an. Der Befund selbst entsteht im Labor, nicht in der Praxis. |
| `lastPracticeContactDate` | 0.1.1 | hausärztliche Mitbetreuung durchführen (Behandlung); Nachsorge dokumentieren (Nachsorge) | grob | Das Datum entsteht bei jedem Kontakt nebenbei in der Praxisakte. Am ehesten passen die hausärztliche Mitbetreuung und die Dokumentation der Nachsorge; die nachsorgende Praxis ist aber nicht immer die Hausarztpraxis. Lücke im Modell: Während der Tumortherapie fehlt ein Schritt, in dem die Hausarztpraxis einen Kontakt dokumentiert. |
| `mentalHealthStatus` | 0.1.1 | Anamnese durchführen (Nachsorge); Anamnese & körperl. Untersuchung durchführen (Initialer Einstieg); Symptom- und Bedürfniserhebung (Palliativversorgung) | wahrscheinlich | Stimmung, Belastung und Ängste werden üblicherweise im Anamnesegespräch mit eingeschätzt, die Anamneseschritte nennen sie aber nicht. Von den drei Schritten erfasst nur die Bedürfniserhebung in der Palliativversorgung ausdrücklich auch die psychische Situation. |
| `ongoingSupportiveServices` | 0.1.1 | Anamnese durchführen (Nachsorge); Anamnese & körperl. Untersuchung durchführen (Initialer Einstieg); Therapie verordnen (Nachsorge) | wahrscheinlich | Laufende Therapien und Dienste erfragt die Praxis üblicherweise in der Anamnese, genannt sind sie dort nicht. In der Nachsorge kommen neue hinzu, wenn zum Beispiel Physiotherapie oder häusliche Krankenpflege verordnet wird. |
| `patientContactMasterData` | unverändert | — | ohne Schritt | Kontaktdaten, Adresse, Sprache und Beruf werden bei der Aufnahme in der Praxis erfasst, und diese Aufnahme zeigt kein Pfadmodell. Die Berufsanamnese bei der Erstvorstellung deckt höchstens den Beruf ab. Lücke im Modell: Es fehlt ein Schritt, in dem die Hausarztpraxis Patient:innen aufnimmt und ihre Stammdaten erfasst oder aktualisiert. |
| `patientGoalsAndPreferences` | 0.1.1 | Partizipative Therapiezielfindung und -dokumentation (Palliativversorgung); Vorausschauende Versorgungsplanung (ACP) (Palliativversorgung); Moderation einer differenzierten Therapiezielfindung (Palliativversorgung); Gespräch mit hausärztlicher Praxis führen (Behandlungsplanung) | sicher | In der Palliativversorgung werden Wünsche besprochen, Therapieziele gemeinsam festgelegt und Präferenzen für später festgehalten. Vor der Behandlungsentscheidung dient dazu üblicherweise das Gespräch mit der Hausarztpraxis. |
| `patientName` | unverändert | — | ohne Schritt | Der Name wird bei der Aufnahme in der Praxis als Stammdatum erfasst, und diese Aufnahme zeigt kein Pfadmodell. Spätere Schritte verwenden den Namen nur. Lücke im Modell: Es fehlt ein Schritt, in dem die Hausarztpraxis Patient:innen aufnimmt und ihre Stammdaten erfasst. |
| `plannedFollowUpAppointment` | 0.1.1 (neu) | Folgetermin vereinbaren (Nachsorge); Nächsten Nachsorgetermin bestimmen (Nachsorge) | sicher | In der Nachsorge wird der nächste Termin nach dem Nachsorgeplan bestimmt und anschließend vereinbart. Für Wiedervorstellungen während der Tumortherapie gibt es keinen eigenen Schritt. Lücke im Modell: Während der Tumortherapie fehlt ein Schritt, in dem die nächste Wiedervorstellung vereinbart wird. |
| `psychoOncologyContact` | 0.1.1 (neu) | Supportive und psychosoziale Versorgung einbinden (Gesamtpfad); Therapie verordnen (Nachsorge) | sicher | Während der Behandlung gehört die psychoonkologische Versorgung ausdrücklich zu diesem Schritt; in der Nachsorge wird psychoonkologische Therapie verordnet. Das einzelne Gespräch und seine Dokumentation sind nicht dargestellt. Lücke im Modell: Es fehlt ein Schritt, in dem das psychoonkologische Gespräch geführt und dokumentiert wird. |
| `reasonForEncounter` | 0.1.1 | Symptomanamnese durchführen (Nachsorge); Mit Rezidiv oder Neubildung vereinbar? (Nachsorge); Anamnese durchführen (Nachsorge) | sicher | Beim vorgezogenen Termin werden die Beschwerden erfragt und geprüft, ob sie zu einem Rückfall oder einer Neubildung passen; beim regulären Nachsorgetermin gehören sie zur Anamnese. Während der Therapie zeigt das Modell nur eine Nachricht über Beschwerden an die Hausarztpraxis; sie ist nicht zugeordnet. |
| `recommendationsForPrimaryCare` | 0.1.1 | Entlassungsgespräch durchführen (nach Ende der Therapie) (Gesamtpfad); Entlassungsgespräch durchführen (ohne tumorgerichtete Therapie) (Gesamtpfad); Thorax-Onkologisches Tumorboard durchführen (Behandlung) | wahrscheinlich | Empfehlungen für die Hausarztpraxis entstehen üblicherweise bei der Entlassung, zusammen mit der Entlassungsdokumentation, und im Tumorboard. Ausdrücklich genannt sind sie in keinem dieser Schritte. Lücke im Modell: Es fehlt ein Schritt, in dem der Arztbrief mit Empfehlungen erstellt und an die Hausarztpraxis gesendet wird. |
| `referralOrder` | 0.1.2 (neu) | Befunde und Überweisung übermitteln (Initialer Einstieg); Röntgen-Thorax veranlassen (Initialer Einstieg); Bildgebung anfordern (Nachsorge); Therapie verordnen (Nachsorge) | sicher | Bei Verdacht überweist die Praxis zum Röntgen und danach zur weiteren Abklärung, in der Nachsorge fordert sie Bildgebung an und verordnet etwa Physiotherapie. Weitere Überweisungen, zum Beispiel bei neuen Beschwerden, sind nicht aufgeführt. |
| `responsiblePrimaryCarePhysician` | unverändert | — | ohne Schritt | Die zuständige Hausarztpraxis wird bei der Aufnahme oder bei einem Praxiswechsel festgehalten. Die Pfadmodelle setzen sie voraus, zeigen aber keinen Schritt, in dem sie erfasst wird. Lücke im Modell: Es fehlt ein Schritt, in dem die zuständige Hausarztpraxis bei der Aufnahme erfasst und bei einem Wechsel aktualisiert wird. |
| `riskFactorAndAlert` | 0.1.1 (neu) | Anamnese & körperl. Untersuchung durchführen (Initialer Einstieg); Anamnese durchführen (Nachsorge) | wahrscheinlich | Allergien, Gerinnungsstörungen und andere Warnhinweise werden üblicherweise in der Anamnese erfragt. Genannt sind sie dort nicht; mit Risikofaktoren ist in der Nachsorge vor allem das Rauchen gemeint. |
| `socialSituation` | 0.1.1 | Anamnese durchführen (Nachsorge); Symptom- und Bedürfniserhebung (Palliativversorgung); Anamnese & körperl. Untersuchung durchführen (Initialer Einstieg) | sicher | In der Anamnese der Nachsorge werden sozialmedizinische Aspekte erfragt, in der Palliativversorgung gehört die soziale Situation zur Bedürfniserhebung. Bei der Erstvorstellung ist nur die Berufs- und Familienanamnese genannt. |
| `standardizedAssessmentScore` | 0.1.1 | Symptom- und Bedürfniserhebung (Palliativversorgung); hausärztliche Mitbetreuung durchführen (Behandlung) | grob | Die Symptom- und Bedürfniserhebung sieht geprüfte Fragebögen vor, gilt aber nur für nicht heilbar Erkrankte. Bei der Erstvorstellung nennt das Modell nur ECOG und Karnofsky-Index. Sonst bleibt die allgemeine hausärztliche Mitbetreuung, die kein Assessment nennt. Lücke im Modell: Außerhalb der Palliativversorgung fehlt ein Schritt, in dem die Hausarztpraxis bei Verdacht ein Assessment durchführt, zum Beispiel zur Stimmung. |
| `tnmStage` | 0.1.1 (neu) | Patient:in im Lungentumorboard besprechen (nach den Untersuchungen) (Diagnostik); pTNM-Staging durchführen (Behandlung); Bildgebende Staging-Untersuchungen, Lane Radiologie (Diagnostik) | sicher | Das klinische Stadium steht im Bericht des Tumorboards und stützt sich auf die Bildgebung, das pathologische wird nach der Operation bestimmt. Die Übernahme in die Hausarztakte ist nicht dargestellt. Lücke im Modell: Es fehlt ein Schritt, in dem die Hausarztpraxis das Tumorstadium in ihre Akte übernimmt. |
| `treatmentIntent` | 0.1.1 (neu) | Tumorboard (Behandlungsplanung); Thorax-Onkologisches Tumorboard durchführen (Behandlung) | wahrscheinlich | Ob die Behandlung auf Heilung oder Linderung zielt, legt üblicherweise das Tumorboard mit seiner Therapieempfehlung fest, auch bei einer Änderung im Verlauf. Das Therapieziel nennen die Schritte nicht ausdrücklich. |
| `treatmentSideEffectOrComplication` | 0.1.1 | Anamnese durchführen (Nachsorge); Komplikation oder Toxizität vorhanden? (Nachsorge); hausärztliche Mitbetreuung durchführen (Behandlung); Monitoring (während Immun-(Kombinations-)Therapie) durchführen (Behandlung) | sicher | In der Nachsorge werden Komplikationen in der Anamnese erfragt und nach der Befundbesprechung beurteilt. Während der Therapie fallen sie in der Hausarztpraxis oder bei der Überwachung in der Klinik auf, die nur für Immuntherapien dargestellt ist. |
| `treatmentStatus` | 0.1.1 (neu) | weitere Therapiephase / -linie? (Klinik/Zentrum) (Behandlung); weitere Therapiephase / -linie? (Hausärztliche Praxis) (Behandlung) | wahrscheinlich | Nach jeder Therapiephase wird entschieden, ob weiterbehandelt wird; daraus ergibt sich, ob die Therapie läuft oder abgeschlossen ist. Erhaltungstherapie und Beobachtung unterscheidet das Modell nicht. |
| `tumorBoardDecision` | 0.1.2 | Tumorboard (Behandlungsplanung); Thorax-Onkologisches Tumorboard durchführen (Behandlung); molekulares Tumorboard (Behandlungsplanung); Patient:in im Lungentumorboard besprechen (nach den Untersuchungen) (Diagnostik) | sicher | In jeder dieser Tumorkonferenzen entsteht ein Beschluss. Am wichtigsten ist die Konferenz der Behandlungsplanung, weil dort die Behandlung empfohlen wird; das molekulare Tumorboard ist nur bei Metastasen vorgesehen. |
| `tumorHistology` | 0.1.1 (neu) | Material untersuchen (Diagnostik); pTNM-Staging durchführen (Behandlung) | sicher | Die Pathologie bestimmt den Tumortyp am entnommenen Gewebe und hält ihn im Befund fest. Wird ohne vorherige Gewebeprobe operiert, geschieht das am Operationspräparat; dafür zeigt das Modell nur die Stadienbestimmung nach der Operation. Lücke im Modell: Es fehlt ein Schritt, in dem die Hausarztpraxis die Histologie in ihre Akte übernimmt. |
| `tumorLocalisation` | 0.1.1 (neu) | CT durchführen Thorax + Oberbauch (EK 6.4) (Initialer Einstieg); CT durchführen Thorax + Oberbauch (EK 6.4), Zugang über Überweisung (Diagnostik); CT durchführen Thorax + Oberbauch (EK 6.4), Zugang über Notaufnahme (Diagnostik) | wahrscheinlich | Den Sitz des Tumors bestimmt die Radiologie üblicherweise in der CT des Brustkorbs, je nach Zugangsweg ambulant oder in der Klinik. Die Lokalisation nennen die Schritte nicht ausdrücklich. Lücke im Modell: Es fehlt ein Schritt, in dem die Hausarztpraxis die Tumorlokalisation in ihre Akte übernimmt. |
| `workIncapacityCertificate` | 0.1.1 (neu) | hausärztliche Mitbetreuung durchführen (Behandlung) | grob | Die Hausarztpraxis bescheinigt die Arbeitsunfähigkeit üblicherweise im Rahmen der Mitbetreuung während der Tumortherapie. Bescheinigungen nennt dieser weite Schritt nicht, und für die Zeit danach passt kein Schritt. Lücke im Modell: Es fehlt ein Schritt, in dem die Hausarztpraxis die Arbeitsunfähigkeit bescheinigt oder verlängert. |

### 39.5 Prüfergebnisse

| Prüfung | Ergebnis |
| --- | --- |
| `scripts/validate.py` | 175 von 175 Elementen gültig |
| Feldvergleich mit dem Stand vor der Änderung, maschinell | nur Verweise, Versionsnummern, Versionsgeschichte und die drei offenen Punkte aus 39.3 geändert; die übrigen 65 Elemente unverändert |
| Verweise gegen die Modelldateien, maschinell | alle 356 IDs vorhanden; Beschriftungen der 226 neuen Verweise stimmen bis auf die Bereinigungen aus 39.3 |
| Lizenz und Datenschutz, Zenodo-Metadaten, Agent-Skills, generierte Sichten | ohne neuen Befund |
| Unabhängige Gegenprüfung (zwei Runden mit je drei KI-Agenten) | alle 119 Zeilen und 226 Verweise gegen YAML und Modelldateien: kein falscher Verweis; 19 Punkte zu Begründungen, Einschätzungen, Beschriftungen und Dokumentation, alle behoben, die Texte zweier offener Punkte nach eigener Freigabe (39.3) |

Gegenüber der freigegebenen Vorlage sind die Schritte unverändert. Geändert sind nach der Gegenprüfung drei Einschätzungen
(`ctAbdomenFollowUp`, `systemicTherapyRegimen`, `advanceDirectiveDocument`: „wahrscheinlich“ statt „sicher“), die Begründung oder Lücke
bei elf Elementen und der Zusatz „(nach den Untersuchungen)“ beim Lungentumorboard, weil der Diagnostikpfad zwei gleichnamige Schritte hat.

### 39.6 Offen

- **Klinische Prüfung** der Zuordnung, vor allem der 19 groben.
- **Auffälligkeiten in den Pfadmodellen** (nicht hier geändert, dem Pfad-Repository gemeldet am 2026-12-26 als
  [Issue 177](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway/issues/177)):
  - Nachsorge: Bei „Weiterbehandlung (Rezidiv, Neubildung) notwendig?“ wirken die Ausgänge „Ja“ und „Nein“ vertauscht. „Rezidiv oder
    Neubildung vorhanden?“ wird nur bei unauffälliger Bildgebung erreicht, „Komplikation oder Toxizität vorhanden?“ nur nach angeforderter
    Diagnostik, „Abschluss der Nachsorge dokumentieren“ nur bei einem Rezidiv oder einer Neubildung.
  - Behandlung: Der Schritt „Monitoring“ nennt nur die Immuntherapie und ihre Kombinationen; eine ärztliche Verlaufskontrolle für jede
    Systemtherapie fehlt. Nach der letzten Therapiephase führt der Weg nur in die Nachsorge, die Stadium IV unter Systemtherapie ausschließt.
  - Palliativversorgung: Das Feststellen der Sterbephase liegt nur auf dem Weg mit hoher Komplexität.
  - Ein Schritt für die Aufnahme von Patient:innen mit Stammdaten fehlt in allen Modellen.
  - Nicht in Issue 177 enthalten: „Abschluss der Nachsorge dokumentieren“ (noch nicht gemeldet) und der Weg nach der letzten
    Therapiephase (steht schon in [Issue 137](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway/issues/137), Punkt 2).
- **Bei neuen Fassungen der Pfadmodelle** die IDs erneut abgleichen; eine automatische Prüfung gibt es nicht.
- ~~**Abnahmemappe** (§38): Nach dem Zusammenführen beider Pull Requests neu erzeugen, damit die Spalte „Schritt im Pfadmodell“ stimmt.~~ erledigt 2026-12-25, siehe §38

---

## 40 Kennzeichnung als Entwurf und als KI-gestützt erstellt (2026-12-26)

**Anlass:** Weisung der Maintainer:in vom 2026-12-26: Der Katalog soll überall als Entwurf erkennbar sein, die KI-Nutzung ebenso.
**Umsetzung:** KI-gestützt (Claude Opus 5.6). **Inhalt der Datenelemente:** unverändert, ebenso Versionen und Status.

### 40.1 Ausgangslage

| Ort | Entwurf erkennbar | KI-Nutzung erkennbar |
| --- | --- | --- |
| `README.md`, `AI_USAGE.md`, `NOTICE.md`, Abnahmemappe | ja | ja |
| Elementdateien (175) | nur im Feld `publication_status` am Ende der Datei | nur bei den 51 Elementen der Früherkennung (`authors`) |
| `docs/phases-overview.md`, `catalog/README.md`, `catalog/statistics.md`, `catalog/data-dictionary.md` | kein Hinweis am Anfang | nein |
| `catalog/data-dictionary.csv` | Spalte `publication_status` | nein |
| `catalog/codings.csv`, `mappings.csv`, `references.csv` | nein | nein |
| `DISCLAIMER.md`, `CITATION.cff`, `.zenodo.json` | ja | nein |
| FHIR Logical Model (auf Abruf erzeugt) | nur Feld je Element | nein |

### 40.2 Änderungen

| Gegenstand | Änderung | Grund |
| --- | --- | --- |
| alle 175 Elementdateien | erste Zeile als Kommentar: Status, „klinisch nicht geprüft“, „KI-gestützt erstellt“, Verweis auf `AI_USAGE.md` und `DISCLAIMER.md` | auch eine einzeln geöffnete oder weitergegebene Datei soll erkennbar sein |
| `scripts/_marking.py` (neu) | setzt die Zeile aus `publication_status`, `--check` prüft; Texte für die Sichten an einer Stelle | eine Quelle für alle Hinweise |
| `scripts/validate.py` | fehlende oder veraltete Zeile ist ein Fehler (läuft in der CI) | die Zeile geht beim Neuschreiben einer YAML-Datei sonst verloren |
| `scripts/build-catalog.py` | Hinweis am Anfang der vier Markdown-Sichten, Zahl und Status aus dem Bestand berechnet; Spalten `publication_status` und `ai_usage` in allen vier CSV-Dateien (flache CSV 34 → 35 Spalten) | Sichten werden getrennt vom Repository weitergegeben |
| `scripts/build-fhir-logical-models.py` | Hinweis in README, Logical Model und SUSHI-Konfiguration, Kopfzeile je Instanz | wie oben |
| `scripts/import-elicitation-workbook.py`, `schemas/TEMPLATE.element.yaml` | neue Entwürfe tragen die Zeile von Anfang an | Vollständigkeit |
| `elements/README.md` (neu), `elements/screening/README.md`, `elements/initial-entry/README.md` | Hinweis am Anfang | Einstieg über die Ordneransicht |
| `README.md` | Badge „Status: Entwurf, nicht klinisch geprüft“; Spaltenzahl und Beschreibung der Sichten | Erkennbarkeit auf den ersten Blick |
| `DISCLAIMER.md` (deutsch und englisch), `CITATION.cff`, `.zenodo.json` | KI-Nutzung ergänzt; auf Zenodo wirkt das erst mit dem nächsten Release | Metadaten stehen ohne das Repository |
| `AI_USAGE.md` | §5.2 neu gefasst, §3 (Einsatz am 2026-12-25 vervollständigt, 2026-12-26 ergänzt), §9, §11 Nr. 4 | Disklosure auf aktuellem Stand |
| `AGENTS.md`, `docs/howto-add-element.md`, `docs/methodology.md`, `GLOSSARY.md` §21 | Regel und Begriff `ai_usage` erklärt | Doku-Konsistenz |

### 40.3 Prüfergebnisse

| Prüfung | Ergebnis |
| --- | --- |
| `scripts/_marking.py --check` | 175 von 175 Dateien mit aktueller Zeile |
| Vergleich mit `dev`, maschinell | in jeder Elementdatei genau eine Zeile mehr, sonst nichts geändert; die CSV-Dateien enthalten außer den neuen Spalten dieselben Werte |
| `scripts/validate.py`, `scripts/build-catalog.py --check`, `scripts/check-license-privacy.py`, `scripts/check-zenodo-metadata.py`, Skill-Prüfung | ohne neuen Befund |
| FHIR-Export mit SUSHI 3.20.0 übersetzt | 52 Fehler, vor und nach der Kennzeichnung dieselben (siehe 40.4) |

### 40.4 Offen

- **GitHub-Seite des Repositorys:** Die Kurzbeschreibung nennt weder Entwurf noch KI-Nutzung, das Thema `ai-assisted` fehlt
  (`AI_USAGE.md` §11 Nr. 3). Beides ist eine Einstellung auf GitHub und braucht eine eigene Freigabe.
- **Zenodo:** Der veröffentlichte Eintrag zu `v0.3.0-rc.1` nennt den Entwurfsstatus, die KI-Nutzung noch nicht.
- **FHIR-Export:** Er lässt sich seit der Aufnahme der Früherkennung nicht fehlerfrei übersetzen. 51 Fehler kommen daher, dass das
  Modell die Tumorentität als Pflichtfeld führt, 51 Elemente der Früherkennung aber keine haben. Ein Fehler steckt in
  `pulmonaryNoduleFinding` (Text statt Adresse in `profile_or_url`). Behoben am 2026-12-27 (§41.4).

## 41 Diagnostik und Therapie in den Katalog aufgenommen (2026-12-27)

Auftrag der Maintainer:in (Chat, 2026-12-26): für die verbleibenden Phasen Diagnostik (`diagnostics`) und Therapie
(`treatment`) die Datenelemente entlang der Pfadmodelle aus den Primärquellen ziehen, nichts vermuten und immer nachlesen.
Modell der Hauptsitzung und der KI-Agenten: Claude Opus 5.6.

### 41.1 Quellen (Abruf 2026-12-26)

| Quelle | Stand | Prüfung auf neuere Fassung |
| --- | --- | --- |
| Pfadmodelle Diagnostik, Behandlungsplanung, Behandlung, übergreifendes Modell | `v0.7.0-rc.3` (Commit `288f678`) | im Branch `dev` unverändert (Commit `dba99d6`) |
| S3-LL Lungenkarzinom | 5.1, Juli 2026 | keine |
| S3-LL Supportive Therapie | 2.1, Juni 2026 | keine |
| S3-LL Psychoonkologie | 2.1, August 2023 | keine |
| S3-LL Palliativmedizin | 3.1, Dezember 2026 | keine; mehrere Qualitätsindikatoren sind neu oder geändert, darunter QI 13 zur nicht medikamentösen Hilfe bei Atemnot (41.6) |
| Onkopedia NSCLC, SCLC | April 2025, August 2026 | keine |
| Deutsche Krebsgesellschaft: Erhebungsbogen Lunge K1, Datenblatt K1.1, FAQ, Erhebungsbögen Pathologie P1, Radioonkologie O1, ambulante Onkologie E1 | 11.12.2026; 15.12.2026; 11.12.2026; 11.12.2026; 30.10.2026; 28.07.2026 | Fassungen für das Auditjahr 2027. Durchgestrichene Stellen der Word-Dateien gelten nicht und wurden vor der Auswertung entfernt |
| Einheitlicher onkologischer Basisdatensatz | Feldbeschreibung 2021 (BAnz AT 12.07.2021 B4), XML-Schema 3.1.0 vom 14.10.2026 | Schema 3.1.0 ist die neueste Fassung; die Register wollen es ab 01.04.2027 annehmen |
| G-BA Mindestmengenregelungen, ASV-Richtlinie | in Kraft 06.08.2026 bzw. 22.09.2026 | keine |
| SGB V §§ 27b, 64e, 65c; SGB VII §§ 9, 193, 202; UVAV §§ 2, 3, 5, 7; StrlSchG §§ 83, 85; StrlSchV §§ 115, 119, 124; GenDG §§ 3, 8, 9, 14; GenDV; BKRG; Sächsisches Krebsregistergesetz; BGB §§ 630c–630f; BKV | Online-Fassungen vom 2026-12-26 | gelesen |

Nur das Landesrecht von Sachsen wurde gelesen. Das Modell zum Studieneinschluss blieb außen vor, weil es das
Programm MASTER beschreibt. Internationale Leitlinien dienen nicht als Grundlage.

### 41.2 Entscheidungen der Maintainer:in (2026-12-27)

Freigabe im Chat: „Ja, alles übernehmen“. Grundlage war eine Liste mit allen 145 neuen Elementen (Definition, Werte, Codes,
Belege, offene Punkte, Empfehlung je Element), den Änderungen an 70 vorhandenen Elementen, Glossar, Quellen, Kennzeichnung (§40)
und den Korrekturen am FHIR-Export.

| Nr. | Frage | Freigegeben |
| --- | --- | --- |
| 1 | Sieben Elemente mit schwächerer Grundlage aufnehmen? | Ja, alle sieben: `sharedDecisionDocumentation`, `spreadThroughAirSpaces`, `paraneoplasticSyndrome`, `palliativeCareInTreatmentPlanning`, `fertilityPreservationCounselling`, `tumorCellContent`, `offLabelUse`. |
| 2 | Erste Therapielinie in der Phase Therapie führen, alle weiteren Linien in der Verlaufskontrolle (Surveillance)? | Ja. |
| 3 | Bekommt eine Erhaltungstherapie einen eigenen Eintrag mit derselben Liniennummer? | Ja. |
| 4 | Lungenfunktion und Operationsrisiko aufnehmen, obwohl Kapitel 6.7 der S3-Leitlinie Lunge ausgesetzt ist? | Ja, aber ohne Grenzwerte. |
| 5 | Bei diesen Punkten von früheren Entscheidungen abweichen? | Ja, bei allen elf Punkten (Tabelle unten). |
| 6 | Vorhandene Elemente in den neuen Phasen mitnutzen, statt sie zu verdoppeln? | Ja. |
| 7 | Drei neue Elemente in der Phase Palliativversorgung führen? | Ja: `goalOfCare`, `dateOfDeath` und `tumorRelatedDeath`. |
| 8 | Die Lesart „0..* gilt je Patient:in über alle Linien und Behandlungen“ im Glossar festhalten? | Ja, in GLOSSARY § 21. |
| 9 | Aufzeichnungen zum Strahlenschutz und Angaben für andere Phasen später behandeln? | Ja, in eigenen Durchgängen. |
| 10 | Wer prüft Thoraxchirurgie, Strahlentherapie und Pathologie? | offen, siehe 41.6 |

Abweichungen von Entscheidungen und Empfehlungen vom Dezember 2026:

| Früher | Jetzt | Grund |
| --- | --- | --- |
| Datum und Zugang der Operation nur als Teilangaben (r1-8) | Eigene Elemente `lungResectionDate` und `surgicalApproach` | Kennzahl 14 der DKG und das Krebsregister brauchen das Datum, Kennzahl 13 zählt den Zugang (videoassistiert, VATS, oder roboterassistiert, RATS). |
| Zählung der Lymphknoten in einem Element (r1-2) | Zwei Elemente: `examinedLymphNodeCount` und `involvedLymphNodeCount` | Das Register führt zwei Felder (6.7 und 6.8). |
| Empfehlung des molekularen Tumorboards nur als Teilangabe | Eigenes Element `molecularTumorBoardRecommendation` | Die Genomdatenverordnung verlangt feste Felder dafür. |
| `treatmentRelatedDeath` als eigenes Element (Entscheidung der Maintainer:in Nr. 15; r3-3, r5-2) | Nicht aufgenommen | Nur eine internationale Quelle nennt die Angabe. Die 30-Tage-Letalität ergibt sich aus Operations- und Sterbedatum. |
| `reasonForNoAnticancerTreatment` als eigenes Element (r5-5) | Zurückgestellt | Keine gelesene deutsche Quelle fragt nach dem Grund. |
| Je Phase ein eigenes Element (Entscheidung 4) | `palliativeNeedsAssessment` gilt in jeder Phase | Es ist dieselbe Erhebung mit denselben Instrumenten. Mitgenutzte vorhandene Elemente: siehe Frage 6. |
| Ende der Lokaltherapie als eigenes Element `localTherapyCompletionDate` (Entscheidung der Maintainer:in Nr. 5) | Nicht aufgenommen | Das Ende steht in `lungResectionDate` und `radiotherapyPeriod`. Ein eigenes Feld würde das Datum doppelt führen. |
| Information über Psychoonkologie, Selbsthilfe und psychosoziale Beratung als drei Elemente (ergaenzungen-3, -21, -22) | Ein Element `supportServicesInformation` mit Liste | Es ist dieselbe Angabe mit Datum. Die Qualitätsindikatoren lassen sich aus den Werten zählen. |
| Schwere einer Komplikation nach Clavien-Dindo (ergaenzungen-26, D42) | Skala entfällt; die Frage bleibt beim Element offen | Die gelesenen deutschen Quellen nennen die Skala für die Lunge nicht. |
| Pathologischer Befund nur für die einzelne Metastase (D6, Empfehlung) | `metastasisPathologyFinding` gilt für jeden metastasenverdächtigen Befund | Empf. 6.13 der S3-Leitlinie Lunge verlangt die Sicherung nicht nur bei einer einzelnen Metastase. |
| Ansprechen nach Radiochemotherapie: U = SNOMED CT 385432009 „Not applicable“ (D44) | U = 1156316003 „Cannot be determined“, dazu alle zehn Schlüssel des Registers | Eine Beurteilung, die unmöglich ist, ist nicht dasselbe wie eine, die nicht zutrifft. |

### 41.3 Vorgehen und Gegenprüfung

1. **Quellentexte:** alle Quellen als Text mit gedruckter Seitenzahl aufbereitet; Kennzahlen, Empfehlungen und Felder als Liste.
2. **Auszug je Pfadschritt:** zwölf Bereiche, je ein KI-Agent mit eigener Quellenlektüre. Ergebnis: 353 Kandidaten mit
   1716 Belegen. Ein Skript hat jede Belegstelle im Volltext gesucht (Seite und Wortlaut); es blieb kein Fehler.
3. **Zusammenführung** in der Hauptsitzung: 145 neue Elemente, 41 vorhandene mitgenutzt, 46 nicht aufgenommen (mit Grund).
4. **Kritik der Liste:** drei unabhängige KI-Agenten suchten nach Lücken, Dubletten und falschem Zuschnitt
   (27 mögliche Lücken und 72 Hinweise zum Zuschnitt; alle bearbeitet).
5. **Entwürfe:** 24 Pakete, je ein KI-Agent; danach je Paket ein zweiter Agent, der jede Angabe widerlegen sollte
   (681 Berichtigungen).
6. **Schlussprüfung** in der Hauptsitzung: Harmonisierung verwandter Elemente, Codes, Beziehungen, Pfadschritte.
7. **Prüfung der Freigabeliste** durch vier weitere KI-Agenten: 41 Befunde, alle eingearbeitet.

Die 119 nicht freigegebenen Entwürfe zu diesen Phasen vom Dezember 2026 (`docs/reviews/2026-12-03-quellen-extraktion/`) dienten nur
als Hinweis. Kein Text wurde ungeprüft übernommen.

### 41.4 Änderungen

**145 neue Elemente**, Version 0.1.0, Status `AuthorDraft`. Quellen und Fundstellen stehen in jedem Element.

| Gruppe | Elemente |
| --- | --- |
| Diagnostik: Bildgebung und Ausbreitung | `stagingCtThoraxAbdomen`, `stagingPetCt`, `stagingBrainImaging`, `supplementaryStagingImaging`, `regionalLymphNodeImagingFinding`, `regionalLymphNodeInvolvementPattern`, `clinicalTnmClassification`, `distantMetastasisSite`, `stageIIIAN2Subgroup`, `sclcDiseaseExtent`, `oligometastaticDiseaseStatus`, `oligometastaticBurden` |
| Diagnostik: Gewebeprobe und Sicherung der Diagnose | `tissueSamplingProcedure`, `tissueSamplingDate`, `diagnosticProcedureInformedConsent`, `lungLesionPathologyFinding`, `regionalLymphNodePathologyFinding`, `metastasisPathologyFinding`, `pleuralFluidCytologyFinding`, `diagnosisConfirmationMethod`, `cancerDiagnosisDate`, `reasonForNoPathologicalConfirmation` |
| Diagnostik: Pathologie und molekulare Befunde | `structuredPathologyReport`, `pathologySpecimen`, `immunohistochemicalMarkerExpression`, `proliferationIndexKi67`, `histologicGradeDiagnostics`, `pdl1TumorProportionScore`, `pdl1ImmuneCellScore`, `molecularPathologyTesting`, `driverAlterationFinding`, `tumorCellContent`, `specimenAdequacyForBiomarkerTesting`, `tumorClonalityAnalysis`, `geneticTestingConsent` |
| Diagnostik: Vorstellung, Mitteilung und Meldung | `occupationalDiseaseSuspicionReport`, `pretherapeuticWeightLoss`, `paraneoplasticSyndrome`, `primaryTumorLaterality`, `previousMalignancy`, `primaryTumorImagingFinding`, `ecogPerformanceStatusDiagnostics`, `diagnosisCommunication`, `cancerRegistryNotification`, `cancerRegistryPatientInformation` |
| Therapie: Operabilität und Tumorboard | `operabilityAssessment`, `resectabilityClassification`, `pulmonaryFunctionTestTreatment`, `surgicalRiskAssessment`, `geriatricAssessment`, `tumorBoardPresentation`, `finalPretherapeuticTumorBoardDecisionDate`, `tumorBoardTherapyRecommendation`, `tumorBoardRecommendationAgainstResection`, `tumorBoardRecommendationDeviation`, `tumorBoardGuidelineDeviation`, `molecularTumorBoardPresentation`, `molecularTumorBoardRecommendation` |
| Therapie: Gespräche, Aufklärung und Einwilligung | `tumorBoardRecommendationDisclosure`, `sharedDecisionDocumentation`, `secondOpinionInformation`, `treatmentInformedConsent`, `dischargeConversation`, `illnessDisclosureStatus`, `patientEducationAndCounselling` |
| Therapie: Operation | `lungResectionProcedure`, `lungResectionDate`, `surgicalApproach`, `surgeryIntent`, `lymphNodeDissectionExtent`, `operativeReport`, `postoperativeComplication`, `postNeoadjuvantRestaging` |
| Therapie: Pathologie nach der Operation | `resectionPathologyReport`, `resectionSpecimen`, `pathologicalTumorSize`, `tumorExtentAndPleuralInvasion`, `resectionMarginDistance`, `additionalTumorFoci`, `nonNeoplasticLungFinding`, `spreadThroughAirSpaces`, `examinedLymphNodeCount`, `involvedLymphNodeCount`, `pathologicalTnmClassification`, `lymphovascularPerineuralInvasion`, `residualTumorClassification`, `histologicGrade`, `tumorRegressionGrade` |
| Therapie: Bestrahlung und örtliche Verfahren | `radiotherapyCourse`, `radiotherapyPeriod`, `radiotherapyIntent`, `radiotherapyDoseFractionation`, `radiotherapyFractionationScheme`, `radiotherapyTechnique`, `chemoradiotherapySequence`, `radiotherapyEndReason`, `radiotherapyPlanAndRecord`, `justifyingIndicationTreatment`, `priorRadiotherapy`, `radiotherapyReviewVisit`, `localAblativeTherapyOfMetastases`, `responseAfterChemoradiotherapy`, `localInterventionalProcedure` |
| Therapie: Systemtherapie | `systemicTherapyRegimenTreatment`, `systemicTherapyPeriod`, `systemicTherapyCycleCount`, `systemicTherapyEndReason`, `adverseEventCtcaeTreatment`, `checkpointInhibitorEligibility`, `offLabelUse`, `thromboembolismProphylaxis`, `laboratoryPanelTreatment`, `immunotherapySafetyAssessment`, `systemicTherapySetting`, `systemicTherapyIntent`, `platinumEligibility`, `plannedSystemicTherapyDuration` |
| Therapie: Supportive Therapie | `supportiveMeasure`, `emetogenicRiskLevel`, `antiemeticProphylaxis`, `febrileNeutropeniaRiskClass`, `neurotoxicityAssessment`, `extravasationEvent`, `boneProtectiveTherapy`, `dentalExamForAntiresorptiveTherapy`, `audiometryForCisplatin`, `cardiovascularBaselineRisk`, `fertilityPreservationCounselling`, `nutritionalCounselling` |
| Therapie: Psychosoziale Versorgung und Beratung | `malnutritionScreening`, `oncologicalBaselineScreening`, `psychoOncologicalDiagnosticInterview`, `supportServicesInformation`, `socialServiceCounselling`, `psychosocialDistressScreening` |
| Therapie und Palliativversorgung: Nicht heilbare Erkrankung | `goalOfCare`, `palliativeNeedsAssessment`, `palliativeCareOfferDate`, `palliativeCareInTreatmentPlanning`, `incurableDiseaseStatus` |
| Zentrum, Studie und Todesfall | `genomeSequencingProjectParticipation`, `centreCaseStatus`, `clinicalTrialParticipation`, `dateOfDeath`, `tumorRelatedDeath` |

In der Phase `palliative` stehen davon `goalOfCare`, `dateOfDeath` und `tumorRelatedDeath`.

**70 vorhandene Elemente**, davon vier brechend mit neuer ID (mit † markiert):

| Element | Version | Änderung | Quelle / Begründung |
| --- | --- | --- | --- |
| `tnmStage` | 0.1.1 | Abgrenzung zu `clinicalTnmClassification` und `pathologicalTnmClassification` ergänzt; Wertebereich der Stadiengruppen genannt; offenen Punkt I1 entschieden; beide TNM-Elemente als Teile verknüpft; führende Elemente der Registerfelder genannt. | S3-LL Lungenkarzinom 5.1, Tab. 26, S. 161; MII KDS Onkologie 2026.0.3 |
| `cancerDiagnosis` | 0.1.1 | Abgrenzung zu `cancerDiagnosisDate`, `diagnosisConfirmationMethod`, `primaryTumorLaterality` und `previousMalignancy` ergänzt; offenen Punkt I1 entschieden; neuen offenen Punkt zum Kennzeichen der Diagnosesicherheit ergänzt; führende Elemente der Registerfelder 5.6 und 5.9 genannt. | oBDS 3.1.0, Felder 5.6, 5.7, 5.8 und 5.9; ASV-Richtlinie, Anlage 1.1 a, Tumorgruppe 5, Nr. 3.3, S. 59 |
| `tumorLocalisation` | 0.1.1 | Abgrenzung zu `primaryTumorLaterality`, `primaryTumorImagingFinding`, `resectionPathologyReport` und `distantMetastasisSite` ergänzt; offenen Punkt I1 entschieden; `primaryTumorLaterality` als Teil verknüpft. | oBDS 3.1.0, Feld 5.8; S3-LL Lungenkarzinom 5.1, Empf. 6.46, S. 162 |
| `tumorHistology` | 0.1.1 | Abgrenzung zu den Berichten der Pathologie, zum Tag der Entnahme, zum Differenzierungsgrad und zu den Markern ergänzt. | S3-LL Lungenkarzinom 5.1, Kap. 6.6, S. 162 ff., und Tab. 47, S. 515; oBDS 3.1.0, Feld 6.1 |
| `diagnosticReportDocument` | 0.1.2 | Abgrenzung zu `structuredPathologyReport` und `resectionPathologyReport` ergänzt; beide Berichte als Teile verknüpft; Nuklearmedizin als Rolle ergänzt (Bericht zur PET/CT). | S3-LL Lungenkarzinom 5.1, Tab. 46 und 47, S. 514 bis 517 |
| `molecularRetestingCtdna` | 0.1.2 | Abgrenzung zu `molecularPathologyTesting` ergänzt. | S3-LL Lungenkarzinom 5.1, Empf. 6.61, S. 175, und Empf. 8.151, S. 387 |
| `molecularResistanceFinding` | 0.2.1 | Abgrenzung zu `driverAlterationFinding` ergänzt; Verweis im offenen Punkt I2 angepasst. | S3-LL Lungenkarzinom 5.1, Empf. 6.61, S. 175 |
| `recurrenceOrSecondPrimary` | 0.1.2 | Abgrenzung zu `distantMetastasisSite`, `previousMalignancy` und `tumorClonalityAnalysis` ergänzt. | oBDS 3.1.0, Felder 11.1 und 11.2 |
| `invasiveWorkupProcedure` | 0.1.1 | Abgrenzung und Beziehung zu `tissueSamplingProcedure` ergänzt; offenen Punkt I1 entschieden. | S3-LL Lungenkarzinom 5.1, Empf. 5.13, S. 80, und Kap. 6.3.3, S. 128 ff. |
| `screeningCaseConference` | 0.1.1 | Abgrenzung zu `tumorBoardPresentation` ergänzt; offenen Punkt I1 entschieden; Fundstelle DKG 1.2.6.c ergänzt. | DKG-Erhebungsbogen Lunge K1, Nr. 1.2.6.c |
| `justifyingIndication` | 0.1.1 | Abgrenzung zu `justifyingIndicationTreatment` ergänzt; offenen Punkt I2 ergänzt. | StrlSchG § 83 Abs. 3 und § 85 Abs. 1 |
| `ecogPerformanceStatusInitialEntry` | 0.1.1 | Abgrenzung zu `ecogPerformanceStatusDiagnostics` ergänzt; offenen Punkt I1 angepasst; führendes Element des Registerfelds 12.1 genannt. | oBDS 3.1.0, Feld 12.1; S3-LL Lungenkarzinom 5.1, Empf. 8.80, S. 288 |
| `presentingSymptom` | 0.1.1 | Abgrenzung zu `pretherapeuticWeightLoss` und `paraneoplasticSyndrome` ergänzt. | S3-LL Lungenkarzinom 5.1, Empf. 8.34, S. 235; Onkopedia SCLC (August 2026), Tab. 1 |
| `patientContactMasterData` | 0.1.1 | Offenen Punkt I2 entschieden (eigene Elemente vorhanden). | S3-LL Lungenkarzinom 5.1, Empf. 3.1, S. 42; § 202 SGB VII |
| `tumorBoardDecision` | 0.1.2 | Abgrenzung zu den Elementen der Tumorkonferenz und zur Operabilität ergänzt; offenen Punkt I1 entschieden; acht Teilangaben als Teile verknüpft; führende Elemente der Registerfelder genannt. | oBDS 3.1.0, Felder 18.1, 18.2, 19.1 und 19.2; S3-LL Lungenkarzinom 5.1, Empf. 8.26, S. 233, und Empf. 17.2, S. 501 |
| `treatmentIntent` | 0.1.1 | Abgrenzung zu `surgeryIntent`, `radiotherapyIntent`, `systemicTherapyIntent` und `goalOfCare` ergänzt; offenen Punkt I1 entschieden; führende Elemente der Registerfelder genannt. Kardinalität von 1..1 auf 0..* gelockert; Häufigkeit von „je Linie“ auf „je Therapieentscheidung“ geändert; offenen Punkt I2 entschieden (ohne tumorgerichtete Therapie kein Eintrag, das Ziel steht in `goalOfCare`). | oBDS 3.1.0, Felder 13.1, 14.1 und 16.1; BPMN-Modell Übergreifender Pfad, Ergebnis „Keine tumorgerichtete Therapie (Best Supportive Care)“; S3-LL Palliativmedizin 3.1, S. 146 |
| `patientGoalsAndPreferences` | 0.1.1 | Abgrenzung zu `goalOfCare` und `sharedDecisionDocumentation` ergänzt. | S3-LL Palliativmedizin 3.1, Kap. 8.2 und 8.3, S. 143 bis 147; S3-LL Lungenkarzinom 5.1, Empf. 7.1, S. 191 |
| `treatmentDecisionDocumentation` | 0.1.1 | Abgrenzung zu `goalOfCare` und `sharedDecisionDocumentation` ergänzt; `goalOfCare` als Teil verknüpft. | S3-LL Palliativmedizin 3.1, Kap. 8.2 und 8.3, S. 143 bis 147 |
| `cancerTreatmentHistory` | 0.1.1 | Abgrenzung zu den Elementen der Therapie und zu `priorRadiotherapy` ergänzt; Behandlungen der Therapiephase verknüpft; führende Elemente der Registerfelder genannt; offener Punkt zur Form der Beziehungen ergänzt. Verweis im offenen Punkt I1 um `systemicTherapyRegimenTreatment` ergänzt. | oBDS 3.1.0, Felder 13 bis 16; StrlSchV § 119 Abs. 3; Folge der neuen Grenze zwischen den beiden Regime-Elementen |
| `ecogPerformanceStatusSurveillance` | 0.1.2 | Abgrenzung zu `ecogPerformanceStatusDiagnostics` ergänzt. | S3-LL Lungenkarzinom 5.1, Empf. 8.80, S. 288 |
| `ecogPerformanceStatus` | 0.1.3 | Abgrenzung zu `ecogPerformanceStatusDiagnostics` und `ecogPerformanceStatusSurveillance` ergänzt; Beziehung zum neuen Element ergänzt. | S3-LL Lungenkarzinom 5.1, Empf. 8.80, S. 288 |
| `weightChangePercent` | 0.1.2 | Abgrenzung zu `pretherapeuticWeightLoss` ergänzt. | S3-LL Lungenkarzinom 5.1, Empf. 8.34, S. 235 |
| `treatmentSideEffectOrComplication` | 0.1.1 | Abgrenzung zu `adverseEventCtcaeTreatment`, `adverseEventCtcae` und `postoperativeComplication` ergänzt; beide neuen Elemente als Unterbegriffe verknüpft. | oBDS 3.1.0, Felder 13.5 und 15.1 bis 15.3 |
| `postTherapyComplication` | 0.1.2 | Abgrenzung zu `postoperativeComplication` und `adverseEventCtcaeTreatment` ergänzt; Verweis auf `adverseEventCtcaeTreatment` auch in der Definition; führende Elemente der Registerfelder genannt. | oBDS 3.1.0, Felder 13.5 und 15.1 bis 15.3 |
| `ctThoraxFinding` | 0.2.1 | Abgrenzung zu `responseAfterChemoradiotherapy` ergänzt; offenen Punkt I2 entschieden. | S3-LL Lungenkarzinom 5.1, Empf. 16.6, S. 497 |
| `prophylacticCranialIrradiationStatus` | 0.1.1 | Abgrenzung zu `radiotherapyCourse` ergänzt; Verweis im offenen Punkt I1 angepasst. Wert „PCI nicht angezeigt“ in Werteliste, Definition und Anleitung ergänzt; offenen Punkt I1 entschieden, I2 um den neuen Wert ergänzt. | S3-LL Lungenkarzinom 5.1, Tab. 45, Qualitätsindikator 15; S3-LL Lungenkarzinom 5.1, Empf. 9.17, S. 427; Empf. 9.26, S. 443; Empf. 9.37, S. 450 |
| `firstFollowUpVisitDate` | 0.1.2 | Offenen Punkt I1 angepasst (Bezugsdatum steht jetzt in drei Elementen der Therapie). | S3-LL Lungenkarzinom 5.1, Empf. 16.4 und 16.5, S. 497 |
| `baselineLaboratoryPanel` | 0.1.1 | Abgrenzung zu `laboratoryPanelTreatment` ergänzt. | Folge des neuen Elements `laboratoryPanelTreatment` |
| `laboratoryPanelSurveillance` | 0.1.1 | Abgrenzung zu `laboratoryPanelTreatment` und `immunotherapySafetyAssessment` ergänzt; offenen Punkt I3 ergänzt. | S3-LL Supportive Therapie 2.1, Empf. 13.3 und Tab. 99, S. 630 |
| `recistResponse` | 0.2.1 | Offenen Punkt I1 um die Werteliste des neuen Elements ergänzt; neuen offenen Punkt zur Datenquelle im Modellvorhaben ergänzt. | oBDS 3.1.0, Feld 17.2 |
| `bodyMassIndex` | 0.1.1 | Offenen Punkt I1 angepasst (Verweis auf `pretherapeuticWeightLoss` statt auf den nicht aufgenommenen Entwurf `bodySurfaceArea`). | S3-LL Lungenkarzinom 5.1, Empf. 8.34, S. 235; Prüfbericht vom Dezember 2026 (kein eigenes Element für die Körperoberfläche) |
| `curativeTreatmentModality` | 0.1.1 | `chemoradiotherapySequence` als Teil verknüpft; führende Elemente der Registerfelder genannt; neuen offenen Punkt zur photodynamischen Therapie ergänzt. Verweis im offenen Punkt I2 auf `systemicTherapyRegimenTreatment` umgestellt. | Eigene Entscheidung r4-3 (Prüfbericht vom Dezember 2026); oBDS 3.1.0, Felder 13.1, 14.1, 14.7 und 16.1; S3-LL Lungenkarzinom 5.1, Empf. 10.17, S. 465; Folge der neuen Grenze zwischen den beiden Regime-Elementen |
| `systemicTherapyRegimen` † | 0.2.0 | Fünf Teilangaben zur Systemtherapie verknüpft; in den Zuordnungen zum Krebsregister und zum FHIR-Profil genannt, wo sie stehen; offenen Punkt I1 um die Frage zur Intention gekürzt, sie ist beantwortet. Auf Systemtherapien ab der zweiten Therapielinie eingegrenzt (Bedeutungsänderung). Fundstellen zu Erstlinie und Konsolidierung stehen jetzt in `systemicTherapyRegimenTreatment`; Fundstellen zur Zweitlinie und zwei Wirkstoffe der Zweitlinie ergänzt. | oBDS 3.1.0, Felder 16.1, 16.2, 16.5, 16.7 und 16.8; S3-LL Lungenkarzinom 5.1, Empf. 9.23, S. 437; Onkopedia NSCLC (April 2025), Kap. 6.1.6.2.2.2, S. 50; Onkopedia SCLC (August 2026), Kap. 6.1.2, S. 26 bis 30 |
| `postInductionEvaluationDate` | 0.1.1 | `adverseEventCtcaeTreatment` als Teil verknüpft. Zuordnung zur Linie um `systemicTherapyRegimenTreatment` ergänzt. | S3-LL Lungenkarzinom 5.1, Empf. 16.9, S. 499 |
| `surveillanceVisit` | 0.1.1 | `adverseEventCtcaeTreatment` als Teil verknüpft. | S3-LL Lungenkarzinom 5.1, Empf. 16.9, S. 499 |
| `pulmonaryFunctionTest` | 0.1.2 | Abgrenzung zu `pulmonaryFunctionTestTreatment` ergänzt. | Onkopedia NSCLC (April 2025), Kap. 5.6.1 mit Tab. 10, S. 20 und 21 |
| `fev1PercentPredicted` | 0.1.2 | Abgrenzung zu `pulmonaryFunctionTestTreatment` ergänzt. | Onkopedia NSCLC (April 2025), Kap. 5.6.1 mit Tab. 10, S. 20 und 21 |
| `dlcoPercentPredicted` | 0.1.2 | Abgrenzung zu `pulmonaryFunctionTestTreatment` ergänzt. | Onkopedia NSCLC (April 2025), Kap. 5.6.1 mit Tab. 10, S. 20 und 21 |
| `noduleSizeMeasurement` | 0.1.1 | Offenen Punkt I3 berichtigt (250 mm³ gilt in drei Empfehlungen). | S3-LL Lungenkarzinom 5.1, Empf. 6.33, S. 137; Empf. 6.42, S. 140; Empf. 6.43 und 6.44, S. 141 |
| `psychoOncologyReferral` | 0.2.1 | Abgrenzung zu `psychosocialDistressScreening` und `psychoOncologicalDiagnosticInterview` ergänzt; klargestellt, dass eine Vermittlung nicht an das Krebsregister gemeldet wird. | DKG-Erhebungsbogen Lunge K1, Nr. 1.4.2; S3-LL Psychoonkologie 2.1, Kap. 7, S. 49 ff. |
| `psychoOncologyContact` | 0.1.1 | Abgrenzung zu `psychoOncologicalDiagnosticInterview` und `socialServiceCounselling` ergänzt. Tag und Dauer des Gesprächs als Teilangaben ergänzt, mit Registerfeld und Fundstellen. | DKG-Erhebungsbogen Lunge K1, Nr. 1.4.2 und 1.5; oBDS 3.1.0, Felder 25.1 und 25.3; DKG-Erhebungsbogen Lunge K1, Nr. 1.4.2; oBDS 2021, Felder 25.1 bis 25.3, S. 31; S3-LL Psychoonkologie 2.1, Kap. 12.2.4, S. 166 |
| `distressThermometerScore` | 0.2.1 | Abgrenzung zu `psychosocialDistressScreening` ergänzt. | DKG-Datenblatt Lunge K1.1, Kennzahl 5; S3-LL Psychoonkologie 2.1, Tab. 8, S. 55 |
| `rehabilitationAndSocialCounselling` | 0.1.1 | Abgrenzung zu `supportServicesInformation` und `socialServiceCounselling` ergänzt; offenen Punkt I2 entschieden; führendes Element des Registerfelds 25 genannt. | S3-LL Lungenkarzinom 5.1, Empf. 8.77, S. 287; DKG-Datenblatt Lunge K1.1, Kennzahl 6 |
| `earlyPalliativeReferral` | 0.1.2 | Abgrenzung zu `palliativeCareOfferDate`, `palliativeCareInTreatmentPlanning` und `palliativeCareTier` ergänzt; `palliativeCareOfferDate` als Teil verknüpft. | S3-LL Lungenkarzinom 5.1, Empf. 8.2 und 8.3, S. 202 |
| `symptomAssessmentInstrument` | 0.1.2 | Abgrenzung zu `palliativeNeedsAssessment` ergänzt. | DKG-Erhebungsbogen Lunge K1, Nr. 9.1 |
| `birthYear` | 0.1.1 | Offenen Punkt I1 um die Vorgabe des Krebsregisters ergänzt. | SächsKRegG § 2 Abs. 4 Nr. 4; oBDS 2021, Feld 3.10 |
| `occupationalHistory` | 0.1.1 | Offenen Punkt I3 um die Angaben für die Anzeige einer Berufskrankheit ergänzt. | UVAV § 5 Abs. 1 Nr. 1 Buchst. k und l |
| `recommendedManagement` | 0.1.1 | Offenen Punkt I5 entschieden (Verfahren und Behandlung ohne Sicherung haben eigene Elemente). | S3-LL Lungenkarzinom 5.1, Empf. 6.37, S. 139, und Empf. 6.43 und 6.44, S. 141 |
| `ctThoraxInitialEntry` | 0.1.1 | Offenen Punkt I3 an das neue Element `stagingCtThoraxAbdomen` angepasst; beide Schritte „CT durchführen“ des Diagnostikmodells ergänzt. | S3-LL Lungenkarzinom 5.1, Empf. 6.5, S. 121 |
| `workupOutcome` | 0.1.1 | Neuen offenen Punkt zur Geltung in der Diagnostik ergänzt. | BPMN-Modell Übergreifender Pfad, Ereignis „Kein Lungenkarzinom“ |
| `priorScreeningImagesAvailability` | 0.1.1 | Neuen offenen Punkt zu mitgebrachten CT-Bildern in der Diagnostik ergänzt. | BPMN-Modell Diagnostik, Entscheidung „Hat Patient:in CT-Befund/-Bild dabei?“ |
| `comorbidity` | 0.1.2 | Neuen offenen Punkt zur Angabe „keine Begleiterkrankungen bekannt“ ergänzt. | BPMN-Modell Behandlungsplanung, Entscheidung „Komorbiditäten vorhanden?“ |
| `initialEntryOutcome` | 0.1.1 | Neuen offenen Punkt zum Ende der Abklärung in der Klinik ergänzt. | BPMN-Modell Diagnostik, Entscheidung „Verdacht auf Lungenkarzinom?“ |
| `abnormalResultDiscussion` | 0.1.1 | Offenen Punkt I4 um die Gespräche in der Klinik ergänzt. | BPMN-Modell Diagnostik, Schritt „Befundbesprechung mit Patient:in durchführen“ |
| `phq9DepressionScore` | 0.1.2 | Abgrenzung zu `psychosocialDistressScreening` ergänzt. | S3-LL Psychoonkologie 2.1, Tab. 8, S. 55 |
| `anxietyHadsScore` | 0.2.1 | Abgrenzung zu `psychosocialDistressScreening` ergänzt. | S3-LL Psychoonkologie 2.1, Tab. 8, S. 55 |
| `occupationalCarcinogenExposure` | 0.1.1 | Abgrenzung zu `occupationalDiseaseSuspicionReport` ergänzt. | Siebtes Buch Sozialgesetzbuch, § 202 |
| `pulmonaryNoduleFinding` | 0.1.1 | Abgrenzung zu `primaryTumorImagingFinding` ergänzt. Adresse in der openEHR-Zuordnung berichtigt (Text statt Kennung). | S3-LL Lungenkarzinom 5.1, Tab. 21, S. 152 und 153 |
| `curativeRecurrencePotential` | 0.1.1 | Abgrenzung zu `incurableDiseaseStatus` ergänzt. | S3-LL Palliativmedizin 3.1, Kap. 3 (Glossar), S. 39 und 40 |
| `laboratoryResultsReport` | 0.1.1 | Abgrenzung zu `laboratoryPanelTreatment` und `laboratoryPanelSurveillance` ergänzt. | S3-LL Lungenkarzinom 5.1, Empf. 8.34, S. 235; S3-LL Supportive Therapie 2.1, Tab. 98, S. 628 |
| `spiritualNeedsAssessment` | 0.2.1 | Abgrenzung zu `palliativeNeedsAssessment` ergänzt. | S3-LL Palliativmedizin 3.1, Empf. 5.1, S. 52 |
| `advanceCarePlanning` | 0.1.2 | Abgrenzung zu `goalOfCare` ergänzt. | S3-LL Palliativmedizin 3.1, S. 146 |
| `therapyLineNumber` | 0.1.2 | Kardinalität von 0..1 auf 0..* gelockert (je Linie ein Eintrag); Beziehung zu `systemicTherapyRegimenTreatment` ergänzt. | Lesart von `0..*` bei Therapielinien, freigegeben als Frage 8 (41.2) |
| `currentMedicationPlan` | 0.1.1 | Beziehung zu `systemicTherapyRegimenTreatment` ergänzt. | Folge der neuen Grenze zwischen den beiden Regime-Elementen |
| `adverseEventCtcae` † | 0.2.0 | Auf Systemtherapien ab der zweiten Therapielinie eingegrenzt (Bedeutungsänderung); Abgrenzung zu `adverseEventCtcaeTreatment` und `postoperativeComplication` ergänzt. | oBDS 3.1.0, Felder 13.5 und 15.1 bis 15.3 |
| `immuneRelatedAdverseEvent` † | 0.2.0 | Auf Therapien ab der zweiten Therapielinie eingegrenzt (Bedeutungsänderung); Abgrenzung zu `adverseEventCtcaeTreatment` ergänzt. | oBDS 3.1.0, Felder 15.1 bis 15.3 |
| `adverseEventCtcaeGrade` † | 0.3.0 | Auf Systemtherapien ab der zweiten Therapielinie eingegrenzt (Bedeutungsänderung); Abgrenzung zu `adverseEventCtcaeTreatment` ergänzt. | oBDS 3.1.0, Feld 15.1 |
| `dischargeOrVisitReport` | 0.1.1 | Vorgaben zu Inhalt, Empfänger und Frist des Arztbriefs mit Fundstellen ergänzt; Definition nennt die Hausarztpraxis nicht mehr als einzigen Empfänger. | DKG-Erhebungsbogen Lunge K1, Nr. 1.3.3; DKG-Erhebungsbogen Hämatologie und Onkologie E1, C19; ASV-Richtlinie, § 15, S. 13 |
| `tobaccoCessationCounselling` | 0.1.3 | Geltung ab der Diagnose in allen Phasen festgehalten, mit zwei Fundstellen; Abgrenzung zu `tobaccoCessationOfferScreening` ergänzt; offenen Punkt I2 entschieden. | S3-LL Lungenkarzinom 5.1, Empf. 4.3 und 4.4, S. 62, Kap. 4.2.3.1, S. 66, und Empf. 9.14, S. 424; DKG-Erhebungsbogen Lunge K1, Nr. 1.9.2 |
| `riskFactorAndAlert` | 0.1.1 | Aufzählung der Definition um Risiken für eine Immuntherapie ergänzt, mit vier Codes und einer Fundstelle; Abgrenzung zu `checkpointInhibitorEligibility` und offener Punkt zum Datenschutz ergänzt; zwei Pfadschritte ergänzt (Behandlungsplanung und Monitoring, dessen Anmerkung Empf. 8.87 nennt), dazu die Onkologie als erfassende Rolle in der Klinik. | S3-LL Lungenkarzinom 5.1, Empf. 8.87, S. 294, und Empf. 8.103, S. 314; Prüfbericht vom Dezember 2026 (ergaenzungen-17) |

**Weitere Dateien**

| Datei | Änderung | Begründung |
| --- | --- | --- |
| `registry/sources.yaml`, `registry/verification-runs.yaml` | 19 neue Quellen (jetzt 63), drei Prüfläufe | Fundstellen der neuen Elemente |
| `scripts/build-fhir-logical-models.py` | Tumorentität im Logical Model von `1..*` auf `0..*` | 51 Elemente der Früherkennung haben keine Tumorentität; der Export ließ sich nicht fehlerfrei übersetzen (§40.4) |
| `schemas/data-element.schema.json` | nur Beschreibungstexte zu den Phasen | Phasen sind jetzt befüllt |
| `GLOSSARY.md` | neuer §24 mit 75 Begriffen; Lesart von `0..*` in §21 | Glossar-Pflicht, Frage 8 |
| `NOTICE.md`, `README.md` | Zahlen, Quellentabelle, zwei Vermerke zu LOINC-Codes (101807-6 „Malnutrition risk screen results indicator“, 70633-3 „Functional Assessment of Cancer Therapy for patients with neurotoxicity questionnaire - 12 items - version 4 (FACT-GOG-NTX 12) [FACIT]“) | Lizenzbedingungen |
| `templates/acceptance/`, `templates/datenelement-abnahme.xlsx` | Blätter Diagnostik (4 Themen) und Therapie (10 Themen); sieben erledigte Fragen entfernt, zwei angepasst | neue Elemente; Stellen sind Vorschläge |
| `elements/diagnostics/README.md`, `elements/treatment/README.md` | neu gefasst | Einstieg je Phase |
| `AGENTS.md`, `AI_USAGE.md`, `docs/methodology.md`, `docs/acceptance-procedure.md`, `docs/howto-add-element.md`, `docs/schema-2.0-migration.md`, `elements/initial-entry/README.md`, `docs/reviews/2026-12-03-quellen-extraktion/README.md` | Zahlen, Phasen, Verweise | Doku-Konsistenz |
| `catalog/`, `docs/phases-overview.md` | neu erzeugt | Skript |

**Nicht aufgenommen (46):** `diagnosticReferenceLevelExceedance`, `somatostatinReceptorImaging`, `examinationRadiationExposure`, `brainMetastasisStatus`, `histologySpecimenNumber`, `molecularActionabilityTier`, `genomicNetworkEnrolment`, `followUpStatus`, `healthInsuranceData`, `identityDataForRegistry`, `comorbidityIndexScore`, `expectedTreatmentAdherence`, `performanceStatusLimitationCause`, `preoperativeCardiacAssessment`, `primaryTherapyStartDate`, `reasonForNoAnticancerTreatment`, `immuneRelatedAdverseEventEducation`, `cardiacMonitoringDuringTherapy`, `glucocorticoidTherapyPrecautions`, `surgeryUrgency`, `intraoperativeFrozenSection`, `tumorFreeLungTissuePreservation`, `viableTumorPercentage`, `treatmentRelatedDeath`, `operatingSurgeon`, `localTherapyCompletionDate`, `organAtRiskDose`, `biologicallyEffectiveDose`, `palliativeRadiotherapyIndicationReview`, `progressionPattern`, `tumorStatusBySite`, `bodySurfaceArea`, `remissionPressureAssessment`, `systemicTherapyAdministration`, `tumorCavitation`, `therapyFreeInterval`, `complementaryMedicineUse`, `palliativeNeedsAssessmentTreatment`, `consentToInvolveRelatives`, `treatmentLimitation`, `preferredPlaceOfCareAndDeath`, `healthCareProxyPerson`, `caregiverSupportOffer`, `dyspneaTreatableCause`, `artificialNutritionHydration`, `nonPharmacologicalDyspneaMeasure`. Gründe: schon in einem anderen Element enthalten, berechenbar, ohne Beleg in den gelesenen Quellen, Verwaltungsdaten oder für eine andere Phase vorgemerkt.

### 41.5 Prüfergebnisse

| Prüfung | Ergebnis |
| --- | --- |
| `scripts/validate.py` | 320 von 320 Elementen gültig |
| Belegstellen | alle Fundstellen der Kandidaten maschinell im Volltext gesucht; danach zweite Lesung je Paket |
| MII TermServ (SNOMED CT 20261201, LOINC 2.83, NCIt 26.0.5, ATC 2026) | 1335 Codings bestätigt, keine Abweichung, 149 lokal |
| tx.fhir.de | 1292 bestätigt; 43 dort nicht prüfbar (NCIt, ICD-O-3, DICOM, RadLex, HL7, ICF) |
| Hinweise Dritter zu LOINC-Codes (tx.fhir.org) | zwei neue Vermerke in `NOTICE.md` |
| FHIR-Export mit SUSHI | SUSHI 3.20.0: 0 Fehler, 0 Warnungen bei 320 Elementen (vorher 52 Fehler) |
| Dubletten (`scripts/check-duplicates.py`) | keine Dublette; 170 ähnliche Paare mit einem neuen Element, davon 85 mit Verweis aufeinander und 85 ohne; 78 dieser 85 teilen nur Codes aus ihren Wertelisten (zum Beispiel „Unknown“), bei sieben ist der gemeinsame Code auf mindestens einer Seite der Elementcode (41.6) |
| Lizenz und Datenschutz (`scripts/check-license-privacy.py`) | keine neuen Meldungen (318 bekannte) |
| Generierte Sichten, Abnahme-Mappe | neu erzeugt, 320 Elemente |

### 41.6 Offen

- **Klinische Prüfung** aller 145 neuen und der geänderten Elemente. In den neuen Elementen stehen 725 offene Punkte, im ganzen
  Katalog 1180.
- **Mit den Antworten aus 41.2 erledigt** sind 14 Punkte in 12 neuen Elementen (`status: decided`). Alle anderen Fachfragen bleiben
  offen, auch einzelne zur Aufnahme eines Elements; sie gehören in die klinische Prüfung.
- **Ähnliche Paare mit demselben Elementcode, ohne Verweis aufeinander** (41.5): `postNeoadjuvantRestaging` mit `ctThoraxFinding` und mit
  `currentTumorStatus`, `molecularTumorBoardPresentation` mit `screeningCaseConference`, `sharedDecisionDocumentation` mit
  `participationDecision`. Zu klären ist, ob dort eine Abgrenzung im Text fehlt.
- **Beziehungen nur in einer Richtung** (schon vorher so): `tumorBoardDecision` hasPart `curativeRecurrencePotential` und
  `currentTumorStatus` generalizes `recurrenceOrSecondPrimary`; die Gegenrichtungen fehlen.
- **Prüfende Stellen** für Thoraxchirurgie, Strahlentherapie und Pathologie fehlen in der Abnahme-Mappe.
- **Schwächere Grundlage:** bei den sieben Elementen aus Frage 1; bei fünf Teilangaben der Lungenfunktion (ppoFEV1, ppoTLCO,
  ppoVO2max, VO2max, SaO2) nur das Pfadmodell und das ausgesetzte Kap. 6.7.
- **Für andere Phasen vorgemerkt:** Muster der Progression und Tumorstatus je Ort (Verlaufskontrolle), Vitalstatus (Nachsorge),
  Therapiebegrenzung und nicht medikamentöse Hilfe bei Atemnot (Palliativversorgung); Aufzeichnungen nach § 85 StrlSchG.
- **OPS 2027** gilt ab 2027-01-01: OPS-Codes danach neu prüfen.
- **Nicht gelesen:** Krebsregistergesetze der anderen Länder, S3-Leitlinien Komplementärmedizin und Klinische Ernährung, Empfehlungen
  europäischer und amerikanischer Fachgesellschaften zum Operationsrisiko, WHO-Klassifikation, Vertrag nach § 64e SGB V.
- **Abbildungen** ohne lesbaren Text sind am Bild abgelesen, nicht maschinell geprüft.
- **Auffälligkeiten in den Pfadmodellen** (hier nicht geändert, dem Pfad-Repository nicht gemeldet):
  - Behandlungsplanung: Die Schritte zu Komorbiditäten und Lungenfunktion (Empf. 6.67 bis 6.71) und die Abschätzung der Letalität im Tumorboard stützen sich auf Kapitel 6.7. Es ist seit 2026 ausgesetzt.
  - Therapie: Empf. 8.23 und 8.24 stehen als Expertenkonsens im Modell, laut Leitlinie haben sie Grad B (S. 228). Empf. 8.48 und 8.50 stehen mit Grad A, laut Leitlinie haben sie Grad B (S. 254).
  - Therapie, Schritt Radiotherapie: Empf. 5.68 gibt es in der S3-Leitlinie Lunge 5.1 nicht.
  - Therapie, Schritt Monitoring: Genannt sind Empf. 8.87 und 8.102. 8.87 passt. 8.102 regelt die Dauer der Therapie; gemeint ist wohl 8.103 (S. 314).
  - Therapie, Verlaufskontrolle: Das Modell nennt unter zielgerichteter Therapie eine Bildgebung mit MRT des Gehirns alle 6–8 Monate. Die gelesenen Empfehlungen nennen Abstände nur für das Gehirn: bei EGFR zum Beispiel 6 oder 12 Monate (Empf. 8.120), bei anderen Veränderungen 3–9 Monate (zum Beispiel Empf. 8.132).
  - Diagnostik: Der ECOG-Status ist mit Empf. 6.1 belegt. Sie nennt ihn nicht; er steht im Text auf S. 113 und in Tab. 19.
  - Diagnostik: Das Basislabor nennt Schilddrüsenwerte („THS“) mit Verweis auf Kap. 6.2. Dort stehen keine.
  - Diagnostik: Die Bedenkfrist von 24 Stunden steht in keiner gelesenen Quelle. § 630e BGB verlangt nur eine rechtzeitige Aufklärung.
  - Übergreifendes Modell: Es nennt den DKG-Erhebungsbogen J2, an einer Stelle auch die Vorschau K1. Für Audits ab dem 1. Januar 2027 gilt K1 (Stand 11.12.2026).
  - Die Modelle für Diagnostik und Behandlungsplanung haben keinen eigenen Schritt für die molekulare Testung oder die Einwilligung in eine genetische Untersuchung. Für PD-L1 hat kein Modell einen Schritt. Das Modell der Behandlung kennt nur die Resistenztestung, das Modell zum Studieneinschluss die Sequenzierung mit Einwilligung im Programm MASTER.
