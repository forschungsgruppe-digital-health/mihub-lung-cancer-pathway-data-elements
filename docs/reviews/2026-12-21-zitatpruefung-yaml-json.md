# Zitatprüfung in YAML- und JSON-Texten (2026-12-21)

> Bestandsaufnahme nach der Erweiterung von `scripts/check-license-privacy.py` um die Warnung
> „Zitat? (Text in YAML/JSON)“ (Issue #43, Audit-Log §30.2). Die Treffer sind maschinell gefunden und
> nur gruppenweise gesichtet; sie sind **nicht** als geprüft in der Baseline gespeichert. Die
> vollständige Liste erzeugt `python scripts/check-license-privacy.py --json <datei>`.

## Ergebnis

252 Treffer in 76 Dateien. Die Erkennung meldet Passagen ab sechs Wörtern in Anführungszeichen;
LOINC-Langnamen mit `[Eigenschaft]`, SNOMED-FSN mit Semantic Tag, Anzeigetexte von Codings,
`quote` der eigenen Erhebung und Namensfelder (`source`, `title`, `path` u. a.) sind ausgenommen.
Gegenprobe: Alle 6 am 2026-12-21 ersetzten Stellen aus openEHR und Lung-RADS werden in der alten
Fassung erkannt.

| Gruppe | Sichtung | Einordnung |
| --- | --- | --- |
| Namen von Codes, Fragen und Antworten (LOINC, SNOMED CT, ICF, ICD-10-GM, KDL, Archetyp-Elemente, ACR-LCSR-Felder) | Mehrheit der Treffer | zulässig als Bezeichnung; ECOG-Antworttexte sind LOINC-Antworten (LA9622-7 bis LA9626-8, `NOTICE.md` §3) |
| Aussagen der eigenen Expert:innen-Erhebung in `issues` (z. B. Hausarzt-Rückmeldungen) | wenige | eigene Quelle, zulässig |
| eigene Formulierungen in Anführungszeichen (Vorschläge, Wertelisten) | einige | zulässig |
| Sätze aus Leitlinien (Onkopedia NSCLC/SCLC) | 7 Passagen, je in `05-onkopedia-nsclc-sclc.json` und `kandidaten.json` | **Zitat**, gegen die Regel in `CONTRIBUTING.md` |
| Sätze aus Gesetzen, Richtlinien und Spezifikationen (LuKrFrühErkV, KFE-RL, Tragende Gründe des G-BA, oBDS, BÄK-Vorgaben) | Screening-Entwürfe, Prüfprotokoll, einzelne Elemente | **Zitat**; amtliche Werke sind urheberrechtlich frei (§ 5 UrhG), die Regel schließt Gesetze aber ausdrücklich ein |
| Definitionen und Sätze aus ACR (Lung-RADS, LCSR), NCIt, DICOM, HL7 FHIR | Screening-Entwürfe, Prüfprotokoll | **Zitat**; NCIt CC BY 4.0, DICOM und FHIR frei nutzbar, ACR ohne geklärte Lizenz |

Im Katalog (`elements/`) stehen keine Sätze aus Leitlinien; die Treffer dort sind Namen, eigene
Texte, Aussagen der eigenen Erhebung und eine Passage aus der oBDS-Feldbeschreibung
(`prophylacticCranialIrradiationStatus`).

## Treffer je Datei

| Datei | Treffer |
| --- | --- |
| `docs/screening/pruefprotokoll.json` | 126 |
| `docs/reviews/2026-12-03-quellen-extraktion/kandidaten.json` | 11 |
| `docs/reviews/2026-12-03-quellen-extraktion/05-onkopedia-nsclc-sclc.json` | 8 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/ergaenzungen/follow-up/ecogPerformanceStatus.yaml` | 5 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/ergaenzungen/surveillance/ecogPerformanceStatusSurveillance.yaml` | 5 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/diagnostics/ecogPerformanceStatusDiagnostics.yaml` | 5 |
| `elements/follow-up/ecogPerformanceStatus.yaml` | 5 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/ergaenzungen/palliative/dyspneaIntensityNrs.yaml` | 3 |
| `docs/screening/entwuerfe/incidentalFinding.yaml` | 3 |
| `elements/palliative/dyspneaIntensityNrs.yaml` | 3 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/diagnostics/sclcDiseaseExtent.yaml` | 2 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/palliative/anxietyScreening.yaml` | 2 |
| `docs/screening/entwuerfe/cigarettesPerDayInPeriod.yaml` | 2 |
| `docs/screening/entwuerfe/eligibilityProfileReviewDueDate.yaml` | 2 |
| `docs/screening/entwuerfe/ldctReferral.yaml` | 2 |
| `docs/screening/entwuerfe/medicalSuitabilityProfile.yaml` | 2 |
| `docs/screening/entwuerfe/participationDecision.yaml` | 2 |
| `docs/screening/entwuerfe/pulmonaryNoduleFinding.yaml` | 2 |
| `docs/screening/entwuerfe/resultTransmissionConsentReferrer.yaml` | 2 |
| `docs/screening/entwuerfe/structuredScreeningReport.yaml` | 2 |
| `elements/follow-up/survivorshipCarePlan.yaml` | 2 |
| `elements/surveillance/ecogPerformanceStatusSurveillance.yaml` | 2 |
| `docs/reviews/2026-12-03-quellen-extraktion/02-s3-lungenkarzinom-therapie-nsclc.json` | 1 |
| `docs/reviews/2026-12-03-quellen-extraktion/03-s3-lungenkarzinom-sclc-supportiv.json` | 1 |
| `docs/reviews/2026-12-03-quellen-extraktion/08-europaeisch-international.json` | 1 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/ergaenzungen/follow-up/postTherapyComplication.yaml` | 1 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/ergaenzungen/follow-up/prophylacticCranialIrradiationStatus.yaml` | 1 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/ergaenzungen/follow-up/smokingStatus.yaml` | 1 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/ergaenzungen/primary-care/reasonForEncounter.yaml` | 1 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/ergaenzungen/surveillance/laboratoryPanelSurveillance.yaml` | 1 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/ergaenzungen/surveillance/qolEortcQlqC30.yaml` | 1 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/ergaenzungen/surveillance/recistResponse.yaml` | 1 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/diagnostics/distantMetastasisSite.yaml` | 1 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/diagnostics/mediastinalNodalDiseasePattern.yaml` | 1 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/diagnostics/pdl1ImmuneCellScore.yaml` | 1 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/diagnostics/pdl1TumorProportionScore.yaml` | 1 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/palliative/constipationAssessment.yaml` | 1 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/palliative/depressionScreening.yaml` | 1 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/palliative/fatigueIntensity.yaml` | 1 |
| `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/treatment/oncologicalBaselineScreening.yaml` | 1 |
| `docs/screening/entwuerfe/cigaretteConsumptionPeriod.yaml` | 1 |
| `docs/screening/entwuerfe/clarificationReferral.yaml` | 1 |
| `docs/screening/entwuerfe/eligibilityCheckResult.yaml` | 1 |
| `docs/screening/entwuerfe/eligibilityReport.yaml` | 1 |
| `docs/screening/entwuerfe/emphysemaSeverity.yaml` | 1 |
| `docs/screening/entwuerfe/justifyingIndication.yaml` | 1 |
| `docs/screening/entwuerfe/ldctAcquisitionParameters.yaml` | 1 |
| `docs/screening/entwuerfe/noduleMalignancyProbability.yaml` | 1 |
| `docs/screening/entwuerfe/noduleSizeMeasurement.yaml` | 1 |
| `docs/screening/entwuerfe/noduleVolumeDoublingTime.yaml` | 1 |
| `docs/screening/entwuerfe/otherTobaccoNicotineProductUse.yaml` | 1 |
| `docs/screening/entwuerfe/patientInformationLeafletProvided.yaml` | 1 |
| `docs/screening/entwuerfe/recommendedControlInterval.yaml` | 1 |
| `docs/screening/entwuerfe/recommendedManagement.yaml` | 1 |
| `docs/screening/entwuerfe/screeningInformationConsultation.yaml` | 1 |
| `docs/screening/entwuerfe/smokingInterruptionPeriod.yaml` | 1 |
| `docs/screening/entwuerfe/symptomAndLungCancerCareStatus.yaml` | 1 |
| `docs/screening/entwuerfe/tobaccoCessationOfferScreening.yaml` | 1 |
| `docs/screening/entwuerfe/workupOutcome.yaml` | 1 |
| `elements/follow-up/curativeRecurrencePotential.yaml` | 1 |
| `elements/follow-up/followUpInterval.yaml` | 1 |
| `elements/follow-up/petCtFollowUp.yaml` | 1 |
| `elements/follow-up/postTherapyComplication.yaml` | 1 |
| `elements/follow-up/prophylacticCranialIrradiationStatus.yaml` | 1 |
| `elements/follow-up/smokingStatus.yaml` | 1 |
| `elements/palliative/dyingPhaseDiagnosed.yaml` | 1 |
| `elements/palliative/illnessPhase.yaml` | 1 |
| `elements/palliative/qualityOfLifeScore.yaml` | 1 |
| `elements/palliative/spiritualNeedsAssessment.yaml` | 1 |
| `elements/primary-care/birthYear.yaml` | 1 |
| `elements/primary-care/immunizationStatus.yaml` | 1 |
| `elements/primary-care/mentalHealthStatus.yaml` | 1 |
| `elements/primary-care/reasonForEncounter.yaml` | 1 |
| `elements/primary-care/tumorLocalisation.yaml` | 1 |
| `elements/surveillance/laboratoryPanelSurveillance.yaml` | 1 |
| `elements/surveillance/qolEortcQlqC30.yaml` | 1 |

## Umsetzung (2026-12-21)

Nach Zustimmung der Maintainer:in („Ja, ersetzen“) außerhalb des Katalogs umgesetzt (Audit-Log §30.3):

- **76 Ersetzungen** in 14 Dateien: Sätze aus Onkopedia, oBDS (Schema und XSD-Annotation), Gesetzen
  und Richtlinien (KFE-RL, LuKrFrühErkV, EBM-Leistungslegende, Versicherteninformation),
  S3-LL Lungenkarzinom, Definitionen aus KDL, IHE-D, NCIt, RadLex, ACR Lung-RADS und LCSR, DICOM,
  HL7 (v3, FHIR, EU Imaging, mCODE), OMOP CDM, IHE AIR und openEHR, jeweils durch eigene
  Umschreibung mit der vorhandenen Fundstelle. Zwei Anweisungen im Prüfprotokoll, ein Zitat zu
  „vervollständigen“ bzw. „wörtlich zu zitieren“, sind auf Fundstellen umgestellt.
- **Als geprüft gespeichert** (`.github/license-privacy-baseline.json`, `--write-baseline`): die
  übrigen 178 Treffer, also Namen von Codes, Fragen, Antworten und Datenfeldern, Titel von
  Abschnitten und Dokumenten, Werte von Wertelisten, eigene Formulierungen und Aussagen der eigenen
  Erhebung.
- **Offen, im Katalog** (Zustimmung je Element): `prophylacticCranialIrradiationStatus`, `notes`,
  Satz aus der oBDS-XSD-Annotation. Bleibt als Warnung sichtbar.
