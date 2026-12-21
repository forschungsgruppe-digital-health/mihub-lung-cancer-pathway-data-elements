# Quellen-Extraktion 10-02: Umsetzung der Entscheidungen und zusätzliche Entwürfe

> **Datum:** 2026-12-04
>
> **Grundlage:** [`01-entscheidungen.md`](01-entscheidungen.md) (Grundsatzregeln, Spalte „Umsetzung“ je Frage, Liste der zusätzlichen Entwürfe). Wo `01-entscheidungen.md` von der Empfehlung der Prüfberichte abweicht (r2-1, r3-1), gilt `01-entscheidungen.md`.
>
> **KI-Unterstützung:** Claude Code (Opus 5.5) mit KI-Sub-Agenten; nicht fachlich geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Status:** Entwurf, keine Aufnahme ohne Freigabe je Element (AGENTS.md Regel 1). Geändert wurden nur Dateien unter `docs/reviews/2026-12-03-quellen-extraktion/`; `elements/`, `catalog/`, `schemas/` und `scripts/` sind unverändert.

Dieser Bericht fasst die Umsetzung in den Teilen zusammen und dokumentiert den Integrationsschritt (Verweise, Prüfläufe über alle Entwürfe). Einzelheiten je Element stehen in den Abschnitten „Umsetzung der Entscheidungen“ und „Gegenprüfung der Umsetzung“ der Teilberichte.

**Kürzel der Teile:**

- `r1` … `r5`: Gesamtprüfung je Gruppe, Berichte [`r1.md`](r1.md) bis [`r5.md`](r5.md)
- `e`: Kopien von Bestandselementen, Bericht [`ergaenzungen.md`](ergaenzungen.md)
- `ng1` … `ng5`: zusätzliche Entwürfe, Berichte [`../09-entwuerfe/ng1.md`](../09-entwuerfe/ng1.md) bis [`ng5.md`](../09-entwuerfe/ng5.md)
- `I`: Integrationsschritt (dieser Bericht)

## Zahlen

Neue Entwürfe unter `entwuerfe/neu/` (Vergleich mit dem Stand vor diesem Lauf):

| Ordner | vorher | nachher | geändert | neu | unverändert |
|---|--:|--:|--:|--:|--:|
| `diagnostics` | 46 | 47 | 24 | 2 | 21 |
| `follow-up` | 1 | 6 | 1 | 5 | 0 |
| `palliative` | 46 | 54 | 34 | 8 | 12 |
| `surveillance` | 5 | 7 | 4 | 2 | 1 |
| `treatment` | 63 | 72 | 54 | 9 | 9 |
| **Summe** | **161** | **186** | **117** | **26** | **43** |

- „neu“ sind die 25 zusätzlichen Entwürfe und `histologicGrade`, das von `diagnostics` nach `treatment` verschoben wurde (in `diagnostics` daher 46 − 1 + 2 = 47).
- Alle 186 Entwürfe haben Version 0.1.0 und eine id auf `v0.1`.

Kopien von Bestandselementen unter `entwuerfe/ergaenzungen/`:

| Ordner | vorher | nachher | geändert | neu | unverändert |
|---|--:|--:|--:|--:|--:|
| `follow-up` | 10 | 10 | 7 | 0 | 3 |
| `palliative` | 13 | 13 | 12 | 0 | 1 |
| `primary-care` | 9 | 11 | 6 | 2 | 3 |
| `surveillance` | 8 | 8 | 5 | 0 | 3 |
| **Summe** | **40** | **42** | **30** | **2** | **10** |

- Die 2 neuen Kopien (`treatmentIntent`, `patientGoalsAndPreferences`) sind nur angelegt, weil ihr Verweis auf `advanceCarePlanning` auf die neue id `v0.2` umgestellt wird.
- Geändert oder neu gegenüber dem Stand vor diesem Lauf: 175 Dateien (143 Entwürfe, 32 Kopien).

## Umsetzungsstand je Frage

Status „umgesetzt“ heißt: so umgesetzt, wie die Spalte „Umsetzung“ es verlangt, und in der Gegenprüfung des Teils bestätigt. Offene Bestätigungen für die Freigabe stehen unter „Offen“.

| Frage | Status | Teil |
|---|---|---|
| r1-1 | umgesetzt (zwei Elemente, gleiche Konsistenzregel in `constraints_de`) | r1 |
| r1-2 | umgesetzt (Zahlen nur in `examinedAndInvolvedLymphNodes`) | r1 |
| r1-3 | umgesetzt (zwei Elemente, beide ja/nein/unbekannt) | r1 |
| r1-4 | umgesetzt (9 Resektat-Befunde `isPartOf resectionPathologyReport`, Gegenverweise dort) | r1, ng1 |
| r1-5 | umgesetzt (Regel TNM-Werte) | r1 (pTNM), r2 (cTNM) |
| r1-6 | umgesetzt (code → CodeableConcept, Bindung extensible) | r1 |
| r1-7 | umgesetzt (beide Elemente, Abgrenzung im Hinweis) | r1 |
| r1-8 | umgesetzt (Teilangaben als Komponenten); oBDS 19.2 bei der Freigabe bestätigen | r1 |
| r2-1 | umgesetzt, abweichend von der Empfehlung wie r3-1 b | r2, r3 |
| r2-2 | umgesetzt (Orte nur in `distantMetastasisSite`) | r2, r3 |
| r2-3 | umgesetzt (CodeableConcept, Zeitbezug als Komponente) | r2 |
| r2-4 | umgesetzt (Biopsie in `diagnostics`, Resektat in `treatment`; id von `histologicGrade` geändert) | r2, ng1 |
| r2-5 | umgesetzt (Regel TNM-Werte) | r2 (cTNM), r1 (pTNM) |
| r2-6 | umgesetzt (alle Prozentwerte Quantity mit `%`); Bestand bei Gelegenheit angleichen | r2, r3, r4 |
| r2-7 | umgesetzt; je Element bei der Freigabe bestätigen | r2 |
| r3-1 | umgesetzt (b: `tissueSamplingProcedure` einziges Verfahrens-Element) | r3, r2 |
| r3-2 | umgesetzt (a) | r3, r2 |
| r3-3 | umgesetzt (eigenes Element, `specializes causeOfDeath`) | r3, r5 |
| r3-4 | umgesetzt (Bestrahlung nur in `radiotherapyCourse`) | r3, r4 |
| r3-5 | umgesetzt (`dyspneaEpisodes` wie `breakthroughPain`) | r3, r5 |
| r3-6 | umgesetzt (Verweise statt eigener Codes; 79688008 bleibt für nicht erfasste Obstruktionen) | r3 |
| r3-7 | umgesetzt (b: nicht zur Aufnahme empfohlen; Entwürfe unverändert, in der Freigabe markieren) | r3 |
| r3-8 | umgesetzt (b: required an das MII-ValueSet Vitalstatus) | r3 |
| r3-9 | umgesetzt (a: Status je Meldung) | r3 |
| r4-1 | umgesetzt (Teilangaben an `systemicTherapyRegimenTreatment`) | r4, ng1, e |
| r4-2 | umgesetzt (703423002 aus `systemicTherapySetting` gestrichen) | r4 |
| r4-3 | umgesetzt (G2 bestätigt, `isPartOf radiotherapyCourse`) | r4, e |
| r4-4 | umgesetzt (Sammelelement; Verknüpfung erst nach Freigabe der Einzelelemente) | r4 |
| r4-5 | umgesetzt (bei Bestrahlung nur Anlass und Verweis) | r4 |
| r4-6 | umgesetzt (`extravasationEvent specializes adverseEventCtcaeTreatment`) | r4, ng1, e |
| r4-7 | umgesetzt (zurückgestellt; Entwurf unverändert) | r4 |
| r4-8 | umgesetzt (Zyklenzahl und geplante Dauer als Element; BED10 ableiten) | r4 |
| r4-9 | umgesetzt (`platinumEligibility` eigenständig; `remissionPressureAssessment` nicht aufnehmen) | r4 |
| r4-10 | umgesetzt (G1 erst bei Bearbeitung der jeweiligen Phase) | r4 |
| r4-11 | umgesetzt (0..* mit Hinweis); GLOSSARY §21 braucht eigene Freigabe | r4, r1 |
| r5-1 | umgesetzt (a) | r5 |
| r5-2 | umgesetzt (a); Abgrenzung nach oBDS 20.2 bei der Freigabe bestätigen | r5, r3 |
| r5-3 | umgesetzt (a, `specializes comorbidity`) | r5 |
| r5-4 | umgesetzt (a) | r5 |
| r5-5 | umgesetzt (c: BSC in `goalOfCare`, Verzicht in `reasonForNoAnticancerTreatment`) | r5, r3 |
| r5-6 | umgesetzt (a) | r5 |
| r5-7 | umgesetzt (a) | r5 |
| r5-8 | umgesetzt (`dyingPhaseInformationGiven` b, `oralCare` a) | r5 |
| ergaenzungen-1 | umgesetzt (Entwurf `psychosocialDistressScreening`, `distressThermometerScore` als Teilangabe) | e, ng3 |
| ergaenzungen-2 | umgesetzt (Entwurf `palliativeCareOfferDate` nach G2) | e, ng5, r5 |
| ergaenzungen-3 | umgesetzt (Entwurf `psychoOncologySupportInformation`) | e, ng3 |
| ergaenzungen-4 | umgesetzt (Entwurf `spiritualCareDocumentation`) | e, ng4 |
| ergaenzungen-5 | umgesetzt (Entwürfe `palliativeNeedsAssessment` und `palliativeNeedsAssessmentTreatment`) | e, ng4, ng2 |
| ergaenzungen-6 | umgesetzt (Entwurf `opioidTherapyStatus`; `laxativeProphylaxisWithOpioid` mit `dependsOn`) | e, ng5, r5 |
| ergaenzungen-7 | umgesetzt (c: zurückgestellt) | e |
| ergaenzungen-8 | umgesetzt (c: zurückgestellt) | e, r5 |
| ergaenzungen-9 | umgesetzt (Entwurf `depressionScreening`, `phq9DepressionScore` als Teilangabe) | e, ng4, r5 |
| ergaenzungen-10 | umgesetzt (Entwurf `performanceStatusLimitationCause` nach G2) | e, ng5 |
| ergaenzungen-11 | umgesetzt (a: Entwurf `healthCareProxyPerson`; c: Notfallplan zurückgestellt) | e, ng4, r5 |
| ergaenzungen-12 | umgesetzt (c: zurückgestellt) | e, r2 |
| ergaenzungen-13 | umgesetzt (c: zurückgestellt) | e |
| ergaenzungen-14 | umgesetzt (c: verworfen) | e |
| ergaenzungen-15 | umgesetzt (c: verworfen) | e |
| ergaenzungen-16 | umgesetzt (Entwurf `responseAfterChemoradiotherapy`); Doppelerfassung mit `ctThoraxFinding` offen | e, ng1, r1, I |
| ergaenzungen-17 | umgesetzt (b: Aufzählung in `riskFactorAndAlert`, ohne Versionssprung) | e, r4 |
| ergaenzungen-18 | umgesetzt (b: brechend, `advanceCarePlanning` 0.2.0, id `v0.2`) | e, r5 |
| ergaenzungen-19 | umgesetzt (Entwurf `anxietyScreening`, `anxietyHadsScore` als Teilangabe) | e, ng4 |
| ergaenzungen-20 | umgesetzt (a: Entwurf `dyspneaMeasurementContext`; c: weitere Skalen zurückgestellt) | e, ng5 |
| ergaenzungen-21 | umgesetzt (Entwürfe `psychoOncologicalDiagnosticInterview`, `psychosocialCounsellingOffer`) | e, ng3 |
| ergaenzungen-22 | umgesetzt (Entwürfe `selfHelpGroupInformation`, `socialServiceCounselling`) | e, ng3, ng2 |
| ergaenzungen-23 | umgesetzt (Entwurf `systemicTherapyRegimenTreatment`) | e, ng1, r4 |
| ergaenzungen-24 | umgesetzt (Entwurf `presentingSymptom`; 9 Codes bleiben in `reasonForEncounter`) | e, ng2, r3 |
| ergaenzungen-25 | umgesetzt (Regel i; Ausnahme `wishToDie` Empf. 20.5) | e, r5, r4 |
| ergaenzungen-26 | umgesetzt (Entwürfe `ecogPerformanceStatusDiagnostics`, `postoperativeComplication`, `specialisedPalliativeCareService`) | e, ng2, ng1, ng4, I |

Grundsatzregeln:

| Regel | Status | Teil |
|---|---|---|
| R1 code-Bindung | umgesetzt (Regelprüfung unten: 12 Entwürfe mit `code`, alle required mit Standardcodes oder example mit lokalen Codes) | r1–r5, I |
| R2 TNM-Werte | umgesetzt (cTNM 15, pTNM 14 Codings; Beobachtungscodes je c bzw. p, Zusätze y/r/a und Auflage gleich; m-Symbol nur in cTNM, siehe Offen) | r1, r2, I |
| R3 Prozentwerte | umgesetzt (5 Entwürfe mit `%`, alle Quantity; kein `decimal` unter den neuen Entwürfen) | r2, r3, r4, I |
| R4 Kardinalität je Linie bzw. Serie | umgesetzt (21 Entwürfe 0..* mit Hinweis); GLOSSARY §21 eigene Freigabe | r1, r4 |
| R5 Fundstellen | umgesetzt | r2, r3, r4, r5, e |
| R6 Zuschnitt | umgesetzt; Komponenten je Element bei der Freigabe bestätigen | r1–r5 |
| R7 Zitatregel | umgesetzt (Regelprüfung unten) | alle, I |
| R8 G1/G2 | umgesetzt; Gegenverweise in Bestandselementen ohne Kopie offen | alle, I |
| R9 Versionierung bei Verschiebung | umgesetzt (`histologicGrade`) | r2 |
| R10 Änderungsnotiz | umgesetzt (117 der 118 geänderten früheren Entwürfe tragen den Zusatz genau einmal; `histologicGrade` trägt stattdessen den Satz nach R9) | alle, I |

## Geänderte ids

| alte id | neue id | Grund | Verweise |
|---|---|---|---|
| `mihub.lung.diagnostics.histologicGrade.v0.1` | `mihub.lung.treatment.histologicGrade.v0.1` | r2-4 a: Grading am Resektat (Empf. 6.55) gehört nach Entscheidung 8 in `treatment`. Datei jetzt `entwuerfe/neu/treatment/histologicGrade.yaml`; uuid und `origin.description` (Kandidat histologicGrade, Batch 5) bleiben. | Kein Entwurf und keine Kopie verweist auf die alte id. `resectionPathologyReport` trägt `hasPart` auf die neue id. |
| `mihub.lung.palliative.advanceCarePlanning.v0.1` | `mihub.lung.palliative.advanceCarePlanning.v0.2` | ergaenzungen-18 b: boolean → code ist nach howto §C brechend; 0.1.1 → 0.2.0 (nicht 0.3.0, weil 0.2.0-rc.1 nicht getaggt ist und das Element dort bei 0.1.1 steht). | Umgestellt in den Kopien `advanceDirectiveDocument`, `treatmentDecisionDocumentation`, `treatmentIntent`, `patientGoalsAndPreferences` und im Entwurf `preferredPlaceOfCareAndDeath`. Die alte id steht nur noch in `provenance.history[].id` der Kopie. Unter `elements/` verweisen 4 Bestandselemente bis zur Übernahme auf `v0.1`. |

Weitere ids sind nicht geändert. Umbenennungen, die die id ändern würden, sind nur vorgeschlagen (siehe Offen).

## Zusätzliche Entwürfe

Alle 25 Entwürfe der Liste in `01-entscheidungen.md` liegen mit den festen Namen und Phasen vor. Nicht entworfen ist nur, was nicht beauftragt war: der Notfallplan (`emergencyPlanDocument`, ergaenzungen-11 c, zurückgestellt bis zur Entscheidung über `treatmentLimitation`).

| Entwurf | Phase | Teil | Beziehungen |
|---|---|---|---|
| `resectionPathologyReport` | treatment | ng1 | `isPartOf diagnosticReportDocument`; `hasPart` auf 11 Resektat-Befunde einschließlich `histologicGrade` und `resectionSpecimen`; `dependsOn lungResectionProcedure`; G1 zu `structuredPathologyReport` |
| `resectionSpecimen` | treatment | ng1 | `isPartOf resectionPathologyReport`; `dependsOn lungResectionProcedure`; G1 zu `pathologySpecimen` |
| `systemicTherapyRegimenTreatment` | treatment | ng1 | `hasPart` auf 5 Teilangaben (Setting, Zyklenzahl, Ende-Grund, Zeitraum, geplante Dauer); G1 zu `systemicTherapyRegimen` |
| `adverseEventCtcaeTreatment` | treatment | ng1 | `generalizes extravasationEvent`; `dependsOn systemicTherapyRegimenTreatment`, `radiotherapyCourse`; G1 zu `adverseEventCtcae` |
| `responseAfterChemoradiotherapy` | treatment | ng1 | `dependsOn radiotherapyCourse`, `chemoradiotherapySequence`; G1 zu `recistResponse` |
| `postoperativeComplication` | treatment | ng1 | `specializes treatmentSideEffectOrComplication`; `dependsOn lungResectionProcedure`; G1 zu `postTherapyComplication` |
| `presentingSymptom` | diagnostics | ng2 | keine; verwandt mit `reasonForEncounter`, `followUpHistoryFinding` |
| `ecogPerformanceStatusDiagnostics` | diagnostics | ng2 | `specializes ecogPerformanceStatus`; G1 zu `ecogPerformanceStatus`, `ecogPerformanceStatusSurveillance` |
| `socialServiceCounselling` | treatment | ng2 | G1 zu `rehabilitationAndSocialCounselling` (bei der Freigabe bestätigen) |
| `palliativeNeedsAssessmentTreatment` | treatment | ng2 | G1 zu `palliativeNeedsAssessment` |
| `psychosocialDistressScreening` | followup | ng3 | `hasPart distressThermometerScore` |
| `psychoOncologySupportInformation` | followup | ng3 | keine |
| `psychoOncologicalDiagnosticInterview` | followup | ng3 | `dependsOn psychosocialDistressScreening`; G1 zu `psychoOncologyContact` |
| `psychosocialCounsellingOffer` | followup | ng3 | `dependsOn psychosocialDistressScreening`, `psychoOncologicalDiagnosticInterview` |
| `selfHelpGroupInformation` | followup | ng3 | keine |
| `depressionScreening` | palliative | ng4 | `hasPart phq9DepressionScore` |
| `anxietyScreening` | palliative | ng4 | `hasPart anxietyHadsScore` |
| `spiritualCareDocumentation` | palliative | ng4 | `dependsOn spiritualNeedsAssessment` |
| `healthCareProxyPerson` | palliative | ng4 | `dependsOn advanceDirectiveDocument` |
| `palliativeNeedsAssessment` | palliative | ng4 | `hasPart symptomAssessmentInstrument`; G1 zu `palliativeNeedsAssessmentTreatment` |
| `specialisedPalliativeCareService` | palliative | ng4 | `isPartOf palliativeCareTier` |
| `opioidTherapyStatus` | palliative | ng5 | keine eigenen; `laxativeProphylaxisWithOpioid` und die Kopie `opioidDailyOmme` haben `dependsOn` hierher |
| `dyspneaMeasurementContext` | palliative | ng5 | `isPartOf dyspneaIntensityNrs` |
| `palliativeCareOfferDate` | surveillance | ng5 | `isPartOf earlyPalliativeReferral`; `dependsOn incurableDiseaseStatus` |
| `performanceStatusLimitationCause` | surveillance | ng5 | `isPartOf ecogPerformanceStatusSurveillance` |

Nicht zur Aufnahme empfohlen und deshalb unverändert als Entwurf (in der Freigabe markieren): `diagnosticReferenceLevelExceedance`, `somatostatinReceptorImaging` (r3-7), `bodySurfaceArea` (r4-7), `remissionPressureAssessment` (r4-9), `biologicallyEffectiveDose` (r4-8, nur Hinweis nach R4 ergänzt).

## Integrationsschritt: Verweise

**Ziele:** Alle 276 Einträge in `related_elements` (Entwürfe und Kopien) zeigen auf eine existierende id: Bestand, Kopie oder Entwurf. Keiner zeigt auf eine geänderte alte id oder auf eine geplante id, die fehlt. Alle 25 geplanten ids existieren. Kein Verweis musste entfernt werden. Verweise aus Kopien auf neue Entwürfe bleiben stehen; sie gelten nur bei Freigabe des Entwurfs. Ids im Text ohne Ziel gibt es nur als frühere ids in `provenance.history[].id` von Kopien (gewollt).

**Gegenverweise isPartOf ↔ hasPart:** Zwischen Entwürfen gibt es jetzt 34 `isPartOf` und 34 `hasPart`, alle paarweise. Zwischen Entwürfen und Kopien sind alle 13 Paare beidseitig. Vor dem Integrationsschritt fehlte ein Gegenverweis. Ergänzt habe ich:

| Datei | Feld | Änderung | Grund |
|---|---|---|---|
| `neu/treatment/operabilityAssessment` | `related_elements` | `isPartOf mihub.lung.treatment.postInductionRestaging.v0.1` | Gegenverweis zu `hasPart` in `postInductionRestaging` (Regel G2). Die Definition dort umfasst die erneute Prüfung der funktionellen Operabilität (Empf. 8.31). |
| `neu/treatment/operabilityAssessment` | `issues`, `provenance.history[-1].change` | Hinweis: beide Beziehungen bei der Freigabe bestätigen oder `postInductionRestaging` auf `dependsOn` umstellen (dann diesen Verweis streichen); Zusatz in der vorhandenen Notiz der Gesamtprüfung | Die Gegenprüfung r1 hält `isPartOf` für fachlich fraglich, weil die Operabilität in jedem Tumorboard beurteilt wird. Der Auftrag verlangt den Gegenverweis; die Entscheidung bleibt bei der Freigabe. |

**G1-Hinweise:** Zwei Kopien nannten den G1-Entwurf nur als „Abgedeckt durch …“, ohne den Satz nach Regel R8 (offener Punkt aus `ng1`). Ergänzt:

| Kopie | Änderung |
|---|---|
| `ergaenzungen/surveillance/recistResponse` | Satz „Gleiche Angabe in Phase treatment: mihub.lung.treatment.responseAfterChemoradiotherapy.v0.1 (G1).“ im Hinweis zum Kandidaten; Zusatz in `history[-1].change` und im Prüfeintrag vom 2026-12-04 |
| `ergaenzungen/follow-up/postTherapyComplication` | Satz „Gleiche Angabe in Phase treatment: mihub.lung.treatment.postoperativeComplication.v0.1 (G1).“ im Hinweis zur 30-Tage-Definition; Zusätze wie oben |

Bewusst nicht ergänzt:

- `specializes` ↔ `generalizes`: Der Bestand führt diese Beziehung fast nur in einer Richtung (2 von 24 beidseitig). Sie bleibt deshalb einseitig, wo die Entwürfe sie einseitig setzen (`ecogPerformanceStatusDiagnostics`, `bereavementSupportOffer`, `depressionDiagnosisSeverity`).
- `dependsOn` braucht kein Gegenstück.
- `hasPart` in Bestandselementen ohne Kopie (siehe Offen).

## Prüfläufe

| Lauf | Umfang | Ergebnis |
|---|---|---|
| Entwurfsprüfung (Schema und Konsistenzregeln von `scripts/validate.py`) | `entwuerfe/neu` und `entwuerfe/ergaenzungen` zusammen | **228/228 OK, 0 Fehler** |
| dasselbe | `entwuerfe/neu` allein | 185/186 OK. Einzige Meldung: `preferredPlaceOfCareAndDeath` → `advanceCarePlanning.v0.2`. Diese id gibt es nur in der Kopie; mit ihr geprüft löst sie auf. |
| dasselbe | `entwuerfe/ergaenzungen` allein | 30/42 OK. Die 12 Dateien mit Meldung verweisen nur auf Entwürfe unter `entwuerfe/neu`. |
| `scripts/verify-terminology.py` (MII TermServ, mTLS) | 175 geänderte oder neue Dateien | 965 Codings: OK 921, LOCAL 38, UNVERIFIABLE 6 (ICF b440 und 5 MedDRA-Codes, die der Server nicht führt); Exit-Code 0. Kein Code inaktiv oder unbekannt, kein abweichender Anzeigetext. |
| `scripts/verify-quotes.py` | `entwuerfe/neu` (477 Zitate) | Gefunden 356. Nicht gefunden 26: Das sind Zitate aus Tabellen (QI-Tabelle Tab. 45, QI-Tabellen der S3-LL Supportive Therapie) und aus Empfehlungskästen, deren Text im PDF-Layout zwischen den Spalten umbricht. 5 davon stehen als Wortfolge im Text, alle 26 wörtlich in `kandidaten.json`. Stichprobe Empf. 8.2: Silbentrennung „Diag-“ mit dem Empfehlungsgrad in der Folgezeile. Keine Textfassung für 95 Zitate (DKG-Datenblatt und -Erhebungsbogen, oBDS, ICHOM, ENCR, Gesetze, MII, nNGM). Geprüft gegen die Textfassungen von S3-LL Lungenkarzinom 5.1, Onkopedia NSCLC und SCLC, S3-LL Psychoonkologie 2.1 und S3-LL Supportive Therapie 2.1. |
| `scripts/verify-quotes.py` | `entwuerfe/ergaenzungen` | Gefunden 89, nicht gefunden 6 (QI-Tabelle und Onkopedia-Tabelle, gleiche Ursache), keine Textfassung 89 |
| `scripts/check-duplicates.py --candidates` | je Ordner unter `entwuerfe/neu` (5 Läufe) | Exit-Code 0 in allen Läufen, keine Einstufung DUBLETTE. Auswertung der 25 zusätzlichen und des verschobenen Entwurfs unten. |
| Regelprüfung (Skript) | 186 neue Entwürfe, 42 Kopien, 272 Dateien im Ordner der Quellen-Extraktion | 0 Befunde, siehe unten |

**Regelprüfung im Einzelnen** (Skript über alle neuen Entwürfe):

| Prüfpunkt | Ergebnis |
|---|---|
| R1: kein `code` mit Bindung extensible | 0 Befunde. 12 Entwürfe mit `code`: 4 required mit Standardcodes (`surgeryUrgency`, `responseAfterChemoradiotherapy`, `lymphovascularPerineuralInvasion`, `histologicGrade`), 8 example mit lokalen Codes. |
| R2: cTNM und pTNM ohne Wert-Codings | 0 Befunde. Kein T-, N-, M-Wert und keine Stadiengruppe. Beide Entwürfe enthalten den Satz zu M1c1/M1c2. Die Beobachtungscodes sind je c bzw. p verschieden (SNOMED und LOINC für T, N, M); die Zusätze y/r/a (SNOMED 421755005, 421188008, 421426001; LOINC 101658-3 „Cancer staging after multimodality therapy“, 101659-1 „Cancer staging after tumor recurrence“, 101660-9 „Cancer staging during autopsy“) und die Auflage (LOINC 21917-0 „Version used [Identifier] TNM classification“, SNOMED 1386333000) sind in beiden gleich. Abweichung nur beim m-Symbol (siehe Offen). |
| R3: keine Prozentangabe als `decimal` | 0 Befunde. Kein neuer Entwurf hat `decimal`. Die 5 Entwürfe mit Einheit `%` (`pdl1TumorProportionScore`, `pdl1ImmuneCellScore`, `proliferationIndexKi67`, `tumorCellContent`, `pretherapeuticWeightLoss`) sind Quantity. |
| R7: kein `quote` bei S3-LL Palliativmedizin, ESMO, NICE, ERS, IASLC, ESCAT, EORTC | 0 Befunde. Alle 477 Zitate der neuen Entwürfe stehen wörtlich in `kandidaten.json`. |
| Ordner passt zu `phase` und id, Dateiname = `name` | 0 Befunde (228 Dateien) |
| Version | alle 186 neuen Entwürfe 0.1.0, id `v0.1` |
| ids, uuids und Namen eindeutig über Entwürfe und Bestand | 0 Befunde. Jede Kopie hat die uuid ihres Bestandselements; die id weicht nur bei `advanceCarePlanning` ab (gewollt, `v0.2`). |
| keine lokalen Pfade (Benutzer-, Home- und Temp-Verzeichnisse, Laufwerksbuchstaben) | 0 Befunde in 272 Dateien unter `docs/reviews/2026-12-03-quellen-extraktion/`, dieser Bericht eingeschlossen |
| R10: Zusatz „Änderungen aus der Gesamtprüfung“ in jedem geänderten früheren Entwurf genau einmal | 0 Befunde (117 Dateien; `histologicGrade` mit dem Satz nach R9) |

**Dubletten** (25 zusätzliche Entwürfe und `histologicGrade`; `scripts/check-duplicates.py` gegen den Bestand, dazu dieselbe Bewertung gegen alle anderen Entwürfe):

- **Echte Dublette:** keine.
- **Teilweise Überschneidung, Entscheidung offen:**
  - `responseAfterChemoradiotherapy` ↔ `ctThoraxFinding` (followup): beide erfassen beim NSCLC III den Befund vor Durvalumab (Empf. 16.6; gemeinsame Codes 359746009, 709137006; beide auf oBDS 17.1/17.2 abgebildet).
  - `psychosocialCounsellingOffer` ↔ `psychoOncologyReferral` (followup): Der Status „vermittelt“ (306225008) deckt sich mit der Vermittlung an die Krebsberatungsstelle; gemeinsamer Code 428997004.
  - `psychoOncologicalDiagnosticInterview` ↔ `psychoOncologyContact` (primarycare): Das durchgeführte Gespräch kann in beiden Elementen stehen, auch über dasselbe oBDS-Feld.
- **Gewollt (G1, G2 oder Beziehung), keine Dublette:**
  - G1: `ecogPerformanceStatusDiagnostics` ↔ `ecogPerformanceStatus` und `ecogPerformanceStatusSurveillance`; `systemicTherapyRegimenTreatment` ↔ `systemicTherapyRegimen`; `adverseEventCtcaeTreatment` ↔ `adverseEventCtcae`; `resectionPathologyReport` ↔ `structuredPathologyReport`; `resectionSpecimen` ↔ `pathologySpecimen`; `palliativeNeedsAssessmentTreatment` ↔ `palliativeNeedsAssessment`; `socialServiceCounselling` ↔ `rehabilitationAndSocialCounselling`
  - G2: `palliativeCareOfferDate` → `earlyPalliativeReferral`; `depressionScreening` → `phq9DepressionScore`; `anxietyScreening` → `anxietyHadsScore`
  - Beziehung: `opioidTherapyStatus` ↔ `opioidDailyOmme` (`dependsOn`)
  - Verwandt mit anderem Zeitpunkt: `presentingSymptom` ↔ `followUpHistoryFinding`, `reasonForEncounter`
- **Treffer nur über allgemeine Codes:** z. B. unbekannt 261665006, Schweregrade 24484000/6736007/255604002, Screening-Ergebnis 17621005/263654008, Angebotsstatus 410527000/410530007/443390004, KDL PT080102, nicht zutreffend 385432009 (`histologicGrade` ↔ `fertilityPreservationCounselling`). Keine inhaltliche Überschneidung.
- `histologicGrade` (verschoben): gegen den Bestand EIGENSTÄNDIG.

## Offen

Den Stand nach der Gesamtprüfung (umgesetzte Folgerungen, gegengeprüfte Empfehlungen, Entscheidungsliste D1–D86) führt [`03-offene-punkte.md`](03-offene-punkte.md); wo die folgenden Punkte davon abweichen, gilt für die Freigabe diese Liste.

**Integration und Beziehungen**

- `postInductionRestaging` `hasPart` ↔ `operabilityAssessment` `isPartOf`: beide Beziehungen bestätigen oder auf `dependsOn` umstellen (I, r1).
- Gegenverweise `hasPart` in Bestandselementen ohne Kopie: `tumorBoardDecision` (8 Entwürfe), `cancerTreatmentHistory` (4), `tnmStage` (2: cTNM, pTNM), `diagnosticReportDocument` (2: `structuredPathologyReport`, `resectionPathologyReport`). Bei der Übernahme Kopien anlegen oder bei der Freigabe ergänzen (e).
- G1-Hinweise nur in einer Richtung, weil das Gegenstück eine Kopie ist, die nur wegen anderer Ergänzungen existiert: `sharedDecisionDocumentation` → `treatmentDecisionDocumentation`, `baselineLaboratoryPanel` → `laboratoryPanelSurveillance`. Hier sind keine Kopien geändert, weil keine Entscheidung dieses Laufs sie betrifft. Weitere 14 G1-Hinweise zeigen auf Bestandselemente ohne Kopie; das Gegenstück entsteht erst bei der Übernahme.
- Ebenfalls nur in einer Richtung (nachgetragen aus der Vollständigkeitsprüfung): Die Kopie `ecogPerformanceStatus` (followup) nennt `ecogPerformanceStatusSurveillance` als G1; die Kopie `ecogPerformanceStatusSurveillance` verweist nur über `specializes` zurück, ohne G1-Satz. Der Stand bestand schon vor diesem Lauf. Bei der Freigabe den G1-Satz ergänzen oder den Hinweis in `ecogPerformanceStatus` auf die Beziehung `specializes` umstellen (e).
- Das Ziel `advanceCarePlanning.v0.2` gibt es nur, wenn die Kopie übernommen wird. Bei der Übernahme auch die 4 Bestandselemente umstellen, die noch auf `v0.1` verweisen, die Zähler in `docs/releases/v0.2.0-rc.1.md` anpassen und die Mapping-Notiz in `spiritualNeedsAssessment` anpassen (e).
- Freigabe je Element: Verweise aus Kopien auf Entwürfe („Abgedeckt durch den Entwurf …“) gelten nur, wenn der Entwurf freigegeben wird. Wird ein Entwurf abgelehnt, den offenen Punkt wieder öffnen und die Beziehung entfernen (e).

**TNM und Pathologie**

- m-Symbol: `clinicalTnmClassification` führt LOINC 42030-7 „Multiple tumors reported as single primary Cancer“ (oBDS 8.10), `pathologicalTnmClassification` nicht. R2 nennt nur y, r und a. Entscheiden: in beiden führen oder in beiden streichen (r1, r2).
- pTNM: Der a-Symbol-Zusatz (Autopsie) passt nicht zur Phase `treatment`; die Definition sagt jetzt „in der Regel am Resektionspräparat“ (r1).
- In den MII-Wertelisten 2026.0.3 fehlen M1c1 und M1c2 (TNM 9). Tis (AIS) und Tis (SCIS) haben keinen Wert. Der TermServ liefert die Auflagen-Werteliste nur in Version 2025.1.0 (Auflagen 1–8) (r1, r2).
- Gilt R2 auch für L, V und Pn in `lymphovascularPerineuralInvasion`? (r1)
- Grading an der Biopsie ist nach der Verschiebung von `histologicGrade` nicht mehr abgedeckt (r2).
- PD-L1, molekulare Befunde, `residualTumorClassification` und `lymphovascularPerineuralInvasion` als Teil von `resectionPathologyReport`? (ng1, r2)
- `pathologySpecimen`: neue Fundstelle (Einleitung Kap. 19.1) und Priorität prüfen; `stageIIIAN2Subgroup` ohne `dependsOn tnmStage` (r2).

**Abgrenzungen und Zuschnitt**

- `responseAfterChemoradiotherapy` ↔ `ctThoraxFinding` (ergaenzungen-16); Werteliste wie `recistResponse`, die MII-ConceptMap nutzt andere Codes (ng1).
- `psychosocialCounsellingOffer` ↔ `psychoOncologyReferral`; `psychoOncologicalDiagnosticInterview` ↔ `psychoOncologyContact`, mit einer Regel, welches Element das oBDS-Feld befüllt (ng3).
- Kandidat `psychoOncologyCareDocumentation` (Priorität A, Pflicht: S3-LL Psychoonkologie Kap. 12.2.4, Kernmerkmale der Basis- und Verlaufsdokumentation): weder in `01-entscheidungen.md` entschieden noch entworfen; ergaenzungen-21 deckt nur QI 4 und QI 6. Die Fundstelle steht unter `evidence` der Kopie `psychoOncologyContact`, die Kernmerkmale als offener Punkt dort. Entscheiden, ob ein eigener Entwurf nötig ist (e, ng3; nachgetragen aus der Vollständigkeitsprüfung, vgl. `ergaenzungen.md` Offen Nr. 6).
- `palliativeNeedsAssessment` ↔ `palliativeNeedsAssessmentTreatment` (G1): Der Code ist angeglichen (225343006). Abbildung, Komponenten-Codes der Dimensionen und `tumor_entity` weichen noch ab (ng2, ng4).
- `socialServiceCounselling` ↔ `rehabilitationAndSocialCounselling`: G1 oder nur verwandt (ng2).
- Code der Dimension „psychosoziale Belastung“: `oncologicalBaselineScreening` und `psychoOncologicalDiagnosticInterview` nutzen 371585000, `psychosocialDistressScreening` 58351000087105. Angleichen, wenn die Verknüpfung nach r4-4 gesetzt wird (ng3).
- `tumorBoardRecommendationDeviation`: oBDS 19.2 ohne eigenes Element ableiten (r1). `occupationalCarcinogenExposure` als eigenes Element (r3).
- `systemicTherapySetting`: kein Wert für kurative Systemtherapie ohne Operation (oBDS Stellung_OP O); Übergang der palliativen Erstlinie und Erhaltung nach `surveillance` (ng1). `thromboembolismProphylaxis` mit `dependsOn` auf beide Regime-Elemente (r4).
- `adverseEventCtcaeTreatment`: eigenes Grad-Element in `treatment` (oBDS 15.1, KN 29)? MII verlangt MedDRA (ng1).
- `postoperativeComplication`: Wohin gehört der Clavien-Dindo-Grad? 1366730005 ist nur eine Näherung (ng1).
- `opioidTherapyStatus`: Codes verschiedener Art in einer Bindung, WHO-Stufe nicht für alle Wirkstoffe, keine EDQM-Codes, eigenes Element oder Ableitung aus dem Medikationsplan (ng5). `specialisedPalliativeCareService`: Palliativstation und Palliativdienst nur über OPS unterscheidbar (ng4).
- Umbenennungen, die die id ändern würden (R9): `mediastinalNodalStagingProcedure` → `mediastinalNodalStagingResult`, `pleuralEffusionWorkup`, `certifiedCentreCare` → `centreCaseStatus` (r1, r2, r3).
- Fundstellen doppelt bzw. ohne Element: Empf. 6.18 und 6.25 (r3), Onkopedia SCLC Tab. 2, Zeile „Mediastinoskopie“ (r2, r3).
- `emetogenicRiskLevel` und `febrileNeutropeniaRiskClass` führen einen SNOMED-Code des vorhergesagten Ereignisses unter den Codings; laut `value_set.notes` kein Wert. Prüfen, ob er nach `value_set.notes` gehört (r4).
- Komponenten nach R6 je Element bei der Freigabe bestätigen; Komponenten ohne Code (u. a. Stufen der Suizidalität, „Zufallsbefund“, MIDOS 2) lokal festlegen (r5, ng2).

**Außerhalb dieses Ordners (eigene Freigabe)**

- `docs/audit-log.md` §18 anlegen; alle Entwürfe und Kopien verweisen darauf.
- GLOSSARY §21: Lesart der Kardinalität je Linie bzw. Serie (r4-11).
- Glossar-Pflicht: neue Begriffe mit Rückfrage ergänzen, u. a. r- und a-Symbol, WHO-Stufenschema, EDQM, OPS 8-98e/8-98h, ACP-Statuswerte, GAD-2, Whooley-Test, Clavien-Dindo, SPV-Strukturen, DN4, painDETECT.
- Bestand: Prozentwerte (`dlcoPercentPredicted`, `fev1PercentPredicted`, `weightChangePercent`) auf Quantity angleichen (r2-6). LOINC-Antwortcodes für ECOG in `ecogPerformanceStatus` und `ecogPerformanceStatusSurveillance` korrigieren: LA9622-7 „Fully active, able to carry on all pre-disease performance without restriction“, LA9623-5 „Restricted in physically strenuous activity but ambulatory and able to carry out work of a light or sedentary nature, e.g., light house work, office work“, LA9624-3 „Ambulatory and capable of all selfcare but unable to carry out any work activities. Up and about more than 50% of waking hours“, LA9625-0 „Capable of only limited selfcare, confined to bed or chair more than 50% of waking hours“, LA9626-8 „Completely disabled. Cannot carry on any selfcare. Totally confined to bed or chair“ statt LA9622-2 … LA9626-3; die MII-ConceptMap enthält denselben Fehler (ng2).

## Vollständigkeitsprüfung

> **Datum:** 2026-12-04. Skriptgestützte Gegenprüfung nach der Umsetzung: Stand vor diesem Lauf (Kopie von `entwuerfe/neu` und `entwuerfe/ergaenzungen`) gegen den jetzigen Stand, dazu `kandidaten.json` und der Bestand unter `elements/`. KI-Unterstützung wie oben; nicht fachlich geprüft.

**Zahlen**

| Prüfpunkt | Ergebnis |
|---|---|
| 1. Fragen aus `01-entscheidungen.md` (r1-1 … r1-8, r2-1 … r2-7, r3-1 … r3-9, r4-1 … r4-11, r5-1 … r5-8, ergaenzungen-1 … ergaenzungen-26) | **69/69 umgesetzt.** Je Frage mindestens ein Feldvergleich vorher ↔ jetzt in jeder betroffenen Datei (z. B. `cardinality`, `datatype`, `unit`, Codes, `related_elements`, `issues`, Ordner und id). Der Status in „Umsetzungsstand je Frage“ stimmt bei allen 69. Bei r2-6 waren `proliferationIndexKi67` und `tumorCellContent` schon vorher Quantity mit `%`; geändert sind nur die übrigen. |
| 2. Zusätzliche Entwürfe | **25/25** mit der vorgegebenen id, Phase, Ordner und Version 0.1.0. Bei allen 25 stehen die geforderte Grundlage (Fundstelle unter `evidence`) und die geforderten Beziehungen (G1-Satz, `isPartOf`/`hasPart`, `dependsOn`). Jeder Entwurf zu einem als sensibel markierten Kandidaten hat den Hinweis zu Einwilligung und Zugriff. |
| 3. Grundsatzregeln R1–R10 | **0 Befunde.** R1: 12 Entwürfe mit `code`, keiner mit extensible. R2: cTNM 15 und pTNM 14 Codings, kein T-, N-, M-Wert, keine Stadiengruppe, Satz zu M1c1/M1c2 in beiden. R3: 5 Prozentangaben als Quantity mit `%`, kein `decimal`. R4: 21 Entwürfe mit dem Satz zu GLOSSARY §21. R7: 477 Zitate, alle wörtlich in `kandidaten.json`, keines aus den ausgeschlossenen Quellen. R8: 34/34 `isPartOf` mit `hasPart` zurück; 39 G1-Verweise in `issues`, davon 14 auf Bestandselemente ohne Kopie. R9: Ordner, Dateiname und id passen bei allen 228 Dateien; verschobene und umbenannte Entwürfe behalten „Kandidat …, Batch …“ in `origin.description`. R10: 117 Dateien mit dem Zusatz genau einmal. |
| 3. Verweisziele | 276 Einträge in `related_elements`, **0 ohne Ziel** (Entwürfe, Kopien und Bestand zusammen); 13 Paare Entwurf ↔ Kopie. Alle ids in `issues`, `value_set.notes`, `evidence` und `provenance` lösen auf; nicht auflösbar sind nur frühere ids in `provenance.history` (gewollt). |
| 3. Entwurfsprüfung | `entwuerfe/neu` und `entwuerfe/ergaenzungen` zusammen: **228/228 OK, 0 Fehler**, auch nach den Behebungen unten. |
| 3. Terminologie | 965 Codings in den 175 geänderten oder neuen Dateien: OK 921, LOCAL 38, UNVERIFIABLE 6, Exit-Code 0; deckt sich mit „Prüfläufe“. Die Behebungen unten ändern keinen Code. |
| 4. Kandidaten | 213 Kandidaten aus Batch 1–15, 21 und 22 ohne Bezug „vorhanden“; **0 verloren**. 177 als Entwurf gleichen Namens; 7 als umbenannter oder verschobener Entwurf (über „Kandidat …“ in `origin.description`); 20 in der Kopie des ergänzten Bestandselements unter eigenem Namen; 5 in einer Kopie unter anderem Namen ergänzt, nachgewiesen in `09-entwuerfe/e2.md` (`tobaccoDependenceSeverity` → `standardizedAssessmentScore`, `histologicTransformation` → `tumorHistology`, `neurocognitiveStatusBeforePci` → `prophylacticCranialIrradiationStatus`, `immunotherapyBaselineAssessment` → `laboratoryPanelSurveillance`, `lungCancerQualityOfLifeLc29` → `qolEortcQlqC30`); 3 Zeitspannen begründet nicht entworfen (`timeFromDiagnosisToTreatment`, `hospitalDaysLastMonthOfLife`, `treatmentFreeInterval`; Entscheidung 15, `00-vollstaendigkeit.md`, `n6.md`); 1 nicht entschieden (`psychoOncologyCareDocumentation`, siehe Lücken). |
| 4. Pflicht-Fundstellen | 176 Pflicht-Fundstellen von 96 Kandidaten: 175 unter `evidence` des zugehörigen Entwurfs oder der Kopie. Die einzige Ausnahme ist DKG-Kennzahl 14 (`postoperativeComplication`, 30-Tage-Letalität): abgeleitet nach Entscheidung 15, Hinweis in `issues`. Von den 9 Fundstellen, die in `00-vollstaendigkeit.md` nur in offenen Punkten standen, stehen 8 jetzt unter `evidence` (Entscheidungen dieses Laufs); die neunte ist Kennzahl 14. |
| 5. Lokale Pfade und Personendaten | **0 Befunde** in allen Dateien unter `docs/reviews/2026-12-03-quellen-extraktion/`, dieser Abschnitt eingeschlossen. |

**Behebungen** (nur unter `entwuerfe/neu`; mit `yaml.safe_dump` geschrieben, Diff je Datei nur im genannten Feld; Entwurfsprüfung danach 228/228 OK):

- Veraltete Zählungen in `provenance.verification[].result`: Die Zahl der geprüften Codes nannte noch den Stand vor dem Streichen. Ergänzt um „nach der Gesamtprüfung …“ mit den gestrichenen Codes in `dyspneaTreatableCause` (6; r3-6), `interventionalSymptomProcedure` (26; r3-4), `metastaticSpinalCordCompression` (6; r3-4), `oligometastaticBurden` (3; r2-2, r3-2) und `pleuralEffusionWorkup` (3; r3-1).
- Veraltete Zählungen der Fundstellen in `provenance.verification[].result`: `icdDeactivation` (1; Kap. 6.5 in `issues` verschoben) und `malignantBowelObstruction` (2; Empf. 15.3 in `issues` verschoben).
- `palliativeNeedsAssessmentTreatment`: Der Hinweis „G1-Abgleich offen“ nannte noch 710824005 als Code des Gegenstücks. `palliativeNeedsAssessment` ist auf 225343006 angeglichen; der Hinweis ist neu gefasst. Offen sind die Abbildung (Prozedur mit OPS und QuestionnaireResponse dort, Observation hier) und die Komponenten-Codes.
- In diesem Bericht unter „Offen“ nachgetragen: der Kandidat `psychoOncologyCareDocumentation` und der einseitige G1-Hinweis `ecogPerformanceStatus` → `ecogPerformanceStatusSurveillance`.

**Lücken** (nicht behebbar ohne Entscheidung; stehen jetzt unter „Offen“):

- `psychoOncologyCareDocumentation` (Priorität A, Pflicht nach S3-LL Psychoonkologie Kap. 12.2.4): nicht entschieden und nicht entworfen. Die Fundstelle steht in der Kopie `psychoOncologyContact`, die Kernmerkmale der Dokumentation nur als offener Punkt. Entscheidung über einen eigenen Entwurf nötig.
- G1 zwischen den Kopien `ecogPerformanceStatus` (followup) und `ecogPerformanceStatusSurveillance` nur in einer Richtung; die Rückrichtung besteht nur als `specializes`. Der Stand bestand schon vor diesem Lauf.

**Hinweise ohne Befund:**

- Die fünf nicht zur Aufnahme empfohlenen Entwürfe (`diagnosticReferenceLevelExceedance`, `somatostatinReceptorImaging`, `bodySurfaceArea`, `remissionPressureAssessment`, `biologicallyEffectiveDose`): Nur `biologicallyEffectiveDose` nennt die Empfehlung im Element (r4-8). Bei den anderen vier steht sie nur in den Berichten; nach `01-entscheidungen.md` wird sie in der Freigabe markiert.
- `remissionPressureAssessment` ist 0..1 bei `per-line`. Das ist mit R4 vereinbar, weil der Auslöser nur die Erstlinie im Stadium IV ist (siehe r4, Gegenprüfung).
- Die übrigen Punkte unter „Offen“ sind unverändert offen, darunter das m-Symbol, die Gegenverweise in Bestandselementen ohne Kopie und die 4 Bestandselemente mit Verweis auf `advanceCarePlanning.v0.1`.
