# Quellen-Extraktion 09-ng1: zusätzliche Entwürfe nach der Gesamtprüfung – Resektat-Pathologie und Therapie (treatment)

- **Datum:** 2026-12-04
- **Auftrag:** Neue Entwürfe: jetzt entwerfen; Entscheidungen 2026-12-04 (`10-gesamtpruefung/01-entscheidungen.md`, Abschnitt „Zusätzliche Entwürfe“; Fragen r1-4, r2-4, r4-1, r4-6, ergaenzungen-16, ergaenzungen-23, ergaenzungen-26)
- **KI-Unterstützung:** Claude Code (Opus 5.5) mit KI-Sub-Agenten; nicht fachlich geprüft
- **Status:** Entwurf, keine Aufnahme ohne Freigabe je Element
- **Ablage:** `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/treatment/<name>.yaml` (6 Elemente)

## Überblick

Alle sechs beauftragten Elemente sind als Entwurf der Phase `treatment` angelegt (Version 0.1.0, ID `v0.1`). Grundlage sind die Kandidaten in `kandidaten.json` (structuredPathologyReport und pathologySpecimen, Batch 5; postoperativeComplication, Batch 6; radiationToxicity und responseAfterChemoradiotherapy, Batch 7; systemicTherapyRegimen, Batch 8; adverseEventCtcaeGrade, Batch 22), die offenen Punkte der Kopien unter `entwuerfe/ergaenzungen/` (systemicTherapyRegimen, adverseEventCtcae, recistResponse, postTherapyComplication), die Abschnitte zu postoperativeComplication in `e2.md` und die bestehenden Entwürfe, die schon auf die geplanten IDs verweisen.

Fünf Elemente schließen Verweise, die andere Entwürfe bereits gesetzt haben:

- `resectionPathologyReport`: zehn Resektat-Befunde tragen `isPartOf` auf dieses Element (r1-4 a); hier als `hasPart` gespiegelt, dazu `resectionSpecimen`.
- `systemicTherapyRegimenTreatment`: fünf Systemtherapie-Teilangaben tragen `isPartOf` (r4-1, ergaenzungen-23); hier als `hasPart` gespiegelt. Acht weitere Entwürfe verweisen mit `dependsOn` hierher.
- `adverseEventCtcaeTreatment`: `extravasationEvent` trägt `specializes`; hier als `generalizes` gespiegelt (r4-6). `neurotoxicityAssessment` verweist im Text hierher.
- `resectionSpecimen`: `pathologySpecimen` (diagnostics) hat die Resektat-Codes für dieses Element vorgemerkt (r2-4 a).
- `responseAfterChemoradiotherapy`: `postInductionRestaging` grenzt sich im Text hierher ab (ergaenzungen-16).

Vorgehen je Element: Kandidat, Entscheidung und Kopien gelesen. Codes am MII TermServ gesucht (`ValueSet/$expand`) und mit `CodeSystem/$lookup` geprüft (Status, Elternkonzept, FSN). Grundlage waren SNOMED CT International 20260701, LOINC 2.83, KDL 2025 und ATC 2026. Die Mapping-Ziele sind gegen die Canonical-URLs der Pakete MII Onkologie 2026.0.3, MII Patho 2026.0.0 und mCODE 4.0.0 geprüft, die Profile wurden gelesen (Bindungen, Slices). Die oBDS-Pfade sind gegen `oBDS_v3.1.0.xsd` (14.10.2026) geprüft. Alle Standardcodes stammen aus der International Edition.

Angewandte Regeln (Grundsatzregeln der Gesamtprüfung):

- **Datentyp code:** nur `responseAfterChemoradiotherapy` (Option a von ergaenzungen-16: „code“). Es hat die Bindung `required` an fünf SNOMED-Codes wie `recistResponse`. Alle übrigen Elemente sind CodeableConcept mit `extensible` bzw. Reference.
- **Kardinalität je Linie bzw. Serie:** `systemicTherapyRegimenTreatment` und `responseAfterChemoradiotherapy` haben 0..* und den offenen Punkt zu GLOSSARY §21.
- **Zuschnitt:** Teilangaben sind Komponenten im Element (in `definition_de`, `instruction_de` und `value_set.notes`). Das sind Befunddatum und Einsendenummer, Größe in drei Dimensionen, Therapieart und Protokoll, CTCAE-Grad und -Version, Datum der Beurteilung sowie Clavien-Dindo-Grad und Datum.
- **Fundstellen ohne umgesetzte Angabe:** Sie stehen mit Fundort in `issues`. Das betrifft KN 14 (abgeleitet), die 90-Tage-Letalität, Empf. 16.6, Empf. 8.69, Onkopedia Abb. 4 sowie Empf. 8.98, 9.19 und 9.20 (Höchstzahl 8).
- **Zitate:** Ein `quote` steht nur, wenn es wörtlich in `kandidaten.json` vorkommt. ICHOM (Teil 08, international) hatte zunächst kein Zitat; die Gegenprüfung hat das Zitat aus Tab. 2 ergänzt, weil die Zitatregel ICHOM nicht ausschließt. Quellen außerhalb des Schema-Enums (DKG, oBDS-Feldliste, ICHOM) stehen als `source: andere` mit der Quelle in `version`. Empfehlungsgrade außerhalb des Enums stehen als `n/a`, die Art in eckigen Klammern in `section`.
- **G1/G2:** Jedes Element mit einer gleichen Angabe in einer anderen Phase hat den offenen Punkt „Gleiche Angabe in Phase … (G1)“. G2-Verweise sind zwischen Entwürfen beidseitig gesetzt.

## Elemente

### resectionPathologyReport

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Pathologiebericht Lungenkarzinom am Resektat |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/treatment/resectionPathologyReport.yaml` |
| ID | `mihub.lung.treatment.resectionPathologyReport.v0.1` |
| Phase · Datentyp · Kardinalität | treatment · Reference · 0..* (Kategorie `dokument`, per-specimen) |
| Codings (system \| code \| display) | `loinc\|60568-3\|Pathology synoptic report`<br>`loinc\|11529-5\|Surgical pathology study`<br>`loinc\|22034-3\|Pathology report Cancer Narrative`<br>`snomed-ct\|371528001\|Pathology report`<br>`kdl\|PT080102\|Histologiebefund` |
| Bindung | extensible · mapped |
| Mappings | fhir-mii-kds: DiagnosticReport mii-pr-patho-report (code 60568-3 „Pathology synoptic report“, issued, specimen, result-Grouper)<br>fhir-mii-kds: DiagnosticReport mii-pr-onko-befund (22034-3 „Pathology report Cancer Narrative“, conclusion)<br>obds: Pathologie_Typ (Befundtext, Histologie mit Feld 6.1, Histologie_EinsendeNr, Grading, LK_untersucht/LK_befallen; pTNM; Lokale_Beurteilung_Residualstatus)<br>fhir-r4-base: DiagnosticReport |
| Fundstellen / Zitate | 3 / 3<br>S3-LL Lungenkarzinom 5.1: Kap. 6.6.2, Empf. 6.46 (EK; S. 162) – Zitat<br>S3-LL Lungenkarzinom 5.1: Kap. 19.1, Einleitung zu Tab. 46 und 47 (S. 514) – Zitat<br>S3-LL Lungenkarzinom 5.1: Kap. 6.6.2, Hintergrund zu Empf. 6.46/6.47 (S. 164) – Zitat |
| Pflichtgrundlage | S3 LK Template Tab. 47 (Kap. 19.2); S3 LK Empf. 6.46 (EK) |
| Beziehungen | isPartOf → `mihub.lung.primarycare.diagnosticReportDocument.v0.1`<br>hasPart → pathologicalTnmClassification, pathologicalTumorSize, tumorExtentAndPleuralInvasion, additionalTumorFoci, resectionMarginDistance, examinedAndInvolvedLymphNodes, tumorRegressionGrade, spreadThroughAirSpaces, nonNeoplasticLungFinding, histologicGrade, resectionSpecimen (alle `mihub.lung.treatment.<name>.v0.1`)<br>dependsOn → `mihub.lung.treatment.lungResectionProcedure.v0.1` |
| Offene Punkte | G1 zu `mihub.lung.diagnostics.structuredPathologyReport.v0.1`<br>`residualTumorClassification` und `lymphovascularPerineuralInvasion` sind nicht als Teil verknüpft; ob sie Teile werden, offen<br>PD-L1 und molekulare Befunde am Resektat (QI 10, Empf. 6.58) bleiben Teile des Biopsie-Berichts; ob auch hier, offen<br>kein eigener LOINC-Code für den Resektatbericht der Lunge (11529-5 „Surgical pathology study“ allgemein)<br>G2 zu `diagnosticReportDocument` wie beim Biopsie-Bericht |

### resectionSpecimen

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Untersuchungsmaterial am Resektat (Art und Größe des Präparats) |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/treatment/resectionSpecimen.yaml` |
| ID | `mihub.lung.treatment.resectionSpecimen.v0.1` |
| Phase · Datentyp · Kardinalität | treatment · CodeableConcept · 0..* (Kategorie `befund`, per-specimen) |
| Codings (system \| code \| display) | `snomed-ct\|371439000\|Specimen type`<br>`snomed-ct\|309175003\|Resected lung specimen`<br>`snomed-ct\|122604009\|Specimen from lung obtained by wedge resection`<br>`snomed-ct\|122605005\|Specimen from lung obtained by segmentectomy`<br>`snomed-ct\|122606006\|Specimen from lung obtained by lobectomy`<br>`snomed-ct\|122607002\|Specimen from lung obtained by pneumonectomy`<br>`snomed-ct\|399649002\|Specimen from regional lymph node obtained by lymphadenectomy`<br>`snomed-ct\|371476002\|Specimen size, dimension 1`<br>`snomed-ct\|371477006\|Specimen size, dimension 2`<br>`snomed-ct\|371478001\|Specimen size, dimension 3` |
| Bindung | extensible · mapped |
| Mappings | fhir-mii-kds: Specimen mii-pr-patho-specimen (type, collection.method, bodySite, quantity; Größe über mii-pr-patho-finding)<br>fhir-mii-kds: Specimen mii-pr-onko-specimen<br>mcode: Specimen mcode-human-specimen<br>fhir-r4-base: Specimen (oBDS kennt Art und Größe nicht) |
| Fundstellen / Zitate | 2 / 2<br>S3-LL Lungenkarzinom 5.1: Kap. 6.6.2, Empf. 6.46 (EK; S. 162) – Zitat<br>S3-LL Lungenkarzinom 5.1: Kap. 19.2, Tab. 47 (S. 515) – Zitat |
| Pflichtgrundlage | S3 LK Template Tab. 47; S3 LK Empf. 6.46 (EK) |
| Beziehungen | isPartOf → `mihub.lung.treatment.resectionPathologyReport.v0.1`<br>dependsOn → `mihub.lung.treatment.lungResectionProcedure.v0.1` |
| Offene Punkte | G1 zu `mihub.lung.diagnostics.pathologySpecimen.v0.1`<br>Lymphknotendissektat (399649002) nach Tab. 47, Zeile Lymphknoten, ergänzt; nicht in den beiden Fundstellen genannt, bestätigen<br>Präparateart (Einsender) und Resektionsverfahren (`lungResectionProcedure`, OPS) können abweichen<br>Größe in drei Dimensionen als Komponente |

### systemicTherapyRegimenTreatment

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Systemtherapie-Regime in der Therapiephase (neoadjuvant, adjuvant, mit Bestrahlung, konsolidierend, Erstlinie) (Gegenprüfung: „mit Bestrahlung“ ergänzt) |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/treatment/systemicTherapyRegimenTreatment.yaml` |
| ID | `mihub.lung.treatment.systemicTherapyRegimenTreatment.v0.1` |
| Phase · Datentyp · Kardinalität | treatment · CodeableConcept · 0..* (Kategorie `medikation`, per-line) |
| Codings (system \| code \| display) | `atc\|L01XA01\|Cisplatin`<br>`atc\|L01XA02\|Carboplatin`<br>`atc\|L01CA04\|Vinorelbin`<br>`atc\|L01BA04\|Pemetrexed`<br>`atc\|L01CB01\|Etoposid`<br>`atc\|L01CD01\|Paclitaxel`<br>`atc\|L01FF01\|Nivolumab`<br>`atc\|L01FF02\|Pembrolizumab`<br>`atc\|L01FF05\|Atezolizumab`<br>`atc\|L01FF03\|Durvalumab`<br>`atc\|L01FF12\|Serplulimab`<br>`atc\|L01FF09\|Tislelizumab`<br>`atc\|L01EB04\|Osimertinib`<br>`atc\|L01ED03\|Alectinib`<br>`atc\|L01ED05\|Lorlatinib` |
| Bindung | extensible · mapped (Beispiele aus ATC L01) |
| Mappings | obds: SYST_Typ (Substanz 16.6, Therapieart 16.3, Protokoll 16.4)<br>fhir-mii-kds: MedicationStatement mii-pr-onko-systemische-therapie-medikation (partOf)<br>fhir-mii-kds: Procedure mii-pr-onko-systemische-therapie (code.coding:systemische_therapie_art, usedCode, StellungZurOp, Intention, performedPeriod)<br>mcode: MedicationRequest mcode-cancer-related-medication-request<br>fhir-r4-base: MedicationStatement |
| Fundstellen / Zitate | 8 / 8<br>S3-LL Lungenkarzinom 5.1: Tab. 45, QI 14 Zähler (A, 1b; S. 509) – Zitat<br>S3-LL: Tab. 45, QI 13 Zähler (A, 1b; S. 509) – Zitat (aus dem Kandidaten systemicTherapySetting)<br>S3-LL: Tab. 45, QI 3 Zähler (A, 1b; S. 505) – Zitat<br>S3-LL: Tab. 45, QI 16 Zähler (A, 1b; S. 513) – Zitat<br>DKG-Datenblatt Lunge J2.1: Kennzahl 28 – Zitat<br>DKG-Datenblatt Lunge K1.1 (Vorschau 2027, nicht final): Kennzahl 28 – Zitat<br>S3-LL: Kap. 8.5.2, Empf. 8.43 (B, 2; S. 252) – Zitat<br>S3-LL: Kap. 9.5.3, Empf. 9.18 (EK; S. 428) – Zitat |
| Pflichtgrundlage | S3 LK QI 14, QI 13, QI 3, QI 16; DKG-Kennzahl 28; DKG-Kennzahl 28 (2027, Vorschau) |
| Beziehungen | hasPart → systemicTherapySetting, systemicTherapyCycleCount, systemicTherapyEndReason, systemicTherapyPeriod, plannedSystemicTherapyDuration (alle `mihub.lung.treatment.<name>.v0.1`) |
| Offene Punkte | G1 zu `mihub.lung.surveillance.systemicTherapyRegimen.v0.1`; Übergang der palliativen Erstlinie zur Phase surveillance festlegen<br>QI und Kennzahl 28 sind Kennzahlen der Auswertungsschicht (brauchen Linie, Stellung, Beginn); QI 13 Zähler auch in `systemicTherapySetting`<br>QI 16 und KN 28 (2026) nur Atezolizumab/Durvalumab, Empf. 9.19 und KN 28 (2027) auch Serplulimab/Tislelizumab; QI 14 mit defektem Verweis auf Empf. 8.72<br>Therapieart und Protokoll als Komponenten (Repräsentation wie „Repräsentation Regime“)<br>nicht übernommen (Höchstzahl 8): Empf. 8.98, 9.19, 9.20 (stehen in der surveillance-Kopie)<br>Lesart der Kardinalität je Linie/Serie (GLOSSARY §21) |

### adverseEventCtcaeTreatment

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Unerwünschtes Ereignis nach CTCAE in der Therapiephase |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/treatment/adverseEventCtcaeTreatment.yaml` |
| ID | `mihub.lung.treatment.adverseEventCtcaeTreatment.v0.1` |
| Phase · Datentyp · Kardinalität | treatment · CodeableConcept · 0..* (Kategorie `befund`, per-event) |
| Codings (system \| code \| display) | `meddra\|[MedDRA-Code entfernt]\|Pneumonitis`<br>`meddra\|[MedDRA-Code entfernt]\|Peripheral sensory neuropathy`<br>`snomed-ct\|405569006\|Pneumonitis following radiotherapy`<br>`snomed-ct\|235605005\|Radiation esophagitis`<br>`snomed-ct\|767659008\|Peripheral neuropathy due to and following antineoplastic therapy`<br>`snomed-ct\|95384003\|Injection site extravasation`<br>`snomed-ct\|255604002\|Mild`<br>`snomed-ct\|6736007\|Moderate severity`<br>`snomed-ct\|24484000\|Severe`<br>`snomed-ct\|442452003\|Life threatening severity`<br>`snomed-ct\|399166001\|Fatal` |
| Bindung | extensible · mapped |
| Mappings | obds: Nebenwirkung_Typ in SYST und ST (Grad_maximal2_oder_unbekannt K/1/2/U oder Nebenwirkung mit Art MedDRA 15.2, Grad 3–5 15.1, Version 15.3)<br>fhir-mii-kds: AdverseEvent mii-pr-onko-nebenwirkung-adverse-event (event.coding:meddra, seriousness, suspectEntity)<br>fhir-r4-base: AdverseEvent |
| Fundstellen / Zitate | 3 / 3<br>DKG-Datenblatt Lunge J2.1: Kennzahl 29 – Zitat<br>S3-LL Lungenkarzinom 5.1: Kap. 8.5.4, Hintergrundtext (S. 276) – Zitat<br>S3-LL Lungenkarzinom 5.1: Kap. 8.3.1, Hintergrund SBRT Stadium I (S. 213) – Zitat |
| Pflichtgrundlage | DKG-Kennzahl 29; oBDS Felder 15.1–15.3 (Pflichtmeldung, nur im Mapping) |
| Beziehungen | generalizes → `mihub.lung.treatment.extravasationEvent.v0.1`<br>dependsOn → `mihub.lung.treatment.systemicTherapyRegimenTreatment.v0.1`<br>dependsOn → `mihub.lung.treatment.radiotherapyCourse.v0.1` |
| Offene Punkte | G1 zu `mihub.lung.surveillance.adverseEventCtcae.v0.1`<br>Grad als Komponente; ob ein eigenes G1-Element zu `adverseEventCtcaeGrade` (v0.2) nötig ist (oBDS 15.1, KN 29), offen<br>eingetretene Polyneuropathie hier, Ausgangsbefund in `neurotoxicityAssessment` (r4-6)<br>CTCAE-Version: MII 2026.0.3 ohne Versionsangabe, oBDS 3.1.0 mit 6.0<br>MII 2026.0.3 bindet event.coding required an MedDRA; SNOMED-Codes dort nicht zulässig; MedDRA am TermServ nicht prüfbar<br>Abgrenzung zu `immuneRelatedAdverseEvent` und `postTherapyComplication` |

### responseAfterChemoradiotherapy

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Ansprechen nach definitiver Radiochemotherapie |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/treatment/responseAfterChemoradiotherapy.yaml` |
| ID | `mihub.lung.treatment.responseAfterChemoradiotherapy.v0.1` |
| Phase · Datentyp · Kardinalität | treatment · code · 0..* (Kategorie `assessment`, once-per-treatment-completion) |
| Codings (system \| code \| display) | `snomed-ct\|260415000\|Not detected`<br>`snomed-ct\|268910001\|Patient's condition improved`<br>`snomed-ct\|359746009\|Patient's condition stable`<br>`snomed-ct\|271299001\|Patient's condition worsened`<br>`snomed-ct\|709137006\|Patient condition undetermined` |
| Bindung | required · mapped (wie `recistResponse`) |
| Mappings | obds: Verlauf_Typ (Untersuchungsdatum_Verlauf 17.1, Gesamtbeurteilung_Tumorstatus 17.2; Abbildung V/T/K/P/U)<br>fhir-mii-kds: Observation mii-pr-onko-verlauf (valueCodeableConcept extensible an mii-vs-onko-verlauf-gesamtbeurteilung)<br>mcode: Observation mcode-cancer-disease-status<br>fhir-r4-base: Observation |
| Fundstellen / Zitate | 5 / 5<br>S3-LL Lungenkarzinom 5.1: Tab. 45, QI 13 Nenner (A, 1b; S. 509) – Zitat<br>S3-LL: Tab. 45, QI 15 Nenner (A, 1a; S. 513) – Zitat<br>S3-LL: Kap. 8.5.4, Empf. 8.68 (A, 2; S. 274) – Zitat<br>S3-LL: Kap. 9.5.2.4, Empf. 9.17 (A, 1; S. 427) – Zitat<br>Onkopedia NSCLC (April 2025): Kap. 6.1.4.4 (Druckfassung S. 30) – Zitat |
| Pflichtgrundlage | S3 LK QI 13 (Nenner); S3 LK QI 15 (Nenner) |
| Beziehungen | dependsOn → `mihub.lung.treatment.radiotherapyCourse.v0.1`<br>dependsOn → `mihub.lung.treatment.chemoradiotherapySequence.v0.1` |
| Offene Punkte | G1 zu `mihub.lung.surveillance.recistResponse.v0.2` (Gegenprüfung; vorher „verwandt, kein G1“; Fundstellen und Code-Zuordnung aus dessen offenem Punkt)<br>Doppelerfassung mit `ctThoraxFinding` (CT-Thorax vor Durvalumab, Empf. 16.6) klären<br>Abgrenzung zu `postInductionRestaging`, `currentTumorStatus`, `postInductionEvaluationDate`<br>kein Kriteriensystem in den QI; SNOMED-Codes sind Zustandsbefunde; MII-ConceptMap nutzt für alle fünf Werte andere Codes<br>Nenner von QI 13/15 brauchen Stadium, PD-L1 bzw. TNM (Auswertungsschicht)<br>nicht übernommen: Empf. 16.6, Empf. 8.69, Onkopedia Abb. 4 Fußnote 4<br>Lesart der Kardinalität je Linie/Serie (GLOSSARY §21) |

### postoperativeComplication

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Postoperative Komplikation (30 Tage) mit Schweregrad nach Clavien-Dindo |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/treatment/postoperativeComplication.yaml` |
| ID | `mihub.lung.treatment.postoperativeComplication.v0.1` |
| Phase · Datentyp · Kardinalität | treatment · CodeableConcept · 0..* (Kategorie `diagnose`, per-procedure) |
| Codings (system \| code \| display) | `snomed-ct\|385486001\|Postoperative complication`<br>`snomed-ct\|1373687003\|No postoperative disorder`<br>`snomed-ct\|261665006\|Unknown`<br>`snomed-ct\|1366730005\|Fistula of bronchial stump`<br>`snomed-ct\|233801001\|Bronchial anastomotic leak`<br>`snomed-ct\|233604007\|Pneumonia`<br>`snomed-ct\|36118008\|Pneumothorax`<br>`snomed-ct\|110265006\|Postoperative hemorrhage`<br>`snomed-ct\|60046008\|Pleural effusion`<br>`snomed-ct\|789279006\|Clavien-Dindo classification grade`<br>`snomed-ct\|1367519000\|Clavien-Dindo classification grade I`<br>`snomed-ct\|1367520006\|Clavien-Dindo classification grade II`<br>`snomed-ct\|1367522003\|Clavien-Dindo classification grade IIIa`<br>`snomed-ct\|1367523008\|Clavien-Dindo classification grade IIIb`<br>`snomed-ct\|1367525001\|Clavien-Dindo classification grade IVa`<br>`snomed-ct\|1367526000\|Clavien-Dindo classification grade IVb`<br>`snomed-ct\|1367527009\|Clavien-Dindo classification grade V` |
| Bindung | extensible · mapped |
| Mappings | obds: OP_Typ/Komplikationen (13.5; N/U oder Kürzel bzw. ICD)<br>fhir-mii-kds: Procedure mii-pr-onko-operation (complication:compl_obds, complication:compl_icd10)<br>fhir-r4-base: Procedure (complication, complicationDetail) |
| Fundstellen / Zitate | 4 / 4 (Gegenprüfung; vorher 4 / 3)<br>oBDS-Feldliste: Feld 13.5 OP Komplikationen (Pflichtangabe) – Zitat<br>DKG-Datenblatt Lunge J2.1: Kennzahl 15 – Zitat<br>S3-LL Lungenkarzinom 5.1: Kap. 8.3.2, Hintergrundtext (S. 217) – Zitat<br>ICHOM Lung Cancer Standard Set (Mak et al. 2016): Tab. 2 und Abschnitt Complications – Zitat aus Tab. 2 (Abstract mit Fundort in `issues`) |
| Pflichtgrundlage | oBDS Feld 13.5; DKG-Kennzahl 15; DKG-Kennzahl 14 nur abgeleitet (Entscheidung 15) |
| Beziehungen | specializes → `mihub.lung.primarycare.treatmentSideEffectOrComplication.v0.1`<br>dependsOn → `mihub.lung.treatment.lungResectionProcedure.v0.1` |
| Offene Punkte | G1 zu `mihub.lung.followup.postTherapyComplication.v0.1`; dort stehen oBDS 13.5, KN 15 und 233801001/1366730005 ebenfalls, abgrenzen<br>KN 14 (30-Tage-Letalität) abgeleitet aus OP- und Sterbedatum; Fundort in `issues`; Abgrenzung Clavien-Dindo V zu `treatmentRelatedDeath`<br>KN 15 Kennzahl der Auswertungsschicht<br>Clavien-Dindo: nicht in S3-LL, im oBDS nur Modul Prostata; ICHOM 4.1.0 nennt CTCAE 4.0 (nicht bestätigt)<br>Bronchusstumpfinsuffizienz ohne eigenes SNOMED-Konzept (1366730005 Näherung)<br>ICHOM 6 Monate vs. S3-LL 30 Tage; 90-Tage-Letalität (S. 246) nicht definiert |

## Nicht gefunden / offen

| Punkt | Ergebnis | Element |
| --- | --- | --- |
| LOINC-Code „Lung pathology resection report“ | nicht vorhanden (Suche „Lung Pathology“, „resection“ in LOINC 2.83; nur 66107-4 „Lung Pathology biopsy report“ Biopsie); 11529-5 Surgical pathology study gewählt | `resectionPathologyReport` |
| SNOMED-Code „Surgical pathology report“ | unter 371528001 nur Biopsie- und Spezialberichte (726566009, 721967005 u. a.); 371528001 beibehalten | `resectionPathologyReport` |
| weitere Resektionsarten (z. B. Manschettenresektion, Bilobektomie) | nicht gesucht; über 309175003 Resected lung specimen und die Bindung extensible | `resectionSpecimen` |
| 440472000 Specimen from transplanted lung obtained by excision | aktiv, Teil von 309175003, nicht aufgenommen | `resectionSpecimen` |
| MedDRA-Codes | am MII TermServ nicht verfügbar (Lizenz); [MedDRA-Code entfernt] aus dem Bestand, [MedDRA-Code entfernt] aus dem MII-ValueSet mii-vs-onko-nebenwirkung-art | `adverseEventCtcaeTreatment` |
| Hämatotoxizität als Code | nicht als Coding geführt (Beispiel in der Definition); über die Bindung extensible | `adverseEventCtcaeTreatment` |
| Grad 2 (Moderate) | 6736007 Moderate severity wie `adverseEventCtcaeGrade`; die MII-ConceptMap nennt 1255665007 Moderate (aktiv) | `adverseEventCtcaeTreatment` |
| eigenes Grad-Element in treatment | offen (Regel Zuschnitt; oBDS 15.1, KN 29) | `adverseEventCtcaeTreatment` |
| Ansprechkategorien (CR, PR, SD, PD) als SNOMED-Konzepte | keine; Zustandsbefunde aus mCODE ConditionStatusTrendVS wie `recistResponse`; MII-ConceptMap: K → 260388006, P → 419835002 (nicht am Server geprüft, nur Hinweis). Gegenprüfung: Die ConceptMap bildet alle fünf Werte anders ab (V → 550991000124107, T → 551001000124108, K → 260388006, P → 419835002, U → 385432009), alle am Server aktiv (SNOMED CT International 20260701); im Element berichtigt | `responseAfterChemoradiotherapy` |
| Bronchusstumpfinsuffizienz | kein eigenes Konzept; 1366730005 Fistula of bronchial stump als Näherung (MII-ConceptMap: BSI unmatched) | `postoperativeComplication` |
| prolongiertes Luftleck | 471283005 Air leaking from lung aktiv, nicht aufgenommen (keine Fundstelle, kein oBDS-Kürzel); 10688091000119100 nur US-Edition | `postoperativeComplication` |
| „keine Komplikation“ | 1373687003 No postoperative disorder (situation) gewählt; 68531008 Postoperative complication und 116223007 Complication inaktiv | `postoperativeComplication` |
| Clavien-Dindo-Grad im MII-Profil | kein Platz in mii-pr-onko-operation (complication nur oBDS-Kürzel und ICD-10-GM); Repräsentation offen | `postoperativeComplication` |
| ICHOM-Zitate | in `kandidaten.json` vorhanden, aber Teil 08 (international); wie in e2 ohne Zitat. Gegenprüfung: Zitat aus Tab. 2 aufgenommen (Zitatregel R7 schließt ICHOM nicht aus; so auch `treatmentRelatedDeath`, `vitalStatus`, `placeOfDeath`); die Kopie `postTherapyComplication` (e2) führt ICHOM weiter ohne Zitat | `postoperativeComplication` |
| Gegenverweise in Entwürfen anderer Gruppen | `neurotoxicityAssessment` nennt `adverseEventCtcaeTreatment` nur im Text (keine Relation); `postInductionRestaging` nennt `responseAfterChemoradiotherapy` nur im Text; beim Integrationsschritt prüfen | – |
| Kopie `postTherapyComplication` | offener Punkt „perioperatives Element in treatment (G1)“ ist durch `postoperativeComplication` erledigt; Kopie beim Integrationsschritt anpassen (nicht Teil dieses Auftrags) | `postoperativeComplication` |
| Kopie `adverseEventCtcae`, `recistResponse`, `systemicTherapyRegimen` | vorgemerkte Fundstellen und Vorschläge sind in die neuen Elemente übernommen; Kopien beim Integrationsschritt anpassen | `adverseEventCtcaeTreatment`, `responseAfterChemoradiotherapy`, `systemicTherapyRegimenTreatment` |

Nicht entworfen: keiner der beauftragten Kandidaten.

## Prüfläufe

| Prüfung | Ergebnis |
| --- | --- |
| `scripts/verify-terminology.py` (MII TermServ, mTLS) über die 6 Entwürfe | 63 Codings: OK = 61 (42 SNOMED CT, 3 LOINC, 1 KDL, 15 ATC), UNVERIFIABLE = 2 (MedDRA; Lizenz), keine NOT-FOUND, INACTIVE, ERROR, UNKNOWN-SYSTEM; Exit-Code 0. Anzeigetexte im Entwurf und am Server in allen 61 Fällen gleich (Abgleich der JSON-Ausgabe). SNOMED CT International 20260701, LOINC 2.83, KDL 2025, ATC 2026 |
| `CodeSystem/$lookup` je Code | FSN, Elternkonzept und Status geprüft; verworfene oder nur genannte Codes oben bzw. in `value_set.notes` |
| `check_draft.py` über `entwuerfe/neu` (Stand dieses Laufs, 180 Dateien) | 179 OK; die eine Meldung betrifft einen Entwurf einer anderen Gruppe (`depressionDiagnosisSeverity` → geplante ID `depressionScreening`). Die 24 Meldungen aus der Vorprüfung zu den geplanten IDs dieser Gruppe sind erledigt. Keine Meldung in den 6 Entwürfen dieses Laufs |
| `check_draft.py` nur über die 6 Entwürfe | Meldungen nur zu Verweiszielen in anderen Entwürfen, die bei einem Einzellauf nicht übergeben werden (z. B. `lungResectionProcedure`, `radiotherapyCourse`); Schema und übrige Konsistenzregeln ohne Fehler |
| Canonical-URLs der Mappings | mii-pr-patho-report, mii-pr-patho-specimen (MII Patho 2026.0.0); mii-pr-onko-befund, -specimen, -systemische-therapie, -systemische-therapie-medikation, -nebenwirkung-adverse-event, -verlauf, -operation (MII Onkologie 2026.0.3); mcode-human-specimen, mcode-cancer-related-medication-request, mcode-cancer-disease-status (mCODE 4.0.0); alle in der Paketliste. oBDS über `https://basisdatensatz.de/xml/oBDS_v3.1.0.xsd` |
| Zitate | 24 von 25 Fundstellen mit `quote`, alle wörtlich aus `kandidaten.json` (eigener Abgleich: jedes Zitat ist mit einem Zitat in `kandidaten.json` identisch), alle unter 600 Zeichen; ohne Zitat: ICHOM (Teil 08). Nach der Gegenprüfung 25 von 25 |
| Höchstzahl Fundstellen | höchstens 8 je Element (systemicTherapyRegimenTreatment: 8 von 13) |
| Version der S3-LL Lungenkarzinom | 5.1 weiterhin aktuell (Seite des Leitlinienprogramms Onkologie, 2026-12-04) |
| Lokale Pfade, Personendaten | keine in den 6 Entwürfen und in diesem Bericht |

## Änderungen der Gegenprüfung

Gegenprüfung am 2026-12-04 (KI-Agent, Haltung: Fehler finden). Geprüft je Element: Auftrag nach `10-gesamtpruefung/01-entscheidungen.md` (Phase, Name, ID, Ordner, Pflichtgrundlage; Fragen r1-4, r2-4, r4-1, r4-6, ergaenzungen-16, -23, -26 mit Optionen und Empfehlungen), alle 63 Codings und die in `value_set.notes` genannten Codes mit `CodeSystem/$lookup` am MII TermServ (FSN, semantic tag, Elternkonzept, Status), Suche nach genaueren Codes („bronchial stump“, „stump dehiscence“, „postoperative pneumonia“, „postoperative pneumothorax“, „bronchopleural fistula“, „postoperative empyema“, „postoperative atelectasis“), Profile und ConceptMaps der Pakete MII Onkologie 2026.0.3, MII Patho 2026.0.0 und mCODE 4.0.0 (Kardinalitäten, Bindungen, Pattern, Zielcodes), oBDS-Pfade gegen `oBDS_v3.1.0.xsd`, alle 25 Fundstellen gegen `kandidaten.json` (Quelle, Fassung, Fundort, Grad, Evidenzlevel; Zitate zeichengleich), Regeln R1 bis R10, G1/G2 gegen die Kopien unter `entwuerfe/ergaenzungen` (`adverseEventCtcae`, `adverseEventCtcaeGrade`, `recistResponse`, `systemicTherapyRegimen`, `postTherapyComplication`) und gegen die Entwürfe, die auf diese Gruppe verweisen, Dubletten gegen Bestand (`scripts/check-duplicates.py`) und alle Entwürfe (eigener Abgleich von Codings und Wortähnlichkeit). Web-Recherche: Onkopedia NSCLC weiter „Stand April 2025“ und als aktuell gültig ausgewiesen (Abruf 2026-12-04).

| Element | Feld | vorher | nachher | Grund |
| --- | --- | --- | --- | --- |
| `responseAfterChemoradiotherapy` | `issues[0]` | „Verwandte Angabe in Phase surveillance: … recistResponse.v0.2 …“ (Bericht: „kein G1“) | „Gleiche Angabe in Phase surveillance: mihub.lung.surveillance.recistResponse.v0.2 (G1)“ mit Abgrenzung (Verlauf unter Systemtherapie gegenüber einmaliger Beurteilung nach definitiver Radiochemotherapie) | Entscheidung ergaenzungen-16 (a) legt das Element ausdrücklich „treatment nach G1“ an; R8 verlangt dann den G1-Hinweis in dieser Form. |
| `responseAfterChemoradiotherapy` | `standard_mappings[1].notes`, `issues[3]` | ConceptMap `mii-cm-onko-verlauf-gesamtbeurteilung-sct` bilde „K und P“ anders ab | bildet alle fünf Werte anders ab: V 550991000124107, T 551001000124108, K 260388006, P 419835002, U 385432009 | ConceptMap im Paket 2026.0.3 gelesen; alle fünf Zielcodes am Server aktiv (SNOMED CT International 20260701). Die Aussage war unvollständig. |
| `responseAfterChemoradiotherapy` | `issues[5]` | „Fundstellen nicht übernommen (Regel Fundstellen ohne umgesetzte Angabe bzw. doppelt)“ | Grund je Fundstelle: Empf. 16.6 stützt die Untersuchung, Empf. 8.69 das Regime, Onkopedia Abb. 4 Fußnote 4 ist nur eine Abkürzungslegende, QI 13/15 doppelt | Die Abkürzungslegende stützt die umgesetzten Werte; die pauschale Begründung „ohne umgesetzte Angabe“ (R5) traf für sie nicht zu. |
| `systemicTherapyRegimenTreatment` | `label_de`, `definition_de`, `instruction_de`, `issues` (neu nach dem Abgrenzungspunkt) | Aufzählung ohne die Chemotherapie einer definitiven Radiochemotherapie | Chemotherapie einer definitiven Radiochemotherapie (simultan oder sequenziell, Abfolge in `chemoradiotherapySequence`) ergänzt; offener Punkt mit Begründung und Freigabevorbehalt | Die Aufzählung war abschließend formuliert und ließ die Systemtherapie der definitiven Radiochemotherapie (z. B. Platin/Etoposid beim SCLC Limited Disease) ohne Element: Sie beginnt in der Therapiephase, ist nach oBDS als Systemtherapie zu melden, und `chemoradiotherapySequence` hängt per `dependsOn` an `systemicTherapyPeriod`, einer Teilangabe dieses Elements. Erweiterung gegenüber dem Wortlaut des Auftrags, deshalb bei der Freigabe zu bestätigen. |
| `postoperativeComplication` | `evidence.guideline_references[3]` (ICHOM) | Fundstelle Tab. 2, Abschnitt Complications und Abstract zusammengefasst, ohne Zitat | Tab. 2 und Abschnitt Complications mit Zitat aus Tab. 2 („Presence or absence of grade ≥3 event by Clavien–Dindo classification“, zeichengleich aus `kandidaten.json`); Abstract (6 Monate) nur noch mit Fundort in `issues` | Zitatregel R7 schließt ICHOM nicht aus, andere Entwürfe dieses Laufs zitieren ICHOM (`treatmentRelatedDeath`, `vitalStatus`, `placeOfDeath`). Der Abstract stützt nur den nicht übernommenen 6-Monats-Bezug (R5). |
| `postoperativeComplication` | `issues` (ICHOM), `provenance.verification[1].result` | „ICHOM-Fundstelle ohne Zitat …“; „4 Fundstellen, davon 3 mit wörtlichem Zitat“ | ICHOM ohne Dokumentationspflicht (Entscheidung 16), Zitat aus Tab. 2; „davon 4 mit wörtlichem Zitat“; Fundort des Abstracts im Punkt zum 6-Monats-Bezug | Folge der Änderung oben. |
| `postoperativeComplication` | `value_set.notes` | 233604007 Pneumonia ohne Hinweis | Hinweis: genauer wäre 314978007 Postoperative pneumonia (aktiv, Unterbegriff von 233604007); gewählt ist das Ziel der ConceptMap | Transparenz; 233604007 ist das Ziel der MII-ConceptMap für PMN und bleibt Wert. |
| `resectionSpecimen` | `standard_mappings[2].notes` (mCODE) | „die SNOMED-Specimen-Codes über die extensible-Bindung“ | v2-0487 enthält allgemeine Typen (TISS, TUMOR); unter extensible gehört ein passender v2-0487-Code ins CodeableConcept, der SNOMED-Code als zusätzliches Coding | Bei extensible muss ein passender Code des ValueSets verwendet werden, wenn es einen gibt; TISS und TUMOR passen. Die frühere Aussage war für mCODE nicht konform. |
| `adverseEventCtcaeTreatment` | `standard_mappings[1].notes` (MII) | ConceptMap ohne Hinweis auf Grad 2 | ConceptMap nennt für Grad 2 1255665007 Moderate statt 6736007 | Abweichung stand nur im Bericht, nicht im Element (wie im Bestand `adverseEventCtcaeGrade`). |
| Bericht | „Angewandte Regeln“ (Zitate), Elementtabellen `systemicTherapyRegimenTreatment`, `responseAfterChemoradiotherapy`, `postoperativeComplication`, „Nicht gefunden / offen“ (ConceptMap, ICHOM-Zitate), „Prüfläufe“ (Zitate) | Stand vor der Gegenprüfung | jeweils mit Vermerk „Gegenprüfung“ nachgetragen | Folge der Änderungen oben |

`provenance.history` bleibt unverändert: Die Entwürfe sind Erstfassungen dieses Laufs („Erstfassung … nach der Gesamtprüfung“), die Gegenprüfung gehört zur Erstfassung; ein Zusatz nach R10 würde doppeln. Versionen, IDs und `uuid` unverändert. `resectionPathologyReport` ist unverändert.

Unverändert bestätigt: Phase `treatment`, Ordner, Dateinamen, Namen und IDs wie im Auftrag; R1 (nur `responseAfterChemoradiotherapy` mit Datentyp `code`, Bindung `required` an Standardcodes wie `recistResponse`, nach ergaenzungen-16 a; alle anderen CodeableConcept/extensible bzw. Reference); R2 und R3 nicht berührt; R4-Hinweis bei `systemicTherapyRegimenTreatment` und `responseAfterChemoradiotherapy`; R5 (KN 14, 90-Tage-Letalität, Empf. 8.98, 9.19, 9.20 mit Fundort in `issues`); R6 (Komponenten in Definition, Hinweisen und `value_set.notes`); R7 (keine Quelle der Ausschlussliste; alle 25 Zitate zeichengleich in `kandidaten.json`); Pflicht-Fundstellen vollständig und zuerst (Tab. 47 über die Einleitung zu Tab. 46/47 bzw. Tab. 47 selbst; QI 3, 13, 14, 16 und KN 28 einschließlich Vorschau 2027; KN 29; QI 13 und QI 15 Nenner; oBDS 13.5 und KN 15), höchstens 8 je Element; Abschnitte, Fundorte, Grade und Evidenzlevel wie in `kandidaten.json` (Grad-Angaben außerhalb des Enums als `n/a` mit Art in `section`). Codes: alle 61 Nicht-MedDRA-Codings aktiv mit Anzeigetext wie am Server, semantic tag passend zur Rolle (Specimen-Codes `specimen`, Größe und Specimen type `observable entity`, Ereignisse und Komplikationen `disorder`, Schweregrade `qualifier value`, Clavien-Dindo-Grade `finding`, Beobachtung 789279006 `observable entity`, keine Komplikation 1373687003 `situation`, Bericht 371528001 `record artifact`); [MedDRA-Code entfernt] im MII-ValueSet `mii-vs-onko-nebenwirkung-art` enthalten; keine genaueren Codes für die Bronchusstumpfinsuffizienz (nur 1366730005) und den postoperativen Pneumothorax gefunden. Mappings: alle Canonicals in der Paketliste; Profilangaben geprüft (Patho-Report: Pattern 60568-3 „Pathology synoptic report“, specimen 1..*, diagnostic-conclusion 1..1; Onko-Befund: Pattern 22034-3 „Pathology report Cancer Narrative“, conclusion 1..1; Patho-Specimen: collection.method 1..1 extensible an is-a 118292001; AdverseEvent: event.coding required MedDRA-ValueSet, seriousness 1..1 required, suspectEntity 1..*; Verlauf: focus 1..1, value extensible; Operation: compl_obds und compl_icd10 required; Systemische Therapie: Intention 1..1, performedPeriod.start 1..1, Therapieart required, usedCode extensible; mCODE CancerDiseaseStatus preferred, CancerRelatedMedicationRequest extensible an VSAC) und je Element `fhir-r4-base`; oBDS-Pfade (Pathologie_Typ, Histologie_Typ, Nebenwirkung_Typ, Verlauf_Typ, OP/Komplikationen mit N/U, SYST/Therapieart, Protokoll) im XSD vorhanden. G2: die 10 `isPartOf` der Resektat-Befunde und `resectionSpecimen` bzw. die 5 `isPartOf` der Systemtherapie-Teilangaben sind als `hasPart` gespiegelt, `extravasationEvent` (`specializes`) als `generalizes`; `neurotoxicityAssessment` führt 767659008 nicht mehr. Sensible Angaben: keine (alle Kandidaten „sensibel: nein“). Keine Personendaten, keine lokalen Pfade.

Dubletten: `scripts/check-duplicates.py` stuft gegen den Bestand `resectionSpecimen` und `postoperativeComplication` als EIGENSTÄNDIG ein; die NAH-DUBLETTEN der übrigen vier beruhen auf G1-Paaren (`systemicTherapyRegimen`, `adverseEventCtcae`, `recistResponse`), Teilangaben-Codes (`adverseEventCtcaeGrade`) oder gemeinsamen Wert- bzw. Dokumentcodes (`diagnosticReportDocument`, `tumorHistology`, `currentTumorStatus`, `brainMriFinding`, `ctThoraxFinding`, `postTherapyComplication`). Unter den Entwürfen gibt es außer den G1/G2-Paaren (`structuredPathologyReport`, `pathologySpecimen`, `extravasationEvent`) nur gemeinsame Allgemeincodes (Schweregrade, 261665006 Unknown, 233604007, 60046008). Echte Überschneidung bleibt nur `responseAfterChemoradiotherapy` ↔ `ctThoraxFinding` (siehe unten).

Prüfläufe nach den Korrekturen: `scripts/verify-terminology.py` über die 6 Entwürfe: 63 Codings, OK=61, UNVERIFIABLE=2 (MedDRA, Lizenz), Exit-Code 0. `check_draft.py` über `entwuerfe/neu`: 185/186 OK; die einzige Meldung betrifft einen Entwurf einer anderen Gruppe (`preferredPlaceOfCareAndDeath` → `advanceCarePlanning.v0.2`, Ziel ist eine Kopie unter `entwuerfe/ergaenzungen`); mit `entwuerfe/ergaenzungen` zusammen 228/228 OK.

## Offen nach der Gegenprüfung

- **`systemicTherapyRegimenTreatment` – Chemotherapie der definitiven Radiochemotherapie:** In der Gegenprüfung ergänzt (siehe oben). Bei der Freigabe bestätigen. Dazu passend hat `systemicTherapySetting` (andere Gruppe) keinen Wert für eine kurativ intendierte Systemtherapie ohne Bezug zur Operation (oBDS Stellung_OP O); festlegen, ob ein Wert dazukommt oder die Stellung aus `chemoradiotherapySequence` abgeleitet wird. Weiter offen: Übergang der palliativen Erstlinie (und einer Erhaltung im Stadium IV) zur Phase `surveillance`.
- **`responseAfterChemoradiotherapy` ↔ `ctThoraxFinding` (followup):** echte Überschneidung beim NSCLC Stadium III vor Durvalumab (Empf. 16.6; gemeinsame Codes 359746009, 709137006, beide auf oBDS 17.1/17.2 abgebildet). Welches Element den Befund „ohne Progress“ führt, steht aus (ergaenzungen-16).
- **Gegenhinweise in den Kopien (Integrationsschritt):** Die Kopie `recistResponse` verweist auf `responseAfterChemoradiotherapy`, trägt aber keinen G1-Hinweis „Gleiche Angabe in Phase treatment: …responseAfterChemoradiotherapy.v0.1 (G1)“; ebenso die Kopie `postTherapyComplication` für `postoperativeComplication` (e2 führt den Verweis als „ohne Beziehung“). Die Kopie `postTherapyComplication` führt ICHOM weiter ohne Zitat, der Entwurf jetzt mit Zitat; einheitlich festlegen.
- **Wertebereich `responseAfterChemoradiotherapy`:** gleiche Zustandsbefunde wie `recistResponse`, die MII-ConceptMap bildet alle fünf oBDS-Werte auf andere SNOMED-Codes ab; mit dem offenen Punkt „Wertebereich vs. Definition“ in `recistResponse` gemeinsam entscheiden.
- **`adverseEventCtcaeTreatment`:** eigenes G1-Element zum Grad (`adverseEventCtcaeGrade`) in `treatment` nötig oder Komponente; MedDRA-Pflicht im MII-Profil (SNOMED-Codes dort nicht zulässig, MedDRA am TermServ nicht prüfbar); Abgrenzung zu `immuneRelatedAdverseEvent` und `postTherapyComplication`. Kategorie `befund` (wie Bestand `adverseEventCtcae`) gegenüber `diagnose` beim Spezialfall `extravasationEvent` angleichen.
- **`postoperativeComplication`:** Platz des Clavien-Dindo-Grads (weder oBDS-Lunge noch MII-Profil `mii-pr-onko-operation`); 1366730005 bleibt Näherung für die Bronchusstumpfinsuffizienz.
- **`resectionPathologyReport`:** ob `residualTumorClassification`, `lymphovascularPerineuralInvasion` sowie PD-L1 und molekulare Befunde am Resektat Teile des Berichts werden.
- **`pathologySpecimen` (diagnostics, andere Gruppe):** gleiche ungenaue mCODE-Notiz wie vorher in `resectionSpecimen` („SNOMED-Specimen-Codes über die extensible-Bindung“); dort nicht geändert.
