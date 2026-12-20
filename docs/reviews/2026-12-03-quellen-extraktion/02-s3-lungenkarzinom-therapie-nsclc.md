# S3-Leitlinie Lungenkarzinom – Therapie des NSCLC: Kandidaten für Datenelemente (Teil 02, 2026-12-03)

> **Momentaufnahme (datiert, unveränderlich), Stand 2026-12-03.**
>
> **Auftrag der Maintainer:in (2026-12-03):** „Extrahiere aus folgenden Dokumenten die für die Lungenkrebsversorgung relevanten Datenelemente und überführe sie in den Katalog – recherchiere ggf. nach aktuellen Leitlinien und Informationsquellen …“. Dieser Teil: S3-Leitlinie Lungenkarzinom, Therapie des NSCLC in allen Stadien (Tumorboard und Therapieentscheidung, Operation, Strahlen- und Radiochemotherapie, Systemtherapie, Stadium IV mit Oligometastasierung, Ansprechen unter kurativer Therapie). Dieser Schritt findet und dokumentiert nur Kandidaten.
>
> **Quelle:** S3-Leitlinie Prävention, Diagnostik, Therapie und Nachsorge des Lungenkarzinoms, **Langversion 5.1, Juli 2026**, AWMF-Registernummer 020-007OL (Leitlinienprogramm Onkologie). Das ist laut Herausgeberseite die aktuelle Fassung (abgerufen 2026-12-03); die Seite führt daneben 5.0 (Juni 2026). Gültig bis zur nächsten Aktualisierung, längstens bis Mai 2031 (Kap. 2.1.3, S. 29). **Der Katalog zitiert dieselbe Fassung 5.1 – keine Abweichung.**
>
> **Gelesen:** PDF der Langversion von der Herausgeberseite (https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom), mit `pdftotext` in Text umgewandelt; die PDF liegt nicht im Repo. Kap. 8 (S. 200–409) über alle 161 Empfehlungen und Statements (97 „geprüft 2026“, 48 „modifiziert 2026“, 16 „neu 2026“), Hintergrundtexte gezielt; dazu Kap. 6.5 (Tab. 23), 6.6.7, 6.6.9, 6.6.10, 6.7, 17, 18 (Qualitätsindikatoren) und 19.3. Seitenangaben sind die gedruckten Seitenzahlen. Für Standardbezüge zusätzlich: oBDS-XML-Schema 3.1.0 vom 14.10.2026 und Feldliste auf basisdatensatz.de (Stand 12.07.2021), beide am 2026-12-03 abgerufen.
>
> **KI-Unterstützung:** Claude Code (Fable 5.2) mit KI-Sub-Agenten. Keine Person hat die Inhalte bisher geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Gegenprüfung:** Am 2026-12-03 hat ein zweiter KI-Agent alle Fundstellen, Standardbezüge und Katalogbezüge gegen die Quellen geprüft und diese Datei korrigiert. Was sich geändert hat, steht im Abschnitt „Änderungen der Gegenprüfung“ am Ende.
>
> **Status:** Kandidaten, nicht fachlich geprüft, keine Aufnahme ohne Freigabe je Element (AGENTS.md Regel 1). Im Repo wurden nur diese Datei und die gleichnamige JSON-Datei angelegt; sonst nichts geändert.

## Kurzfassung

- **53 Kandidaten** mit 130 wörtlichen Fundstellen (128 aus der Autorfassung, 2 in der Gegenprüfung ergänzt). Dieselben Kandidaten maschinenlesbar: `02-s3-lungenkarzinom-therapie-nsclc.json`.
- **Nach Abschnitt:** diagnostik-staging 3, pathologie-molekular 4, tumorboard-therapieentscheidung 12, operation 9, strahlentherapie 12, systemtherapie 9, supportiv 2, palliativ 1, register-uebergreifend 1.
- **Nach Priorität:** A 27 (ausdrückliche Dokumentationspflicht, Zähler oder Nenner eines Qualitätsindikators oder starke Empfehlung, die ohne die Angabe nicht anwendbar ist), B 20 (empfohlen oder nützliches Merkmal), C 6 (optional).
- **Nach Bezug zum Katalog (nach der Gegenprüfung):** neu 30, ergänzt ein bestehendes Element 21, vorhanden 2 (Kandidaten 19 und 39). Weiteres Vorhandenes steht in der Tabelle „Im Katalog schon abgedeckt“.
- **Sensibel:** 3 Kandidaten (17 genetische Tumordaten, 47 HIV/Hepatitis/Autoimmunerkrankung, 52 Palliativangebot).
- **Größte Lücken des Katalogs:** Operation, Strahlen- und Systemtherapie stehen nur als Rückblick im Katalog (`curativeTreatmentModality`, `cancerTreatmentHistory`), dazu die prophylaktische Schädelbestrahlung beim SCLC. `cancerTreatmentHistory` nennt zwar „Schema, Zeitraum“ und ist auf die oBDS-Felder für Operation, Bestrahlung und Systemtherapie abgebildet; mit seinem Datentyp trägt es aber nur die Modalität (offener Punkt im Element selbst). `tumorBoardDecision` führt Datum und Art der Konferenz sowie Operabilität und Resektabilität (neu in Version 5, mit Dokumentationspflicht) nur als Freitext. Ganz fehlen R-Status, PD-L1, molekulare Ersttestung, Stellung der Therapie zur Operation sowie Technik und Dosis der Bestrahlung.
- **Qualitätsindikatoren:** Die NSCLC-Therapie-Indikatoren QI 2, 3, 5, 6, 7, 11, 12 und 13 lassen sich mit dem heutigen Katalog nicht berechnen; QI 14 nur näherungsweise (über Substanzen, Stadium und ECOG). Die A-Kandidaten decken die fehlenden Zähler- und Nennergrößen ab. Für QI 13 fehlt nach der Gegenprüfung vor allem die PD-L1-Expression; „ohne Progress“ nach Radiochemotherapie deckt `ctThoraxFinding` schon ab.
- **Nicht wiederholt:** ECOG vor Therapie, Restaging-Bildgebung und RECIST im Stadium IV, Therapielinie, ZNS-Bildgebung bei Treibermutation, Resistenztestung, frühe Palliativversorgung – im Katalog vorhanden.
- **Die Quelle deckt nicht ab:** kein eigenes Kapitel zu Hirn- und Knochenmetastasen beim NSCLC (nur Oligometastasierung und Empf. 8.78); keine Dosis-Volumen-Kennwerte der Risikoorgane; kein Graduierungssystem für postoperative Komplikationen oder Strahlenfolgen; keine Kriterien und Zeitpunkte für das Ansprechen unter kurativer Therapie; keine Vorgaben zu Dosis und Dosisanpassung der Systemtherapie. Kap. 6.7 (funktionelle Operabilität) und Kap. 15 (Rehabilitation) sind ausgesetzt.
- **Auffällig in der Quelle:** Drei Qualitätsindikatoren nutzen die Robinson-Untergruppen IIIA1–IIIA4, die Empfehlungen seit Version 5 TNM 9 (N2a/N2b). Die Angaben in der QI-Tabelle passen an mehreren Stellen nicht zu den Empfehlungskästen (siehe Offene Punkte).
- **Standardbezüge:** Nur der oBDS 3.1.0 wurde geprüft (XSD-Pfade; Feldnummern aus der Feldliste). MII KDS und mCODE wurden nicht geprüft und sind deshalb nicht angegeben.
- **Vor einer Aufnahme zu klären:** Der Katalog hat keine Phase für die Therapie. Das Schema erlaubt heute nur vier Phasen (enum); `treatment` steht dort nur in der Beschreibung als mögliche Erweiterung. Eine neue Phase ist also eine Schema-Änderung mit eigener Freigabe. Mehrere Kandidaten überschneiden sich mit den Teilen Pathologie, Diagnostik, Register und Palliativ.

## Alle Kandidaten

| Nr | Name | Bezeichnung | Abschnitt | Priorität | Bezug zum Katalog | Fundstelle | Grad |
|--:|---|---|---|:-:|---|---|---|
| 1 | `tumorBoardPresentation` | Vorstellung im Thorax-Onkologischen Tumorboard (Datum, Art) | tumorboard-therapieentscheidung | A | ergänzt `tumorBoardDecision` | Empf. 17.1, S. 501 | EK |
| 2 | `tumorBoardGuidelineDeviation` | Abweichung der Tumorboard-Entscheidung von der Leitlinie (mit Begründung) | tumorboard-therapieentscheidung | A | ergänzt `tumorBoardDecision` | Empf. 17.2, S. 501 | EK |
| 3 | `operabilityAssessment` | Operabilität (technisch, funktionell, onkologisch) | tumorboard-therapieentscheidung | A | ergänzt `tumorBoardDecision` | Empf. 8.26, S. 233 | EK |
| 4 | `resectabilityClassification` | Einstufung der Resektabilität durch das initiale Tumorboard | tumorboard-therapieentscheidung | A | ergänzt `tumorBoardDecision` | Empf. 8.30, S. 234 | EK |
| 5 | `postInductionRestaging` | Re-Staging nach neoadjuvanter Therapie | tumorboard-therapieentscheidung | A | neu | Empf. 8.31, S. 234 | EK |
| 6 | `oligometastaticDiseaseStatus` | Oligometastasierung (OMD) – Prüfung und Art | tumorboard-therapieentscheidung | A | neu | Empf. 8.81, S. 288 | EK |
| 7 | `molecularTumorBoardPresentation` | Vorstellung im molekularen Tumorboard | tumorboard-therapieentscheidung | B | neu | Empf. 8.117, S. 347 | B / LoE ⊕⊝⊝⊝ |
| 8 | `treatmentWithoutHistologicalConfirmation` | Therapie ohne pathologische Diagnosesicherung (Begründung) | tumorboard-therapieentscheidung | B | neu | Empf. 8.12, S. 210 | EK |
| 9 | `pretherapeuticWeightLoss` | Gewichtsverlust vor Therapiebeginn | tumorboard-therapieentscheidung | A | ergänzt `weightChangePercent` | Empf. 8.34, S. 235 | EK |
| 10 | `serumLdhPretherapeutic` | Serum-LDH vor Therapiebeginn | tumorboard-therapieentscheidung | A | ergänzt `laboratoryPanelSurveillance` | Empf. 8.34, S. 235 | EK |
| 11 | `geriatricAssessment` | Geriatrische Einschätzung vor multimodaler Therapie | tumorboard-therapieentscheidung | B | neu | Empf. 8.33, S. 235 | A / LoE 3 |
| 12 | `comorbidityIndexScore` | Komorbiditätsscore (z. B. Charlson) | tumorboard-therapieentscheidung | C | ergänzt `comorbidity` | Empf. 8.1, S. 200 | EK |
| 13 | `mediastinalNodalDiseasePattern` | Muster des Lymphknotenbefalls (N1/N2: Anzahl, Größe, bulky, infiltrativ) | diagnostik-staging | B | ergänzt `tnmStage` | Empf. 8.30, S. 234 | EK |
| 14 | `stageIIIAN2Subgroup` | Untergruppe des Stadiums IIIA(N2) nach Robinson (IIIA1–IIIA4) | diagnostik-staging | A | neu | QI 6, S. 506 | QI |
| 15 | `distantMetastasisSiteAndCount` | Fernmetastasen: Lokalisation und Anzahl | diagnostik-staging | B | neu | Statement 8.152, S. 389 | EK |
| 16 | `pdl1Expression` | PD-L1-Expression (TPS, IC-Score) | pathologie-molekular | A | neu | Empf. 6.60, S. 175 | EK |
| 17 | `therapyRelevantMolecularAlteration` | Therapierelevante molekulare Alteration (Ersttestung) | pathologie-molekular | A | neu | Empf. 8.151, S. 387 | EK |
| 18 | `pathologicalRegressionGrade` | Regressionsgrad nach neoadjuvanter Therapie (Junker) | pathologie-molekular | A | neu | Empf. 6.57, S. 173 | EK |
| 19 | `histologicTransformation` | Histologische Transformation unter zielgerichteter Therapie (SCLC-Transformation) | pathologie-molekular | C | vorhanden `tumorHistology` | Empf. 8.122, S. 356 | EK |
| 20 | `lungResectionDate` | Datum der Lungenresektion | operation | A | ergänzt `cancerTreatmentHistory` | Empf. 8.42, S. 251 | A / LoE 1 |
| 21 | `lungResectionType` | Art der Lungenresektion | operation | A | ergänzt `cancerTreatmentHistory` | Empf. 8.14, S. 215 | A / LoE 3 |
| 22 | `surgicalApproach` | Operativer Zugang (offen, VATS, RATS) | operation | B | neu | Empf. 8.15, S. 215 | B / LoE 2 |
| 23 | `lymphNodeDissectionExtent` | Ausmaß der Lymphknotendissektion | operation | A | neu | Empf. 8.38, S. 249 | A / LoE 2 |
| 24 | `residualTumorStatus` | Residualtumor-Status (R-Klassifikation) | operation | A | neu | Empf. 8.41, S. 251 | A / LoE 3 |
| 25 | `resectionMarginDistance` | Resektionsabstand am Lungenparenchym | operation | A | neu | Empf. 8.14, S. 215 | A / LoE 3 |
| 26 | `postoperativeComplication` | Postoperative Komplikation (30 Tage) und perioperative Sterblichkeit | operation | B | ergänzt `postTherapyComplication` | Kap. 8.3.2 (Hintergrund), S. 217 | ohne |
| 27 | `preoperativeLungFunction` | Lungenfunktion vor Resektion (FEV1, TLCO, postoperativ vorhergesagt) | operation | B | ergänzt `fev1PercentPredicted` | Empf. 6.69, S. 181 | B / LoE nicht angegeben |
| 28 | `spiroergometryPeakOxygenUptake` | Maximale Sauerstoffaufnahme in der Spiroergometrie (VO2max) | operation | C | neu | Empf. 6.71, S. 184 | B / LoE nicht angegeben |
| 29 | `radiotherapyPeriod` | Strahlentherapie: Beginn, Ende, Unterbrechung | strahlentherapie | A | ergänzt `cancerTreatmentHistory` | Empf. 8.67, S. 273 | A / LoE 4 |
| 30 | `radiotherapyTechnique` | Bestrahlungstechnik | strahlentherapie | A | neu | Empf. 8.10, S. 209 | A / LoE 2 |
| 31 | `radiotherapyTotalDose` | Strahlentherapie: Gesamtdosis | strahlentherapie | A | neu | Empf. 8.66, S. 273 | A / LoE 2 |
| 32 | `radiotherapyFractionation` | Strahlentherapie: Einzeldosis und Zahl der Fraktionen | strahlentherapie | A | neu | Empf. 8.11, S. 210 | EK |
| 33 | `biologicallyEffectiveDose` | Biologisch effektive Dosis (BED10) bei Stereotaxie | strahlentherapie | B | neu | Empf. 8.11, S. 210 | EK |
| 34 | `radiotherapyTargetVolume` | Strahlentherapie: Zielgebiet | strahlentherapie | B | ergänzt `cancerTreatmentHistory` | Empf. 8.65, S. 273 | B / LoE 3 |
| 35 | `radiochemotherapySequence` | Radiochemotherapie: simultan oder sequenziell | strahlentherapie | A | ergänzt `curativeTreatmentModality` | Empf. 8.63, S. 272 | EK |
| 36 | `radiotherapyPlanningPetCt` | PET-CT zur Bestrahlungsplanung | strahlentherapie | B | neu | Empf. 8.65, S. 273 | B / LoE 3 |
| 37 | `organAtRiskDose` | Dosisbelastung der Risikoorgane (Lunge, Herz, Ösophagus) | strahlentherapie | C | neu | Empf. 8.65, S. 273 | B / LoE 3 |
| 38 | `radiationToxicity` | Akute Strahlentherapie-Toxizität (Pneumonitis, Ösophagitis) | strahlentherapie | B | ergänzt `adverseEventCtcae` | Kap. 8.5.4 (Hintergrund), S. 276 | ohne |
| 39 | `responseAfterDefinitiveRadiochemotherapy` | Remissionsstatus nach definitiver Radiochemotherapie | strahlentherapie | A | vorhanden `ctThoraxFinding` | Empf. 8.68, S. 274 | A / LoE 2 |
| 40 | `localAblativeTherapyOfMetastases` | Lokal ablative Therapie von Metastasen | strahlentherapie | A | neu | Empf. 8.157, S. 390 | A / LoE 2 |
| 41 | `therapySettingRelativeToSurgery` | Stellung der Therapie zur Operation (neoadjuvant, adjuvant, perioperativ, definitiv) | systemtherapie | A | neu | Empf. 8.56, S. 265 | A / LoE 2 |
| 42 | `systemicTherapyRegimen` | Systemtherapie-Regime – Erweiterung auf kurative Stadien, Therapieart und Protokoll | systemtherapie | A | ergänzt `systemicTherapyRegimen` | Empf. 8.98, S. 312–313 | A / LoE ⊕⊕⊕⊕ bis ⊕⊕⊕⊝ |
| 43 | `systemicTherapyPeriod` | Systemtherapie: Beginn und Ende | systemtherapie | A | ergänzt `systemicTherapyRegimen` | Empf. 8.42, S. 251 | A / LoE 1 |
| 44 | `systemicTherapyCycleCount` | Zahl der applizierten Zyklen | systemtherapie | B | neu | Empf. 8.64, S. 272 | B / LoE 1 |
| 45 | `plannedSystemicTherapyDuration` | Geplante Dauer der Systemtherapie | systemtherapie | B | neu | Empf. 8.46, S. 253 | A / LoE ⊕⊕⊕⊕ bis ⊕⊕⊕⊝ |
| 46 | `systemicTherapyEndReason` | Grund für das Ende der Systemtherapie | systemtherapie | B | neu | Empf. 8.89, S. 303 | A / LoE 2 |
| 47 | `immunotherapyRiskFactors` | Risikofaktoren und Gegenanzeigen für eine Immuntherapie | systemtherapie | B | ergänzt `riskFactorAndAlert` | Empf. 8.87, S. 294 | EK |
| 48 | `progressionPattern` | Progressionsmuster (Oligoprogression, systemischer Progress, ZNS) | systemtherapie | B | neu | Empf. 8.129, S. 368 | EK |
| 49 | `offLabelUse` | Einsatz außerhalb der Zulassung (Off-Label-Use) | systemtherapie | C | neu | Empf. 8.137, S. 374 | EK |
| 50 | `thromboembolismRiskCounselling` | Aufklärung über Thromboembolierisiko und Prophylaxe bei ROS1-Fusion | supportiv | B | neu | Empf. 8.140, S. 375 | EK |
| 51 | `selfHelpGroupInformation` | Hinweis auf Selbsthilfegruppen | supportiv | C | ergänzt `rehabilitationAndSocialCounselling` | Empf. 8.77, S. 287 | EK |
| 52 | `palliativeCareOfferDate` | Datum des Angebots der Palliativberatung | palliativ | B | ergänzt `earlyPalliativeReferral` | Empf. 8.3, S. 202 | B / LoE 3 |
| 53 | `clinicalTrialParticipation` | Studienteilnahme | register-uebergreifend | B | neu | Empf. 8.119, S. 355 | EK |

Fundstelle und Grad nennen die jeweils erste Fundstelle; weitere stehen im Block des Kandidaten. Grad und Evidenz in der Schreibweise der Quelle: A/B/0 = Empfehlungsgrad, EK = Expertenkonsens, ST = Statement, LoE = Evidenzlevel (Oxford 2011 bzw. GRADE-Symbole), QI = Qualitätsindikator, „ohne“ = Hintergrundtext oder Tabelle ohne Empfehlungsgrad.

## Kandidaten im Einzelnen

Für alle Fundstellen gilt: Quelle S3-LL Lungenkarzinom, Version 5.1 (Juli 2026, AWMF 020-007OL), https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom, abgerufen 2026-12-03. Zitate sind wörtlich; Silbentrennung am Zeilenende ist aufgelöst, Schreibfehler der Quelle sind belassen.

### 1 `tumorBoardPresentation` – Vorstellung im Thorax-Onkologischen Tumorboard (Datum, Art)

- **Definition:** Datum und Art jeder Vorstellung im Thorax-Onkologischen Tumorboard: prätherapeutisch, postoperativ oder posttherapeutisch. Grundlage für den Qualitätsindikator „prätherapeutische Vorstellung“ und für die Frist bis zur Therapieentscheidung.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** dateTime + code (Art der Vorstellung)
- **Werte / Einheit:** Art: prätherapeutisch | postoperativ | posttherapeutisch (der oBDS kennt zusätzlich „Therapieplanung ohne Tumorkonferenz“). Zielgröße der Quelle: Entscheidung möglichst innerhalb von 10 Arbeitstagen nach Diagnosestellung.
- **Bezug zum Katalog:** ergänzt `tumorBoardDecision`
- **Fundstellen:**
  - Kap. 17 Grundsätze des Therapiemanagements, Empf. 17.1 (geprüft 2026, Starker Konsens), S. 501 · Grad: EK · Evidenz: n/a · „Jeder neu diagnostizierte Patient mit Lungenkarzinom soll in einem Thorax-Onkologischen Tumorboard vorgestellt werden.“
  - Kap. 18 Qualitätsindikatoren, Tab. 45, QI 5 (Referenz-Empf. 17.1), S. 505–506 · Grad: QI (Referenz-Empf.: EK, Starker Konsens) · Evidenz: n/a · „QI 5: Prätherapeutische Vorstellung Tumorkonferenz (modifiziert 2022)“
  - Kap. 8.6.1, Empf. 8.79 (geprüft 2026, Starker Konsens), S. 288 · Grad: EK · Evidenz: n/a · „Bei prätherapeutischer Vorstellung in einem interdisziplinären Zentrum sollte eine zeitnahe Entscheidungsfindung (möglichst innerhalb 10 Arbeitstagen nach Diagnosestellung) und -Umsetzung (interdisziplinäre Tumorkonferenz; Dokumentation der empfohlenen Therapie) gewährleistet sein.“
  - Kap. 8.3.2, Empf. 8.18 (geprüft 2026, Starker Konsens), S. 216 · Grad: B · Evidenz: 4 · „Nach R1-Resektion sollten im Thorax-Onkologischen Tumorboard die weiteren Therapiemöglichkeiten (z.B. Nachresektion oder Strahlentherapie) besprochen werden.“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): Tumorkonferenz/Datum, Tumorkonferenz/Typ {praeth, postop, postth, ther}; Feld 18.1 und 18.2 laut Feldliste basisdatensatz.de (Stand 12.07.2021)
  - oBDS 3.1.0 (XSD geprüft): Tumorkonferenz/Therapieempfehlung/Menge_Typ_Therapieempfehlung (kodierte Empfehlung; Feld 19.1)
- **Hinweise:** tumorBoardDecision (Hausarzt-Sicht) zitiert Empf. 17.1 und QI 5 schon und ist auf oBDS 18.1, 18.2, 19.1 und 19.2 abgebildet. Sein Datentyp ist aber Freitext; Datum und Art der Konferenz sind keine eigenen Werte. Das Element führt dazu selbst einen offenen Punkt (kodierte Teil-Elemente für Konferenztyp, Empfehlungstyp und Abweichung). Dieser Kandidat würde ihn umsetzen. Ohne Datum und Art lässt sich QI 5 nicht berechnen. Empf. 8.7 (EK, S. 204) wünscht zusätzlich die Beteiligung der Palliativversorgung an Tumorkonferenzen; das wäre ein Merkmal dieser Vorstellung. BPMN: Modell tumor-board (nur Modell-Ebene, kein Schritt geprüft).

### 2 `tumorBoardGuidelineDeviation` – Abweichung der Tumorboard-Entscheidung von der Leitlinie (mit Begründung)

- **Definition:** Angabe, ob die Entscheidung des Tumorboards von der gültigen Leitlinie abweicht, mit Begründung. Die Quelle verlangt Begründung und Dokumentation im Tumorboardprotokoll.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** boolean + text (Begründung)
- **Werte / Einheit:** ja | nein; Begründung als Text. Gründe, die der Hintergrundtext nennt (S. 502): Alter, Komorbiditäten, wirtschaftliche Aspekte.
- **Bezug zum Katalog:** ergänzt `tumorBoardDecision`
- **Fundstellen:**
  - Kap. 17, Empf. 17.2 (geprüft 2026, Starker Konsens), S. 501 · Grad: EK · Evidenz: n/a · „Abweichende Therapieentscheidungen sollen im Tumorboardprotokoll begründet und dokumentiert werden.“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): Tumorkonferenz/Therapieempfehlung/Abweichung_Patientenwunsch {J, N, U}; Feld 19.2 – deckt nur die Abweichung auf Wunsch der Patient:in ab
- **Hinweise:** tumorBoardDecision nennt Empf. 17.2 in der Quellenangabe, hat aber kein eigenes Merkmal für die Abweichung. Empf. 17.4 (EK, S. 501) erlaubt Therapiemodifikationen im Einzelfall; auch die gehören hierher. Der offene Punkt von tumorBoardDecision nennt nur die Abweichung auf Wunsch der Patient:in (oBDS 19.2), nicht die Abweichung von der Leitlinie.

### 3 `operabilityAssessment` – Operabilität (technisch, funktionell, onkologisch)

- **Definition:** Im Tumorboard im Konsens festgelegte Operabilität bei NSCLC im klinischen Stadium II/III, getrennt nach chirurgisch-technischer Resektabilität, funktioneller Operabilität und onkologischer Operabilität.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept (drei Teilangaben)
- **Werte / Einheit:** je Dimension: gegeben | nicht gegeben | unsicher. Die Quelle nennt keine Werteliste.
- **Bezug zum Katalog:** ergänzt `tumorBoardDecision`
- **Fundstellen:**
  - Kap. 8.5.1, Empf. 8.26 (neu 2026, Starker Konsens), S. 233 · Grad: EK · Evidenz: n/a · „Bei Patienten mit NSCLC im klinischen Stadium II/III soll im Rahmen des Thorax-Onkologischen Tumorboards im Konsens die Operabilität festgelegt und dokumentiert werden. Diese umfasst sowohl die chirurgisch-technische Resektabilität als auch die funktionelle und die onkologische Operabilität.“
  - Kap. 8.4 Pancoast-Tumor, Empf. 8.24 (geprüft 2026, Starker Konsens), S. 228 · Grad: B · Evidenz: 4 · „… eine unmittelbare erneute Evaluation bezüglich der Operabilität und dann entweder die Resektion oder bei Inoperabilität die unmittelbare Komplettierung der Radiochemotherapie …“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** Neu in Version 5 und mit ausdrücklicher Dokumentationspflicht. tumorBoardDecision nennt „Therapiebarkeit (… Resektabilität)“ in der Definition und zitiert Empf. 8.26 bereits als Quelle, hält die Angabe aber nur im Freitext; die drei Dimensionen sind keine eigenen Werte. Deshalb „ergänzt“ statt „neu“. Der Hintergrundtext (S. 237) sagt, eine einheitliche Definition der Resektabilität fehle international; die Werteliste wäre mit den klinischen Partnern festzulegen. BPMN: Laut Inventar (04-bpmn-bezug.md) gibt es im Pfad-Repo auf dem Branch refinement/update-treatment-planning ein Modell „Behandlungsplanung“ (Operabilitätsprüfung); es liegt nicht auf main.

### 4 `resectabilityClassification` – Einstufung der Resektabilität durch das initiale Tumorboard

- **Definition:** Ergebnis der ersten Tumorboard-Entscheidung im Stadium II/III: primär resektabel, resektabel nur mit Pneumonektomie oder keine R0-Resektion erreichbar; dazu die Angabe „unsichere Resektabilität“.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** primär resektabel | Pneumonektomie notwendig | keine R0-Resektabilität | unsichere Resektabilität
- **Bezug zum Katalog:** ergänzt `tumorBoardDecision`
- **Fundstellen:**
  - Kap. 8.5.1, Empf. 8.30 (modifiziert 2026, Starker Konsens), S. 234 · Grad: EK · Evidenz: n/a · „… ob primäre Resektabilität, ob Notwendigkeit Pneumonektomie oder fehlende R0-Resektabilität vorliegt. Diese Festlegung soll dokumentiert werden.“
  - Kap. 8.5.1, Empf. 8.28 (neu 2026, Starker Konsens), S. 233 · Grad: EK · Evidenz: n/a · „Bei Patienten mit NSCLC Stadium IIIA/IIIB und unsicherer Resektabilität sollte die Empfehlung zur Art der multimodalen Therapie, insbesondere Konzepte mit vs. ohne OP, erst nach erweiterter Diagnostik und eingehender Diskussion im Thorax-Onkologischen Tumorboard …“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** tumorBoardDecision führt die Resektabilität nur im Freitext (Definition; Quellenangabe Empf. 8.26); Empf. 8.30 zitiert es nicht. Deshalb „ergänzt“ statt „neu“. Eng verwandt mit operabilityAssessment. Vorschlag: getrennt halten, weil Empf. 8.26 drei Dimensionen verlangt und Empf. 8.30 ein Ergebnis mit drei Ausprägungen. Empf. 8.29 (EK, S. 234) verlangt dafür Diagnostik, die nicht älter als 4 Wochen ist (CT mit Kontrastmittel, FDG-PET/CT, EBUS/EUS); das gehört in den Teil Diagnostik.

### 5 `postInductionRestaging` – Re-Staging nach neoadjuvanter Therapie

- **Definition:** CT mit Kontrastmittel nach neoadjuvanter Therapie zum Ausschluss eines Progresses (Datum, Ergebnis) und erneute Prüfung der funktionellen Operabilität vor der Operation.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** dateTime + code
- **Werte / Einheit:** Ergebnis: kein Progress | Progress; funktionelle Operabilität: gegeben | nicht gegeben
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.5.1, Empf. 8.31 (neu 2026, Starker Konsens), S. 234 · Grad: EK · Evidenz: n/a · „Nach neoadjuvanter Therapie soll ein CT mit i. v. KM zum Ausschluß Progress durchgeführt, sowie erneut die funktionelle Operabilität überprüft werden.“
  - Kap. 8.4 Pancoast-Tumor, Empf. 8.24 (geprüft 2026, Starker Konsens), S. 228 · Grad: B · Evidenz: 4 · „… eine unmittelbare erneute Evaluation bezüglich der Operabilität und dann entweder die Resektion oder bei Inoperabilität die unmittelbare Komplettierung der Radiochemotherapie …“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** postInductionEvaluationDate im Katalog meint die Evaluation nach Systemtherapie im Stadium IV, nicht das Re-Staging vor einer Operation. Die Quelle nennt kein Kriteriensystem (RECIST nur in Studienberichten) und keinen Zeitpunkt.

### 6 `oligometastaticDiseaseStatus` – Oligometastasierung (OMD) – Prüfung und Art

- **Definition:** Ergebnis der Prüfung vor Therapiebeginn, ob eine Oligometastasierung mit möglichem kurativem Ansatz vorliegt, und ob sie synchron oder metachron ist.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** keine OMD | synchrone OMD | metachrone OMD (Abstand mindestens 6 Monate zur kurativ behandelten Primärdiagnose)
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.6.1, Empf. 8.81 (geprüft 2026, Starker Konsens), S. 288 · Grad: EK · Evidenz: n/a · „Vor Einleitung einer Therapie soll geprüft werden, ob eine OMD (oligometastatic disease) Situation mit einem potentiell kurativen Ansatz vorliegt.“
  - Kap. 8.6.14, Statement 8.153 (geprüft 2026, Starker Konsens), S. 389 · Grad: EK · Evidenz: n/a · „Eine synchrone Oligometastasierung des NSCLC ist definiert durch die zeitgleiche Diagnose des lokoregionären Primärtumors sowie der Oligometastasierung, während bei der metachronen Oligometastasierung ein Intervall von mindestens 6 Monaten …“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): ST/Intention kennt den Wert O = „lokal kurativ bei Oligometastasierung“ (Feld 14.1); ein eigenes Feld für den OMD-Status gibt es nicht
- **Hinweise:** treatmentIntent (kurativ/palliativ) kennt die OMD nicht als eigene Lage; structuredFollowUpPlan nennt OMD nur als Geltungsbereich. Die Quelle selbst nennt uneinheitliche Definitionen (eine Metastase bis 3–5 Metastasen; Statement 8.152).

### 7 `molecularTumorBoardPresentation` – Vorstellung im molekularen Tumorboard

- **Definition:** Datum und Empfehlung einer Vorstellung im molekularen Tumorboard bei seltenen oder nicht zugelassenen molekularen Konstellationen.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** dateTime + text (Empfehlung)
- **Werte / Einheit:** Anlässe laut Quelle: EGFR-Exon-20-Insertion, BRAF Nicht-V600, ROS1-Resistenz (G2032R, off-target), weitere Treiber ohne Zulassung
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.6.4.1, Empf. 8.117 (geprüft 2026, Starker Konsens), S. 347 · Grad: B · Evidenz: ⊕⊝⊝⊝ · „NSCLC Stadium IV mit Exon-20-Insertionsmutationen sollten in einem molekularen Tumorboard besprochen werden.“
  - Kap. 8.6.7, Empf. 8.141 (geprüft 2026, Konsens), S. 377 · Grad: B · Evidenz: 3 · „Nicht-V600 Mutations+ NSCLC Patienten sollten in einem molekularen Tumorboard besprochen werden.“
  - Kap. 8.6.6.2, Empf. 8.138 (geprüft 2026, Starker Konsens), S. 374 · Grad: EK · Evidenz: n/a · „… sollte der Einsatz von potentiell wirksamen Substanzen, nach Diskussion in einem molekularen Tumorboard, unabhängig vom Zulassungsstatus angeboten werden.“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** Der oBDS-Typ der Tumorkonferenz (praeth, postop, postth, ther) kennt kein molekulares Tumorboard. BPMN: eigenes Modell molecular-tumor-board (nur Modell-Ebene).

### 8 `treatmentWithoutHistologicalConfirmation` – Therapie ohne pathologische Diagnosesicherung (Begründung)

- **Definition:** Angabe, dass eine Lungenstereotaxie ohne pathologische Sicherung erfolgt, mit den geforderten Kriterien: malignitätstypische CT-Morphologie, malignomtypischer FDG-PET-Befund, Persistenz über mindestens einen Monat und Empfehlung des Tumorboards.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** boolean + Kriterien
- **Werte / Einheit:** ja | nein; Kriterien je ja/nein: CT-Kriterien, PET-Befund, Persistenz ≥ 1 Monat, Tumorboard-Empfehlung
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.3.1, Empf. 8.12 (geprüft 2026, Starker Konsens), S. 210 · Grad: EK · Evidenz: n/a · „Bei fehlender pathologischer Diagnosesicherung … soll eine Lungenstereotaxie durchgeführt werden, wenn … mindestens eine Persistenz im Verlauf von mindestens einem Monat besteht. Weiterhin soll eine entsprechende Empfehlung in einem Thorax-Onkologischen Tumorboard gestellt werden.“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** Der oBDS führt die höchste erreichte Diagnosesicherheit in der Diagnosemeldung (XSD 3.1.0 geprüft: Diagnose/Diagnosesicherung, u. a. klinisch, zytologisch, Histologie des Primärtumors); Feldnummer nicht geprüft. Die Kriterien der Empfehlung bildet er nicht ab. Überschneidung mit den Teilen Diagnostik und Register.

### 9 `pretherapeuticWeightLoss` – Gewichtsverlust vor Therapiebeginn

- **Definition:** Ungewollter Gewichtsverlust vor Beginn der Therapie als Prognosefaktor, der bei der Therapieentscheidung im Stadium III erfasst werden soll.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** decimal
- **Werte / Einheit:** Prozent des Ausgangsgewichts oder kg; Bezugszeitraum in der Quelle nicht genannt
- **Bezug zum Katalog:** ergänzt `weightChangePercent`
- **Fundstellen:**
  - Kap. 8.5.1, Empf. 8.34 (modifiziert 2026, Starker Konsens), S. 235 · Grad: EK · Evidenz: n/a · „Relevante Prognosefaktoren, wie z.B. Gewichtsverlust, ECOG, LDH, sollen besonders bei Patienten mit NSCLC im Stadium III erfasst und bei der Therapieentscheidung berücksichtigt werden.“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** weightChangePercent misst den Verlust gegenüber dem Therapiebeginn (Phase surveillance). Hier geht es um den Verlust vor Therapiebeginn. Entweder Zeitbezug des bestehenden Elements öffnen oder ein zweites Element anlegen.

### 10 `serumLdhPretherapeutic` – Serum-LDH vor Therapiebeginn

- **Definition:** Prätherapeutisch bestimmte Laktatdehydrogenase im Serum als Prognosefaktor für die Therapieentscheidung im Stadium III.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** Quantity
- **Werte / Einheit:** U/l; Grenzwert in der Quelle nicht genannt
- **Bezug zum Katalog:** ergänzt `laboratoryPanelSurveillance`
- **Fundstellen:**
  - Kap. 8.5.1, Empf. 8.34 (modifiziert 2026, Starker Konsens), S. 235 · Grad: EK · Evidenz: n/a · „Relevante Prognosefaktoren, wie z.B. Gewichtsverlust, ECOG, LDH, sollen besonders bei Patienten mit NSCLC im Stadium III erfasst und bei der Therapieentscheidung berücksichtigt werden.“
  - Kap. 8.5.1, Hintergrund Prognosefaktoren, S. 246 · Grad: ohne (Hintergrundtext) · Evidenz: n/a · „… die Befunde der prätherapeutisch bestimmten Serum-LDH als allgemeiner Hinweis auf Tumor-bulk und Tumorvolumen haben auch im Stadium III Relevanz bezüglich Gesamtüberleben (OS) …“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** laboratoryPanelSurveillance nennt LDH als Teil des Basislabors unter Systemtherapie im Stadium IV. Der Zeitpunkt vor Therapiebeginn im Stadium III fehlt. ECOG vor Therapie ist über ecogPerformanceStatus (zitiert Empf. 8.80) schon abgedeckt.

### 11 `geriatricAssessment` – Geriatrische Einschätzung vor multimodaler Therapie

- **Definition:** Durchführung und Ergebnis einer internistisch-geriatrischen Begleitevaluation mit kardiopulmonaler Risikoabschätzung bei älteren Patient:innen vor definitiver multimodaler Therapie.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept (Instrument) + Ergebnis
- **Werte / Einheit:** Instrument z. B. CGA (comprehensive geriatric assessment), VES-13; Ergebnis je Instrument. Altersgrenzen der Quelle: älter ab 70, sehr alt ab 80 Jahren (Kap. 6.7, ausgesetzt).
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.5.1, Empf. 8.33 (modifiziert 2026, Starker Konsens), S. 235 · Grad: A · Evidenz: 3 · „Das Lebensalter soll kein alleiniges Ausschlusskriterium für eine definitive multimodale Therapie beim NSCLC im Stadium IIIA/IIIB/IIIC sein. Dies erfordert eine besondere, auch internistisch/geriatrische Begleitevaluation mit kardiopulmonaler Risikoabschätzung.“
  - Kap. 8.5.1, Hintergrund Alter und multimodale Therapien, S. 246 · Grad: ohne (Hintergrundtext) · Evidenz: n/a · „Der VES-13 könnte als Screening-Instrument verwendet werden, um die Patienten zu finden, die kein CGA benötigen.“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** Starke Empfehlung, aber nur für Ältere und ohne festgelegtes Instrument; deshalb B. standardizedAssessmentScore (Hausarzt) ist ein allgemeiner Score-Behälter und könnte das Ergebnis aufnehmen; die Indikation „vor multimodaler Therapie“ fehlt dort.

### 12 `comorbidityIndexScore` – Komorbiditätsscore (z. B. Charlson)

- **Definition:** Zusammenfassender Score der Begleiterkrankungen als Hilfe für die Therapiewahl. Die Quelle nennt Scores nur im Hintergrundtext und empfiehlt keinen bestimmten.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** integer + code (Instrument)
- **Werte / Einheit:** Instrument: Charlson Comorbidity Index | Cumulative Illness Rating Score – Geriatric | Simplified Comorbidity Score; Wertebereich je Instrument
- **Bezug zum Katalog:** ergänzt `comorbidity`
- **Fundstellen:**
  - Kap. 8.1, Empf. 8.1 (geprüft 2026, Starker Konsens), S. 200 · Grad: EK · Evidenz: n/a · „Von größerer Relevanz ist das Spektrum der Komorbiditäten.“
  - Kap. 8.1, Hintergrundtext, S. 200 · Grad: ohne (Hintergrundtext) · Evidenz: n/a · „Zur Erfassung von Komorbidität/Aktivität im täglichen Leben wurden unterschiedliche Scores eingesetzt (Cumulative Illness Rating Score – Geriatric; Charlson Comorbidity Index; Simplified Comorbidity Score).“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** comorbidity (Diagnoseliste nach ICD-10-GM) zitiert Empf. 8.1 schon. Ein Score wäre eine Ergänzung ohne Dokumentationspflicht.

### 13 `mediastinalNodalDiseasePattern` – Muster des Lymphknotenbefalls (N1/N2: Anzahl, Größe, bulky, infiltrativ)

- **Definition:** Beschreibung des Lymphknotenbefalls als Eingangsgröße der Therapieentscheidung im Stadium II/III: Zahl und Größe befallener N1- und N2-Lymphknoten, eine oder mehrere N2-Stationen, „bulky“ (Kurzachse über 2,5 cm), infiltratives oder kapselüberschreitendes Wachstum.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept + Quantity
- **Werte / Einheit:** N2a (eine Station) | N2b (mehrere Stationen); bulky ja/nein (Schwelle laut Hintergrund: > 2,5 cm im kleineren Durchmesser); infiltrativ/extrakapsulär ja/nein; Anzahl und Größe (mm) der N1- und N2-Lymphknoten
- **Bezug zum Katalog:** ergänzt `tnmStage`
- **Fundstellen:**
  - Kap. 8.5.1, Empf. 8.30 (modifiziert 2026, Starker Konsens), S. 234 · Grad: EK · Evidenz: n/a · „… aufgrund von Risikokonstellationen (N0, Anzahl der N1 LK, Größe der N1 LK, Anzahl N2 LK, Größe der N2 LK, infiltrativer Befall der Lymphknoten mit Einwachsen in das umgebende Gewebe, N3-Befall, T3 bzw. T4-Befall …“
  - Kap. 8.5.1, Hintergrundtext, S. 237 · Grad: ohne (Hintergrundtext) · Evidenz: n/a · „Neben der Unterscheidung in N2a, N2b und N3 sind auch die Feststellung von bulky mediastinalen Lymphknoten mit einem Durchmesser von mehr als 2.5 cm im kleineren Durchmesser oder ein infiltratives Wachstum ins Mediastinum oder Hinweise auf extrakapsulären Lymphknotenbefall relevant …“
  - Kap. 8.5.1, Statement 8.27 (modifiziert 2026, Starker Konsens), S. 233 · Grad: ST · Evidenz: 2 · „Hierzu soll die aktuelle TNM – Klassifikation (Version 9 inkl. der neuen T- und N-Deskriptoren) die Grundlage darstellen.“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): TNM/Version erlaubt den Wert 9; TNM/N ist ein Muster ([0123X].*), N2a und N2b sind damit formal zulässig. Für bulky, infiltrativ und Zählgrößen gibt es kein Feld.
- **Hinweise:** N2a/N2b selbst gehört in tnmStage (dort TNM 9 schon genannt); deshalb „ergänzt“ statt „neu“. Neu wären bulky, infiltrativ und die Zählgrößen. Überschneidung mit dem Teil Diagnostik/Staging; dort führend.

### 14 `stageIIIAN2Subgroup` – Untergruppe des Stadiums IIIA(N2) nach Robinson (IIIA1–IIIA4)

- **Definition:** Einteilung des N2-Befalls im Stadium IIIA in die Untergruppen IIIA1 bis IIIA4 nach Robinson. Drei Qualitätsindikatoren der Leitlinie nutzen diese Untergruppen im Nenner.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** IIIA1 (zufälliger Nachweis im Resektat) | IIIA2 (intraoperativer Nachweis) | IIIA3 (präoperativer Nachweis) | IIIA4 (bulky, fixiert oder mehrere Stationen)
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 18, Tab. 45, QI 6, S. 506 · Grad: QI · Evidenz: n/a · „QI 6: Adjuvante Cisplatin-basierte Chemotherapie bei NSCLC Stadium II – IIIA1/A2 (geprüft 2022)“
  - Kap. 18, Tab. 45, QI 7, S. 506–507 · Grad: QI · Evidenz: n/a · „QI 7: Kombinierte Radiochemotherapie bei NSCLC Stadium IIIA4/IIIB/IIIC (modifiziert 2022)“
  - Kap. 18, Tab. 45, QI 12, S. 508 · Grad: QI · Evidenz: n/a · „QI 12: Multimodale Therapie bei NSCLC Stadium IIIA3 (neu 2022)“
  - Kap. 6.5 Stadieneinteilung, Tab. 23 (nach Robinson et al.), S. 155 · Grad: ohne (Tabelle) · Evidenz: n/a · „Tabelle 23: Klassifikation von Untergruppen des Stadiums IIIA(N2)“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): UICC_Stadium enthält die Werte IIIA1 und IIIA2, aber weder IIIA3 noch IIIA4; ob IIIA1/IIIA2 dort die Robinson-Untergruppen meinen, ist nicht bestätigt
- **Hinweise:** Widerspruch in der Quelle: Die Empfehlungen in Kap. 8.5 arbeiten seit Version 5 mit TNM 9 (N2a/N2b); die Änderungsübersicht (Kap. 19.3, Tab. 48, S. 521) zeigt, dass der Verweis auf Robinson beim Übergang von Empf. 8.39 (Version 4.0) zum Statement 8.27 gestrichen wurde. Die QI 6, 7 und 12 (Stand 2022) nutzen weiter IIIA1–IIIA4. Wer die QI berechnen will, braucht das Merkmal. Vor einer Aufnahme klären, ob die QI umgestellt werden.

### 15 `distantMetastasisSiteAndCount` – Fernmetastasen: Lokalisation und Anzahl

- **Definition:** Organlokalisation und Zahl der Fernmetastasen mit Datum der Sicherung. Grundlage der OMD-Prüfung und der Wahl lokaler Verfahren.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept + integer + date
- **Werte / Einheit:** Lokalisation z. B. Hirn, Knochen, Leber, Nebenniere, Lunge, Pleura; Anzahl je Organ und gesamt. Schwellen der Quelle: Evidenz überwiegend für höchstens 2 Metastasen; EORTC-Definition höchstens 5 Metastasen in 3 Organen.
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.6.14, Statement 8.152 (geprüft 2026, Konsens), S. 389 · Grad: EK · Evidenz: n/a · „Die Evidenz beruht mehrheitlich auf Patienten mit maximal zwei Fernmetastasen, was die Basis zur Indikationsstellung einer lokal ablativen Therapie in Kombination mit einer adäquaten Systemtherapie des oligometastasierten NSCLC bilden sollte.“
  - Kap. 8.6.14, Empf. 8.154 (geprüft 2026, Starker Konsens), S. 389 · Grad: EK · Evidenz: n/a · „Zur Bestätigung der Diagnose einer Oligometastasierung sollte eine Ganzkörper FDG-PET CT Untersuchung sowie eine kranielle MRT durchgeführt werden.“
  - Kap. 8.6.14, Hintergrund Definition (EORTC-Konsens), S. 393 · Grad: ohne (Hintergrundtext) · Evidenz: n/a · „Dabei werden maximal 5 Metastasen in 3 Organen als Oligometastasenerkrankung definiert …“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): Menge_FM/Fernmetastase/Lokalisation {PUL, OSS, HEP, BRA, LYM, MAR, PLE, PER, ADR, SKI, OTH, GEN} und Diagnosedatum; Feld 11.1 und 11.2. Eine Anzahl sieht der oBDS nicht vor.
- **Hinweise:** Im Katalog stehen Fernmetastasen nur als Verlaufsbefund oder Kategorie: recurrenceOrSecondPrimary (neue Fernmetastasen in der Nachsorge; dort schon auf oBDS 11 und 17.5 abgebildet), currentTumorStatus (oBDS 17.5), brainMriFinding (Hirnmetastasen in der Nachsorge) und tnmStage (M-Kategorie). Lokalisation und Anzahl bei Erstdiagnose fehlen. Die Lokalisation ist ein Meldefeld des Krebsregisters; die Einstufung dort gehört in den Teil Register. Überschneidung mit dem Teil Diagnostik/Staging.

### 16 `pdl1Expression` – PD-L1-Expression (TPS, IC-Score)

- **Definition:** Immunhistochemisch bestimmte PD-L1-Expression als Prozentsatz membranös positiver Tumorzellen (Tumour Proportion Score) und, im Stadium IV, als Prozentsatz positiver Immunzellen. Schwellenwerte steuern adjuvante, konsolidierende und palliative Immuntherapie.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** Quantity (Prozent)
- **Werte / Einheit:** 0–100 %; Entscheidungsschwellen der Quelle: ≥ 1 % (Durvalumab nach Radiochemotherapie; Cemiplimab-Kombination), ≥ 50 % (adjuvant Atezolizumab; Monotherapie Erstlinie), > 10 % Immunzellen (Atezolizumab)
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 6.6.10, Empf. 6.60 (geprüft 2026, Starker Konsens), S. 175 · Grad: EK · Evidenz: n/a · „Das Ergebnis ist als Prozentsatz membranös positiver Tumorzellen (Tumour Proportion Score, TPS) anzugeben.“
  - Kap. 6.6.10, Empf. 6.62 (geprüft 2026, Starker Konsens), S. 176 · Grad: EK · Evidenz: n/a · „Das Ergebnis ist als Prozentsatz membranös positiver Tumorzellen (Tumour Proportion Score, TPS) und als Prozentsatz positiver Immunzellen (Immun Cell Score, IC-Score) anzugeben.“
  - Kap. 8.5.4, Empf. 8.68 (geprüft 2026, Starker Konsens), S. 274 · Grad: A · Evidenz: 2 · „… soll bei PD-L1 Expression von ≥1% auf Tumorzellen eine Konsolidierung mit dem PD-L1 Antikörper Durvalumab über 1 Jahr angeboten werden.“
  - Kap. 8.5.2, Empf. 8.49 (modifiziert 2026, Starker Konsens), S. 254 · Grad: A · Evidenz: ⊕⊕⊕⊕ bis ⊕⊕⊕⊝ · „Patienten mit NSCLC im Stadium II/III mit einer PD-L1 Expression ≥ 50 % (ohne EGFR- oder ALK-Alteration) soll, nach primärer R0-Resektion und durchgeführter adjuvanter Chemotherapie, eine adjuvante Therapie mit Atezolizumab über 1 Jahr angeboten werden.“
  - Kap. 18, Tab. 45, QI 13 (Nenner), S. 509 · Grad: QI (EG A, LoE 1b, Konsens) · Evidenz: n/a · „Alle Patienten nach definitiver Radiochemotherapie ohne Progress und mit PD-L1-Expression von ≥ 1% auf Tumorzellen“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** Fehlt im Katalog ganz. Führend ist der Teil Pathologie/Molekular (Kap. 6.6.10); hier aufgeführt, weil mehrere Therapieempfehlungen (z. B. 8.49, 8.68, 8.82, 8.99) und QI 13 ohne den Wert nicht anwendbar sind. Empf. 6.60 gilt für Stadium IB–III und verlangt nur den TPS; Empf. 6.62 gilt für therapienaive Patient:innen im Stadium IV und verlangt TPS und IC-Score.

### 17 `therapyRelevantMolecularAlteration` – Therapierelevante molekulare Alteration (Ersttestung)

- **Definition:** Ergebnis der molekularpathologischen Ersttestung je Zielstruktur (z. B. EGFR Exon 19/21, ALK, ROS1, BRAF V600, NTRK, RET, MET Exon 14, KRAS G12C, HER2, EGFR Exon 20) als Eingangsgröße der Therapiewahl in frühen und fortgeschrittenen Stadien.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** ja
- **Datentyp:** CodeableConcept (Gen + Alteration) + code (Ergebnis)
- **Werte / Einheit:** je Zielstruktur: nachgewiesen | nicht nachgewiesen (Wildtyp) | nicht untersucht; Methode (NGS, FISH, IHC); Material (Gewebe, Liquid Biopsy)
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.6.13, Empf. 8.151 (modifiziert 2026, Starker Konsens), S. 387 · Grad: EK · Evidenz: n/a · „… sollte angestrebt werden dass jeder Patient mit NSCLC Stadium IV vor der Erstlinientherapieentscheidung eine umfassende NGS-basierte Molekulardiagnostik erhält.“
  - Kap. 18, Tab. 45, QI 1 (Referenz-Empf. 6.61), S. 504 · Grad: QI (Referenz-Empf.: EK, starker Konsens) · Evidenz: n/a · „QI 1: Molekularpathologische Untersuchung bei Patienten NSCLC Stadium IV (modifiziert 2022)“
  - Kap. 18, Tab. 45, QI 10, S. 508 · Grad: QI (EK, Konsens) · Evidenz: n/a · „QI 10: Molekularpathologische Untersuchung bei Patienten NSCLC Stadium IB-IIIA und kurativer Tumorresektion (neu 2022)“
  - Kap. 8.5.2, Empf. 8.46 (modifiziert 2026, Starker Konsens), S. 253 · Grad: A · Evidenz: ⊕⊕⊕⊕ bis ⊕⊕⊕⊝ · „Patienten mit NSCLC im Stadium II/III und einer aktivierenden EGFR-Mutation (nur Exon 19 Deletion, Exon 21 L858R) soll nach primärer R0-Resektion und adjuvanter Chemotherapie eine adjuvante Therapie mit Osimertinib über 3 Jahre angeboten werden.“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): Menge_Genetik/Genetische_Variante (Datum, Bezeichnung, Auspraegung {M, W, P, N, U}); Feld 23.1 und 23.2
- **Hinweise:** Der Katalog kennt nur die Resistenztestung (molecularRetestingCtdna, molecularResistanceFinding). Die Ersttestung fehlt. Führend ist der Teil Pathologie/Molekular (Empf. 6.58–6.64). Somatische Tumoralteration, keine Keimbahndiagnostik. Sensibel: genetische Tumordaten (so auch in Teil 01 dieser Extraktion eingestuft).

### 18 `pathologicalRegressionGrade` – Regressionsgrad nach neoadjuvanter Therapie (Junker)

- **Definition:** Am Resektat mikroskopisch bestimmtes Ausmaß der therapieinduzierten Tumorregression nach Radio- und/oder Chemotherapie, angegeben als Regressionsgrad nach Junker.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** RG I | RG IIa (mindestens 10 % vitaler Resttumor) | RG IIb (weniger als 10 %; entspricht major pathologic response) | RG III (komplette Regression; entspricht pCR)
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 6.6.9 Regressionsgrading, Empf. 6.57 (geprüft 2026, Starker Konsens), S. 173 · Grad: EK · Evidenz: n/a · „Nach vorausgegangener Radio- und/oder Chemotherapie sollte im Resektat das Ausmaß der therapieinduzierten Tumorregression mikroskopisch ermittelt und entsprechend dem Regressionsgrading nach Junker angegeben werden.“
  - Kap. 6.6.9, Hintergrundtext, S. 173 · Grad: ohne (Hintergrundtext) · Evidenz: n/a · „Auch diese Parameter ergeben sich aus dem hier empfohlenen Regressiongrading (RG IIb bzw. RG III, s. u.).“
  - Kap. 19.2 Template Pathologiebefund-Resektionspräparat, Tab. 47 (Stand 03/2025), Zeile Regressionsgrading, S. 516 · Grad: ohne (Anlage) · Evidenz: n/a · „Angabe: RG I-III …“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): TNM/y_Symbol kennzeichnet die Klassifikation nach Vorbehandlung; ein eigenes Feld für den Regressionsgrad gibt es nicht
- **Hinweise:** Einziger pathologischer Maßstab für das Ansprechen unter kurativer Therapie in der Quelle. Die Wertedefinitionen stehen auf S. 174. Die Befund-Vorlage (Anlage 19.2) führt das Regressionsgrading als Inhalt des Pathologieberichts, deshalb A; die Empfehlung 6.57 selbst lautet „sollte“. Führend ist der Teil Pathologie.

### 19 `histologicTransformation` – Histologische Transformation unter zielgerichteter Therapie (SCLC-Transformation)

- **Definition:** Nachweis einer Umwandlung des Tumors in ein kleinzelliges Karzinom in der Rebiopsie unter EGFR-gerichteter Therapie.
- **Abschnitt:** pathologie-molekular · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** keine Transformation | SCLC-Transformation | andere
- **Bezug zum Katalog:** vorhanden `tumorHistology`
- **Fundstellen:**
  - Kap. 8.6.4.2, Empf. 8.122 (geprüft 2026, Starker Konsens), S. 356 · Grad: EK · Evidenz: n/a · „Im Falle einer SCLC-Transformation sollte eine Therapie mit Platin-Etoposid erwogen werden.“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** Im Katalog schon vorgesehen: tumorHistology (Hausarzt-Sicht) verlangt im Erfassungshinweis, bei einer Rebiopsie (z. B. bei TKI-Resistenz) den neuen histologischen Befund zu ergänzen, weil eine Transformation (z. B. zu SCLC) möglich ist. molecularResistanceFinding nennt Empf. 8.122 in einem offenen Punkt und ordnet die Transformation als histologischen Befund ein. Ein eigenes Element ist nicht nötig. Zu entscheiden bleibt nur, ob Empf. 8.122 bei tumorHistology als Quelle ergänzt wird.

### 20 `lungResectionDate` – Datum der Lungenresektion

- **Definition:** Tag der operativen Tumorresektion. Bezugspunkt für die Frist der adjuvanten Chemotherapie und für die perioperative Sterblichkeit.
- **Abschnitt:** operation · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** dateTime
- **Werte / Einheit:** Datum; abgeleitete Frist der Quelle: Beginn der adjuvanten Chemotherapie innerhalb von 60 Tagen nach Resektion
- **Bezug zum Katalog:** ergänzt `cancerTreatmentHistory`
- **Fundstellen:**
  - Kap. 8.5.2, Empf. 8.42 (modifiziert 2026, Starker Konsens), S. 251 · Grad: A · Evidenz: 1 · „Die Chemotherapie soll nach Abschluss der Wundheilung innerhalb von 60 Tagen nach Resektion erfolgen.“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): OP/Datum; Feld 13.2
- **Hinweise:** cancerTreatmentHistory (Hausarzt-Sicht) nennt die Operation „inkl. Schema, Zeitraum“ und ist schon auf oBDS 13.2 abgebildet. Sein Datentyp (CodeableConcept) kann das Datum aber nicht tragen; das Element führt dazu selbst einen offenen Punkt. Deshalb „ergänzt“ statt „neu“. curativeTreatmentModality (Nachsorge) kennt die Operation nur als Modalität. BPMN: Modell treatment (nur Modell-Ebene).

### 21 `lungResectionType` – Art der Lungenresektion

- **Definition:** Durchgeführtes Resektionsverfahren: atypische Keilresektion, anatomische Segmentresektion, Lobektomie, Bilobektomie, Manschettenresektion, Pneumonektomie, erweiterte Resektion (z. B. Brustwand).
- **Abschnitt:** operation · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept (OPS)
- **Werte / Einheit:** OPS 5-32x; die Quelle nennt für QI 10 den Bereich OPS 5-323 bis 5-328 als anatomische Lungenresektion
- **Bezug zum Katalog:** ergänzt `cancerTreatmentHistory`
- **Fundstellen:**
  - Kap. 8.3.2, Empf. 8.14 (modifiziert 2026, Starker Konsens), S. 215 · Grad: A · Evidenz: 3 · „Beim NSCLC im Stadium I soll bei ausreichender kardiopulmonaler Funktion die radikale Resektion als Lobektomie durchgeführt werden.“
  - Kap. 8.3.1, Empf. 8.9 (geprüft 2026, Starker Konsens), S. 209 · Grad: EK · Evidenz: n/a · „Um eine Pneumonektomie zu vermeiden, sollte bei zentralen Tumoren, falls die technische Operabilität dafür vorliegt, eine parenchymsparende Manschettenresektion durchgeführt werden.“
  - Kap. 8.5.2, Empf. 8.37 (neu 2026), S. 248 · Grad: A · Evidenz: 3 · „… soll als chirurgisches Verfahren eine anatomische Segmentresektion angestrebt werden.“
  - Kap. 8.5.2, Empf. 8.40 (neu 2026, Starker Konsens), S. 250 · Grad: EK · Evidenz: n/a · „Bei tieferer Brustwandinfiltration soll eine Vollwandresektion durchgeführt werden.“
  - Kap. 18, Tab. 45, QI 10 (Nenner), S. 508 · Grad: QI (EK, Konsens) · Evidenz: n/a · „… anatomische Lungenresektion [OPS-Code 5-323 – 5-328] und R0-Resektion …“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): OP/Menge_OPS/OPS (Code, Version); Feld 13.3 und 13.4; OP/Intention {K, P, D, R, S, X}; Feld 13.1
- **Hinweise:** cancerTreatmentHistory führt Lobektomie und Lungenresektion als SNOMED-Werte und ist auf oBDS 13.3/13.4 (OPS) abgebildet; curativeTreatmentModality (Nachsorge) führt drei OPS-Gruppen (5-323, 5-324, 5-327) als grobe Modalität. Deshalb „ergänzt“ statt „neu“. Hier ist das Primärdatum der Operation gemeint, mit voller OPS-Tiefe. Weitere Fundstellen: Empf. 8.8 (A/0, S. 209), 8.35 (EK, S. 246), 8.39 (EK, S. 250).

### 22 `surgicalApproach` – Operativer Zugang (offen, VATS, RATS)

- **Definition:** Zugangsweg der Lungenresektion: offene Thorakotomie, videoassistiert thorakoskopisch (VATS) oder roboterassistiert (RATS).
- **Abschnitt:** operation · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** offen | VATS | RATS. Zusatzvorschlag ohne Beleg in der Quelle: Konversion zu offen.
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.3.2, Empf. 8.15 (modifiziert 2026, Starker Konsens), S. 215 · Grad: B · Evidenz: 2 · „Deswegen sollte die minimal-invasive Lobektomie der konventionellen offenen Lobektomie beim NSCLC im Stadium I vorgezogen werden.“
  - Kap. 8.5.2, Empf. 8.36 (neu 2026, Starker Konsens), S. 247 · Grad: B · Evidenz: 2 · „Deswegen sollte die minimalinvasive Lobektomie der konventionellen offenen Lobektomie beim NSCLC im Stadium II/III vorgezogen werden.“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** Ob der OPS den Zugang für alle Lungenresektionen ausweist, wurde hier nicht geprüft.

### 23 `lymphNodeDissectionExtent` – Ausmaß der Lymphknotendissektion

- **Definition:** Art der intraoperativen Lymphknotenentfernung (systematische Dissektion nach ESTS-Kriterien, Sampling, keine) mit Zahl der entfernten hilären/interlobären und mediastinalen Lymphknoten und der erfassten N2-Stationen.
- **Abschnitt:** operation · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code + integer
- **Werte / Einheit:** systematische Dissektion | Sampling | keine; Zählgrößen: N1-Lymphknoten (Ziel ≥ 3), mediastinale Lymphknoten (Ziel ≥ 3 aus 3 N2-Stationen, immer Station 7), untersuchte und befallene Lymphknoten
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.5.2, Empf. 8.38 (neu 2026, Starker Konsens), S. 249 · Grad: A · Evidenz: 2 · „Bei Patienten, die einer kurativen Resektion zugeführt werden, soll eine systematische Lymphknotendissektion nach ESTS-Kriterien erfolgen, um ein genaues Staging zu ermöglichen und um möglicherweise die Prognose zu verbessern.“
  - Kap. 8.5.2, Hintergrundtext zu Empf. 8.38, S. 249 · Grad: ohne (Hintergrundtext) · Evidenz: n/a · „… eine systematische Lymphadenektomie die mindestens die Entfernung von 3 hilären und interlobären LK (N1) sowie 3 mediastinalen LK aus 3 verschiedenen N2-Stationen (darunter immer die Station7 - subkarinal) erfordert …“
  - Kap. 8.3.2, Empf. 8.16 (geprüft 2026, Starker Konsens), S. 216 · Grad: A · Evidenz: 2 · „Bei Patienten, die einer kurativen Resektion zugeführt werden, soll eine systematische Lymphknotendissektion erfolgen …“
  - Kap. 19.2 Template Pathologiebefund-Resektionspräparat, Tab. 47 (Stand 03/2025), Zeile Lymphknoten, S. 516 · Grad: ohne (Anlage) · Evidenz: n/a · „Angabe (getrennt nach intrapulmonal, hilär und mediastinal; Bezeichnung mediastinaler LK-Stationen nach klinischen Angaben): …“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): Histologie/LK_untersucht und Histologie/LK_befallen (Anzahl); eine Angabe zur Art der Dissektion oder zu Stationen gibt es nicht
- **Hinweise:** Die IASLC-Definition der R0-Resektion (S. 237) setzt die Zahl der dissezierten Stationen voraus; ohne dieses Merkmal lässt sich der R-Status nach IASLC nicht bestimmen.

### 24 `residualTumorStatus` – Residualtumor-Status (R-Klassifikation)

- **Definition:** R-Klassifikation nach Resektion: lokal und im Bereich der Lymphknoten, zusammenfassend als R0, R1, R2 oder RX; nach IASLC zusätzlich unsichere Resektion R(un).
- **Abschnitt:** operation · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** R0 (kein Residualtumor) | R1 (mikroskopisch) | R1(is) (Carcinoma in situ am Resektionsrand; so die Befund-Vorlage, S. 516) | R2 (makroskopisch) | RX (nicht beurteilbar) | R(un) nach IASLC; getrennt: lokal und Lymphknoten
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.5.2, Empf. 8.41 (modifiziert 2026, Starker Konsens), S. 251 · Grad: A · Evidenz: 3 · „Bei allen NSCLC-Patienten mit Resektion im Stadium II/III soll das Thorax-Onkologische Tumorboard den detaillierten R-Status im Bereich der Lymphknoten und lokal (IASLC-Klassifikation) betrachten …“
  - Kap. 6.6.7 Resektionsränder – R-Klassifikation, Hintergrund zu Empf. 6.54 (EK), S. 171 · Grad: ohne (Hintergrundtext) · Evidenz: n/a · „Anhand der gewonnenen Resultate ist zusammenfassend die R-Klassifikation anzugeben …“
  - Kap. 8.5.1, Hintergrund Definition der Resektabilität, S. 237 · Grad: ohne (Hintergrundtext) · Evidenz: n/a · „Eine R0 Resektion liegt nur dann vor, wenn der Primärtumor in sano mit mikroskopisch freien Absetzungsrändern reseziert wurde, mindestens drei mediastinale und mindestens eine hiläre Lymphknotenstation disseziert wurde …“
  - Kap. 19.2 Template Pathologiebefund-Resektionspräparat, Tab. 47 (Stand 03/2025), Zeile R-Klassifikation, S. 516 · Grad: ohne (Anlage) · Evidenz: n/a · „Angabe (ggf. mit Zusatz: z.B. R0 (lokal) oder R0 (lokoregionär): …“
  - Kap. 8.3.2, Empf. 8.13 (modifiziert 2026, Starker Konsens), S. 215 · Grad: A · Evidenz: 2 · „… eine radikale Resektion angeboten werden, deren Ziel die R0-Tumorentfernung ist.“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): Residualstatus/Lokale_Beurteilung_Residualstatus und Gesamtbeurteilung_Residualstatus {R0, R1, R2, R1(is), R1(cy+), RX, U}; Feld 10.1 und 10.2. R(un) ist dort kein Wert.
- **Hinweise:** Fehlt im Katalog. Eingangsgröße für adjuvante Therapie (Empf. 8.20, 8.42, 8.46–8.52), für die Nachbesprechung nach R1 (Empf. 8.18) und für QI 6 und QI 10. Überschneidung mit dem Teil Pathologie; laut Quelle braucht R2 die Angabe des Operateurs. Kriterien für R(un) nennt der Hintergrundtext auf S. 263.

### 25 `resectionMarginDistance` – Resektionsabstand am Lungenparenchym

- **Definition:** Kleinster Abstand zwischen Tumor und Resektionsrand am Lungenparenchym, vor allem bei Segmentresektion; die Quelle fordert einen Abstand größer als der Tumordurchmesser.
- **Abschnitt:** operation · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** Quantity
- **Werte / Einheit:** mm; Vergleichsgröße: Tumordurchmesser in mm
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.3.2, Empf. 8.14 (modifiziert 2026, Starker Konsens), S. 215 · Grad: A · Evidenz: 3 · „… ist eine anatomische Segmentresektion der Lobektomie hinsichtlich Kuration ebenbürtig, sofern am Lungenparenchym ein Resektionsabstand erzielt werden kann, der größer ist als der Tumordurchmesser.“
  - Kap. 19.2 Template Pathologiebefund-Resektionspräparat, Tab. 47 (Stand 03/2025), Makroskopie, S. 515 · Grad: ohne (Anlage) · Evidenz: n/a · „Angabe Abstand zu Resektionsrändern in mm …“
  - Kap. 19.1, Einleitung zu den Befund-Vorlagen (Tab. 46 und 47), S. 514 · Grad: ohne (Anlage) · Evidenz: n/a · „Die nachfolgenden Tabellen fassen zusammen, welche Angaben in einem Pathologiebericht enthalten sein sollen.“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** Die Befund-Vorlage der Leitlinie (Anlage 19.2) führt den Abstand in mm als Inhalt des Pathologieberichts; deshalb A. Überschneidung mit dem Teil Pathologie; dort führend.

### 26 `postoperativeComplication` – Postoperative Komplikation (30 Tage) und perioperative Sterblichkeit

- **Definition:** Unerwünschte Folgen der Operation innerhalb von 30 Tagen (Art, Schwere) und Tod innerhalb von 30 Tagen nach der Operation (perioperative Letalität).
- **Abschnitt:** operation · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Art der Komplikation; Schwere: geringfügig | schwerwiegend (so die Quelle); Sterblichkeit abgeleitet aus Operations- und Sterbedatum. Die Quelle berichtet daneben eine 90-Tage-Letalität (Hintergrund, S. 246), definiert sie aber nicht.
- **Bezug zum Katalog:** ergänzt `postTherapyComplication`
- **Fundstellen:**
  - Kap. 8.3.2, Hintergrundtext, S. 217 · Grad: ohne (Hintergrundtext) · Evidenz: n/a · „Die Standarddefinition der Operationsletalität bezieht sich auf Todesfälle innerhalb von 30 Tagen postoperativ. Sie wird auch als perioperative Letalität bezeichnet. Die Operationsmorbidität definiert unerwünschte Folgen der Operation innerhalb von 30 Tagen postoperativ.“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): OP/Komplikationen (Komplikation_nein_oder_unbekannt oder Menge_Komplikation mit Kürzel bzw. ICD); Feld 13.5
- **Hinweise:** postTherapyComplication (Nachsorge) erfasst Komplikationen nach lokal-ablativer Therapie und ist schon auf oBDS 13.5 abgebildet. Es fehlen der Zeitbezug „30 Tage“ und die perioperative Sterblichkeit. Die Quelle nennt kein Graduierungssystem (Clavien-Dindo kommt nicht vor). Empf. 16.4 (EK, S. 497) verlangt, Komplikationen nach Operation zu erfassen; postTherapyComplication zitiert sie schon.

### 27 `preoperativeLungFunction` – Lungenfunktion vor Resektion (FEV1, TLCO, postoperativ vorhergesagt)

- **Definition:** Präoperativ gemessene Einsekundenkapazität und Diffusionskapazität sowie die für die Zeit nach der Resektion berechneten Werte, als Grundlage der funktionellen Operabilität.
- **Abschnitt:** operation · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** Quantity
- **Werte / Einheit:** FEV1 in l und % Soll; TLCO in % Soll; ppoFEV1 in l bzw. % Soll. Schwellen der Quelle (ausgesetztes Kapitel): FEV1 > 1,5 l (Lobektomie) bzw. > 2,0 l (Pneumonektomie) und TLCO > 60 % Soll
- **Bezug zum Katalog:** ergänzt `fev1PercentPredicted`
- **Fundstellen:**
  - Kap. 6.7.2, Empf. 6.69 (ausgesetzt 2026, Konsens), S. 181 · Grad: B · Evidenz: nicht angegeben · „Bei einer geplanten Lobektomie sollte bei einem postbronchodilatatorischen FEV1 >1,5 l und einer Diffusionskapazität (TLCO) >60 % des Sollwertes …“
  - Kap. 8.5.1, Empf. 8.31 (neu 2026, Starker Konsens), S. 234 · Grad: EK · Evidenz: n/a · „… sowie erneut die funktionelle Operabilität überprüft werden.“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** fev1PercentPredicted und dlcoPercentPredicted gibt es nur für die Nachsorge. Kap. 6.7 ist laut Quelle veraltet und wegen Überarbeitung ausgesetzt; Schwellenwerte deshalb nicht übernehmen. Überschneidung mit dem Teil Diagnostik. BPMN: Laut Inventar (04-bpmn-bezug.md) führt der Branch refinement/update-treatment-planning des Pfad-Repos Datenobjekte „Präop. FEV1, Präop. TLCO“ (nicht auf main).

### 28 `spiroergometryPeakOxygenUptake` – Maximale Sauerstoffaufnahme in der Spiroergometrie (VO2max)

- **Definition:** In der Spiroergometrie gemessene maximale Sauerstoffaufnahme zur Abschätzung des Operationsrisikos vor Lungenresektion.
- **Abschnitt:** operation · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** Quantity
- **Werte / Einheit:** ml/kg/min; Risikobereiche im ausgesetzten Kapitel 6.7.4 (z. B. unter 15 ml/kg/min hohes Risiko)
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 6.7.4, Empf. 6.71 (ausgesetzt 2026, Konsens), S. 184 · Grad: B · Evidenz: nicht angegeben · „Zur Beurteilung des Operationsrisikos im Zusammenhang mit einer Lungenresektion sollte die Spiroergometrie als standardisierter Belastungstest eingesetzt werden.“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** Empfehlung ausgesetzt; erst nach der Überarbeitung von Kap. 6.7 entscheiden. Überschneidung mit dem Teil Diagnostik. BPMN: Laut Inventar (04-bpmn-bezug.md) führt der Branch refinement/update-treatment-planning des Pfad-Repos ein Datenobjekt „VO2max“ (nicht auf main).

### 29 `radiotherapyPeriod` – Strahlentherapie: Beginn, Ende, Unterbrechung

- **Definition:** Erster und letzter Bestrahlungstag je Bestrahlungsserie und Angabe ungeplanter Unterbrechungen. Die Quelle verlangt, eine Verlängerung der Behandlungszeit durch Unterbrechungen zu vermeiden.
- **Abschnitt:** strahlentherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** Period + boolean (Unterbrechung)
- **Werte / Einheit:** Beginn- und Enddatum; Unterbrechung ja/nein, Dauer in Tagen
- **Bezug zum Katalog:** ergänzt `cancerTreatmentHistory`
- **Fundstellen:**
  - Kap. 8.5.4, Empf. 8.67 (geprüft 2026, Starker Konsens), S. 273 · Grad: A · Evidenz: 4 · „Eine Prolongierung der Strahlentherapie durch Unterbrechungen soll vermieden werden.“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): ST/Menge_Bestrahlung/Bestrahlung/Beginn und Ende; Feld 14.5 und 14.6; ST/Ende_Grund mit dem Wert F = „Zieldosis erreicht mit Unterbrechung > 3 Kalendertage“; Feld 14.13
- **Hinweise:** cancerTreatmentHistory (Hausarzt-Sicht) nennt die Strahlentherapie „inkl. Schema, Zeitraum“ und ist schon auf oBDS 14.5/14.6 abgebildet; sein Datentyp kann Beginn und Ende aber nicht tragen (offener Punkt dort). Deshalb „ergänzt“ statt „neu“. Sonst ist die Strahlentherapie nur als Modalität (curativeTreatmentModality) und als Schädelbestrahlung beim SCLC (prophylacticCranialIrradiationStatus) vertreten. Die Unterbrechung fehlt ganz. BPMN: Modell treatment (nur Modell-Ebene).

### 30 `radiotherapyTechnique` – Bestrahlungstechnik

- **Definition:** Art der Bestrahlung: stereotaktisch (SBRT), konventionell fraktioniert, intensitätsmoduliert (IMRT/VMAT), hyperfraktioniert-akzeleriert; dazu atemgetriggerte Planung (4D-CT).
- **Abschnitt:** strahlentherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** SBRT | konventionell fraktioniert (3D-konformal) | IMRT/VMAT | hyperfraktioniert-akzeleriert; 4D-Planung ja/nein. Brachytherapie nennt Kap. 8 nicht (nur Kap. 10.4, endobronchial); der oBDS führt die Kontaktbestrahlung als eigene Applikationsart.
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.3.1, Empf. 8.10 (modifiziert 2026, Starker Konsens), S. 209 · Grad: A · Evidenz: 2 · „Bei allgemein oder funktionell inoperablen Patienten mit einem NSCLC Stadium I soll eine stereotaktische Strahlentherapie angeboten werden.“
  - Kap. 18, Tab. 45, QI 11 (Referenz-Empf. 8.10), S. 508 · Grad: QI (EG A, LoE 1b, Starker Konsens) · Evidenz: n/a · „QI 11: Stereotaktische Strahlentherapie bei allgemein oder funktionell inoperablen Patienten NSCLC I/IIA (neu 2022)“
  - Kap. 8.5.4, Empf. 8.72 (neu 2026, Starker Konsens), S. 275 · Grad: A · Evidenz: 1 · „Bei allgemein oder funktionell inoperablen Patienten mit einem NSCLC Stadium IIA (N0) soll eine stereotaktische Strahlentherapie angeboten werden.“
  - Kap. 8.5.4, Hintergrund Strahlentherapie, S. 278 · Grad: ohne (Hintergrundtext) · Evidenz: n/a · „Zur Herz- und Lungenschonung kann der Hochdosisbereich mittels Intensitätsmodulierter Strahlentherapie (IMRT) mit statischen Feldern oder der volumenmodulierten-Rotations-IMRT (VMAT) eng an das Zielvolumen angepasst werden …“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): ST/…/Applikationsart mit Perkutan/Stereotaktisch {ST} und Perkutan/Atemgetriggert {4D}, Kontakt {interstitiell, endokavitär}, Strahlenart; Feld 14.7 und 14.8. IMRT/VMAT ist dort kein eigener Wert.
- **Hinweise:** QI 11 zählt Patient:innen mit stereotaktischer Strahlentherapie; ohne das Merkmal nicht berechenbar. Auffällig: QI 11 nennt LoE 1b, die Empfehlung 8.10 selbst LoE 2.

### 31 `radiotherapyTotalDose` – Strahlentherapie: Gesamtdosis

- **Definition:** Applizierte Gesamtdosis je Zielgebiet in Gray.
- **Abschnitt:** strahlentherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** Quantity
- **Werte / Einheit:** Gy; Zielbereiche der Quelle: 60–70 Gy (definitive Radiochemotherapie, konventionell fraktioniert), 50–54 Gy in 5–6 Wochen (postoperative Mediastinalbestrahlung)
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.5.4, Empf. 8.66 (geprüft 2026, Starker Konsens), S. 273 · Grad: A · Evidenz: 2 · „Die Dosierung der Strahlentherapie soll biologisch einer Gesamtdosis zwischen 60 und 70 Gy bei konventioneller Fraktionierung (1,8-2 Gy/die) entsprechen.“
  - Kap. 8.5.3, Empf. 8.62 (modifiziert 2026, Starker Konsens), S. 267 · Grad: B · Evidenz: 2 · „Die Dosis sollte 50-54 Gy in 5-6 Wochen betragen.“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): ST/…/Perkutan/Gesamtdosis (Dosis, Einheit Gy); Feld 14.9 und 14.11

### 32 `radiotherapyFractionation` – Strahlentherapie: Einzeldosis und Zahl der Fraktionen

- **Definition:** Einzeldosis je Fraktion in Gray und Zahl der Fraktionen einer Bestrahlungsserie.
- **Abschnitt:** strahlentherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** Quantity + integer
- **Werte / Einheit:** Gy je Fraktion; Anzahl Fraktionen. Vorgaben der Quelle: 1,8–2 Gy täglich (konventionell); mindestens 4 Fraktionen bei zentraler SBRT; verkürzte Schemata bei palliativer Bestrahlung (Beispiele im Hintergrund: 1 × 10 Gy bis 13–15 × 3 Gy)
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.3.1, Empf. 8.11 (geprüft 2026, Starker Konsens), S. 210 · Grad: EK · Evidenz: n/a · „Für zentrale Tumoren sollen angepasste Dosisregime mit mindestens 4 Fraktionen und einer BED10 von 100-135 Gy angewendet werden.“
  - Kap. 8.5.4, Empf. 8.66 (geprüft 2026, Starker Konsens), S. 273 · Grad: A · Evidenz: 2 · „… bei konventioneller Fraktionierung (1,8-2 Gy/die) …“
  - Kap. 8.5.4, Empf. 8.74 (modifiziert 2026, Starker Konsens), S. 275 · Grad: B · Evidenz: 2 · „Verkürzte Fraktionierungsschemata sollten in Abhängigkeit vom Zustand und Wunsch des Patienten eingesetzt werden.“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): ST/…/Perkutan/Einzeldosis (Dosis, Einheit Gy); Feld 14.10. Die Zahl der Fraktionen ist kein Feld.

### 33 `biologicallyEffectiveDose` – Biologisch effektive Dosis (BED10) bei Stereotaxie

- **Definition:** Aus Einzeldosis und Fraktionszahl berechnete biologisch effektive Dosis (α/β = 10 Gy) als Zielgröße der Lungenstereotaxie.
- **Abschnitt:** strahlentherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** Quantity (berechnet)
- **Werte / Einheit:** Gy; Zielbereich der Quelle für zentrale Tumoren: BED10 100–135 Gy
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.3.1, Empf. 8.11 (geprüft 2026, Starker Konsens), S. 210 · Grad: EK · Evidenz: n/a · „Für zentrale Tumoren sollen angepasste Dosisregime mit mindestens 4 Fraktionen und einer BED10 von 100-135 Gy angewendet werden.“
  - Kap. 8.3.1, Hintergrund Stereotaktische Radiotherapie im Stadium I, S. 212 · Grad: ohne (Hintergrundtext) · Evidenz: n/a · „Bedeutsam ist der BED10 – Wert als Maß für die biologisch effektive Dosis und zur Definition eines therapeutischen Zielbereichs.“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** Abgeleitete Größe; lässt sich aus radiotherapyFractionation berechnen. Aufnahme nur sinnvoll, wenn der verschriebene Wert selbst dokumentiert werden soll.

### 34 `radiotherapyTargetVolume` – Strahlentherapie: Zielgebiet

- **Definition:** Bestrahltes Zielgebiet mit Seite, z. B. Primärtumor und befallene Lymphknoten (involved field), Mediastinum postoperativ, Metastasen in Hirn, Knochen oder Nebenniere.
- **Abschnitt:** strahlentherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Zielgebiet laut Schlüssel; Seite links/rechts/beidseits/Mittellinie
- **Bezug zum Katalog:** ergänzt `cancerTreatmentHistory`
- **Fundstellen:**
  - Kap. 8.5.4, Empf. 8.65 (modifiziert 2026, Starker Konsens), S. 273 · Grad: B · Evidenz: 3 · „Die Strahlentherapie sollte nach dem involved field Prinzip auf der Basis eines aktuellen prätherapeutischen, im Rahmen der Bestrahlungsplanung, durchgeführten-PET-CT und des feingeweblichen Stagings erfolgen.“
  - Kap. 8.5.2, Empf. 8.51 (modifiziert 2026, Starker Konsens), S. 255 · Grad: B · Evidenz: 1 · „… sollte zusätzlich zur adjuvanten Chemotherapie die Indikation zur postoperativen Mediastinalbestrahlung individuell geprüft aber nicht routinemäßig gestellt werden.“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): ST/…/Zielgebiet (CodeVersion2021 bzw. CodeVersion2014) und Seite_Zielgebiet {L, R, B, M, U, T}; Feld 14.3 und 14.4
- **Hinweise:** cancerTreatmentHistory ist schon auf oBDS 14.3 (Zielgebiet) abgebildet, führt das Zielgebiet aber nicht als Wert; deshalb „ergänzt“ statt „neu“. prophylacticCranialIrradiationStatus nutzt schon das oBDS-Zielgebiet 1.1 (Ganzhirn). Die Bedeutung der einzelnen Zielgebiets-Codes wurde hier nicht geprüft.

### 35 `radiochemotherapySequence` – Radiochemotherapie: simultan oder sequenziell

- **Definition:** Zeitliche Zuordnung von Chemotherapie und Bestrahlung bei definitiver Radiochemotherapie: simultan, sequenziell oder alleinige Strahlentherapie; bei sequenziellem Vorgehen mit medizinischem Grund.
- **Abschnitt:** strahlentherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** simultan | sequenziell | alleinige Strahlentherapie; Grund für sequenziell (medizinische Kontraindikation)
- **Bezug zum Katalog:** ergänzt `curativeTreatmentModality`
- **Fundstellen:**
  - Kap. 8.5.4, Empf. 8.63 (modifiziert 2026, Starker Konsens), S. 272 · Grad: EK · Evidenz: n/a · „Die Chemotherapie soll bei definitiver Radiochemotherapie simultan und nur bei medizinischer Kontraindikation allein sequentiell durchgeführt werden.“
  - Kap. 18, Tab. 45, QI 7 (Referenz-Empf. 8.63), S. 506–507 · Grad: QI (Referenz-Empf.: EK, starker Konsens) · Evidenz: n/a · „QI 7: Kombinierte Radiochemotherapie bei NSCLC Stadium IIIA4/IIIB/IIIC (modifiziert 2022)“
  - Kap. 8.5.4, Empf. 8.73 (modifiziert 2026, Starker Konsens), S. 275 · Grad: EK · Evidenz: n/a · „… kann die alleinige Radiotherapie angeboten werden.“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): ST/…/Perkutan/Radiochemo {RCJ = mit Chemotherapie/Sensitizer, RCN = ohne Chemotherapie/Sensitizer}; „sequenziell“ ist dort kein Wert
- **Hinweise:** curativeTreatmentModality kennt „Radiochemotherapie“ als Modalität und nennt das oBDS-Kennzeichen RCJ, aber nicht die zeitliche Abfolge. Deshalb „ergänzt“ statt „neu“.

### 36 `radiotherapyPlanningPetCt` – PET-CT zur Bestrahlungsplanung

- **Definition:** Datum eines aktuellen FDG-PET-CT, das im Rahmen der Bestrahlungsplanung für die definitive Strahlentherapie im Stadium III herangezogen wird.
- **Abschnitt:** strahlentherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** dateTime
- **Werte / Einheit:** Datum; „aktuell“ ist in der Quelle nicht in Tagen festgelegt
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.5.4, Empf. 8.65 (modifiziert 2026, Starker Konsens), S. 273 · Grad: B · Evidenz: 3 · „… auf der Basis eines aktuellen prätherapeutischen, im Rahmen der Bestrahlungsplanung, durchgeführten-PET-CT und des feingeweblichen Stagings …“
  - Kap. 8.5.4, Hintergrund Strahlentherapie, S. 278 · Grad: ohne (Hintergrundtext) · Evidenz: n/a · „… bilden die Grundlage der Bestrahlungsplanung für Patienten mit NSCLC im Stadium III.“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** Im Katalog gibt es PET-CT nur in der Nachsorge (petCtFollowUp). Ein allgemeines Staging-PET-CT kommt vermutlich aus dem Teil Diagnostik (QI 9); dann genügt dort ein Merkmal „für Bestrahlungsplanung verwendet“.

### 37 `organAtRiskDose` – Dosisbelastung der Risikoorgane (Lunge, Herz, Ösophagus)

- **Definition:** Dosis-Volumen-Kennwerte der Risikoorgane aus dem Bestrahlungsplan. Die Quelle verlangt Schonung von Herz und Lunge und strenge Dosisgrenzen bei sehr zentralen Tumoren, nennt aber keine Kennwerte.
- **Abschnitt:** strahlentherapie · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** Quantity
- **Werte / Einheit:** Gy bzw. Prozent des Organvolumens; Kennwerte und Grenzwerte in der Quelle nicht genannt
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.5.4, Empf. 8.65 (modifiziert 2026, Starker Konsens), S. 273 · Grad: B · Evidenz: 3 · „Herz-und Lungenschonung sollten nach dem Stand der Technik optimiert werden.“
  - Kap. 8.3.1, Empf. 8.11 (geprüft 2026, Starker Konsens), S. 210 · Grad: EK · Evidenz: n/a · „… kann eine Lungenstereotaxie mit strenger Dosislimitierung der entsprechenden Risikoorgane an spezialisierten Zentren durchgeführt werden …“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** Begriffe wie V20 oder mittlere Lungendosis kommen im Leitlinientext nicht vor. Ohne Fachquelle der Radioonkologie (z. B. DEGRO, ESTRO) nicht sinnvoll zu spezifizieren.

### 38 `radiationToxicity` – Akute Strahlentherapie-Toxizität (Pneumonitis, Ösophagitis)

- **Definition:** Unerwünschte Wirkungen während und kurz nach der Strahlen- oder Radiochemotherapie mit Art und Schweregrad, vor allem Pneumonitis, Ösophagitis und Hämatotoxizität.
- **Abschnitt:** strahlentherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept + Grad
- **Werte / Einheit:** Art; Grad 1–5. Die Quelle berichtet Grade aus Studien, schreibt aber kein Graduierungssystem vor.
- **Bezug zum Katalog:** ergänzt `adverseEventCtcae`
- **Fundstellen:**
  - Kap. 8.5.4, Hintergrundtext, S. 276 · Grad: ohne (Hintergrundtext) · Evidenz: n/a · „An Nebenwirkungen war die Hämatotoxizität und das Risiko einer Ösophagitis vom Grad 3-4 bei simultaner Radiochemotherapie erhöht …“
  - Kap. 8.3.1, Hintergrund Stereotaktische Radiotherapie im Stadium I, S. 213 · Grad: ohne (Hintergrundtext) · Evidenz: n/a · „Eine Pneumonitis ≥ Grad II wurde lediglich in 2 %, Rippenfrakturen wurden in 8 % der Fälle beobachtet.“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): ST/Nebenwirkungen (Grad_maximal2_oder_unbekannt oder Menge_Nebenwirkung mit Art, Grad {3, 4, 5}, CTCAE-Version); Feld 15.1 bis 15.3
- **Hinweise:** adverseEventCtcae und adverseEventCtcaeGrade gelten für die Systemtherapie im Stadium IV; postTherapyComplication erfasst Strahlenfolgen erst in der Nachsorge. Die Zeit während der kurativen Radiochemotherapie ist nicht abgedeckt. Einfachste Lösung: Geltungsbereich der bestehenden Elemente erweitern. Empf. 16.4 (EK) und 16.5 (A/B, LoE 2), beide S. 497, verlangen, Komplikationen nach Strahlentherapie zu erfassen; postTherapyComplication zitiert beide schon.

### 39 `responseAfterDefinitiveRadiochemotherapy` – Remissionsstatus nach definitiver Radiochemotherapie

- **Definition:** Ergebnis der Beurteilung nach Abschluss der definitiven Radiochemotherapie im Stadium III (kein Progress oder Progress) mit Datum. Voraussetzung für die Konsolidierung mit Durvalumab oder Osimertinib.
- **Abschnitt:** strahlentherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code + dateTime
- **Werte / Einheit:** kein Progress | Progress. Verfahren laut Empf. 16.6: CT-Thorax. Ein Kriteriensystem und einen Zeitpunkt nennt die Quelle nicht.
- **Bezug zum Katalog:** vorhanden `ctThoraxFinding`
- **Fundstellen:**
  - Kap. 8.5.4, Empf. 8.68 (geprüft 2026, Starker Konsens), S. 274 · Grad: A · Evidenz: 2 · „Patienten mit NSCLC Stadium III nach definitiver Radiochemotherapie ohne Progress, die keine typische aktivierende EGFR-Mutation (del 19, L858R) aufweisen …“
  - Kap. 18, Tab. 45, QI 13 (Nenner), S. 509 · Grad: QI (EG A, LoE 1b, Konsens) · Evidenz: n/a · „Alle Patienten nach definitiver Radiochemotherapie ohne Progress und mit PD-L1-Expression von ≥ 1% auf Tumorzellen“
  - Kap. 8.5.4, Empf. 8.69 (geprüft 2026, Starker Konsens), S. 274 · Grad: EK · Evidenz: n/a · „… sollte eine Konsolidierung (bis zur Krankheitsprogression) mit dem EGFR-TKI Osimertinib angeboten werden, unabhängig von der PD-L1 Expression.“
  - Kap. 16.3, Empf. 16.6 (geprüft 2026, Starker Konsens), S. 497 · Grad: A · Evidenz: 2 · „Nach lokal ablativer Therapie des NSCLC im Stadium III soll zum Ausschluss einer Progression ein CT-Thorax durchgeführt werden (zwecks Beginn des Einsatzes von Durvalumab).“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): Verlauf/Untersuchungsdatum_Verlauf und Verlauf/Gesamtbeurteilung_Tumorstatus {V, T, K, P, D, B, R, Y, U, X}; Feld 17.1 und 17.2 (im Katalog schon für ctThoraxFinding genutzt)
- **Hinweise:** Im Katalog schon abgedeckt: ctThoraxScan (Nachsorge) zitiert Empf. 16.6 und führt das einmalige CT-Thorax nach Radiochemotherapie im Stadium III vor Durvalumab; ctThoraxFinding hält das Ergebnis fest (u. a. stabil oder Progression; auf oBDS 17.1/17.2 abgebildet). Ein eigenes Element ist nicht nötig. Zu prüfen bleibt, ob die Werteliste von ctThoraxFinding „kein Progress nach Radiochemotherapie“ eindeutig ausdrückt. recistResponse gilt für die Verlaufskontrolle unter Systemtherapie im Stadium IV. Für den Nenner von QI 13 fehlt damit vor allem die PD-L1-Expression (Kandidat 16).

### 40 `localAblativeTherapyOfMetastases` – Lokal ablative Therapie von Metastasen

- **Definition:** Lokale Behandlung einzelner Metastasen mit Lokalisation, Verfahren (Operation, stereotaktische Bestrahlung, Radiochirurgie) und Datum, im Rahmen einer Oligometastasierung, einer Oligoprogression oder als rasche lokale Maßnahme.
- **Abschnitt:** strahlentherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept + dateTime
- **Werte / Einheit:** Lokalisation (Hirn, Knochen, Nebenniere, Lunge, Leber …); Verfahren: Resektion | stereotaktische Bestrahlung/Radiochirurgie | sonstige; Anlass: OMD | Oligoprogression | Symptomkontrolle
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.6.14, Empf. 8.157 (geprüft 2026, Starker Konsens), S. 390 · Grad: A · Evidenz: 2 · „Die lokal ablative Therapie beim oligometastasierten NSCLC soll mit einer systemischen Therapie in ein multimodales Behandlungskonzept integriert werden, welches im Thorax-Onkologischen Tumorboard festgelegt wird.“
  - Kap. 8.6.14, Empf. 8.156 (geprüft 2026, Starker Konsens), S. 390 · Grad: B · Evidenz: 2 · „Bei synchroner Oligometastasierung sollte eine lokal ablative Therapie aller Oligometastasen sowie des lokoregionären Primärtumors zusätzlich zu einer Systemtherapie durchgeführt werden.“
  - Kap. 8.6.1, Empf. 8.78 (geprüft 2026, Starker Konsens), S. 287 · Grad: EK · Evidenz: n/a · „Im gesamten Krankheitsverlauf sollen bei Bedarf lokale Maßnahmen rasch eingeleitet werden, z.B. bei Hirnmetastasen, Pleuraerguss, drohender Querschnittslähmung, Bronchialobstruktion.“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): ST/Intention = O („lokal kurativ bei Oligometastasierung“) mit Zielgebiet; Operationen an Metastasen über OP/Menge_OPS
- **Hinweise:** Einziger Ort in der Quelle, an dem Hirn- und Knochenmetastasen beim NSCLC therapeutisch behandelt werden; ein eigenes Kapitel dazu gibt es in Version 5.1 nicht. Empf. 8.158 (B, S. 391) empfiehlt 3–4 Monate Induktion vor der lokalen Therapie, Empf. 8.160 (EK, S. 391) die Wahl des Verfahrens im Tumorboard. Technisch ließe sich das auch über die allgemeinen Strahlentherapie- und Operations-Elemente mit Zielgebiet abbilden.

### 41 `therapySettingRelativeToSurgery` – Stellung der Therapie zur Operation (neoadjuvant, adjuvant, perioperativ, definitiv)

- **Definition:** Zuordnung einer System- oder Strahlentherapie zur Operation: neoadjuvant (Induktion), adjuvant, perioperativ (vor und nach der Operation), ohne Operation (definitiv) sowie Konsolidierung und Erhaltung.
- **Abschnitt:** systemtherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** neoadjuvant | adjuvant | perioperativ | ohne Bezug zur Operation (definitiv, palliativ) | Konsolidierung | Erhaltung
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.5.3, Empf. 8.56 (modifiziert 2026, Starker Konsens), S. 265 · Grad: A · Evidenz: 2 · „Derzeitige multimodale Optionen sind Konzepte mit Operation nach neoadjuvanter Therapie oder die definitive Radiochemotherapie ohne OP +/- Durvalumab oder Osimertinib je nach Zulassung.“
  - Kap. 8.5.3, Empf. 8.58 (modifiziert 2026, Starker Konsens), S. 266 · Grad: EK · Evidenz: n/a · „Die Checkpointinhibitortherapie kann postoperativ, abhängig vom Zulassungsstatus, fortgesetzt werden.“
  - Kap. 18, Tab. 45, QI 6, S. 506 · Grad: QI · Evidenz: n/a · „QI 6: Adjuvante Cisplatin-basierte Chemotherapie bei NSCLC Stadium II – IIIA1/A2 (geprüft 2022)“
  - Kap. 18, Tab. 45, QI 12 (Referenz-Empf. 8.56), S. 508 · Grad: QI (EG A, LoE 1a, Konsens) · Evidenz: n/a · „QI 12: Multimodale Therapie bei NSCLC Stadium IIIA3 (neu 2022)“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): SYST/Stellung_OP {O ohne Bezug, A adjuvant, N neoadjuvant, I intraoperativ, S Sonstiges}; Feld 16.2; ST/Stellung_OP zusätzlich Z additiv; Feld 14.2. „Perioperativ“, „Konsolidierung“ und „Erhaltung“ sind dort keine Werte.
- **Hinweise:** Gilt für System- und Strahlentherapie gleichermaßen. treatmentIntent (kurativ/palliativ) und treatmentStatus (u. a. Erhaltungstherapie) decken die Stellung zur Operation nicht ab. Auffällig: Empf. 8.54 (S. 264) ist als Grad B gedruckt, im Text steht „soll“.

### 42 `systemicTherapyRegimen` – Systemtherapie-Regime – Erweiterung auf kurative Stadien, Therapieart und Protokoll

- **Definition:** Das bestehende Element ausdrücklich auf neoadjuvante und adjuvante Systemtherapie in den Stadien I–III ausdehnen (Erhaltung und Konsolidierung nennt es schon) und die Therapieart (Chemo-, Immun-, zielgerichtete Therapie und Kombinationen) sowie den Protokollnamen als eigene Werte führen.
- **Abschnitt:** systemtherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept (Substanzen, ATC) + code (Therapieart) + text (Protokoll)
- **Werte / Einheit:** Therapieart: Chemotherapie | Immuntherapie | zielgerichtete Therapie | Chemo-Immuntherapie | weitere Kombinationen; Substanzen nach ATC
- **Bezug zum Katalog:** ergänzt `systemicTherapyRegimen`
- **Fundstellen:**
  - Kap. 8.6.3.1, Empf. 8.98 (modifiziert 2026, Starker Konsens), S. 312–313 · Grad: A · Evidenz: ⊕⊕⊕⊕ bis ⊕⊕⊕⊝ · „… soll, unabhängig vom PD-L1 Status, in der Erstlinientherapie eine Chemo-Immuntherapie angeboten werden.“
  - Kap. 18, Tab. 45, QI 14, S. 509 · Grad: QI (EG A, LoE 1b, Starker Konsens) · Evidenz: n/a · „QI 14: (Chemo)-Immuntherapie NSCLC Stadium IV (modifiziert 2023)“
  - Kap. 18, Tab. 45, QI 13 (Zähler), S. 509 · Grad: QI (EG A, LoE 1b, Konsens) · Evidenz: n/a · „QI 13: Erhaltungstherapie nach definitiver Radiochemotherapie (neu 2022)“
  - Kap. 8.5.2, Empf. 8.43 (modifiziert 2026, Starker Konsens), S. 252 · Grad: B · Evidenz: 2 · „Die adjuvante Chemotherapie beim NSCLC im Stadium II/III sollte bei fehlender Kontraindikation als eine cisplatinhaltige Kombination über 4 Zyklen erfolgen.“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): SYST/Therapieart {CH, HO, IM, ZS, CI, CZ, CIZ, IZ, SZ, AS, WS, WW, SO}; Feld 16.3; SYST/Protokoll; Feld 16.4; SYST/Menge_Substanz/Substanz (Bezeichnung oder ATC); Feld 16.6
- **Hinweise:** systemicTherapyRegimen ist als „aktuelles Regime“ der Phase surveillance definiert; Erhaltungs- und Konsolidierungstherapie stehen schon in der Definition, und das Element ist auf oBDS 16.3 bis 16.6 und 16.8 abgebildet. Es fehlen die neoadjuvante und adjuvante Therapie in den Stadien I–III und die Therapieart als eigener kodierter Wert. Die QI 2, 3, 6, 13 und 14 zählen begonnene Therapien bestimmter Art, auch adjuvant und konsolidierend. Die Leitlinie nennt je Situation konkrete Schemata (Empf. 8.82, 8.88, 8.98, 8.104, 8.112, 8.123 usw.); als Werteliste eignen sie sich wegen häufiger Änderungen nicht. QI 14 enthält im PDF einen defekten Verweis und zitiert unter „8.72“ einen Text, der nicht der Empfehlung 8.72 der Version 5.1 entspricht.

### 43 `systemicTherapyPeriod` – Systemtherapie: Beginn und Ende

- **Definition:** Erster und letzter Tag je Systemtherapie (Linie bzw. Abschnitt). Grundlage für Fristen, Therapiedauer und mehrere Qualitätsindikatoren, die den Beginn einer Therapie zählen.
- **Abschnitt:** systemtherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** Period
- **Werte / Einheit:** Beginn- und Enddatum; abgeleitet: Abstand Operation → Beginn adjuvante Chemotherapie (Ziel ≤ 60 Tage)
- **Bezug zum Katalog:** ergänzt `systemicTherapyRegimen`
- **Fundstellen:**
  - Kap. 8.5.2, Empf. 8.42 (modifiziert 2026, Starker Konsens), S. 251 · Grad: A · Evidenz: 1 · „Die Chemotherapie soll nach Abschluss der Wundheilung innerhalb von 60 Tagen nach Resektion erfolgen.“
  - Kap. 18, Tab. 45, QI 2 (Zähler; Referenz-Empf. 8.111), S. 505 · Grad: QI (EG A, LoE 1a) · Evidenz: n/a · „Patienten im Nenner mit Beginn einer Erstlinientherapie mit EGFR-TKI“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): SYST/Beginn und SYST/Ende; Feld 16.5 und 16.8
- **Hinweise:** systemicTherapyRegimen ist schon auf oBDS 16.5 (Beginn) und 16.8 (Ende) abgebildet, trägt mit seinem Datentyp aber kein Datum; cancerTreatmentHistory nennt den „Zeitraum“ nur in der Definition. Vorschlag: eigenes Element mit Bezug auf das Regime, wie bei den Paaren Prozedur/Befund im Katalog.

### 44 `systemicTherapyCycleCount` – Zahl der applizierten Zyklen

- **Definition:** Zahl der tatsächlich gegebenen Zyklen einer Chemo- oder Chemo-Immuntherapie je Therapieabschnitt.
- **Abschnitt:** systemtherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** integer
- **Werte / Einheit:** Anzahl; Vorgaben der Quelle: 4 Zyklen (adjuvant), mindestens 2 Zyklen (Radiochemotherapie), 4–6 Zyklen (palliative Platin-Kombination)
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.5.4, Empf. 8.64 (modifiziert 2026, Starker Konsens), S. 272 · Grad: B · Evidenz: 1 · „… mindestens zwei Zyklen einer voll-dosierten Cisplatin-basierten Kombinationschemotherapie (Zyklusdauer 3-4 Wochen) appliziert werden.“
  - Kap. 8.6.2.1, Empf. 8.88 (geprüft 2026, Starker Konsens), S. 294 · Grad: A · Evidenz: 1 · „… sollen 4-6 Zyklen einer platinbasierten Kombinationschemotherapie angeboten werden.“
  - Kap. 8.6.2.1, Empf. 8.85 (geprüft 2026, Starker Konsens), S. 293 · Grad: A · Evidenz: 1a · „… soll nach studienanaloger Zyklenzahl der platinhaltigen Chemo-/Immuntherapie eine Erhaltungstherapie erfolgen.“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** Der oBDS hat kein Feld für die Zyklenzahl (im XSD 3.1.0 nicht gefunden).

### 45 `plannedSystemicTherapyDuration` – Geplante Dauer der Systemtherapie

- **Definition:** Vorgesehene Dauer einer adjuvanten, konsolidierenden oder Erhaltungstherapie, wie sie die Leitlinie je Substanz nennt.
- **Abschnitt:** systemtherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** Quantity (Dauer)
- **Werte / Einheit:** Monate oder Jahre; Vorgaben der Quelle: Osimertinib adjuvant 3 Jahre, Alectinib adjuvant 2 Jahre, Atezolizumab bzw. Pembrolizumab adjuvant 1 Jahr, Durvalumab nach Radiochemotherapie 1 Jahr, Checkpoint-Inhibitor im Stadium IV in den Studien 2 Jahre
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.5.2, Empf. 8.46 (modifiziert 2026, Starker Konsens), S. 253 · Grad: A · Evidenz: ⊕⊕⊕⊕ bis ⊕⊕⊕⊝ · „… eine adjuvante Therapie mit Osimertinib über 3 Jahre angeboten werden.“
  - Kap. 8.5.2, Empf. 8.48 (modifiziert 2026, Starker Konsens), S. 254 · Grad: B · Evidenz: ⊕⊕⊕⊝ bis ⊕⊕⊝⊝ · „… sollte nach primärer R0-Resektion eine adjuvante Therapie mit Alectinib über 2 Jahre angeboten werden.“
  - Kap. 8.6.2.1, Empf. 8.86 (modifiziert 2026, Starker Konsens), S. 293 · Grad: EK · Evidenz: n/a · „Die Checkpointinhibitoren Pembrolizumab und Cemiplimab wurden in den zulassungsrelevanten Studien über zwei Jahre verabreicht.“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** Für die Nachsorge- und Hausarztsicht wichtig (wann endet die Therapie?). Könnte auch als geplantes Enddatum in systemicTherapyPeriod geführt werden.

### 46 `systemicTherapyEndReason` – Grund für das Ende der Systemtherapie

- **Definition:** Grund, aus dem eine Systemtherapie beendet oder gewechselt wurde: reguläres Ende, Progress, Toxizität, Wunsch der Patient:in, Tod.
- **Abschnitt:** systemtherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** reguläres Ende | Progress | Nebenwirkungen/Toxizität | Wunsch der Patient:in | Tod | sonstiges | unbekannt
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.6.2.2, Empf. 8.89 (geprüft 2026, Starker Konsens), S. 303 · Grad: A · Evidenz: 2 · „… soll eine Zweitlinientherapie bis zum Progress oder Auftreten von Toxizitäten angeboten werden.“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): SYST/Ende_Grund {E, R, W, A, P, S, V, T, U}; Feld 16.7
- **Hinweise:** Erklärt den Wechsel der Therapielinie (therapyLineNumber) und macht „Therapieversagen“ in den Empfehlungen zur Folgetherapie auswertbar.

### 47 `immunotherapyRiskFactors` – Risikofaktoren und Gegenanzeigen für eine Immuntherapie

- **Definition:** Für die Entscheidung über Checkpoint-Inhibitoren relevante Vorerkrankungen: Autoimmunerkrankung (aktiv, lebensbedrohlich), Hepatitis B oder C, HIV-Infektion (kontrolliert oder nicht) sowie die Feststellung „für Checkpoint-Inhibitoren nicht geeignet“.
- **Abschnitt:** systemtherapie · **Priorität:** B · **Sensibel:** ja
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Autoimmunerkrankung: keine | nicht aktiv | aktiv | lebensbedrohlich; Hepatitis B/C, HIV: nein | kontrolliert | nicht kontrolliert; Eignung für Checkpoint-Inhibitor ja/nein
- **Bezug zum Katalog:** ergänzt `riskFactorAndAlert`
- **Fundstellen:**
  - Kap. 8.6.2.1, Empf. 8.87 (modifiziert 2026, Starker Konsens), S. 294 · Grad: EK · Evidenz: n/a · „Patienten mit Autoimmunerkrankungen und gutem Allgemeinzustand (ECOG 0-1) kann eine Immun- (Kombinations-) Therapie angeboten werden, wenn die Autoimmunerkrankung nicht lebensbedrohlich und nicht aktiv ist. Ein engmaschiges Monitoring ist in solchen Fällen besonders notwendig.“
  - Kap. 8.6.2.1, Empf. 8.88 (geprüft 2026, Starker Konsens), S. 294 · Grad: A · Evidenz: 1 · „… welche keine therapierbaren Mutationen aufweisen und für eine Therapie mit Checkpoint-Inhibitoren nicht geeignet sind …“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** riskFactorAndAlert und comorbidity (beide Hausarzt-Sicht) können die Diagnosen aufnehmen, kennen aber die Rolle als Entscheidungsgröße nicht. HIV und Hepatitis sind besonders schutzwürdig. Gleichlautend für Nicht-Plattenepithelkarzinome: Empf. 8.103 (S. 314).

### 48 `progressionPattern` – Progressionsmuster (Oligoprogression, systemischer Progress, ZNS)

- **Definition:** Einordnung eines Progresses unter Systemtherapie: Oligoprogression (wenige Herde, lokal behandelbar) oder systemischer Progress, mit Angabe einer ZNS-Beteiligung.
- **Abschnitt:** systemtherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** Oligoprogression | systemischer Progress; ZNS-Beteiligung ja/nein. Die Quelle definiert keine Herdzahl für „oligoprogredient“.
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.6.5.4, Empf. 8.129 (geprüft 2026, Starker Konsens), S. 368 · Grad: EK · Evidenz: n/a · „Bei oligoprogredienten Fällen soll die Möglichkeit einer Lokaltherapie interdisziplinär geprüft werden.“
  - Kap. 8.6.4.2, Empf. 8.120 (geprüft 2026, Starker Konsens), S. 355 · Grad: EK · Evidenz: n/a · „Bei oligoprogredienten Fällen sollte eine adäquate Bildgebung und ZNS-MRT erfolgen und die Möglichkeit einer Lokaltherapie interdisziplinär geprüft werden.“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** recistResponse kennt nur „PD“. Gleichlautende Empfehlungen für ROS1, NTRK, RET und MET (8.139, 8.143, 8.145, 8.147). Die regelmäßige ZNS-Bildgebung selbst ist über brainMriUnderTherapy abgedeckt. therapyLineNumber nennt die Oligoprogression nur in der Zählregel (keine neue Linie).

### 49 `offLabelUse` – Einsatz außerhalb der Zulassung (Off-Label-Use)

- **Definition:** Kennzeichnung, dass eine Systemtherapie außerhalb des zugelassenen Anwendungsgebiets eingesetzt wird, mit Bezug auf die Tumorboard-Entscheidung.
- **Abschnitt:** systemtherapie · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** boolean
- **Werte / Einheit:** ja | nein
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.6.6.2, Empf. 8.137 (geprüft 2026, Starker Konsens), S. 374 · Grad: EK · Evidenz: n/a · „… sollte, sofern keine G2032R-Resistenzmutation vorliegt, primär eine Therapie mit Lorlatinib (Cave: Off-Label-Use) angeboten werden.“
  - Kap. 8.6.4.2, Empf. 8.119 (geprüft 2026, Starker Konsens), S. 355 · Grad: EK · Evidenz: n/a · „… sollte der Einsatz von potentiell wirksamen Substanzen, ggf. nach Diskussion in einem Thorax-Onkologischen Tumorboard, unabhängig vom Zulassungsstatus erwogen werden.“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** Die Quelle verlangt keine Dokumentation. Nützlich für Kostenübernahme und Auswertung; fachlich zu klären, ob das in den Katalog gehört.

### 50 `thromboembolismRiskCounselling` – Aufklärung über Thromboembolierisiko und Prophylaxe bei ROS1-Fusion

- **Definition:** Dokumentation, dass Patient:innen mit ROS1-positivem NSCLC auf das erhöhte Risiko venöser und arterieller Thromboembolien hingewiesen wurden, und ob eine prophylaktische Antikoagulation begonnen wurde.
- **Abschnitt:** supportiv · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** boolean + CodeableConcept (Antikoagulans)
- **Werte / Einheit:** Hinweis erfolgt ja/nein; Prophylaxe: keine | niedermolekulares Heparin | direktes orales Antikoagulans
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.6.6.2, Empf. 8.140 (geprüft 2026, Starker Konsens), S. 375 · Grad: EK · Evidenz: n/a · „NSCLC Patienten mit ROS1+ Fusion sollen auf ein erhöhtes Risiko für venöse und arterielle thromboembolische Ereignisse hingewiesen werden.“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** Betrifft eine kleine Gruppe. Die Antikoagulation selbst stünde im Medikationsplan (currentMedicationPlan).

### 51 `selfHelpGroupInformation` – Hinweis auf Selbsthilfegruppen

- **Definition:** Dokumentation, dass im Stadium IV neben der medizinischen Behandlung auch die Unterstützung durch Selbsthilfegruppen angesprochen wurde.
- **Abschnitt:** supportiv · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** boolean
- **Werte / Einheit:** ja | nein
- **Bezug zum Katalog:** ergänzt `rehabilitationAndSocialCounselling`
- **Fundstellen:**
  - Kap. 8.6.1, Empf. 8.77 (geprüft 2026, Starker Konsens), S. 287 · Grad: EK · Evidenz: n/a · „Neben der medizinischen Behandlung sollten die Möglichkeiten zur Rehabilitation, psychoonkologischen Unterstützung, Sozialberatung bzw. Unterstützung durch Selbsthilfegruppen und der frühen palliativen Therapie angesprochen werden.“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** Rehabilitation, Sozialberatung, Psychoonkologie und frühe Palliativversorgung sind im Katalog schon vorhanden (rehabilitationAndSocialCounselling, psychoOncologyReferral, earlyPalliativeReferral). Es fehlt nur die Selbsthilfe; am einfachsten als weiterer Wert im bestehenden Element. rehabilitationAndSocialCounselling zitiert Empf. 8.77 samt „Selbsthilfegruppen“ schon als Quelle; in Definition und Werteliste fehlt die Selbsthilfe.

### 52 `palliativeCareOfferDate` – Datum des Angebots der Palliativberatung

- **Definition:** Tag, an dem Patient:innen mit nicht heilbarer Erkrankung die Integration von Palliativberatung und -versorgung angeboten wurde. Erlaubt die Prüfung der Frist von 2 Monaten nach Diagnosestellung.
- **Abschnitt:** palliativ · **Priorität:** B · **Sensibel:** ja
- **Datentyp:** dateTime
- **Werte / Einheit:** Datum; Frist der Quelle: innerhalb der ersten 2 Monate nach Diagnosestellung
- **Bezug zum Katalog:** ergänzt `earlyPalliativeReferral`
- **Fundstellen:**
  - Kap. 8.2, Empf. 8.3 (geprüft 2026, Konsens), S. 202 · Grad: B · Evidenz: 3 · „Das Angebot zur Integration von Palliativberatung und -versorgung bei Patienten mit einer nicht-heilbaren Lungenkarzinomerkrankung sollte frühzeitig (innerhalb der ersten 2 Monate) nach Diagnosestellung erfolgen.“
  - Kap. 8.2, Empf. 8.2 (geprüft 2026, Konsens), S. 202 · Grad: A · Evidenz: 3 · „Patienten mit einer nicht-heilbaren Lungenkarzinomerkrankung sollen nach Diagnosestellung frühzeitig das Angebot einer Integration von Palliativberatung und -versorgung erhalten.“
- **Standardbezug (geprüft):** keiner geprüft bzw. im oBDS 3.1.0 kein passendes Feld gefunden
- **Hinweise:** earlyPalliativeReferral (boolean) zitiert Empf. 8.2 und 8.3 bereits, trägt aber kein Datum. Überschneidung mit dem Teil Palliativ; dort führend.

### 53 `clinicalTrialParticipation` – Studienteilnahme

- **Definition:** Angabe, ob die Patient:in in eine klinische Studie eingeschlossen wurde, mit Datum. Die Quelle empfiehlt den Studieneinschluss vor allem bei therapierbaren Resistenzmechanismen.
- **Abschnitt:** register-uebergreifend · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** boolean + date
- **Werte / Einheit:** ja (mit Datum) | nein | unbekannt
- **Bezug zum Katalog:** neu
- **Fundstellen:**
  - Kap. 8.6.4.2, Empf. 8.119 (geprüft 2026, Starker Konsens), S. 355 · Grad: EK · Evidenz: n/a · „Bei Nachweis von Resistenzmechanismen, die potentiell therapierbar sind, sollten EGFR positive NSCLC-Patienten Stadium IV in Studien eingeschlossen werden.“
  - Kap. 8.3.3, Empf. 8.19 (geprüft 2026, Starker Konsens), S. 222 · Grad: B · Evidenz: 1 · „… wird deshalb außerhalb von Studien nicht empfohlen …“
- **Standardbezug (geprüft):**
  - oBDS 3.1.0 (XSD geprüft): Modul_Allgemein/Studienteilnahme (Datum oder N/U); Feld 24.1 und 24.2
- **Hinweise:** Gleichlautende Empfehlungen für ALK (8.128, 8.131, 8.133). Als Registerfeld vermutlich auch im Teil Register.

## Im Katalog schon abgedeckt (nicht erneut vorgeschlagen)

| Inhalt der Quelle | Fundstelle (alle S3-LL 5.1) | Element im Katalog | Rest-Lücke |
|---|---|---|---|
| ECOG vor Therapiebeginn | Empf. 8.80 (EK), S. 288 | `ecogPerformanceStatus`, `ecogPerformanceStatusSurveillance` | keine; ECOG steht in den Nennern von QI 2, 6, 7, 12, 14 |
| Radiologische Verlaufskontrolle nach 2, spätestens 3 Zyklen | Empf. 8.84 (EK), S. 293; Empf. 8.100 (EK), S. 313 | `restagingImagingDate`, `recistResponse` | keine |
| Therapielinie im Stadium IV | Empf. 8.89 (A), S. 303; Empf. 8.105 (B), S. 331 | `therapyLineNumber` | Grund des Wechsels → Kandidat `systemicTherapyEndReason` |
| Erhaltungstherapie | Empf. 8.85 (A), S. 293; Empf. 8.101 (A), S. 313 | `systemicTherapyRegimen`, `treatmentStatus` | keine |
| ZNS-Bildgebung bei Treibermutation, auch ohne Symptome | Empf. 8.120, 8.132, 8.139, 8.143, 8.145, 8.147 (EK), S. 355–382 | `brainMriUnderTherapy` | keine |
| Resistenztestung (Gewebe, Liquid Biopsy) | Empf. 8.124 (EK), S. 360; 8.127 (EK), S. 366; 8.136 (EK), S. 374 | `molecularRetestingCtdna`, `molecularResistanceFinding` | keine; die SCLC-Transformation ist über `tumorHistology` abgedeckt (Kandidat 19, Bezug „vorhanden“) |
| Frühe Palliativberatung, regelmäßiges Symptomassessment | Empf. 8.2 (A), 8.3 (B), S. 202; Statement 8.6 (EK), S. 203 | `earlyPalliativeReferral`, `symptomAssessmentInstrument` | Datum des Angebots → Kandidat `palliativeCareOfferDate` |
| Rehabilitation, Psychoonkologie, Sozialberatung ansprechen | Empf. 8.77 (EK), S. 287 | `rehabilitationAndSocialCounselling`, `psychoOncologyReferral` | Selbsthilfe → Kandidat `selfHelpGroupInformation` |
| Patientenpräferenz bei der Therapiewahl | Empf. 8.28 (EK), S. 233; Empf. 8.53 (B), S. 264 | `patientGoalsAndPreferences` | keine |
| Tumorboardbeschluss; Operabilität und Resektabilität als Freitext | Empf. 17.1, 17.2 (EK), S. 501; Empf. 8.26 (EK), S. 233 | `tumorBoardDecision` | Datum, Art, Abweichung → Kandidaten 1, 2; Operabilität und Resektabilität als eigene Werte → Kandidaten 3, 4 |
| CT-Thorax nach lokal ablativer Therapie im Stadium III zum Ausschluss einer Progression (vor Durvalumab) | Empf. 16.6 (A, LoE 2), S. 497 | `ctThoraxScan`, `ctThoraxFinding` | keine; siehe Kandidat 39 (Bezug „vorhanden“) |
| Komplikationen nach Operation und Strahlentherapie erfassen | Empf. 16.4 (EK), 16.5 (A/B, LoE 2), S. 497 | `postTherapyComplication` | Zeitbezug 30 Tage und perioperative Sterblichkeit → Kandidat 26; akute Toxizität während der Bestrahlung → Kandidat 38 |
| TNM 9 als Grundlage im Stadium III | Statement 8.27 (ST), S. 233 | `tnmStage` | Befallsmuster → Kandidat `mediastinalNodalDiseasePattern` |
| Nebenwirkungen der Systemtherapie, engmaschiges Monitoring unter Immuntherapie | Empf. 8.87 (EK), S. 294 | `adverseEventCtcae`, `adverseEventCtcaeGrade`, `immuneRelatedAdverseEvent` | Zeit der kurativen Radiochemotherapie → Kandidat `radiationToxicity` |
| Komorbidität als Auswahlkriterium | Empf. 8.1 (EK), S. 200 | `comorbidity` | Score → Kandidat `comorbidityIndexScore` (C) |

Die 53 Screening-Entwürfe (Branch `feat/screening-episode-preparation`) betreffen nach Namen und Zuschnitt die Früherkennung bis zur Abklärung; mit den Therapie-Kandidaten überschneidet sich keiner. Die Gegenprüfung hat alle 53 Entwürfe nach Name und Bezeichnung durchgesehen und das bestätigt (`screeningCaseConference` ist die Fallkonferenz der Früherkennung, nicht das Tumorboard).

Die Zeilen zu Empf. 16.4 bis 16.6 und der Zusatz zu Empf. 8.26 stammen aus der Gegenprüfung. Die Kandidaten 19 und 39 bleiben mit dem Bezug „vorhanden“ in der Liste, damit ihre Fundstellen nicht verloren gehen.

## Was die Quelle für diesen Teil nicht hergibt

- **Hirn- und Knochenmetastasen beim NSCLC:** Version 5.1 hat dazu kein eigenes Kapitel und keine eigenen Empfehlungen. Es gibt nur Empf. 8.78 (lokale Maßnahmen rasch einleiten), das Kapitel zur Oligometastasierung (8.6.14; Radiochirurgie und Wirbelsäulen-Stereotaxie nur im Hintergrundtext, S. 398–399), Empf. 8.71 (keine prophylaktische Ganzhirnbestrahlung im Stadium III) und die ZNS-Bildgebung bei Treibermutationen. Knochenschutz (Bisphosphonate, Denosumab) kommt im Text nicht vor. Dafür wären andere Quellen heranzuziehen (S3-LL Supportive Therapie, Onkopedia).
- **Strahlentherapie:** keine Dosis-Volumen-Kennwerte der Risikoorgane (V20, mittlere Lungendosis kommen im Text nicht vor); kein vorgeschriebenes Graduierungssystem für Strahlenfolgen (CTCAE nur in Studienberichten).
- **Operation:** kein Graduierungssystem für postoperative Komplikationen (Clavien-Dindo kommt nicht vor); Kap. 6.7 zur funktionellen Operabilität ist als veraltet gekennzeichnet und ausgesetzt.
- **Ansprechen unter kurativer Therapie:** Die Quelle verlangt ein CT nach neoadjuvanter Therapie (Empf. 8.31) und ein CT-Thorax nach lokal ablativer Therapie im Stadium III zum Ausschluss einer Progression (Empf. 16.6, A, S. 497; steht im Nachsorge-Kapitel). Kriterien und Zeitpunkte nennt sie nicht. RECIST steht in Kap. 8 nur an zwei Stellen im Hintergrundtext (S. 329, 357).
- **Systemtherapie:** keine Vorgaben zur Dokumentation von Dosis, Dosisanpassung oder Verschiebung. Die Schemata je Situation sind genannt, ändern sich aber mit jeder Aktualisierung.
- **Dokumentationspflicht** steht nur an wenigen Stellen ausdrücklich im Empfehlungstext: Empf. 8.4 (Palliativversorgung), 8.26 und 8.30 (Operabilität, Resektabilität), 8.79 (empfohlene Therapie), 17.2 (Abweichung von der Leitlinie). Dazu kommen die Befund-Vorlagen der Pathologie (Anlagen 19.1 und 19.2).
- **Rehabilitation:** Kap. 15 ist ausgesetzt (alle fünf Empfehlungen „ausgesetzt 2026“).

## Offene Punkte

1. **Robinson gegen TNM 9.** QI 6, 7 und 12 (Stand 2022) rechnen mit IIIA1–IIIA4; die Empfehlungen in Kap. 8.5 nutzen N2a/N2b. Soll der Katalog das Robinson-Merkmal aufnehmen (Kandidat 14), solange die QI nicht umgestellt sind?
2. **Unstimmigkeiten in der QI-Tabelle (Tab. 45).** QI 6 nennt als Referenz neben Empf. 8.42 auch „Empfehlung 8.20“ (Stadium I: keine adjuvante Chemotherapie) und führt Grade zu 8.25, 8.27 und 8.41 auf; diese Nummern passen in Version 5.1 nicht zum Indikator (vermutlich alte Nummerierung). QI 13 nennt keine Referenz-Empfehlung (inhaltlich Empf. 8.68). QI 14 enthält einen defekten Verweis und zitiert unter „8.72“ einen Text, der nicht der Empfehlung 8.72 der Version 5.1 entspricht (dort: Stereotaxie im Stadium IIA). Evidenzangaben weichen von den Empfehlungskästen ab (QI 11: LoE 1b, Empf. 8.10: LoE 2; QI 13: LoE 1b, Empf. 8.68: LoE 2; QI 12: LoE 1a/Konsens, Empf. 8.56: LoE 2/Starker Konsens; QI 2: LoE 1a, Empf. 8.111: LoE 1). In dieser Datei steht jeweils die Angabe der zitierten Stelle.
3. **Weitere Auffälligkeiten.** Empf. 8.54 ist als Grad B gedruckt, im Text steht „soll“. Empf. 8.52 und 8.55 sind wortgleich.
4. **Überschneidungen mit anderen Teilen dieser Extraktion.** Pathologie/Molekular: Kandidaten 16, 17, 18, 19, 24, 25. Diagnostik/Staging: 13, 14, 15, 27, 28, 36. Register: 53 und alle Kandidaten mit oBDS-Feld. Palliativ: 52. Beim Zusammenführen ist zu entscheiden, welcher Teil führt.
5. **Zuschnitt.** Strahlentherapie und Systemtherapie sind hier nach dem Muster des Katalogs in Einzelangaben zerlegt (Datum, Technik, Dosis …). Alternative: je ein zusammengesetztes Element. Das bestimmt die Zahl der Elemente stark.
6. **Phase.** Der Katalog kennt vier Phasen; für Tumorboard, Operation, Strahlen- und Systemtherapie im kurativen Stadium fehlt eine. Das Schema nennt `treatment` nur in der Beschreibung als mögliche Erweiterung; sein enum lässt heute nur die vier Phasen zu. Eine neue Phase ist eine Schema-Änderung.
7. **Wertelisten.** Für Operabilität, Resektabilität, Progressionsmuster und Risikofaktoren der Immuntherapie gibt die Quelle keine Wertelisten vor; sie wären mit den klinischen Partnern festzulegen.
8. **Standardbezüge.** oBDS-Feldnummern stammen aus der Feldliste auf basisdatensatz.de (Stand 12.07.2021); die Pfade und Wertelisten wurden im XSD 3.1.0 nachgesehen. MII KDS Onkologie, mCODE, OPS- und SNOMED-Codes sind für diese Kandidaten nicht geprüft.
9. **BPMN.** Die Kandidaten gehören zu den Modellen `treatment`, `tumor-board` und `molecular-tumor-board` des Pfad-Repos. Eine Zuordnung zu einzelnen Schritten wurde nicht versucht.
10. **Bestehende Elemente aufteilen oder neue daneben stellen?** `tumorBoardDecision` (Freitext) und `cancerTreatmentHistory` (nur Modalität) haben eigene offene Punkte, die genau die Kandidaten 1 bis 4, 20, 21, 29, 34 und 43 betreffen. Zu entscheiden ist, ob diese Elemente in kodierte Teil-Elemente zerlegt werden oder ob die Kandidaten als eigene Elemente einer Therapie-Phase daneben treten.

## Arbeitsweise und Prüfung

- Alle Empfehlungskästen von Kap. 8 wurden per Skript aus der Textfassung gelesen und einzeln gesichtet; Hintergrundtexte wurden zu den Themen Operation, Lymphknotendissektion, R-Status, Bestrahlungstechnik und -dosis, Toxizität, neoadjuvante Therapie, Oligometastasierung und Therapiemanagement gelesen.
- Jedes der 128 Zitate wurde maschinell auf der angegebenen Seite der Textfassung gesucht (bei Auslassungen jedes Teilstück einzeln, zusammen 130 Teilstücke): alle gefunden, 121 zeichengenau nach Auflösen der Silbentrennung, 9 nach zusätzlichem Ausblenden von Trennstrichen und Leerraum am Zeilenumbruch. Damit sind auch die Seitenangaben geprüft. Empfehlungsnummer, Grad, Evidenzlevel und Unterkapitel wurden aus den Kästen bzw. Überschriften übernommen.
- Die Prüfung ersetzt keine fachliche Durchsicht. Bezeichnungen, Definitionen, Datentypen, Prioritäten und die Zuordnung zum Katalog sind Vorschläge der KI-Agenten.

## Änderungen der Gegenprüfung

Gegenprüfung am 2026-12-03 durch einen zweiten KI-Agenten (Claude Code, Fable 5.2), unabhängig vom Autor dieser Datei. Keine Person hat geprüft. Geändert wurden nur diese Datei und die gleichnamige JSON-Datei; beide sind im Gleichschritt.

### Was geprüft wurde

- **Version der Quelle.** Die Langversion wurde neu von der Herausgeberseite geladen: Titelblatt „Version 5.1 - Juli 2026“, AWMF 020-007OL, 691 PDF-Seiten, erzeugt am 17.07.2026. Die Herausgeberseite verlinkt oben die Langversion 5.1; ihr Archiv endet mit 5.0 (06/2026). Gültigkeit laut Kap. 2.1.3 (S. 29): bis zur nächsten Aktualisierung, höchstens 5 Jahre (Mai 2031). Der Katalog zitiert ebenfalls 5.1 – keine Abweichung.
- **Zitate.** Alle 128 Zitate der Autorfassung (130 Teilstücke) stehen wörtlich auf der angegebenen Seite und im genannten Empfehlungskasten. Kein Zitat ist länger als 300 Zeichen. Kein Zitat ist erfunden.
- **Nummer, Kapitel, Status, Grad, Evidenzlevel, Konsens.** Für alle 91 Fundstellen mit Empfehlungs- oder Statementnummer mit dem Kasten der Quelle verglichen: keine Abweichung. Die 16 Fundstellen aus der QI-Tabelle (Tab. 45) und die 21 Fundstellen aus Hintergrundtext, Tabellen und Anlagen stimmen ebenfalls. Auch die in Hinweisen genannten weiteren Empfehlungen (z. B. 8.7, 8.29, 8.35, 8.39, 8.103, 8.158, 8.160, 17.4) stimmen nach Nummer, Seite und Grad.
- **Auffälligkeiten der Quelle** (Offene Punkte 1 bis 3) bestätigt: Robinson-Untergruppen in QI 6, 7, 12; unpassende Nummern in QI 6; fehlende Referenz in QI 13; defekter Verweis in QI 14; abweichende Evidenzangaben in QI 2, 11, 12, 13; Empf. 8.54 mit Grad B und „soll“; Empf. 8.52 und 8.55 wortgleich. Die Zählung der 161 Empfehlungen in Kap. 8 (97 geprüft, 48 modifiziert, 16 neu) stimmt.
- **oBDS.** Das XSD 3.1.0 wurde neu geladen (Versionsangabe im Schema: „3.1.0 vom 14.10.2026“). Alle genannten Pfade und Wertelisten stimmen. Alle Feldnummern stimmen mit der Feldliste auf basisdatensatz.de überein (Stand 12.07.2021, also älter als das Schema).
- **„Kommt in der Quelle nicht vor“.** Die Volltextsuche bestätigt: Bisphosphonate, Denosumab, V20, mittlere Lungendosis und Clavien-Dindo fehlen im ganzen Dokument; RECIST steht in Kap. 8 nur auf S. 329 und 357; Kap. 6.7 und Kap. 15 sind ausgesetzt.
- **Bezug zum Katalog.** Alle genannten Elemente wurden geöffnet. Der Katalog (112 Elemente) und die 53 Screening-Entwürfe wurden für jeden „neu“-Kandidaten nach Stichworten durchsucht.

### Was geändert wurde

| Kandidat | Änderung | Grund |
|---|---|---|
| 3 `operabilityAssessment`, 4 `resectabilityClassification` | Bezug: neu → ergänzt `tumorBoardDecision` | Das Element nennt die Resektabilität in der Definition und zitiert Empf. 8.26 schon; es hält sie nur als Freitext. |
| 13 `mediastinalNodalDiseasePattern` | Bezug: neu → ergänzt `tnmStage` | N2a/N2b gehört in `tnmStage`; neu sind nur bulky, infiltrativ und die Zählgrößen. |
| 19 `histologicTransformation` | Bezug: ergänzt `molecularResistanceFinding` → vorhanden `tumorHistology`; Hinweis neu gefasst | `tumorHistology` verlangt schon, bei Rebiopsie den neuen Befund zu ergänzen, und nennt die Transformation zu SCLC. |
| 20 `lungResectionDate`, 21 `lungResectionType`, 29 `radiotherapyPeriod`, 34 `radiotherapyTargetVolume` | Bezug: neu → ergänzt `cancerTreatmentHistory` | Das Element nennt Operation und Strahlentherapie „inkl. Schema, Zeitraum“ und ist schon auf oBDS 13.2, 13.3/13.4, 14.5/14.6 und 14.3 abgebildet. Es trägt die Angaben aber nicht als Werte (offener Punkt dort). |
| 35 `radiochemotherapySequence` | Bezug: neu → ergänzt `curativeTreatmentModality` | Das Element führt die Radiochemotherapie als Modalität samt oBDS-Kennzeichen RCJ; es fehlt nur die Abfolge. |
| 39 `responseAfterDefinitiveRadiochemotherapy` | Bezug: ergänzt `recistResponse` → vorhanden `ctThoraxFinding`; Fundstelle Empf. 16.6 (A, LoE 2, S. 497) ergänzt; Werte und Hinweis neu gefasst | Die Quelle nennt das Verfahren doch: CT-Thorax zum Ausschluss einer Progression (Empf. 16.6, Nachsorge-Kapitel). `ctThoraxScan` zitiert diese Empfehlung, `ctThoraxFinding` hält das Ergebnis fest. |
| 16 `pdl1Expression` | Fundstelle Empf. 6.62 (EK, S. 176) ergänzt; Konsensstärke bei Empf. 6.60 nachgetragen; Hinweis präzisiert | Bezeichnung und Definition nennen den IC-Score; den verlangt erst Empf. 6.62 (Stadium IV). Empf. 6.60 (Stadium IB–III) verlangt nur den TPS. Die Zahl „fünf Therapieempfehlungen“ war nicht belegt. |
| 17 `therapyRelevantMolecularAlteration` | Sensibel: nein → ja; Konsensstärke bei Empf. 8.151 nachgetragen | Genetische Tumordaten; Teil 01 dieser Extraktion stuft sie als sensibel ein. |
| 22 `surgicalApproach` | „Konversion“ aus der Definition genommen und in der Werteliste als Zusatzvorschlag gekennzeichnet | Das Wort kommt in der Quelle nicht vor. |
| 24 `residualTumorStatus` | Wert R1(is) ergänzt; Verweis auf die R(un)-Kriterien (S. 263) | Die Befund-Vorlage (Tab. 47, S. 516) führt R1(is) als eigenen Wert. |
| 26 `postoperativeComplication` | Definition: „30 bzw. 90 Tage“ → „30 Tage“; 90-Tage-Letalität als Hinweis mit Seite | Die Quelle definiert nur die 30-Tage-Letalität (S. 217); 90 Tage stehen nur als Studienwert auf S. 246. |
| 30 `radiotherapyTechnique` | Brachytherapie aus Definition und Werteliste genommen; oBDS-Eintrag „Kontakt (Brachytherapie)“ → „Kontakt {interstitiell, endokavitär}“ | Kap. 8 nennt keine Brachytherapie (nur Kap. 10.4, endobronchial). Das Wort steht auch nicht im XSD. |
| 42 `systemicTherapyRegimen` | Definition und Hinweis präzisiert | Das bestehende Element nennt Erhaltung und Konsolidierung schon und ist auf oBDS 16.3 bis 16.6 und 16.8 abgebildet. Es fehlen neoadjuvant/adjuvant und die Therapieart als eigener Wert. |
| 1, 2, 15, 27, 28, 38, 43, 48, 51 | Hinweise korrigiert oder ergänzt | Stand der bestehenden Elemente genauer wiedergegeben (vorhandene oBDS-Abbildungen, offene Punkte, schon zitierte Empfehlungen 16.4, 16.5, 8.77); BPMN-Hinweise aus dem Inventar `04-bpmn-bezug.md`. |
| Kopf, Kurzfassung, Tabellen, „Was die Quelle nicht hergibt“, Offene Punkte | Zähler angepasst (neu 30, ergänzt 21, vorhanden 2; 130 Fundstellen; 3 sensibel); Aussage zu den Lücken und zu QI 13 berichtigt; drei Zeilen in „Im Katalog schon abgedeckt“ geändert oder ergänzt; Aussage zum Schema berichtigt; Offener Punkt 10 neu | Folge der Änderungen oben. Das Schema lässt heute nur vier Phasen zu; `treatment` steht nur in der Beschreibung. |

Kein Kandidat wurde gestrichen oder zusammengelegt. Alle 53 sind Angaben, die an einem Versorgungsschritt erhoben, entschieden oder weitergegeben werden, und haben den Zuschnitt der bestehenden Elemente. Keiner beruht auf einer erfundenen Fundstelle. Prioritäten sind unverändert (A 27, B 20, C 6).

### Nicht bestätigt

- **AWMF-Register.** Die Registerseite zu 020-007OL ließ sich maschinell nicht lesen; eine Websuche zeigte nur ältere Fassungen (bis 4.0). Dass 5.1 die aktuelle Fassung ist, stützt sich auf die Herausgeberseite und das PDF.
- **Zwei Trennstriche.** „minimal-invasive“ (Empf. 8.15) und „Cisplatin-basierten“ (Empf. 8.64) stehen in der Quelle am Zeilenumbruch. Ob der Strich zum Wort gehört, lässt sich aus dem PDF-Text nicht entscheiden.
- **MII KDS, mCODE, OPS, SNOMED.** Weiterhin nicht geprüft; die Datei nennt dazu nichts. Die bestehenden Elemente `tumorBoardDecision` und `cancerTreatmentHistory` führen MII-Profile; sie wurden heute nicht erneut geprüft.
- **BPMN.** Alle BPMN-Hinweise stammen aus dem Inventar `04-bpmn-bezug.md`, nicht aus den Modellen.
- **„Nicht berechenbar“.** Die Aussage zu den Qualitätsindikatoren ist eine Einschätzung. Sie wurde nur für QI 13 nachvollzogen und dort berichtigt.

### Unverändert, aber zu beachten

- **Priorität A ohne Dokumentationsgebot und ohne QI-Bezug:** Kandidaten 5, 6, 20, 29, 31, 32 und 40. Sie stützen sich auf starke Empfehlungen (soll), nicht auf eine geforderte Dokumentation.
- **Schwach belegt:** 37 `organAtRiskDose` (die Quelle nennt keine Kennwerte), 33 `biologicallyEffectiveDose` (abgeleitete Größe), 45 `plannedSystemicTherapyDuration` (die Quelle nennt empfohlene Dauern, verlangt aber keine geplante Dauer als Angabe), 12 und 49 (die Quelle verlangt die Angabe nicht), 27 und 28 (ausgesetztes Kapitel 6.7).
