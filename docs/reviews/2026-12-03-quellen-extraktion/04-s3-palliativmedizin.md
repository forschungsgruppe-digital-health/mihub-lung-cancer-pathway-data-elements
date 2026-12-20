# Quellen-Extraktion 04: S3-Leitlinie Palliativmedizin 3.0 – Kandidaten für Datenelemente (2026-12-03)

> **Momentaufnahme (datiert, unveränderlich).** Stand 2026-12-03.
>
> **Auftrag der Maintainer:in (2026-12-03):** „Extrahiere aus folgenden Dokumenten die für die Lungenkrebsversorgung relevanten Datenelemente und überführe sie in den Katalog – recherchiere ggf. nach aktuellen Leitlinien und Informationsquellen, die zur Lungenkrebsversorgung hinzugezogen werden: […] S3-Leitlinie Palliativversorgung […].“ Dieser Schritt findet und dokumentiert nur Kandidaten.
>
> **Quelle:** S3-Leitlinie „Palliativmedizin für Patient:innen mit einer nicht heilbaren Krebserkrankung“, Langversion 3.0, Juli 2026, AWMF-Registernummer 128-001OL (Leitlinienprogramm Onkologie; federführend DGP). Laut Kap. 2.1.3 gültig bis zur nächsten Aktualisierung, längstens bis 20.07.2031. Die Herausgeberseite führt am 2026-12-03 Version 3 als aktuelle Fassung. **Der Katalog zitiert dieselbe Version (3.0, Juli 2026); es gibt keinen Versionsunterschied.**
>
> **Gelesen:** Langversion als PDF von der Herausgeberseite (792 PDF-Seiten), in Text umgewandelt. Alle Empfehlungs- und Statement-Kästen der Kapitel 4 bis 21 wurden per Skript ausgelesen (315 Kästen, dazu verknüpfte Empfehlungen) und durchgesehen; das Kapitel 24 (Qualitätsindikatoren) ganz; Hintergrundtexte gezielt in den Abschnitten zur Erfassung. Nicht gelesen: Kurzversion, Leitlinienreport, Evidenztabellen, Patientenleitlinie, Sammeldokument „Onkologische Qualitätsindikatoren“.
>
> **Seitenangaben** sind die gedruckten Seitenzahlen der Langversion (PDF-Seite minus 4), wie im Katalog üblich. Download: `https://www.leitlinienprogramm-onkologie.de/fileadmin/user_upload/Downloads/Leitlinien/Palliativmedizin/Version_3/S3_LL_Palliativmedizin_Langversion_3.0.pdf`, Zugriff 2026-12-03.
>
> **KI-Unterstützung:** Claude Code (Fable 5.2) mit KI-Sub-Agenten. Keine Person hat die Inhalte bisher geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Status:** Kandidaten, nicht fachlich geprüft, keine Aufnahme ohne Freigabe je Element (AGENTS.md Regel 1).
>
> **Gegenprüfung (2026-12-04):** Ein zweiter KI-Lauf (Claude Code, Claude Opus 5.5) hat Version, Fundstellen, Grade, Seiten, Werte und den Bezug zum Katalog unabhängig nachgeprüft und beide Dateien korrigiert. Wörtliche Zitate hat auch die Gegenprüfung nicht eingefügt; die Begründung steht in Abschnitt 8. Jede Fundstelle trägt jetzt einen Prüfvermerk (im JSON Feld `check`). Was sich geändert hat, steht in Abschnitt 8 „Änderungen der Gegenprüfung“.

## 1 Kurzfassung

- **54 Kandidaten** (nach der Gegenprüfung unverändert 54). Bezug zum Katalog: 34 neu, 19 ergänzen ein vorhandenes Element, 1 ist vorhanden (Nr. 17: nur Fundstellen nachtragen). Vorher: 37 neu, 17 ergänzen. Weitere reine Bestätigungen vorhandener Elemente stehen nicht in der Kandidatenliste, sondern im Abgleich (Abschnitt 5).
- **Nach Versorgungsabschnitt:** palliativ 47, tumorboard-therapieentscheidung 5, supportiv 1, register-uebergreifend 1.
- **Nach Priorität:** A 34, B 16, C 4. Als besonders schutzbedürftig markiert: 24.
- **Version:** Aktuell ist 3.0 (Juli 2026); am 2026-12-04 erneut geprüft: Die Herausgeberseite führt „Version 3“, die PDF dort hat dieselbe Größe und dasselbe Änderungsdatum wie die gelesene (11 858 660 Byte, 24.07.2026). Der Katalog zitiert dieselbe Fassung. Seiten, Grade und Evidenzlevel der schon zitierten Empfehlungen stimmen mit dem Katalog überein (Stichprobe: 5.3, 5.7, 6.11–6.14, 9.1, 10.1, 17.1, 17.2, 18.2, 18.3, 20.3, 21.1, 21.2).
- **Abgleich mit den 20 Palliativ-Elementen:** Alle 20 haben eine Fundstelle in der Leitlinie. 7 brauchen keine Änderung, 13 würde die Leitlinie verfeinern oder ergänzen. Mehrere dieser Verfeinerungen stehen schon als offene Punkte in den YAML-Dateien.
- **Fehlende Themen im Katalog:** Fatigue, Schlafstörungen, Übelkeit und Erbrechen, Obstipation mit Laxans-Prophylaxe, maligne intestinale Obstruktion, maligne Wunden, Delir, Unruhe, Rasselatmung, Mundtrockenheit und Mundpflege, gezielte Sedierung, Sterbedatum, Stand der Aufklärung, Therapieziel als auswertbares Merkmal, Therapiebegrenzung, Angaben zu Angehörigen und Trauerbegleitung, Struktur der spezialisierten Palliativversorgung.
- **Qualitätsindikatoren:** Das Set hat elf Indikatoren (Tab. 75). Mit dem heutigen Katalog lässt sich nur QI 10 annähernd berechnen (über `symptomAssessmentInstrument`). Die übrigen zehn brauchen Daten, die fehlen oder zu grob sind. Vier Indikatoren (QI 4, 5, 6, 11) brauchen das Sterbedatum. **Vorbehalt:** Laut Leitlinie beruht das QI-Kapitel auf der Konsultationsfassung, wird noch überarbeitet und enthält noch Inhalte der Vorversion (S. 637).
- **Was die Quelle nicht abdeckt:** Früherkennung, Diagnostik, Staging, Pathologie, Tumorboard-Ablauf, tumorspezifische Therapie, Rehabilitation und Nachsorge. Keine Datensatz- oder Feldvorgaben (kein oBDS, kein FHIR). Keine eigenen Kapitel zu lungentypischen Problemen wie Husten, Hämoptysen, Pleuraerguss, oberer Einflussstauung, Hirnmetastasen oder Kachexie; sie kommen nur am Rand vor (z. B. Tab. 10 zu Ursachen der Atemnot). Die Leitlinie gilt für alle nicht heilbaren Krebserkrankungen, nicht speziell für Lungenkrebs.
- **Geringe Bedeutung für Lungenkrebs** (Einschätzung der KI): maligne intestinale Obstruktion, maligne Wunden. **Hohe Bedeutung:** Atemnot mit Fremdeinschätzung und behandelbaren Ursachen, Notfallplan, Therapieziel, Sterbephase.
- **Keine wörtlichen Zitate:** Die Vorgaben, unter denen der KI-Agent arbeitet, lassen aus urheberrechtlichen Gründen keine Reihe wörtlicher Zitate zu. Jede Fundstelle hat deshalb eine kurze Wiedergabe in eigenen Worten (Feld „Aussage“, im JSON `paraphrase`); das Feld `quote` ist leer. Die Gegenprüfung hat jede Wiedergabe mit dem Kasten bzw. der Seite verglichen und die Stärke der Empfehlung („soll“, „sollte“, „kann“) im Prüfvermerk festgehalten. Wo der Katalog den Wortlaut einer Empfehlung schon zitiert, nennt der Prüfvermerk die YAML-Datei.
- **Prüfergebnis:** Von den 130 Fundstellen des ersten Laufs sind 122 bestätigt und 8 korrigiert (Seitenangabe, Grad oder Wiedergabe). Keine war erfunden; keine ist „nicht bestätigt“. Die Gegenprüfung hat 6 Fundstellen ergänzt (Empf. 8.8, 10.2, 10.3, 10.4; Hintergrund S. 117 und S. 558); zusammen jetzt 136.
- **Standardziele** (oBDS, MII KDS, mCODE) waren im ersten Lauf nicht geprüft. Die Gegenprüfung hat drei eingetragen und heute geprüft: Sterbedatum (oBDS Feld 20.1, XML-Schema 3.1.0, MII-Profil Tod), Mundtrockenheit (ICD-10-GM 2026 R68.2), Depression mit Schweregrad (ICD-10-GM 2026 F32/F33). Bei allen anderen ist das Feld leer.

## 2 Lesehinweise

- **Priorität A:** Ein Qualitätsindikator braucht die Angabe, oder eine Soll-Empfehlung (Grad A oder EK mit „soll“) verlangt ausdrücklich das Erfassen, Erfragen, Prüfen, Einschätzen oder Dokumentieren genau dieser Information. **B:** Eine Soll-Empfehlung verlangt eine Maßnahme oder ein Angebot, dessen Durchführung man dokumentieren würde; oder eine Sollte-Empfehlung zur Erfassung; oder die Angabe ist Voraussetzung einer Empfehlung. **C:** nur Kann-Empfehlung oder Hintergrundtext.
- **Grad:** in der Schreibweise der Leitlinie. A/B/0 = Empfehlungsgrad mit Level of Evidence (LoE); EK = Expert:innenkonsens; QI = Qualitätsindikator; Hintergrund = Text ohne Empfehlungskasten.
- **Bezug „ergaenzt X“:** Entweder ein neues Merkmal neben dem vorhandenen Element X, oder eine Änderung an X selbst. Im zweiten Fall trägt der Kandidat den Namen von X.
- **Schutzbedürftig „ja“:** über das übliche Maß von Behandlungsdaten hinaus heikel (psychische Gesundheit, Suizidalität, Weltanschauung, Entscheidungen am Lebensende, Daten Dritter).
- Wertelisten mit dem Vermerk „Vorschlag“ stammen nicht aus der Leitlinie.
- **Bezug „vorhanden X“:** Das Element X deckt den Inhalt schon ab; nur Fundstellen wären nachzutragen.
- **Prüfvermerk** (Gegenprüfung, im JSON `check`): „bestätigt“ = Nummer, Seite, Grad, Evidenzlevel, Stand und Konsens stimmen mit dem Kasten überein bzw. die Aussage steht auf der Seite; „korrigiert“ = die Angabe wurde berichtigt; „neu“ = Fundstelle von der Gegenprüfung ergänzt. Bei Empfehlungen nennt der Vermerk die Stärke laut Kasten („soll“, „sollte“, „kann“). „Zugriff“ ist das Abrufdatum der Fundstelle.

## 3 Alle Kandidaten

| Nr | Name | Bezeichnung | Abschnitt | Priorität | Bezug zum Katalog | Fundstelle | Grad |
|--:|---|---|---|:-:|---|---|---|
| 1 | `palliativeNeedsAssessment` | Erfassung der Bedürfnisse und Belastungen (mehrdimensional) | palliativ | A | ergaenzt symptomAssessmentInstrument | Empf. 5.1, S. 52 | EK |
| 2 | `specialisedPalliativeCareService` | Struktur der spezialisierten Palliativversorgung (in Anspruch genommen) | palliativ | A | ergaenzt palliativeCareTier | QI 11, S. 641–642 | QI |
| 3 | `hospiceVolunteerSupport` | Ehrenamtliche Hospizbegleitung | palliativ | B | neu | Empf. 5.31, S. 96 | EK |
| 4 | `prognosisEstimate` | Prognoseeinschätzung (Surprise Question / Prognose-Score) | palliativ | C | neu | Hintergrund, Abschnitt „Prognoseeinschätzung“, S. 53 | Hintergrund |
| 5 | `palliativeCareInTreatmentPlanning` | Palliativversorgung in der Behandlungsplanung berücksichtigt | tumorboard-therapieentscheidung | B | ergaenzt tumorBoardDecision | Empf. 5.32, S. 98 | EK |
| 6 | `illnessDisclosureStatus` | Stand der Aufklärung über Erkrankung und Prognose | palliativ | A | neu | Empf. 6.4, S. 108 | EK |
| 7 | `advanceCarePlanning` | Vorausschauende Versorgungsplanung (Advance Care Planning) – Status | palliativ | B | ergaenzt advanceCarePlanning | Empf. 6.11, S. 113 | A, LoE 2 |
| 8 | `preferredPlaceOfCareAndDeath` | Gewünschter Betreuungs- und Sterbeort | palliativ | A | neu | Empf. 6.12, S. 113 | EK |
| 9 | `healthCareProxyPerson` | Vorsorgebevollmächtigte:r / rechtliche Betreuer:in (Person) | palliativ | A | ergaenzt advanceDirectiveDocument | Empf. 6.12, S. 113 | EK |
| 10 | `emergencyPlanDocument` | Notfallplan / Notfallbogen | palliativ | A | ergaenzt advanceDirectiveDocument | Empf. 16.20, S. 396 | EK |
| 11 | `informalCaregiverPresence` | Angehörige / Bezugspersonen vorhanden | palliativ | A | ergaenzt socialSituation | Empf. 7.4, S. 122 | EK |
| 12 | `consentToInvolveRelatives` | Zustimmung zur Information und Einbeziehung der Angehörigen | palliativ | B | neu | Empf. 7.8, S. 127 | EK |
| 13 | `caregiverSupportOffer` | Unterstützungsangebot für Angehörige | palliativ | B | neu | Empf. 7.9, S. 132 | EK |
| 14 | `bereavementSupportOffer` | Trauerbegleitung für Angehörige angeboten | palliativ | B | neu | Empf. 7.12, S. 136 | A, LoE 3 |
| 15 | `goalOfCare` | Therapieziel (dokumentiert) | tumorboard-therapieentscheidung | A | ergaenzt treatmentDecisionDocumentation | QI 9, S. 641 | QI |
| 16 | `treatmentLimitation` | Therapiebegrenzung / Behandlungsgrenzen | tumorboard-therapieentscheidung | A | ergaenzt treatmentDecisionDocumentation | Empf. 6.12, S. 113 | EK |
| 17 | `treatmentDecisionDocumentation` | Dokumentation der Entscheidungen und Maßnahmen zur Behandlung – Sterbephase | palliativ | A | vorhanden treatmentDecisionDocumentation | Empf. 21.4, S. 538 | EK |
| 18 | `decisionMakingCapacity` | Einwilligungsfähigkeit | tumorboard-therapieentscheidung | B | neu | Empf. 8.9, S. 152 | EK |
| 19 | `ethicsConsultation` | Ethikberatung | tumorboard-therapieentscheidung | B | neu | Empf. 8.3, S. 149 | EK |
| 20 | `dyspneaIntensityNrs` | Atemnot-Intensität (NRS 0–10) – Zeitbezug | palliativ | A | ergaenzt dyspneaIntensityNrs | QI 1, S. 638 | QI |
| 21 | `dyspneaProxyAssessment` | Atemnot – Fremdeinschätzung | palliativ | A | neu | Empf. 21.8, S. 542 | EK |
| 22 | `dyspneaEpisodes` | Atemnotattacken | palliativ | C | neu | Hintergrund, S. 161 | Hintergrund |
| 23 | `dyspneaTreatableCause` | Behandelbare Ursache der Atemnot | palliativ | B | neu | Empf. 4.4, S. 44 | EK |
| 24 | `painIntensityNrs` | Tumorschmerz-Intensität (NRS 0–10) – Zeitbezug und Erfassungsart | palliativ | A | ergaenzt painIntensityNrs | QI 2, S. 638 | QI |
| 25 | `painType` | Schmerztyp – Ursache und Erkennungsinstrument | palliativ | C | ergaenzt painType | Hintergrund „Schmerzdiagnostik“, S. 186 | Hintergrund |
| 26 | `painLocalisation` | Schmerzlokalisation und Ausbreitung | palliativ | C | neu | Hintergrund „Schmerzdiagnostik“, S. 186 | Hintergrund |
| 27 | `breakthroughPain` | Schmerzexazerbation (Durchbruchschmerz) | palliativ | B | neu | Empf. 10.38, S. 217 | A, LoE 1+ |
| 28 | `opioidTherapyStatus` | Opioidtherapie (Wirkstoff, Stufe, Applikationsweg) | palliativ | A | ergaenzt opioidDailyOmme | QI 3, S. 639 | QI |
| 29 | `laxativeProphylaxisWithOpioid` | Laxans-Prophylaxe unter Opioidtherapie | supportiv | A | neu | QI 3, S. 639 | QI |
| 30 | `fatigueIntensity` | Fatigue – Screening und Intensität | palliativ | A | neu | Empf. 11.2, S. 227 | EK |
| 31 | `sleepDisturbance` | Schlafstörung und Tagesschläfrigkeit | palliativ | A | neu | Empf. 12.1, S. 247 | EK |
| 32 | `nauseaVomitingAssessment` | Übelkeit und Erbrechen – Vorliegen und Belastung | palliativ | A | neu | Empf. 13.1, S. 281 | EK |
| 33 | `constipationAssessment` | Obstipation – Stuhlverhalten | palliativ | A | neu | Empf. 14.1, S. 308 | EK |
| 34 | `malignantBowelObstruction` | Maligne intestinale Obstruktion (MIO) | palliativ | B | neu | Empf. 15.1, S. 326 | EK |
| 35 | `malignantWoundAssessment` | Maligne Wunde – Anamnese und Wundassessment | palliativ | A | neu | Empf. 16.1, S. 358 | EK |
| 36 | `anxietyHadsScore` | Angst-Screening – Instrument und Ergebnis | palliativ | A | ergaenzt anxietyHadsScore | Empf. 17.1, S. 408 | EK |
| 37 | `psychiatricHistory` | Psychische Vorerkrankungen (Anamnese) | palliativ | A | ergaenzt comorbidity | Empf. 17.1, S. 408 | EK |
| 38 | `psychiatricConsultation` | Psychiatrisches / psychotherapeutisches Konsil | palliativ | B | neu | Empf. 17.8, S. 422 | EK |
| 39 | `depressionScreeningTwoQuestions` | Depressions-Screening (2-Fragen-Test) | palliativ | A | ergaenzt phq9DepressionScore | Empf. 18.2, S. 450 | A, LoE 4 |
| 40 | `depressionDiagnosisSeverity` | Depression – Diagnose mit Schweregrad | palliativ | A | neu | Empf. 18.5, S. 452 | EK |
| 41 | `spiritualCareDocumentation` | Spirituelle Bedürfnisse und Interventionen (Inhalt) | palliativ | A | ergaenzt spiritualNeedsAssessment | Empf. 19.8, S. 499 | EK |
| 42 | `wishToDie` | Todeswunsch – Form, Ausprägung, Verlauf | palliativ | A | ergaenzt wishToDie | Empf. 20.5, S. 514 | EK |
| 43 | `suicidalityAssessment` | Suizidalität (Gedanken, Absichten, Pläne) | palliativ | A | neu | Empf. 20.5, S. 514 | EK |
| 44 | `dateOfDeath` | Sterbedatum | register-uebergreifend | A | neu | QI 4, S. 639 | QI |
| 45 | `lastTumorSpecificTherapyDate` | Letzte tumorspezifische Therapie (Datum, Art) | palliativ | A | ergaenzt cancerTreatmentHistory | QI 6, S. 640 | QI |
| 46 | `terminalRestlessness` | Unruhe in der Sterbephase (erfasst) | palliativ | A | neu | QI 5, S. 639 | QI |
| 47 | `deliriumAssessment` | Delir – Symptome erkannt | palliativ | A | neu | Empf. 21.11, S. 544 | EK |
| 48 | `deathRattle` | Rasselatmung | palliativ | B | neu | Empf. 21.15, S. 548 | EK |
| 49 | `dryMouth` | Mundtrockenheit (Xerostomie) | palliativ | A | neu | QI 7, S. 640 | QI |
| 50 | `oralCare` | Mundpflege durchgeführt | palliativ | A | neu | QI 7, S. 640 | QI |
| 51 | `icdDeactivation` | ICD-Schockfunktion deaktiviert | palliativ | B | neu | Empf. 21.33, S. 556 | EK |
| 52 | `palliativeSedation` | Gezielte (palliative) Sedierung | palliativ | A | neu | Empf. 21.35, S. 559 | EK |
| 53 | `artificialNutritionHydration` | Künstliche Ernährung und Flüssigkeitszufuhr (Status) | palliativ | B | neu | Empf. 21.36, S. 561 | B, LoE 2+ |
| 54 | `dyingPhaseInformationGiven` | Information über den nahenden Tod erfolgt | palliativ | B | neu | Empf. 21.5, S. 539 | EK |

## 4 Kandidaten im Einzelnen

### 1. `palliativeNeedsAssessment` – Erfassung der Bedürfnisse und Belastungen (mehrdimensional)

- **Definition:** Zeitpunkt und Ergebnis einer Erfassung der körperlichen, psychischen, sozialen und spirituellen Bedürfnisse, der Belastungen und des Informationsbedarfs von Patient:in und Angehörigen. Wiederholt und bei jeder Änderung der klinischen Lage.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** ergaenzt symptomAssessmentInstrument · **Schutzbedürftig:** nein
- **Datentyp:** dateTime (Zeitpunkt) + Ergebnis je Dimension (code oder Score des Instruments)
- **Werte / Einheit:** Dimensionen: physisch, psychisch, sozial, spirituell, Informationsbedarf. Instrumente laut Tab. 6: MIDOS 2, ESAS/ESAS-r, IPOS, Distress-Thermometer mit Problemliste. Wertebereiche der Instrumente nennt die Quelle nicht. Tab. 6 (S. 56) führt die Integrated Palliative Care Outcome Scale mit dem Kürzel „POS“.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 5.2 Information zur Palliativversorgung und Erfassen der Patient:innenbedürfnisse – Empf. 5.1 (EK, geprüft 2026, Starker Konsens), S. 52. Aussage (eigene Worte, kein Zitat): Bedürfnisse in allen vier Dimensionen, Belastungen und Informationsbedarf von Patient:in und Angehörigen sind wiederholt und bei geänderter klinischer Lage zu erfassen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 52); Stärke im Kasten: „soll“; Wortlaut schon zitiert in elements/palliative/symptomAssessmentInstrument.yaml, elements/primary-care/socialSituation.yaml. (Zugriff 2026-12-03)
  - Kap. 5.2 Information zur Palliativversorgung und Erfassen der Patient:innenbedürfnisse – Empf. 5.2 (EK, geprüft 2026, Konsens), S. 52. Aussage (eigene Worte, kein Zitat): Die Erfassung von Bedürfnissen, Belastungen und Informationsbedarf sollte mit validierten mehrdimensionalen Instrumenten erfolgen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 52); Stärke im Kasten: „sollte“; Wortlaut schon zitiert in elements/follow-up/distressThermometerScore.yaml, elements/palliative/symptomAssessmentInstrument.yaml. (Zugriff 2026-12-03)
  - Kap. 24 Qualitätsindikatoren, Tab. 75 – QI 10: Symptomerfassung mittels MIDOS oder IPOS, S. 641. Aussage (eigene Worte, kein Zitat): Zähler: Patient:innen mit Symptomerfassung per MIDOS oder IPOS; Nenner: alle Patient:innen mit nicht heilbarer Krebserkrankung in APV und SPV. *Prüfung:* bestätigt 2026-12-04: QI-Nummer, Titel und Seite in Tab. 75; Zähler und Nenner sinngemäß richtig wiedergegeben. (Zugriff 2026-12-03)
  - Kap. 24 Qualitätsindikatoren, Tab. 75 – QI 4: Symptomassessment in der Sterbephase, S. 639. Aussage (eigene Worte, kein Zitat): Zähler: Verstorbene mit Symptomassessment per validiertem Instrument in den letzten 72 Stunden vor dem Tod. *Prüfung:* bestätigt 2026-12-04: QI-Nummer, Titel und Seite in Tab. 75; Zähler und Nenner sinngemäß richtig wiedergegeben. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Das vorhandene Element hält nur das verwendete Instrument fest. QI 4 und QI 10 brauchen zusätzlich den Zeitpunkt der Erfassung; Empf. 5.1 verlangt auch den Informationsbedarf. Zu klären: eigenes Element oder Erweiterung des vorhandenen.

### 2. `specialisedPalliativeCareService` – Struktur der spezialisierten Palliativversorgung (in Anspruch genommen)

- **Definition:** Angabe, welche Struktur der spezialisierten Palliativversorgung die Patient:in erhalten hat, mit Beginn und Ende. Grundlage für den Qualitätsindikator zur spezialisierten Palliativversorgung.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** ergaenzt palliativeCareTier · **Schutzbedürftig:** nein
- **Datentyp:** CodeableConcept (mehrfach) + Period
- **Werte / Einheit:** Laut QI 11: stationär Palliativstation, Palliativdienst, palliativmedizinische Tagesklinik, stationäres Hospiz; ambulant SAPV, spezialisierte Palliativambulanz.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 24 Qualitätsindikatoren, Tab. 75 – QI 11: Spezialisierte Palliativversorgung, S. 641–642. Aussage (eigene Worte, kein Zitat): Zähler: Patient:innen, die eine spezialisierte Palliativversorgung in einer der aufgezählten stationären oder ambulanten Strukturen erhalten haben; Nenner: alle an einer Tumorerkrankung Verstorbenen. *Prüfung:* korrigiert 2026-12-04: Seite 641 → 641–642 (die QI-11-Zeile endet auf S. 642); Strukturen und Nenner wie angegeben. (Zugriff 2026-12-03)
  - Kap. 5.4.3 Spezialisierte Palliativversorgung (SPV) – Empf. 5.7 (A, LoE 3, geprüft 2026, Konsens), S. 60. Aussage (eigene Worte, kein Zitat): Bei hoher Komplexität ihrer Situation soll die Patient:in spezialisierte Palliativversorgung bekommen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 60); Stärke im Kasten: „soll“; Wortlaut schon zitiert in elements/palliative/complexityLevel.yaml, elements/palliative/palliativeCareTier.yaml, elements/surveillance/earlyPalliativeReferral.yaml. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** palliativeCareTier kennt nur die Stufe (PBP/APV/SPV), nicht die konkrete Struktur. Überschneidung mit ongoingSupportiveServices (primarycare, nennt SAPV) und earlyPalliativeReferral (surveillance) prüfen. QI 11 setzt das Sterbedatum voraus (Kandidat dateOfDeath). Das Bestandselement ongoingSupportiveServices (primarycare) führt bereits SNOMED CT 1148679005 „Specialist palliative care service“.

### 3. `hospiceVolunteerSupport` – Ehrenamtliche Hospizbegleitung

- **Definition:** Angabe, ob der Patient:in und den Angehörigen eine Begleitung durch ehrenamtliche Hospizbegleitende angeboten wurde und ob sie genutzt wird.
- **Abschnitt:** palliativ · **Priorität:** B · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** code
- **Werte / Einheit:** Vorschlag (nicht aus der Quelle): nicht angeboten | angeboten, abgelehnt | angeboten, angenommen.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 5.4.5 Hospizdienste / Ehrenamt – Empf. 5.31 (EK, geprüft 2026, Starker Konsens), S. 96. Aussage (eigene Worte, kein Zitat): Ehrenamtliche Hospizbegleitung sollte Patient:innen und Angehörigen angeboten werden, unabhängig von Alter, Versorgungsort, Krankheitsphase und Art der Palliativversorgung. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 96); Stärke im Kasten: „sollte“. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Nachbar: ongoingSupportiveServices (primarycare).

### 4. `prognosisEstimate` – Prognoseeinschätzung (Surprise Question / Prognose-Score)

- **Definition:** Ärztliche Einschätzung der verbleibenden Lebenszeit, z. B. als Antwort auf die Surprise Question oder als Wert eines Prognose-Scores. Anlass, über Palliativversorgung und Therapieziele zu sprechen.
- **Abschnitt:** palliativ · **Priorität:** C · **Bezug:** neu · **Schutzbedürftig:** ja
- **Datentyp:** code (Surprise Question) oder integer (Score)
- **Werte / Einheit:** Surprise Question: überrascht ja/nein, bezogen auf die nächsten 6–12 (bis 24) Monate. Palliative Prognosis Score: Wertebereich in der Quelle nicht genannt.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 5.2 Information zur Palliativversorgung und Erfassen der Patient:innenbedürfnisse – Hintergrund, Abschnitt „Prognoseeinschätzung“, S. 53. Aussage (eigene Worte, kein Zitat): Der Hintergrundtext beschreibt die Surprise Question als Hilfe, um den Bedarf an Beratung zur Palliativversorgung abzuschätzen, und nennt Prognose-Scores wie den Palliative Prognosis Score als sinnvoll. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Nur Hintergrundtext, keine Empfehlung. Die Leitlinie sieht die Frage als Selbstreflexion oder kollegialen Austausch vor, nicht als Pflichtdokumentation.

### 5. `palliativeCareInTreatmentPlanning` – Palliativversorgung in der Behandlungsplanung berücksichtigt

- **Definition:** Angabe, ob bei der Behandlungsplanung (z. B. im Tumorboard) neben der tumorgerichteten Therapie auch die Option Palliativversorgung für diese Patient:in geprüft wurde.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Bezug:** ergaenzt tumorBoardDecision · **Schutzbedürftig:** nein
- **Datentyp:** boolean
- **Werte / Einheit:** ja | nein
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 5.5 Gleichzeitigkeit von Palliativversorgung und tumorspezifischer Therapie – Empf. 5.32 (EK, neu 2026, Starker Konsens), S. 98. Aussage (eigene Worte, kein Zitat): Tumorgerichtete Therapie und Palliativversorgung sind in der Behandlungsplanung systematisch und individuell gemeinsam zu berücksichtigen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 98); Stärke im Kasten: „soll“; Wortlaut schon zitiert in elements/surveillance/earlyPalliativeReferral.yaml. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Empfehlung neu in Version 3.0. Die Empfehlung fordert die Berücksichtigung, nicht ausdrücklich die Dokumentation. earlyPalliativeReferral (surveillance) hält die Mitbetreuung fest, nicht die Prüfung in der Planung. Empf. 5.32 ist bereits Fundstelle des Bestandselements earlyPalliativeReferral (surveillance).

### 6. `illnessDisclosureStatus` – Stand der Aufklärung über Erkrankung und Prognose

- **Definition:** Dokumentierter Stand dessen, worüber die Patient:in aufgeklärt ist (Diagnose, Unheilbarkeit, Prognose, Therapieoptionen), mit Datum des letzten Gesprächs. Für alle Mitbehandelnden nachvollziehbar.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** neu · **Schutzbedürftig:** ja
- **Datentyp:** CodeableConcept + dateTime (ersatzweise text)
- **Werte / Einheit:** Die Quelle nennt keine Kategorien. Vorschlag nötig, z. B. je Thema: besprochen | nicht besprochen | Information nicht gewünscht.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 6.3 Gespräche über schwerwiegende Änderungen im Krankheitsverlauf – Empf. 6.4 (EK, modifiziert 2026, Konsens), S. 108. Aussage (eigene Worte, kein Zitat): Ärzt:innen führen früh strukturierte Gespräche über schwerwiegende Änderungen im Verlauf; der Stand der Aufklärung ist nachvollziehbar zu dokumentieren. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 108); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 6.3 Gespräche über schwerwiegende Änderungen im Krankheitsverlauf – Hintergrund, S. 109. Aussage (eigene Worte, kein Zitat): Weil alle Berufsgruppen die Verarbeitung begleiten, gelten Dokumentation und Austausch im Team über den Aufklärungsstand als wichtige Aufgabe. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Die Empfehlung verlangt die Dokumentation ausdrücklich. Empfehlung 2026 geändert.

### 7. `advanceCarePlanning` – Vorausschauende Versorgungsplanung (Advance Care Planning) – Status

- **Definition:** Verfeinerung des vorhandenen Elements: Status des Angebots statt ja/nein (nicht angeboten, angeboten und abgelehnt, Gespräch geführt), mit Datum. Wiederholung bei wesentlicher Änderung von Befinden und Prognose.
- **Abschnitt:** palliativ · **Priorität:** B · **Bezug:** ergaenzt advanceCarePlanning · **Schutzbedürftig:** ja
- **Datentyp:** code + dateTime (heute: boolean)
- **Werte / Einheit:** Vorschlag: nicht angeboten | angeboten, abgelehnt | Gespräch geführt. Die Quelle nennt Angebot, Ablehnung und Wiederholung, aber keine Codeliste.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 6.5 Vorausschauende Versorgungsplanung – Empf. 6.11 (A, LoE 2, modifiziert 2026, Starker Konsens), S. 113. Aussage (eigene Worte, kein Zitat): Alle Patient:innen mit nicht heilbarer Krebserkrankung sollen das Angebot einer vorausschauenden Versorgungsplanung bekommen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 113); Stärke im Kasten: „soll“; Wortlaut schon zitiert in elements/palliative/advanceCarePlanning.yaml. (Zugriff 2026-12-03)
  - Kap. 6.5 Vorausschauende Versorgungsplanung – Empf. 6.13 (EK, geprüft 2026, Starker Konsens), S. 114. Aussage (eigene Worte, kein Zitat): Die Gesprächsbegleitung ist früh und erneut bei wesentlichen Änderungen von Befinden und Prognose anzubieten. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 114); Stärke im Kasten: „soll“; Wortlaut schon zitiert in elements/palliative/advanceCarePlanning.yaml, elements/primary-care/patientGoalsAndPreferences.yaml. (Zugriff 2026-12-03)
  - Kap. 6.5 Vorausschauende Versorgungsplanung – Hintergrund, S. 117. Aussage (eigene Worte, kein Zitat): Die Planung ist ein Angebot; lehnt die Patient:in ab, ist das zu respektieren. Die Dokumentation von Inhalten und Ergebnissen gilt als hilfreich für die weitere Behandlung. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Schon als offener Punkt im YAML vermerkt (issues: ACP-Status). Keine neue Fundstelle, nur Bestätigung an Version 3.0. Priorität B, weil die Empfehlungen das Angebot verlangen, nicht dessen Dokumentation.

### 8. `preferredPlaceOfCareAndDeath` – Gewünschter Betreuungs- und Sterbeort

- **Definition:** Von der Patient:in geäußerter Wunsch, wo sie in der letzten Lebensphase versorgt werden und wo sie sterben möchte, mit Datum der Angabe.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** neu · **Schutzbedürftig:** ja
- **Datentyp:** CodeableConcept + date
- **Werte / Einheit:** Die Quelle nennt keine Werteliste. Vorschlag: zu Hause | Pflegeeinrichtung | stationäres Hospiz | Palliativstation | Krankenhaus | keine Präferenz.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 6.5 Vorausschauende Versorgungsplanung – Empf. 6.12 (EK, geprüft 2026, Konsens), S. 113. Aussage (eigene Worte, kein Zitat): Zu den Gesprächsinhalten der Vorausplanung gehören die Wünsche zur Versorgung in der letzten Lebensphase sowie zum Betreuungs- und Sterbeort. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 113); Stärke im Kasten: „soll“; Wortlaut schon zitiert in elements/palliative/advanceDirectiveDocument.yaml. (Zugriff 2026-12-03)
  - Kap. 21.3 Grundsätze und praktische Belange in der Begleitung während der Sterbephase – Hintergrund, S. 541–542. Aussage (eigene Worte, kein Zitat): Ein Teil der Patient:innen ändert den Wunsch zum Sterbeort im Verlauf; deshalb sollen Wünsche und Möglichkeiten erneut geprüft werden. *Prüfung:* korrigiert 2026-12-04: Der Absatz beginnt auf S. 541 und steht auf S. 542 noch vor der Überschrift 21.4; Inhalt bestätigt. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Nachbar: patientGoalsAndPreferences (primarycare, Freitext). Den tatsächlichen Sterbeort verlangt die Leitlinie nicht.

### 9. `healthCareProxyPerson` – Vorsorgebevollmächtigte:r / rechtliche Betreuer:in (Person)

- **Definition:** Benannte Person, die die Patient:in bei fehlender Einwilligungsfähigkeit vertritt (Vorsorgebevollmächtigte:r oder Betreuer:in), mit Rolle und Erreichbarkeit.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** ergaenzt advanceDirectiveDocument · **Schutzbedürftig:** ja
- **Datentyp:** Reference (Person) + code (Rolle)
- **Werte / Einheit:** Rolle: Vorsorgebevollmächtigte:r | rechtliche:r Betreuer:in.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 6.5 Vorausschauende Versorgungsplanung – Empf. 6.12 (EK, geprüft 2026, Konsens), S. 113. Aussage (eigene Worte, kein Zitat): Gesprächsinhalt der Vorausplanung ist auch, eine bevollmächtigte Person zu benennen oder eine Betreuer:in vorzuschlagen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 113); Stärke im Kasten: „soll“; Wortlaut schon zitiert in elements/palliative/advanceDirectiveDocument.yaml. (Zugriff 2026-12-03)
  - Kap. 6.5 Vorausschauende Versorgungsplanung – Empf. 6.14 (A, LoE 1, modifiziert 2026, Starker Konsens), S. 114. Aussage (eigene Worte, kein Zitat): Angehörige und gegebenenfalls Bevollmächtigte oder Betreuer:innen sind im Einvernehmen mit der Patient:in in die Gespräche einzubeziehen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 114); Stärke im Kasten: „soll“; Wortlaut schon zitiert in elements/palliative/advanceCarePlanning.yaml. (Zugriff 2026-12-03)
  - Kap. 8.4 Entscheidung über Beginn, Fortsetzung oder Beendigung medizinischer Maßnahmen – Empf. 8.9 (EK, geprüft 2026, Konsens), S. 152. Aussage (eigene Worte, kein Zitat): Bei fehlender Einwilligungsfähigkeit werden neben der Vertretung auch nahe Angehörige und Vertrauenspersonen in die Entscheidung einbezogen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 152); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Das vorhandene Element verweist auf das Dokument; die vertretende Person ist kein eigenes Element (im FHIR-Mapping des Elements nur angedeutet). Daten Dritter.

### 10. `emergencyPlanDocument` – Notfallplan / Notfallbogen

- **Definition:** Schriftliche Anweisung für vorhersehbare Notfälle und Krisen (z. B. Blutung, akute Atemnot): was getan und was unterlassen werden soll. Mit Datum und Verweis auf das Dokument.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** ergaenzt advanceDirectiveDocument · **Schutzbedürftig:** ja
- **Datentyp:** Reference (Dokument) + dateTime
- **Werte / Einheit:** Inhalte laut Hintergrund: Reanimation, Intubation, Sedierung bei Blutungsgefahr oder akuter Atemnot, Antibiotikagabe, Krankenhauseinweisung.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 16.4.6 Prophylaxe und Management von Blutungen – Empf. 16.20 (EK, geprüft 2026, Konsens), S. 396. Aussage (eigene Worte, kein Zitat): Ist eine akute starke Blutung aus einer malignen Wunde zu erwarten, sind Absprachen zu treffen und ein schriftlicher Notfallplan bzw. eine Versorgungsplanung zu erstellen; Angehörige und Helfende werden vorbereitet. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 396); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 6.5 Vorausschauende Versorgungsplanung – Hintergrund, S. 117–118. Aussage (eigene Worte, kein Zitat): Zur schriftlichen Vorausplanung zählt neben Vollmacht und Patientenverfügung eine Anweisung für Notfälle; ein Notfallbogen kann die Behandlung im Notfall vorab regeln. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
  - Kap. 21.4.1 Atemnot in der Sterbephase – Hintergrund, S. 543. Aussage (eigene Worte, kein Zitat): Bei Atemnot in der Sterbephase wird ein Notfallkonzept als hilfreich genannt. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Die Soll-Empfehlung 16.20 gilt für erwartete Blutungen aus malignen Wunden. Für Lungenkrebs liegt die Blutung aus den Atemwegen näher; dazu hat diese Leitlinie keine eigene Empfehlung. Schon als offener Punkt im YAML advanceDirectiveDocument vermerkt.

### 11. `informalCaregiverPresence` – Angehörige / Bezugspersonen vorhanden

- **Definition:** Angabe aus der Anamnese, ob es Angehörige oder andere nahestehende Personen gibt, in welcher Beziehung sie stehen und ob die Patient:in selbst jemanden versorgt. Schließt die Frage nach minderjährigen Kindern mit enger Beziehung ein.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** ergaenzt socialSituation · **Schutzbedürftig:** ja
- **Datentyp:** CodeableConcept + boolean-Teilangaben
- **Werte / Einheit:** Angehörige vorhanden ja/nein; Beziehung; von der Patient:in versorgte Angehörige ja/nein; minderjährige Kinder oder Jugendliche mit bedeutsamer Beziehung ja/nein. In der SPV zusätzlich Genogramm (Hintergrund).
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 7.2 Beginn der Angehörigen-Mitbetreuung – Empf. 7.4 (EK, neu 2026, Starker Konsens), S. 122. Aussage (eigene Worte, kein Zitat): Bei der Anamnese ist nach Angehörigen zu fragen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 122); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 7.2 Beginn der Angehörigen-Mitbetreuung – Hintergrund, S. 122. Aussage (eigene Worte, kein Zitat): Der Hintergrund ergänzt die Fragen nach von der Patient:in versorgten Angehörigen und nach minderjährigen Kindern mit bedeutsamer Beziehung; in der spezialisierten Versorgung wird ein Genogramm angeregt. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Empfehlung neu in Version 3.0. Das Bestandselement socialSituation (primarycare) erfasst bereits „Familie und soziales Umfeld“ und „wer kümmert sich“; neu wären die Fragen nach von der Patient:in versorgten Angehörigen und nach minderjährigen Kindern sowie die Nutzung in der Palliativphase. Nachbar: caregiverBurden. Daten Dritter, auch Minderjähriger.

### 12. `consentToInvolveRelatives` – Zustimmung zur Information und Einbeziehung der Angehörigen

- **Definition:** Erklärung der Patient:in, ob und welche Angehörigen über Behandlung und Versorgungsplanung informiert und in Entscheidungen einbezogen werden dürfen.
- **Abschnitt:** palliativ · **Priorität:** B · **Bezug:** neu · **Schutzbedürftig:** ja
- **Datentyp:** code (ersatzweise boolean) + Reference (Person)
- **Werte / Einheit:** Vorschlag: zugestimmt | abgelehnt | eingeschränkt (bestimmte Personen/Themen). Nicht aus der Quelle.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 7.5.2 Einbindung der Angehörigen in Information und Aufklärung – Empf. 7.8 (EK, neu 2026, Starker Konsens), S. 127. Aussage (eigene Worte, kein Zitat): Angehörige werden über Behandlungs- und Versorgungsplanung informiert und einbezogen, wenn die Patient:in das wünscht und zustimmt; bei Bedarf in Familiengesprächen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 127); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 6.5 Vorausschauende Versorgungsplanung – Empf. 6.14 (A, LoE 1, modifiziert 2026, Starker Konsens), S. 114. Aussage (eigene Worte, kein Zitat): Auch die Einbeziehung in die Vorausplanung setzt das Einvernehmen mit der Patient:in voraus. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 114); Stärke im Kasten: „soll“; Wortlaut schon zitiert in elements/palliative/advanceCarePlanning.yaml. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Die Zustimmung ist Voraussetzung der Empfehlung, ihre Dokumentation wird nicht eigens gefordert.

### 13. `caregiverSupportOffer` – Unterstützungsangebot für Angehörige

- **Definition:** Angabe, ob Angehörige über Unterstützungsangebote informiert wurden und ob sie eine bedarfsgerechte (psycho-)edukative Unterstützung erhalten haben.
- **Abschnitt:** palliativ · **Priorität:** B · **Bezug:** neu · **Schutzbedürftig:** ja
- **Datentyp:** CodeableConcept (mehrfach) + dateTime
- **Werte / Einheit:** Beispiele der Quelle: Selbsthilfegruppen, Angehörigen-Schulungen, (psycho-)edukative Unterstützung.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 7.6.6 Informationen zu strukturierten Beratungs- und Unterstützungsangeboten – Empf. 7.9 (EK, neu 2026, Starker Konsens), S. 132. Aussage (eigene Worte, kein Zitat): Angehörige sind über vorhandene Unterstützungsangebote zu informieren. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 132); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 7.6.6 Informationen zu strukturierten Beratungs- und Unterstützungsangeboten – Empf. 7.10 (A, LoE 2, neu 2026, Starker Konsens), S. 133. Aussage (eigene Worte, kein Zitat): Angehörige sollen je nach Bedarf (psycho-)edukative Unterstützung bekommen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 133); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Beide Empfehlungen neu in Version 3.0. Gefordert ist das Angebot, nicht die Dokumentation. Nachbar: caregiverBurden.

### 14. `bereavementSupportOffer` – Trauerbegleitung für Angehörige angeboten

- **Definition:** Angabe, ob Angehörigen im Sterbeprozess und nach dem Tod Unterstützung im Umgang mit ihrer Trauer angeboten wurde und ob sie Hinweise auf weiterführende Angebote erhalten haben.
- **Abschnitt:** palliativ · **Priorität:** B · **Bezug:** neu · **Schutzbedürftig:** ja
- **Datentyp:** code + dateTime
- **Werte / Einheit:** Beispiele der Quelle: Trauerberatung, psychologische Unterstützung, Trauer- und Selbsthilfegruppen.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 7.7 Unterstützung von Angehörigen nach Versterben der Patient:innen – Empf. 7.12 (A, LoE 3, neu 2026, Starker Konsens), S. 136. Aussage (eigene Worte, kein Zitat): Das bisherige Behandlungsteam bietet Angehörigen im Sterbeprozess und direkt nach dem Tod Unterstützung in der Trauer an. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 136); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 7.7 Unterstützung von Angehörigen nach Versterben der Patient:innen – Empf. 7.13 (B, LoE 3, neu 2026, Starker Konsens), S. 136. Aussage (eigene Worte, kein Zitat): Nach dem Tod sollten Angehörige je nach Bedarf Informationen und Zugang zu weiterführenden Angeboten erhalten. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 136); Stärke im Kasten: „sollte“. (Zugriff 2026-12-03)
  - Kap. 7.6.6 Informationen zu strukturierten Beratungs- und Unterstützungsangeboten – Empf. 7.11 (EK, neu 2026, Starker Konsens), S. 133. Aussage (eigene Worte, kein Zitat): Angehörige sollen in allen Stadien Zugang zu Informationen über Trauerbegleitung und -beratung haben. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 133); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Alle drei Empfehlungen neu in Version 3.0. Daten über Angehörige nach dem Tod der Patient:in: Rechtsgrundlage und Speicherort klären.

### 15. `goalOfCare` – Therapieziel (dokumentiert)

- **Definition:** Mit der Patient:in festgelegtes, dokumentiertes Therapieziel mit Datum der Festlegung oder Änderung. Bezugspunkt für jede Indikationsstellung.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** A · **Bezug:** ergaenzt treatmentDecisionDocumentation · **Schutzbedürftig:** nein
- **Datentyp:** code + dateTime
- **Werte / Einheit:** Drei generelle Therapieziele laut Hintergrund (S. 150): Lebenszeitverlängerung | Verbesserung/Erhalt der Lebensqualität bzw. Symptomlinderung | Ermöglichung eines Sterbens in Würde.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 24 Qualitätsindikatoren, Tab. 75 – QI 9: Dokumentation von Therapiezielen, S. 641. Aussage (eigene Worte, kein Zitat): Zähler: Patient:innen mit dokumentierten Therapiezielen zum Zeitpunkt der Diagnose der nicht heilbaren Krebserkrankung; Nenner: alle Patient:innen mit dieser Diagnose in APV und SPV. *Prüfung:* bestätigt 2026-12-04: QI-Nummer, Titel und Seite in Tab. 75; Zähler und Nenner sinngemäß richtig wiedergegeben. (Zugriff 2026-12-03)
  - Kap. 8.3 Festsetzung von Therapiezielen – Empf. 8.4 (EK, modifiziert 2026, Starker Konsens), S. 149. Aussage (eigene Worte, kein Zitat): Therapieziele werden anhand der Krankheitssituation, der verfügbaren Optionen und der Wünsche, Werte und Ziele der Patient:in festgelegt und erneut geprüft. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 149); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 8.4 Entscheidung über Beginn, Fortsetzung oder Beendigung medizinischer Maßnahmen – Empf. 8.8 (EK, geprüft 2026, Starker Konsens), S. 151. Aussage (eigene Worte, kein Zitat): Die Indikation wird mit Blick auf das festgesetzte Therapieziel gestellt; Erreichbarkeit, Nutzen und Schaden werden abgewogen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 151); Stärke im Kasten: „soll“. (Zugriff 2026-12-04)
  - Kap. 8.3 Festsetzung von Therapiezielen – Hintergrund, S. 150. Aussage (eigene Worte, kein Zitat): In der nicht heilbaren Situation bleiben drei allgemeine Therapieziele: länger leben, Lebensqualität bzw. Symptomlinderung, würdiges Sterben. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
  - Kap. 21.7 Sterben und Tod und das Betreuungsteam – Empf. 21.40 (EK, geprüft 2026, Konsens), S. 565. Aussage (eigene Worte, kein Zitat): Änderungen des Therapieziels und angepasste Maßnahmen sind so zu dokumentieren, dass das ganze Team sie nachvollziehen kann. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 565); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** treatmentDecisionDocumentation ist ein Dokumentverweis; QI 9 braucht ein auswertbares Merkmal mit Datum. treatmentIntent (primarycare) unterscheidet nur kurativ/palliativ.

### 16. `treatmentLimitation` – Therapiebegrenzung / Behandlungsgrenzen

- **Definition:** Vorab festgelegte Grenzen der Behandlung für Krisen und für das Lebensende, z. B. keine Reanimation oder keine Intensivtherapie. Mit Datum und Bezug zum Therapieziel.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** A · **Bezug:** ergaenzt treatmentDecisionDocumentation · **Schutzbedürftig:** ja
- **Datentyp:** CodeableConcept (mehrfach) + dateTime
- **Werte / Einheit:** Beispiele der Quelle: Reanimation bei Herzstillstand, intensivmedizinische Behandlung (S. 117); Beatmung, Reanimation, Dialyse/Hämofiltration, Intensivmaßnahmen (Empf. 21.29). Keine abgeschlossene Liste.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 6.5 Vorausschauende Versorgungsplanung – Empf. 6.12 (EK, geprüft 2026, Konsens), S. 113. Aussage (eigene Worte, kein Zitat): Die Vorausplanung behandelt Umfang und Grenzen der Behandlung für typische und mögliche Szenarien und Komplikationen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 113); Stärke im Kasten: „soll“; Wortlaut schon zitiert in elements/palliative/advanceDirectiveDocument.yaml. (Zugriff 2026-12-03)
  - Kap. 6.5 Vorausschauende Versorgungsplanung – Hintergrund, S. 117. Aussage (eigene Worte, kein Zitat): Zu den Gesprächsinhalten gehört das Angebot, Behandlungsgrenzen für lebensbedrohliche Krisen zu klären, z. B. Reanimation bei Herzstillstand oder Intensivbehandlung bei Sepsis. *Prüfung:* bestätigt 2026-12-04: Aufzählung auf S. 117. (Zugriff 2026-12-04)
  - Kap. 8.2 Grundlegende Aspekte im Prozess der Entscheidungsfindung – Empf. 8.2 (EK, geprüft 2026, Starker Konsens), S. 148. Aussage (eigene Worte, kein Zitat): Entscheidungen zum Vorgehen am Lebensende sollten früh, auch vorausschauend, getroffen und dokumentiert werden. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 148); Stärke im Kasten: „sollte“; Wortlaut schon zitiert in elements/palliative/treatmentDecisionDocumentation.yaml. (Zugriff 2026-12-03)
  - Kap. 21.5 Medikamente und Maßnahmen in der Sterbephase / Absetzen von Medikamenten und Maßnahmen in der Sterbephase – Empf. 21.29 (EK, modifiziert 2026, Starker Konsens), S. 555. Aussage (eigene Worte, kein Zitat): Maßnahmen, die nicht der Lebensqualität dienen, werden in der Sterbephase nicht begonnen oder beendet; die Empfehlung nennt Beispiele. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 555); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 21.5 Medikamente und Maßnahmen in der Sterbephase / Absetzen von Medikamenten und Maßnahmen in der Sterbephase – Hintergrund, S. 558. Aussage (eigene Worte, kein Zitat): Der Hintergrund empfiehlt, den Reanimationsstatus (DNR bzw. „allow natural death“) für das ganze Team transparent zu dokumentieren. *Prüfung:* neu 2026-12-04: Aussage steht auf S. 558; Hintergrundtext, kein Empfehlungskasten. (Zugriff 2026-12-04)
- **Standardziele:** nicht geprüft
- **Hinweise:** Heute nur als Dokumentverweis abbildbar (treatmentDecisionDocumentation nennt die Begrenzung in der Definition). Für Notfälle (Rettungsdienst, Notaufnahme) wäre ein kodiertes Merkmal nötig; der Hintergrund auf S. 558 nennt ausdrücklich die Dokumentation des Reanimationsstatus.

### 17. `treatmentDecisionDocumentation` – Dokumentation der Entscheidungen und Maßnahmen zur Behandlung – Sterbephase

- **Definition:** Vorhandenes Element (Dokumentverweis). Seine Definition umfasst Entscheidungen zu Beginn, Fortsetzung, Begrenzung und Beendigung von Maßnahmen, nachvollziehbar für alle Mitbehandelnden, und deckt die Sterbephase mit ab. Es fehlen nur die Fundstellen 21.4 und 21.40.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** vorhanden treatmentDecisionDocumentation · **Schutzbedürftig:** ja
- **Datentyp:** Reference (unverändert)
- **Werte / Einheit:** keine Änderung am Wertebereich
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 21.3 Grundsätze und praktische Belange in der Begleitung während der Sterbephase – Empf. 21.4 (EK, geprüft 2026, Konsens), S. 538. Aussage (eigene Worte, kein Zitat): Entscheidungen und Maßnahmen in der Sterbephase sind zu dokumentieren und fortlaufend neu zu bewerten. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 538); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 21.7 Sterben und Tod und das Betreuungsteam – Empf. 21.40 (EK, geprüft 2026, Konsens), S. 565. Aussage (eigene Worte, kein Zitat): Therapiezieländerungen und Anpassungen der Maßnahmen werden für das ganze Team nachvollziehbar dokumentiert. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 565); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Kein neues Merkmal: nur Fundstellen nachtragen. Das Element zitiert bisher Kap. 6.5 (Hintergrund S. 117) sowie Empf. 8.1, 8.2, 8.10 und 8.11.

### 18. `decisionMakingCapacity` – Einwilligungsfähigkeit

- **Definition:** Ärztliche Feststellung, ob die Patient:in für die anstehende Entscheidung einwilligungsfähig ist, mit Datum. Fehlt sie, entscheidet die Vertretung unter Einbezug von Angehörigen.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Bezug:** neu · **Schutzbedürftig:** ja
- **Datentyp:** code + dateTime
- **Werte / Einheit:** Vorschlag: einwilligungsfähig | nicht einwilligungsfähig, jeweils bezogen auf eine konkrete Entscheidung. Kategorien nicht aus der Quelle.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 8.4 Entscheidung über Beginn, Fortsetzung oder Beendigung medizinischer Maßnahmen – Empf. 8.9 (EK, geprüft 2026, Konsens), S. 152. Aussage (eigene Worte, kein Zitat): Ist die Patient:in nicht einwilligungsfähig, sind bei Entscheidungen über Maßnahmen neben der Vertretung nahe Angehörige und Vertrauenspersonen einzubeziehen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 152); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 8.4 Entscheidung über Beginn, Fortsetzung oder Beendigung medizinischer Maßnahmen – Statement 8.7 (EK, geprüft 2026, Starker Konsens), S. 151. Aussage (eigene Worte, kein Zitat): Medizinische Indikation und Einwilligung sind die maßgeblichen Kriterien für Beginn, Fortsetzung oder Ende einer Maßnahme. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 151); Statement ohne Modalverb. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Die Leitlinie setzt die Feststellung voraus, fordert aber keine eigene Dokumentation und nennt kein Prüfverfahren.

### 19. `ethicsConsultation` – Ethikberatung

- **Definition:** Angabe, ob in einer schwierigen oder strittigen Entscheidungssituation eine Ethikberatung stattgefunden hat, mit Datum und Verweis auf das Ergebnis.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** dateTime + Reference (Protokoll)
- **Werte / Einheit:** erfolgt ja/nein; Datum
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 8.2 Grundlegende Aspekte im Prozess der Entscheidungsfindung – Empf. 8.3 (EK, geprüft 2026, Konsens), S. 149. Aussage (eigene Worte, kein Zitat): In schwierigen oder kontroversen Entscheidungssituationen sollte eine Ethikberatung erfolgen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 149); Stärke im Kasten: „sollte“. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Der Inhalt der Beratung ist schutzbedürftig; das Element hält nur die Tatsache und den Verweis fest.

### 20. `dyspneaIntensityNrs` – Atemnot-Intensität (NRS 0–10) – Zeitbezug

- **Definition:** Verfeinerung des vorhandenen Elements: Zeitstempel je Messung, Bezugszeitraum (aktuell oder Durchschnitt der letzten 24 Stunden) und Situation (Ruhe oder Belastung). Nötig für den Qualitätsindikator zur Linderung der Atemnot innerhalb von 48 Stunden.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** ergaenzt dyspneaIntensityNrs · **Schutzbedürftig:** nein
- **Datentyp:** integer (unverändert) + dateTime + code (Bezug)
- **Werte / Einheit:** NRS 0–10; alternativ kategorial keine | leichte | moderate | schwere; weitere Instrumente laut Tab. 9: VAS, modifizierte Borg-Skala.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 24 Qualitätsindikatoren, Tab. 75 – QI 1: Reduktion Atemnot, S. 638. Aussage (eigene Worte, kein Zitat): Zähler: Patient:innen mit Rückgang der Atemnot innerhalb von 48 Stunden; Nenner: Patient:innen in APV und SPV mit mittlerer oder starker Atemnot. *Prüfung:* bestätigt 2026-12-04: QI-Nummer, Titel und Seite in Tab. 75; Zähler und Nenner sinngemäß richtig wiedergegeben. (Zugriff 2026-12-03)
  - Kap. 9.2 Erfassung – Empf. 9.1 (EK, modifiziert 2026, Starker Konsens), S. 160. Aussage (eigene Worte, kein Zitat): Atemnot wird wiederholt nach dem eigenen Urteil der Patient:in erfasst, etwa in einer Erfassung mehrerer Symptome. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 160); Stärke im Kasten: „soll“; Wortlaut schon zitiert in elements/palliative/dyspneaIntensityNrs.yaml. (Zugriff 2026-12-03)
  - Kap. 9.2 Erfassung – Hintergrund und Tab. 9, S. 160–161. Aussage (eigene Worte, kein Zitat): Der Hintergrund nennt kategoriale und numerische Skalen und verlangt, Zeitraum und Situation der Messung genau festzulegen. *Prüfung:* bestätigt 2026-12-04: kategoriale Stufen (keine bis schwere) und 0–10 auf S. 160; Zeitraum, Situation und Tab. 9 (NRS, VAS, mod. Borg) auf S. 161. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** QI 1 legt keine Schwellenwerte für „mittlere/starke“ Atemnot fest. Ohne Zeitstempel und Bezug ist der Indikator nicht berechenbar.

### 21. `dyspneaProxyAssessment` – Atemnot – Fremdeinschätzung

- **Definition:** Einschätzung durch Team oder Angehörige, ob und wie stark Atemnot vorliegt, wenn die Patient:in sich nicht mehr selbst äußern kann. Grundlage sind klinische Zeichen oder ein Beobachtungsinstrument.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** CodeableConcept (klinische Zeichen) oder integer (Instrument)
- **Werte / Einheit:** Klinische Zeichen laut Empf. 21.8: Schwitzen, Zyanose, schnelle flache Atemzüge, körperliche Unruhe, Mimik. Instrument im Hintergrund: Respiratory Distress Observation Scale (RDOS); Wertebereich in der Quelle nicht genannt.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 21.4.1 Atemnot in der Sterbephase – Empf. 21.8 (EK, geprüft 2026, Konsens), S. 542. Aussage (eigene Worte, kein Zitat): Können Sterbende ihre Atemnot nicht mehr selbst einschätzen, beurteilen Begleitende und Angehörige Vorliegen und Stärke anhand klinischer Zeichen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 542); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 9.2 Erfassung – Hintergrund, S. 160. Aussage (eigene Worte, kein Zitat): Bei deutlicher kognitiver oder körperlicher Einschränkung ist auf Fremdeinschätzung zurückzugreifen, etwa mit der RDOS. *Prüfung:* bestätigt 2026-12-04: S. 160 nennt Fremdeinschätzung durch Personal oder Angehörige und die RDOS. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** dyspneaIntensityNrs schließt Fremdeinschätzungen ausdrücklich aus. Für Lungenkrebs hoch relevant.

### 22. `dyspneaEpisodes` – Atemnotattacken

- **Definition:** Angabe zu anfallsartiger Atemnot: vorhersehbar oder unvorhersehbar, Häufigkeit pro Tag und Dauer.
- **Abschnitt:** palliativ · **Priorität:** C · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** code (Art) + integer (Anzahl/Tag) + Quantity (Dauer, min)
- **Werte / Einheit:** Art: vorhersehbar | unvorhersehbar; Häufigkeit z. B. pro Tag; Dauer z. B. in Minuten.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 9.2 Erfassung – Hintergrund, S. 161. Aussage (eigene Worte, kein Zitat): Der Hintergrund hält es für wichtig, bei Atemnotattacken die Art (vorhersehbar oder nicht), die Häufigkeit (z. B. pro Tag) und die Dauer (z. B. in Minuten) zu erfragen. *Prüfung:* korrigiert 2026-12-04: Die Quelle formuliert keine Soll-Vorgabe, sondern hält das Erfragen für wichtig; Inhalt bestätigt. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Nur Hintergrundtext.

### 23. `dyspneaTreatableCause` – Behandelbare Ursache der Atemnot

- **Definition:** Festgestellte, möglicherweise behandelbare Ursache der Atemnot, die vor oder neben der symptomatischen Therapie angegangen wird.
- **Abschnitt:** palliativ · **Priorität:** B · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** CodeableConcept (mehrfach)
- **Werte / Einheit:** Beispiele laut Tab. 10: Anämie | Atemwegsobstruktion, COPD | Hämoptysen | Infektionen (z. B. Pneumonie) | obere Einflussstauung | Obstruktion der Atemwege | Perikarderguss | Pleuraerguss | pulmonale Stauung.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 4 Grundsätze der Palliativversorgung – Empf. 4.4 (EK, geprüft 2026, Starker Konsens), S. 44. Aussage (eigene Worte, kein Zitat): Grundsatz der Symptomkontrolle: Ursachen eines Symptoms angemessen abklären und möglicherweise reversible Ursachen erfassen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 44); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 9.2 Erfassung – Hintergrund und Tab. 10, S. 162. Aussage (eigene Worte, kein Zitat): Tabelle 10 listet häufige, möglicherweise reversible Ursachen der Atemnot mit ursächlichen Therapien. *Prüfung:* bestätigt 2026-12-04: Tab. 10 auf S. 162 mit neun Ursachen. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Der Grundsatz gilt für alle Symptome; die Ursachenliste steht nur im Hintergrund. Für Lungenkrebs hoch relevant (Pleuraerguss, Tumorobstruktion, obere Einflussstauung, Hämoptysen). Eigene Kapitel zu diesen Ursachen hat die Leitlinie nicht.

### 24. `painIntensityNrs` – Tumorschmerz-Intensität (NRS 0–10) – Zeitbezug und Erfassungsart

- **Definition:** Verfeinerung des vorhandenen Elements: Zeitstempel je Messung, Art der Einschätzung (selbst oder fremd) und Bezug (aktuell, stärkster und geringster Schmerz der letzten 24 Stunden, Ruhe oder Belastung). Nötig für den Qualitätsindikator zur Schmerzlinderung innerhalb von 48 Stunden.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** ergaenzt painIntensityNrs · **Schutzbedürftig:** nein
- **Datentyp:** integer (unverändert) + dateTime + code (Bezug, Erfassungsart)
- **Werte / Einheit:** NRS 0–10; alternativ vierstufige VRS: keine | leichte | mittlere | starke Schmerzen. Die Quelle ordnet VRS und NRS bewusst nicht einander zu.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 24 Qualitätsindikatoren, Tab. 75 – QI 2: Reduktion Schmerz, S. 638. Aussage (eigene Worte, kein Zitat): Zähler: Patient:innen mit Rückgang des Schmerzes innerhalb von 48 Stunden; Nenner: Patient:innen in APV und SPV mit mittlerem oder starkem Schmerz. *Prüfung:* bestätigt 2026-12-04: QI-Nummer, Titel und Seite in Tab. 75; Zähler und Nenner sinngemäß richtig wiedergegeben. (Zugriff 2026-12-03)
  - Kap. 10.2 Schmerzerfassung – Empf. 10.1 (EK, geprüft 2026, Konsens), S. 185. Aussage (eigene Worte, kein Zitat): Die Schmerzstärke schätzen möglichst die Patient:innen selbst ein, etwa mit einfachen eindimensionalen Skalen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 185); Stärke im Kasten: „soll“; Wortlaut schon zitiert in elements/palliative/painIntensityNrs.yaml. (Zugriff 2026-12-03)
  - Kap. 10.2 Schmerzerfassung – Empf. 10.2 (EK, geprüft 2026, Starker Konsens), S. 185. Aussage (eigene Worte, kein Zitat): Bei deutlicher kognitiver oder körperlicher Einschränkung schätzen Angehörige oder Personal die Schmerzstärke ein. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 185); Stärke im Kasten: „soll“; Wortlaut schon zitiert in elements/palliative/painIntensityNrs.yaml. (Zugriff 2026-12-04)
  - Kap. 10.2 Schmerzerfassung – Hintergrund „Schmerzdiagnostik“, S. 186. Aussage (eigene Worte, kein Zitat): Der Hintergrund nennt VRS und NRS und die Unterscheidung nach aktueller, maximaler und minimaler Schmerzstärke in Ruhe und unter Belastung. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Erfassungsart und Bezug sind schon als offener Punkt im YAML vermerkt. Neu ist der Bezug zu QI 2, der Zeitstempel und eine Schwelle für „mittel/stark“ braucht; die Schwelle nennt die Quelle nicht.

### 25. `painType` – Schmerztyp – Ursache und Erkennungsinstrument

- **Definition:** Verfeinerung des vorhandenen Elements: Schmerzursache (tumorbedingt, therapiebedingt, unabhängig von Krebs und Therapie) und das zum Erkennen neuropathischer Schmerzen genutzte Instrument ergänzen.
- **Abschnitt:** palliativ · **Priorität:** C · **Bezug:** ergaenzt painType · **Schutzbedürftig:** nein
- **Datentyp:** code (unverändert) + code (Ursache) + CodeableConcept (Instrument)
- **Werte / Einheit:** Ursache: tumorbedingt | therapiebedingt | unabhängig von Krebserkrankung und Therapie. Instrumente laut QI 2: painDETECT, DN4.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 10.2 Schmerzerfassung – Hintergrund „Schmerzdiagnostik“, S. 186. Aussage (eigene Worte, kein Zitat): Die Basisdiagnostik erfasst Ausbreitung und Verlauf, Ursache, Typ und Stärke der Schmerzen. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
  - Kap. 24 Qualitätsindikatoren, Tab. 75 – QI 2: Reduktion Schmerz, S. 638–639. Aussage (eigene Worte, kein Zitat): Die Instrumentenliste zu QI 2 nennt für den Verdacht auf neuropathischen Schmerz painDETECT oder DN4. *Prüfung:* korrigiert 2026-12-04: Seite 638 → 638–639; painDETECT und DN4 stehen in der Fortsetzung der QI-2-Zeile auf S. 639. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Das Bestandselement zitiert außerdem Empf. 10.37 (S. 216).

### 26. `painLocalisation` – Schmerzlokalisation und Ausbreitung

- **Definition:** Ort der Schmerzen mit oder ohne Ausstrahlung, z. B. in einer Körperzeichnung dokumentiert.
- **Abschnitt:** palliativ · **Priorität:** C · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** CodeableConcept (Körperregion, mehrfach) oder Reference (Körperschema)
- **Werte / Einheit:** Körperregion(en); Ausstrahlung ja/nein
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 10.2 Schmerzerfassung – Hintergrund „Schmerzdiagnostik“, S. 186. Aussage (eigene Worte, kein Zitat): Die Lage der Schmerzbereiche kann in einer Körperzeichnung festgehalten werden. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Nur Hintergrundtext. Der Text davor (S. 185) nennt Schmerzanamnese und Untersuchung als Bestandteil jeder Schmerzdiagnostik.

### 27. `breakthroughPain` – Schmerzexazerbation (Durchbruchschmerz)

- **Definition:** Vorübergehende deutliche Zunahme der Schmerzen bei sonst stabil eingestelltem Dauerschmerz: Vorliegen, Häufigkeit und Auslöser (z. B. Bewegung).
- **Abschnitt:** palliativ · **Priorität:** B · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** boolean + integer (Episoden/Tag) + CodeableConcept (Auslöser)
- **Werte / Einheit:** vorhanden ja/nein; Episoden pro Tag; Auslöser z. B. bewegungsabhängig
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 10.11 Opioide bei Schmerzexazerbation – Empf. 10.38 (A, LoE 1+, geprüft 2026, Konsens), S. 217. Aussage (eigene Worte, kein Zitat): Verstärkte Schmerzen bei unkontrolliertem Dauerschmerz werden mit zusätzlichen schnell freisetzenden Opioiden behandelt. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 217); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 10.11 Opioide bei Schmerzexazerbation – Empf. 10.40 (A, LoE 1+, geprüft 2026, Konsens), S. 218. Aussage (eigene Worte, kein Zitat): Schmerzexazerbationen, z. B. bei Bewegung, werden mit schnell freisetzenden oralen Opioiden oder transmukosalem Fentanyl behandelt. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 218); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 10.11 Opioide bei Schmerzexazerbation – Hintergrund (Definition), S. 219. Aussage (eigene Worte, kein Zitat): Die Leitlinie versteht darunter jede deutliche Zunahme der Schmerzstärke gegenüber einem stabilen Niveau und übernimmt die Definition des Durchbruchschmerzes. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Grad und Evidenzlevel gelten für die Therapie, nicht für die Erfassung. Die Therapieempfehlungen setzen voraus, dass Exazerbationen erkannt und dokumentiert sind.

### 28. `opioidTherapyStatus` – Opioidtherapie (Wirkstoff, Stufe, Applikationsweg)

- **Definition:** Angabe, ob die Patient:in ein Opioid erhält, mit Wirkstoff, WHO-Stufe und Applikationsweg. Nenner des Qualitätsindikators zu Opioiden und Laxantien.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** ergaenzt opioidDailyOmme · **Schutzbedürftig:** nein
- **Datentyp:** CodeableConcept (Wirkstoff) + code (Stufe, Applikationsweg)
- **Werte / Einheit:** Stufe II (schwache Opioide) | Stufe III (starke Opioide). Applikationswege aus Kap. 10.5: oral/enteral, transdermal, subkutan, intravenös, rektal, rückenmarksnah.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 24 Qualitätsindikatoren, Tab. 75 – QI 3: Opiate und Laxantien, S. 639. Aussage (eigene Worte, kein Zitat): Nenner: alle Patient:innen in APV und SPV mit Opioidmedikation. *Prüfung:* bestätigt 2026-12-04: QI-Nummer, Titel und Seite in Tab. 75; Zähler und Nenner sinngemäß richtig wiedergegeben. (Zugriff 2026-12-03)
  - Kap. 10.5 Applikationsformen – Empfehlungen 10.10–10.19 (Überblick), S. 195–200. Aussage (eigene Worte, kein Zitat): Die zehn Empfehlungen regeln die Applikationswege: transdermal als Alternative, subkutan als erste Alternative zu oral oder transdermal, intravenös u. a. bei Kontraindikation gegen subkutan, rektal nur als zweite Wahl, rückenmarksnah in Ausnahmefällen. *Prüfung:* korrigiert 2026-12-04: Es sind Empfehlungskästen (Grade 0, A und B), kein Hintergrundtext; Nummern und Seiten 195–200 bestätigt. (Zugriff 2026-12-03)
  - Kap. 10.3 Anwendung verschiedener Opioid-Klassen – Empf. 10.3 (B, LoE 1-, geprüft 2026, Starker Konsens), S. 188. Aussage (eigene Worte, kein Zitat): Bei leichten bis mittleren Schmerzen sollten zusätzlich schwache Opioide (Stufe II) oder niedrig dosierte starke Opioide (Stufe III) gegeben werden. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 188); Stärke im Kasten: „sollte“. (Zugriff 2026-12-04)
  - Kap. 10.3 Anwendung verschiedener Opioid-Klassen – Empf. 10.4 (A, LoE 1-, geprüft 2026, Starker Konsens), S. 190. Aussage (eigene Worte, kein Zitat): Bei mittleren bis starken Tumorschmerzen sollen starke Opioide (Stufe III) eingesetzt werden. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 190); Stärke im Kasten: „soll“. (Zugriff 2026-12-04)
- **Standardziele:** nicht geprüft
- **Hinweise:** opioidDailyOmme hält nur die berechnete Tagesdosis. Überschneidung mit currentMedicationPlan (primarycare) prüfen; möglich ist auch eine Ableitung aus dem Medikationsplan statt eines eigenen Elements.

### 29. `laxativeProphylaxisWithOpioid` – Laxans-Prophylaxe unter Opioidtherapie

- **Definition:** Angabe, ob unter Opioidtherapie ein Laxans zur Vorbeugung oder Behandlung der Obstipation verordnet ist.
- **Abschnitt:** supportiv · **Priorität:** A · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** boolean + CodeableConcept (Wirkstoffklasse)
- **Werte / Einheit:** Laut QI 3: osmotisch wirksame und/oder stimulierende Laxantien.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 24 Qualitätsindikatoren, Tab. 75 – QI 3: Opiate und Laxantien, S. 639. Aussage (eigene Worte, kein Zitat): Zähler: Patient:innen mit Opioid ohne osmotisches und/oder stimulierendes Laxans; als Qualitätsziel ist ein niedriger Wert angegeben. *Prüfung:* bestätigt 2026-12-04: QI-Nummer, Titel und Seite in Tab. 75; Zähler und Nenner sinngemäß richtig wiedergegeben. (Zugriff 2026-12-03)
  - Kap. 10.7.2 Behandlung opioidbedingter Obstipation – Empf. 10.24 (A, LoE 1+, geprüft 2026, Starker Konsens), S. 206. Aussage (eigene Worte, kein Zitat): Laxantien gegen opioidbedingte Obstipation sind routinemäßig zu verordnen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 206); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 14.3 Prophylaxe – Empf. 14.2 (EK, geprüft 2026, Starker Konsens), S. 310. Aussage (eigene Worte, kein Zitat): Mit Beginn einer Opioidtherapie beginnt eine medikamentöse Prophylaxe, die im Verlauf angepasst wird. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 310); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** QI 3 zählt die Fälle ohne Laxans. Möglich ist eine Ableitung aus currentMedicationPlan statt eines eigenen Elements.

### 30. `fatigueIntensity` – Fatigue – Screening und Intensität

- **Definition:** Selbst eingeschätzte Müdigkeit und Schwäche: Ergebnis der Screeningfragen und Intensität auf einer Skala. Zu Beginn und wiederholt im Verlauf.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** integer (Skala) oder code (kategorial)
- **Werte / Einheit:** Selbsteinschätzung per Zahlenskala (der Hintergrund schreibt „1 – 10“) oder kategorial. Fragebögen im Hintergrund: Brief Fatigue Inventory (BFI), EORTC QLQ-C30 (Fatigue-Skala, 3 Items), FACT-F.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 11.3 Erfassung – Empf. 11.2 (EK, geprüft 2026, Konsens), S. 227. Aussage (eigene Worte, kein Zitat): Fatigue ist zu Beginn und im ganzen Verlauf wiederholt zu erfassen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 227); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 11.3 Erfassung – Empf. 11.1 (EK, geprüft 2026, Starker Konsens), S. 226. Aussage (eigene Worte, kein Zitat): Das Screening sollte nach Schwäche und Müdigkeit fragen; die Empfehlung nennt Beispielfragen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 226); Stärke im Kasten: „sollte“. (Zugriff 2026-12-03)
  - Kap. 11.3 Erfassung – Hintergrund, S. 226–228. Aussage (eigene Worte, kein Zitat): Der Hintergrund beschreibt Fragebögen und die Selbsteinschätzung auf einer Skala; bei kognitiver Einschränkung ersatzweise Einschätzung durch Angehörige oder Behandelnde. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Im Katalog fehlt Fatigue als eigenes Merkmal. Nachbarn: qolEortcQlqC30 (nur Globalskala), patientReportedSymptomWeb (surveillance).

### 31. `sleepDisturbance` – Schlafstörung und Tagesschläfrigkeit

- **Definition:** Angabe aus der Symptomerfassung, ob Schlafstörungen und Tagesmüdigkeit oder Tagesschläfrigkeit bestehen; bei Bedarf mit vermuteter Ursache.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** boolean-Teilangaben + CodeableConcept (Ursache)
- **Werte / Einheit:** Schlafstörung ja/nein; Tagesmüdigkeit/Tagesschläfrigkeit ja/nein. Instrumente im Hintergrund: Epworth Sleepiness Scale (Tab. 22); mehrere Symptome umfassende Bögen wie IPOS, MIDOS, ESAS (S. 249).
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 12.2 Erkennung und Erfassung – Empf. 12.1 (EK, geprüft 2026, Starker Konsens), S. 247. Aussage (eigene Worte, kein Zitat): Bei der Symptomerfassung ist nach Schlafstörungen und nach Tagesmüdigkeit bzw. Tagesschläfrigkeit zu fragen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 247); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 12.2 Erkennung und Erfassung – Empf. 12.2 (EK, geprüft 2026, Starker Konsens), S. 247. Aussage (eigene Worte, kein Zitat): Fragebögen zur Symptomerfassung sollten Schlafstörungen einschließen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 247); Stärke im Kasten: „sollte“. (Zugriff 2026-12-03)
  - Kap. 12.3 Diagnose und Differentialdiagnose – Empf. 12.3 (EK, geprüft 2026, Starker Konsens), S. 250. Aussage (eigene Worte, kein Zitat): Bei Schlafstörungen ist zu prüfen, ob eine behandelbare oder beeinflussbare Ursache vorliegt. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 250); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 12.2 Erkennung und Erfassung – Tab. 22 und Hintergrund, S. 248–249. Aussage (eigene Worte, kein Zitat): Tabelle 22 ordnet typischen Schlafsymptomen Erfassungswege zu; der Text empfiehlt ein mehrere Symptome umfassendes Instrument. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Beispiele für Ursachen in Empf. 12.3: Schmerzen, Angst, Medikamentennebenwirkungen, Atmungs- oder Bewegungsstörungen, Mundtrockenheit.

### 32. `nauseaVomitingAssessment` – Übelkeit und Erbrechen – Vorliegen und Belastung

- **Definition:** Angabe bei jeder Symptomerfassung, ob Übelkeit und Erbrechen vorliegen, mit Stärke der Übelkeit und Häufigkeit des Erbrechens.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** integer (Skala) + integer (Episoden/Tag)
- **Werte / Einheit:** Eindimensional: VAS oder NRS; mehrdimensional: MIDOS, IPOS, ESAS. Erbrechen: Häufigkeit pro Tag. Wertebereiche nennt die Quelle nicht.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 13.2 Erfassung – Empf. 13.1 (EK, geprüft 2026, Starker Konsens), S. 281. Aussage (eigene Worte, kein Zitat): Bei jedem Symptomassessment ist nach Übelkeit und Erbrechen zu fragen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 281); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 13.2 Erfassung – Empf. 13.2 (0, LoE 4, geprüft 2026, Starker Konsens), S. 281. Aussage (eigene Worte, kein Zitat): Die subjektive Belastung sollte mit eindimensionalen Skalen oder innerhalb einer Erfassung mehrerer Symptome ermittelt werden. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 281); Stärke im Kasten: „sollte“. (Zugriff 2026-12-03)
  - Kap. 13.2 Erfassung – Hintergrund (Anamnesefragen), S. 281–282. Aussage (eigene Worte, kein Zitat): Die Anamnesefragen betreffen unter anderem Stärke und Dauer der Übelkeit und die Häufigkeit des Erbrechens. *Prüfung:* korrigiert 2026-12-04: Seite 282 → 281–282; die Anamnese beginnt auf S. 281, die Fragenliste zu Übelkeit und Erbrechen steht auf S. 282. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Das Kapitel gilt nur für nicht tumortherapiebedingte Übelkeit. Therapiebedingte Übelkeit läuft im Katalog über adverseEventCtcae (surveillance). Bei Empf. 13.2 steht Grad 0 neben der Formulierung „sollte“; so in der Quelle. Eventuell zwei Elemente (Übelkeit, Erbrechen).

### 33. `constipationAssessment` – Obstipation – Stuhlverhalten

- **Definition:** Angaben zur Diagnose einer Obstipation: Stuhlfrequenz und Stuhlkonsistenz sowie subjektive Beschwerden wie Pressen oder das Gefühl unvollständiger Entleerung.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** integer (Stuhlgänge je Zeitraum) + code (Konsistenz) + CodeableConcept (Beschwerden)
- **Werte / Einheit:** Objektiv: Stuhlfrequenz, harte Stuhlkonsistenz; subjektiv: unvollständige Entleerung, Pressen, Beschwerden. Bristol Stool Form Scale im Hintergrund genannt, ohne Empfehlung.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 14.2 Erfassung/Diagnose der Obstipation – Empf. 14.1 (EK, geprüft 2026, Starker Konsens), S. 308. Aussage (eigene Worte, kein Zitat): Für die Diagnose zählen subjektive Angaben und objektive Größen wie Stuhlfrequenz und Konsistenz. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 308); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 14.2 Erfassung/Diagnose der Obstipation – Hintergrund, S. 308–309. Aussage (eigene Worte, kein Zitat): Der Hintergrund nennt die Dokumentation von Stuhlfrequenz und -menge wichtig, um Obstipation früh zu erkennen. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Gehört fachlich zur Laxans-Prophylaxe unter Opioiden (QI 3).

### 34. `malignantBowelObstruction` – Maligne intestinale Obstruktion (MIO)

- **Definition:** Diagnose einer tumorbedingten Darmpassagestörung mit Angabe komplett oder inkomplett und Höhe der Obstruktion; dazu der Verlauf der Leitsymptome unter Therapie.
- **Abschnitt:** palliativ · **Priorität:** B · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** CodeableConcept + code
- **Werte / Einheit:** komplett | inkomplett. Höhe laut Tab. 37: Magenausgang/Duodenum | Dünndarm | Kolon. Leitsymptome laut Empf. 15.1: Übelkeit, Erbrechen, Meteorismus, abdominelle Schmerzen, Stuhlverhalten.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 15.2.1 Erfassung – Empf. 15.1 (EK, modifiziert 2026, Starker Konsens), S. 326. Aussage (eigene Worte, kein Zitat): Bei Verdacht auf MIO werden die Leitsymptome vor, während und nach der symptomatischen Therapie wiederholt nach dem Urteil der Patient:in erfasst. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 326); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 15.2.2 Diagnostik – Empf. 15.3 (EK, geprüft 2026, Starker Konsens), S. 327. Aussage (eigene Worte, kein Zitat): Eine CT von Abdomen und Becken erfolgt, wenn Operation, Systemtherapie oder Intervention erwogen werden oder die Bildgebung für Diagnose und Entscheidung nötig ist. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 327); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 15.1 Einleitung – Definition und Tab. 37, S. 322–325. Aussage (eigene Worte, kein Zitat): Die Einleitung unterscheidet komplette und inkomplette Obstruktion; Tabelle 37 ordnet der Höhe typische Symptome zu. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Die Soll-Empfehlung 15.1 betrifft die Symptome; sie sind über nauseaVomitingAssessment und painIntensityNrs teils abgedeckt. Für Lungenkrebs selten relevant (Einschätzung der KI, steht so nicht in der Quelle).

### 35. `malignantWoundAssessment` – Maligne Wunde – Anamnese und Wundassessment

- **Definition:** Strukturierte Erfassung einer malignen Wunde zu Beginn und im Verlauf: Lage, Größe, Exsudat, Geruch, Blutung, Schmerz sowie subjektives Erleben und Fähigkeit zum Selbstmanagement.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** neu · **Schutzbedürftig:** ja
- **Datentyp:** Reference (Wunddokumentationsbogen) + CodeableConcept je Kriterium
- **Werte / Einheit:** Kriterien laut Tab. 41, u. a. Wundlokalisation, Wundgröße in cm, Wundgeruch (kein | leicht | moderat | stark | sehr stark), Blutung/Blutungsneigung, Exsudat-Quantität und -Qualität, Entzündungszeichen. Instrumente laut Tab. 43 und QI 8: HOPE Wundversorgung, FKB-20, FLQA-wk, Wound-QoL.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 16.2 Erfassung und Evaluation – Empf. 16.1 (EK, modifiziert 2026, Starker Konsens), S. 358. Aussage (eigene Worte, kein Zitat): Zu Beginn der Versorgung gehören eine umfassende wundbezogene Anamnese mit subjektivem Erleben und Selbstmanagement und ein vollständiges Wundassessment. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 358); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 24 Qualitätsindikatoren, Tab. 75 – QI 8: Assessment maligner Wunden, S. 640. Aussage (eigene Worte, kein Zitat): Zähler: Patient:innen mit Assessment des exulzerierenden Tumors mit einem spezifischen Instrument; Nenner: Patient:innen in APV und SPV mit exulzerierendem Tumor. *Prüfung:* bestätigt 2026-12-04: QI-Nummer, Titel und Seite in Tab. 75; Zähler und Nenner sinngemäß richtig wiedergegeben. (Zugriff 2026-12-03)
  - Kap. 16.2 Erfassung und Evaluation – Tab. 41 und Hintergrund, S. 361–363. Aussage (eigene Worte, kein Zitat): Tabelle 41 listet die Kriterien des Wundassessments; das Assessment erfolgt schriftlich mit strukturierten Bögen zu Beginn und regelmäßig im Verlauf. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Für Lungenkrebs selten relevant (Einschätzung der KI, steht so nicht in der Quelle). Fotodokumentation nennt der Hintergrund als mögliche Ergänzung.

### 36. `anxietyHadsScore` – Angst-Screening – Instrument und Ergebnis

- **Definition:** Verfeinerung des vorhandenen Elements: Angst-Screening unabhängig vom Instrument führen (Instrument plus Ergebnis) und um den GAD-2 ergänzen. Ohne Selbstauskunft Fremdeinschätzung durch das Team mit Einbezug der Angehörigen.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** ergaenzt anxietyHadsScore · **Schutzbedürftig:** ja
- **Datentyp:** CodeableConcept (Instrument) + integer (Score); heute integer (HADS-A)
- **Werte / Einheit:** GAD-2: zwei Fragen, je 0–3 (Tab. 48). MIDOS, Symptom Angst: keine | leichte | mittlere | starke (Tab. 49). IPOS: Fragen F3 und F4 (Tab. 50).
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 17.2 Erfassung – Empf. 17.1 (EK, modifiziert 2026, Starker Konsens), S. 408. Aussage (eigene Worte, kein Zitat): Angst ist aktiv und regelmäßig zu prüfen; bei Aufnahme wird nach psychischen Vorerkrankungen gefragt. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 408); Stärke im Kasten: „soll“; Wortlaut schon zitiert in elements/palliative/anxietyHadsScore.yaml, elements/primary-care/mentalHealthStatus.yaml. (Zugriff 2026-12-03)
  - Kap. 17.2 Erfassung – Empf. 17.2 (0, LoE 3, geprüft 2026, Konsens), S. 408. Aussage (eigene Worte, kein Zitat): Ein validiertes, standardisiertes Screeninginstrument kann eingesetzt werden; ein bestimmtes Instrument nennt die Empfehlung nicht. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 408); Stärke im Kasten: „kann“; Wortlaut schon zitiert in elements/palliative/anxietyHadsScore.yaml, elements/primary-care/standardizedAssessmentScore.yaml. (Zugriff 2026-12-03)
  - Kap. 17.2 Erfassung – Empf. 17.4 (EK, geprüft 2026, Konsens), S. 408. Aussage (eigene Worte, kein Zitat): Ist keine Selbstauskunft möglich, erfasst das multiprofessionelle Team das Ausmaß der Angst an nonverbalen Zeichen und bezieht die Angehörigen ein. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 408); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 17.2 Erfassung – Hintergrund und Tab. 48–50, S. 411–412. Aussage (eigene Worte, kein Zitat): Für die Praxis in Deutschland nennt der Hintergrund GAD-2 und MIDOS; die HADS gilt als aufwändiger und im palliativen Alltag wenig genutzt. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Schon als offener Punkt im YAML vermerkt (Instrumentenwahl, GAD-2). Keine neue Fundstelle, nur Bestätigung.

### 37. `psychiatricHistory` – Psychische Vorerkrankungen (Anamnese)

- **Definition:** Bei Aufnahme erhobene Angabe zu früheren oder bestehenden psychischen Erkrankungen.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** ergaenzt comorbidity · **Schutzbedürftig:** ja
- **Datentyp:** CodeableConcept (mehrfach)
- **Werte / Einheit:** Diagnosen; die Quelle nennt keine Werteliste.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 17.2 Erfassung – Empf. 17.1 (EK, modifiziert 2026, Starker Konsens), S. 408. Aussage (eigene Worte, kein Zitat): Bei Aufnahme ist eine Anamnese möglicher psychischer Vorerkrankungen zu erheben. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 408); Stärke im Kasten: „soll“; Wortlaut schon zitiert in elements/palliative/anxietyHadsScore.yaml, elements/primary-care/mentalHealthStatus.yaml. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Empfehlung 2026 geändert (welcher Teil, zeigt der Kasten nicht). Psychische Vorerkrankungen sind Diagnosen; das Bestandselement comorbidity (primarycare, ICD-10-GM) kann sie aufnehmen. Neu wären die Erhebung bei Aufnahme in die Palliativversorgung und die Kennzeichnung als psychiatrische Anamnese. Nachbar: mentalHealthStatus (primarycare).

### 38. `psychiatricConsultation` – Psychiatrisches / psychotherapeutisches Konsil

- **Definition:** Angabe, ob psychiatrische oder psychotherapeutische Expertise hinzugezogen wurde, mit Datum und Anlass.
- **Abschnitt:** palliativ · **Priorität:** B · **Bezug:** neu · **Schutzbedürftig:** ja
- **Datentyp:** dateTime + CodeableConcept (Anlass)
- **Werte / Einheit:** Anlässe laut Empfehlungen: Unsicherheit bei Diagnose oder Behandlungsplanung | komplexe psychiatrische Vorgeschichte | akute Selbst- oder Fremdgefährdung | (per)akute Suizidalität | Beratungswunsch des Teams.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 17.4 Haltungen und allgemeine nicht-medikamentöse Maßnahmen – Empf. 17.8 (EK, geprüft 2026, Starker Konsens), S. 422. Aussage (eigene Worte, kein Zitat): Bei Angst sollte psychiatrische oder psychotherapeutische Expertise hinzugezogen werden, wenn Unsicherheit, komplexe Vorgeschichte oder akute Gefährdung bestehen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 422); Stärke im Kasten: „sollte“. (Zugriff 2026-12-03)
  - Kap. 20.4.4 Strategien und Techniken – Empf. 20.12 (EK, geprüft 2026, Starker Konsens), S. 522. Aussage (eigene Worte, kein Zitat): Bei Todeswunsch ist solche Expertise hinzuzuziehen bei diagnostischer Unsicherheit, (per)akuter Suizidalität oder Beratungswunsch der Begleitenden. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 522); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Nicht deckungsgleich mit psychoOncologyReferral (followup) und psychoOncologyContact (primarycare).

### 39. `depressionScreeningTwoQuestions` – Depressions-Screening (2-Fragen-Test)

- **Definition:** Ergebnis eines kurzen Screenings auf Depression mit zwei Fragen zu gedrückter Stimmung und Verlust von Freude im letzten Monat. Ein auffälliges Ergebnis führt zur Diagnostik nach ICD-10.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** ergaenzt phq9DepressionScore · **Schutzbedürftig:** ja
- **Datentyp:** code (auffällig/unauffällig) + boolean je Frage
- **Werte / Einheit:** Je Frage ja/nein. Eine Schwelle nennt die Empfehlung nicht.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 18.3.1 Screening – Empf. 18.2 (A, LoE 4, geprüft 2026, Starker Konsens), S. 450. Aussage (eigene Worte, kein Zitat): Das Vorliegen einer Depression ist aktiv und regelmäßig zu prüfen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 450); Stärke im Kasten: „soll“; Wortlaut schon zitiert in elements/palliative/phq9DepressionScore.yaml, elements/primary-care/mentalHealthStatus.yaml. (Zugriff 2026-12-03)
  - Kap. 18.3.1 Screening – Empf. 18.3 (B, LoE 1+, geprüft 2026, Konsens), S. 450. Aussage (eigene Worte, kein Zitat): Zur Erkennung sollte ein Screeningverfahren eingesetzt werden. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 450); Stärke im Kasten: „sollte“; Wortlaut schon zitiert in elements/palliative/phq9DepressionScore.yaml, elements/primary-care/standardizedAssessmentScore.yaml. (Zugriff 2026-12-03)
  - Kap. 18.3.1 Screening – Empf. 18.4 (0, LoE 4, geprüft 2026, Konsens), S. 451. Aussage (eigene Worte, kein Zitat): Als Screening kann der 2-Fragen-Test genutzt werden; die Empfehlung gibt beide Fragen wörtlich vor. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 451); Stärke im Kasten: „kann“. (Zugriff 2026-12-03)
  - Kap. 18.3.1 Screening – Hintergrund, S. 451–452. Aussage (eigene Worte, kein Zitat): Der Hintergrund nennt die HADS als geeignetes Screening bei Krebs und das 2-Fragen-Instrument nach Whooley. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Kap. 18.3.1 nennt den PHQ-9 nicht als Screeninginstrument. Schon als offener Punkt im YAML phq9DepressionScore vermerkt. Nachbar: standardizedAssessmentScore (primarycare) zitiert Empf. 18.3. Die Soll-Empfehlung 18.2 verlangt die Prüfung auf Depression; das 2-Fragen-Instrument selbst ist nur eine Kann-Empfehlung (18.4).

### 40. `depressionDiagnosisSeverity` – Depression – Diagnose mit Schweregrad

- **Definition:** Nach auffälligem Screening gestellte Diagnose einer Depression nach den ICD-10-Kriterien mit Schweregrad und Verlauf; abgegrenzt von Anpassungsstörung, Dysthymie, organischer depressiver Störung und Trauerreaktion.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** neu · **Schutzbedürftig:** ja
- **Datentyp:** CodeableConcept (Diagnose) + code (Schweregrad)
- **Werte / Einheit:** Schweregrad: leicht | mittelgradig | schwer (Kap. 18.3.3, Abb. 13).
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 18.3.2 Diagnosestellung einer Depression – Empf. 18.5 (EK, modifiziert 2026, Starker Konsens), S. 452. Aussage (eigene Worte, kein Zitat): Bei auffälligem Screening wird die Diagnose über Haupt- und Zusatzsymptome nach ICD-10 gestellt, mit Schweregrad und Verlauf. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 452); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 18.2 Differentialdiagnose Depression – Empf. 18.1 (EK, geprüft 2026, Starker Konsens), S. 444. Aussage (eigene Worte, kein Zitat): Bei depressiver Symptomatik ist zu klären, welcher der fünf genannten Diagnosegruppen sie zuzuordnen ist. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 444); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 18.3.3 Einschätzung des Schweregrades – Hintergrund und Abb. 13, S. 455–456. Aussage (eigene Worte, kein Zitat): Der Schweregrad richtet sich nach der Zahl der Zusatzsymptome; Abbildung 13 zeigt die Bestimmung nach ICD-10-GM. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
- **Standardziele:** ICD-10-GM 2026 (BfArM, geprüft 2026-12-04): F32.0 Leichte depressive Episode, F32.1 Mittelgradige depressive Episode, F32.2 Schwere depressive Episode ohne psychotische Symptome, F32.3 Schwere depressive Episode mit psychotischen Symptomen; F33.0–F33.2 rezidivierende depressive Störung mit gegenwärtig leichter, mittelgradiger bzw. schwerer Episode (ohne psychotische Symptome).
- **Hinweise:** Empf. 18.5 ist 2026 geändert. Die Therapieempfehlungen 18.6–18.9 hängen am Schweregrad. Nachbarn: comorbidity, mentalHealthStatus (primarycare). Die ICD-10-GM bildet den Schweregrad im Code ab; eine Erfassung über comorbidity wäre möglich (zu entscheiden).

### 41. `spiritualCareDocumentation` – Spirituelle Bedürfnisse und Interventionen (Inhalt)

- **Definition:** Mit Einverständnis der Patient:in dokumentierte spirituelle und existenzielle Bedürfnisse sowie dazu geführte Gespräche und andere Interventionen, einschließlich des Wunsches nach Seelsorge.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** ergaenzt spiritualNeedsAssessment · **Schutzbedürftig:** ja
- **Datentyp:** text oder CodeableConcept + boolean (Einverständnis)
- **Werte / Einheit:** Instrumente im Hintergrund: 2Q-SAM (zwei offene Fragen), Spiritual Needs Questionnaire Kurzversion SpNQ-10 (10 Items), Langversion SpNQ-20 (laut Tab. 66 mit 27 Items und Freitextfeldern), Indikationen-Set für Spiritual Care und Seelsorge (Tab. 66, S. 493); halbstrukturiertes Interview SPIR (S. 492).
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 19.5 Dokumentation spiritueller Bedürfnisse und Interventionen – Empf. 19.8 (EK, neu 2026, Konsens), S. 499. Aussage (eigene Worte, kein Zitat): Spirituelle und existenzielle Bedürfnisse und dazu erfolgte Gespräche oder Interventionen sind mit Einverständnis zu dokumentieren und im Team weiterzugeben. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 499); Stärke im Kasten: „soll“; Wortlaut schon zitiert in elements/palliative/spiritualNeedsAssessment.yaml. (Zugriff 2026-12-03)
  - Kap. 19.4 Interventionen im Umgang mit spirituellen Bedürfnissen (Spiritual Care) – Empf. 19.6 (EK, neu 2026, Konsens), S. 497. Aussage (eigene Worte, kein Zitat): Den Wunsch nach Begleitung durch professionelle Seelsorge hat das Team zu berücksichtigen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 497); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 19.3 Wahrnehmung, Erfassung und Erkennung spiritueller Bedürfnisse (spiritual needs) – Empf. 19.3 (B, LoE 3, neu 2026, Starker Konsens), S. 491. Aussage (eigene Worte, kein Zitat): Spirituelle Bedürfnisse sollten zu Beginn und im Verlauf wahrgenommen werden. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 491); Stärke im Kasten: „sollte“; Wortlaut schon zitiert in elements/palliative/spiritualNeedsAssessment.yaml. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Das vorhandene Element ist ein ja/nein zur Erfassung; Inhalt und Interventionen verweist es auf eine gesonderte Dokumentation. Weltanschauliche Angaben sind besonders geschützt (Art. 9 DSGVO); das Einverständnis ist Teil der Empfehlung.

### 42. `wishToDie` – Todeswunsch – Form, Ausprägung, Verlauf

- **Definition:** Verfeinerung des vorhandenen Elements: Form, Ausprägung, Verlauf und subjektive Anlässe des Todeswunsches kodiert erfassen statt nur ja/nein.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** ergaenzt wishToDie · **Schutzbedürftig:** ja
- **Datentyp:** code (Form) + text (Anlässe) + dateTime; heute boolean
- **Werte / Einheit:** Formen laut Abb. 18 (S. 507), Zeile „Mod. nach Wolfersdorf und Lindner“: Lebenssattheit | Lebensmüdigkeit | unspezifische Wünsche nach Ruhe | Suizidalität (distanziert → latent → akut → perakut). Die Abbildung stellt daneben drei weitere Einteilungen dar. Validierte Instrumente können laut Empf. 20.6 begleitend genutzt werden.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 20.3 Screening und Erfassung – Empf. 20.5 (EK, geprüft 2026, Konsens), S. 514. Aussage (eigene Worte, kein Zitat): Bei geäußertem Todeswunsch sind Verlauf, Ausprägung, subjektive Anlässe sowie Suizidgedanken, -absichten und -pläne zu erfragen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 514); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 20.3 Screening und Erfassung – Empf. 20.3 (A, LoE 3, modifiziert 2026, Starker Konsens), S. 513. Aussage (eigene Worte, kein Zitat): Im Verlauf ist aktiv nach Todeswünschen zu fragen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 513); Stärke im Kasten: „soll“; Wortlaut schon zitiert in elements/palliative/wishToDie.yaml. (Zugriff 2026-12-03)
  - Kap. 20.3 Screening und Erfassung – Empf. 20.6 (0, LoE 3, geprüft 2026, Starker Konsens), S. 514. Aussage (eigene Worte, kein Zitat): Validierte Instrumente können das Gespräch begleiten. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 514); Stärke im Kasten: „kann“. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Schon als offener Punkt im YAML vermerkt (Differenzierung, SNOMED-Kandidaten); die dort genannte Liste aus Abb. 18 lässt „unspezifische Wünsche nach Ruhe“ aus. Keine neue Fundstelle, nur Bestätigung.

### 43. `suicidalityAssessment` – Suizidalität (Gedanken, Absichten, Pläne)

- **Definition:** Bei geäußertem Todeswunsch erfragte Angaben zu Suizidgedanken, Suizidabsichten und Suizidplänen; dazu die Einschätzung, ob akute Suizidalität vorliegt.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** neu · **Schutzbedürftig:** ja
- **Datentyp:** code (mehrfach) + dateTime
- **Werte / Einheit:** Vorschlag aus Empf. 20.5: keine | Suizidgedanken | Suizidabsicht | Suizidplan. Stufen der Suizidalität laut Abb. 18 (S. 507): distanziert | latent | akut | perakut; „perakut“ ist in Empf. 20.13 erläutert.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 20.3 Screening und Erfassung – Empf. 20.5 (EK, geprüft 2026, Konsens), S. 514. Aussage (eigene Worte, kein Zitat): Zu erfragen sind auch mögliche Suizidgedanken, Suizidabsichten und Suizidpläne. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 514); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 20.4.4 Strategien und Techniken – Empf. 20.7 (A, LoE 4, geprüft 2026, Konsens), S. 520. Aussage (eigene Worte, kein Zitat): Bei Todeswunsch sind Hilf- und Hoffnungslosigkeit, Sinnverlust, Demoralisation, Depressivität und gegebenenfalls Suizidalität zu erfassen und zu behandeln. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 520); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 20.4.5 Besondere Maßnahmen – Empf. 20.13 (EK, geprüft 2026, Konsens), S. 528. Aussage (eigene Worte, kein Zitat): Bei perakuter Suizidalität ist die Einweisung in eine psychiatrische Klinik unter Abwägung von Nutzen und Schaden zu prüfen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 528); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Der boolean wishToDie bildet das nicht ab. Höchste Schutzstufe; Zugriffskonzept wie bei wishToDie nötig.

### 44. `dateOfDeath` – Sterbedatum

- **Definition:** Datum des Todes der Patient:in. Bezugspunkt für mehrere Qualitätsindikatoren der Leitlinie (Zeitfenster 72 Stunden und 14 Tage vor dem Tod).
- **Abschnitt:** register-uebergreifend · **Priorität:** A · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** date (für die 72-Stunden-Fenster dateTime)
- **Werte / Einheit:** Datum, bei Bedarf mit Uhrzeit
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 24 Qualitätsindikatoren, Tab. 75 – QI 4: Symptomassessment in der Sterbephase, S. 639. Aussage (eigene Worte, kein Zitat): Nenner: alle verstorbenen Patient:innen in APV und SPV; Zeitfenster 72 Stunden vor dem Tod. *Prüfung:* bestätigt 2026-12-04: QI-Nummer, Titel und Seite in Tab. 75; Zähler und Nenner sinngemäß richtig wiedergegeben. (Zugriff 2026-12-03)
  - Kap. 24 Qualitätsindikatoren, Tab. 75 – QI 6: Beenden von tumorspezifischen Maßnahmen in der Sterbephase, S. 640. Aussage (eigene Worte, kein Zitat): Zeitfenster 14 Tage vor dem Tod. *Prüfung:* bestätigt 2026-12-04: QI-Nummer, Titel und Seite in Tab. 75; Zähler und Nenner sinngemäß richtig wiedergegeben. (Zugriff 2026-12-03)
  - Kap. 24 Qualitätsindikatoren, Tab. 75 – QI 11: Spezialisierte Palliativversorgung, S. 641. Aussage (eigene Worte, kein Zitat): Nenner: alle an einer Tumorerkrankung verstorbenen Patient:innen. *Prüfung:* bestätigt 2026-12-04: QI-Nummer, Titel und Seite in Tab. 75; Zähler und Nenner sinngemäß richtig wiedergegeben. (Zugriff 2026-12-03)
- **Standardziele:** oBDS 2021 (basisdatensatz.de, Feldliste, geprüft 2026-12-04): Abschnitt 20 Tod, Feld 20.1 Sterbedatum (weitere Felder 20.2 Tod tumorbedingt, 20.3/20.4 Todesursache ICD und Version) · oBDS XML-Schema 3.1.0 (Stand 14.10.2026): Element Tod (Tod_Typ) mit Sterbedatum (Datum_Tag_genau_Typ) · MII KDS Onkologie 2026.0.3 (Paket-Registry „latest“): https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/StructureDefinition/mii-pr-onko-tod, Observation.effective[x] = Sterbedatum
- **Hinweise:** Im Katalog fehlt bisher jede Angabe zum Tod. QI 4, 5, 6 und 11 sind ohne Sterbedatum nicht berechenbar. Das oBDS-Sterbedatum ist taggenau; für die 72-Stunden-Fenster von QI 4 und QI 5 reicht das nur näherungsweise. Fachliche Passung der Profile nicht geprüft.

### 45. `lastTumorSpecificTherapyDate` – Letzte tumorspezifische Therapie (Datum, Art)

- **Definition:** Datum und Art der letzten tumorspezifischen Maßnahme (Systemtherapie, Strahlentherapie). Zeigt, ob in den letzten 14 Tagen vor dem Tod noch tumorspezifisch behandelt wurde.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** ergaenzt cancerTreatmentHistory · **Schutzbedürftig:** nein
- **Datentyp:** dateTime + code (Art)
- **Werte / Einheit:** Art laut QI 6: Systemtherapie | Strahlentherapie.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 24 Qualitätsindikatoren, Tab. 75 – QI 6: Beenden von tumorspezifischen Maßnahmen in der Sterbephase, S. 640. Aussage (eigene Worte, kein Zitat): Zähler: Patient:innen mit tumorspezifischen Maßnahmen innerhalb von 14 Tagen vor dem Tod; Qualitätsziel niedrig. *Prüfung:* bestätigt 2026-12-04: QI-Nummer, Titel und Seite in Tab. 75; Zähler und Nenner sinngemäß richtig wiedergegeben. (Zugriff 2026-12-03)
  - Kap. 21.5 Medikamente und Maßnahmen in der Sterbephase / Absetzen von Medikamenten und Maßnahmen in der Sterbephase – Empf. 21.28 (EK, geprüft 2026, Konsens), S. 555. Aussage (eigene Worte, kein Zitat): Tumorspezifische Medikamente und Maßnahmen sind in der Sterbephase zu beenden. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 555); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** cancerTreatmentHistory (primarycare) führt laut Definition Behandlungen mit Zeitraum, aber nicht als eigenen, auswertbaren Wert (offener Punkt im YAML). systemicTherapyRegimen (surveillance) und treatmentStatus (primarycare) halten den laufenden Stand. Auch aus Therapiedaten ableitbar.

### 46. `terminalRestlessness` – Unruhe in der Sterbephase (erfasst)

- **Definition:** Angabe, ob in den letzten 72 Stunden vor dem Tod Unruhe beurteilt wurde, und mit welchem Ergebnis.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** boolean (erfasst) + code (Ausprägung) + dateTime
- **Werte / Einheit:** Instrument offen; laut QI 5 künftig über IPOS und MIDOS zu erfassen.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 24 Qualitätsindikatoren, Tab. 75 – QI 5: Erfassung von Unruhe in der Sterbephase, S. 639. Aussage (eigene Worte, kein Zitat): Zähler: Patient:innen mit Beurteilung von Unruhe in den letzten 72 Stunden vor dem Tod; Nenner: alle Verstorbenen in APV und SPV. *Prüfung:* bestätigt 2026-12-04: QI-Nummer, Titel und Seite in Tab. 75; Zähler und Nenner sinngemäß richtig wiedergegeben. (Zugriff 2026-12-03)
  - Kap. 21.4.5 Angst und Unruhe in der Sterbephase – Empfehlungen 21.22–21.24, S. 553. Aussage (eigene Worte, kein Zitat): Der Abschnitt regelt Allgemeinmaßnahmen und Medikamente bei Angst mit oder ohne Unruhe und den Vorrang der Delirbehandlung. *Prüfung:* korrigiert 2026-12-04: Es sind drei konsensbasierte Empfehlungen (21.22 „soll“, 21.23 „kann“, 21.24 „soll“), kein Hintergrundtext; Seite 553 bestätigt. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Eine eigene Empfehlung zur Erfassung der Unruhe gibt es nicht; die Forderung stammt aus dem QI.

### 47. `deliriumAssessment` – Delir – Symptome erkannt

- **Definition:** Angabe, ob Zeichen eines Delirs vorliegen: rascher Beginn, schwankender Verlauf, Störung von Bewusstsein, Aufmerksamkeit und Denken, gestörter Tag-Nacht-Rhythmus.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** boolean oder CodeableConcept (Instrument + Ergebnis) + dateTime
- **Werte / Einheit:** Instrument im Hintergrund: Confusion Assessment Method (CAM), Tab. 72. Die Empfehlung selbst nennt kein Instrument.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 21.4.2 Delir in der Sterbephase – Empf. 21.11 (EK, geprüft 2026, Konsens), S. 544. Aussage (eigene Worte, kein Zitat): Delirsymptome sind so früh wie möglich zu erkennen; die Empfehlung zählt typische Zeichen auf. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 544); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 21.4.2 Delir in der Sterbephase – Hintergrund und Tab. 72, S. 546. Aussage (eigene Worte, kein Zitat): Als Diagnoseinstrument stellt der Hintergrund die CAM in deutscher Fassung vor. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Als eigenes Thema behandelt die Leitlinie das Delir nur im Kapitel Sterbephase (Kap. 21.4.2).

### 48. `deathRattle` – Rasselatmung

- **Definition:** Angabe, ob in der Sterbephase eine Rasselatmung besteht und ob sie die Patient:in belastet.
- **Abschnitt:** palliativ · **Priorität:** B · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** boolean + code (belastend ja/nein)
- **Werte / Einheit:** vorhanden ja/nein; belastend ja/nein
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 21.4.3 Rasselatmung – Empf. 21.15 (EK, modifiziert 2026, Starker Konsens), S. 548. Aussage (eigene Worte, kein Zitat): Bei Rasselatmung in der Sterbephase ist auf künstliche Flüssigkeitszufuhr zu verzichten. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 548); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 21.2 Das Sterben diagnostizieren – Empf. 21.1 (0, LoE 4, geprüft 2026, Starker Konsens), S. 536. Aussage (eigene Worte, kein Zitat): Eine veränderte Atmung, etwa rasselnd, zählt zu den Kriterien für den Beginn der Sterbephase. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 536); Stärke im Kasten: „kann“; Wortlaut schon zitiert in elements/palliative/dyingPhaseDiagnosed.yaml. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Keine Empfehlung zur Erfassung; der Befund ist Voraussetzung der Therapieempfehlungen 21.15–21.20.

### 49. `dryMouth` – Mundtrockenheit (Xerostomie)

- **Definition:** Angabe, ob belastende Mundtrockenheit besteht. Nenner des Qualitätsindikators zur Mundpflege.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** boolean oder CodeableConcept
- **Werte / Einheit:** Laut QI 7 (Nenner): Mundtrockenheit nach ICD-10-GM R68.2 („Mundtrockenheit, nicht näher bezeichnet“).
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 24 Qualitätsindikatoren, Tab. 75 – QI 7: Mundpflege, S. 640. Aussage (eigene Worte, kein Zitat): Nenner: Patient:innen in APV und SPV mit Mundtrockenheit. *Prüfung:* bestätigt 2026-12-04: QI-Nummer, Titel und Seite in Tab. 75; Zähler und Nenner sinngemäß richtig wiedergegeben. (Zugriff 2026-12-03)
  - Kap. 21.4.4 Mundtrockenheit (Xerostomie) – Empf. 21.21 (B, LoE 4, geprüft 2026, Starker Konsens), S. 551. Aussage (eigene Worte, kein Zitat): Bei belastender Mundtrockenheit sollten Mundschleimhaut und Lippen regelmäßig und nach Bedürfnis befeuchtet werden. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 551); Stärke im Kasten: „sollte“. (Zugriff 2026-12-03)
- **Standardziele:** ICD-10-GM 2026 (BfArM, geprüft 2026-12-04): R68.2 Mundtrockenheit, nicht näher bezeichnet
- **Hinweise:** Der Code steht so im QI (dort „R 68.2“) und gilt in der ICD-10-GM 2026 unverändert. Die Soll-Vorgaben des QI betreffen die Mundpflege, nicht die Diagnose selbst.

### 50. `oralCare` – Mundpflege durchgeführt

- **Definition:** Angabe, ob bei Mundtrockenheit Mundpflege erfolgt (regelmäßiges Befeuchten von Mundschleimhaut und Lippen nach Bedürfnis).
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** boolean + dateTime
- **Werte / Einheit:** ja | nein
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 24 Qualitätsindikatoren, Tab. 75 – QI 7: Mundpflege, S. 640. Aussage (eigene Worte, kein Zitat): Zähler: Patient:innen mit Mundpflege; Ziel ist möglichst häufige Mundpflege bei Mundtrockenheit. *Prüfung:* bestätigt 2026-12-04: QI-Nummer, Titel und Seite in Tab. 75; Zähler und Nenner sinngemäß richtig wiedergegeben. (Zugriff 2026-12-03)
  - Kap. 21.4.4 Mundtrockenheit (Xerostomie) – Empf. 21.21 (B, LoE 4, geprüft 2026, Starker Konsens), S. 551. Aussage (eigene Worte, kein Zitat): Die Empfehlung beschreibt das Befeuchten mit Substanzen, die den Vorlieben der Sterbenden entsprechen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 551); Stärke im Kasten: „sollte“. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Pflegerische Maßnahme; Quelle der Daten wäre die Pflegedokumentation.

### 51. `icdDeactivation` – ICD-Schockfunktion deaktiviert

- **Definition:** Angabe, ob bei Patient:innen mit implantiertem Kardioverter-Defibrillator die Schockfunktion in der Sterbephase abgeschaltet wurde, mit Datum.
- **Abschnitt:** palliativ · **Priorität:** B · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** boolean + dateTime
- **Werte / Einheit:** ja | nein | kein ICD vorhanden
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 21.5 Medikamente und Maßnahmen in der Sterbephase / Absetzen von Medikamenten und Maßnahmen in der Sterbephase – Empf. 21.33 (EK, modifiziert 2026, Starker Konsens), S. 556. Aussage (eigene Worte, kein Zitat): Bei ICD-Träger:innen in der Sterbephase ist die Schockfunktion zu deaktivieren. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 556); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 6.5 Vorausschauende Versorgungsplanung – Hintergrund, S. 117. Aussage (eigene Worte, kein Zitat): Schon bei der Aufklärung zum ICD sollte auf die mögliche Deaktivierung in der Sterbephase hingewiesen werden. *Prüfung:* bestätigt 2026-12-04: Aussage steht sinngemäß auf der angegebenen Seite. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Betrifft nur Patient:innen mit ICD. Gefordert ist die Maßnahme, nicht die Dokumentation. Der Hintergrund auf S. 117 verweist dafür auf „Empfehlung 21.27“; die ICD-Empfehlung trägt in Version 3.0 die Nummer 21.33.

### 52. `palliativeSedation` – Gezielte (palliative) Sedierung

- **Definition:** Angaben zu einer gezielten Sedierung: Anlass, Behandlungsziel, Beginn, vorübergehend oder kontinuierlich, angestrebte Tiefe, Medikamente, Einwilligung und der vorab festgelegte Zeitpunkt der Neubewertung.
- **Abschnitt:** palliativ · **Priorität:** A · **Bezug:** neu · **Schutzbedürftig:** ja
- **Datentyp:** CodeableConcept (Anlass, Art) + Period + integer (RASS-PAL) + dateTime (Neubewertung)
- **Werte / Einheit:** Art: vorübergehend | kontinuierlich bis zum Tod. Tiefe nach RASS-PAL: leichte Sedierung −1 bis −2, tiefe Sedierung ≤ −3 (S. 559). Neubewertung nach Leidensintensität, Sedierungstiefe und unerwünschten Arzneimittelwirkungen (S. 560).
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 21.5.1 Gezielte (palliative) Sedierung – Empf. 21.35 (EK, neu 2026, Konsens), S. 559. Aussage (eigene Worte, kein Zitat): Die Sedierung beginnt als vorübergehende Sedierung und wird nach einem vorab festgelegten Zeitraum neu bewertet; in akuten Krisen ist eine Sedierung bis zum Tod möglich. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 559); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 21.5.1 Gezielte (palliative) Sedierung – Empf. 21.34 (EK, geprüft 2026, Konsens), S. 559. Aussage (eigene Worte, kein Zitat): Die Sedierung führen erfahrene Ärzt:innen und Pflegefachpersonen der spezialisierten Palliativversorgung durch. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 559); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
  - Kap. 21.5.1 Gezielte (palliative) Sedierung – Hintergrund, S. 559–560. Aussage (eigene Worte, kein Zitat): Der Hintergrund nennt Sedierungstiefen nach RASS-PAL, Fallbesprechung und Einwilligung als Voraussetzungen und verlangt, Behandlungsziel und Medikamente zu dokumentieren. *Prüfung:* korrigiert 2026-12-04: Im Druckbild steht „RASS-PAL ≤ -3“ (Minus am Zeilenende); die frühere Lesart „≤ 3“ war ein Fehler der Textumwandlung. (Zugriff 2026-12-03)
  - Kap. 20.4.5 Besondere Maßnahmen – Empf. 20.14 (EK, geprüft 2026, Starker Konsens), S. 528. Aussage (eigene Worte, kein Zitat): Bei nicht beherrschbaren Symptomen mit daraus folgendem Todeswunsch kann eine gezielte Sedierung angeboten werden. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 528); Stärke im Kasten: „kann“. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Empf. 21.35 neu in Version 3.0. Der Hintergrund verweist auf Handlungshilfen der DGP (iSedPall); nicht ausgewertet.

### 53. `artificialNutritionHydration` – Künstliche Ernährung und Flüssigkeitszufuhr (Status)

- **Definition:** Angabe, ob künstliche Ernährung und Flüssigkeitszufuhr begonnen, fortgeführt oder beendet wurden, mit Datum der Entscheidung.
- **Abschnitt:** palliativ · **Priorität:** B · **Bezug:** neu · **Schutzbedürftig:** nein
- **Datentyp:** code (Status, Art) + dateTime
- **Werte / Einheit:** Vorschlag: nicht begonnen | fortgeführt | beendet; Art: Ernährung | Flüssigkeit; enteral | parenteral. Nicht aus der Quelle.
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 21.5.2 Künstliche Ernährung und Flüssigkeitszufuhr – Empf. 21.36 (B, LoE 2+, geprüft 2026, Konsens), S. 561. Aussage (eigene Worte, kein Zitat): Nach Abwägung im Einzelfall sollten künstliche Ernährung und Flüssigkeit bei Sterbenden nicht fortgeführt oder begonnen werden. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 561); Stärke im Kasten: „sollte“. (Zugriff 2026-12-03)
  - Kap. 21.4.3 Rasselatmung – Empf. 21.15 (EK, modifiziert 2026, Starker Konsens), S. 548. Aussage (eigene Worte, kein Zitat): Bei Rasselatmung ist künstliche Flüssigkeitszufuhr zu unterlassen. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 548); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Fachlich Teil der Therapiebegrenzung (Kandidat treatmentLimitation); zu klären, ob dort als Wert oder als eigenes Element.

### 54. `dyingPhaseInformationGiven` – Information über den nahenden Tod erfolgt

- **Definition:** Angabe, ob die sterbende Person und die Angehörigen über den nahen Tod und die zu erwartenden Veränderungen informiert wurden, mit Datum.
- **Abschnitt:** palliativ · **Priorität:** B · **Bezug:** neu · **Schutzbedürftig:** ja
- **Datentyp:** boolean + dateTime
- **Werte / Einheit:** ja | nein; getrennt für Patient:in und Angehörige
- **Fundstellen** (S3-LL Palliativmedizin 3.0 (Juli 2026, AWMF 128-001OL); https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin):
  - Kap. 21.3 Grundsätze und praktische Belange in der Begleitung während der Sterbephase – Empf. 21.5 (EK, geprüft 2026, Konsens), S. 539. Aussage (eigene Worte, kein Zitat): Sterbende und Angehörige sind angemessen über den nahen Tod und die erwartbaren Veränderungen zu informieren. *Prüfung:* bestätigt 2026-12-04: Nummer, Seite, Grad, LoE, Stand und Konsens wie im Kasten (S. 539); Stärke im Kasten: „soll“. (Zugriff 2026-12-03)
- **Standardziele:** nicht geprüft
- **Hinweise:** Gefordert ist die Information, nicht ihre Dokumentation. Nah an illnessDisclosureStatus; zu klären, ob dort abbildbar.

## 5 Abgleich mit den 20 Palliativ-Elementen des Katalogs

| Element | Fundstelle in Version 3.0 | Befund | Kandidaten |
|---|---|---|---|
| `advanceCarePlanning` | Empf. 6.11, 6.13, 6.14 (S. 113–114) | abgedeckt; Status des Angebots fehlt (offener Punkt im YAML) | Nr. 7, Nr. 8 |
| `advanceDirectiveDocument` | Empf. 6.12 (S. 113), Hintergrund S. 117–118 | abgedeckt; Notfallplan und vertretende Person fehlen (offener Punkt im YAML) | Nr. 9, Nr. 10 |
| `anxietyHadsScore` | Empf. 17.1, 17.2 (S. 408), Hintergrund S. 411 | Thema abgedeckt; die Leitlinie nennt für die Praxis GAD-2 und MIDOS, nicht die HADS (offener Punkt im YAML) | Nr. 36, Nr. 37 |
| `caregiverBurden` | Empf. 7.6, 7.7 (S. 125), Tab. 6 (S. 56) | abgedeckt, keine Änderung | Nachbarn: Nr. 11, Nr. 13 |
| `caregiverBurdenScore` | Empf. 7.6, 7.7 (S. 125) | abgedeckt, keine Änderung (CAREPAL-Risikogruppe ist offener Punkt im YAML) | – |
| `complexityLevel` | Empf. 5.3, 5.4 (S. 55), Tab. 6 (S. 56) | abgedeckt, keine Änderung | – |
| `dyingPhaseDiagnosed` | Empf. 21.1, 21.2 (S. 536), Glossar S. 41 | abgedeckt, keine Änderung | Nachbarn: Nr. 44, Nr. 54 |
| `dyspneaIntensityNrs` | Empf. 9.1 (S. 160), Tab. 9 (S. 161), QI 1 (S. 638) | abgedeckt; QI 1 braucht Zeitstempel und Bezug; Fremdeinschätzung fehlt | Nr. 20, Nr. 21, Nr. 22, Nr. 23 |
| `functionalStatus` | Empf. 5.4 (S. 55), Tab. 6 (S. 56) | abgedeckt, keine Änderung | – |
| `illnessPhase` | Empf. 5.4 (S. 55), Tab. 6 (S. 56) | abgedeckt, keine Änderung | – |
| `opioidDailyOmme` | Kap. 10.6 (S. 201–204) | abgedeckt; QI 3 braucht zusätzlich Opioidstatus und Laxans | Nr. 28, Nr. 29 |
| `painIntensityNrs` | Empf. 10.1, 10.2 (S. 185), QI 2 (S. 638) | abgedeckt; QI 2 braucht Zeitstempel und Bezug | Nr. 24, Nr. 26, Nr. 27 |
| `painType` | Hintergrund S. 186, QI 2 (S. 639) | abgedeckt; Ursache und Erkennungsinstrument fehlen | Nr. 25 |
| `palliativeCareTier` | Empf. 5.3, 5.5–5.7 (S. 55–60), QI 11 (S. 641–642) | abgedeckt; QI 11 braucht die konkrete SPV-Struktur | Nr. 2 |
| `phq9DepressionScore` | Empf. 18.2–18.4 (S. 450–451) | Thema abgedeckt; Kap. 18.3.1 nennt den PHQ-9 nicht, sondern HADS und 2-Fragen-Test (offener Punkt im YAML) | Nr. 39, Nr. 40 |
| `qualityOfLifeScore` | Tab. 9 (S. 161), Glossar „Lebensqualität“ (S. 39) | abgedeckt, keine Änderung; kein eigener Empfehlungskasten zu einem Lebensqualitäts-Instrument gefunden | – |
| `spiritualNeedsAssessment` | Empf. 19.3 (S. 491), 19.8 (S. 499) | abgedeckt; Inhalt, Interventionen und Einverständnis fehlen als Merkmal | Nr. 41 |
| `symptomAssessmentInstrument` | Empf. 5.2 (S. 52), Tab. 6 (S. 56), QI 4 (S. 639), QI 10 (S. 641) | abgedeckt; Zeitpunkt und Ergebnis der Erfassung fehlen | Nr. 1 |
| `treatmentDecisionDocumentation` | Empf. 8.1, 8.2, 8.10, 8.11 (S. 147–155), 21.4 (S. 538), 21.40 (S. 565), QI 9 (S. 641) | abgedeckt; Quellen zur Sterbephase fehlen; Therapieziel und Therapiebegrenzung nicht auswertbar | Nr. 15, Nr. 16, Nr. 17 (Nr. 17 nur Fundstellen nachtragen) |
| `wishToDie` | Empf. 20.3 (S. 513), 20.5 (S. 514) | abgedeckt; Form und Suizidalität fehlen (offener Punkt im YAML; die dort genannte Liste aus Abb. 18 lässt „unspezifische Wünsche nach Ruhe“ aus) | Nr. 42, Nr. 43 |

Elemente anderer Phasen, die Kandidaten berühren: `tumorBoardDecision`, `treatmentIntent`, `currentMedicationPlan`, `ongoingSupportiveServices`, `socialSituation` (Bezug von Nr. 11), `comorbidity` (Bezug von Nr. 37), `cancerTreatmentHistory` (Bezug von Nr. 45), `standardizedAssessmentScore`, `mentalHealthStatus`, `patientGoalsAndPreferences`, `psychoOncologyContact` (primarycare); `earlyPalliativeReferral` (zitiert schon Empf. 5.32), `systemicTherapyRegimen`, `adverseEventCtcae`, `qolEortcQlqC30`, `patientReportedSymptomWeb` (surveillance); `psychoOncologyReferral`, `distressThermometerScore` (followup). Screening-Entwürfe: Die Gegenprüfung hat Bezeichnung und Definition aller 53 Entwürfe (Branch `feat/screening-episode-preparation`) durchsucht; keiner berührt einen Kandidaten dieses Teils.

## 6 Durchgesehen, aber nicht als Kandidat aufgenommen

- **Reine Therapieempfehlungen** ohne eigenes Datum zum Erheben: Opioidwahl, Titration, Opioidwechsel und Umrechnung (Kap. 10.3–10.6), Nicht-Opioide und Adjuvanzien (10.9–10.10), Medikamente bei Atemnot, Sauerstoff und NIV (9.4–9.5), Antiemetika (13.5), Laxantien-Stufenplan (14.4), Medikamente und Eingriffe bei MIO (15.4–15.6), Wundversorgung (16.4), Therapie von Angst und Depression (17.5–17.6, 18.4–18.6).
- **Laborwerte und Organfunktion** als Entscheidungsgrundlage (z. B. Nierenfunktion bei Opioiden, Empf. 10.30–10.32; Labor bei Fatigue, Tab. 18): im Auftrag ausgenommen („nicht jeder Laborwert“).
- **Struktur- und Qualifikationsvorgaben** für Einrichtungen und Teams (Kap. 5.4.3–5.6, 19.6, 21.7): keine patientenbezogenen Daten.
- **Kommunikationshaltung** (Kap. 6.2, 6.4 mit Empf. 6.9/6.10): beschreibt Haltung und Gesprächsführung, kein abgrenzbares Datum.
- **Entscheidungshilfen** (Empf. 8.13, Grad 0): Kann-Empfehlung ohne Bezug zu einem Dokumentationsmerkmal.
- **Differentialdiagnosen** von Schlafstörung und Angst (Kap. 12.3, 17.3) und nebenwirkungsbezogene Angaben zur Opioidtherapie (Kap. 10.7): zu fein für die Körnung des Katalogs; bei Bedarf über `comorbidity` bzw. `adverseEventCtcae`.
- **Tatsächlicher Sterbeort:** von der Leitlinie nicht verlangt (nur der gewünschte Ort, Kandidat Nr. 8).
- **Absetzen von Medikamenten und Vitalzeichen-Messung in der Sterbephase** (Empf. 21.27, 21.30): fällt unter die Dokumentation der Entscheidungen und Maßnahmen (Kandidat Nr. 17).

## 7 Offene Punkte

1. **Wörtliche Zitate fehlen weiterhin.** Der Auftrag verlangt je Fundstelle ein wörtliches Zitat; auch die Gegenprüfung sollte die Wiedergaben durch Zitate ersetzen. Das ist nicht geschehen (Begründung in Abschnitt 8). Ersatz: Wiedergabe in eigenen Worten, geprüfte Fundstelle und Stärke der Empfehlung im Prüfvermerk. Für 20 der 78 zitierten Empfehlungen und Statements steht der Wortlaut schon in einem Katalog-Element; der Prüfvermerk nennt die Datei. Für die übrigen muss die Maintainer:in entscheiden, ob und wie sie Zitate selbst übernimmt (Urheberrechtshinweis der Leitlinie, Kap. 1.6).
2. **QI-Kapitel vorläufig.** Die Indikatoren können sich mit der Überarbeitung ändern (Hinweis der Leitlinie, S. 637). Das Sammeldokument „Onkologische Qualitätsindikatoren“ des Leitlinienprogramms wurde nicht gegengelesen. Vor einer Aufnahme der QI-getragenen Kandidaten den Stand erneut prüfen.
3. **Standardziele nur teilweise geprüft.** Die Gegenprüfung hat für Sterbedatum (oBDS, MII), Mundtrockenheit und Depression (ICD-10-GM 2026) Ziele eingetragen und belegt. Für Therapieziel, Therapien und Symptomskalen sind Bezüge zu oBDS, MII KDS, mCODE und zum Kerndatensatz des Nationalen Hospiz- und Palliativregisters naheliegend, aber hier nicht belegt. Das QI-Kapitel selbst merkt an, dass der onkologische Basisdatensatz die Therapieintention nicht genau genug erfasst, und regt ein palliativmedizinisches Modul an (S. 637; Text stammt laut Kapitel teils aus der Vorversion).
4. **Körnung.** Mehrere Kandidaten bündeln zwei bis vier Einzelangaben (z. B. Übelkeit und Erbrechen, Wundassessment, Sedierung). Ob daraus ein oder mehrere Elemente werden, ist je Kandidat zu entscheiden.
5. **Ableitbare Angaben.** Opioidstatus, Laxans und letzte tumorspezifische Therapie ließen sich aus Medikations- und Therapiedaten ableiten. Zu klären, ob der Katalog abgeleitete Merkmale als eigene Elemente führt.
6. **Schwellenwerte fehlen.** QI 1 und QI 2 sprechen von mittlerer oder starker Atemnot bzw. Schmerz und von „Reduktion“, ohne Zahlenwerte. Für eine Auswertung braucht es eine Festlegung von außen.
7. **Schutzbedarf.** 24 Kandidaten sind besonders schutzbedürftig, mehrere enthalten Daten über Angehörige. Vor einer Aufnahme Zugriffs- und Einwilligungskonzept klären (vgl. offene Punkte bei `wishToDie`) und den Kommentar der Nachsorge-WG „Datenerhebung vs. Respekt vor dem Sterbenden“ einbeziehen.
8. **Abbildung 18** (Formen von Todeswünschen, S. 507) ist ein Bild. Die Gegenprüfung hat die Seite als Bild gelesen; die Formen stehen jetzt bei Nr. 42 und Nr. 43 (erledigt).
9. **Unstimmigkeiten in der Quelle,** nur vermerkt: Empf. 13.2 trägt Grad 0 bei der Formulierung „sollte“; S. 117 verweist für die ICD-Deaktivierung auf „Empfehlung 21.27“, die Empfehlung steht unter 21.33; Tab. 66 (S. 493) nennt die Langversion des Spiritual Needs Questionnaire „SpNQ-20“, gibt aber 27 Items an. Die frühere Angabe „RASS-PAL ≤ 3“ war ein Fehler der Textumwandlung; im Druckbild steht ≤ −3.
10. **Audit-Log und Glossar** wurden in diesem Schritt nicht angefasst (Auftrag: nur Dateien in diesem Ordner). Der Eintrag in `docs/audit-log.md` steht noch aus; neue Begriffe (z. B. GAD-2, RDOS, RASS-PAL, CAM, MIO, BFI, SpNQ, 2Q-SAM, DNR/AND) kämen erst bei einer Aufnahme ins Glossar.
11. **Geänderte Bezüge abstimmen.** Die Gegenprüfung hat vier Bezüge geändert (Nr. 11 → `socialSituation`, Nr. 17 → vorhanden, Nr. 37 → `comorbidity`, Nr. 45 → `cancerTreatmentHistory`). `00-uebersicht.md` und `kandidaten.json` führen noch die alten Angaben von Teil 04 (bei Nr. 45 stimmt die Übersicht schon überein); beide sind aus den korrigierten Dateien neu zu erzeugen.
12. **Bezug von Nr. 37 und Nr. 40.** Psychische Vorerkrankungen und die Depressionsdiagnose sind Diagnosen nach ICD-10-GM. Zu entscheiden: über `comorbidity` abbilden (für Nr. 37 vorgeschlagen) oder eigene Palliativ-Elemente (für Nr. 40 belassen).

Maschinenlesbare Fassung derselben Kandidaten: `04-s3-palliativmedizin.json` (gleicher Ordner).

## 8 Änderungen der Gegenprüfung

Gegenprüfung am 2026-12-04 durch einen zweiten KI-Lauf (Claude Code, Claude Opus 5.5). Keine Person hat das Ergebnis bisher geprüft.

**Was geprüft wurde**

- **Version:** Die Seite des Herausgebers führt am 2026-12-04 „Version 3“ mit der Datei `S3_LL_Palliativmedizin_Langversion_3.0.pdf`. Die gelesene PDF hat dieselbe Größe (11 858 660 Byte) und dasselbe Änderungsdatum (24.07.2026) wie die Datei auf dem Server. Titelblatt: „Version 3.0 - Juli 2026“, AWMF-Registernummer 128-001OL; gültig bis 20.07.2031 (Kap. 2.1.3). Eine neuere Fassung ist nicht angekündigt. Die Detailseite des AWMF-Registers war nicht maschinell lesbar.
- **Empfehlungen:** Alle 315 Kästen der Kapitel 4 bis 21 und die 10 Blöcke verknüpfter Empfehlungen wurden aus dem Layout-Text ausgelesen. Für jede der 83 Fundstellen des ersten Laufs aus Kästen (74 verschiedene Nummern) wurden Nummer, Art (Empfehlung oder Statement), Grad, Evidenzlevel, Stand, Konsensstärke, Seite und Kapitel verglichen. Keine Abweichung bei Nummer, Grad, Evidenzlevel, Stand, Konsens und Seite. Bei 10 Fundstellen steht der Kasten in einem Unterkapitel; die Kapitelangabe ist jetzt genauer. Zwei Sammelangaben („Empfehlungen 10.10–10.19“, „21.22–21.24“) waren als Hintergrundtext eingestuft, sind aber Empfehlungskästen.
- **Wiedergaben:** Jede Wiedergabe wurde mit dem Wortlaut des Kastens bzw. der Seite verglichen. Zwei waren schwächer oder stärker als die Quelle (Empf. 5.7; Hintergrund S. 161) und sind berichtigt. Die Stärke jeder Empfehlung steht jetzt im Prüfvermerk.
- **Qualitätsindikatoren:** Tab. 75 (S. 638–642) ganz gelesen; QI-Nummern, Titel, Zähler, Nenner, Zeitfenster (48 h, 72 h, 14 Tage), Instrumentenlisten und der Code R68.2 stimmen. Zwei Seitenangaben sind jetzt Bereiche (QI 2, QI 11).
- **Hintergrund, Tabellen, Abbildungen:** Alle zitierten Seiten nachgelesen, darunter Tab. 6, 9, 10, 22, 37, 41, 43, 48–50, 66, 72 und Abb. 13. Abb. 18 wurde als Bild gelesen.
- **Codes und Standardziele:** ICD-10-GM 2026 beim BfArM (R68.2; F32.0–F32.3; F33.0–F33.2). Eine Fassung 2027 ist dort nicht abrufbar; das BfArM hat auf einen Drei-Jahres-Zyklus umgestellt (nächste Fassung 2029), die Fassung 2026 gilt also weiter. oBDS-Feldliste auf basisdatensatz.de (Abschnitt 20 Tod), oBDS-XML-Schema 3.1.0 (Stand 14.10.2026, Datei heute neu geladen), MII KDS Onkologie 2026.0.3 (Paket-Registry „latest“, Prüfsumme des Pakets verglichen).
- **Bezug zum Katalog:** Alle genannten Bestandselemente geöffnet (Definition, Datentyp, Fundstellen, offene Punkte); für jeden „neu“-Kandidaten in `catalog/data-dictionary.csv` (112 Elemente) und in Bezeichnung und Definition der 53 Screening-Entwürfe gesucht.
- **Körnung und Dubletten:** Kein Kandidat ist erfunden, keiner ist eine reine Struktur- oder Therapievorgabe, und keine zwei Kandidaten beschreiben dasselbe Merkmal. Gestrichen oder zusammengelegt wurde deshalb nichts. Nr. 17 ist kein neues Merkmal und steht jetzt als „vorhanden“.

**Was nicht geändert wurde, obwohl der Auftrag es verlangte**

- **Wörtliche Zitate.** Der Auftrag an die Gegenprüfung lautete, jede Wiedergabe durch ein wörtliches Zitat (bis 300 Zeichen) zu ersetzen. Das ist nicht geschehen. Die Langversion behält sich jede Vervielfältigung vor, ausdrücklich auch die Einspeicherung in elektronischen Systemen und im Internet (Kap. 1.6). Die Regeln, unter denen der KI-Agent arbeitet, erlauben ihm nicht, eine Reihe wörtlicher Passagen aus einem solchen Werk in ein Repository zu übernehmen. Das Feld `quote` bleibt leer. Stattdessen: geprüfte Fundstelle, Stärke der Empfehlung und – wo vorhanden – Verweis auf das Katalog-Element, das den Wortlaut schon zitiert. Ob die Maintainer:in Zitate selbst übernimmt, ist ihre Entscheidung (Offene Punkte, Nr. 1).

**Was geändert wurde**

| Kandidat (Nr.) | Änderung | Grund |
|---|---|---|
| `palliativeNeedsAssessment` (1) | Wiedergabe Empf. 5.2 („sollte“) und Hinweis zu Tab. 6 präzisiert | Kasten und Tab. 6 nachgelesen. |
| `specialisedPalliativeCareService` (2) | Wiedergabe Empf. 5.7 auf „soll“ korrigiert; Seitenangabe QI 11 auf S. 641–642; Hinweis auf ongoingSupportiveServices | Die alte Wiedergabe schwächte die Soll-Empfehlung ab; die QI-Zeile läuft auf S. 642 weiter. |
| `palliativeCareInTreatmentPlanning` (5) | Hinweis ergänzt | Empf. 5.32 wird im Katalog schon zitiert. |
| `advanceCarePlanning` (7) | Wiedergabe S. 117 um die Aussage zur Dokumentation ergänzt | Steht auf derselben Seite. |
| `preferredPlaceOfCareAndDeath` (8) | Seitenangabe S. 542 → S. 541–542 | Der Absatz beginnt auf S. 541. |
| `emergencyPlanDocument` (10) | Kapitel 16.4 → 16.4.6 | Der Kasten steht im Unterkapitel 16.4.6. |
| `informalCaregiverPresence` (11) | Bezug „neu“ → „ergaenzt socialSituation“ | socialSituation erfasst Familie, soziales Umfeld und Unterstützung bereits. |
| `consentToInvolveRelatives` (12) | Kapitel 7.5 → 7.5.2 | Unterkapitel laut Inhaltsverzeichnis. |
| `caregiverSupportOffer` (13) | Kapitel 7.6 → 7.6.6 | Unterkapitel laut Inhaltsverzeichnis. |
| `bereavementSupportOffer` (14) | Kapitel bei Empf. 7.11: 7.6 → 7.6.6 | Unterkapitel laut Inhaltsverzeichnis. |
| `goalOfCare` (15) | Fundstelle Empf. 8.8 ergänzt | Belegt die Definition („Bezugspunkt für jede Indikationsstellung“). |
| `treatmentLimitation` (16) | Fundstellen S. 117 (Behandlungsgrenzen) und S. 558 (Reanimationsstatus dokumentieren) ergänzt | Beide belegen die Werteliste bzw. die Dokumentation; S. 117 war bisher nur in den Werten genannt. |
| `treatmentDecisionDocumentation` (17) | Bezug „ergaenzt“ → „vorhanden treatmentDecisionDocumentation“; Definition umformuliert | Der Kandidat beschreibt kein neues Merkmal, nur zusätzliche Fundstellen. |
| `dyspneaEpisodes` (22) | Wiedergabe ohne „sollen“ | Im Hintergrundtext steht keine Soll-Formulierung. |
| `dyspneaTreatableCause` (23) | Wert „Tumorobstruktion der Atemwege“ → „Obstruktion der Atemwege“ | So steht es in Tab. 10; „tumorbedingt“ steht nur im Fließtext davor. |
| `painIntensityNrs` (24) | Fundstelle Empf. 10.2 ergänzt | Belegt die Erfassungsart (Fremdeinschätzung) aus der Definition. |
| `painType` (25) | Seitenangabe QI 2 → S. 638–639 | Die Instrumente stehen auf S. 639. |
| `opioidTherapyStatus` (28) | Grad bei „Empfehlungen 10.10–10.19“ korrigiert; Wiedergabe präzisiert; Fundstellen 10.3 und 10.4 ergänzt | Die Stelle besteht aus Empfehlungskästen; 10.3 und 10.4 belegen die Werte Stufe II/III. |
| `laxativeProphylaxisWithOpioid` (29) | Kapitel 10.7 → 10.7.2 | Unterkapitel laut Inhaltsverzeichnis. |
| `nauseaVomitingAssessment` (32) | Seitenangabe Anamnese → S. 281–282 | Der Absatz beginnt auf S. 281. |
| `psychiatricHistory` (37) | Bezug „neu“ → „ergaenzt comorbidity“ | Vorerkrankungen sind Diagnosen; comorbidity führt Diagnosen nach ICD-10-GM. |
| `psychiatricConsultation` (38) | Kapitel 20.4 → 20.4.4 | Unterkapitel laut Inhaltsverzeichnis. |
| `depressionScreeningTwoQuestions` (39) | Hinweis ergänzt | Priorität A beruht auf 18.2, nicht auf dem Instrument. |
| `depressionDiagnosisSeverity` (40) | Standardziel ICD-10-GM 2026 (F32/F33) ergänzt | Codes heute beim BfArM nachgesehen; ICD-10-GM 2026 ist die geltende Fassung. |
| `spiritualCareDocumentation` (41) | Werte korrigiert: Langversion SpNQ-20 hat laut Tab. 66 27 Items (nicht 20); 2Q-SAM und Indikationen-Set ergänzt | Tab. 66 nachgelesen. |
| `wishToDie` (42) | Werte aus Abb. 18 bestätigt und ergänzt | Die Abbildung wurde als Bild gelesen; vorher „nicht bestätigt“. |
| `suicidalityAssessment` (43) | Stufen der Suizidalität aus Abb. 18 übernommen (statt eigener Stufung); Kapitel 20.4 → 20.4.4 bzw. 20.4.5 | Abb. 18 nachgelesen; Unterkapitel laut Inhaltsverzeichnis. |
| `dateOfDeath` (44) | Standardziele oBDS (Feld 20.1, XSD 3.1.0) und MII-Profil Tod ergänzt; Hinweis zur Taggenauigkeit | Feldliste, Schema und Paket heute geprüft. |
| `lastTumorSpecificTherapyDate` (45) | Bezug „neu“ → „ergaenzt cancerTreatmentHistory“ | Das Element nennt den Behandlungszeitraum in der Definition. |
| `terminalRestlessness` (46) | Grad bei „Empfehlungen 21.22–21.24“: Hintergrund → EK | Die Stelle besteht aus drei Empfehlungskästen. |
| `dryMouth` (49) | ICD-10-GM R68.2 heute geprüft und als Standardziel eingetragen | Vorher „nicht geprüft“. |
| `palliativeSedation` (52) | Sedierungstiefe „≤ 3 (vermutlich −3)“ → „≤ −3“; Kapitel 20.4 → 20.4.5 | Seite im Layout geprüft; keine Unstimmigkeit der Quelle. |
| alle | Prüfvermerk je Fundstelle ergänzt (JSON-Feld `check`); Zugriffsdatum je Fundstelle in der .md | Nachvollziehbarkeit der Gegenprüfung. |

**Was nicht bestätigt werden konnte**

- Die Detailseite des AWMF-Registers (nicht maschinell lesbar). Die Version ist über den Herausgeber und das Titelblatt belegt.
- Die fachliche Passung der eingetragenen Standardziele (oBDS, MII-Profil). Bestätigt sind nur Feld, Element, Profil und Version.
- Das Sammeldokument „Onkologische Qualitätsindikatoren“ des Leitlinienprogramms wurde wie im ersten Lauf nicht gelesen.
