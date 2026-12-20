# Quellen-Extraktion 10: Gesamtprüfung der Ergänzungen an 40 Bestandselementen

- **Datum:** 2026-12-04
- **Auftrag:** Die 40 ergänzten Kopien unter `entwuerfe/ergaenzungen/` unabhängig gegen die Bestandselemente unter `elements/` prüfen (nur Ergänzungen, keine stillen Änderungen, keine Doppelungen, Zitatregel, Versionierung, Formtreue). Prüfen, ob eine Ergänzung besser zu einem der 161 neuen Entwürfe unter `entwuerfe/neu/` passt. Zu den brechenden Punkten der Berichte `09-entwuerfe/e1.md` und `e2.md` je eine Entscheidungsfrage vorbereiten.
- **KI-Unterstützung:** Claude Code (Opus 5.5) als KI-Agent; Vergleiche und Prüfläufe mit Skripten; nicht fachlich geprüft
- **Status:** Entwurf. Keine Aufnahme in `elements/` ohne Freigabe je Element durch die Maintainer:in. Die Originale unter `elements/` sind unverändert.
- **Grundlagen:** `kandidaten.json`; `00-uebersicht.md`, Abschnitt „Entscheidungen der Maintainer:in (2026-12-04)“ (verbindlich); `09-entwuerfe/e1.md`, `e2.md`, `n1.md`–`n10.md`; `docs/howto-add-element.md` §C

## Ergebnis in Kürze

> Stand vor der Umsetzung der Entscheidungen. Seit dem 2026-12-04 gilt der Abschnitt „Umsetzung der Entscheidungen (2026-12-04)“ am Ende; dort sind u. a. `advanceCarePlanning` (0.2.0, ID v0.2) und 2 neue Kopien beschrieben.

- 38 der 40 Kopien enthalten nur zulässige Ergänzungen. Zwei Kopien sind korrigiert: `recistResponse` (Erweiterung des Anlasses zurückgenommen, 5 Fundstellen in den offenen Punkt verschoben) und `dyspneaIntensityNrs` (teilweise doppelte Fundstelle entfernt).
- Nach der Korrektur ergänzen die Kopien 64 Fundstellen (46 mit Zitat, alle zeichengleich mit `kandidaten.json`), 22 Codes, 2 Mappings und 77 offene Punkte. Keine Version und keine ID ist geändert.
- 26 Entscheidungsfragen sind vorbereitet: 23 zu den brechenden Punkten aus e1 und e2, eine zu `reasonForEncounter` (Ergänzung passt besser in die Phase `diagnostics`), eine Regelfrage zu Fundstellen für nicht umgesetzte Angaben und eine zu Pflichtlücken ohne Entwurf.

## Prüfumfang und Methode

| Prüfpunkt | Vorgehen |
| --- | --- |
| Nur Ergänzungen | Struktureller Vergleich jeder Kopie mit `elements/<ordner>/<name>.yaml`: Schlüssel (neu, entfernt, Reihenfolge), Listen (nur angehängt oder verändert), Texte (nur angehängt oder verändert), Einzelwerte |
| Doppelungen | Neue Fundstellen gegen die vorhandenen Fundstellen desselben Elements (gleiche Empfehlung, gleicher QI, gleiches Zitat) und untereinander |
| Zitatregel | Kein `quote` bei S3-LL Palliativmedizin (Teil 04) und bei ESMO, NICE, ERS, IASLC, ESCAT, EORTC (Teil 08; e2 behandelt ICHOM ebenso); jedes Zitat zeichengleich mit `kandidaten.json` |
| Versionierung | Kein Versionssprung; letzter `provenance.history`-Eintrag nur verlängert; `reference` um „docs/audit-log.md §18“ ergänzt; ein neuer `provenance.verification`-Eintrag vom 2026-12-04 |
| Formtreue | `yaml.safe_dump(allow_unicode=True, sort_keys=False, width=100)` gibt Original und Kopie unverändert wieder |
| Passung zu neuen Entwürfen | Fundstellen (Empfehlung, QI, Kennzahl, EB-Kapitel, Zitat) der Kopien gegen die 161 Entwürfe abgeglichen; Definitionen der Treffer gelesen |

## Befunde

| Prüfpunkt | Ergebnis |
| --- | --- |
| Nur Ergänzungen | Listen nur verlängert (`evidence.guideline_references`, `value_set.codings`, `standard_mappings`, `issues`, `provenance.verification`), Texte nur angehängt (`value_set.notes`, letzter `provenance.history`-Eintrag). Neue Schlüssel: `issues` (9 Elemente, vor `related_elements`, ohne diesen Schlüssel am Ende) und `value_set.notes` (5 Elemente). Keine geänderten Einzelwerte, keine entfernten Schlüssel. **Ausnahmen:** `recistResponse` hatte `care_process.trigger` und `frequency_pattern` erweitert (korrigiert, siehe unten). `psychoOncologyContact` fügt das oBDS-Mapping an Position 0 ein; das vorhandene Mapping `fhir-r4-base` ist unverändert und rückt auf Position 1. Das folgt der Vorlage („nationale Ziele zuerst“) und ist in e2 dokumentiert; belassen. Folge: Wer `standardMapping[0]` im FHIR Logical Model über den Index anspricht, sieht nach der Übernahme das oBDS-Mapping. |
| Doppelungen | `dyspneaIntensityNrs`: Die neue Fundstelle „Kap. 9.2 Hintergrund und Tab. 9, S. 160–161“ doppelt teilweise die vorhandene Fundstelle (Empf. 9.1 mit Tab. 9, S. 161) und stützt sonst nur nicht umgesetzte Angaben (korrigiert). `prophylacticCranialIrradiationStatus`: QI 15 (Tab. 45, S. 513) und die vorhandene Empf. 9.17 (Referenz-Empfehlung zu QI 15) haben verschiedene Fundorte; belassen. |
| Zitatregel | Kein Zitat aus Teil 04 oder Teil 08; ICHOM-Fundstellen in `postTherapyComplication` und `qolEortcQlqC30` ohne Zitat. 46 von 46 Zitaten zeichengleich mit `kandidaten.json`, keines länger als 600 Zeichen. Ein Treffer der Prüfregel („KBV“ in der Krebsregister-Meldevergütung bei `recistResponse`) ist ein Fehlalarm: KBV ist dort Vertragspartner, der Text eine Vereinbarung der Selbstverwaltung. |
| Abweichende Felder gegenüber `kandidaten.json` | 49 Abweichungen bei `recommendation_grade` und `evidence_level`, alle Normalisierungen auf das Schema (z. B. „EG A (QI-Tabelle)“ → `A`, „LoE 1b“ → `1b`, Onkopedia und DKG → `n/a`); zulässig |
| Versionierung | In allen 40 Kopien ohne Befund: Version und ID unverändert, letzter `history`-Eintrag verlängert, `reference` um „docs/audit-log.md §18“ ergänzt, ein neuer `verification`-Eintrag. §18 gibt es in `docs/audit-log.md` noch nicht (e1, offener Punkt 6); bei der Übernahme anlegen. |
| Formtreue | 40 von 40 Kopien und 40 von 40 Originalen geben `yaml.safe_dump` unverändert wieder |
| Berichte e1 und e2 | e1 beschreibt bei `recistResponse` noch die erweiterte Fassung (Überblick, Ziele, „Nicht brechend, aber Freigabe nötig“). Ab jetzt gilt der Stand dieses Berichts. In e2 steht in der Tabelle „Brechend“ bei `rehabilitationAndSocialCounselling`, 698631004 sei als zusätzlicher Wert ergänzt. Die Gegenprüfung in e2 hat den Code wieder entfernt; die Kopie führt ihn richtig nur als vorbereiteten Wert im offenen Punkt. |

## Änderungen an den Kopien

| Element | Feld | Änderung | Grund |
| --- | --- | --- | --- |
| `recistResponse` (surveillance, 0.2.0) | `care_process.trigger`, `care_process.frequency_pattern` | auf den Bestand zurückgesetzt (Zusatz „einmal nach Abschluss einer definitiven Radiochemotherapie …“ entfernt) | Keine zulässige Ergänzungsart. Nach G1 gehört die Beurteilung nach kurativ intendierter Radiochemotherapie in ein eigenes Element der Phase `treatment` (so schon e1, offener Punkt 1) |
| `recistResponse` | `evidence.guideline_references` | 5 Fundstellen entfernt: S3-LL Lungenkarzinom QI 13 Nenner, QI 15 Nenner, Empf. 8.68, Empf. 9.17; Onkopedia NSCLC Kap. 6.1.4.4. Behalten: DKG-EB 6.2.10.a und Krebsregister-Meldevergütung | Sie stützen nur die nicht umgesetzte Beurteilung nach Radiochemotherapie |
| `recistResponse` | `value_set.notes` | angehängten Satz zu den QI-Begriffen („Remission“, „ohne Progress“, „Progress“) entfernt | gehört zum Vorschlag `responseAfterChemoradiotherapy` |
| `recistResponse` | `issues` | Punkt zu `responseAfterChemoradiotherapy` neu gefasst als „Vorschlag, nicht umgesetzt“, mit allen 5 Fundorten (Kapitel, Grad, LoE, Seite), der Zuordnung der QI-Begriffe zu den Codes und der Abgrenzung zum Entwurf `postInductionRestaging`. Punkt zu QI 13 und QI 15: Quelle der Ableitung ist der Vorschlag, nicht dieses Element | Fundorte bleiben für das neue Element erhalten |
| `recistResponse` | `provenance.history[-1].change`, `provenance.verification[-1]` | Anhang und Prüfeintrag an den neuen Stand angepasst (2 Fundstellen aus Teil 07, 3 offene Punkte, Rücknahme vermerkt) | Konsistenz |
| `dyspneaIntensityNrs` (palliative, 0.2.0) | `evidence.guideline_references` | Fundstelle „Kap. 9.2 Erfassung, Hintergrund und Tab. 9, S. 160–161“ entfernt; QI 1 (Tab. 75, S. 638) bleibt | Tab. 9 ist schon zitiert (S. 161). Der Hintergrund stützt nur nicht umgesetzte Angaben (kategoriale Skala, Zeitraum und Situation der Messung) |
| `dyspneaIntensityNrs` | `issues` | Punkt zu QI 1 um „Laut Hintergrund zu Kap. 9.2 (S. 160–161) sind Zeitraum und Situation der Messung festzulegen.“ ergänzt | Fundort bleibt erhalten |
| `dyspneaIntensityNrs` | `provenance.history[-1].change`, `provenance.verification[-1]` | angepasst (1 Fundstelle, 2 offene Punkte, Rücknahme vermerkt) | Konsistenz |

Die anderen 38 Kopien sind unverändert. Keine Codes geändert.

## Belassen, mit Hinweis

- `psychoOncologyContact`: oBDS-Mapping an Position 0 (siehe Befunde).
- `prophylacticCranialIrradiationStatus`: QI 15 neben Empf. 9.17 (verschiedene Fundorte).
- `postTherapyComplication`, `qolEortcQlqC30`: ICHOM-Fundstellen tragen keinen Marker „Zusatzfundstelle“; die Entwürfe n1–n10 verfahren ebenso uneinheitlich. Einheitliche Kennzeichnung internationaler Quellen bei der Übernahme festlegen.
- `symptomAssessmentInstrument`: DKG-Kennzahl 30 und EB 9.1 stützen die Symptomerfassung mit Instrument. Der Geltungsbereich ab Stadium IV ist als offener Punkt vermerkt (G1).

## Passung der Ergänzungen zu den neuen Entwürfen

| Kopie | Ergänzung | Entwurf mit derselben Fundstelle | Bewertung |
| --- | --- | --- | --- |
| `reasonForEncounter` | 9 Symptomcodes, S3-LL Lungenkarzinom Tab. 18 und Onkopedia NSCLC Kap. 4 | `initialClinicalEvaluation` (diagnostics, ohne Symptomliste) | Die Fundstellen beschreiben Symptome bei Erstdiagnose → **Entscheidung E24** |
| `advanceDirectiveDocument` | S3-LL Palliativmedizin Empf. 8.9 | `decisionMakingCapacity` (palliative) | Empf. 8.9 regelt die Entscheidung mit der Vertretung bei fehlender Einwilligungsfähigkeit; passt besser zu `decisionMakingCapacity` → **E25** |
| `wishToDie` | Empf. 20.5 | `suicidalityAssessment` (palliative, `dependsOn` wishToDie) | Die Definition von `wishToDie` nennt Empf. 20.5 selbst; den Teil zur Suizidalität deckt der Entwurf ab. In beiden belassen |
| `systemicTherapyRegimen` | QI 13 Zähler (gleiches Zitat) | `systemicTherapySetting` (treatment, `isPartOf` systemicTherapyRegimen) | Der QI zählt Wirkstoff (Regime) und Stellung (Konsolidierung); in beiden belassen → **E23** |
| `earlyPalliativeReferral`, `symptomAssessmentInstrument` | DKG-EB 9.1 | `incurableDiseaseStatus` (palliative) | Verschiedene Anforderungen desselben EB-Kapitels; belassen |
| `treatmentDecisionDocumentation` | Empf. 21.40 | `goalOfCare` (palliative, `isPartOf` treatmentDecisionDocumentation) | stimmig |
| `prophylacticCranialIrradiationStatus` | QI 15 | `radiotherapyCourse` (treatment) | QI braucht beide Angaben; belassen |
| `curativeTreatmentModality`, `cancerDiagnosis`, `palliativeCareTier`, `riskFactorAndAlert` | QI 12, QI 5, QI 11, Empf. 8.88 | `stageIIIAN2Subgroup`, `systemicTherapySetting`, `tumorBoardPresentation`, `dateOfDeath`, `systemicTherapyCycleCount` | QI und Empfehlungen brauchen mehrere Angaben; belassen |

## Entscheidungsfragen

Versionsfolge nach howto §C. Bezugspunkt ist die zuletzt veröffentlichte Fassung (v0.1.0-rc.2); 0.2.0-rc.1 ist noch nicht getaggt.

- **0.1.1-Elemente:** Ein brechender Schritt führt zu 0.2.0 mit ID `v0.2`; die frühere ID kommt in `provenance.history[].id`.
- **0.2.0-Elemente:** Diese Elemente sind seit dem letzten Release schon gesprungen. Kein weiterer Sprung, solange 0.2.0-rc.1 nicht getaggt ist, danach 0.3.0 mit ID `v0.3`.
- **Nie veröffentlichte Elemente** (Erstfassung 2026-10-13) bleiben bei 0.1.0 mit ID `v0.1`.

Ein neues Element beginnt mit 0.1.0. „Kandidat“ nennt Name, Priorität und Pflichtgrundlage aus `kandidaten.json`.

| # | Element (heute) | Punkt / Kandidat | (a) neues Element | (b) brechende Erweiterung | (c) verwerfen / zurückstellen | Deckt ein Entwurf ab? | Empfehlung |
| --: | --- | --- | --- | --- | --- | --- | --- |
| E1 | `distressThermometerScore` (followup, integer, 0.2.0) | instrumentenneutrales Belastungsscreening mit Instrument, Datum, Ergebnis – `psychosocialDistressScreening`, A, Pflicht: S3 PSO QI 3, DKG-Kennzahl 5, EB 1.4.2; sensibel | `psychosocialDistressScreening` (followup, CodeableConcept); `distressThermometerScore` als Teilangabe (`isPartOf`) | integer → CodeableConcept, Bedeutungsänderung; bleibt 0.2.0 / v0.2 (nach Tag 0.3.0 / v0.3) | – | teilweise: `oncologicalBaselineScreening` (treatment; Sammelelement, nur DKG-EB 2027 Kap. 1.2.13, Vorschau) | **(a)**; Pflichtangabe mit A; der DT-Score bleibt gültig |
| E2 | `earlyPalliativeReferral` (surveillance, boolean, 0.1.1) | Datum des Angebots – `palliativeCareOfferDate`, B, keine Pflicht (Empf. 8.3 Grad B; EB 9.1 „sollte“); sensibel | `palliativeCareOfferDate` (surveillance, dateTime, `isPartOf` earlyPalliativeReferral, `dependsOn` incurableDiseaseStatus) | boolean → dateTime; 0.1.1 → 0.2.0, ID v0.2 | zurückstellen | nein; `incurableDiseaseStatus` ist der Bezugspunkt, `palliativeCareInTreatmentPlanning` (treatment) prüft nur die Option | **(a)** nach G2; das Mapping `ServiceRequest.authoredOn` passt |
| E3 | `psychoOncologyReferral` (followup, boolean, 0.2.0) | Information über psychoonkologische Angebote mit Datum – `psychoOncologySupportInformation`, A, Pflicht: S3 PSO QI 1 | `psychoOncologySupportInformation` (followup, dateTime) | Bedeutungsänderung (Information statt Vermittlung); bleibt 0.2.0 / v0.2 (nach Tag 0.3.0) | – | nein | **(a)** |
| E4 | `spiritualNeedsAssessment` (palliative, boolean, 0.2.0) | Inhalt, Gespräche, Interventionen – `spiritualCareDocumentation`, A, Pflicht: S3 Pall Empf. 19.8; sensibel | `spiritualCareDocumentation` (palliative, text oder CodeableConcept + boolean Einverständnis) | nicht sinnvoll: die Definition schließt den Inhalt aus | – | nein | **(a)** |
| E5 | `symptomAssessmentInstrument` (palliative, CodeableConcept, 0.1.1) | Zeitpunkt und Ergebnis je Dimension – `palliativeNeedsAssessment`, A, Pflicht: S3 Pall Empf. 5.1, QI 10, QI 4, DKG-Kennzahl 30 | `palliativeNeedsAssessment` (palliative, dateTime + Ergebnis je Dimension); Instrument als Teilangabe | 0.1.1 → 0.2.0, ID v0.2 | – | teilweise: `oncologicalBaselineScreening` (treatment) für Kennzahl 30 ab Stadium IV; `dateOfDeath` für QI 4 | **(a)**; Kennzahl 30 über das Element der Phase `treatment` (G1) |
| E6 | `opioidDailyOmme` (palliative, Quantity, 0.1.1) | Opioidtherapie mit Wirkstoff, WHO-Stufe, Applikationsweg – `opioidTherapyStatus`, A, Pflicht: S3 Pall QI 3 | `opioidTherapyStatus` (palliative, CodeableConcept + code) | Quantity → CodeableConcept; 0.1.1 → 0.2.0, ID v0.2; nicht sinnvoll | Ableitung aus `currentMedicationPlan` (primarycare) prüfen | nein; `laxativeProphylaxisWithOpioid` hängt per `dependsOn` an `opioidDailyOmme` | **(a)**, falls die Ableitung aus dem Medikationsplan nicht reicht; dann `laxativeProphylaxisWithOpioid` auf das neue Element beziehen |
| E7 | `painType` (palliative, code required, 0.2.0) | Schmerzursache, Instrument für neuropathischen Schmerz – `painType`, C | eigene Teilangaben (Ursache, Instrument) | neue Achsen unter required-Bindung; bleibt 0.2.0 / v0.2 (nach Tag 0.3.0) | zurückstellen | nein (`painLocalisation`, `breakthroughPain` betreffen andere Achsen) | **(c)**, Priorität C |
| E8 | `wishToDie` (palliative, boolean, 0.1.1) | Form, Ausprägung, Verlauf, Anlässe – `wishToDie`, B; sensibel | Zusatzelement (code + text, `isPartOf`) | boolean → code + text + dateTime; 0.1.1 → 0.2.0, ID v0.2 (dann `suicidalityAssessment` umstellen) | zurückstellen | Suizidalität: `suicidalityAssessment`; Form und Ausprägung: nein | **(c)**; Suizidalität über `suicidalityAssessment`, kein Code für die Formen |
| E9 | `phq9DepressionScore` (palliative, integer, 0.1.1) | Zwei-Fragen-Test (Whooley) – `depressionScreeningTwoQuestions`, B; sensibel | `depressionScreeningTwoQuestions` (palliative, code + boolean je Frage) oder instrumentenneutrales Depressionsscreening | anderes Instrument; 0.1.1 → 0.2.0, ID v0.2; nicht sinnvoll | zurückstellen | nein; `depressionDiagnosisSeverity` hält die Diagnose nach dem Screening | **(a)**, gemeinsam mit E19 instrumentenneutral gestalten |
| E10 | `ecogPerformanceStatusSurveillance` (surveillance, integer, 0.1.1) | Ursache des eingeschränkten Status – `performanceStatusLimitationCause`, B | `performanceStatusLimitationCause` (surveillance, code, `isPartOf`) | Zusatzachse; 0.1.1 → 0.2.0, ID v0.2 | zurückstellen | nein | **(a)** nach G2 |
| E11 | `advanceDirectiveDocument` (palliative, Reference, 0.1.1) | vertretende Person – `healthCareProxyPerson`, B; Notfallplan – `emergencyPlanDocument`, B; beide sensibel | `healthCareProxyPerson` (Reference(Person) + Rolle), `emergencyPlanDocument` (Reference + dateTime) | Definition erweitern; 0.1.1 → 0.2.0, ID v0.2 | Notfallplan zurückstellen | Notfallplan teilweise: `treatmentLimitation` (Grenzen für Krisen); Vertretung: `decisionMakingCapacity` erwähnt sie nur | **(a)** für `healthCareProxyPerson`; Notfallplan **(c)**, bis `treatmentLimitation` entschieden ist |
| E12 | `brainMriFinding` (followup, CodeableConcept, 0.2.0) | Anzahl und Symptomatik der Hirnmetastasen – `brainMetastasisStatus`, B | `brainMetastasisStatus` in `diagnostics` (G1, Staging) | Zusatzangaben; bleibt 0.2.0 / v0.2 (nach Tag 0.3.0) | zurückstellen | teilweise: `distantMetastasisSite` (einzeln oder mehrere), `stagingBrainImaging` (Datum) | **(c)**; bei Bedarf später (a) in `diagnostics` |
| E13 | `comorbidity` (primarycare, CodeableConcept, 0.1.0, nie veröffentlicht) | Komorbiditätsscore – `comorbidityIndexScore`, C; ILD-Beurteilung – `interstitialLungDiseaseStatus`, B | beide als neue Elemente | Definition erweitern; bleibt 0.1.0 / v0.1 | zurückstellen | nein (`nonNeoplasticLungFinding` betrifft nur das Resektat) | **(c)**; ILD-Hinweis stammt aus ESMO, nach Entscheidung 16 keine Pflicht |
| E14 | `coTreatingProviderContact` (primarycare, Reference, 0.1.0) | benannte Hauptansprechperson – `namedKeyContact`, C, nur NICE | `namedKeyContact` | Kennzeichnung über `CareTeam.participant.role`; bleibt 0.1.0 | verwerfen | nein | **(c)** (nur NICE, Entscheidung 16) |
| E15 | `socialSituation` (primarycare, CodeableConcept, 0.1.0) | Bildungsstand – `educationalLevel`, C, nur ICHOM | `educationalLevel` | Definition erweitern; bleibt 0.1.0 | verwerfen | nein | **(c)** (nur ICHOM) |
| E16 | `recistResponse` (surveillance, code, 0.2.0) | Ansprechen nach definitiver Radiochemotherapie – `responseAfterChemoradiotherapy`, A, Pflicht: S3 LK QI 13, QI 15 | `responseAfterChemoradiotherapy` (treatment nach G1, code; Fundstellen und Code-Zuordnung aus dem offenen Punkt der Kopie) | Anlass erweitern (Fassung aus e1; formal nicht brechend, aber Ausdehnung des Geltungsbereichs); bliebe 0.2.0 | – | nein; `postInductionRestaging` gilt nur nach neoadjuvanter Therapie, `ctThoraxFinding` deckt NSCLC III vor Durvalumab teilweise | **(a)**; Doppelerfassung mit `ctThoraxFinding` klären |
| E17 | `riskFactorAndAlert` (primarycare, CodeableConcept, 0.1.0) | Gegenanzeigen einer Immuntherapie (Autoimmunerkrankung, HIV, Hepatitis B/C) – `immunotherapyRiskFactors`, B; sensibel | `immunotherapyRiskFactors` (treatment, Prüfung vor ICI-Start) | Aufzählung in `definition_de` ergänzen; bleibt 0.1.0 / v0.1; die 4 Codes stehen schon unter extensible | – | nein; `hivCoinfectionMonitoring` (surveillance) betrifft den Verlauf unter Therapie | **(b)**, d. h. nur die Aufzählung ergänzen; kein Versionssprung |
| E18 | `advanceCarePlanning` (palliative, boolean, 0.1.1) | Status statt ja/nein, mit Datum – `advanceCarePlanning`, B; sensibel | Status-Element (code + dateTime) | boolean → code + dateTime; 0.1.1 → 0.2.0, ID v0.2; `advanceDirectiveDocument` (`isPartOf`) umstellen | zurückstellen | nein (`goalOfCare`, `treatmentLimitation`, `preferredPlaceOfCareAndDeath` sind Inhalte, kein Status) | **(b)**: ein Status-Element neben dem boolean wäre redundant; Codes (713603004, 713615000, 713662007, 714747005) sind geprüft |
| E19 | `anxietyHadsScore` (palliative, integer, 0.2.0) | Angst-Screening unabhängig vom Instrument (HADS-A, GAD-2, MIDOS, IPOS) – `anxietyHadsScore`, A, Pflicht: S3 Pall Empf. 17.4; sensibel | instrumentenneutrales Angst-Screening (CodeableConcept + integer); HADS-A als Teilangabe | Bedeutungsänderung (nur HADS-A); bleibt 0.2.0 / v0.2 (nach Tag 0.3.0) | – | nein | **(a)** |
| E20 | `dyspneaIntensityNrs` (palliative, integer 0–10, 0.2.0) | Bezug je Messung (aktuell oder 24 h; Ruhe oder Belastung) – A, Pflicht: S3 Pall QI 1; kategoriale Skala, VAS, Borg | Teilangabe „Bezug der Messung“ (code, `isPartOf`); der Zeitstempel kommt aus `Observation.effective[x]` | Komponente bzw. anderer Datentyp für weitere Skalen; bleibt 0.2.0 / v0.2 (nach Tag 0.3.0) | weitere Skalen zurückstellen | nein (`dyspneaEpisodes`, `dyspneaProxyAssessment` betreffen andere Angaben) | **(a)** für den Bezug; **(c)** für weitere Skalen |
| E21 | `psychoOncologyContact` (primarycare, CodeableConcept, 0.1.0) | Status (angeboten, vermittelt, durchgeführt, abgelehnt), durchführende Stelle – `psychoOncologicalDiagnosticInterview` (A, QI 4), `psychosocialCounsellingOffer` (A, QI 6), `psychoOncologyCareDocumentation` (A, PSO Kap. 12.2.4); alle sensibel | die drei Kandidaten als eigene Elemente; Phase prüfen (Angaben gelten ab Diagnose, G1) | Status im Element; Bedeutungsänderung, bleibt aber 0.1.0 / v0.1 (nie veröffentlicht) | – | nein (`psychiatricConsultation`, `subjectivePsychosocialSupportNeed` betreffen andere Angaben) | **(a)** für QI 4 und QI 6; das Element bleibt bei „durchgeführt“ |
| E22 | `rehabilitationAndSocialCounselling` (followup, CodeableConcept, 0.1.0) | Selbsthilfe – `selfHelpGroupInformation`, A, Pflicht: S3 PSO QI 2; Sozialdienst ab Diagnose – `socialServiceCounselling`, A, Pflicht: DKG-Kennzahl 6, EB 1.5.2 | `selfHelpGroupInformation` (followup, dateTime); `socialServiceCounselling` als eigenes Element der Phase `treatment` (G1) | Selbsthilfe in Definition und Bezeichnung; bleibt 0.1.0 (Code 698631004 im offenen Punkt vorbereitet) | – | teilweise: `oncologicalBaselineScreening` erfasst sozialrechtliche Fragen, keinen Sozialdienstkontakt | **(a)** für beide; QI 2 braucht das Datum der Information |
| E23 | `systemicTherapyRegimen` (surveillance, CodeableConcept, 0.1.1) | neoadjuvante und adjuvante Systemtherapie, Therapieart, Protokoll – `systemicTherapyRegimen`, A, Pflicht: S3 LK QI 3, 13, 14, 16; DKG-Kennzahl 28 | Regime der Phase `treatment` als eigenes Element; Stellung über `systemicTherapySetting` (vorhanden) | Bedeutungsänderung; 0.1.1 → 0.2.0, ID v0.2; 9 Entwürfe verweisen auf `systemicTherapyRegimen.v0.1` | – | teilweise: `systemicTherapySetting` (Stellung; QI 13 Zähler in beiden) | **(a)**; danach die Teilangaben der Phase `treatment` (`systemicTherapySetting`, `systemicTherapyCycleCount`, `systemicTherapyEndReason`, `systemicTherapyPeriod`, `plannedSystemicTherapyDuration`) per `isPartOf` an das neue Element hängen |
| E24 | `reasonForEncounter` (primarycare, CodeableConcept, 0.1.0) | Symptome bei Erstdiagnose – `presentingSymptom`, B | `presentingSymptom` (diagnostics, mit „asymptomatisch“ und „Zufallsbefund“); Fundstellen Tab. 18 und Onkopedia NSCLC Kap. 4 dorthin | – | Kopie belassen (Codes und Fundstellen im Element) | teilweise: `initialClinicalEvaluation` (ohne Symptomliste) | **(a)**: Fundstellen ins neue Element; die 9 Codes als Beispielwerte (extensible) in `reasonForEncounter` behalten |
| E25 | Regelfrage (mehrere) | Fundstellen, die nur nicht umgesetzte Angaben stützen: `riskFactorAndAlert` Empf. 8.88, `advanceDirectiveDocument` Empf. 8.9, `wishToDie` Empf. 20.6, `comorbidity` ESMO, `painType` QI 2, `psychoOncologyContact` QI 6 Zähler | – | – | – | Empf. 8.9 auch in `decisionMakingCapacity` | Regel aus e2 einheitlich anwenden: solche Fundstellen in `issues` (mit Fundort), wie bei `recistResponse` und `dyspneaIntensityNrs` umgesetzt. Ausnahme: Die Definition nennt die Fundstelle selbst (`wishToDie` Empf. 20.5) |
| E26 | Pflichtlücken (mehrere) | A-Kandidaten aus den Ergänzungen ohne Entwurf: ECOG bei Erstdiagnose (`ecogPerformanceStatus`, QI 2, Kennzahl 26), perioperative Komplikation mit Clavien-Dindo (`postoperativeComplication`, Kennzahlen 14 und 15, oBDS 13.5), SPV-Struktur (`specialisedPalliativeCareService`, Pall QI 11) | Entwürfe in `diagnostics`, `treatment` bzw. `palliative` (G1/G2) | – | zurückstellen | nein | **(a)**: Entwürfe nachziehen (Codes in e2 recherchiert) |

## Prüfläufe

| Lauf | Ergebnis |
| --- | --- |
| Entwurfsprüfung über `entwuerfe/ergaenzungen` (Schema, Pflichtfelder, Konventionen) | 40/40 OK (nach den Korrekturen) |
| `scripts/verify-terminology.py` über die 2 geänderten Kopien (MII TermServ, mTLS) | OK 7, UNVERIFIABLE 1 (ICF b440, am Server nicht vorhanden, wie im Bestand). Die Korrekturen ändern keine Codes. |
| `scripts/verify-terminology.py` über alle 40 Kopien | OK 166, LOCAL 8, UNVERIFIABLE 5; keine Abweichung der Anzeigetexte, kein inaktiver Code |
| Strukturvergleich Kopie ↔ Bestand (nach den Korrekturen) | nur angehängte Listen und Texte sowie neue Schlüssel `issues` und `value_set.notes`; einzige Verschiebung: `psychoOncologyContact.standard_mappings` (Einfügung an Position 0) |
| Formtreue `yaml.safe_dump(allow_unicode=True, sort_keys=False, width=100)` | 40/40 Kopien, 40/40 Originale |
| Zitate gegen `kandidaten.json` | 46/46 zeichengleich; kein Zitat aus Teil 04 oder Teil 08; keines über 600 Zeichen |
| Abgleich der Fundstellen mit den 161 Entwürfen | 13 Überschneidungen, bewertet im Abschnitt „Passung“ |
| Quellenfassungen | aus den Teilberichten übernommen (geprüft 2026-12-03/04); keine neuen Quellen in diesem Schritt, daher kein erneuter Abruf |

## Hinweise für die Übernahme

- `docs/audit-log.md` §18 anlegen; alle 40 Kopien verweisen darauf.
- Glossar-Pflicht: Begriffe aus den offenen Punkten (u. a. ILD, CIRS-G, Whooley-Test, DN4, painDETECT, GAD-2) bei der Übernahme mit Rückfrage in `GLOSSARY.md` ergänzen (e1, offener Punkt 5).
- Folgen jeder Entscheidung (b) mit ID-Wechsel: Verweise in `related_elements` der Bestandselemente und der Entwürfe auf die neue ID umstellen.

## Umsetzung der Entscheidungen (2026-12-04)

- **Grundlage:** `01-entscheidungen.md` (verbindlich: Grundsatzregeln, Spalte „Umsetzung“, Liste der zusätzlichen Entwürfe mit festen Namen und Phasen). Wo die Entscheidung von der Empfehlung oben abweicht, gilt `01-entscheidungen.md`.
- **KI-Unterstützung:** Claude Code (Opus 5.5) als KI-Agent; Änderungen und Prüfläufe mit Skripten; nicht fachlich geprüft.
- **Umfang:** 30 der 40 Kopien geändert; 2 Kopien neu angelegt, nur wegen des Verweises auf die neue ID von `advanceCarePlanning` (`primary-care/treatmentIntent.yaml`, `primary-care/patientGoalsAndPreferences.yaml`); 10 Kopien unverändert (`cancerDiagnosis`, `laboratoryPanelSurveillance`, `painIntensityNrs`, `prophylacticCranialIrradiationStatus`, `qolEortcQlqC30`, `recurrenceOrSecondPrimary`, `smokingStatus`, `standardizedAssessmentScore`, `tumorHistology`, `adverseEventCtcaeGrade`). Die Originale unter `elements/` sind unverändert.
- **Form:** Ein offener Punkt, den ein zusätzlicher Entwurf übernimmt, endet mit „Abgedeckt durch den Entwurf <id> (Gesamtprüfung 2026-12-04); Verweis gilt nur, wenn dieser freigegeben wird.“ Fundorte und vorbereitete Codes bleiben im Text. G1: „Gleiche Angabe in Phase <x>: <id> (G1).“ Entscheidungen (c): „Zurückgestellt (Gesamtprüfung 2026-12-04, ergaenzungen-<n> (c))“ bzw. „Verworfen (…)“. G2 (Regel R8): Trägt ein Entwurf `isPartOf` auf ein Bestandselement mit Kopie, trägt die Kopie `hasPart` zurück.
- **Versionierung:** Versionssprung nur bei `advanceCarePlanning` (siehe „Geänderte ids“). In allen anderen geänderten Kopien ist der letzte `provenance.history`-Eintrag um „; Gesamtprüfung 2026-12-04 (…)“ verlängert. Im Prüfeintrag vom 2026-12-04 steht als Methode „Ergänzung aus der Quellen-Extraktion 2026-12-03/04 (KI-Agent mit KI-Gegenprüfung und Gesamtprüfung)“, dazu der neue Umfang und das neue Ergebnis. Der Bericht im Prüfeintrag bleibt `09-entwuerfe/e1.md` bzw. `e2.md`; dort steht je ein Abschnitt „Nach der Gesamtprüfung (2026-12-04)“. `advanceCarePlanning` und die 2 neuen Kopien verweisen auf diesen Bericht.

| Frage | Ziel | Umsetzung | Status |
| --- | --- | --- | --- |
| ergaenzungen-1 | `distressThermometerScore` | `isPartOf` `psychosocialDistressScreening`; offener Punkt verweist auf den Entwurf (Hinweis auf `oncologicalBaselineScreening` bleibt) | umgesetzt |
| ergaenzungen-2 | `earlyPalliativeReferral` | `hasPart` `palliativeCareOfferDate`; offener Punkt verweist auf den Entwurf; Mapping `ServiceRequest.authoredOn` unverändert; keine neue ID | umgesetzt |
| ergaenzungen-3 | `psychoOncologyReferral` | offener Punkt verweist auf `psychoOncologySupportInformation`; der abgeleitete Folgepunkt nennt den Entwurf | umgesetzt |
| ergaenzungen-4 | `spiritualNeedsAssessment` | offener Punkt verweist auf `spiritualCareDocumentation` | umgesetzt |
| ergaenzungen-5 | `symptomAssessmentInstrument` | `isPartOf` `palliativeNeedsAssessment`; offener Punkt verweist auf den Entwurf; DKG-Kennzahl 30 (ab Stadium IV) verweist auf `palliativeNeedsAssessmentTreatment` (treatment, G1) | umgesetzt |
| ergaenzungen-6 | `opioidDailyOmme` | `dependsOn` `opioidTherapyStatus` (der Tagesbedarf setzt die Opioidtherapie voraus); offener Punkt verweist auf den Entwurf. `laxativeProphylaxisWithOpioid` ist ein Entwurf außerhalb dieses Schritts und hängt weiter an `opioidDailyOmme` | teilweise |
| ergaenzungen-7 | `painType` | Fundstelle QI 2 mit Fundort in den offenen Punkt verschoben; zurückgestellt | umgesetzt |
| ergaenzungen-8 | `wishToDie` | Empf. 20.6 mit Fundort in den offenen Punkt verschoben; zurückgestellt; Empf. 20.5 bleibt (die Definition nennt sie) | umgesetzt |
| ergaenzungen-9 | `phq9DepressionScore` | `isPartOf` `depressionScreening`; offener Punkt verweist auf den Entwurf | umgesetzt |
| ergaenzungen-10 | `ecogPerformanceStatusSurveillance` | `hasPart` `performanceStatusLimitationCause`; offener Punkt verweist auf den Entwurf | umgesetzt |
| ergaenzungen-11 | `advanceDirectiveDocument` | Empf. 8.9 mit Fundort in den offenen Punkt zur vertretenden Person verschoben; dieser verweist auf `healthCareProxyPerson`; Notfallplan zurückgestellt (c) | umgesetzt |
| ergaenzungen-12 | `brainMriFinding` | zurückgestellt (c) | umgesetzt |
| ergaenzungen-13 | `comorbidity` | ESMO-Fundstelle mit Fundort in den ILD-Punkt verschoben; ILD-Beurteilung und Komorbiditätsscore zurückgestellt (c) | umgesetzt |
| ergaenzungen-14 | `coTreatingProviderContact` | verworfen (c): nur NICE | umgesetzt |
| ergaenzungen-15 | `socialSituation` | verworfen (c): nur ICHOM | umgesetzt |
| ergaenzungen-16 | `recistResponse` | Anlass nicht erweitert; offener Punkt verweist auf `responseAfterChemoradiotherapy`, mit den 5 Fundorten und dem Hinweis auf die Doppelerfassung mit `ctThoraxFinding`; der Punkt zu QI 13 und QI 15 nennt die ID | umgesetzt |
| ergaenzungen-17 | `riskFactorAndAlert` | Aufzählung in `definition_de` um die Gegenanzeigen einer Immuntherapie ergänzt (Autoimmunerkrankung, HIV-Infektion, Hepatitis B oder C); kein Versionssprung (0.1.0, nie veröffentlicht); Empf. 8.88 nach ergaenzungen-25 in den offenen Punkt verschoben | umgesetzt |
| ergaenzungen-18 | `advanceCarePlanning` | brechend: boolean → code, Bindung required, Kardinalität 1..1 → 0..* (je Statusänderung ein Eintrag), 4 Statuswerte (713603004, 713662007, 713615000, 714747005; am MII TermServ geprüft); „nicht angeboten“ = kein Eintrag; Definition, Mapping und `value_set.notes` angepasst; 0.2.0, ID v0.2; neuer `history`-Eintrag 0.2.0 und Prüfeintrag zur Terminologie; Verweise umgestellt (siehe „Geänderte ids“) | umgesetzt |
| ergaenzungen-19 | `anxietyHadsScore` | `isPartOf` `anxietyScreening`; offener Punkt verweist auf den Entwurf; der Punkt zur Fremdeinschätzung nennt Empf. 17.4 als Pflichtgrundlage des Entwurfs | umgesetzt |
| ergaenzungen-20 | `dyspneaIntensityNrs` | (a) `hasPart` `dyspneaMeasurementContext`, offener Punkt zum Bezug verweist auf den Entwurf; (c) weitere Skalen zurückgestellt | umgesetzt |
| ergaenzungen-21 | `psychoOncologyContact` | Angebot des diagnostischen Gesprächs und der Beratung verweisen auf `psychoOncologicalDiagnosticInterview` und `psychosocialCounsellingOffer`; G1-Hinweis auf `followup`, nur für das durchgeführte Gespräch (371585000); das Element bleibt bei „durchgeführt“. Die Dokumentation nach PSO Kap. 12.2.4 ist nicht entschieden und nicht entworfen | umgesetzt |
| ergaenzungen-22 | `rehabilitationAndSocialCounselling` | Selbsthilfe verweist auf `selfHelpGroupInformation` (Code 698631004 und die Fundstellen Empf. 4.7 und QI 2 im Entwurf übernommen); Sozialdienst ab Diagnose verweist auf `socialServiceCounselling`, mit G1-Hinweis `treatment` | umgesetzt |
| ergaenzungen-23 | `systemicTherapyRegimen` | neoadjuvante und adjuvante Systemtherapie verweisen auf `systemicTherapyRegimenTreatment`, mit G1-Hinweis `treatment`; QI 13 Zähler bleibt in beiden Elementen. Die `isPartOf`-Verweise der Teilangaben tragen die Entwürfe | umgesetzt |
| ergaenzungen-24 | `reasonForEncounter` | Fundstellen S3-LL Tab. 18 und Onkopedia NSCLC Kap. 4 entfernt (im Entwurf `presentingSymptom` übernommen); die 9 Symptomcodes bleiben als Beispielwerte (Bindung extensible, nicht strenger); `value_set.notes` und offener Punkt verweisen auf den Entwurf | umgesetzt |
| ergaenzungen-25 | `riskFactorAndAlert`, `advanceDirectiveDocument`, `wishToDie`, `comorbidity`, `painType`, `psychoOncologyContact` | Regel (i) angewendet: Empf. 8.88, Empf. 8.9, Empf. 20.6, ESMO-ILD, Pall QI 2 und PSO QI 6 Zähler mit Fundort in `issues`; Ausnahme `wishToDie` Empf. 20.5. `decisionMakingCapacity` ist ein neuer Entwurf ohne Kopie | umgesetzt |
| ergaenzungen-26 | `ecogPerformanceStatus`, `postTherapyComplication`, `palliativeCareTier` | offene Punkte verweisen auf `ecogPerformanceStatusDiagnostics` (mit G1-Hinweisen `diagnostics` und `surveillance`), `postoperativeComplication` (perioperative Phase und Clavien-Dindo) und `specialisedPalliativeCareService` (`hasPart`, weil der Entwurf `isPartOf` trägt) | umgesetzt |
| Regel R1 (code-Bindung) | `advanceCarePlanning` | code nur mit required: erfüllt (4 SNOMED-CT-Codes) | umgesetzt |
| Regel R8 (G1/G2) | alle Kopien | G1-Hinweise in `adverseEventCtcae`, `ecogPerformanceStatus`, `ecogPerformanceStatusSurveillance`, `psychoOncologyContact`, `rehabilitationAndSocialCounselling`, `systemicTherapyRegimen`. Gegenverweise `hasPart` für Entwürfe mit `isPartOf` auf Bestandselemente mit Kopie: `treatmentDecisionDocumentation` (goalOfCare, artificialNutritionHydration, treatmentLimitation), `curativeTreatmentModality` (chemoradiotherapySequence), `advanceCarePlanning` (preferredPlaceOfCareAndDeath), `palliativeCareTier` (specialisedPalliativeCareService). Bestandselemente ohne Kopie: siehe „Offen“ | teilweise |
| r1-7 | `earlyPalliativeReferral` | (a) beide Elemente behalten; keine Änderung an der Kopie nötig | nicht betroffen |
| r4-1 | `systemicTherapyRegimen` | wie ergaenzungen-23; die Verweise der Entwürfe stellt deren Bearbeitung um | umgesetzt |
| r4-3 | `curativeTreatmentModality` | G2 bestätigt; `hasPart` `chemoradiotherapySequence` in der Kopie | umgesetzt |
| r4-4 | `distressThermometerScore`, `symptomAssessmentInstrument`, `socialSituation` | Sammelelement `oncologicalBaselineScreening`; Verknüpfung erst nach Freigabe der Einzelelemente, daher keine Änderung an den Kopien | nicht betroffen |
| r4-6 | `adverseEventCtcae` | offener Punkt verweist auf `adverseEventCtcaeTreatment`, mit G1-Hinweis `treatment`; die vorgemerkten Fundorte, Codes (405569006, 235605005) und der oBDS-Pfad sind im Entwurf übernommen | umgesetzt |
| r5-3 | `comorbidity` | eigenes Element `depressionDiagnosisSeverity` mit `specializes`; keine Änderung an der Kopie nötig | nicht betroffen |
| r5-5 | `treatmentDecisionDocumentation` | BSC als Ziel in `goalOfCare`; keine inhaltliche Änderung an der Kopie (nur der Gegenverweis nach R8) | nicht betroffen |

Bewusst belassen (keine Fundstelle ohne umgesetzte Angabe im Sinn von ergaenzungen-25): `palliativeCareTier` QI 11 (der Indikator braucht Stufe und Struktur); `postTherapyComplication` oBDS 13.5, DKG-Kennzahl 15, ICHOM und die Codes 233801001 und 1366730005 (Komplikationen fallen auch in der Nachsorge auf); `rehabilitationAndSocialCounselling` DKG-Kennzahl 6, Erhebungsbogen 1.5.2 und oBDS 25.1 (Sozialdienst auch in der Nachsorge); `psychoOncologyContact` QI 4, Empf. 7.6, Empf. 8.2 und Kap. 12.2.4 (ergaenzungen-25 nennt nur QI 6 Zähler). Diese Fundstellen stehen auch im jeweiligen Entwurf.

Abweichung vom Wortlaut des Auftrags bei ergaenzungen-18: Das Datum steht in `Procedure.performed[x]`, nicht in `effective[x]`. Das Mapping war schon vorher MII KDS Prozedur, und Procedure hat kein `effective[x]`. Die Ablehnungen 713615000 und 714747005 sind *situation* und nicht im ValueSet `procedures-sct`, an das `code.coding:sct` required gebunden ist. Sie werden deshalb als Procedure 713603004 bzw. 713662007 mit `status` not-done und `statusReason` abgebildet. Offener Punkt dazu im Element.

### Geänderte ids

| alte ID | neue ID | Grund | Verweise |
| --- | --- | --- | --- |
| `mihub.lung.palliative.advanceCarePlanning.v0.1` | `mihub.lung.palliative.advanceCarePlanning.v0.2` | ergaenzungen-18 (b): boolean → code ist nach howto §C brechend; 0.1.1 → 0.2.0. Nicht 0.3.0, weil 0.2.0-rc.1 noch nicht getaggt ist und das Element dort bei 0.1.1 steht (`docs/releases/v0.2.0-rc.1.md`: 16 Elemente mit 0.2.0, `advanceCarePlanning` nicht darunter). Die frühere ID steht in `provenance.history[].id` des Eintrags 0.1.0 (den nie veröffentlichten Eintrag 0.1.1 führen die Folgerungen aus der Gesamtprüfung mit 0.2.0 zusammen, siehe unten) | umgestellt in den Kopien `advanceDirectiveDocument` (`isPartOf`), `treatmentDecisionDocumentation`, `treatmentIntent` und `patientGoalsAndPreferences` (je `dependsOn`). Der Entwurf `preferredPlaceOfCareAndDeath` (`isPartOf`) steht bereits auf v0.2. In den Kopien und Entwürfen gibt es keinen Verweis auf v0.1 mehr. Unter `elements/` verweisen 4 Bestandselemente bis zur Übernahme auf v0.1 |

### Prüfläufe

| Lauf | Ergebnis |
| --- | --- |
| Entwurfsprüfung (Schema und Konsistenzregeln von `scripts/validate.py`) über `entwuerfe/ergaenzungen` allein | 30/42 OK. Die 14 Meldungen in 12 Dateien sind nur „keine id eines existierenden Datenelements“ für Entwürfe: 9 zusätzliche Entwürfe der Gesamtprüfung und 5 Entwürfe unter `entwuerfe/neu` (`chemoradiotherapySequence`, `goalOfCare`, `artificialNutritionHydration`, `treatmentLimitation`, `preferredPlaceOfCareAndDeath`). Sonst keine Meldung |
| Entwurfsprüfung über `entwuerfe/ergaenzungen` und `entwuerfe/neu` zusammen | 228/228 OK; alle Verweisziele aufgelöst (die 25 zusätzlichen Entwürfe liegen vor) |
| `scripts/verify-terminology.py` (MII TermServ, mTLS) über die 32 geänderten Kopien | 141 Codings: OK 133, LOCAL 4, UNVERIFIABLE 4 (ICF b440 und 3 MedDRA-Codes, wie im Bestand); Exit-Code 0; Anzeigetexte in allen 133 Fällen wie vom Server. Die 4 neuen Statuswerte von `advanceCarePlanning` sind aktiv; 713603004 und 713662007 liegen in `procedures-sct`, 713615000 und 714747005 nicht (`$validate-code`) |
| Text- (difflib) und Strukturvergleich Kopie ↔ `elements/` | nur Ergänzungen (angehängte Listeneinträge, angehängte Texte, neue Schlüssel `related_elements`, `issues`, `value_set.notes`, `provenance.history[].id`). Gewollte Abweichungen: `advanceCarePlanning` (brechende Änderung: `id`, `definition_de`, `datatype`, `cardinality`, Bindung, Mapping, Version; offene Punkte „ACP-Status“ und Bestätigung erledigt, Repräsentation neu gefasst, Angebot ohne Entscheidung neu); `related_elements[].target` v0.1 → v0.2 in 4 Kopien; `riskFactorAndAlert.definition_de` (ergaenzungen-17); `psychoOncologyContact.standard_mappings` (oBDS an Position 0, schon vor diesem Schritt). Entfernte Zeilen sonst nur durch Zeilenumbruch angehängter Texte |
| Formtreue `yaml.safe_dump(allow_unicode=True, sort_keys=False, width=100)` | 42/42 Kopien |
| Inhalt | keine Priorität, keine personenbezogenen Angaben, keine lokalen Pfade in Kopien und Berichten; keine neuen Zitate |

### Offen

1. Freigabe je Element. Die Verweise „Abgedeckt durch den Entwurf …“ und die Beziehungen auf Entwürfe gelten nur, wenn der jeweilige Entwurf freigegeben wird. Wird ein Entwurf abgelehnt, den offenen Punkt wieder öffnen und die Beziehung entfernen.
2. `docs/audit-log.md` §18 anlegen. Alle Kopien verweisen darauf, ebenso der `history`-Eintrag 0.2.0 von `advanceCarePlanning`.
3. Gegenverweise `hasPart` (Regel R8) in Bestandselementen ohne Kopie: `tumorBoardDecision` (8 Entwürfe), `cancerTreatmentHistory` (4), `tnmStage` (2: cTNM, pTNM), `diagnosticReportDocument` (2: `structuredPathologyReport`, `resectionPathologyReport`). Bei der Übernahme Kopien anlegen oder die Gegenrichtung bei der Freigabe ergänzen.
4. `laxativeProphylaxisWithOpioid` (Entwurf) per `dependsOn` auf `opioidTherapyStatus` beziehen (ergaenzungen-6).
5. `advanceCarePlanning`: Für „angeboten, noch nicht entschieden“ gibt es keinen Code. Bei der Freigabe die Abbildung der Ablehnung bestätigen (not-done mit statusReason oder Observation). Bei der Übernahme von Altdaten ist false nicht eindeutig zuzuordnen.
6. PSO Kap. 12.2.4 (Kandidat `psychoOncologyCareDocumentation`) ist weder entschieden noch entworfen.
7. ergaenzungen-16: Doppelerfassung zwischen `responseAfterChemoradiotherapy` und `ctThoraxFinding` (NSCLC III vor Durvalumab) klären.
8. Glossar-Pflicht bei der Übernahme: neue Begriffe aus den offenen Punkten und Werten (u. a. ACP-Statuswerte, GAD-2, Whooley-Test, Clavien-Dindo, SPV-Strukturen, DN4, painDETECT, CIRS-G) mit Rückfrage in `GLOSSARY.md` ergänzen.
9. Aus den Berichten e1 und e2 weiter offen und nicht Gegenstand der Gesamtprüfung: neoadjuvante Therapie als Wert in `curativeTreatmentModality` oder nur über `systemicTherapySetting`; Ausgangsbefunde vor ICI-Start (`laboratoryPanelSurveillance`); QLQ-LC29; Merkmal Erstdiagnose/Rezidiv zu `cancerDiagnosis`; PCI-Entscheidungsgrundlage; einheitliche Form der Prüfeinträge.

## Gegenprüfung der Umsetzung

- **Datum:** 2026-12-04
- **Auftrag:** Die Umsetzung der Entscheidungen in den 42 Kopien unter `entwuerfe/ergaenzungen/` unabhängig prüfen, mit der Haltung „Fehler finden“; Fehler direkt korrigieren.
- **KI-Unterstützung:** Claude Code (Opus 5.5) als KI-Agent; Vergleiche und Prüfläufe mit Skripten; nicht fachlich geprüft.
- **Grundlage:** `01-entscheidungen.md` (Grundsatzregeln R1–R10, Spalte „Umsetzung“, Liste der zusätzlichen Entwürfe); die vollständigen Fragen mit Optionen und Empfehlungen; `docs/howto-add-element.md` §B und §C. Verglichen wurde jede Kopie mit `elements/` und mit dem Stand vor diesem Lauf.

### Vorgehen

| Prüfpunkt | Vorgehen |
| --- | --- |
| Entscheidungen | Jede Frage ergaenzungen-1 bis -26 sowie r1-7, r4-1, r4-3, r4-4, r4-6, r5-3 und r5-5 gegen die Kopie und gegen den Zielentwurf gelesen |
| Nur Ergänzungen | Text-Diff (difflib) und Strukturvergleich jeder Kopie mit `elements/` und mit dem Stand vor dem Lauf; jede Abweichung, die kein Anhängen ist, einzeln bewertet |
| Nichts verloren | Jeder entfernte oder umformulierte Satz der offenen Punkte gegen die Kopie und gegen den Zielentwurf gesucht (Fundorte, Codes, Hinweise) |
| Verweise | Alle IDs in den Kopien gegen Bestand, Kopien und Entwürfe; Gegenrichtung `isPartOf`/`hasPart` zwischen Kopien und Entwürfen; Verweise auf `advanceCarePlanning` in `elements/`, Kopien und Entwürfen; Textverweise auf `advanceCarePlanning` |
| R5, R7 | verschobene Fundstellen mit vollständigem Fundort im offenen Punkt; jedes Zitat, das gegenüber `elements/` neu ist, zeichengleich in `kandidaten.json`; kein Zitat aus Teil 04 oder Teil 08 |
| Versionierung | `advanceCarePlanning` gegen howto §C (Bezugspunkt v0.1.0-rc.2; `docs/releases/v0.2.0-rc.1.md`); in den übrigen Kopien Version und ID gegen `elements/`, `history`- und Prüfeinträge |
| Terminologie | `scripts/verify-terminology.py` über alle 42 Kopien; `$validate-code` der 4 ACP-Statuswerte gegen `procedures-sct`; Profil MII Prozedur 2026.0.1 (`statusReason`) im Paket nachgelesen |

### Ergebnis

- Alle 26 Fragen ergaenzungen-1 bis -26 sind so umgesetzt, wie `01-entscheidungen.md` es verlangt. ergaenzungen-6 ist inzwischen vollständig umgesetzt: Der Entwurf `laxativeProphylaxisWithOpioid` trägt jetzt `dependsOn` auf `opioidTherapyStatus` (der Verweis auf `opioidDailyOmme` bleibt). Damit ist Punkt 4 unter „Offen“ erledigt; in der Tabelle oben gilt für ergaenzungen-6 „umgesetzt“.
- `advanceCarePlanning` ist richtig nach howto §C versioniert: brechend (Datentyp, Bindung), 0.1.1 → 0.2.0, ID `v0.2`, `uuid` und `name` unverändert, frühere ID in den `history`-Einträgen 0.1.0 und 0.1.1. Bezugspunkt der Änderung ist die veröffentlichte Fassung 0.1.0 (v0.1.0-rc.2); 0.2.0-rc.1 ist nicht getaggt. Alle Verweise sind umgestellt: 4 Kopien (`advanceDirectiveDocument`, `treatmentDecisionDocumentation`, `treatmentIntent`, `patientGoalsAndPreferences`) und der Entwurf `preferredPlaceOfCareAndDeath`. Außer den `history`-IDs verweist in Kopien und Entwürfen nichts mehr auf v0.1. Die 4 Statuswerte sind aktiv; 713603004 und 713662007 liegen in `procedures-sct`, 713615000 und 714747005 nicht. `Procedure.statusReason` ist im Profil MII Prozedur 2026.0.1 nur mit Bindung example belegt. Die Aussagen im Mapping stimmen damit.
- Die anderen 41 Kopien enthalten nur Ergänzungen und die folgenden gewollten Änderungen. Insgesamt gibt es 19 Abweichungen, die kein Anhängen sind, alle gewollt: 11 in `advanceCarePlanning` (brechende Änderung), 4 Verweisziele v0.1 → v0.2, 3 Felder durch das oBDS-Mapping an Position 0 in `psychoOncologyContact` (schon vor diesem Lauf) und 1 in `riskFactorAndAlert.definition_de` (ergaenzungen-17 (b)). Keine Version und keine ID außer bei `advanceCarePlanning` geändert.
- Weggefallene Einzelheiten der umformulierten offenen Punkte stehen im jeweiligen Zielentwurf, z. B. die Instrumente HADS, FBK, PHQ-9 und GAD-7 (`psychosocialDistressScreening`), der oBDS-Hinweis (`psychoOncologySupportInformation`), „beides“ und „unklar“ sowie MII-Profil und mCODE (`performanceStatusLimitationCause`), der Satz zum fehlenden Graduierungssystem (`adverseEventCtcaeTreatment`), Schwelle und ICD-10-Diagnostik (`depressionScreening`), Ableitung aus dem Medikationsplan und ATC N02A (`opioidTherapyStatus`), das KBV-Rollen-Pattern (`healthCareProxyPerson`) sowie die Abgrenzung zu `postInductionEvaluationDate` und `currentTumorStatus` und das fehlende Kriteriensystem (`responseAfterChemoradiotherapy`). Ausnahmen siehe Korrekturen 3 und 4.
- R5: Die 6 Fundstellen aus ergaenzungen-25 stehen mit vollständigem Fundort (Kapitel, Empfehlung bzw. QI, Grad, Seite) im offenen Punkt; Empf. 20.5 bleibt in `wishToDie`. Die 2 Fundstellen von `reasonForEncounter` stehen mit Zitat im Entwurf `presentingSymptom`. R7: 42 Zitate sind gegenüber `elements/` neu, alle 42 zeichengleich in `kandidaten.json`, keines aus Teil 04 oder Teil 08. Kein neues Zitat in diesem Lauf.
- R8: 14 Beziehungen führen von Kopien auf Entwürfe, 13 davon G2. Die Gegenrichtung ist in allen 13 Fällen vorhanden, ebenso von den 13 Entwürfen mit `isPartOf`/`hasPart` auf Bestandselemente mit Kopie. 7 G1-Hinweise in 6 Kopien stehen in der Form „Gleiche Angabe in Phase <x>: <id> (G1)“. 23 der 25 zusätzlichen Entwürfe sind in offenen Punkten als „Abgedeckt durch den Entwurf …“ genannt; `resectionPathologyReport` und `resectionSpecimen` betreffen keine Kopie.
- Form: 42/42 Kopien geben `yaml.safe_dump(allow_unicode=True, sort_keys=False, width=100)` unverändert wieder. Keine personenbezogenen Angaben und keine lokalen Pfade in Kopien und Berichten.

### Korrekturen

| # | Kopie | Feld | Änderung | Grund |
| --: | --- | --- | --- | --- |
| 1 | `advanceCarePlanning` | `provenance.verification` (Eintrag 2026-12-04, Ergänzung) | Zählung berichtigt: „offene Punkte: 2 erledigt („ACP-Status“ und dessen Bestätigung aus der Quellen-Extraktion), 1 neu gefasst (Repräsentation), 2 ergänzt (Schutzbedarf, Angebot ohne Entscheidung)“ statt „…, 1 ergänzt“. `report` nennt wieder `09-entwuerfe/e2.md`, dazu diesen Bericht | Gegenüber `elements/` sind 2 offene Punkte neu (Schutzbedarf aus der Quellen-Extraktion, Angebot ohne Entscheidung). Der Eintrag ersetzt den früheren Prüfeintrag, dessen Bericht `e2.md` sonst stillschweigend entfallen wäre |
| 2 | `spiritualNeedsAssessment` | `issues`, `provenance.history[-1].change`, `provenance.verification[-1].result` | offener Punkt ergänzt: Die Mapping-Notiz „analog advanceCarePlanning“ bezieht sich auf dessen Fassung v0.1 (boolean); die Regel dieses Elements gilt unverändert; bei der Übernahme den Verweis streichen oder auf v0.1 beziehen. `history` und Prüfeintrag verlängert | Folge der brechenden Änderung von `advanceCarePlanning` (ergaenzungen-18): Der Textverweis in einem Bestandselement mit Kopie wäre sonst irreführend. Die Mapping-Notiz selbst ist unverändert |
| 3 | `psychoOncologyContact` | `issues` (Punkt zu QI 4 und QI 6) | Satz wiederhergestellt: Für durchgeführte Gespräche fehlen weiterhin Datum und durchführende Stelle (Sozialdienst, psychoonkologische Fachkraft); als Teilangaben oder Attribute zu entscheiden (nicht Gegenstand von ergaenzungen-21) | Beim Umformulieren entfallen, obwohl ergaenzungen-21 nur den Status (angeboten, vermittelt, abgelehnt) entscheidet. Die Entwürfe `psychoOncologicalDiagnosticInterview` und `psychosocialCounsellingOffer` führen nur die anbietende Stelle eines Angebots |
| 4 | `reasonForEncounter` | `issues` (Punkt `presentingSymptom`) | Begründung wiederhergestellt: Die 9 Symptomcodes sind auch nach der Erkrankung Anlass, einen Zusammenhang mit der Tumorerkrankung zu prüfen | Begründung dafür, die Codes nach ergaenzungen-24 in diesem Element zu behalten; beim Umformulieren entfallen |

Korrektur 3 und 4 stellen Text aus dem Stand vor dem Lauf wieder her; der `history`-Eintrag nennt diese offenen Punkte schon. Keine Codes, Fundstellen, Beziehungen, Versionen oder IDs geändert. Die anderen 38 Kopien sind unverändert.

### Belassen, mit Hinweis

- `opioidDailyOmme`: `dependsOn` auf `opioidTherapyStatus` ist nicht ausdrücklich entschieden (ergaenzungen-6 nennt nur `laxativeProphylaxisWithOpioid`). Die Beziehung ist eine Ergänzung, ist dokumentiert und fachlich begründet (Tagesdosis setzt Wirkstoff und Applikationsweg voraus). Bei der Freigabe bestätigen.
- `psychoOncologyContact`: Empf. 7.6 und Empf. 8.2 sind die Referenz-Empfehlungen von QI 4 und QI 6 und verlangen das Angebot. Kap. 12.2.4 beschreibt die nicht entworfene Dokumentation. Diese Fundstellen stützen das durchgeführte Gespräch nur mittelbar. ergaenzungen-25 nennt nur QI 6 Zähler; daher belassen. Bei der Freigabe nach R5 prüfen, ob sie in den offenen Punkt gehören.
- `postTherapyComplication`: oBDS 13.5 und DKG-Kennzahl 15 betreffen perioperative Ereignisse und stehen auch im Entwurf `postoperativeComplication`. Sie stützen hier die beiden ergänzten Codes (Stumpffistel und Anastomoseninsuffizienz auch in der Nachsorge). Belassen wie oben unter „Bewusst belassen“.
- `advanceCarePlanning`: Der `history`-Eintrag 0.1.1 bleibt neben 0.2.0 stehen. Nach howto §C ergeben mehrere Änderungen zwischen zwei Releases einen Sprung; 0.1.1 ist nie veröffentlicht. Bei der Übernahme festlegen, ob die Einträge zusammengeführt werden. `docs/releases/v0.2.0-rc.1.md` nennt dann 17 statt 16 Elemente mit 0.2.0 und 34 statt 35 mit 0.1.1.
- Mehrere offene Punkte enden mit „Abgedeckt durch …“ und danach weiteren Sätzen. Die Form oben („endet mit“) ist sinngemäß eingehalten.

### Prüfläufe

| Lauf | Ergebnis |
| --- | --- |
| Entwurfsprüfung über `entwuerfe/ergaenzungen` allein | 30/42 OK; 14 Meldungen in 12 Dateien, nur „keine id eines existierenden Datenelements“ für die Entwürfe (9 zusätzliche, 5 unter `entwuerfe/neu`), wie oben |
| Entwurfsprüfung über `entwuerfe/ergaenzungen` und `entwuerfe/neu` zusammen | 228/228 OK; alle Verweisziele aufgelöst |
| `scripts/verify-terminology.py` (MII TermServ, mTLS) über alle 42 Kopien | 187 Codings: OK 174, LOCAL 8, UNVERIFIABLE 5 (ICF b440 und b280, 3 MedDRA-Codes, wie im Bestand); Exit-Code 0; Anzeigetexte in allen 174 Fällen wie vom Server |
| dasselbe über die 4 korrigierten Kopien | OK 21; Exit-Code 0 |
| `$validate-code` gegen `procedures-sct` | 713603004 und 713662007 enthalten, 713615000 und 714747005 nicht |
| Strukturvergleich Kopie ↔ `elements/` nach den Korrekturen | 19 Abweichungen, die kein Anhängen sind, alle gewollt (siehe Ergebnis) |
| Gegenrichtung G2 | 0 fehlende Gegenverweise zwischen Kopien und Entwürfen |
| Zitate | 42/42 zeichengleich mit `kandidaten.json`; kein Zitat aus Teil 04 oder Teil 08 |
| Formtreue | 42/42 |

### Offen (Ergänzung zur Liste oben)

1. Punkt 4 der Liste oben ist erledigt (siehe Ergebnis).
2. Bei der Übernahme von `advanceCarePlanning`: `history` 0.1.1 und 0.2.0 nach howto §C prüfen; Zähler in `docs/releases/v0.2.0-rc.1.md` anpassen; Mapping-Notiz von `spiritualNeedsAssessment` anpassen (Korrektur 2).
3. Bei der Freigabe von `psychoOncologyContact`: R5 für Empf. 7.6, Empf. 8.2 und Kap. 12.2.4 entscheiden; Datum und durchführende Stelle durchgeführter Gespräche (Korrektur 3).

## Folgerungen aus der Gesamtprüfung (2026-12-04)

- **Auftrag:** Folgen bestehender Entscheidungen, die keine neue fachliche Wahl verlangen, in den Kopien und den verbundenen Entwürfen umsetzen (Cluster Kopien, ACP, ECOG, Psychoonkologie, Regime, Ansprechen, Palliativbedarf).
- **KI-Unterstützung:** Claude Code (Opus 5.5) als KI-Agent; Änderungen und Prüfläufe mit Skripten; nicht fachlich geprüft.
- **Form:** In jeder geänderten Kopie ist der letzte `provenance.history`-Eintrag um „; Folgerungen aus der Gesamtprüfung (…)“ verlängert (Regel R10, eine Notiz je Datei), der Prüfeintrag vom 2026-12-04 um das Ergebnis. In den Entwürfen steht „; 2026-12-04: Folgerungen aus der Gesamtprüfung (…)“. Nur Hinweistexte, Mapping-Notizen und Beziehungshinweise geändert; keine Version und keine ID geändert, keine Codings geändert, keine neuen Zitate.

| # | Datei | Feld | Änderung | Grundlage |
| --: | --- | --- | --- | --- |
| 1 | `advanceCarePlanning` (Kopie) | `provenance.history` | Den nie veröffentlichten Eintrag 0.1.1 (2026-10-15) mit 0.2.0 zusammengeführt. Der Eintrag 0.2.0 nennt jetzt auch die nicht brechenden Änderungen seit 0.1.0 (Leitlinien-Resync, Codings, Referenzen, Mappings, Hinweise; Sprachangabe 2026-11-28); `reference` um §13, §14, `docs/reviews/2026-10-14-zweitpruefung.md` und §17 ergänzt. Eintrag 0.1.0 (ID v0.1), Version 0.2.0 und ID v0.2 unverändert | howto §C: Bezugspunkt ist die zuletzt veröffentlichte Fassung; so führen es alle 16 Bestandselemente mit 0.2.0 |
| 2 | `spiritualNeedsAssessment` (Kopie) | `standard_mappings` (fhir-mii-kds) `notes`, `issues` | „analog advanceCarePlanning“ gestrichen, die Regel (true = Procedure completed, false = keine Procedure bzw. not-done) wörtlich belassen; den offenen Punkt aus Korrektur 2 entfernt. Version 0.2.0 bleibt (Mapping-Notiz nicht brechend) | Folge von ergaenzungen-18 (b) |
| 3 | `dyspneaIntensityNrs` (Kopie) | `constraints_de` | „ein eigenes Element dafür fehlt im Katalog derzeit“ ersetzt: Die Fremdeinschätzung erfasst der Entwurf `dyspneaProxyAssessment`; Verweis gilt nur, wenn dieser freigegeben wird | Muster „Abgedeckt durch den Entwurf …“ |
| 4 | `anxietyHadsScore` (Kopie); Entwurf `anxietyScreening` | `issues` | Kopie: offener Punkt zur Fremdeinschätzung ohne Selbstauskunft (Empf. 17.4) geschlossen, geführt im Entwurf `anxietyScreening` (Ausprägung keine/leicht/mittel/stark, Kennzeichnung über `Observation.performer`); Verweis gilt nur bei Freigabe; Empf. 17.4 weiter nicht als Fundstelle. Entwurf: „Bei der Freigabe bestätigen.“ gestrichen, Entscheidung genannt | ergaenzungen-19 (a): Empf. 17.4 ist Pflichtgrundlage von `anxietyScreening` |
| 5 | `treatmentDecisionDocumentation`, `laboratoryPanelSurveillance`, `ecogPerformanceStatusSurveillance` (Kopien) | `issues` | G1-Satz ergänzt: „Gleiche Angabe in Phase treatment: …sharedDecisionDocumentation.v0.1 (G1).“, „… Phase diagnostics: …baselineLaboratoryPanel.v0.1 (G1).“, „… Phase followup: …followup.ecogPerformanceStatus.v0.1 (G1).“ (`specializes` bleibt). Die Gegenstücke trugen den Satz schon | Regel R8 |
| 6 | `ecogPerformanceStatus`, `ecogPerformanceStatusSurveillance` (Kopien); Entwurf `ecogPerformanceStatusDiagnostics` | `standard_mappings` (fhir-mii-kds) `notes`; `issues` | Hinweis ergänzt: Die LOINC-Antwortcodes der MII-ConceptMap (LA9622-2 … LA9626-3) gibt es in LOINC 2.83 nicht; richtig LA9622-7 „Fully active, able to carry on all pre-disease performance without restriction“, LA9623-5 „Restricted in physically strenuous activity but ambulatory and able to carry out work of a light or sedentary nature, e.g., light house work, office work“, LA9624-3 „Ambulatory and capable of all selfcare but unable to carry out any work activities. Up and about more than 50% of waking hours“, LA9625-0 „Capable of only limited selfcare, confined to bed or chair more than 50% of waking hours“, LA9626-8 „Completely disabled. Cannot carry on any selfcare. Totally confined to bed or chair“ (Antwortliste LL529-9 „ECOG_Performance status“). Im Entwurf „bei der Freigabe korrigieren“ durch „in den Kopien berichtigt“ ersetzt; die Meldung an die MII bleibt | sachlicher Fehler im Hinweistext, nicht brechend |
| 7 | `adverseEventCtcae` (Kopie) | `issues[1]` | „Für diesen Entwurf vorgemerkt (dort zu prüfen): …“ ersetzt durch „Übernommen in adverseEventCtcaeTreatment: Fundstellen S3-LL Lungenkarzinom 5.1, Kap. 8.5.4 (S. 276) und Kap. 8.3.1 (S. 213), Codes 405569006 und 235605005, oBDS ST/Nebenwirkungen (15.1–15.3).“ | r4-6; der Entwurf führt Fundstellen, Codes und oBDS-Mapping |
| 8 | `systemicTherapyRegimen` (Kopie); Entwurf `systemicTherapyRegimenTreatment` | Kopie: `issues[0]`, `value_set.notes`, `standard_mappings` (obds) `notes`, `standard_mappings` (fhir-mii-kds, Procedure) `path` und `notes`; Entwurf: `issues` | Offener Punkt „Repräsentation Regime“ nach der Grundsatzregel Zuschnitt gefasst: Therapieart (oBDS 16.3; MII `code.coding:systemische_therapie_art`) und Protokoll (oBDS 16.4; MII `usedCode`) sind Komponenten wie im G1-Zwilling und stehen in `value_set.notes`; offen bleibt nur die Verknüpfung der Intention über `treatmentIntent`. oBDS-Notiz: „führt sie nicht“ → „führt sie als Komponente“. MII-Procedure-Mapping (Nachtrag der Gegenprüfung): Therapieart aus dem „Kontext“ in den Pfad wie im Entwurf, Notiz „den das Element bisher nur als Freitext vorsieht“ → „den das Element als Komponente (Freitext, value_set.notes) führt“. Entwurf verweist „nach der Zuschnittsregel, wie in systemicTherapyRegimen“ | Grundsatzregel Zuschnitt; ergaenzungen-23 |
| 9 | `rehabilitationAndSocialCounselling` (Kopie) | `issues[2]` | „Abgrenzung … klären“ geschlossen: Beratung zu Rehabilitation und Sozialrecht hier, Angebot psychosozialer Beratung im Entwurf `psychosocialCounsellingOffer`, durchgeführte Beratung in `psychoOncologyContact` (wie im Erfassungshinweis des Entwurfs; Verweis gilt nur bei Freigabe). Die Überschneidung des Entwurfs mit `psychoOncologyReferral` bei „vermittelt“ bleibt dort ein eigener offener Punkt | Abgrenzung in den Entwürfen dokumentiert (ng3) |
| 10 | Entwurf `healthCareProxyPerson` | `standard_mappings` (kbv-mio) `path`, `notes` | Prüfhinweis „Verweisziele und Rolle für Betreuer:innen gegen das Profil prüfen“ durch den geprüften Stand ersetzt: KBV_PR_MIO_ULB_Consent_Statement 1.0.0, `provision.actor` 1..*, `actor.role.coding` 1..1 mit patternCoding SNOMED 54056000 Trustee, `actor.reference` 1..1 mit Zielprofil KBV_PR_MIO_ULB_RelatedPerson_Contact_Person; rechtliche Betreuer:innen (58626002) nur über RelatedPerson (fhir-r4-base). Zielprofil auch im Pfad | Profil-Snapshot (Simplifier, Projekt ulb) |

Damit sind unter „Belassen, mit Hinweis“ der Punkt zu `advanceCarePlanning` und unter „Offen (Ergänzung)“ Nr. 2 die Teile `history` und Mapping-Notiz erledigt.

### Prüfläufe

| Lauf | Ergebnis |
| --- | --- |
| Entwurfsprüfung über `entwuerfe/neu` und `entwuerfe/ergaenzungen` | 228/228 OK |
| Formtreue `yaml.safe_dump(allow_unicode=True, sort_keys=False, width=100)` | 228/228 |
| `scripts/verify-terminology.py` (MII TermServ, mTLS) über die 15 geänderten Dateien | OK 67, UNVERIFIABLE 4 (ICF b440, 3 MedDRA-Codes, wie im Bestand); Exit-Code 0. Codings unverändert |
| `$lookup` am MII TermServ für die im Text genannten Codes | LA9622-7 „Fully active, able to carry on all pre-disease performance without restriction“, LA9623-5 „Restricted in physically strenuous activity but ambulatory and able to carry out work of a light or sedentary nature, e.g., light house work, office work“, LA9624-3 „Ambulatory and capable of all selfcare but unable to carry out any work activities. Up and about more than 50% of waking hours“, LA9625-0 „Capable of only limited selfcare, confined to bed or chair more than 50% of waking hours“, LA9626-8 „Completely disabled. Cannot carry on any selfcare. Totally confined to bed or chair“ und LL529-9 „ECOG_Performance status“ aktiv (LOINC 2.83); LA9622-2, LA9623-0, LA9624-8, LA9625-5 und LA9626-3 nicht gefunden; SNOMED CT 54056000 Trustee und 58626002 Legal guardian aktiv (International 20260701) |
| MII-ValueSet `mii-vs-onko-systemische-therapie-art` (MII KDS Onkologie 2026.0.3, Paket) | CH, IM, ZS, CI, CZ, CIZ, IZ enthalten, wie in `value_set.notes` genannt |

### Offen

1. Bei der Übernahme von `advanceCarePlanning`: Zähler in `docs/releases/v0.2.0-rc.1.md` anpassen (17 statt 16 Elemente mit 0.2.0, 34 statt 35 mit 0.1.1).
2. `02-umsetzung.md`, Abschnitt „Offen“: Die Punkte zu einseitigen G1-Hinweisen gelten nur noch für Bestandselemente ohne Kopie (nicht Teil dieses Schritts).
3. Den Fehler der ConceptMap `mii-cm-onko-allgemeiner-leistungszustand-ecog-loinc` der MII melden.
