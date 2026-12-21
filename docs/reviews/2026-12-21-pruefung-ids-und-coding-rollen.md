# Prüftabelle: neue IDs und Rolle je Coding (2026-12-21)

> Zum Gegenlesen vor dem Release `v0.2.0-rc.1` (Release-Checkliste Schritt 0; Schema 2.0, `docs/schema-2.0-migration.md` §3).
> Erzeugt aus `elements/` am 2026-12-21. Read-only: Korrekturen erst nach Freigabe je Element. Anzeigetexte von KDL,
> ICD-O-3 und ICF sind vorläufig entfernt (NOTICE.md); SNOMED-CT- und LOINC-Namen stehen wie in den Elementen.

## 1 Die 16 Elemente mit neuer ID (Version 0.2.0)

Regel: `docs/howto-add-element.md` §C; Einstufung: `docs/audit-log.md` §14.7. Die frühere ID steht in `provenance.history[0].id`.

| Element | Frühere ID | Neue ID | Einstufung | Änderung laut Historie | Freigabe |
| --- | --- | --- | --- | --- | --- |
| `brainMriFinding` | `mihub.lung.followup.brainMriFinding.v0.1` | `mihub.lung.followup.brainMriFinding.v0.2` | Urteil (Definition geändert) | Brechende Änderung gegenüber 0.1.0 (neue ID-Version v0.2): Befundkategorien neu geschnitten („progredient“ ergänzt, „neu“ auf Erstnachweis bzw. Rezidiv eingeengt). Zudem Leitlinien-Resync, Terminologie- und Mapping-Korrekturen | ☐ |
| `ctThoraxFinding` | `mihub.lung.followup.ctThoraxFinding.v0.1` | `mihub.lung.followup.ctThoraxFinding.v0.2` | Urteil (Definition geändert) | Brechende Änderung gegenüber 0.1.0 (neue ID-Version v0.2): Befundkategorien neu geschnitten (lokoregionäres Rezidiv, Metastasierung, Zweitkarzinom, unklarer Befund). Zudem Leitlinien-Resync, Terminologie- und Mapping-Korrekturen | ☐ |
| `distressThermometerScore` | `mihub.lung.followup.distressThermometerScore.v0.1` | `mihub.lung.followup.distressThermometerScore.v0.2` | feste Regel (Datentyp bzw. Codes aus required-Bindung) | Brechende Änderung gegenüber 0.1.0 (neue ID-Version v0.2): Codes aus der required-Bindung entfernt bzw. ersetzt: ['loinc/63994-4']. Zudem Leitlinien-Resync, Terminologie- und Mapping-Korrekturen | ☐ |
| `psychoOncologyReferral` | `mihub.lung.followup.psychoOncologyReferral.v0.1` | `mihub.lung.followup.psychoOncologyReferral.v0.2` | Urteil (Definition geändert) | Brechende Änderung gegenüber 0.1.0 (neue ID-Version v0.2): „ja“ bedeutet jetzt erfolgte Vermittlung nach festgestelltem Bedarf (nicht nur festgestellter Bedarf). Zudem Leitlinien-Resync, Terminologie- und Mapping-Korrekturen | ☐ |
| `smokingStatus` | `mihub.lung.followup.smokingStatus.v0.1` | `mihub.lung.followup.smokingStatus.v0.2` | feste Regel (Datentyp bzw. Codes aus required-Bindung) | Brechende Änderung gegenüber 0.1.0 (neue ID-Version v0.2): Codes aus der required-Bindung entfernt bzw. ersetzt: ['snomed-ct/722498003']. Zudem Leitlinien-Resync, Terminologie- und Mapping-Korrekturen | ☐ |
| `structuredFollowUpPlan` | `mihub.lung.followup.structuredFollowUpPlan.v0.1` | `mihub.lung.followup.structuredFollowUpPlan.v0.2` | Urteil (Definition geändert) | Brechende Änderung gegenüber 0.1.0 (neue ID-Version v0.2): „schriftlich“ entfällt; Population über lokal ablative Therapie statt über kurativen Anspruch. Zudem Leitlinien-Resync, Terminologie- und Mapping-Korrekturen | ☐ |
| `adverseEventCtcaeGrade` | `mihub.lung.surveillance.adverseEventCtcaeGrade.v0.1` | `mihub.lung.surveillance.adverseEventCtcaeGrade.v0.2` | feste Regel (Datentyp bzw. Codes aus required-Bindung) | Brechende Änderung gegenüber 0.1.0 (neue ID-Version v0.2): datatype integer → CodeableConcept. Zudem Leitlinien-Resync, Terminologie- und Mapping-Korrekturen | ☐ |
| `brainMriUnderTherapy` | `mihub.lung.surveillance.brainMriUnderTherapy.v0.1` | `mihub.lung.surveillance.brainMriUnderTherapy.v0.2` | Urteil (Definition geändert) | Brechende Änderung gegenüber 0.1.0 (neue ID-Version v0.2): Geltungsbereich auf Systemtherapie im Stadium IV eingeengt; Treiberliste erweitert. Zudem Leitlinien-Resync, Terminologie- und Mapping-Korrekturen | ☐ |
| `molecularResistanceFinding` | `mihub.lung.surveillance.molecularResistanceFinding.v0.1` | `mihub.lung.surveillance.molecularResistanceFinding.v0.2` | Urteil (Definition geändert) | Brechende Änderung gegenüber 0.1.0 (neue ID-Version v0.2): Wert ist jetzt der nachgewiesene Resistenzmechanismus (Gen + Alterationstyp) statt des Untersuchungsbefunds. Zudem Leitlinien-Resync, Terminologie- und Mapping-Korrekturen | ☐ |
| `qolEortcQlqC30` | `mihub.lung.surveillance.qolEortcQlqC30.v0.1` | `mihub.lung.surveillance.qolEortcQlqC30.v0.2` | feste Regel (Datentyp bzw. Codes aus required-Bindung) | Brechende Änderung gegenüber 0.1.0 (neue ID-Version v0.2): datatype integer → decimal. Zudem Leitlinien-Resync, Terminologie- und Mapping-Korrekturen | ☐ |
| `recistResponse` | `mihub.lung.surveillance.recistResponse.v0.1` | `mihub.lung.surveillance.recistResponse.v0.2` | feste Regel (Datentyp bzw. Codes aus required-Bindung) | Brechende Änderung gegenüber 0.1.0 (neue ID-Version v0.2): Codes aus der required-Bindung entfernt bzw. ersetzt: ['kdl/AD060106', 'snomed-ct/182840001', 'snomed-ct/271879005']. Zudem Leitlinien-Resync, Terminologie- und Mapping-Korrekturen | ☐ |
| `anxietyHadsScore` | `mihub.lung.palliative.anxietyHadsScore.v0.1` | `mihub.lung.palliative.anxietyHadsScore.v0.2` | feste Regel (Datentyp bzw. Codes aus required-Bindung) | Brechende Änderung gegenüber 0.1.0 (neue ID-Version v0.2): Codes aus der required-Bindung entfernt bzw. ersetzt: ['loinc/62106-6']. Zudem Leitlinien-Resync, Terminologie- und Mapping-Korrekturen | ☐ |
| `caregiverBurdenScore` | `mihub.lung.palliative.caregiverBurdenScore.v0.1` | `mihub.lung.palliative.caregiverBurdenScore.v0.2` | Urteil (Definition geändert) | Brechende Änderung gegenüber 0.1.0 (neue ID-Version v0.2): Wertebereich instrument- und versionsabhängig (ZBI-Kurzformen, HPS); CAREPAL-Summenscore offen. Zudem Leitlinien-Resync, Terminologie- und Mapping-Korrekturen | ☐ |
| `dyspneaIntensityNrs` | `mihub.lung.palliative.dyspneaIntensityNrs.v0.1` | `mihub.lung.palliative.dyspneaIntensityNrs.v0.2` | feste Regel (Datentyp bzw. Codes aus required-Bindung) | Brechende Änderung gegenüber 0.1.0 (neue ID-Version v0.2): Codes aus der required-Bindung entfernt bzw. ersetzt: ['loinc/89283-6'] (89283-6 „CT Neck+Chest+Abdomen+Pelvis W contrast IV“). Zudem Leitlinien-Resync, Terminologie- und Mapping-Korrekturen | ☐ |
| `painType` | `mihub.lung.palliative.painType.v0.1` | `mihub.lung.palliative.painType.v0.2` | feste Regel (Datentyp bzw. Codes aus required-Bindung) | Brechende Änderung gegenüber 0.1.0 (neue ID-Version v0.2): Codes aus der required-Bindung entfernt bzw. ersetzt: ['snomed-ct/278860009', 'snomed-ct/410429000']. Zudem Leitlinien-Resync, Terminologie- und Mapping-Korrekturen | ☐ |
| `spiritualNeedsAssessment` | `mihub.lung.palliative.spiritualNeedsAssessment.v0.1` | `mihub.lung.palliative.spiritualNeedsAssessment.v0.2` | Urteil (Definition geändert) | Brechende Änderung gegenüber 0.1.0 (neue ID-Version v0.2): Code vom Befund „spirituelles Anliegen“ zur Prozedur „Erfassung“; „nein“ bedeutet jetzt „nicht erfasst“. Zudem Leitlinien-Resync, Terminologie- und Mapping-Korrekturen | ☐ |

## 2 Rolle je Coding

440 Codings: 207 `value`, 145 `concept`, 81 `document-class`, 5 `encounter-type`, 2 `reason`. Vergeben nach Codesystem, semantischem SNOMED-Tag (`scripts/migrations/schema_2_0_sct_tags.yaml`) und Datentyp; Ausnahmen in `ROLE_OVERRIDES` (`scripts/migrations/schema_2_0.py`).

Bedeutung: `concept` bezeichnet das Element (z. B. `Observation.code`), `value` ist ein möglicher Wert, `document-class` die Dokumentklasse (z. B. `DocumentReference.type`), `encounter-type` die Art des Kontakts, `reason` der Anlass.

### 2.1 Auffällige Elemente

| Element | Datentyp | Hinweis | Freigabe |
| --- | --- | --- | --- |
| `brainMetastasisRiskProfile` | CodeableConcept | kein Code für das Element selbst | ☐ |
| `curativeTreatmentModality` | CodeableConcept | kein Code für das Element selbst | ☐ |
| `followUpInterval` | code | kein Code für das Element selbst | ☐ |
| `postTherapyComplication` | CodeableConcept | kein Code für das Element selbst | ☐ |
| `prophylacticCranialIrradiationStatus` | CodeableConcept | kein Code für das Element selbst | ☐ |
| `smokingStatus` | CodeableConcept | kein Code für das Element selbst | ☐ |
| `tobaccoCessationCounselling` | CodeableConcept | kein Code für das Element selbst | ☐ |
| `adverseEventCtcaeGrade` | CodeableConcept | kein Code für das Element selbst | ☐ |
| `consultationModality` | code | kein Code für das Element selbst | ☐ |
| `immuneRelatedAdverseEvent` | CodeableConcept | kein Code für das Element selbst | ☐ |
| `laboratoryPanelSurveillance` | CodeableConcept | codierter Datentyp ohne Werte-Codes | ☐ |
| `molecularRetestingCtdna` | CodeableConcept | codierter Datentyp ohne Werte-Codes | ☐ |
| `patientReportedSymptomWeb` | CodeableConcept | codierter Datentyp ohne Werte-Codes | ☐ |
| `systemicTherapyRegimen` | CodeableConcept | kein Code für das Element selbst | ☐ |
| `caregiverBurden` | CodeableConcept | kein Code für das Element selbst | ☐ |
| `functionalStatus` | CodeableConcept | codierter Datentyp ohne Werte-Codes | ☐ |
| `painType` | code | kein Code für das Element selbst | ☐ |
| `symptomAssessmentInstrument` | CodeableConcept | kein Code für das Element selbst | ☐ |
| `acuteIntercurrentIllness` | CodeableConcept | kein Code für das Element selbst | ☐ |
| `cancerDiagnosis` | CodeableConcept | kein Code für das Element selbst | ☐ |
| `cancerTreatmentHistory` | CodeableConcept | kein Code für das Element selbst | ☐ |
| `coTreatingProviderContact` | Reference | Referenz ohne Dokumentklasse | ☐ |
| `comorbidity` | CodeableConcept | codierter Datentyp ohne Werte-Codes | ☐ |
| `immunizationStatus` | CodeableConcept | codierter Datentyp ohne Werte-Codes | ☐ |
| `ongoingSupportiveServices` | CodeableConcept | kein Code für das Element selbst | ☐ |
| `psychoOncologyContact` | CodeableConcept | kein Code für das Element selbst | ☐ |
| `reasonForEncounter` | CodeableConcept | codierter Datentyp ohne Werte-Codes | ☐ |
| `responsiblePrimaryCarePhysician` | Reference | Referenz ohne Dokumentklasse | ☐ |
| `tnmStage` | CodeableConcept | codierter Datentyp ohne Werte-Codes | ☐ |
| `treatmentIntent` | code | kein Code für das Element selbst | ☐ |
| `treatmentSideEffectOrComplication` | CodeableConcept | kein Code für das Element selbst | ☐ |
| `treatmentStatus` | code | kein Code für das Element selbst | ☐ |

### 2.2 Auffällige Codings

Ohne den Hinweis „Dokumentklasse bei Nicht-Referenz“: Er betrifft 39 Bildgebungs- und Befund-Elemente, bei denen die KDL-Klasse den zugehörigen Befundbericht bezeichnet; das ist so gewollt und steht nur in Abschnitt 2.3.

| Element | Datentyp | Coding | Rolle | Hinweis | Freigabe |
| --- | --- | --- | --- | --- | --- |
| `firstFollowUpVisitDate` | dateTime | snomed-ct:390906007 Follow-up encounter | `encounter-type` | Ausnahme im Skript | ☐ |
| `followUpHistoryFinding` | CodeableConcept | snomed-ct:84100007 History taking | `concept` | Ausnahme im Skript | ☐ |
| `followUpVisitDate` | dateTime | snomed-ct:185389009 Follow-up visit | `encounter-type` | Ausnahme im Skript | ☐ |
| `followUpVisitDate` | dateTime | snomed-ct:390906007 Follow-up encounter | `encounter-type` | Ausnahme im Skript | ☐ |
| `followUpVisitDate` | dateTime | icd-10-gm:Z08 Nachuntersuchung nach Behandlung wegen bösartiger Neubildung | `reason` | Ausnahme im Skript | ☐ |
| `laboratoryTestFollowUp` | CodeableConcept | snomed-ct:15220000 Laboratory test | `concept` | Ausnahme im Skript | ☐ |
| `laboratoryTestFollowUp` | CodeableConcept | loinc:58410-2 CBC panel - Blood by Automated count | `value` | Ausnahme im Skript | ☐ |
| `laboratoryTestFollowUp` | CodeableConcept | loinc:24326-1 Electrolytes 1998 panel - Serum or Plasma | `value` | Ausnahme im Skript | ☐ |
| `physicalExaminationFinding` | CodeableConcept | snomed-ct:5880005 Physical examination | `concept` | Ausnahme im Skript | ☐ |
| `physicalExaminationFinding` | CodeableConcept | snomed-ct:37931006 Auscultation | `concept` | Ausnahme im Skript | ☐ |
| `physicalExaminationFinding` | CodeableConcept | loinc:29545-1 Physical findings note | `concept` | Ausnahme im Skript | ☐ |
| `tobaccoCessationCounselling` | CodeableConcept | snomed-ct:151159008 Nicotine replacement therapy | `value` | semantischer Tag unbekannt | ☐ |
| `laboratoryPanelSurveillance` | CodeableConcept | snomed-ct:15220000 Laboratory test | `concept` | Ausnahme im Skript | ☐ |
| `molecularRetestingCtdna` | CodeableConcept | snomed-ct:405825005 Molecular genetic test | `concept` | Ausnahme im Skript | ☐ |
| `patientReportedSymptomWeb` | CodeableConcept | loinc:89194-5 Patient reported outcome measure score | `concept` | Ausnahme im Skript | ☐ |
| `patientReportedSymptomWeb` | CodeableConcept | snomed-ct:840297006 Assessment of patient reported outcome measures | `concept` | Ausnahme im Skript | ☐ |
| `postInductionEvaluationDate` | dateTime | snomed-ct:390906007 Follow-up encounter | `encounter-type` | Ausnahme im Skript | ☐ |
| `surveillanceVisit` | dateTime | snomed-ct:390906007 Follow-up encounter | `encounter-type` | Ausnahme im Skript | ☐ |
| `advanceDirectiveDocument` | Reference | snomed-ct:371538006 Advance directive report | `document-class` | Ausnahme im Skript | ☐ |
| `advanceDirectiveDocument` | Reference | loinc:42348-3 Advance Healthcare Directives | `document-class` | Ausnahme im Skript | ☐ |
| `functionalStatus` | CodeableConcept | icf:d4 | `concept` | Ausnahme im Skript | ☐ |
| `functionalStatus` | CodeableConcept | icf:d5 | `concept` | Ausnahme im Skript | ☐ |
| `painIntensityNrs` | integer | loinc:72514-3 Pain severity - 0-10 verbal numeric rating [Score] - Reported | `concept` | Ausnahme im Skript | ☐ |
| `palliativeCareTier` | code | icd-10-gm:Z51.5 Palliativbehandlung | `reason` | Ausnahme im Skript | ☐ |
| `phq9DepressionScore` | integer | loinc:44261-6 Patient Health Questionnaire 9 item (PHQ-9) total score [Reported] | `concept` | Ausnahme im Skript | ☐ |
| `symptomAssessmentInstrument` | CodeableConcept | snomed-ct:718975008 Integrated Palliative care Outcome Scale Patient Version (1 week recall period) | `value` | Ausnahme im Skript; SNOMED assessment scale als Wert | ☐ |
| `symptomAssessmentInstrument` | CodeableConcept | snomed-ct:451021004 Edmonton Symptom Assessment System | `value` | Ausnahme im Skript; SNOMED assessment scale als Wert | ☐ |
| `symptomAssessmentInstrument` | CodeableConcept | snomed-ct:718973001 Integrated Palliative care Outcome Scale Patient Version (3 day recall period) | `value` | Ausnahme im Skript; SNOMED assessment scale als Wert | ☐ |
| `comorbidity` | CodeableConcept | snomed-ct:398192003 Co-morbid conditions | `concept` | Ausnahme im Skript | ☐ |
| `dischargeOrVisitReport` | Reference | snomed-ct:373942005 Discharge summary | `document-class` | Ausnahme im Skript | ☐ |
| `historyTakingPrimaryCare` | string | loinc:11329-0 History general Narrative - Reported | `concept` | Ausnahme im Skript | ☐ |
| `immunizationStatus` | CodeableConcept | snomed-ct:304250009 Immunization status | `concept` | Ausnahme im Skript | ☐ |
| `immunizationStatus` | CodeableConcept | snomed-ct:425457005 History of vaccination | `concept` | Ausnahme im Skript | ☐ |
| `immunizationStatus` | CodeableConcept | loinc:105580-5 Immunization Certificate | `document-class` | Ausnahme im Skript | ☐ |
| `mentalHealthStatus` | CodeableConcept | snomed-ct:391281002 Mental health assessment | `concept` | Ausnahme im Skript | ☐ |
| `riskFactorAndAlert` | CodeableConcept | snomed-ct:80943009 Risk factor | `concept` | Ausnahme im Skript; SNOMED qualifier value als Konzept | ☐ |

### 2.3 Alle Codings


**Phase `followup`**

| Element | Datentyp | Coding | Rolle | Hinweis |
| --- | --- | --- | --- | --- |
| `abdominalUltrasoundFollowUp` | dateTime | snomed-ct:45036003 Ultrasonography of abdomen | `concept` |  |
| `abdominalUltrasoundFollowUp` | dateTime | kdl:DG020111 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `brainMetastasisRiskProfile` | CodeableConcept | local-no-standard-binding:high-risk-molecular Hochrisiko molekular/Stadium nach S3 Empf. 16.8 (beispielhaft: EGFR+, ALK+, ROS1+, Adenokarzinom Stadium III) | `value` |  |
| `brainMetastasisRiskProfile` | CodeableConcept | local-no-standard-binding:high-risk-histology Hochrisiko histologisch nach Onkopedia NSCLC Kap. 8.1 (beispielhaft: großzellige Karzinome, undifferenzierte Adenokarzinome, kleinzellige Karzinome oder Mischtumoren, seltene Lungentumorhistologien) | `value` |  |
| `brainMetastasisRiskProfile` | CodeableConcept | local-no-standard-binding:standard-risk Standardrisiko — kein routinemäßiges Schädel-MRT (S3 Kap. 16.3.4) | `value` |  |
| `brainMriFinding` | CodeableConcept | snomed-ct:94225005 Metastatic malignant neoplasm to brain | `value` |  |
| `brainMriFinding` | CodeableConcept | snomed-ct:359746009 Patient's condition stable | `value` |  |
| `brainMriFinding` | CodeableConcept | snomed-ct:260415000 Not detected | `value` |  |
| `brainMriFinding` | CodeableConcept | snomed-ct:709137006 Patient condition undetermined | `value` |  |
| `brainMriFinding` | CodeableConcept | kdl:DG020107 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `brainMriFinding` | CodeableConcept | snomed-ct:268910001 Patient's condition improved | `value` |  |
| `brainMriFinding` | CodeableConcept | snomed-ct:271299001 Patient's condition worsened | `value` |  |
| `brainMriHighRisk` | dateTime | loinc:24590-2 MR Brain | `concept` |  |
| `brainMriHighRisk` | dateTime | snomed-ct:241601008 MRI of head | `concept` |  |
| `brainMriHighRisk` | dateTime | ops:3-800 Native Magnetresonanztomographie des Schädels | `concept` |  |
| `brainMriHighRisk` | dateTime | ops:3-820 Magnetresonanztomographie des Schädels mit Kontrastmittel | `concept` |  |
| `brainMriHighRisk` | dateTime | kdl:DG020107 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `bronchoscopyFollowUp` | dateTime | snomed-ct:10847001 Bronchoscopy | `concept` |  |
| `bronchoscopyFollowUp` | dateTime | ops:1-620 Diagnostische Tracheobronchoskopie | `concept` |  |
| `bronchoscopyFollowUp` | dateTime | kdl:DG020105 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `chestXRayFollowUp` | dateTime | snomed-ct:399208008 Plain X-ray of chest | `concept` |  |
| `chestXRayFollowUp` | dateTime | loinc:30745-4 XR Chest Views | `concept` |  |
| `chestXRayFollowUp` | dateTime | kdl:DG020110 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `ctAbdomenFollowUp` | dateTime | snomed-ct:169070004 CT of abdomen | `concept` |  |
| `ctAbdomenFollowUp` | dateTime | ops:3-225 Computertomographie des Abdomens mit Kontrastmittel | `concept` |  |
| `ctAbdomenFollowUp` | dateTime | ops:3-207 Native Computertomographie des Abdomens | `concept` |  |
| `ctAbdomenFollowUp` | dateTime | kdl:DG020103 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `ctThoraxFinding` | CodeableConcept | snomed-ct:445150007 Surviving free of recurrence of neoplastic disease | `value` |  |
| `ctThoraxFinding` | CodeableConcept | snomed-ct:359746009 Patient's condition stable | `value` |  |
| `ctThoraxFinding` | CodeableConcept | snomed-ct:314954002 Local recurrence of malignant neoplasm of lung | `value` |  |
| `ctThoraxFinding` | CodeableConcept | snomed-ct:1259237005 Recurrent malignant neoplasm | `value` |  |
| `ctThoraxFinding` | CodeableConcept | snomed-ct:399409002 Distant metastasis present | `value` |  |
| `ctThoraxFinding` | CodeableConcept | snomed-ct:878806005 Second primary cancer | `value` |  |
| `ctThoraxFinding` | CodeableConcept | snomed-ct:709137006 Patient condition undetermined | `value` |  |
| `ctThoraxFinding` | CodeableConcept | loinc:97509-4 Cancer disease progression | `concept` |  |
| `ctThoraxFinding` | CodeableConcept | kdl:DG020103 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `ctThoraxScan` | dateTime | loinc:24627-2 CT Chest | `concept` |  |
| `ctThoraxScan` | dateTime | snomed-ct:169069000 CT of chest | `concept` |  |
| `ctThoraxScan` | dateTime | ops:3-202 Native Computertomographie des Thorax | `concept` |  |
| `ctThoraxScan` | dateTime | ops:3-222 Computertomographie des Thorax mit Kontrastmittel | `concept` |  |
| `ctThoraxScan` | dateTime | kdl:DG020103 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `curativeTreatmentModality` | CodeableConcept | snomed-ct:119746007 Lung excision | `value` |  |
| `curativeTreatmentModality` | CodeableConcept | snomed-ct:1287742003 Radiotherapy | `value` |  |
| `curativeTreatmentModality` | CodeableConcept | snomed-ct:703423002 Combined chemotherapy and radiation therapy | `value` |  |
| `curativeTreatmentModality` | CodeableConcept | snomed-ct:367336001 Chemotherapy | `value` |  |
| `curativeTreatmentModality` | CodeableConcept | snomed-ct:870387009 Immune checkpoint inhibitor therapy | `value` |  |
| `curativeTreatmentModality` | CodeableConcept | snomed-ct:1255831008 Targeted chemotherapy for cancer | `value` |  |
| `curativeTreatmentModality` | CodeableConcept | ops:5-324 Einfache Lobektomie und Bilobektomie der Lunge | `value` |  |
| `curativeTreatmentModality` | CodeableConcept | ops:5-325 Erweiterte Lobektomie und Bilobektomie der Lunge | `value` |  |
| `curativeTreatmentModality` | CodeableConcept | icd-10-gm:Z92.4 Größerer operativer Eingriff in der Eigenanamnese, anderenorts nicht klassifiziert | `value` |  |
| `curativeTreatmentModality` | CodeableConcept | icd-10-gm:Z92.3 Bestrahlung in der Eigenanamnese | `value` |  |
| `curativeTreatmentModality` | CodeableConcept | ops:5-323 Segmentresektion der Lunge | `value` |  |
| `curativeTreatmentModality` | CodeableConcept | ops:5-327 Einfache (Pleuro-)Pneum(on)ektomie | `value` |  |
| `curativeTreatmentModality` | CodeableConcept | ops:5-328 Erweiterte (Pleuro-)Pneum(on)ektomie | `value` |  |
| `curativeTreatmentModality` | CodeableConcept | icd-10-gm:Z92.6 Zytostatische Chemotherapie wegen bösartiger Neubildung in der Eigenanamnese | `value` |  |
| `dlcoPercentPredicted` | decimal | loinc:98130-8 Diffusion capacity.carbon monoxide/Predicted | `concept` |  |
| `dlcoPercentPredicted` | decimal | snomed-ct:36421003 Carbon monoxide diffusing capacity measurement | `concept` |  |
| `dlcoPercentPredicted` | decimal | kdl:DG060108 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `ecogPerformanceStatus` | integer | loinc:89262-0 ECOG Performance Status [Interpretation] | `concept` |  |
| `ecogPerformanceStatus` | integer | snomed-ct:423740007 ECOG performance status | `concept` |  |
| `fev1PercentPredicted` | decimal | loinc:20152-5 FEV1 measured/predicted | `concept` |  |
| `fev1PercentPredicted` | decimal | snomed-ct:313223002 Percent predicted FEV1 | `concept` |  |
| `fev1PercentPredicted` | decimal | kdl:DG060108 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `firstFollowUpVisitDate` | dateTime | snomed-ct:390906007 Follow-up encounter | `encounter-type` | Ausnahme im Skript |
| `followUpHistoryFinding` | CodeableConcept | snomed-ct:84100007 History taking | `concept` | Ausnahme im Skript |
| `followUpHistoryFinding` | CodeableConcept | snomed-ct:49727002 Cough | `value` |  |
| `followUpHistoryFinding` | CodeableConcept | snomed-ct:267036007 Dyspnea | `value` |  |
| `followUpHistoryFinding` | CodeableConcept | snomed-ct:66857006 Hemoptysis | `value` |  |
| `followUpHistoryFinding` | CodeableConcept | snomed-ct:29857009 Chest pain | `value` |  |
| `followUpHistoryFinding` | CodeableConcept | snomed-ct:262285001 Weight decreased | `value` |  |
| `followUpHistoryFinding` | CodeableConcept | loinc:10164-2 History of Present illness Narrative | `concept` |  |
| `followUpHistoryFinding` | CodeableConcept | kdl:AU010101 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `followUpHistoryFinding` | CodeableConcept | snomed-ct:84387000 Asymptomatic | `value` |  |
| `followUpInterval` | code | local-no-standard-binding:Q3M-Y1-Y2 alle 3 Monate, Jahr 1–2 | `value` |  |
| `followUpInterval` | code | local-no-standard-binding:Q6M-Y3-Y5 alle 6 Monate, Jahr 3–5 | `value` |  |
| `followUpInterval` | code | local-no-standard-binding:Q12M-PostY5 jährlich ab Jahr 6 – Überführung in ein LDCT-Früherkennungsprogramm (S3 Empf. 16.7); jährliche Niedrigdosis-CT nach S3-Statement 5.2 für asymptomatische Risikopersonen, für Patient:innen nach Lungenkarzinom nicht gesondert festgelegt | `value` |  |
| `followUpInterval` | code | local-no-standard-binding:Q3M-Y1;Q6M-Y2;Q12M-Y3-Y5 alle 3 Monate Jahr 1, alle 6 Monate Jahr 2, jährlich Jahr 3–5 (SCLC; Onkopedia SCLC Tab. 9) | `value` |  |
| `followUpInterval` | code | local-no-standard-binding:M3;M6;M12;M18;M24;M36;M48;M60 Onkopedia-NSCLC-Raster Tab. 12 (Monate 3/6/12/18/24/36/48/60) | `value` |  |
| `followUpInterval` | code | local-no-standard-binding:Q6-8W-curative-recurrence alle 6–8 Wochen bei Rezidiv/Zweitkarzinom mit kurativem Potenzial (Onkopedia NSCLC Kap. 8.1) | `value` |  |
| `followUpVisitDate` | dateTime | snomed-ct:185389009 Follow-up visit | `encounter-type` | Ausnahme im Skript |
| `followUpVisitDate` | dateTime | snomed-ct:390906007 Follow-up encounter | `encounter-type` | Ausnahme im Skript |
| `followUpVisitDate` | dateTime | icd-10-gm:Z08 Nachuntersuchung nach Behandlung wegen bösartiger Neubildung | `reason` | Ausnahme im Skript |
| `followUpVisitDate` | dateTime | kdl:SD150101 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `laboratoryTestFollowUp` | CodeableConcept | snomed-ct:15220000 Laboratory test | `concept` | Ausnahme im Skript |
| `laboratoryTestFollowUp` | CodeableConcept | kdl:LB120107 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `laboratoryTestFollowUp` | CodeableConcept | loinc:58410-2 CBC panel - Blood by Automated count | `value` | Ausnahme im Skript |
| `laboratoryTestFollowUp` | CodeableConcept | loinc:24326-1 Electrolytes 1998 panel - Serum or Plasma | `value` | Ausnahme im Skript |
| `petCtFollowUp` | dateTime | snomed-ct:450436003 Positron emission tomography with computed tomography | `concept` |  |
| `petCtFollowUp` | dateTime | ops:3-752 Positronenemissionstomographie mit Computertomographie [PET/CT] des gesamten Körperstammes | `concept` |  |
| `petCtFollowUp` | dateTime | kdl:DG020109 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `petCtFollowUp` | dateTime | snomed-ct:1373815000 PET-CT using fluorodeoxyglucose (18-F) | `concept` |  |
| `physicalExaminationFinding` | CodeableConcept | snomed-ct:5880005 Physical examination | `concept` | Ausnahme im Skript |
| `physicalExaminationFinding` | CodeableConcept | snomed-ct:37931006 Auscultation | `concept` | Ausnahme im Skript |
| `physicalExaminationFinding` | CodeableConcept | loinc:29545-1 Physical findings note | `concept` | Ausnahme im Skript |
| `physicalExaminationFinding` | CodeableConcept | snomed-ct:282332003 No abnormality detected - examination result | `value` |  |
| `postTherapyComplication` | CodeableConcept | snomed-ct:84004001 Radiation pneumonitis | `value` |  |
| `postTherapyComplication` | CodeableConcept | snomed-ct:205237003 Pneumonitis | `value` |  |
| `postTherapyComplication` | CodeableConcept | snomed-ct:235605005 Radiation esophagitis | `value` |  |
| `postTherapyComplication` | CodeableConcept | snomed-ct:405570007 Pulmonary fibrosis due to and following radiotherapy | `value` |  |
| `postTherapyComplication` | CodeableConcept | snomed-ct:709073001 Neurocognitive disorder | `value` |  |
| `postTherapyComplication` | CodeableConcept | snomed-ct:767659008 Peripheral neuropathy due to and following antineoplastic therapy | `value` |  |
| `postTherapyComplication` | CodeableConcept | icd-10-gm:T66 Nicht näher bezeichnete Schäden durch Strahlung | `value` |  |
| `postTherapyComplication` | CodeableConcept | icd-10-gm:J70.1 Chronische und sonstige Lungenbeteiligung bei Strahleneinwirkung | `value` |  |
| `postTherapyComplication` | CodeableConcept | icd-10-gm:J70.0 Akute Lungenbeteiligung bei Strahleneinwirkung | `value` |  |
| `prophylacticCranialIrradiationStatus` | CodeableConcept | local-no-standard-binding:performed PCI durchgeführt | `value` |  |
| `prophylacticCranialIrradiationStatus` | CodeableConcept | local-no-standard-binding:not-performed-mri-surveillance PCI nicht durchgeführt — MRT-Überwachung (Watch-and-Wait) | `value` |  |
| `prophylacticCranialIrradiationStatus` | CodeableConcept | local-no-standard-binding:not-performed-no-surveillance PCI nicht durchgeführt — keine strukturierte MRT-Überwachung | `value` |  |
| `psychoOncologyReferral` | boolean | snomed-ct:309625004 Referral to psychology service | `concept` |  |
| `pulmonaryFunctionTest` | dateTime | snomed-ct:23426006 Measurement of respiratory function | `concept` |  |
| `pulmonaryFunctionTest` | dateTime | loinc:81458-2 Pulmonary function test panel | `concept` |  |
| `pulmonaryFunctionTest` | dateTime | ops:1-710 Ganzkörperplethysmographie | `concept` |  |
| `pulmonaryFunctionTest` | dateTime | kdl:DG060108 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `pulmonaryFunctionTest` | dateTime | ops:1-711 Bestimmung der CO-Diffusionskapazität | `concept` |  |
| `recurrenceOrSecondPrimary` | CodeableConcept | snomed-ct:1259237005 Recurrent malignant neoplasm | `value` |  |
| `recurrenceOrSecondPrimary` | CodeableConcept | snomed-ct:314954002 Local recurrence of malignant neoplasm of lung | `value` |  |
| `recurrenceOrSecondPrimary` | CodeableConcept | snomed-ct:399409002 Distant metastasis present | `value` |  |
| `recurrenceOrSecondPrimary` | CodeableConcept | snomed-ct:878806005 Second primary cancer | `value` |  |
| `recurrenceOrSecondPrimary` | CodeableConcept | kdl:SD150103 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `rehabilitationAndSocialCounselling` | CodeableConcept | snomed-ct:171001002 Benefits counseling | `value` |  |
| `rehabilitationAndSocialCounselling` | CodeableConcept | snomed-ct:410606002 Social service procedure | `value` |  |
| `rehabilitationAndSocialCounselling` | CodeableConcept | kdl:AM190203 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `rehabilitationAndSocialCounselling` | CodeableConcept | snomed-ct:308440001 Referral to social worker | `value` |  |
| `rehabilitationAndSocialCounselling` | CodeableConcept | snomed-ct:410082002 Rehabilitation therapy education | `value` |  |
| `rehabilitationAndSocialCounselling` | CodeableConcept | snomed-ct:223433009 Benefits education | `value` |  |
| `rehabilitationMeasure` | CodeableConcept | snomed-ct:52052004 Rehabilitation therapy | `value` |  |
| `rehabilitationMeasure` | CodeableConcept | snomed-ct:307374004 Referral to rehabilitation service | `value` |  |
| `rehabilitationMeasure` | CodeableConcept | icd-10-gm:Z50.9 Rehabilitationsmaßnahme, nicht näher bezeichnet | `value` |  |
| `rehabilitationMeasure` | CodeableConcept | kdl:AM010201 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `rehabilitationMeasure` | CodeableConcept | snomed-ct:413743008 Cancer rehabilitation and readaption | `value` |  |
| `rehabilitationMeasure` | CodeableConcept | snomed-ct:15081005 Pulmonary rehabilitation | `value` |  |
| `smokingStatus` | CodeableConcept | snomed-ct:266919005 Never smoked tobacco | `value` |  |
| `smokingStatus` | CodeableConcept | snomed-ct:8517006 Ex-smoker | `value` |  |
| `smokingStatus` | CodeableConcept | snomed-ct:77176002 Smoker | `value` |  |
| `smokingStatus` | CodeableConcept | snomed-ct:428041000124106 Occasional tobacco smoker | `value` |  |
| `smokingStatus` | CodeableConcept | snomed-ct:722499006 Electronic cigarette user | `value` |  |
| `smokingStatus` | CodeableConcept | snomed-ct:43381005 Passive smoker | `value` |  |
| `smokingStatus` | CodeableConcept | snomed-ct:266927001 Tobacco smoking consumption unknown | `value` |  |
| `structuredFollowUpPlan` | boolean | kdl:SD150101 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `structuredFollowUpPlan` | boolean | snomed-ct:736252007 Cancer care plan | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `survivorshipCarePlan` | Reference | loinc:74156-1 Oncology Plan of Care and Summary Note | `document-class` |  |
| `survivorshipCarePlan` | Reference | kdl:SD150101 | `document-class` |  |
| `tobaccoCessationCounselling` | CodeableConcept | snomed-ct:710081004 Smoking cessation therapy | `value` |  |
| `tobaccoCessationCounselling` | CodeableConcept | snomed-ct:225323000 Smoking cessation education | `value` |  |
| `tobaccoCessationCounselling` | CodeableConcept | snomed-ct:702388001 Tobacco use cessation education | `value` |  |
| `tobaccoCessationCounselling` | CodeableConcept | snomed-ct:151159008 Nicotine replacement therapy | `value` | semantischer Tag unbekannt |
| `tobaccoCessationCounselling` | CodeableConcept | snomed-ct:719591006 Varenicline therapy | `value` |  |
| `tobaccoCessationCounselling` | CodeableConcept | snomed-ct:719509001 Bupropion therapy | `value` |  |
| `tobaccoCessationCounselling` | CodeableConcept | snomed-ct:771155005 Brief intervention for smoking cessation | `value` |  |
| `tobaccoCessationCounselling` | CodeableConcept | snomed-ct:395700008 Referral to smoking cessation advisor | `value` |  |

**Phase `surveillance`**

| Element | Datentyp | Coding | Rolle | Hinweis |
| --- | --- | --- | --- | --- |
| `adverseEventCtcaeGrade` | CodeableConcept | snomed-ct:255604002 Mild | `value` |  |
| `adverseEventCtcaeGrade` | CodeableConcept | snomed-ct:6736007 Moderate severity | `value` |  |
| `adverseEventCtcaeGrade` | CodeableConcept | snomed-ct:24484000 Severe | `value` |  |
| `adverseEventCtcaeGrade` | CodeableConcept | snomed-ct:442452003 Life threatening severity | `value` |  |
| `adverseEventCtcaeGrade` | CodeableConcept | snomed-ct:399166001 Fatal | `value` |  |
| `brainMriUnderTherapy` | dateTime | loinc:24590-2 MR Brain | `concept` |  |
| `brainMriUnderTherapy` | dateTime | snomed-ct:241601008 MRI of head | `concept` |  |
| `brainMriUnderTherapy` | dateTime | ops:3-800 Native Magnetresonanztomographie des Schädels | `concept` |  |
| `brainMriUnderTherapy` | dateTime | ops:3-820 Magnetresonanztomographie des Schädels mit Kontrastmittel | `concept` |  |
| `brainMriUnderTherapy` | dateTime | kdl:DG020107 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `consultationModality` | code | snomed-ct:1269515004 Face to face consultation with patient | `value` |  |
| `consultationModality` | code | snomed-ct:719410009 Consultation via video conference | `value` |  |
| `consultationModality` | code | snomed-ct:386472008 Telephone consultation | `value` |  |
| `earlyPalliativeReferral` | boolean | snomed-ct:103735009 Palliative care | `concept` |  |
| `ecogPerformanceStatusSurveillance` | integer | loinc:89262-0 ECOG Performance Status [Interpretation] | `concept` |  |
| `ecogPerformanceStatusSurveillance` | integer | snomed-ct:423740007 ECOG performance status | `concept` |  |
| `immuneRelatedAdverseEvent` | CodeableConcept | snomed-ct:62014003 Adverse reaction to drug | `value` |  |
| `immuneRelatedAdverseEvent` | CodeableConcept | snomed-ct:427046006 Drug-induced pneumonitis | `value` |  |
| `immuneRelatedAdverseEvent` | CodeableConcept | snomed-ct:235876009 Drug-induced hepatitis | `value` |  |
| `immuneRelatedAdverseEvent` | CodeableConcept | snomed-ct:1345085000 Immune checkpoint inhibitor therapy induced enterocolitis | `value` |  |
| `immuneRelatedAdverseEvent` | CodeableConcept | snomed-ct:237539004 Drug-induced thyroiditis | `value` |  |
| `immuneRelatedAdverseEvent` | CodeableConcept | snomed-ct:28926001 Eruption caused by drug | `value` |  |
| `immuneRelatedAdverseEvent` | CodeableConcept | snomed-ct:1360081003 Immunotherapy induced hypophysitis | `value` |  |
| `immuneRelatedAdverseEvent` | CodeableConcept | snomed-ct:72527006 Myocarditis caused by drug | `value` |  |
| `immuneRelatedAdverseEvent` | CodeableConcept | snomed-ct:439990003 Drug-induced tubulointerstitial nephritis | `value` |  |
| `laboratoryPanelSurveillance` | CodeableConcept | snomed-ct:15220000 Laboratory test | `concept` | Ausnahme im Skript |
| `laboratoryPanelSurveillance` | CodeableConcept | loinc:11502-2 Laboratory report | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `laboratoryPanelSurveillance` | CodeableConcept | kdl:LB120107 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `molecularResistanceFinding` | CodeableConcept | loinc:21665-5 EGFR gene mutations found [Identifier] in Blood or Tissue by Targeted gene mutation analysis Nominal | `concept` |  |
| `molecularResistanceFinding` | CodeableConcept | loinc:69548-6 Genetic variant assessment | `concept` |  |
| `molecularResistanceFinding` | CodeableConcept | snomed-ct:124975008 Somatic mutation | `value` |  |
| `molecularResistanceFinding` | CodeableConcept | kdl:PT130102 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `molecularRetestingCtdna` | CodeableConcept | loinc:107453-3 Circulating tumor DNA [Interpretation] Narrative | `concept` |  |
| `molecularRetestingCtdna` | CodeableConcept | snomed-ct:405825005 Molecular genetic test | `concept` | Ausnahme im Skript |
| `molecularRetestingCtdna` | CodeableConcept | kdl:PT130102 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `patientReportedSymptomWeb` | CodeableConcept | loinc:89194-5 Patient reported outcome measure score | `concept` | Ausnahme im Skript |
| `patientReportedSymptomWeb` | CodeableConcept | snomed-ct:840297006 Assessment of patient reported outcome measures | `concept` | Ausnahme im Skript |
| `postInductionEvaluationDate` | dateTime | snomed-ct:390906007 Follow-up encounter | `encounter-type` | Ausnahme im Skript |
| `qolEortcQlqC30` | decimal | snomed-ct:709503007 Assessment of quality of life | `concept` |  |
| `recistResponse` | code | snomed-ct:260415000 Not detected | `value` |  |
| `recistResponse` | code | snomed-ct:268910001 Patient's condition improved | `value` |  |
| `recistResponse` | code | snomed-ct:359746009 Patient's condition stable | `value` |  |
| `recistResponse` | code | snomed-ct:271299001 Patient's condition worsened | `value` |  |
| `recistResponse` | code | snomed-ct:709137006 Patient condition undetermined | `value` |  |
| `recistResponse` | code | kdl:SD150103 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `restagingImagingDate` | dateTime | snomed-ct:169069000 CT of chest | `concept` |  |
| `restagingImagingDate` | dateTime | snomed-ct:169070004 CT of abdomen | `concept` |  |
| `restagingImagingDate` | dateTime | snomed-ct:169071000 CT of pelvis | `concept` |  |
| `restagingImagingDate` | dateTime | ops:3-222 Computertomographie des Thorax mit Kontrastmittel | `concept` |  |
| `restagingImagingDate` | dateTime | ops:3-225 Computertomographie des Abdomens mit Kontrastmittel | `concept` |  |
| `restagingImagingDate` | dateTime | ops:3-226 Computertomographie des Beckens mit Kontrastmittel | `concept` |  |
| `restagingImagingDate` | dateTime | ops:3-202 Native Computertomographie des Thorax | `concept` |  |
| `restagingImagingDate` | dateTime | ops:3-207 Native Computertomographie des Abdomens | `concept` |  |
| `restagingImagingDate` | dateTime | ops:3-206 Native Computertomographie des Beckens | `concept` |  |
| `restagingImagingDate` | dateTime | kdl:DG020103 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `structuredSurveillancePlan` | boolean | kdl:SD150101 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `structuredSurveillancePlan` | boolean | snomed-ct:736252007 Cancer care plan | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `surveillanceVisit` | dateTime | snomed-ct:390906007 Follow-up encounter | `encounter-type` | Ausnahme im Skript |
| `surveillanceVisit` | dateTime | snomed-ct:84100007 History taking | `concept` |  |
| `surveillanceVisit` | dateTime | snomed-ct:5880005 Physical examination | `concept` |  |
| `systemicTherapyRegimen` | CodeableConcept | atc:L01FF02 pembrolizumab | `value` |  |
| `systemicTherapyRegimen` | CodeableConcept | atc:L01FF05 atezolizumab | `value` |  |
| `systemicTherapyRegimen` | CodeableConcept | atc:L01FF03 durvalumab | `value` |  |
| `systemicTherapyRegimen` | CodeableConcept | atc:L01EB03 afatinib | `value` |  |
| `systemicTherapyRegimen` | CodeableConcept | atc:L01EB04 osimertinib | `value` |  |
| `systemicTherapyRegimen` | CodeableConcept | atc:L01ED03 alectinib | `value` |  |
| `systemicTherapyRegimen` | CodeableConcept | atc:L01CD01 paclitaxel | `value` |  |
| `systemicTherapyRegimen` | CodeableConcept | atc:L01XA02 carboplatin | `value` |  |
| `systemicTherapyRegimen` | CodeableConcept | atc:L01CB01 etoposide | `value` |  |
| `systemicTherapyRegimen` | CodeableConcept | atc:L01FX33 tarlatamab | `value` |  |
| `weightChangePercent` | decimal | snomed-ct:248349002 Percentage weight loss | `concept` |  |

**Phase `palliative`**

| Element | Datentyp | Coding | Rolle | Hinweis |
| --- | --- | --- | --- | --- |
| `advanceCarePlanning` | boolean | snomed-ct:713603004 Advance care planning | `concept` |  |
| `advanceDirectiveDocument` | Reference | snomed-ct:371538006 Advance directive report | `document-class` | Ausnahme im Skript |
| `advanceDirectiveDocument` | Reference | loinc:42348-3 Advance Healthcare Directives | `document-class` | Ausnahme im Skript |
| `advanceDirectiveDocument` | Reference | kdl:AM160104 | `document-class` |  |
| `advanceDirectiveDocument` | Reference | kdl:AM160103 | `document-class` |  |
| `anxietyHadsScore` | integer | snomed-ct:401319005 HAD scale: anxiety score | `concept` |  |
| `caregiverBurden` | CodeableConcept | local-no-standard-binding:CAREPAL Multidimensionaler CAREPAL-Fragebogen | `value` |  |
| `caregiverBurden` | CodeableConcept | local-no-standard-binding:HPS-DEGAM Häusliche Pflegeskala (HPS) | `value` |  |
| `caregiverBurden` | CodeableConcept | local-no-standard-binding:ZBI Zarit Burden Interview (dt. Version G-ZBI; Kurzformen ZBI-1/ZBI-7) | `value` |  |
| `complexityLevel` | code | local-no-standard-binding:low niedrig | `value` |  |
| `complexityLevel` | code | local-no-standard-binding:medium mittel | `value` |  |
| `complexityLevel` | code | local-no-standard-binding:high hoch | `value` |  |
| `complexityLevel` | code | kdl:SD110105 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `dyingPhaseDiagnosed` | boolean | snomed-ct:399069006 Dying process | `concept` |  |
| `dyspneaIntensityNrs` | integer | snomed-ct:267036007 Dyspnea | `concept` |  |
| `dyspneaIntensityNrs` | integer | icf:b440 | `concept` |  |
| `functionalStatus` | CodeableConcept | loinc:89262-0 ECOG Performance Status [Interpretation] | `concept` |  |
| `functionalStatus` | CodeableConcept | snomed-ct:423740007 ECOG performance status | `concept` |  |
| `functionalStatus` | CodeableConcept | snomed-ct:761869008 KPS (Karnofsky Performance Status) score | `concept` |  |
| `functionalStatus` | CodeableConcept | loinc:89243-0 Karnofsky Performance Status score | `concept` |  |
| `functionalStatus` | CodeableConcept | snomed-ct:725594005 Barthel Index of Activities of Daily Living score | `concept` |  |
| `functionalStatus` | CodeableConcept | icf:d4 | `concept` | Ausnahme im Skript |
| `functionalStatus` | CodeableConcept | icf:d5 | `concept` | Ausnahme im Skript |
| `functionalStatus` | CodeableConcept | loinc:96761-2 Total score Barthel Index | `concept` |  |
| `illnessPhase` | code | local-no-standard-binding:stable stabil | `value` |  |
| `illnessPhase` | code | local-no-standard-binding:unstable instabil | `value` |  |
| `illnessPhase` | code | local-no-standard-binding:deteriorating verschlechternd | `value` |  |
| `illnessPhase` | code | local-no-standard-binding:dying sterbend (terminal) | `value` |  |
| `illnessPhase` | code | kdl:SD110105 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `opioidDailyOmme` | Quantity | atc:N02A OPIOIDS | `concept` |  |
| `painIntensityNrs` | integer | loinc:72514-3 Pain severity - 0-10 verbal numeric rating [Score] - Reported | `concept` | Ausnahme im Skript |
| `painIntensityNrs` | integer | kdl:VL010103 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `painIntensityNrs` | integer | icf:b280 | `concept` |  |
| `painIntensityNrs` | integer | snomed-ct:1284857008 Numeric Pain Rating Scale score | `concept` |  |
| `painType` | code | snomed-ct:735644008 Chronic nociceptive pain | `value` |  |
| `painType` | code | snomed-ct:247398009 Neuropathic pain | `value` |  |
| `palliativeCareTier` | code | local-no-standard-binding:PBP Palliativmed. Basisversorgung | `value` |  |
| `palliativeCareTier` | code | local-no-standard-binding:APV Allgemeine Palliativversorgung | `value` |  |
| `palliativeCareTier` | code | local-no-standard-binding:SPV Spezialisierte Palliativversorgung | `value` |  |
| `palliativeCareTier` | code | kdl:SD110105 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `palliativeCareTier` | code | icd-10-gm:Z51.5 Palliativbehandlung | `reason` | Ausnahme im Skript |
| `phq9DepressionScore` | integer | loinc:44261-6 Patient Health Questionnaire 9 item (PHQ-9) total score [Reported] | `concept` | Ausnahme im Skript |
| `qualityOfLifeScore` | integer | snomed-ct:709503007 Assessment of quality of life | `concept` |  |
| `spiritualNeedsAssessment` | boolean | snomed-ct:105408001 Spiritual assessment | `concept` |  |
| `symptomAssessmentInstrument` | CodeableConcept | local-no-standard-binding:MIDOS2 Minimales Dokumentationssystem 2 | `value` |  |
| `symptomAssessmentInstrument` | CodeableConcept | snomed-ct:718975008 Integrated Palliative care Outcome Scale Patient Version (1 week recall period) | `value` | Ausnahme im Skript; SNOMED assessment scale als Wert |
| `symptomAssessmentInstrument` | CodeableConcept | snomed-ct:451021004 Edmonton Symptom Assessment System | `value` | Ausnahme im Skript; SNOMED assessment scale als Wert |
| `symptomAssessmentInstrument` | CodeableConcept | snomed-ct:718973001 Integrated Palliative care Outcome Scale Patient Version (3 day recall period) | `value` | Ausnahme im Skript; SNOMED assessment scale als Wert |
| `treatmentDecisionDocumentation` | Reference | kdl:VL040309 | `document-class` |  |
| `treatmentDecisionDocumentation` | Reference | loinc:18776-5 Plan of Care Note | `document-class` |  |
| `treatmentDecisionDocumentation` | Reference | snomed-ct:734163000 Care plan | `document-class` |  |
| `wishToDie` | boolean | snomed-ct:225876004 Wanting to die | `concept` |  |

**Phase `primarycare`**

| Element | Datentyp | Coding | Rolle | Hinweis |
| --- | --- | --- | --- | --- |
| `acuteIntercurrentIllness` | CodeableConcept | snomed-ct:88472004 Intercurrent disease | `value` |  |
| `acuteIntercurrentIllness` | CodeableConcept | snomed-ct:2704003 Acute disease | `value` |  |
| `acuteIntercurrentIllness` | CodeableConcept | snomed-ct:195647007 Acute respiratory infections | `value` |  |
| `administrativeGender` | code | snomed-ct:263495000 Gender | `concept` |  |
| `administrativeGender` | code | loinc:107454-1 Administrative gender | `concept` |  |
| `birthYear` | date | snomed-ct:184099003 Date of birth | `concept` |  |
| `birthYear` | date | loinc:21112-8 Birth date | `concept` |  |
| `birthYear` | date | loinc:80904-6 Birth year | `concept` |  |
| `bodyMassIndex` | decimal | loinc:39156-5 Body mass index (BMI) [Ratio] | `concept` |  |
| `bodyMassIndex` | decimal | snomed-ct:60621009 Body mass index | `concept` |  |
| `cancerDiagnosis` | CodeableConcept | icd-10-gm:C34.9 Bösartige Neubildung: Bronchus oder Lunge, nicht näher bezeichnet | `value` |  |
| `cancerDiagnosis` | CodeableConcept | icd-10-gm:C34 Bösartige Neubildung der Bronchien und der Lunge | `value` |  |
| `cancerDiagnosis` | CodeableConcept | snomed-ct:93880001 Primary malignant neoplasm of lung | `value` |  |
| `cancerDiagnosis` | CodeableConcept | icd-10-gm:Z85.1 Bösartige Neubildung der Trachea, der Bronchien oder der Lunge in der Eigenanamnese | `value` |  |
| `cancerTreatmentHistory` | CodeableConcept | snomed-ct:173171007 Lobectomy of lung | `value` |  |
| `cancerTreatmentHistory` | CodeableConcept | snomed-ct:1287742003 Radiotherapy | `value` |  |
| `cancerTreatmentHistory` | CodeableConcept | snomed-ct:367336001 Chemotherapy | `value` |  |
| `cancerTreatmentHistory` | CodeableConcept | snomed-ct:870387009 Immune checkpoint inhibitor therapy | `value` |  |
| `cancerTreatmentHistory` | CodeableConcept | snomed-ct:1345242003 Maintenance antineoplastic therapy | `value` |  |
| `cancerTreatmentHistory` | CodeableConcept | snomed-ct:703423002 Combined chemotherapy and radiation therapy | `value` |  |
| `cancerTreatmentHistory` | CodeableConcept | icd-10-gm:Z92.3 Bestrahlung in der Eigenanamnese | `value` |  |
| `cancerTreatmentHistory` | CodeableConcept | icd-10-gm:Z92.4 Größerer operativer Eingriff in der Eigenanamnese, anderenorts nicht klassifiziert | `value` |  |
| `cancerTreatmentHistory` | CodeableConcept | snomed-ct:119746007 Lung excision | `value` |  |
| `cancerTreatmentHistory` | CodeableConcept | snomed-ct:1255831008 Targeted chemotherapy for cancer | `value` |  |
| `cancerTreatmentHistory` | CodeableConcept | icd-10-gm:Z92.6 Zytostatische Chemotherapie wegen bösartiger Neubildung in der Eigenanamnese | `value` |  |
| `coTreatingProviderContact` | Reference | loinc:86744-0 Care team | `concept` |  |
| `coTreatingProviderContact` | Reference | loinc:85847-2 Patient Care team information | `concept` |  |
| `coTreatingProviderContact` | Reference | snomed-ct:223366009 Healthcare professional | `concept` |  |
| `comorbidity` | CodeableConcept | snomed-ct:398192003 Co-morbid conditions | `concept` | Ausnahme im Skript |
| `comorbidity` | CodeableConcept | loinc:75618-9 Comorbid condition | `concept` |  |
| `comorbidity` | CodeableConcept | loinc:11450-4 Problem list - Reported | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `currentMedicationPlan` | Reference | snomed-ct:721912009 Medication summary document | `document-class` |  |
| `currentMedicationPlan` | Reference | snomed-ct:430193006 Medication reconciliation | `concept` |  |
| `currentMedicationPlan` | Reference | loinc:56445-0 Medication summary Document | `document-class` |  |
| `currentMedicationPlan` | Reference | loinc:10160-0 History of Medication use Narrative | `concept` |  |
| `currentMedicationPlan` | Reference | kdl:TH130107 | `document-class` |  |
| `currentMedicationPlan` | Reference | kdl:ED110103 | `document-class` |  |
| `currentTumorStatus` | CodeableConcept | snomed-ct:260415000 Not detected | `value` |  |
| `currentTumorStatus` | CodeableConcept | snomed-ct:268910001 Patient's condition improved | `value` |  |
| `currentTumorStatus` | CodeableConcept | snomed-ct:359746009 Patient's condition stable | `value` |  |
| `currentTumorStatus` | CodeableConcept | snomed-ct:271299001 Patient's condition worsened | `value` |  |
| `currentTumorStatus` | CodeableConcept | snomed-ct:445150007 Surviving free of recurrence of neoplastic disease | `value` |  |
| `currentTumorStatus` | CodeableConcept | snomed-ct:1371415000 Malignant neoplastic disease progression | `value` |  |
| `currentTumorStatus` | CodeableConcept | loinc:21976-6 Cancer outcome status | `concept` |  |
| `currentTumorStatus` | CodeableConcept | loinc:97509-4 Cancer disease progression | `concept` |  |
| `diagnosticReportDocument` | Reference | kdl:DG020103 | `document-class` |  |
| `diagnosticReportDocument` | Reference | kdl:DG020107 | `document-class` |  |
| `diagnosticReportDocument` | Reference | kdl:DG020110 | `document-class` |  |
| `diagnosticReportDocument` | Reference | kdl:DG020109 | `document-class` |  |
| `diagnosticReportDocument` | Reference | kdl:DG020105 | `document-class` |  |
| `diagnosticReportDocument` | Reference | kdl:PT080102 | `document-class` |  |
| `diagnosticReportDocument` | Reference | kdl:DG020111 | `document-class` |  |
| `diagnosticReportDocument` | Reference | kdl:PT260102 | `document-class` |  |
| `dischargeOrVisitReport` | Reference | kdl:ED110112 | `document-class` |  |
| `dischargeOrVisitReport` | Reference | kdl:AD010115 | `document-class` |  |
| `dischargeOrVisitReport` | Reference | kdl:AD010109 | `document-class` |  |
| `dischargeOrVisitReport` | Reference | kdl:AD010110 | `document-class` |  |
| `dischargeOrVisitReport` | Reference | loinc:18842-5 Discharge Summary | `document-class` |  |
| `dischargeOrVisitReport` | Reference | loinc:11488-4 Consult Note | `document-class` |  |
| `dischargeOrVisitReport` | Reference | snomed-ct:373942005 Discharge summary | `document-class` | Ausnahme im Skript |
| `dischargeOrVisitReport` | Reference | kdl:AD010111 | `document-class` |  |
| `historyTakingPrimaryCare` | string | snomed-ct:84100007 History taking | `concept` |  |
| `historyTakingPrimaryCare` | string | loinc:10164-2 History of Present illness Narrative | `concept` |  |
| `historyTakingPrimaryCare` | string | kdl:AU010101 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `historyTakingPrimaryCare` | string | loinc:11329-0 History general Narrative - Reported | `concept` | Ausnahme im Skript |
| `immunizationStatus` | CodeableConcept | snomed-ct:304250009 Immunization status | `concept` | Ausnahme im Skript |
| `immunizationStatus` | CodeableConcept | snomed-ct:425457005 History of vaccination | `concept` | Ausnahme im Skript |
| `immunizationStatus` | CodeableConcept | loinc:87273-9 Immunization Note | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `immunizationStatus` | CodeableConcept | loinc:105580-5 Immunization Certificate | `document-class` | Ausnahme im Skript; Dokumentklasse bei Nicht-Referenz |
| `immunizationStatus` | CodeableConcept | kdl:AM160102 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `laboratoryResultsReport` | Reference | loinc:11502-2 Laboratory report | `document-class` |  |
| `laboratoryResultsReport` | Reference | snomed-ct:4241000179101 Laboratory report | `document-class` |  |
| `laboratoryResultsReport` | Reference | kdl:LB120107 | `document-class` |  |
| `mentalHealthStatus` | CodeableConcept | snomed-ct:391281002 Mental health assessment | `concept` | Ausnahme im Skript |
| `mentalHealthStatus` | CodeableConcept | snomed-ct:363871006 Mental state | `concept` |  |
| `mentalHealthStatus` | CodeableConcept | snomed-ct:704488001 Impairment of psychological status | `value` |  |
| `ongoingSupportiveServices` | CodeableConcept | snomed-ct:91251008 Physical therapy procedure | `value` |  |
| `ongoingSupportiveServices` | CodeableConcept | snomed-ct:84478008 Occupational therapy | `value` |  |
| `ongoingSupportiveServices` | CodeableConcept | snomed-ct:1148679005 Specialist palliative care service | `value` |  |
| `ongoingSupportiveServices` | CodeableConcept | snomed-ct:90817005 Home care by visiting nurse | `value` |  |
| `patientContactMasterData` | string | snomed-ct:184097001 Patient address | `concept` |  |
| `patientContactMasterData` | string | snomed-ct:184103008 Patient telephone number | `concept` |  |
| `patientContactMasterData` | string | snomed-ct:428996008 Language preference | `concept` |  |
| `patientContactMasterData` | string | snomed-ct:184104002 Patient occupation | `concept` |  |
| `patientContactMasterData` | string | loinc:54899-0 Preferred language | `concept` |  |
| `patientGoalsAndPreferences` | string | snomed-ct:1186606009 Patient request observable | `concept` |  |
| `patientGoalsAndPreferences` | string | loinc:61146-7 Goals Narrative | `concept` |  |
| `patientGoalsAndPreferences` | string | loinc:75773-2 Goals, preferences, and priorities for medical treatment Narrative - Reported | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `patientName` | string | snomed-ct:371484003 Patient name | `concept` |  |
| `patientName` | string | loinc:54125-0 Patient name | `concept` |  |
| `plannedFollowUpAppointment` | dateTime | snomed-ct:1156892006 Scheduling of follow up appointment | `concept` |  |
| `psychoOncologyContact` | CodeableConcept | snomed-ct:428997004 Psychosocial counseling about cancer | `value` |  |
| `psychoOncologyContact` | CodeableConcept | snomed-ct:171022008 Psychological counseling | `value` |  |
| `psychoOncologyContact` | CodeableConcept | snomed-ct:413736002 Cancer emotional and psychosocial support and education | `value` |  |
| `reasonForEncounter` | CodeableConcept | snomed-ct:1269489004 Chief complaint | `concept` |  |
| `reasonForEncounter` | CodeableConcept | loinc:29298-7 Reason for visit | `concept` |  |
| `reasonForEncounter` | CodeableConcept | loinc:46239-0 Chief complaint+Reason for visit Narrative | `concept` |  |
| `recommendationsForPrimaryCare` | string | snomed-ct:427272008 Recommendation to physician | `concept` |  |
| `recommendationsForPrimaryCare` | string | loinc:18776-5 Plan of Care Note | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `referralOrder` | Reference | snomed-ct:3457005 Patient referral | `concept` |  |
| `referralOrder` | Reference | loinc:57133-1 Referral Note | `document-class` |  |
| `referralOrder` | Reference | loinc:42349-1 Reason for referral (narrative) | `concept` |  |
| `referralOrder` | Reference | kdl:AU050102 | `document-class` |  |
| `referralOrder` | Reference | kdl:AU050101 | `document-class` |  |
| `referralOrder` | Reference | kdl:AM160301 | `document-class` |  |
| `responsiblePrimaryCarePhysician` | Reference | snomed-ct:446050000 Primary care physician | `concept` |  |
| `riskFactorAndAlert` | CodeableConcept | snomed-ct:80943009 Risk factor | `concept` | Ausnahme im Skript; SNOMED qualifier value als Konzept |
| `riskFactorAndAlert` | CodeableConcept | snomed-ct:609328004 Allergic disposition | `value` |  |
| `riskFactorAndAlert` | CodeableConcept | snomed-ct:64779008 Blood coagulation disorder | `value` |  |
| `riskFactorAndAlert` | CodeableConcept | loinc:8658-7 History of Allergies | `concept` |  |
| `riskFactorAndAlert` | CodeableConcept | icd-10-gm:Z88.9 Allergie gegenüber nicht näher bezeichneten Arzneimitteln, Drogen oder biologisch aktiven Substanzen in der Eigenanamnese | `value` |  |
| `riskFactorAndAlert` | CodeableConcept | icd-10-gm:Z91.0 Allergie, ausgenommen Allergie gegenüber Arzneimitteln, Drogen oder biologisch aktiven Substanzen, in der Eigenanamnese | `value` |  |
| `riskFactorAndAlert` | CodeableConcept | icd-10-gm:D68.9 Koagulopathie, nicht näher bezeichnet | `value` |  |
| `socialSituation` | CodeableConcept | snomed-ct:160476009 Social / personal history observable | `concept` |  |
| `socialSituation` | CodeableConcept | snomed-ct:224130005 Household composition | `concept` |  |
| `socialSituation` | CodeableConcept | snomed-ct:160734000 Lives in nursing home | `value` |  |
| `socialSituation` | CodeableConcept | snomed-ct:224362002 Employment status | `concept` |  |
| `socialSituation` | CodeableConcept | snomed-ct:301887005 Needs assistance at home | `value` |  |
| `socialSituation` | CodeableConcept | snomed-ct:184156005 Has a caregiver | `value` |  |
| `socialSituation` | CodeableConcept | loinc:29762-2 Social history note | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `socialSituation` | CodeableConcept | icd-10-gm:Z74.9 Problem mit Bezug auf Pflegebedürftigkeit, nicht näher bezeichnet | `value` |  |
| `socialSituation` | CodeableConcept | icd-10-gm:Z60 Kontaktanlässe mit Bezug auf die soziale Umgebung | `value` |  |
| `socialSituation` | CodeableConcept | icd-10-gm:Z63 Andere Kontaktanlässe mit Bezug auf den engeren Familienkreis | `value` |  |
| `socialSituation` | CodeableConcept | icd-10-gm:Z56 Kontaktanlässe mit Bezug auf das Berufsleben | `value` |  |
| `standardizedAssessmentScore` | integer | snomed-ct:718366000 Beck Depression Inventory II score | `concept` |  |
| `standardizedAssessmentScore` | integer | snomed-ct:273306008 Beck depression inventory | `concept` |  |
| `standardizedAssessmentScore` | integer | loinc:89209-1 Beck Depression Inventory II total score [BDI] | `concept` |  |
| `tnmStage` | CodeableConcept | snomed-ct:399537006 Clinical TNM stage grouping | `concept` |  |
| `tnmStage` | CodeableConcept | snomed-ct:399588009 Pathologic TNM stage grouping | `concept` |  |
| `tnmStage` | CodeableConcept | snomed-ct:399390009 TNM stage grouping | `concept` |  |
| `tnmStage` | CodeableConcept | loinc:21908-9 Stage group.clinical Cancer | `concept` |  |
| `tnmStage` | CodeableConcept | loinc:21902-2 Stage group.pathology Cancer | `concept` |  |
| `tnmStage` | CodeableConcept | loinc:21917-0 Version used [Identifier] TNM classification | `concept` |  |
| `treatmentIntent` | code | snomed-ct:373808002 Curative - procedure intent | `value` |  |
| `treatmentIntent` | code | snomed-ct:363676003 Palliative intent | `value` |  |
| `treatmentSideEffectOrComplication` | CodeableConcept | snomed-ct:62014003 Adverse reaction to drug | `value` |  |
| `treatmentSideEffectOrComplication` | CodeableConcept | snomed-ct:281647001 Adverse reaction | `value` |  |
| `treatmentSideEffectOrComplication` | CodeableConcept | icd-10-gm:T66 Nicht näher bezeichnete Schäden durch Strahlung | `value` |  |
| `treatmentSideEffectOrComplication` | CodeableConcept | snomed-ct:373865001 Cancer treatment related morbidity | `value` |  |
| `treatmentSideEffectOrComplication` | CodeableConcept | snomed-ct:18846006 Chemotherapy-induced nausea and vomiting | `value` |  |
| `treatmentSideEffectOrComplication` | CodeableConcept | icd-10-gm:T88.7 Nicht näher bezeichnete unerwünschte Nebenwirkung eines Arzneimittels oder einer Droge | `value` |  |
| `treatmentSideEffectOrComplication` | CodeableConcept | icd-10-gm:J70.0 Akute Lungenbeteiligung bei Strahleneinwirkung | `value` |  |
| `treatmentSideEffectOrComplication` | CodeableConcept | icd-10-gm:J70.4 Arzneimittelinduzierte interstitielle Lungenkrankheit, nicht näher bezeichnet | `value` |  |
| `treatmentStatus` | code | local-no-standard-binding:ongoing Therapie laufend | `value` |  |
| `treatmentStatus` | code | local-no-standard-binding:maintenance Erhaltungstherapie laufend | `value` |  |
| `treatmentStatus` | code | local-no-standard-binding:completed Therapie abgeschlossen | `value` |  |
| `treatmentStatus` | code | local-no-standard-binding:treatment-free therapiefrei / Beobachtung | `value` |  |
| `tumorBoardDecision` | string | kdl:SD150103 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `tumorBoardDecision` | string | loinc:85231-9 Tumor Board Note | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `tumorBoardDecision` | string | snomed-ct:399414003 Multidisciplinary care conference for cancer care planning | `concept` |  |
| `tumorHistology` | CodeableConcept | icd-o-3:8140/3 | `value` |  |
| `tumorHistology` | CodeableConcept | icd-o-3:8070/3 | `value` |  |
| `tumorHistology` | CodeableConcept | icd-o-3:8046/3 | `value` |  |
| `tumorHistology` | CodeableConcept | icd-o-3:8041/3 | `value` |  |
| `tumorHistology` | CodeableConcept | icd-o-3:8012/3 | `value` |  |
| `tumorHistology` | CodeableConcept | snomed-ct:911750741000004104 Histologic type of primary malignant neoplasm of lung | `concept` |  |
| `tumorHistology` | CodeableConcept | loinc:59847-4 Histology and Behavior ICD-O-3 Cancer | `concept` |  |
| `tumorHistology` | CodeableConcept | kdl:PT080102 | `document-class` | Dokumentklasse bei Nicht-Referenz |
| `tumorLocalisation` | CodeableConcept | snomed-ct:399687005 Anatomic location of primary malignant neoplasm | `concept` |  |
| `tumorLocalisation` | CodeableConcept | icd-o-3:C34.1 | `value` |  |
| `tumorLocalisation` | CodeableConcept | icd-o-3:C34.2 | `value` |  |
| `tumorLocalisation` | CodeableConcept | icd-o-3:C34.3 | `value` |  |
| `tumorLocalisation` | CodeableConcept | icd-o-3:C34.0 | `value` |  |
| `tumorLocalisation` | CodeableConcept | icd-o-3:C34.8 | `value` |  |
| `tumorLocalisation` | CodeableConcept | icd-o-3:C34.9 | `value` |  |
| `tumorLocalisation` | CodeableConcept | loinc:21855-2 Primary site Cancer | `concept` |  |
| `workIncapacityCertificate` | Period | snomed-ct:160910001 Unfit for work | `concept` |  |
| `workIncapacityCertificate` | Period | kdl:AD020101 | `document-class` | Dokumentklasse bei Nicht-Referenz |

## 3 Rückmeldung

Bitte je Zeile „☐“ durch „☑“ (passt) oder eine kurze Korrektur ersetzen, z. B. „→ value“. Umsetzung nach Freigabe mit Eintrag im Audit-Log.
