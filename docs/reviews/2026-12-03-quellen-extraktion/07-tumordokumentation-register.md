# Quellen-Extraktion 07: Tumordokumentation, Krebsregister und Zertifizierung – Datenelement-Kandidaten aus oBDS, Meldeanlässen, DKG-Lungenkrebszentren, nNGM, MII KDS Onkologie und ZfKD

> **Momentaufnahme 2026-12-03 (datiert, unveränderlich).** Bearbeitet am 2026-12-04; die Quellen wurden an diesem Tag abgerufen oder ein zweites Mal abgerufen und als unverändert bestätigt.
>
> **Auftrag der Maintainer:in (2026-12-03):** „Extrahiere aus folgenden Dokumenten die für die Lungenkrebsversorgung relevanten Datenelemente und überführe sie in den Katalog – recherchiere ggf. nach aktuellen Leitlinien und Informationsquellen, die zur Lungenkrebsversorgung hinzugezogen werden: S3-Leitlinie Lungenkrebs; S3-Leitlinie Palliativversorgung; Onkopedia kleinzelliges / nicht-kleinzelliges Lungenkarzinom; Lungenkrebsfrüherkennungsverordnung (und ähnliche Quellen); Krebsregister oder Krebsnetzwerke (Tumordokumentation); ggf. europäische oder internationale Quellen.“ Dieser Schritt findet und dokumentiert nur Kandidaten. Teilauftrag dieses Dokuments: Krebsregistrierung und Tumordokumentation in Deutschland und ihre Netzwerke – oBDS (Feldliste und XML-Schema, Pflicht- und optionale Felder, organspezifisches Modul Lunge), Meldeanlässe nach § 65c SGB V, Zertifizierung der Lungenkrebszentren der DKG (Erhebungsbogen, Datenblatt mit Kennzahlen), nNGM, MII-Kerndatensatz Onkologie 2026.0.3 (Profile ohne Gegenstück im Katalog), ZfKD/GEKID-Berichterstattung. Abgleich gegen den Katalog und gegen `kandidaten.json` (Teile 01–06).
>
> **Quellen und aktuelle Fassung (Stand 2026-12-04):**
> - **oBDS:** Geltend ist der Basisdatensatz 2021 (Bundesanzeiger BAnz AT 12.07.2021 B4) mit dem XML-Schema **3.1.0 vom 14.10.2026**; laut basisdatensatz.de planen die Landesregister, 3.1.0 ab 01.04.2027 anzunehmen (3.0.5 ab 01.03.2026). Eine **Neufassung „oBDS 2026“** ist laut Seite „Aktuelles“ am 02.11.2026 beim BMG eingereicht und noch nicht im Bundesanzeiger. Druck- und Änderungsansicht auf basisdatensatz.de enthalten Felder, die im Schema 3.1.0 fehlen (PD-L1, HGVS, Exon, Art des Eingriffs u. a.); die Änderungsansicht markiert sie als „(Neu)“. Beide Ansichten tragen im Kopf noch „Neufassung 2021“. **Ein Modul Lunge gibt es nicht** (siehe Kurzfassung). Der Katalog zitiert oBDS 3.1.0 – keine Abweichung.
> - **Meldeanlässe:** § 65c SGB V (geltende Fassung laut gesetze-im-internet.de) nennt keine Meldeanlässe; sie stehen im Landesrecht. Zitiert: Sächsisches Krebsregistergesetz vom 13.06.2024 (Fassung gültig ab 29.06.2024). Bundesweit: Krebsregister-Meldevergütung-Vereinbarung vom 09.01.2024 (in Kraft seit 01.02.2024; frühestens zum 31.12.2027 kündbar).
> - **DKG Lungenkrebszentren:** gültig für das Auditjahr 2026: Erhebungsbogen Version J2 (Stand 11.12.2025), Datenblatt J2.1 (Datei vom 01.09.2025), FAQ (27.11.2025). Für das Auditjahr 2027 liegen nur Vorschau-PDFs vor: Erhebungsbogen K1 (17.09.2026), Datenblatt K1.1 (16.09.2026), FAQ (16.10.2026). Pathologie-Templates vom 15.04.2024 (beruhen auf der S3-Leitlinie 3.0; die Templates der Version 5.1 hat Teil 01 ausgewertet).
> - **MII KDS Modul Onkologie:** 2026.0.3 (in der Paket-Registry „latest“; daneben 2027.0.0-ballot.1). **ZfKD:** Lieferschema „Bundesweiter klinischer Krebsregisterdatensatz“ oBDS_v3.0.4_RKI vom 26.05.2026 (Zenodo); Bundeskrebsregisterdatengesetz zuletzt geändert am 22.03.2024. Berichterstattung: „Krebs in Deutschland für 2021–2023“, erschienen 12/2025 (RKI-Meldung vom 16.12.2025; Ausgabennummer nicht bestätigt; herausgegeben von ZfKD und Deutschem Krebsregister e.V.; die GEKID wird dort nicht mehr genannt). **Plattform § 65c:** Rechenregeln Lungenkarzinom, Seitenstand 02.06.2025, bezogen auf die S3-Leitlinie 4.0. **nNGM:** Webseite der Datenbank-Plattform, zuletzt geändert 19.10.2026; eine Feldliste ist nicht veröffentlicht.
>
> **Lesart:** Quelltexte wurden von den Seiten der Herausgeber geladen, in Text umgewandelt und gelesen; sie liegen nicht im Repo. Jedes Zitat wurde maschinell gegen die Textfassung der Quelle geprüft (Zeilenumbrüche aufgelöst). Feldnummern stammen aus den Feldseiten des Basisdatensatzes 2021 auf basisdatensatz.de, Pflicht oder optional aus dem XML-Schema 3.1.0. Die 16 neuen Kandidaten wurden mit `scripts/check-duplicates.py` gegen den Bestand geprüft (alle EIGENSTÄNDIG) und per Wortvergleich gegen die 267 Kandidaten der Teile 01–06; verwandte Kandidaten stehen in den Hinweisen.
>
> **KI-Unterstützung:** Claude Code (Fable 5.2 für die Teile 01–06, Opus 5.5 ab 2026-12-04) mit KI-Sub-Agenten. Keine Person hat die Inhalte bisher geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Status:** Kandidaten, nicht fachlich geprüft, keine Aufnahme ohne Freigabe je Element (AGENTS.md Regel 1). Im Repo wurden nur dieses Dokument und die gleichnamige JSON-Datei angelegt.

## Kurzfassung

- **Modul Lunge:** Der oBDS hat kein organspezifisches Modul für Lungenkrebs. basisdatensatz.de begründet das so: „Alle Qualitätsindikatoren der Leitlinie sind bereits vollständig durch den Basisdatensatz abbildbar.“ Die Rechenregeln der Plattform § 65c (Stand 02.06.2025) sagen dagegen: Drei QI der S3-Leitlinie 4.0 (PET/CT-Staging, multimodale Therapie IIIA3, Erhaltungstherapie) sind aus dem oBDS nicht berechenbar, zwei nur teilweise (fehlende Robinson-Klassifikation), bei vier ist die Auswertbarkeit der molekularen Marker ungeklärt.
- **Ergebnis:** 46 Kandidaten mit 95 geprüften Zitaten (eines in der Gegenprüfung ergänzt). 16 sind neu aus diesem Teil, 27 sind Kandidaten der Teile 01–06 mit neuer Fundstelle (Kennzahl, Pflichtfeld, Gesetz), 3 sind Bestandselemente mit neuer Fundstelle.
- **Bezug zum Katalog:** neu 30, ergänzt 12, vorhanden 4. Von den 16 Kandidaten dieses Teils: neu 13, ergänzt 3.
- **Priorität:** A 35, B 9, C 2. Bei den Kandidaten dieses Teils: A 11, B 3, C 2. Vier Kandidaten der Teile 01–06 steigen von B auf A: `clinicalTrialParticipation`, `postoperativeComplication`, `systemicTherapyEndReason`, `diagnosisConfirmationMethod`.
- **Neu mit Priorität A:** Meldung an das Krebsregister mit Meldeanlass, Information und Widerspruch der Patient:in, Zentrums-/Primärfall, Lebensstatus mit Datum (Follow-up), Todesursache und tumorbedingter Tod, Ausmaß der Oligometastasierung, onkologisches Basisscreening (ab 2027), Entlassungsgespräch, Abweichung von der Tumorkonferenz-Empfehlung, Einstufung „nicht heilbar“, Beratung durch den Sozialdienst.
- **oBDS-Felder:** Von 128 Feldern der Feldliste 2021 sind 22 für den Katalog nicht relevant (Melder, Einsender, Versicherung, Sentinel, S-Kategorie, Anmerkung, Operateur). Alle übrigen haben ein Bestandselement oder einen Kandidaten; nur der Boost (Feld 14.12) ist bei keinem Kandidaten als Wert vorgesehen. Tabelle in Anhang A.
- **DKG-Kennzahlen:** 36 Kennzahlen im Datenblatt 2026 (1a bis 32). Alle patientenbezogenen sind mit Bestandselementen und Kandidaten berechenbar; Kennzahl 4 (Zeit bis Therapiebeginn) und 14 (30-Tage-Letalität) sind abgeleitet. 6 Kennzahlen zählen Leistungen je Einrichtung (8a, 8b, 9, 11b, 18, 20) und sind keine Kandidaten. Die Vorschau 2027 bringt 1c, 24b, Änderungen an 19, 22, 23, 25, 28 und den Wechsel von TNM 8 auf TNM 9.
- **Meldeanlässe:** Diagnose, Befund, Beginn und Abschluss der Therapie, Verlaufsänderung, Tod; in Sachsen zusätzlich die kalenderjährliche Nachsorge, Meldefrist vier Wochen.
- **MII 2026.0.3:** Kein lungenrelevantes Profil bleibt ohne Gegenstück, wenn die Kandidaten der Teile 01–07 aufgenommen werden. Ohne Gegenstück im heutigen Bestand sind u. a. die TNM-Einzelprofile außer T, Grading, Residualstatus, Lymphknoten, Tumorgröße, Studienteilnahme, Tod, Weitere Klassifikationen, Therapieempfehlung und die Extension „Art des Eingriffs“.
- **nNGM:** Keine veröffentlichte Feldliste. Laut Webseite werden epidemiologische, klinische und molekularpathologische Daten und Off-Label-Therapien zentral erfasst; daraus folgt nur ein Kandidat mit Priorität C.
- **ZfKD/GEKID:** Das Lieferschema an das ZfKD führt einen Vitalstatus mit Datum und die Todesursachen; sonst bringt es keine Angaben über den oBDS hinaus.
- **Größte Lücken im Katalog:** Prozessdaten der Krebsregistrierung, Follow-up-Status und Zertifizierungsdaten. Fachliche Lücken des oBDS für Lungenkrebs: Staging-Bildgebung, Robinson-Untergruppe, PD-L1 (bis zur Neufassung), perioperative und Konsolidierungstherapie, Zugangsweg der Operation, Zahl der Metastasen.

## Lesehilfe

- **Priorität** (für Register- und Zertifizierungsquellen angepasst): A = Pflichtangabe im XML-Schema 3.1.0, gesetzlicher Meldeanlass oder Meldeinhalt, Zähler oder Nenner einer DKG-Kennzahl, ausdrückliche Dokumentationspflicht im Erhebungsbogen („ist zu dokumentieren“, „muss“, „ist anzugeben“). B = optionales oBDS-Feld, Anforderung des Erhebungsbogens ohne Dokumentationspflicht oder mit „sollte“, optionale Kennzahlangabe. C = nur erwähnt, Netzwerk ohne veröffentlichten Datensatz, Feld nur in der noch nicht geltenden oBDS-Neufassung. Bei Kandidaten der Teile 01–06 gilt die Priorität aus den Fundstellen dieses Teils.
- **Bezug zum Katalog** wie in Teil 01 und 00: „neu“, „ergaenzt <Element>“, „vorhanden <Element>“, jeweils gegen den Bestand und die 53 Screening-Entwürfe. Kandidaten der Teile 01–06 tragen denselben Namen und denselben Bezug wie in `kandidaten.json`; das Feld `notes` beginnt dann mit „vorhanden <Name> (Teil NN)“. Die Zusammenführung kann die Fundstellen dieses Teils übernehmen.
- **Grad:** Die Quellen dieses Teils haben keine Empfehlungsgrade. Die Spalte nennt die Art der Fundstelle: Pflichtangabe oder optional (XML-Schema), Gesetz, Vereinbarung, Kennzahl, Anforderung des Erhebungsbogens, Definition des Erhebungsbogens (keine Dokumentationspflicht), Profil, Rechenregel oder Neufassung. Evidenzlevel: immer n/a.
- **Feldnummern** nach den Feldseiten des Basisdatensatzes 2021. Die Druckansicht der Neufassung nummeriert teilweise anders (z. B. Gruppe 6 ohne Grading); sie ist nur dort zitiert, wo ausdrücklich „Neufassung“ steht.
- **Zitate** sind wörtlich; Auslassungen mit …, Aufzählungszeichen der Vorlage sind weggelassen, hochgestellte Satznummern in Gesetzestexten ebenso. In Zitaten aus Tabellen trennt „ | “ zwei Zellen (meist Zähler | Nenner einer Kennzahl). Wo die Vorlage Leerzeichen oder Wörter vermissen lässt, steht das im Hinweis. DKG-Dokumente sind urheberrechtlich geschützt; zitiert sind nur kurze Stellen.
- **Sensibel** wie in Teil 01: genetische Tumordaten, Angaben über Dritte, Sucht, Sozialversicherungsverfahren.
- **Namen, Datentypen und Wertelisten** sind Vorschläge. Wo die Quelle keine Werte nennt, steht das dabei.

## Übersicht aller Kandidaten

| Nr | Name | Bezeichnung | Abschnitt | Priorität | Bezug zum Katalog | Fundstelle | Grad |
|--:|---|---|---|:-:|---|---|---|
| 1 | `cancerRegistryNotification` | Meldung an das klinische Krebsregister (Meldeanlass, Meldedatum) | register-uebergreifend | A | neu | SächsKRegG, § 2 Abs. 3 Satz 1 Nr. 1–3 | Gesetz (Landesrecht) |
| 2 | `cancerRegistryPatientInformation` | Information der Patient:in über die Krebsregistermeldung und Widerspruch | register-uebergreifend | A | neu | oBDS 2021, Feld 1.1 Meldebegründung | Pflichtangabe (XML-Schema 3.1.0: 1..1) |
| 3 | `centreCaseStatus` | Zentrumsfall / Primärfall eines zertifizierten Lungenkrebszentrums | register-uebergreifend | A | neu | oBDS 2021, Feld 2.1 Zertifizierung | optional (XML-Schema 3.1.0: 0..1) |
| 4 | `vitalStatus` | Lebensstatus mit Datum der letzten Information (Follow-up-Status) | register-uebergreifend | A | neu | DKG-EB Lunge 2026, Kap. 10.6.1 Follow-up Status | Anforderung („muss“ / „ist zu dokumentieren“) |
| 5 | `causeOfDeath` | Todesursache und tumorbedingter Tod | register-uebergreifend | A | neu | oBDS 2021, Feld 20.2 Tod tumorbedingt | Pflichtangabe (XML-Schema 3.1.0: 1..1) |
| 6 | `oligometastaticBurden` | Ausmaß der Oligometastasierung (Zahl, Lokalisation, größter Durchmesser) | diagnostik-staging | A | neu | DKG-EB Lunge 2026, Kap. 1.2.5 Oligometastasierung bei NSCLC | Anforderung („muss“ / „ist zu dokumentieren“) |
| 7 | `oncologicalBaselineScreening` | Onkologisches Basisscreening (vier Kerndimensionen) | supportiv | A | neu | DKG-EB Lunge 2027 (Vorschau), Kap. 1.2.13 Onkologisches Basisscreening | Anforderung („muss“ / „ist zu dokumentieren“) |
| 8 | `dischargeConversation` | Entlassungsgespräch (Kurzdokumentation) | register-uebergreifend | A | neu | DKG-EB Lunge 2026, Kap. 1.6.4 Entlassungsgespräch; Kap. 2.1.8 | Anforderung (Kurzdokumentation / Checkliste); EB 2.1.8 „ist zu dokumentieren“ |
| 9 | `diagnosisCommunication` | Mitteilung der Diagnose (Datum, persönlich) | diagnostik-staging | B | neu | DKG-EB Lunge 2026, Kap. 2.1.6 Diagnosemitteilung Dignität | Anforderung (ohne Dokumentationspflicht) |
| 10 | `tumorBoardRecommendationDisclosure` | Aufklärung über die Empfehlung der Tumorkonferenz | tumorboard-therapieentscheidung | B | ergaenzt `tumorBoardDecision` | DKG-EB Lunge 2026, Kap. 1.6.5 Ergebnis Tumorkonferenz | Anforderung (ohne Dokumentationspflicht) |
| 11 | `pathologyReportDate` | Datum des ersten Pathologiebefunds (Primärdiagnostik) | pathologie-molekular | B | neu | DKG-EB Lunge 2026, Kap. 2.1.5 | Anforderung (ohne Dokumentationspflicht) |
| 12 | `tumorBoardRecommendationDeviation` | Abweichung von der Empfehlung der Tumorkonferenz (Grund, geänderte Therapie) | tumorboard-therapieentscheidung | A | ergaenzt `tumorBoardDecision` | DKG-EB Lunge 2026, Kap. 1.2.8 Therapiedurchführung/-empfehlung | Anforderung („muss“ / „ist zu dokumentieren“) |
| 13 | `incurableDiseaseStatus` | Einstufung als nicht heilbare Krebserkrankung | palliativ | A | neu | DKG-EB Lunge 2026, Kap. 9.1 Palliativversorgung | Anforderung („muss“ / „ist zu dokumentieren“) |
| 14 | `socialServiceCounselling` | Beratung durch den Sozialdienst (stationär oder ambulant) | supportiv | A | ergaenzt `rehabilitationAndSocialCounselling` | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahl 6 | Kennzahl (Zähler/Nenner) |
| 15 | `genomicNetworkEnrolment` | Teilnahme am nationalen Netzwerk Genomische Medizin Lungenkrebs (nNGM) | register-uebergreifend | C | neu | nNGM, Seite „nNGM Datenbank Plattform (NDP)“ | keine (Webseite) |
| 16 | `surgeryUrgency` | Art des Eingriffs (elektiv oder Notfall) | operation | C | neu | oBDS-Neufassung (nicht in Kraft), Feld 13.6 Art des Eingriffs (neu) | noch nicht in Kraft (Neufassung) |
| 17 | `tumorBoardPresentation` | Vorstellung in der Tumorkonferenz (Datum, Art) | tumorboard-therapieentscheidung | A | ergaenzt `tumorBoardDecision`; auch Kandidat in den Teilen 01, 02, 03, 05 | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahl 2a | Kennzahl (Zähler/Nenner) |
| 18 | `psychosocialDistressScreening` | Screening auf psychosoziale Belastung (Instrument, Datum, Ergebnis) | supportiv | A | ergaenzt `distressThermometerScore`; auch Kandidat in Teil 03 | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahl 5 | Kennzahl (Zähler/Nenner) |
| 19 | `clinicalTrialParticipation` | Studienteilnahme (Einschluss in eine Studie mit Ethikvotum) | register-uebergreifend | A | neu; auch Kandidat in den Teilen 02, 03, 05 | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahl 7 | Kennzahl (Zähler/Nenner) |
| 20 | `stagingPetCt` | Ganzkörper-FDG-PET/CT zum Staging | diagnostik-staging | A | neu; auch Kandidat in den Teilen 01, 02, 05 | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahl 10 | Kennzahl (Zähler/Nenner) |
| 21 | `lungResectionProcedure` | Lungenresektion (Art, OPS-Kode, Datum, Zugang) | operation | A | ergaenzt `cancerTreatmentHistory`; auch Kandidat in den Teilen 01, 02, 05 | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahl 11a | Kennzahl (Zähler/Nenner) |
| 22 | `postoperativeComplication` | Postoperative Komplikation (30 Tage) und perioperative Sterblichkeit | operation | A | ergaenzt `postTherapyComplication`; auch Kandidat in Teil 02 | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahl 15 | Kennzahl (Zähler/Nenner) |
| 23 | `residualTumorClassification` | Residualtumor-Klassifikation (R) | pathologie-molekular | A | neu; auch Kandidat in den Teilen 01, 02, 05 | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahlen 16 und 17 | Kennzahl (Zähler/Nenner) |
| 24 | `radiotherapyTechnique` | Bestrahlungstechnik (u. a. stereotaktisch) | strahlentherapie | A | neu; auch Kandidat in den Teilen 02, 03, 05 | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahl 19 | Kennzahl (Zähler/Nenner) |
| 25 | `chemoradiotherapySequence` | Abfolge von Strahlen- und Chemotherapie (simultan / sequenziell) | strahlentherapie | A | neu; auch Kandidat in den Teilen 01, 02, 03, 05 | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahl 22 | Kennzahl (Zähler/Nenner) |
| 26 | `systemicTherapySetting` | Stellung der Systemtherapie im Behandlungskonzept | systemtherapie | A | neu; auch Kandidat in den Teilen 01, 02, 05 | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahl 21 | Kennzahl (Zähler/Nenner) |
| 27 | `systemicTherapyEndReason` | Grund für das Ende der Therapie (einschließlich Therapieabbruch) | systemtherapie | A | neu; auch Kandidat in den Teilen 02, 05 | DKG-EB Lunge 2026, Kap. 1.2.1.b Therapieabbrüche | Anforderung („muss“ / „ist zu dokumentieren“) |
| 28 | `molecularPathologyTesting` | Molekularpathologische Untersuchung (Durchführung und Umfang) | pathologie-molekular | A | neu; auch Kandidat in den Teilen 01, 05 | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahl 24 | Kennzahl (Zähler/Nenner) |
| 29 | `driverAlterationFinding` | Ergebnis der Testung auf therapierelevante molekulare Veränderungen | pathologie-molekular | A | neu; auch Kandidat in den Teilen 01, 02, 05 | DKG-Datenblatt Lunge 2027 (Vorschau), Kennzahlenbogen Lunge, Kennzahl 23 (2027) | Kennzahl (Zähler/Nenner) |
| 30 | `pdl1TumorProportionScore` | PD-L1-Expression: Tumour Proportion Score (TPS) | pathologie-molekular | A | neu; auch Kandidat in den Teilen 01, 02, 05 | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahl 32 | Kennzahl (Zähler/Nenner) |
| 31 | `operabilityAssessment` | Operabilität (technisch, funktionell, onkologisch) | tumorboard-therapieentscheidung | B | ergaenzt `tumorBoardDecision`; auch Kandidat in den Teilen 01, 02, 05 | DKG-Datenblatt Lunge 2027 (Vorschau), Kennzahlenbogen Lunge, Kennzahl 22 (2027) | Kennzahl, Angabe optional |
| 32 | `stageIIIAN2Subgroup` | Untergruppe des Stadiums IIIA(N2) nach Robinson | diagnostik-staging | A | neu; auch Kandidat in den Teilen 01, 02, 05 | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahl 22 | Kennzahl (Zähler/Nenner) |
| 33 | `ecogPerformanceStatus` | ECOG Performance Status (bei Erstdiagnose) | register-uebergreifend | A | ergaenzt `ecogPerformanceStatus`; auch Kandidat in den Teilen 01, 03 | oBDS 2021, Feld 12.1 Allgemeiner Leistungszustand | Pflichtangabe (XML-Schema 3.1.0: 1..1) |
| 34 | `palliativeNeedsAssessment` | Erfassung von Symptomen und Belastungen (MIDOS/IPOS) | palliativ | A | ergaenzt `symptomAssessmentInstrument`; auch Kandidat in Teil 04 | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahl 30 | Kennzahl (Zähler/Nenner) |
| 35 | `palliativeCareOfferDate` | Datum des Angebots der Palliativberatung | palliativ | B | ergaenzt `earlyPalliativeReferral`; auch Kandidat in den Teilen 02, 05 | DKG-EB Lunge 2026, Kap. 9.1 Palliativversorgung | Anforderung („sollte“ / „soll“) |
| 36 | `molecularTumorBoardPresentation` | Vorstellung im molekularen Tumorboard (Zentrum für Personalisierte Medizin) | tumorboard-therapieentscheidung | B | neu; auch Kandidat in den Teilen 02, 05 | DKG-EB Lunge 2026, Kap. 1.2.12 | Anforderung („sollte“ / „soll“) |
| 37 | `diagnosisConfirmationMethod` | Art der Diagnosesicherung | diagnostik-staging | A | neu; auch Kandidat in den Teilen 01, 02 | oBDS 2021, Feld 5.7 Primärtumor Diagnosesicherung | Pflichtangabe (XML-Schema 3.1.0: 1..1) |
| 38 | `dateOfDeath` | Sterbedatum | register-uebergreifend | A | neu; auch Kandidat in Teil 04 | oBDS 2021, Feld 20.1 Sterbedatum | Pflichtangabe (XML-Schema 3.1.0: 1..1) |
| 39 | `offLabelUse` | Einsatz außerhalb der Zulassung | systemtherapie | B | neu; auch Kandidat in den Teilen 02, 05 | nNGM, Seite „nNGM Datenbank Plattform (NDP)“ | keine (Webseite) |
| 40 | `malnutritionScreening` | Screening auf Mangelernährung (Nutritional Risk Screening) | supportiv | B | neu; auch Kandidat in Teil 05 | DKG-EB Lunge 2026, Kap. 1.9.3 Supportive Therapie und Symptomlinderung | Anforderung („sollte“ / „soll“) |
| 41 | `sclcDiseaseExtent` | SCLC-Ausbreitung nach VALG (Very Limited / Limited / Extensive Disease) | diagnostik-staging | B | neu; auch Kandidat in den Teilen 03, 05 | oBDS 2021, Feld 9.2 Hämatoonkologische und sonstige Klassifikationen Name | optional (XML-Schema 3.1.0: 0..1) |
| 42 | `recurrenceOrSecondPrimary` | Rezidiv oder Zweittumor | nachsorge | A | vorhanden `recurrenceOrSecondPrimary` | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahl 1b | Kennzahl (Zähler/Nenner) |
| 43 | `adverseEventCtcaeGrade` | CTCAE-Grad einer Nebenwirkung | systemtherapie | A | vorhanden `adverseEventCtcaeGrade` | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahl 29 | Kennzahl (Zähler/Nenner) |
| 44 | `prophylacticCranialIrradiationStatus` | Prophylaktische Schädelbestrahlung (PCI) — Status | strahlentherapie | A | vorhanden `prophylacticCranialIrradiationStatus`; auch Kandidat in den Teilen 01, 03 | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahl 27 | Kennzahl (Zähler/Nenner) |
| 45 | `systemicTherapyRegimen` | Systemtherapie-Regime | systemtherapie | A | ergaenzt `systemicTherapyRegimen`; auch Kandidat in den Teilen 01, 02, 03 | DKG-Datenblatt Lunge 2026, Kennzahlenbogen Lunge, Kennzahl 28 | Kennzahl (Zähler/Nenner) |
| 46 | `recistResponse` | Therapieansprechen (Evaluation alle 3 Monate) | systemtherapie | A | vorhanden `recistResponse` | DKG-EB Lunge 2026, Kap. 6.2.10.a | Anforderung („muss“ / „ist zu dokumentieren“) |

Nr. 1–16: neu aus diesem Teil. Nr. 17–46: Kandidaten der Teile 01–06 bzw. Bestandselemente mit neuen Fundstellen.

## Kandidaten im Einzelnen

### 1 `cancerRegistryNotification` — Meldung an das klinische Krebsregister (Meldeanlass, Meldedatum)

- **Definition:** Angabe, zu welchem Meldeanlass eine Meldung an das klinische Krebsregister abgegeben wurde, mit Datum des Anlasses und Meldedatum. Meldeanlässe sind Diagnose, Befund, Beginn und Abschluss einer Therapie, Änderungen im Verlauf, die jährliche Nachsorge und der Tod.
- **Abschnitt:** register-uebergreifend · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code + dateTime (je Meldung)
- **Werte / Einheit:** Meldeanlass laut SächsKRegG § 2 Abs. 3: Diagnose | histologische, zytologische oder labortechnische Diagnosesicherung | Beginn bzw. Abschluss der systemischen Therapie | Abschluss der Operation bzw. Strahlentherapie | therapierelevante Verlaufsänderung | Ergebnis der kalenderjährlichen Nachsorgeuntersuchung | Tod. Im XML-Schema 3.1.0: Strahlen- und Systemtherapie behandlungsbeginn | behandlungsende; Verlauf statusaenderung | statusmeldung; Tumorkonferenz diagnose | behandlungsbeginn | behandlungsende | statusaenderung. Meldedatum taggenau. Frist laut SächsKRegG: vier Wochen.
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** oBDS XML-Schema 3.1.0 (14.10.2026): oBDS/Meldedatum (1..1); Meldeanlass (1..1) in ST, SYST, Verlauf und Tumorkonferenz mit den oben genannten Werten; Diagnose-, Pathologie-, OP- und Tod-Meldungen ohne eigenes Element Meldeanlass; oBDS-Feldliste 2021: Feld 1.2 Meldedatum
- **Fundstellen:**
  - Sächsisches Krebsregistergesetz (SächsKRegG), vom 13.06.2024, Fassung gültig ab 29.06.2024 (revosax, keine spätere Fassung): § 2 Abs. 3 Satz 1 Nr. 1–3, § 2 Absatz 3. Grad: Gesetz (Landesrecht); Evidenzlevel: n/a. „Meldeanlässe sind 1. die Stellung der Diagnose eines Tumors nach hinreichender klinischer Sicherung, 2. die histologische, zytologische oder labortechnische Diagnosesicherung, 3. der Beginn und der Abschluss einer systemischen Therapie, …“ — <https://www.revosax.sachsen.de/vorschrift/20859-Saechsisches-Krebsregistergesetz>, Abruf 2026-12-04
  - Sächsisches Krebsregistergesetz (SächsKRegG), vom 13.06.2024, Fassung gültig ab 29.06.2024 (revosax, keine spätere Fassung): § 2 Abs. 3 Satz 1 Nr. 4–7, § 2 Absatz 3. Grad: Gesetz (Landesrecht); Evidenzlevel: n/a. „4. der Abschluss einer operativen Therapie oder einer Strahlentherapie, 5. therapierelevante Änderungen des Krankheitsverlaufes, … 6. das Ergebnis der kalenderjährlichen Nachsorgeuntersuchung, wenn diese nach den Erkenntnissen der medizinischen Wissenschaft geboten war, und 7. der Tod …“ — <https://www.revosax.sachsen.de/vorschrift/20859-Saechsisches-Krebsregistergesetz>, Abruf 2026-12-04
  - Sächsisches Krebsregistergesetz (SächsKRegG), vom 13.06.2024, Fassung gültig ab 29.06.2024 (revosax, keine spätere Fassung): § 7 Abs. 1, § 7 Absatz 1. Grad: Gesetz (Landesrecht); Evidenzlevel: n/a. „Die Leistungserbringer sind verpflichtet, ab Vorliegen eines Meldeanlasses die Identitätsdaten sowie die medizinischen und die meldungsbezogenen Daten gemäß § 2 Absatz 4 bis 6 innerhalb von vier Wochen vollständig an das Krebsregister zu melden.“ — <https://www.revosax.sachsen.de/vorschrift/20859-Saechsisches-Krebsregistergesetz>, Abruf 2026-12-04
  - Krebsregister-Meldevergütung-Vereinbarung nach § 65c Abs. 6 SGB V (GKV-SV, DKG, KBV, KZBV), vom 09.01.2024, in Kraft seit 01.02.2024: § 2 Abs. 1 Satz 3 Buchst. a, S. 3. Grad: Vereinbarung der Selbstverwaltung; Evidenzlevel: n/a. „Bei der Meldung zur Diagnosestellung eines Tumors nach hinreichender Sicherung neben dem Namen, Geschlecht und Geburtsdatum sowie Versichertennummer und Krankenkasse des Versicherten: Angaben zur meldenden Institution, zur Tumordiagnose (ICD-10), zum Diagnosedatum …“ — <https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung/qualitaetssicherung/klinische-krebsregister/2024-01-09-krebsregister-meldeverguetung-vb.pdf>, Abruf 2026-12-04
  - oBDS – Einheitlicher onkologischer Basisdatensatz (ADT/GEKID), Feldliste, Basisdatensatz 2021 (BAnz AT 12.07.2021 B4), Feldseiten auf basisdatensatz.de: Feld 1.2 Meldedatum, Feldseite feld/142. Grad: Pflichtangabe (XML-Schema 3.1.0: 1..1); Evidenzlevel: n/a. „Datum der Meldung.“ — <https://www.basisdatensatz.de/basisdatensatz>, Abruf 2026-12-04
- **Hinweise:** Der Katalog hat kein Element zur Krebsregistermeldung. § 65c SGB V nennt keine Meldeanlässe; sie stehen im Landesrecht. Zitiert ist Sachsen (Standort des Projekts); andere Länder können abweichen. Die Meldevergütung unterscheidet vier Meldungsarten: Diagnose, Verlauf, Therapie- oder Abschlussdaten, Befund. Der sächsische Anlass „kalenderjährliche Nachsorgeuntersuchung“ entspricht vermutlich der Verlaufsmeldung mit Meldeanlass statusmeldung (nicht bestätigt). Zu entscheiden: Gehört eine Prozessangabe wie die Registermeldung in den Katalog?

### 2 `cancerRegistryPatientInformation` — Information der Patient:in über die Krebsregistermeldung und Widerspruch

- **Definition:** Angabe, ob die Patient:in über die Meldung an das Krebsregister informiert wurde und ob sie der Speicherung ihrer Identitätsdaten widersprochen hat. Ein Widerspruch ist mit jeder Meldung an das Register zu übermitteln.
- **Abschnitt:** register-uebergreifend · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** oBDS Feld 1.1: I = informiert, kein Widerspruch | A = Unterrichtung entfallen wegen möglicher gesundheitlicher Nachteile | D = Meldung ohne unmittelbaren Patientenkontakt | W = Widerspruch gegen die personenbezogene Speicherung | E = Einwilligung für nicht meldepflichtige Meldeanlässe (nur Niedersachsen) | V = verstorben
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** oBDS XML-Schema 3.1.0: Meldung/Meldebegruendung (1..1) {I, A, D, W, E, V}; oBDS-Feldliste 2021: Feld 1.1 Meldebegründung
- **Fundstellen:**
  - oBDS – Einheitlicher onkologischer Basisdatensatz (ADT/GEKID), Feldliste, Basisdatensatz 2021 (BAnz AT 12.07.2021 B4), Feldseiten auf basisdatensatz.de: Feld 1.1 Meldebegründung, Feldseite feld/120. Grad: Pflichtangabe (XML-Schema 3.1.0: 1..1); Evidenzlevel: n/a. „Widerspruch/Einwilligung des Patienten … W = Patient hat der personenbezogenen Speicherung widersprochen“ — <https://www.basisdatensatz.de/basisdatensatz>, Abruf 2026-12-04
  - Sächsisches Krebsregistergesetz (SächsKRegG), vom 13.06.2024, Fassung gültig ab 29.06.2024 (revosax, keine spätere Fassung): § 9 Abs. 1 Satz 1–2, § 9 Absatz 1. Grad: Gesetz (Landesrecht); Evidenzlevel: n/a. „Die Patientin oder der Patient kann der Verarbeitung von Identitätsdaten nach Maßgabe von Absatz 2 unter Angabe von Familiennamen, Vornamen, Geburtsdatum und Anschrift formlos widersprechen. … Der Widerspruch ist vom Leistungserbringer im Rahmen der Meldung dem Krebsregister zu übermitteln.“ — <https://www.revosax.sachsen.de/vorschrift/20859-Saechsisches-Krebsregistergesetz>, Abruf 2026-12-04
- **Hinweise:** Pflichtangabe in jeder Meldung. Ein einmal erklärter Widerspruch gilt laut SächsKRegG § 9 Abs. 1 auch für spätere Meldungen. Verwandt: treatmentInformedConsent (Teil 03) betrifft die Behandlung, nicht die Registermeldung. Verwandt auch: screeningDataUseConsent (Screening-Entwurf; Einwilligung u. a. in den Krebsregisterabgleich des Screeningprogramms, anderer Zweck).

### 3 `centreCaseStatus` — Zentrumsfall / Primärfall eines zertifizierten Lungenkrebszentrums

- **Definition:** Einstufung einer Erkrankung als Primärfall, als Zentrumsfall ohne Primärfall oder als kein Zentrumsfall eines zertifizierten Lungenkrebszentrums. Primärfall ist eine neu diagnostizierte Erkrankung, die im Zentrum vorgestellt wird und dort wesentliche Teile der Therapie erhält.
- **Abschnitt:** register-uebergreifend · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code + date (Zählzeitpunkt)
- **Werte / Einheit:** oBDS Feld 2.1: 1 Zentrumsfall/Primärfall | 2 Zentrumsfall/kein Primärfall | 3 kein Zentrumsfall. Zählzeitpunkt laut EB 1.2.1.a: Datum der pathologischen Diagnosesicherung, bei Fällen ohne Sicherung das Datum der Tumorkonferenz.
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** oBDS XML-Schema 3.1.0: Meldung/Zertifizierung (0..1) {1, 2, 3}; oBDS-Feldliste 2021: Feld 2.1 Zertifizierung
- **Fundstellen:**
  - oBDS – Einheitlicher onkologischer Basisdatensatz (ADT/GEKID), Feldliste, Basisdatensatz 2021 (BAnz AT 12.07.2021 B4), Feldseiten auf basisdatensatz.de: Feld 2.1 Zertifizierung, Feldseite feld/327. Grad: optional (XML-Schema 3.1.0: 0..1); Evidenzlevel: n/a. „Angabe, ob die in der Meldung übermittelten Informationen für die Zertifizierung relevant sind. … 1 Zentrumsfall/Primärfall“ — <https://www.basisdatensatz.de/basisdatensatz>, Abruf 2026-12-04
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 1.2.1.a, EB 1.2.1.a. Grad: Definition (Erhebungsbogen; keine Dokumentationspflicht); Evidenzlevel: n/a. „Definition Primärfall Lungenkrebs des Zentrums: alle Pat. mit neu diagnostiziertem Lungenkrebs, die im Zentrum bzw. der TK vorgestellt werden und dort wesentliche Teile der Therapie erhalten“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Basisdaten Lunge, Kennzahl 1a, Tabellenblatt Basisdaten_Lunge und KB_Lunge, KN 1a. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle (ICD-10 C34- alle Histologien) Def. gemäß EB 1.2.1“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** Grundgesamtheit fast aller Kennzahlen des Datenblatts. Im Schema optional; laut Annotation meist in Diagnose- oder Verlaufsmeldungen. EB 1.2.1.a regelt Ausnahmen ohne pathologische Sicherung und die Zählung synchroner und metachroner Zweitkarzinome. Nah verwandt: certifiedCentreCare (Teil 03) führt das oBDS-Feld 2.1 Zertifizierung schon als Standardziel. Bei der Zusammenführung entscheiden, ob centreCaseStatus dort aufgeht oder certifiedCentreCare auf den Zugang beschränkt bleibt.

### 4 `vitalStatus` — Lebensstatus mit Datum der letzten Information (Follow-up-Status)

- **Definition:** Angabe, ob die Patient:in lebt oder verstorben ist, mit dem Datum, zu dem dieser Stand zuletzt bekannt war. Ohne Information gilt sie als „Lost to Follow-up“. Grundlage für Überlebenszeiten.
- **Abschnitt:** register-uebergreifend · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code + date
- **Werte / Einheit:** lebt | verstorben | unbekannt (Lost to Follow-up) (Vorschlag; das ZfKD-Schema kennt nur Verstorben J/N); Datum der letzten Information, im ZfKD-Schema mit Datumsgenauigkeit T | M | V (Typ „Datum_Monat_oder_Jahr_oder_Vollschaetzung“)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** ZfKD-Datenschema oBDS_v3.0.4_RKI (Zenodo, 26.05.2026): Patient/Patienten_Stammdaten/Vitalstatus (Verstorben J/N) und Datum_Vitalstatus (Datumsgenauigkeit T/M/V)
- **Fundstellen:**
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 10.6.1 Follow-up Status, EB 10.6.1. Grad: Anforderung („muss“ / „ist zu dokumentieren“); Evidenzlevel: n/a. „Der Follow-up Status ist für alle Zentrumspat. zu erheben: auftretende Progressionen (Lokalrezidive, ggf. regionäre Lymphknotenrezidive, Fernmetastasen, zumindest jeweils die erste Progression) Zweitmalignome Sterbefälle Lost to Follow-up“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Matrix Ergebnisqualität Lunge, Fußnote 9, Tabellenblatt Matrix_Lunge. Grad: Matrix Ergebnisqualität (Pflicht für Lungenkrebszentren); Evidenzlevel: n/a. „Wenn die Matrizen Ergebnisqualität von einem Krebsregister nach § 65c erstellt werden, gelten Patienten, für die am 31.12. des Vorkennzahlenjahres kein meldepflichtiges Ereignis vorliegt (Rezidiv (lokal/Lymphknoten), Fernmetastasen, Zweitkarzinomen, Tod) …“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** Der oBDS hat eine Todesmeldung, aber keinen Lebendstatus mit Datum; das Lieferschema an das ZfKD führt ihn. Die Matrix verlangt je Diagnosejahr Patient:innen im Follow-up, Datenquelle (Krebsregister oder Zentrum) und Ereignisse; die Zentren fragen Follow-up-Daten laut EB 10.9.1 mindestens jährlich beim § 65c-Register an. Verwandt: dateOfDeath (Teil 04), lastPracticeContactDate (primarycare, nur Hausarztkontakt), recurrenceOrSecondPrimary (followup).

### 5 `causeOfDeath` — Todesursache und tumorbedingter Tod

- **Definition:** Angabe, ob die Person an der Tumorerkrankung oder ihren Folgen einschließlich Behandlungskomplikationen verstorben ist, und die Todesursache im Sinne des Grundleidens als ICD-10-GM-Kode.
- **Abschnitt:** register-uebergreifend · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code + CodeableConcept (ICD-10-GM)
- **Werte / Einheit:** tumorbedingt: J | N | U (oBDS 20.2); Todesursache (Grundleiden) ICD-10-GM mit Version (20.3, 20.4)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** oBDS XML-Schema 3.1.0: Tod/Tod_tumorbedingt (1..1, J/N/U), Tod/Menge_Todesursachen (0..1) mit Todesursache_ICD (1..n); MII KDS Onkologie 2026.0.3: mii-pr-onko-tod (Observation; code SNOMED CT 184305005; value = Todesursache ICD-10-GM nach oBDS 20.3; interpretation = tumorbedingt J/N/U, CodeSystem mii-cs-onko-tod); ZfKD-Datenschema oBDS_v3.0.4_RKI: Vitalstatus/Todesursachen (Grundleiden, weitere Todesursachen)
- **Fundstellen:**
  - oBDS – Einheitlicher onkologischer Basisdatensatz (ADT/GEKID), Feldliste, Basisdatensatz 2021 (BAnz AT 12.07.2021 B4), Feldseiten auf basisdatensatz.de: Feld 20.2 Tod tumorbedingt, Feldseite feld/227. Grad: Pflichtangabe (XML-Schema 3.1.0: 1..1); Evidenzlevel: n/a. „Krebs-Tod-Relation. … J = Ja, die Person ist an einer Tumorerkrankung oder Folge einer Tumorerkrankung (einschließlich Behandlungskomplikation) verstorben.“ — <https://www.basisdatensatz.de/basisdatensatz>, Abruf 2026-12-04
  - oBDS – Einheitlicher onkologischer Basisdatensatz (ADT/GEKID), Feldliste, Basisdatensatz 2021 (BAnz AT 12.07.2021 B4), Feldseiten auf basisdatensatz.de: Feld 20.3 Todesursache ICD, Feldseite feld/228. Grad: optional (XML-Schema 3.1.0: 0..1); Evidenzlevel: n/a. „Todesursache im Sinne des Grundleidens.“ — <https://www.basisdatensatz.de/basisdatensatz>, Abruf 2026-12-04
  - Bundeskrebsregisterdatengesetz (BKRG), zuletzt geändert durch Art. 3a G v. 22.3.2024 (gesetze-im-internet.de, Abruf 2026-12-04): § 5 Abs. 1 Nr. 5, § 5 Absatz 1 Nummer 5. Grad: Gesetz (Bundesrecht); Evidenzlevel: n/a. „Angaben im Sterbefall: a) Sterbemonat und Sterbejahr, b) Todesursachen, c) Anzahl der Tage zwischen dem Tag der Diagnose und dem Sterbetag.“ — <https://www.gesetze-im-internet.de/bkrg/BJNR270700009.html>, Abruf 2026-12-04
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Matrix Ergebnisqualität Lunge, Spalten, Tabellenblatt Matrix_Lunge. Grad: Matrix Ergebnisqualität (Pflicht für Lungenkrebszentren); Evidenzlevel: n/a. „Tumorbedingt gestorben (bezüglich jeder Tumorentität) | Nicht tumorbedingt gestorben bzw. Todesursache unbekannt“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** Ergänzt dateOfDeath (Teil 04), das nur das Datum führt. Die Ergebnis-Matrix des DKG-Datenblatts trennt tumorbedingte und andere Todesfälle. Die Aufzählung im BKRG ist eine Liste; das Zitat gibt sie als Fließtext wieder.

### 6 `oligometastaticBurden` — Ausmaß der Oligometastasierung (Zahl, Lokalisation, größter Durchmesser)

- **Definition:** Für die prätherapeutische Tumorkonferenz bei oligometastasiertem NSCLC: Zahl der Metastasenherde, ihre Lokalisation und der größte Durchmesser der Organmetastasen.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** integer + CodeableConcept + Quantity (mm)
- **Werte / Einheit:** Zahl der Metastasenherde (ganze Zahl); Lokalisation (z. B. Werte aus oBDS Feld 11.1); größter Durchmesser der Organmetastasen in mm
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 1.2.5 Oligometastasierung bei NSCLC, EB 1.2.5. Grad: Anforderung („muss“ / „ist zu dokumentieren“); Evidenzlevel: n/a. „Für oligometastasierte Pat. muss als Information für die prätherapeutische TK zur Verfügung stehen: Zahl der Metastasenherde Metastasenlokalisation Größter Durchmesser der Organmetastasen“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** Ergänzt die Kandidaten oligometastaticDiseaseStatus und distantMetastasisSite (Teile 01, 02, 05). Der oBDS führt nur die Lokalisation (Feld 11.1), keine Anzahl und keinen Durchmesser. Die Definition der Oligometastasierung im EB zitiert noch die S3-Leitlinie Version 2.0 (Empf. 8.135) und die UICC-Klassifikation 8. Auflage.

### 7 `oncologicalBaselineScreening` — Onkologisches Basisscreening (vier Kerndimensionen)

- **Definition:** Bedarfsorientierte Erfassung von psychosozialer Belastung, körperlichen Symptomen, Mangelernährungsrisiko und sozialrechtlichen Fragen bei Erstkontakt und im Verlauf, in der Regel als Selbstauskunft der Patient:in, mit Ergebnis je Dimension.
- **Abschnitt:** supportiv · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** dateTime + code je Dimension
- **Werte / Einheit:** Dimensionen: psychosoziale Belastungen | körperliche Symptome | Mangelernährungsrisiko | sozialrechtlich relevante Fragestellungen; Ergebnis je Dimension: auffällig | unauffällig (Vorschlag; die Quelle nennt keine Werte und kein Instrument)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version K1, Vorschau vom 17.09.2026 (Auditjahr 2027; nur PDF, noch nicht final): Kap. 1.2.13 Onkologisches Basisscreening, EB 1.2.13. Grad: Anforderung („muss“ / „ist zu dokumentieren“); Evidenzlevel: n/a. „Zur optimierten ambulanten und stationären Versorgung sind, bedarfsorientiert Symptome, Belastungen, Beratungs- und Behandlungsbedarf in Form eines onkologischen Basisscreenings zu erfassen.“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version K1, Vorschau vom 17.09.2026 (Auditjahr 2027; nur PDF, noch nicht final): Kap. 1.2.13 Onkologisches Basisscreening, EB 1.2.13. Grad: Anforderung („muss“ / „ist zu dokumentieren“); Evidenzlevel: n/a. „Das Onkologische Basisscreening beinhaltet dabei ein Screening für mindestens folgende vier Kerndimensionen: … psychosoziale Belastungen … körperliche Symptome … Mangelernährungsrisiko … sozialrechtlich relevante Fragestellungen“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** Neu im Erhebungsbogen 2027 (Vorschau); im Erhebungsbogen 2026 nicht enthalten. Die Kennzahl 5 (Distress-Screening) gilt laut EB als Stellvertreter für alle vier Dimensionen. Verwandt: psychosocialDistressScreening (Teil 03), malnutritionScreening (Teil 05), palliativeNeedsAssessment (Teil 04), socialSituation (primarycare). Zu entscheiden: Sammel-Element oder Verweis auf die Einzelelemente.

### 8 `dischargeConversation` — Entlassungsgespräch (Kurzdokumentation)

- **Definition:** Bei jeder Entlassung geführtes Gespräch, in dem mindestens Therapieplanung, individueller Nachsorgeplan, psychoonkologische Betreuung und sozialarbeiterische Beratung angesprochen werden; dokumentiert als Kurzdokumentation oder Checkliste.
- **Abschnitt:** register-uebergreifend · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** dateTime + code (angesprochene Themen)
- **Werte / Einheit:** Themen: Therapieplanung | individueller Nachsorgeplan (ggf. Nachsorgepass) | psychoonkologische Betreuung | sozialarbeiterische Beratung; je Thema angesprochen ja/nein
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 1.6.4 Entlassungsgespräch, EB 1.6.4. Grad: Anforderung (Gespräch mit Kurzdokumentation / Checkliste); Evidenzlevel: n/a. „Mit jedem Pat. wird bei der Entlassung ein Gespräch geführt (Kurzdokumentation / Checkliste), in dem mind. folgende Themen angesprochen und entsprechende Informationen werden: Therapieplanung Individueller Nachsorgeplan (ggf. Übergabe Nachsorgepass) Möglichkeit psychoonkologische Betreuung …“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 2.1.8 Information / Dialog mit Pat., EB 2.1.8. Grad: Anforderung („ist zu dokumentieren“); Evidenzlevel: n/a. „Entlassungsgespräche als Standard … Pat.bezogen ist dies in Arztbriefen und Protokollen/Aufzeichnungen zu dokumentieren.“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** Der Satz im EB ist unvollständig („entsprechende Informationen werden“); das Zitat folgt der Vorlage. Verwandt: structuredFollowUpPlan und survivorshipCarePlan (followup), dischargeOrVisitReport (primarycare; der Brief, nicht das Gespräch). Priorität A stützt sich auf EB 2.1.8 („Pat.bezogen … zu dokumentieren“; ergänzt in der Gegenprüfung); EB 1.6.4 allein nennt nur die Kurzdokumentation.

### 9 `diagnosisCommunication` — Mitteilung der Diagnose (Datum, persönlich)

- **Definition:** Datum und Form, in der die Diagnose, vor allem ein bösartiger Befund, der Patient:in mitgeteilt wurde. Die Mitteilung soll persönlich durch eine Ärzt:in im direkten Kontakt erfolgen.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** dateTime + code
- **Werte / Einheit:** Datum der Mitteilung; Form: persönlich im direkten Kontakt | andere (Vorschlag)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 2.1.6 Diagnosemitteilung Dignität, EB 2.1.6. Grad: Anforderung (ohne Dokumentationspflicht); Evidenzlevel: n/a. „Mitteilung bei Diagnose insbesondere bei bösartigem Befund hat durch einen Arzt persönlich und im direkten Kontakt zu erfolgen. Zeit bis zur Diagnosemitteilung: < 1 Woche“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** Die Frist braucht ein Datum. Ab welchem Ereignis sie läuft (Befunddatum?), sagt das EB nicht. Verwandt: illnessDisclosureStatus (Teile 03, 04; Aufklärungsstand in der Palliativsituation).

### 10 `tumorBoardRecommendationDisclosure` — Aufklärung über die Empfehlung der Tumorkonferenz

- **Definition:** Angabe, dass und wann die Patient:in über die Empfehlung der Tumorkonferenz aufgeklärt wurde, und ob sie auf Wunsch das Protokoll oder eine eigene Aufzeichnung erhalten hat.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** dateTime + boolean
- **Werte / Einheit:** aufgeklärt ja/nein mit Datum; Protokoll oder Aufzeichnung ausgehändigt ja/nein
- **Bezug zum Katalog:** ergaenzt `tumorBoardDecision`
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 1.6.5 Ergebnis Tumorkonferenz, EB 1.6.5. Grad: Anforderung (ohne Dokumentationspflicht); Evidenzlevel: n/a. „Pat. ist über die Empfehlungen der Tumorkonferenz aufzuklären“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 1.2.9 Therapieplanung, EB 1.2.9. Grad: Anforderung (ohne Dokumentationspflicht); Evidenzlevel: n/a. „Auf Wunsch erhält jeder Pat. das Protokoll der Tumorkonferenz. Alternativ kann eine gesonderte Aufzeichnung für den Pat. erstellt werden.“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** Das EB verlangt die Aufklärung, aber keine eigene Dokumentation. Verwandt: sharedDecisionDocumentation und treatmentInformedConsent (Teil 03).

### 11 `pathologyReportDate` — Datum des ersten Pathologiebefunds (Primärdiagnostik)

- **Definition:** Datum, an dem der erste pathologische Befund der Primärdiagnostik vorlag. Mit dem Entnahmedatum der Probe ergibt es die Zeit bis zum Befund.
- **Abschnitt:** pathologie-molekular · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** dateTime
- **Werte / Einheit:** taggenaues Datum
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 2.1.5, EB 2.1.5. Grad: Anforderung (ohne Dokumentationspflicht); Evidenzlevel: n/a. „Zeit bis zum ersten pathologischen Befund (Primärdiagnostik) Anforderung: ≤ 3 Arbeitstage“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - oBDS – Einheitlicher onkologischer Basisdatensatz (ADT/GEKID), Feldliste, Basisdatensatz 2021 (BAnz AT 12.07.2021 B4), Feldseiten auf basisdatensatz.de: Feld 6.1 Tumor Histologiedatum, Feldseite feld/156. Grad: optional (XML-Schema 3.1.0: 0..1); Evidenzlevel: n/a. „Datum, an dem die Gewebeprobe entnommen wurde.“ — <https://www.basisdatensatz.de/basisdatensatz>, Abruf 2026-12-04
- **Hinweise:** Der oBDS führt nur das Entnahmedatum (Feld 6.1), kein Befunddatum. Kann als Angabe im Kandidaten structuredPathologyReport (Teil 01) geführt werden.

### 12 `tumorBoardRecommendationDeviation` — Abweichung von der Empfehlung der Tumorkonferenz (Grund, geänderte Therapie)

- **Definition:** Angabe, ob im Verlauf von der Therapieempfehlung der Tumorkonferenz abgewichen wurde, mit Grund und geänderter Therapie. Der Fall ist dann erneut in der Konferenz vorzustellen.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code + text
- **Werte / Einheit:** Abweichung ja | nein | unbekannt; Grund: Wunsch der Patient:in | medizinisch | sonstiges (Vorschlag); geänderte Therapie
- **Bezug zum Katalog:** ergaenzt `tumorBoardDecision`
- **Standardziele (geprüft):** oBDS XML-Schema 3.1.0: Tumorkonferenz/Therapieempfehlung/Abweichung_Patientenwunsch (1..1 innerhalb der optionalen Therapieempfehlung) {J, N, U}
- **Fundstellen:**
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 1.2.8 Therapiedurchführung/-empfehlung, EB 1.2.8. Grad: Anforderung („muss“ / „ist zu dokumentieren“); Evidenzlevel: n/a. „Wird im Verlauf der Therapie von der ursprünglichen Therapieempfehlung der Tumorkonferenz abgewichen, muss der Fall erneut in der Konferenz vorgestellt werden. Gründe für die Änderung sowie die geänderte Therapie sind zu dokumentieren.“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - oBDS – Einheitlicher onkologischer Basisdatensatz (ADT/GEKID), Feldliste, Basisdatensatz 2021 (BAnz AT 12.07.2021 B4), Feldseiten auf basisdatensatz.de: Feld 19.2 Therapieabweichung auf Wunsch des Patienten, Feldseite feld/267. Grad: Pflichtangabe, wenn eine Therapieempfehlung gemeldet wird (XML-Schema 3.1.0: 1..1 in der optionalen Therapieempfehlung); Evidenzlevel: n/a. „Abweichung auf Wunsch des Patienten.“ — <https://www.basisdatensatz.de/basisdatensatz>, Abruf 2026-12-04
- **Hinweise:** Verwandt: tumorBoardGuidelineDeviation (Teile 01–03; Abweichung von der Leitlinie, oBDS 19.2 dort schon als Standardziel). Hier geht es um die Abweichung von der eigenen Empfehlung der Tumorkonferenz im Verlauf; der oBDS bildet davon nur den Grund „Wunsch der Patient:in“ ab. Zu entscheiden: ein Element oder zwei.

### 13 `incurableDiseaseStatus` — Einstufung als nicht heilbare Krebserkrankung

- **Definition:** Angabe, ob die Erkrankung als nicht heilbar eingestuft wurde, mit Datum. Grundlage für das frühe Angebot der Palliativversorgung parallel zur tumorspezifischen Therapie.
- **Abschnitt:** palliativ · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** boolean + date
- **Werte / Einheit:** nicht heilbar ja | nein; Datum der Einstufung
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 9.1 Palliativversorgung, EB 9.1. Grad: Anforderung („muss“ / „ist zu dokumentieren“); Evidenzlevel: n/a. „Der Zugang zur Palliativversorgung soll Pat. mit einer nicht heilbaren Krebserkrankung parallel zur tumorspezifischen Therapie angeboten werden. … Die Anzahl der Primärfälle mit nicht heilbarer Krebserkrankung ist zu dokumentieren“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** Das EB verlangt, die Gruppe im Zentrum selbst zu definieren; eine einheitliche Definition nennt es nicht. Verwandt: treatmentIntent (primarycare; Intention je Therapie nach oBDS), curativeRecurrencePotential (followup), goalOfCare (Teile 04, 05), palliativeCareOfferDate (Teile 02, 05), palliativeCareInTreatmentPlanning (Teil 04).

### 14 `socialServiceCounselling` — Beratung durch den Sozialdienst (stationär oder ambulant)

- **Definition:** Angabe, ob und wann die Patient:in stationär oder ambulant durch den Sozialdienst beraten wurde, ab der Diagnose und bei neu aufgetretenem Rezidiv oder Fernmetastasen.
- **Abschnitt:** supportiv · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** boolean + date
- **Werte / Einheit:** beraten ja | nein; Datum (oBDS 25.1 = S, 25.2 J/N, 25.3)
- **Bezug zum Katalog:** ergaenzt `rehabilitationAndSocialCounselling`
- **Standardziele (geprüft):** oBDS XML-Schema 3.1.0: Modul_Allgemein/Sozialdienstkontakt (0..1, Datum oder N); oBDS-Feldliste 2021: Felder 25.1–25.3
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 6, Tabellenblatt KB_Lunge, KN 6. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Pat. des Nenners, die stationär oder ambulant durch den Sozialdienst beraten wurden“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 1.5.2 Sozialarbeit – Angebot und Zugang, EB 1.5.2. Grad: Anforderung („muss“ / „ist zu dokumentieren“); Evidenzlevel: n/a. „Die Anzahl der Pat., die vom Sozialdienst eine Betreuung erfahren haben, ist zu dokumentieren und auszuwerten.“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - oBDS – Einheitlicher onkologischer Basisdatensatz (ADT/GEKID), Feldliste, Basisdatensatz 2021 (BAnz AT 12.07.2021 B4), Feldseiten auf basisdatensatz.de: Feld 25.1 Kontakt Art, Feldseite feld/336. Grad: optional (XML-Schema 3.1.0: 0..1); Evidenzlevel: n/a. „Art des Kontakts. … S = Sozialdienst“ — <https://www.basisdatensatz.de/basisdatensatz>, Abruf 2026-12-04
- **Hinweise:** Das Bestandselement liegt in der Phase followup und mappt oBDS 25.1 = S schon. Kennzahl 6 gilt für alle Primärfälle und neu aufgetretenen Rezidive oder Fernmetastasen, also ab der Diagnose (G1). Sollvorgabe der Kennzahl: derzeit keine. Verwandt: psychosocialCounsellingOffer (Teil 03, psychosoziale Beratung allgemein), selfHelpGroupInformation (Teile 02, 03). Alternative: Kennzahl 6 als Fundstelle beim Bestandselement nachtragen, statt ein eigenes Element anzulegen.

### 15 `genomicNetworkEnrolment` — Teilnahme am nationalen Netzwerk Genomische Medizin Lungenkrebs (nNGM)

- **Definition:** Angabe, ob die Patient:in in das nNGM eingeschlossen ist, mit Datum. Dann werden molekulare Diagnostik, Therapien und Verlauf in der zentralen nNGM-Datenbank dokumentiert.
- **Abschnitt:** register-uebergreifend · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** boolean + date
- **Werte / Einheit:** eingeschlossen ja | nein; Datum der Einwilligung
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - nNGM – nNGM Datenbank Plattform (NDP), Webseite, zuletzt geändert 19.10.2026: Seite „nNGM Datenbank Plattform (NDP)“, Abschnitt zur zentralen klinischen Datenbank. Grad: keine (Webseite); Evidenzlevel: n/a. „Insbesondere werden epidemiologische, klinische (Therapien) und molekular-pathologische (Diagnostik) Daten kontinuierlich erfasst und verwaltet.“ — <https://nngm.de/ueber-das-nngm/nngm-datenbank-plattform-ndp/>, Abruf 2026-12-04
- **Hinweise:** Das nNGM veröffentlicht keine Feldliste der NDP (Websuche 2026-12-04 ohne Treffer). Gefunden wurde nur ein zentrumsspezifisches Anforderungsformular (Version 1.2, PDF von 2020; Aktualität nicht bestätigt) mit Raucherstatus, ECOG, Histologie, TNM bei Erstdiagnose und aktuell, Primär- oder Resistenztestung. Diese Angaben sind im Katalog oder in den Teilen 01–06 vorhanden. Laut Formular braucht die Teilnahme eine Einwilligung und bei GKV-Versicherten eine Teilnahmeerklärung zu einem Vertrag nach § 140a SGB V.

### 16 `surgeryUrgency` — Art des Eingriffs (elektiv oder Notfall)

- **Definition:** Angabe, ob eine tumorbezogene Operation als Elektiv- oder als Notfalleingriff durchgeführt wurde. Dient der Risikoadjustierung von Ergebnissen.
- **Abschnitt:** operation · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** E = Elektiveingriff | N = Notfalleingriff | U = unbekannt
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** MII KDS Onkologie 2026.0.3: mii-ex-onko-operation-urgency (Extension); oBDS XML-Schema 3.1.0: Modul_Darm/ArtEingriff (0..1) {E, N, U} – nur im Modul Darm, nicht im allgemeinen Teil
- **Fundstellen:**
  - oBDS – Druckansicht „Aktualisierter einheitlicher onkologischer Basisdatensatz“, Druck- und Änderungsansicht auf basisdatensatz.de (Kopfzeile „Neufassung 2021“; die Änderungsansicht markiert die Felder als „(Neu)“ bzw. „(aktualisiert)“), nicht im XML-Schema 3.1.0 und nicht im Bundesanzeiger; ob es die am 02.11.2026 an das BMG übermittelte Fassung ist: nicht bestätigt: Feld 13.6 Art des Eingriffs (neu), Druck- und Änderungsansicht (drucksatz, drucksatz_diff), Gruppe OP. Grad: noch nicht in Kraft (Neufassung); Evidenzlevel: n/a. „Modalität der Eingriffsdurchführung. … Wesentlicher Aspekt zur Risikoadjustierung.“ — <https://www.basisdatensatz.de/drucksatz>, Abruf 2026-12-04
  - MII Kerndatensatz Modul Onkologie, 2026.0.3 (Paket-Registry „latest“; daneben 2027.0.0-ballot.1): Extension mii-ex-onko-operation-urgency, StructureDefinition.description. Grad: Profil (FHIR); Evidenzlevel: n/a. „Modalität der Eingriffsdurchführung (Art des Eingriffs) im Rahmen des oBDS (KR6)“ — <https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.onkologie/2026.0.3>, Abruf 2026-12-04
- **Hinweise:** Im geltenden oBDS 2021 nur im Modul Kolorektales Karzinom. In der Neufassung als Feld 13.6 des allgemeinen Teils vorgesehen (noch nicht in Kraft). Verwandt: lungResectionProcedure (Teile 01, 02, 05), postoperativeComplication (Teil 02).

### 17 `tumorBoardPresentation` — Vorstellung in der Tumorkonferenz (Datum, Art)

- **Definition:** Datum und Art jeder Vorstellung in der Tumorkonferenz: prätherapeutisch, postoperativ oder posttherapeutisch, auch bei neu aufgetretenem Rezidiv oder Fernmetastasen.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** dateTime + code
- **Werte / Einheit:** praeth | postop | postth | ther (oBDS 18.2)
- **Bezug zum Katalog:** ergaenzt `tumorBoardDecision`; auch Kandidat in den Teilen 01, 02, 03, 05
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 2a, Tabellenblatt KB_Lunge, KN 2a. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle des Nenners, die in der prätherapeutischen Konferenz vorgestellt wurden“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 3, Tabellenblatt KB_Lunge, KN 3. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle des Nenners, die in der postoperativen Tumorkonferenz vorgestellt wurden“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 1.2.4 Tumorkonferenz, EB 1.2.4. Grad: Anforderung („muss“ / „ist zu dokumentieren“); Evidenzlevel: n/a. „Alle Pat., die sich mit Erstmanifestation oder neu aufgetretenem Rezidiv bzw. Fernmetastasierung im Zentrum vorstellen, müssen in der prätherapeutischen Tumorkonferenz u./o. in der TK nach Abschluss der Primärtherapie vorgestellt werden.“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** vorhanden tumorBoardPresentation (Teile 01, 02, 03, 05). Neu aus Teil 07: Kennzahlen 2a (Sollvorgabe ≥ 90 %), 2b (Rezidive/Fernmetastasen, ≥ 90 %) und 3 (postoperativ, Stadium IB–IIIB, ≥ 90 %). Kennzahl 4 (Zeit vom abschließenden Tumorkonferenzbeschluss bis Therapiebeginn ≤ 14 Tage, ohne Sollvorgabe) ist aus Konferenzdatum und Beginn der ersten Therapie ableitbar; kein eigenes Element vorgeschlagen. oBDS-Felder 18.1/18.2 stehen dort schon als Standardziel.

### 18 `psychosocialDistressScreening` — Screening auf psychosoziale Belastung (Instrument, Datum, Ergebnis)

- **Definition:** Durchgeführtes Belastungsscreening mit einem validierten Instrument, mit Datum und der Einstufung auffällig oder unauffällig.
- **Abschnitt:** supportiv · **Priorität:** A · **Sensibel:** ja
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Instrument; Ergebnis: auffällig (überschwellig) | unauffällig
- **Bezug zum Katalog:** ergaenzt `distressThermometerScore`; auch Kandidat in Teil 03
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 5, Tabellenblatt KB_Lunge, KN 5. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Pat. des Nenners, die psychoonkologisch gescreent wurden“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 1.4.2 Psychoonkologie – Angebot und Zugang, EB 1.4.2. Grad: Anforderung („muss“ / „ist zu dokumentieren“); Evidenzlevel: n/a. „Zur Identifikation des Behandlungsbedarfs ist es erforderlich, ein Screening zu psychischen Belastungen (siehe Kennzahl „Psychoonkologisches Distress-Screening“) durchzuführen und das Ergebnis zu dokumentieren. Der Anteil der im Distress-Screening überschwellig belasteten Pat. ist darzustellen.“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** vorhanden psychosocialDistressScreening (Teil 03). Neu aus Teil 07: Kennzahl 5 (Sollvorgabe ≥ 65 %; Nenner Primärfälle plus neu aufgetretene Rezidive/Fernmetastasen). Das Ergebnis (überschwellig ja/nein) wird gebraucht. Ab 2027 Teil des onkologischen Basisscreenings (Kandidat oncologicalBaselineScreening).

### 19 `clinicalTrialParticipation` — Studienteilnahme (Einschluss in eine Studie mit Ethikvotum)

- **Definition:** Angabe, ob die Patient:in in eine klinische Studie mit Ethikvotum eingeschlossen wurde, mit Datum des ersten Einschlusses und Studienkennung.
- **Abschnitt:** register-uebergreifend · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept + date
- **Werte / Einheit:** J | N | U (oBDS 24.1); Datum des ersten Einschlusses (24.2); Studienkennung
- **Bezug zum Katalog:** neu; auch Kandidat in den Teilen 02, 03, 05
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Felder 24.1 Studienteilnahme Status, 24.2 Studienteilnahme Datum
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 7, Tabellenblatt KB_Lunge, KN 7. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Pat., die in eine Studie mit Ethikvotum eingebracht wurden“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 1.7.5.b, EB 1.7.5.b. Grad: Definition (Erhebungsbogen; keine Dokumentationspflicht); Evidenzlevel: n/a. „Als Studienteilnahme zählt nur die Einbringung von Pat. in Studien, zu denen ein gültiges Ethikvotum vorgelegt werden kann. Einschluss in Studien, deren alleiniges Ziel die Materialsammlung (Biobanking) ist, zählt nicht.“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - oBDS – Einheitlicher onkologischer Basisdatensatz (ADT/GEKID), Feldliste, Basisdatensatz 2021 (BAnz AT 12.07.2021 B4), Feldseiten auf basisdatensatz.de: Feld 24.1 Studienteilnahme Status, Feldseite feld/265. Grad: optional (XML-Schema 3.1.0: 0..1); Evidenzlevel: n/a. „Einschluss in eine Studie mit Ethikvotum.“ — <https://www.basisdatensatz.de/basisdatensatz>, Abruf 2026-12-04
- **Hinweise:** vorhanden clinicalTrialParticipation (Teile 02, 03, 05). Neu aus Teil 07: Kennzahl 7 (Sollvorgabe ≥ 5 % der Primärfälle; Zählzeitpunkt Datum der Einwilligung). Priorität steigt von B auf A. MII-Profil und XSD-Element stehen dort schon als Standardziel.

### 20 `stagingPetCt` — Ganzkörper-FDG-PET/CT zum Staging

- **Definition:** Angabe, ob und wann zum Staging eine Ganzkörper-FDG-PET/CT durchgeführt wurde.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** dateTime
- **Werte / Einheit:** durchgeführt ja/nein; Datum
- **Bezug zum Katalog:** neu; auch Kandidat in den Teilen 01, 02, 05
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 10, Tabellenblatt KB_Lunge, KN 10. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Patienten des Nenners mit Ganzkörper-FDG-PET/CT zum Staging | Primärfälle mit NSCLC klinisches Stadium IB-IIIB“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - Plattform § 65c – Rechenregeln zu den Qualitätsindikatoren der Leitlinien, Seite „Lungenkarzinom“, Seitenversion vom 02.06.2025; bezieht sich auf die S3-LL Lungenkarzinom Version 4.0 (April 2025): Tabelle, Zeile QI 9 (Spalte „nicht berechenbar“ = X), Seite „Lungenkarzinom“. Grad: keine (Rechenregel); Evidenzlevel: n/a. „QI 9 - Ganzkörper-FDG-PET/CT zum Staging bei NSCLC Stadium IB-IIIB (neu 2022)“ — <https://plattform65c.atlassian.net/wiki/spaces/LLQI/pages/132513940/Lungenkarzinom>, Abruf 2026-12-04
- **Hinweise:** vorhanden stagingPetCt (Teile 01, 02, 05). Neu aus Teil 07: Kennzahl 10 (ohne Sollvorgabe). Laut Plattform § 65c ist der Leitlinien-QI zur PET/CT aus dem oBDS nicht berechenbar; der oBDS hat kein Feld für Staging-Untersuchungen. Die Zentren müssen die Angabe selbst dokumentieren.

### 21 `lungResectionProcedure` — Lungenresektion (Art, OPS-Kode, Datum, Zugang)

- **Definition:** Durchgeführte Lungenresektion mit Verfahren, OPS-Kode, Operationsdatum und Zugangsweg (offen, VATS, RATS).
- **Abschnitt:** operation · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** anatomische Resektion OPS 5-323 bis 5-328; broncho-/angioplastische Verfahren laut OPS-Liste zu Kennzahl 12; Zugang offen | VATS | RATS
- **Bezug zum Katalog:** ergaenzt `cancerTreatmentHistory`; auch Kandidat in den Teilen 01, 02, 05
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 11a, Tabellenblatt KB_Lunge, KN 11a. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Operative Primärfälle mit anatomischer Lungenresektion (OPS: 5-323 bis 5-328, 6-stellig, ausschließlich mit ICD-10 C34)“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 13, Tabellenblatt KB_Lunge, KN 13. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Operationen des Nenners, die videothorakoskopisch (VATS) und/ oder Roboter-assistiert (RATS) durchgeführt wurden“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** vorhanden lungResectionProcedure (Teile 01, 02, 05). Neu aus Teil 07: Kennzahlen 11a, 11b (≥ 75 anatomische Resektionen je Abteilung), 12 (broncho-/angioplastische Operationen zu Pneumonektomien) und 13 (VATS/RATS, ohne Sollvorgabe). Der oBDS hat kein Feld für den Zugangsweg; ob er aus dem OPS-Kode ableitbar ist, wurde nicht geprüft.

### 22 `postoperativeComplication` — Postoperative Komplikation (30 Tage) und perioperative Sterblichkeit

- **Definition:** Unerwünschte Folgen der Operation innerhalb von 30 Tagen, insbesondere Bronchusstumpf- oder Anastomoseninsuffizienz, und Tod innerhalb von 30 Tagen nach der Operation.
- **Abschnitt:** operation · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Komplikationsschlüssel des oBDS (Feld 13.5), z. B. BSI = Bronchusstumpfinsuffizienz, sonst ICD-10-GM; N = nein, U = unbekannt
- **Bezug zum Katalog:** ergaenzt `postTherapyComplication`; auch Kandidat in Teil 02
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 15, Tabellenblatt KB_Lunge, KN 15. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle des Nenners mit postoperativen Bronchusstumpf-/ Anastomoseninsuffizienz“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 14, Tabellenblatt KB_Lunge, KN 14. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle des Nenners, die postoperativ innerhalb von 30d verstorben sind“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - oBDS – Einheitlicher onkologischer Basisdatensatz (ADT/GEKID), Feldliste, Basisdatensatz 2021 (BAnz AT 12.07.2021 B4), Feldseiten auf basisdatensatz.de: Feld 13.5 OP Komplikationen, Feldseite feld/194. Grad: Pflichtangabe (XML-Schema 3.1.0: 1..1); Evidenzlevel: n/a. „Gibt an, ob eine oder keine Komplikation aufgetreten ist, bzw. wenn eine aufgetreten ist welche. … BSI Bronchusstumpfinsuffizienz“ — <https://www.basisdatensatz.de/basisdatensatz>, Abruf 2026-12-04
- **Hinweise:** vorhanden postoperativeComplication (Teil 02). Neu aus Teil 07: Kennzahlen 14 (30-Tage-Letalität, Sollvorgabe ≤ 5 %) und 15 (Bronchusstumpf-/Anastomoseninsuffizienz, ≤ 5 %). Priorität steigt von B auf A. Die 30-Tage-Letalität ist aus OP-Datum und Sterbedatum ableitbar. XSD-Element OP/Komplikationen steht dort schon als Standardziel.

### 23 `residualTumorClassification` — Residualtumor-Klassifikation (R)

- **Definition:** Angabe, ob nach der Operation Resttumor vorliegt, lokal und für die gesamte Erkrankung.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** R0, R1, R1(is), R1(cy+), R2, RX, U (oBDS 10.1, 10.2)
- **Bezug zum Katalog:** neu; auch Kandidat in den Teilen 01, 02, 05
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahlen 16 und 17, Tabellenblatt KB_Lunge, KN 16/17. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle des Nenners mit lokalen R0-Resektionen nach Abschluss der operativen Therapie“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** vorhanden residualTumorClassification (Teile 01, 02, 05). Neu aus Teil 07: Kennzahlen 16 (Stadium IA–IIB, Sollvorgabe ≥ 95 %) und 17 (Stadium IIIA/B, ≥ 85 %). oBDS-Felder und MII-Profil stehen dort schon als Standardziel.

### 24 `radiotherapyTechnique` — Bestrahlungstechnik (u. a. stereotaktisch)

- **Definition:** Art der Bestrahlung: stereotaktisch, konventionell fraktioniert, intensitätsmoduliert, atemgetriggert.
- **Abschnitt:** strahlentherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** SBRT | konventionell | IMRT/VMAT | atemgetriggert (4D)
- **Bezug zum Katalog:** neu; auch Kandidat in den Teilen 02, 03, 05
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 19, Tabellenblatt KB_Lunge, KN 19. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle des Nenners mit stereotaktischer Strahlentherapie | Primärfälle NSCLC Stadium IA, IB, IIA mit Tumorkonferenz-Empfehlung gegen eine Resektion“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - oBDS – Druckansicht „Aktualisierter einheitlicher onkologischer Basisdatensatz“, Druck- und Änderungsansicht auf basisdatensatz.de (Kopfzeile „Neufassung 2021“; die Änderungsansicht markiert die Felder als „(Neu)“ bzw. „(aktualisiert)“), nicht im XML-Schema 3.1.0 und nicht im Bundesanzeiger; ob es die am 02.11.2026 an das BMG übermittelte Fassung ist: nicht bestätigt: Feld 14.7 Applikationsart (aktualisiert), Druck- und Änderungsansicht (drucksatz, drucksatz_diff), Gruppe Strahlentherapie. Grad: noch nicht in Kraft (Neufassung); Evidenzlevel: n/a. „PRCN-IV = perkutan, IMRT/VMAT ohne Chemotherapie/Sensitizer (neu)“ — <https://www.basisdatensatz.de/drucksatz>, Abruf 2026-12-04
- **Hinweise:** vorhanden radiotherapyTechnique (Teile 02, 03, 05). Neu aus Teil 07: Kennzahl 19 (ohne Sollvorgabe; ab 2027 Nenner nur N0). Der Nenner braucht die Empfehlung der Tumorkonferenz gegen eine Resektion (Kandidat tumorBoardTherapyRecommendation, Teil 01). Die oBDS-Neufassung ergänzt IMRT/VMAT als Applikationsart; Teil 02 hatte notiert, dass IMRT/VMAT im XSD 3.1.0 fehlt.

### 25 `chemoradiotherapySequence` — Abfolge von Strahlen- und Chemotherapie (simultan / sequenziell)

- **Definition:** Angabe, ob die Strahlentherapie gleichzeitig mit der Chemotherapie oder nach ihr gegeben wurde.
- **Abschnitt:** strahlentherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** simultan | sequenziell | alleinige Strahlentherapie
- **Bezug zum Katalog:** neu; auch Kandidat in den Teilen 01, 02, 03, 05
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 22, Tabellenblatt KB_Lunge, KN 22. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle des Nenners mit kombinierter Radiochemotherapie | NSCLC-Primärfälle Stad. IIIA4/IIIB/IIIC mit ECOG 0/1“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 26, Tabellenblatt KB_Lunge, KN 26. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Wenn möglich, Radiochemotherapie bei SCLC Stadium IIB-IIIC, ECOG 0/1“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge), Anlage EB Version K1.1, Vorschau vom 16.09.2026 (Auditjahr 2027 / Kennzahlenjahr 2026): Kennzahlenbogen Lunge, Kennzahl 22 (2027), Datenblatt K1.1, KN 22. Grad: Kennzahl, Angabe optional; Evidenzlevel: n/a. „Kombinierte Radiochemotherapie im Stad. III A4/IIIB/IIIC mit klarer Inoperabilität“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** vorhanden chemoradiotherapySequence (Teile 01, 02, 03, 05). Neu aus Teil 07: Kennzahlen 22 (NSCLC IIIA4–IIIC, Sollvorgabe ≥ 25 %; 2027 nur „mit klarer Inoperabilität“, Angabe optional) und 26 (SCLC IIB–IIIC, ohne Sollvorgabe). Beide Nenner brauchen ECOG; Kennzahl 22 die Robinson-Untergruppe IIIA4.

### 26 `systemicTherapySetting` — Stellung der Systemtherapie im Behandlungskonzept

- **Definition:** Einordnung der Systemtherapie: neoadjuvant, adjuvant, perioperativ, Konsolidierung bzw. Erhaltung nach Radiochemotherapie oder palliativ.
- **Abschnitt:** systemtherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** neoadjuvant | adjuvant | perioperativ | Konsolidierung/Erhaltung | palliativ
- **Bezug zum Katalog:** neu; auch Kandidat in den Teilen 01, 02, 05
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 21, Tabellenblatt KB_Lunge, KN 21. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle des Nenners mit neoadjuvanter oder perioperativer Systemtherapie | Operative Primärfälle im prätherapeutischen/ klinischen Stadium IIB -IIIA“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 23, Tabellenblatt KB_Lunge, KN 23. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle des Nenners mit begonnener Durvalumab-Therapie | Primärfälle mit NSCLC Stadium III nach definitiver Radiochemotherapie ohne Progress und mit PD-L1-Expression von ≥ 1% auf Tumorzellen“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** vorhanden systemicTherapySetting (Teile 01, 02, 05). Neu aus Teil 07: Kennzahlen 21 (neoadjuvant oder perioperativ, Stadium IIB–IIIA) und 23 (Durvalumab-Konsolidierung). „Perioperativ“ und „Konsolidierung“ sind im oBDS keine Werte (Stellung zur OP kennt nur O, A, N, I, S); die Kennzahlen sind daraus nicht direkt ableitbar.

### 27 `systemicTherapyEndReason` — Grund für das Ende der Therapie (einschließlich Therapieabbruch)

- **Definition:** Grund, aus dem eine Systemtherapie beendet oder abgebrochen wurde; als Abbruch gilt laut DKG-FAQ, wenn die geplante Therapie nicht in vollem Umfang erfolgt ist.
- **Abschnitt:** systemtherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** E | R | W | A | P | S | V | T | U (oBDS 16.7); für Strahlentherapie oBDS 14.13
- **Bezug zum Katalog:** neu; auch Kandidat in den Teilen 02, 05
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Felder 16.7 Systemische Therapie Ende Grund, 14.13 Strahlentherapie Ende Grund
- **Fundstellen:**
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 1.2.1.b Therapieabbrüche, EB 1.2.1.b. Grad: Anforderung („muss“ / „ist zu dokumentieren“); Evidenzlevel: n/a. „Therapieabbrüche: Im Falle einer Erstbehandlung als Primärfall anrechenbar. Sind im Tumordokumentationssystem anzugeben.“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - oBDS – Einheitlicher onkologischer Basisdatensatz (ADT/GEKID), Feldliste, Basisdatensatz 2021 (BAnz AT 12.07.2021 B4), Feldseiten auf basisdatensatz.de: Feld 16.7 Systemische Therapie Ende Grund, Feldseite feld/214. Grad: optional (XML-Schema 3.1.0: 0..1); Evidenzlevel: n/a. „Gibt den Grund an, warum die Systemtherapie beendet wurde.“ — <https://www.basisdatensatz.de/basisdatensatz>, Abruf 2026-12-04
- **Hinweise:** vorhanden systemicTherapyEndReason (Teile 02, 05). Neu aus Teil 07: EB 1.2.1.b verlangt Therapieabbrüche im Tumordokumentationssystem; Priorität steigt von B auf A. Die FAQ zum EB (Stand 27.11.2025) definiert den Abbruch als nicht vollständig erfolgte geplante Therapie. Für die Strahlentherapie steht der Endegrund (oBDS 14.13) beim Kandidaten radiotherapyCourse.

### 28 `molecularPathologyTesting` — Molekularpathologische Untersuchung (Durchführung und Umfang)

- **Definition:** Angabe, ob, wann, an welchem Material und mit welcher Methode molekularpathologisch untersucht wurde und welche Zielstrukturen der Test abdeckt.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** ja
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Stadium IV: EGFR (Exone 18–21), BRAF V600, ALK, ROS1, RET, NTRK1–3; ab 2027 optional zusätzlich KRAS (v. a. G12C), MET-Exon-14-Skipping, NRG1, HER2 (ERBB2); nach kurativer Resektion EGFR (Exone 19, 21), ab 2027 auch ALK (Tumoren ≥ 4 cm)
- **Bezug zum Katalog:** neu; auch Kandidat in den Teilen 01, 05
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 24, Tabellenblatt KB_Lunge, KN 24. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle des Nenners mit Untersuchung von mind. EGFR-Mutationen in den Exonen 18-21 und BRAF V600-Mutationen und ALK-Fusionen und ROS1-Fusionen und RET-Fusionen und NTRK 1-3 Fusionen“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge), Anlage EB Version K1.1, Vorschau vom 16.09.2026 (Auditjahr 2027 / Kennzahlenjahr 2026): Kennzahlenbogen Lunge, Kennzahl 24b (2027), Datenblatt K1.1, KN 24b. Grad: Kennzahl, Angabe optional; Evidenzlevel: n/a. „[ab Auditjahr 2028 obligat] … u. KRAS-Mutationen (insbesondere KRAS-G12C-Mutation), MET-Exon 14-Skipping-Mutationen, NRG1-Fusionen u. HER2 (ERBB 2)-Mutationen in den Exonen 8, 18, 19, 20 u. 21)“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge), Anlage EB Version K1.1, Vorschau vom 16.09.2026 (Auditjahr 2027 / Kennzahlenjahr 2026): Kennzahlenbogen Lunge, Kennzahl 25 (2027), Datenblatt K1.1, KN 25. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle des Nenners mit Testung auf EGFR-Mutationen in den Exonen 19 und 21 und ALK-Fusion (bei Tumoren ≥4cm)“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - Plattform § 65c – Rechenregeln zu den Qualitätsindikatoren der Leitlinien, Seite „Lungenkarzinom“, Seitenversion vom 02.06.2025; bezieht sich auf die S3-LL Lungenkarzinom Version 4.0 (April 2025): Tabelle, Zeilen QI 1 und QI 10 (Spalte „Hinweise“), Seite „Lungenkarzinom“. Grad: keine (Rechenregel); Evidenzlevel: n/a. „Auswertbarkeit der molekularen Marker noch nicht geklärt“ — <https://plattform65c.atlassian.net/wiki/spaces/LLQI/pages/132513940/Lungenkarzinom>, Abruf 2026-12-04
- **Hinweise:** vorhanden molecularPathologyTesting (Teile 01, 05). Neu aus Teil 07: Kennzahlen 24 (Sollvorgabe ≥ 75 %) und 25 (ohne Sollvorgabe); 2027 kommt Kennzahl 24b mit erweitertem Panel dazu (optional, ab 2028 Pflicht). Laut Plattform § 65c ist die Auswertbarkeit der molekularen Marker im oBDS ungeklärt. Die oBDS-Neufassung sieht Analysemethode, HGVS-Angabe, Exon und Untersuchungsdatum vor (Felder 23.3–23.6, noch nicht in Kraft).

### 29 `driverAlterationFinding` — Ergebnis der Testung auf therapierelevante molekulare Veränderungen

- **Definition:** Je Zielstruktur das Ergebnis der Testung und die genaue Veränderung, zum Beispiel EGFR-Exon-19-Deletion, ALK-Fusion oder KRAS G12C.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** ja
- **Datentyp:** CodeableConcept (Gen, Veränderung, Ergebnis)
- **Werte / Einheit:** Gen nach HGNC; Art der Veränderung (oBDS-Neufassung: Mutation, Amplifikation, Deletion, Fusion, Expression, Wildtyp …); Veränderung nach HGVS; Exon
- **Bezug zum Katalog:** neu; auch Kandidat in den Teilen 01, 02, 05
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge), Anlage EB Version K1.1, Vorschau vom 16.09.2026 (Auditjahr 2027 / Kennzahlenjahr 2026): Kennzahlenbogen Lunge, Kennzahl 23 (2027), Datenblatt K1.1, KN 23. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle mit NSCLC Stadium III nach definitiver Radiochemotherapie ohne Progress, die keine typische aktivierende EGFR-Mutation aufweisen und mit PD-L1-Expression von ≥ 1% auf Tumorzellen“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - oBDS – Druckansicht „Aktualisierter einheitlicher onkologischer Basisdatensatz“, Druck- und Änderungsansicht auf basisdatensatz.de (Kopfzeile „Neufassung 2021“; die Änderungsansicht markiert die Felder als „(Neu)“ bzw. „(aktualisiert)“), nicht im XML-Schema 3.1.0 und nicht im Bundesanzeiger; ob es die am 02.11.2026 an das BMG übermittelte Fassung ist: nicht bestätigt: Feld 23.4 Genetische Variante nach HGVS (neu), Druck- und Änderungsansicht (drucksatz, drucksatz_diff), Gruppe Genetische Variante. Grad: noch nicht in Kraft (Neufassung); Evidenzlevel: n/a. „Angabe der Veränderung nach HGVS (HGVSc und/oder HGVSp).“ — <https://www.basisdatensatz.de/drucksatz>, Abruf 2026-12-04
- **Hinweise:** vorhanden driverAlterationFinding (Teile 01, 02, 05). Neu aus Teil 07: Der Nenner der Kennzahl 23 braucht ab 2027 das EGFR-Ergebnis. Der geltende oBDS kennt nur Name und Ausprägung (M, W, P, S, N, U); die Neufassung ergänzt Gensymbol nach HGNC, Art der Veränderung, Analysemethode, HGVS, Exon und Untersuchungsdatum (Felder 23.1–23.6, noch nicht in Kraft).

### 30 `pdl1TumorProportionScore` — PD-L1-Expression: Tumour Proportion Score (TPS)

- **Definition:** Anteil der Tumorzellen mit membranöser PD-L1-Färbung in Prozent, immunhistochemisch bestimmt; im Stadium IV vor Beginn der Systemtherapie, im Stadium III vor der Radiochemotherapie.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** decimal
- **Werte / Einheit:** 0–100 %; Schwellen in den Kennzahlen: ≥ 1 %
- **Bezug zum Katalog:** neu; auch Kandidat in den Teilen 01, 02, 05
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 32, Tabellenblatt KB_Lunge, KN 32. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle des Nenners mit PD-L1-Testung | Primärfälle NSCLC Stadium IV“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 31, Tabellenblatt KB_Lunge, KN 31. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle des Nenners mit PD-L1-Testung vor Beginn der Radio-Chemotherapie“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 6.2.10.b, EB 6.2.10.b. Grad: Anforderung („sollte“ / „soll“); Evidenzlevel: n/a. „Bei NSCLC-Pat. Stad. IV soll vor Einleitung der medikamentösen Systemtherapie eine PDL1-Expressionsbestimmung durchgeführt werden.“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - oBDS – Druckansicht „Aktualisierter einheitlicher onkologischer Basisdatensatz“, Druck- und Änderungsansicht auf basisdatensatz.de (Kopfzeile „Neufassung 2021“; die Änderungsansicht markiert die Felder als „(Neu)“ bzw. „(aktualisiert)“), nicht im XML-Schema 3.1.0 und nicht im Bundesanzeiger; ob es die am 02.11.2026 an das BMG übermittelte Fassung ist: nicht bestätigt: Feld 26.1 PD-L1 Score (neu), Druck- und Änderungsansicht (drucksatz, drucksatz_diff), Gruppe PD-L1. Grad: noch nicht in Kraft (Neufassung); Evidenzlevel: n/a. „Score laut CPS/TPS/IC.“ — <https://www.basisdatensatz.de/drucksatz>, Abruf 2026-12-04
- **Hinweise:** vorhanden pdl1TumorProportionScore (Teile 01, 02, 05). Neu aus Teil 07: Kennzahlen 31 und 32 (je Sollvorgabe ≥ 75 %). Der geltende oBDS hat kein PD-L1-Feld; die Neufassung sieht PD-L1 Score und Bestimmungsmethode (CPS, TPS, IC) vor (Felder 26.1, 26.2, noch nicht in Kraft). Das betrifft auch den Kandidaten pdl1ImmuneCellScore (Teil 01).

### 31 `operabilityAssessment` — Operabilität (technisch, funktionell, onkologisch)

- **Definition:** Im Tumorboard festgelegte Operabilität, getrennt nach chirurgisch-technischer Resektabilität, funktioneller Operabilität und onkologischer Sinnhaftigkeit.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept (drei Teilangaben)
- **Werte / Einheit:** je Dimension: gegeben | nicht gegeben | unsicher
- **Bezug zum Katalog:** ergaenzt `tumorBoardDecision`; auch Kandidat in den Teilen 01, 02, 05
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge), Anlage EB Version K1.1, Vorschau vom 16.09.2026 (Auditjahr 2027 / Kennzahlenjahr 2026): Kennzahlenbogen Lunge, Kennzahl 22 (2027), Datenblatt K1.1, KN 22. Grad: Kennzahl, Angabe optional; Evidenzlevel: n/a. „NSCLC-Primärfälle Stad. III A4/IIIB/IIIC mit klarer Inoperabilität mit ECOG 0/1“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** vorhanden operabilityAssessment (Teile 01, 02, 05). Neu aus Teil 07: Der Nenner der Kennzahl 22 verlangt ab 2027 „klare Inoperabilität“ (Angabe optional, daher hier B). Was „klar“ heißt, definiert das Datenblatt nicht. In kandidaten.json hat operabilityAssessment Priorität A (Teile 01, 02, 05); das B gilt nur für die Fundstelle dieses Teils. Bei der Zusammenführung A behalten.

### 32 `stageIIIAN2Subgroup` — Untergruppe des Stadiums IIIA(N2) nach Robinson

- **Definition:** Einteilung des Stadiums IIIA(N2) in die Untergruppen IIIA1 bis IIIA4.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** IIIA1 | IIIA2 | IIIA3 | IIIA4
- **Bezug zum Katalog:** neu; auch Kandidat in den Teilen 01, 02, 05
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 22, Tabellenblatt KB_Lunge, KN 22. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Kombinierte Radiochemotherapie im Stad. IIIA4/IIIB/IIIC“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - Plattform § 65c – Rechenregeln zu den Qualitätsindikatoren der Leitlinien, Seite „Lungenkarzinom“, Seitenversion vom 02.06.2025; bezieht sich auf die S3-LL Lungenkarzinom Version 4.0 (April 2025): Tabelle, Zeilen QI 6 und QI 7 (Spalte „Hinweise“), Seite „Lungenkarzinom“. Grad: keine (Rechenregel); Evidenzlevel: n/a. „nur für Stadium II berechenbar, da Robinsonklassifikation nicht vorliegend … nur für Stadium IIIB/C berechenbar, da Robinsonklassifikation nicht vorliegend“ — <https://plattform65c.atlassian.net/wiki/spaces/LLQI/pages/132513940/Lungenkarzinom>, Abruf 2026-12-04
- **Hinweise:** vorhanden stageIIIAN2Subgroup (Teile 01, 02, 05). Neu aus Teil 07: Kennzahl 22 nutzt IIIA4. Laut Plattform § 65c können die Krebsregister die Leitlinien-QI 6 und 7 mangels Robinson-Klassifikation nur teilweise berechnen. Das widerspricht der Aussage auf basisdatensatz.de, alle QI der Leitlinie seien durch den Basisdatensatz abbildbar (siehe Offene Punkte). Der oBDS hat für die Untergruppe kein Feld; möglich wäre „Weitere Klassifikationen“ (Felder 9.1–9.3).

### 33 `ecogPerformanceStatus` — ECOG Performance Status (bei Erstdiagnose)

- **Definition:** Allgemeinzustand nach ECOG (0–4) oder Karnofsky zum Zeitpunkt der Erstdiagnose und im Verlauf.
- **Abschnitt:** register-uebergreifend · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** integer
- **Werte / Einheit:** 0–4 bzw. Karnofsky in %; U = unbekannt (oBDS 12.1)
- **Bezug zum Katalog:** ergaenzt `ecogPerformanceStatus`; auch Kandidat in den Teilen 01, 03
- **Standardziele (geprüft):** oBDS XML-Schema 3.1.0: Diagnose/Allgemeiner_Leistungszustand und Verlauf/Allgemeiner_Leistungszustand (je 1..1)
- **Fundstellen:**
  - oBDS – Einheitlicher onkologischer Basisdatensatz (ADT/GEKID), Feldliste, Basisdatensatz 2021 (BAnz AT 12.07.2021 B4), Feldseiten auf basisdatensatz.de: Feld 12.1 Allgemeiner Leistungszustand, Feldseite feld/189. Grad: Pflichtangabe (XML-Schema 3.1.0: 1..1); Evidenzlevel: n/a. „ECOG oder Karnofsky“ — <https://www.basisdatensatz.de/basisdatensatz>, Abruf 2026-12-04
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 26, Tabellenblatt KB_Lunge, KN 26. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle mit SCLC Stadium IIB[T3] – IIIC [TNM: cT1/2 N2-3 M0, cT3/4 N0-3 M0] und ECOG 0/1“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** vorhanden ecogPerformanceStatus (Teile 01, 03). Neu aus Teil 07: Pflichtangabe in Diagnose- und Verlaufsmeldung; Nenner der Kennzahlen 22 und 26 (ECOG 0/1).

### 34 `palliativeNeedsAssessment` — Erfassung von Symptomen und Belastungen (MIDOS/IPOS)

- **Definition:** Zeitpunkt und Ergebnis einer Erfassung von Symptomen und Belastungen mit MIDOS oder IPOS bei nicht heilbarer Erkrankung, ab Stadium IV oder neu aufgetretenem Rezidiv/Fernmetastasen.
- **Abschnitt:** palliativ · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** dateTime + Ergebnis je Dimension
- **Werte / Einheit:** Instrument: MIDOS | IPOS; Ergebnis je Symptom/Belastung
- **Bezug zum Katalog:** ergaenzt `symptomAssessmentInstrument`; auch Kandidat in Teil 04
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 30, Tabellenblatt KB_Lunge, KN 30. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Pat. des Nenners mit Symptomerfassung mittels MIDOS oder IPOS | Primärfälle Stadium IV und Pat. mit neuaufgetretenem Rezidiv und/ oder Fernmetastasen“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 9.1 Palliativversorgung, EB 9.1. Grad: Anforderung („erforderlich“; keine ausdrückliche Dokumentationspflicht); Evidenzlevel: n/a. „Zur Identifikation des Behandlungsbedarfs ist es erforderlich, ein Screening zur Erfassung von Symptomen und Belastungen (siehe S3-Leitlinie Palliativmedizin) durchzuführen (MIDOS o. IPOS).“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** vorhanden palliativeNeedsAssessment (Teil 04). Neu aus Teil 07: Kennzahl 30 (ohne Sollvorgabe). Der Nenner beginnt mit dem Stadium IV bei Diagnose, nicht erst in der Palliativphase (G1).

### 35 `palliativeCareOfferDate` — Datum des Angebots der Palliativberatung

- **Definition:** Tag, an dem Patient:innen mit nicht heilbarer Erkrankung Palliativberatung und -betreuung angeboten wurde.
- **Abschnitt:** palliativ · **Priorität:** B · **Sensibel:** ja
- **Datentyp:** dateTime
- **Werte / Einheit:** Datum; Frist laut EB: in den ersten 2 Monaten nach Diagnosestellung
- **Bezug zum Katalog:** ergaenzt `earlyPalliativeReferral`; auch Kandidat in den Teilen 02, 05
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 9.1 Palliativversorgung, EB 9.1. Grad: Anforderung („sollte“ / „soll“); Evidenzlevel: n/a. „Das Angebot zur Palliativberatung und -betreuung sollte in den ersten 2 Monaten nach Diagnosestellung einer nichtheilbaren Krebserkrankung erfolgen.“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** vorhanden palliativeCareOfferDate (Teile 02, 05). Neu aus Teil 07: dieselbe Frist wie in der Leitlinie, hier als Zertifizierungsanforderung. Braucht den Kandidaten incurableDiseaseStatus als Bezugspunkt.

### 36 `molecularTumorBoardPresentation` — Vorstellung im molekularen Tumorboard (Zentrum für Personalisierte Medizin)

- **Definition:** Datum und Empfehlung einer Vorstellung im molekularen Tumorboard eines Zentrums für Personalisierte Medizin.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** dateTime + text
- **Werte / Einheit:** Datum; Empfehlung des MTB
- **Bezug zum Katalog:** neu; auch Kandidat in den Teilen 02, 05
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 1.2.12, EB 1.2.12. Grad: Anforderung („sollte“ / „soll“); Evidenzlevel: n/a. „sollte eine Vorstellung in einem Zentrum für Personalisierte Medizin angestrebt werden. Voraussetzung ist das Vorliegen eines Tumorkonferenzbeschlusses aus einem organspezifischen Zentrum.“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** vorhanden molecularTumorBoardPresentation (Teile 02, 05). Neu aus Teil 07: Anforderung für Patient:innen mit fortgeschrittener Erkrankung nach leitliniengerechter Therapie; laut FAQ müssen alle Kriterien erfüllt sein.

### 37 `diagnosisConfirmationMethod` — Art der Diagnosesicherung

- **Definition:** Höchste erreichte Sicherheit der Diagnose: klinisch, klinische Diagnostik, spezifische Tumormarker, Zytologie, Histologie (Primärtumor, Metastase, Autopsie), zytogenetisch oder molekular.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** oBDS 5.7: 1 | 2 | 4 | 5 | 7.1 | 7.2 | 7.3 | 8 (6 und 7 im XML-Schema 3.1.0 noch erlaubt, aber als veraltet markiert; 0 und 9 werden laut Feldseite vom Melder nicht erwartet)
- **Bezug zum Katalog:** neu; auch Kandidat in den Teilen 01, 02
- **Standardziele (geprüft):** oBDS XML-Schema 3.1.0: Diagnose/Diagnosesicherung und Pathologie/Diagnosesicherung (je 1..1)
- **Fundstellen:**
  - oBDS – Einheitlicher onkologischer Basisdatensatz (ADT/GEKID), Feldliste, Basisdatensatz 2021 (BAnz AT 12.07.2021 B4), Feldseiten auf basisdatensatz.de: Feld 5.7 Primärtumor Diagnosesicherung, Feldseite feld/153. Grad: Pflichtangabe (XML-Schema 3.1.0: 1..1); Evidenzlevel: n/a. „Höchste erreichte Diagnosesicherheit der Diagnose.“ — <https://www.basisdatensatz.de/basisdatensatz>, Abruf 2026-12-04
  - Bundeskrebsregisterdatengesetz (BKRG), zuletzt geändert durch Art. 3a G v. 22.3.2024 (gesetze-im-internet.de, Abruf 2026-12-04): § 5 Abs. 1 Nr. 2 Buchst. e, § 5 Absatz 1 Nummer 2. Grad: Gesetz (Bundesrecht); Evidenzlevel: n/a. „Art der Diagnosesicherung: aa) ausschließlich über die Todesursache, bb) klinisch, cc) zytologisch, dd) histologisch, ee) durch Obduktion oder ff) sonstige Art der Diagnosesicherung …“ — <https://www.gesetze-im-internet.de/bkrg/BJNR270700009.html>, Abruf 2026-12-04
- **Hinweise:** vorhanden diagnosisConfirmationMethod (Teile 01, 02). Neu aus Teil 07: Pflichtangabe in Diagnose- und Pathologiemeldung und Teil des Lieferdatensatzes an das ZfKD; Priorität steigt von B auf A. Der DKG-Primärfall setzt einen pathologischen Befund voraus (Ausnahmen in EB 1.2.1.a). Die Aufzählung im BKRG ist eine Liste; das Zitat gibt sie als Fließtext wieder.

### 38 `dateOfDeath` — Sterbedatum

- **Definition:** Datum des Todes der Patient:in.
- **Abschnitt:** register-uebergreifend · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** date
- **Werte / Einheit:** taggenaues Datum
- **Bezug zum Katalog:** neu; auch Kandidat in Teil 04
- **Standardziele (geprüft):** oBDS XML-Schema 3.1.0: Tod/Sterbedatum (1..1); MII KDS Onkologie 2026.0.3: mii-pr-onko-tod (Observation; effective = Sterbedatum); oBDS-Feldliste 2021: Feld 20.1 Sterbedatum
- **Fundstellen:**
  - oBDS – Einheitlicher onkologischer Basisdatensatz (ADT/GEKID), Feldliste, Basisdatensatz 2021 (BAnz AT 12.07.2021 B4), Feldseiten auf basisdatensatz.de: Feld 20.1 Sterbedatum, Feldseite feld/226. Grad: Pflichtangabe (XML-Schema 3.1.0: 1..1); Evidenzlevel: n/a. „Datum des Todes. … Ein exaktes (taggenaues) Datum ist anzugeben.“ — <https://www.basisdatensatz.de/basisdatensatz>, Abruf 2026-12-04
  - MII Kerndatensatz Modul Onkologie, 2026.0.3 (Paket-Registry „latest“; daneben 2027.0.0-ballot.1): Profil mii-pr-onko-tod, StructureDefinition.description. Grad: Profil (FHIR); Evidenzlevel: n/a. „Tumorbedingter Tod“ — <https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.onkologie/2026.0.3>, Abruf 2026-12-04
- **Hinweise:** vorhanden dateOfDeath (Teil 04). Neu aus Teil 07: Meldeanlass „Tod“ (SächsKRegG § 2 Abs. 3 Nr. 7), Pflichtangabe der Todesmeldung, Bezugspunkt der Kennzahl 14 (30-Tage-Letalität) und der Überlebensanalysen. Teil 04 nannte kein Standardziel. Siehe auch causeOfDeath und vitalStatus.

### 39 `offLabelUse` — Einsatz außerhalb der Zulassung

- **Definition:** Dokumentierte Begründung, wenn ein Arzneimittel außerhalb oder am Rand seiner Zulassung eingesetzt wird.
- **Abschnitt:** systemtherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** text
- **Werte / Einheit:** Freitext oder Dokumentverweis
- **Bezug zum Katalog:** neu; auch Kandidat in den Teilen 02, 05
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - nNGM – nNGM Datenbank Plattform (NDP), Webseite, zuletzt geändert 19.10.2026: Seite „nNGM Datenbank Plattform (NDP)“, Abschnitt zur zentralen klinischen Datenbank. Grad: keine (Webseite); Evidenzlevel: n/a. „Die Dokumentation von Off-Label-Therapien ermöglicht es, neue, vielversprechende Behandlungsansätze zu erfassen und zu evaluieren.“ — <https://nngm.de/ueber-das-nngm/nngm-datenbank-plattform-ndp/>, Abruf 2026-12-04
- **Hinweise:** vorhanden offLabelUse (Teile 02, 05). Neu aus Teil 07: Das nNGM dokumentiert Off-Label-Therapien zentral. Priorität unverändert B.

### 40 `malnutritionScreening` — Screening auf Mangelernährung (Nutritional Risk Screening)

- **Definition:** Datum, Instrument und Ergebnis eines Screenings auf Mangelernährung, spätestens bei stationärer Aufnahme.
- **Abschnitt:** supportiv · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Instrument z. B. NRS 2002 (nach Kondrup 2003); Ergebnis Risiko ja | nein
- **Bezug zum Katalog:** neu; auch Kandidat in Teil 05
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 1.9.3 Supportive Therapie und Symptomlinderung, EB 1.9.3. Grad: Anforderung („sollte“ / „soll“); Evidenzlevel: n/a. „Das metabolische Risiko (“Nutritional Risk“) sollte spätestens bei der stationären Aufnahme mittels Nutritional Risk Screening (NRS) z.B. nach Kondrup 2003 erfasst werden.“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** vorhanden malnutritionScreening (Teil 05). Neu aus Teil 07: Das EB nennt Instrument und Zeitpunkt, die in Teil 05 fehlten. Ab 2027 Dimension des onkologischen Basisscreenings.

### 41 `sclcDiseaseExtent` — SCLC-Ausbreitung nach VALG (Very Limited / Limited / Extensive Disease)

- **Definition:** Einteilung der Tumorausbreitung des kleinzelligen Lungenkarzinoms nach der VALG-Systematik.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** VLD | LD | ED
- **Bezug zum Katalog:** neu; auch Kandidat in den Teilen 03, 05
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Felder 9.1–9.3 (Datum, Name, Einstufung); oBDS XML-Schema 3.1.0: Menge_Weitere_Klassifikation/Weitere_Klassifikation (Name Freitext, Stadium Freitext bis 30 Zeichen)
- **Fundstellen:**
  - oBDS – Einheitlicher onkologischer Basisdatensatz (ADT/GEKID), Feldliste, Basisdatensatz 2021 (BAnz AT 12.07.2021 B4), Feldseiten auf basisdatensatz.de: Feld 9.2 Hämatoonkologische und sonstige Klassifikationen Name, Feldseite feld/183. Grad: optional (XML-Schema 3.1.0: 0..1); Evidenzlevel: n/a. „Name der hämatologischen oder sonstigen Klassifikation. Art der Klassifikation. … Klinisch relevante Klassifikationen, die nicht in vorhandenen Klassifikationen im Basisdatensatz und in den Modulen enthalten sind.“ — <https://www.basisdatensatz.de/basisdatensatz>, Abruf 2026-12-04
- **Hinweise:** vorhanden sclcDiseaseExtent (Teile 03, 05). Neu aus Teil 07: oBDS-Felder als Standardziel. Name und Einstufung sind Freitext; eine Werteliste für VALG gibt es im oBDS nicht.

### 42 `recurrenceOrSecondPrimary` — Rezidiv oder Zweittumor

- **Definition:** Neu aufgetretenes Lokalrezidiv, Lymphknotenrezidiv, Fernmetastasen oder Zweitkarzinom mit Datum der Feststellung.
- **Abschnitt:** nachsorge · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** wie im Bestandselement
- **Bezug zum Katalog:** vorhanden `recurrenceOrSecondPrimary`
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 1b, Tabellenblatt KB_Lunge, KN 1b. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Pat. mit neuaufgetretenem Rezidiv und/ oder Fernmetastasen (Definition s. EB LZ 1.2.6.a)“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 1.2.6.a, EB 1.2.6.a. Grad: Definition (Erhebungsbogen; keine Dokumentationspflicht); Evidenzlevel: n/a. „Neu aufgetretene Lokalrezidive werden gezählt, wenn nach kurativer/anatomischer R0-Resektion, oder nach ablativer stereotaktischer Bestrahlung ein lokoregionäres Rezidiv aufgetreten ist.“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge), Anlage EB Version K1.1, Vorschau vom 16.09.2026 (Auditjahr 2027 / Kennzahlenjahr 2026): Kennzahlenbogen Lunge, Kennzahl 1c (2027), Datenblatt K1.1, KN 1c. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Pat. mit neuaufgetretenen Fernmetastasen (Definition s. EB LZ 1.2.6.a)“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** Kein Kandidat in den Teilen 01–06; Bestandselement. Das Bestandselement mappt oBDS 17.x schon. Neu aus Teil 07: Kennzahlen 1b und (ab 2027) 1c; der EB 2027 beschränkt das Lokalrezidiv auf Primärfälle im UICC-Stadium I und zählt neue Fernmetastasen bei Stadium I–III nach mindestens 3 Monaten. Es gilt ab Diagnose, das Bestandselement liegt in followup (G1).

### 43 `adverseEventCtcaeGrade` — CTCAE-Grad einer Nebenwirkung

- **Definition:** Schweregrad einer Nebenwirkung von Strahlen- oder Systemtherapie nach CTCAE, einschließlich Grad 5 (tödlich).
- **Abschnitt:** systemtherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** wie im Bestandselement; im oBDS einzeln zu melden ab Grad 3
- **Bezug zum Katalog:** vorhanden `adverseEventCtcaeGrade`
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 29, Tabellenblatt KB_Lunge, KN 29. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle des Nenners mit CTCAE Grad V unter Systemtherapie | Primärfälle Stadium III oder IV mit Systemtherapie“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** Kein Kandidat in den Teilen 01–06; Bestandselement. Das Bestandselement mappt oBDS 15.1 schon. Neu aus Teil 07: Kennzahl 29 (ohne Sollvorgabe). Das Schema meldet Grad 1–2 nur zusammengefasst (Grad_maximal2_oder_unbekannt) und Grad 3–5 einzeln.

### 44 `prophylacticCranialIrradiationStatus` — Prophylaktische Schädelbestrahlung (PCI) — Status

- **Definition:** Angabe, ob eine prophylaktische Schädelbestrahlung durchgeführt, zugunsten einer MRT-Überwachung nicht durchgeführt oder abgelehnt wurde.
- **Abschnitt:** strahlentherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** wie im Bestandselement
- **Bezug zum Katalog:** vorhanden `prophylacticCranialIrradiationStatus`; auch Kandidat in den Teilen 01, 03
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 27, Tabellenblatt KB_Lunge, KN 27. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle des Nenners mit prophylaktischer Schädelbestrahlung nach Ende Chemo-Strahlentherapie“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** vorhanden prophylacticCranialIrradiationStatus (Teile 01, 03; auch Bestandselement). Neu aus Teil 07: Kennzahl 27 (ohne Sollvorgabe; Nenner SCLC Limited Disease mit Remission nach Chemo-Strahlentherapie).

### 45 `systemicTherapyRegimen` — Systemtherapie-Regime

- **Definition:** Art, Protokoll und Substanzen einer Systemtherapie.
- **Abschnitt:** systemtherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** wie im Bestandselement (oBDS 16.3, 16.4, 16.6)
- **Bezug zum Katalog:** ergaenzt `systemicTherapyRegimen`; auch Kandidat in den Teilen 01, 02, 03
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge, Basisdaten, Matrix), Anlage EB Version J2.1, Datei vom 01.09.2025 (Auditjahr 2026 / Kennzahlenjahr 2025): Kennzahlenbogen Lunge, Kennzahl 28, Tabellenblatt KB_Lunge, KN 28. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „Primärfälle des Nenners mit Kombination mit PD-L1-Antikörper-Therapie (Atezolizumab oder Durvalumab)“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - DKG Datenblatt Lungenkrebszentren (Kennzahlenbogen Lunge), Anlage EB Version K1.1, Vorschau vom 16.09.2026 (Auditjahr 2027 / Kennzahlenjahr 2026): Kennzahlenbogen Lunge, Kennzahl 28 (2027), Datenblatt K1.1, KN 28. Grad: Kennzahl (Zähler/Nenner); Evidenzlevel: n/a. „oder PD-1-Antikörper (Serplulimab o. Tislelizumab)“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
- **Hinweise:** vorhanden systemicTherapyRegimen (Teile 01, 02, 03; auch Bestandselement). Neu aus Teil 07: Kennzahlen 23 (Durvalumab) und 28 (Chemo-Immuntherapie beim SCLC Stadium IV; ab 2027 auch PD-1-Antikörper). Die Substanzen müssen kodiert vorliegen (oBDS 16.6 erlaubt ATC oder Freitext).

### 46 `recistResponse` — Therapieansprechen (Evaluation alle 3 Monate)

- **Definition:** Beurteilung des Therapieeffekts in der metastasierten Situation, patientenbezogen alle 3 Monate.
- **Abschnitt:** systemtherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** wie im Bestandselement; oBDS 17.2 Gesamtbeurteilung des Tumorstatus
- **Bezug zum Katalog:** vorhanden `recistResponse`
- **Standardziele (geprüft):** keine neuen geprüft
- **Fundstellen:**
  - DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten, Version J2, Stand 11.12.2025 (Auditjahr 2026): Kap. 6.2.10.a, EB 6.2.10.a. Grad: Anforderung („muss“ / „ist zu dokumentieren“); Evidenzlevel: n/a. „Eine Evaluierung des Therapieeffektes muss alle 3 Monate pat.bezogen dokumentiert werden“ — <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente>, Abruf 2026-12-04
  - Krebsregister-Meldevergütung-Vereinbarung nach § 65c Abs. 6 SGB V (GKV-SV, DKG, KBV, KZBV), vom 09.01.2024, in Kraft seit 01.02.2024: § 2 Abs. 1 Satz 3 Buchst. b, S. 3. Grad: Vereinbarung der Selbstverwaltung; Evidenzlevel: n/a. „Bei Meldung von Verlaufsdaten … Angaben zur meldenden Institution, zum Untersuchungsdatum, zum Untersuchungsanlass und zur Gesamtbeurteilung des Tumorstatus (z. B. Tumorfreiheit, Teilremission).“ — <https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung/qualitaetssicherung/klinische-krebsregister/2024-01-09-krebsregister-meldeverguetung-vb.pdf>, Abruf 2026-12-04
- **Hinweise:** Kein Kandidat in den Teilen 01–06; Bestandselement. Das Bestandselement mappt oBDS 17.2 schon. Neu aus Teil 07: Dokumentationspflicht im EB und Mindestinhalt einer vergüteten Verlaufsmeldung.

## Anhang A: oBDS 2021 – Feld für Feld

Feldliste des Basisdatensatzes 2021 (128 Felder, Feldseiten auf basisdatensatz.de); Pflicht oder optional nach dem XML-Schema 3.1.0. „Bestand“ = Element im Katalog (Phase in Klammern). Ein organspezifisches Modul Lunge gibt es nicht; die Module Darm, Mamma, Prostata und Melanom sind für Lungenkrebs nicht relevant.

| Feld | Inhalt | XML-Schema 3.1.0 | Bezug |
|---|---|---|---|
| 1.1 | Meldebegründung (Widerspruch/Einwilligung) | Pflicht je Meldung | neu: `cancerRegistryPatientInformation` |
| 1.2 | Meldedatum | Pflicht je Lieferung | neu: `cancerRegistryNotification` |
| 2.1 | Zertifizierung (Zentrumsfall/Primärfall) | optional | neu: `centreCaseStatus` |
| 3.1–3.2 | Versichertennummer, Kassennummer | Pflicht (GKV, PKV oder sonstige) | nicht vorgeschlagen (Identifikationsdaten; der Katalog führt keine Versichertennummer) |
| 3.3–3.8 | Namen | Nachname und Vornamen Pflicht | Bestand `patientName` (primarycare) |
| 3.9 | Geschlecht | Pflicht | Bestand `administrativeGender` (primarycare) |
| 3.10 | Geburtsdatum | Pflicht | Bestand `birthYear` (primarycare, nur Jahr); Kandidat `birthDate` (Teil 06) |
| 3.11–3.15 | Anschrift | Pflicht | Bestand `patientContactMasterData` (primarycare) |
| 4.1–4.9 | Melder, Arzt, Anschrift, Kontodaten | Pflicht (Melder) | nicht vorgeschlagen (Angaben zur meldenden Einrichtung und Vergütung) |
| 5.1–5.3, 5.6 | Tumordiagnose ICD-10, Text, Diagnosedatum | ICD und Datum Pflicht | Bestand `cancerDiagnosis` (Mapping vorhanden) |
| 5.4–5.5, 5.8 | Topographie ICD-O, Seitenlokalisation | optional | Bestand `tumorLocalisation` |
| 5.7 | Diagnosesicherung | Pflicht | `diagnosisConfirmationMethod` (Teile 01, 02; hier A) |
| 5.9 | Frühere Tumorerkrankungen | optional | Bestand `cancerDiagnosis` (Mapping 5.9 vorhanden); die DKG-Matrix schließt Patient:innen mit vorausgegangenem Tumor aus |
| 6.1 | Histologiedatum (Entnahmedatum) | optional | Datum in `tissueSamplingProcedure` (Teile 01, 05); Befunddatum neu: `pathologyReportDate` |
| 6.2 | Histologie-Einsendenummer | optional | nicht vorgeschlagen (Referenznummer; ggf. Teil von `structuredPathologyReport`) |
| 6.3–6.5 | Morphologie ICD-O, Version, Freitext | Pflicht, wenn Histologie gemeldet | Bestand `tumorHistology` |
| 6.6 | Grading | Pflicht, wenn Histologie gemeldet | `histologicGrade` (Teile 01, 05) |
| 6.7–6.8 | Lymphknoten untersucht/befallen | optional | `examinedAndInvolvedLymphNodes` (Teil 01) |
| 6.9–6.10 | Sentinel-Lymphknoten | optional | für Lungenkrebs nicht relevant |
| 6.11 | Befund (Freitext; im Schema Pathologie/Befundtext) | optional | `structuredPathologyReport` (Teil 01); Bestand `diagnosticReportDocument` |
| 7.1–7.5 | Einsender | Pflicht in der Pathologiemeldung | nicht vorgeschlagen |
| 8.1–8.12, 8.17 | TNM mit Zusätzen und Auflage, UICC-Stadium | optional (cTNM, pTNM, TNM in OP und Verlauf) | `clinicalTnmClassification`, `pathologicalTnmClassification` (Teile 01, 03, 05); Bestand `tnmStage`. Schema 3.1.0 kennt TNM 9 einschließlich LV und B |
| 8.13–8.15 | L, V, Pn | optional | `lymphovascularPerineuralInvasion` (Teil 01) |
| 8.16 | S-Kategorie | optional | für Lungenkrebs nicht relevant (Hodentumor) |
| 9.1–9.3 | Weitere Klassifikationen | optional | `sclcDiseaseExtent` (Teile 03, 05; hier Standardziel); möglich auch für `stageIIIAN2Subgroup` (Teile 01, 02, 05) |
| 10.1–10.2 | Residualstatus lokal und gesamt | optional | `residualTumorClassification` (Teile 01, 02, 05) |
| 11.1–11.2 | Fernmetastasen: Lokalisation, Datum | optional (je Metastase beide Pflicht) | `distantMetastasisSite` (Teile 01, 02, 05); Zahl und Größe neu: `oligometastaticBurden` |
| 12.1 | Allgemeiner Leistungszustand (ECOG/Karnofsky) | Pflicht in Diagnose und Verlauf | Bestand `ecogPerformanceStatus`, `functionalStatus`; Kandidat `ecogPerformanceStatus` (Teile 01, 03; hier A) |
| 13.1–13.4 | OP: Intention, Datum, OPS, OPS-Version | Pflicht | `lungResectionProcedure` (Teile 01, 02, 05); Intention auch Bestand `treatmentIntent` |
| 13.5 | OP-Komplikationen | Pflicht | `postoperativeComplication` (Teil 02; hier A); Bestand `postTherapyComplication` |
| 14.1–14.2 | Strahlentherapie: Intention, Stellung zur OP | Pflicht | Bestand `treatmentIntent`; `systemicTherapySetting` (Teile 01, 02, 05; nennt die ST-Stellung mit) |
| 14.3–14.6 | Zielgebiet, Seite, Beginn, Ende | Beginn und Ende optional | `radiotherapyCourse` (Teile 01–03) |
| 14.7–14.8 | Applikationsart, Strahlenart | Applikationsart Pflicht | `radiotherapyTechnique` (Teile 02, 03, 05); Kennzeichen mit/ohne Chemotherapie bei `chemoradiotherapySequence` |
| 14.9–14.11 | Gesamtdosis, Einzeldosis, Einheit | optional | `radiotherapyDoseFractionation` (Teile 02, 05) |
| 14.12 | Boost | optional | in keinem Kandidaten als Wert vorgesehen (nur im Standardziel von `radiotherapyCourse` genannt); offen |
| 14.13 | Strahlentherapie Ende Grund | optional | `radiotherapyCourse` (Standardziel dort); Therapieabbruch siehe `systemicTherapyEndReason` |
| 15.1–15.3 | Nebenwirkungen nach CTCAE (Grad, Art, Version) | Pflicht (Grad 1–2 zusammengefasst, ab Grad 3 einzeln) | Bestand `adverseEventCtcae`, `adverseEventCtcaeGrade`; `radiationToxicity` (Teil 02) |
| 16.1–16.2 | Systemtherapie: Intention, Stellung zur OP | Pflicht | Bestand `treatmentIntent`; `systemicTherapySetting` (Teile 01, 02, 05) |
| 16.3, 16.4, 16.6 | Therapieart, Protokoll, Substanz | Therapieart Pflicht | Bestand `systemicTherapyRegimen` |
| 16.5, 16.8 | Beginn, Ende | Beginn Pflicht | `systemicTherapyPeriod` (Teile 01, 02) |
| 16.7 | Systemtherapie Ende Grund | optional | `systemicTherapyEndReason` (Teile 02, 05; hier A) |
| 17.1–17.5 | Verlauf: Datum, Gesamtbeurteilung, Primärtumor, Lymphknoten, Fernmetastasen | Datum und Gesamtbeurteilung Pflicht | Bestand `recistResponse`, `currentTumorStatus`, `restagingImagingDate`, `recurrenceOrSecondPrimary`, `ctThoraxFinding`, `brainMriFinding` |
| 18.1–18.2 | Tumorkonferenz: Datum, Typ | Pflicht | `tumorBoardPresentation` (Teile 01, 02, 03, 05); Bestand `tumorBoardDecision` |
| 19.1 | Therapieempfehlung Typ | Pflicht, wenn Empfehlung gemeldet | `tumorBoardTherapyRecommendation` (Teil 01) |
| 19.2 | Abweichung auf Wunsch der Patient:in | Pflicht, wenn Empfehlung gemeldet | `tumorBoardGuidelineDeviation` (Teile 01–03); neu: `tumorBoardRecommendationDeviation` |
| 20.1 | Sterbedatum | Pflicht | `dateOfDeath` (Teil 04; hier A) |
| 20.2–20.4 | Tod tumorbedingt, Todesursache ICD, Version | tumorbedingt Pflicht, Ursache optional | neu: `causeOfDeath` |
| 21.1 | Anmerkung | optional | nicht vorgeschlagen (Freitext) |
| 22.1 | Operateur | optional | nicht vorgeschlagen (Angabe über Behandelnde; laut Feldseite abhängig von Landesrecht) |
| 23.1–23.2 | Genetische Variante: Name, Ausprägung | optional | `driverAlterationFinding` (Teile 01, 02, 05); Bestand `molecularResistanceFinding`, `molecularRetestingCtdna` |
| 24.1–24.2 | Studienteilnahme: Status, Datum | optional | `clinicalTrialParticipation` (Teile 02, 03, 05; hier A) |
| 25.1–25.3 (S) | Kontakt Sozialdienst | optional | neu: `socialServiceCounselling` (ergänzt Bestand `rehabilitationAndSocialCounselling`) |
| 25.1–25.3 (PS) | Kontakt psychoonkologische Beratung | optional | Bestand `psychoOncologyReferral` |

Das Schema erlaubt außerdem registerspezifische Zusatzangaben (Menge_Zusatzitem); sie sind nicht bundeseinheitlich und hier nicht ausgewertet.

## Anhang B: oBDS-Neufassung (Druckansicht, noch nicht in Kraft)

Als „(Neu)“ oder „(aktualisiert)“ markierte, für Lungenkrebs relevante Angaben der Änderungsansicht (drucksatz_diff; gleiche Feldinhalte in der Druckansicht); keines davon steht im XML-Schema 3.1.0.

| Feld (Neufassung) | Inhalt | Bezug |
|---|---|---|
| 8.18 | Ausdehnung: maximaler Durchmesser des invasiven Tumors in mm | `pathologicalTumorSize` (Teil 01) |
| 13.6 | Art des Eingriffs (elektiv, Notfall) | `surgeryUrgency` (neu, C) |
| 14.7, 14.8 | Applikationsart u. a. mit IMRT/VMAT, stereotaktisch mit Chemotherapie; nuklearmedizinische Therapie | `radiotherapyTechnique`, `chemoradiotherapySequence` |
| 23.1–23.6 | Gensymbol nach HGNC, Art der Veränderung (u. a. Fusion, Amplifikation, Expression, nicht untersucht), Analysemethode, HGVS, Exon, Untersuchungsdatum | `molecularPathologyTesting`, `driverAlterationFinding` |
| 25.1 | Weitere Werte: F = Familienanamnese, B = Empfehlung zur Vitamin-B12-Substitution im Arztbrief, G = Angebot zur genetischen Testung | F: `familyHistoryOfCancer` (Teile 01, 05); B und G: kein Kandidat (Begründung in der Druckansicht nicht genannt) |
| 26.1–26.2 | PD-L1 Score und Bestimmungsmethode (CPS, TPS, IC) | `pdl1TumorProportionScore`, `pdl1ImmuneCellScore` (Teil 01) |

Auffällig: In der Druckansicht fehlt in der Gruppe Histologie das Feld Grading; die folgenden Felder sind um eine Nummer verschoben. Ob das ein Darstellungsfehler ist, ist nicht geklärt.

## Anhang C: DKG-Kennzahlen Lunge (Datenblatt 2026, Änderungen der Vorschau 2027)

| KN | Kennzahl | Sollvorgabe 2026 | Benötigte Angaben (Bestand / Kandidat) |
|---|---|---|---|
| 1a | Primärfälle | ≥ 200 | `centreCaseStatus`, `cancerDiagnosis`, `diagnosisConfirmationMethod` |
| 1b (2027: 1b, 1c) | Neu aufgetretenes Rezidiv und/oder Fernmetastasen; 2027: 1b „neu aufgetretenes Lokalrezidiv und/oder Fernmetastasen“, dazu neu 1c „neu aufgetretene Fernmetastasen“ | keine | `recurrenceOrSecondPrimary`, `distantMetastasisSite` |
| 2a | Prätherapeutische Tumorkonferenz | ≥ 90 % | `tumorBoardPresentation` |
| 2b | Tumorkonferenz bei neuem Rezidiv/Fernmetastasen | ≥ 90 % | `tumorBoardPresentation`, `recurrenceOrSecondPrimary` |
| 3 | Postoperative Tumorkonferenz Stadium IB–IIIB | ≥ 90 % | `tumorBoardPresentation`, `lungResectionProcedure`, TNM-Kandidaten |
| 4 | Abschließender Tumorkonferenzbeschluss bis Therapiebeginn ≤ 14 Tage | keine | abgeleitet: Datum aus `tumorBoardPresentation`, Beginn der ersten Therapie aus `lungResectionProcedure`, `radiotherapyCourse`, `systemicTherapyPeriod` |
| 5 | Psychoonkologisches Distress-Screening | ≥ 65 % | `psychosocialDistressScreening`; ab 2027 Stellvertreter für `oncologicalBaselineScreening` |
| 6 | Beratung Sozialdienst | keine | `socialServiceCounselling` |
| 7 | Anteil Studienpatient:innen | ≥ 5 % | `clinicalTrialParticipation` |
| 8a, 8b, 9 | Flexible Bronchoskopien, EBUS-TBNA, interventionelle Bronchoskopien je Leistungserbringer | ≥ 500, ≥ 50, ≥ 10 | Leistungszahlen je Einrichtung, kein Kandidat; patientenbezogen `tissueSamplingProcedure` (Teile 01, 05), `interventionalSymptomProcedure` (Teile 03, 05) |
| 10 | FDG-PET/CT zum Staging (NSCLC IB–IIIB) | keine | `stagingPetCt` |
| 11a, 11b | Anatomische Lungenresektionen | 11b: ≥ 75 | `lungResectionProcedure` |
| 12 | Broncho-/angioplastische Operationen zu Pneumonektomien | keine | `lungResectionProcedure` (OPS-Liste im Datenblatt) |
| 13 | VATS/RATS | keine | `lungResectionProcedure` (Zugangsweg) |
| 14 | 30-Tage-Letalität nach Resektion | ≤ 5 % | abgeleitet: `lungResectionProcedure` und `dateOfDeath`; `postoperativeComplication` |
| 15 | Bronchusstumpf-/Anastomoseninsuffizienz | ≤ 5 % | `postoperativeComplication` |
| 16, 17 | Lokale R0-Resektion Stadium IA–IIB bzw. IIIA/B | ≥ 95 % bzw. ≥ 85 % | `residualTumorClassification`, TNM-Kandidaten |
| 18 | Thorakale Bestrahlungen | ≥ 50 | Leistungszahl je Einrichtung; patientenbezogen `radiotherapyCourse` |
| 19 | Stereotaktische Strahlentherapie bei Inoperabilität (2027: nur N0) | keine | `radiotherapyTechnique`, `tumorBoardTherapyRecommendation` (Teil 01) |
| 20 | Pathologische Begutachtungen | ≥ 200 | Leistungszahl je Einrichtung, kein Kandidat |
| 21 | Neoadjuvante oder perioperative Systemtherapie IIB–IIIA | keine | `systemicTherapySetting`, TNM-Kandidaten |
| 22 | Radiochemotherapie IIIA4/IIIB/IIIC, ECOG 0/1 (2027: „mit klarer Inoperabilität“, optional) | ≥ 25 % | `chemoradiotherapySequence`, `stageIIIAN2Subgroup`, `ecogPerformanceStatus`, `operabilityAssessment` |
| 23 | Durvalumab nach definitiver Radiochemotherapie, PD-L1 ≥ 1 % (2027: ohne typische EGFR-Mutation) | keine | `systemicTherapySetting`, `systemicTherapyRegimen`, `responseAfterChemoradiotherapy` (Teile 01, 02, 03, 05), `pdl1TumorProportionScore`, `driverAlterationFinding` |
| 24 (2027: 24a, 24b) | Molekularpathologie NSCLC Stadium IV; 24b erweitertes Panel (optional, ab 2028 Pflicht) | ≥ 75 % | `molecularPathologyTesting` |
| 25 | EGFR-Testung bei kurativer Resektion IB–IIIA (2027: auch ALK, bis IIIB) | keine | `molecularPathologyTesting`, `lungResectionProcedure`, `residualTumorClassification` |
| 26 | Radiochemotherapie SCLC IIB–IIIC, ECOG 0/1 | keine | `chemoradiotherapySequence`, `ecogPerformanceStatus`, Bestand `tumorHistology` |
| 27 | PCI bei SCLC Limited Disease mit Remission | keine | Bestand `prophylacticCranialIrradiationStatus`, `responseAfterChemoradiotherapy` |
| 28 | Chemo-Immuntherapie SCLC Stadium IV (2027: auch PD-1-Antikörper) | keine | Bestand `systemicTherapyRegimen` |
| 29 | CTCAE Grad V unter Systemtherapie | keine | Bestand `adverseEventCtcaeGrade` |
| 30 | Symptomerfassung mit MIDOS oder IPOS | keine | `palliativeNeedsAssessment` (Teil 04) |
| 31 | PD-L1-Testung vor Radiochemotherapie, Stadium III | ≥ 75 % | `pdl1TumorProportionScore` (Datum vor Beginn) |
| 32 | PD-L1-Testung Stadium IV | ≥ 75 % | `pdl1TumorProportionScore` |

**Matrix Ergebnisqualität (Pflicht für Lungenkrebszentren):** je Diagnosejahr Primärfälle nach UICC-Stadium (pathologisch, sonst klinisch), Patient:innen im Follow-up mit Datenquelle (Krebsregister oder Zentrum), tumorfrei ohne/mit Ereignis, nicht tumorfrei ohne/mit Progress, tumorbedingt bzw. nicht tumorbedingt verstorben; DFS und OAS optional. Benötigt: `vitalStatus`, `causeOfDeath`, `dateOfDeath`, `recurrenceOrSecondPrimary`, Bestand `currentTumorStatus`, `localTherapyCompletionDate` (Teil 03), TNM-Kandidaten. **TNM-Auflage:** Erhebungsbogen und Datenblatt 2026 beruhen auf TNM 8 (2017), die Vorschau 2027 auf TNM 9 (2025).

## Anhang D: Weitere Anforderungen des Erhebungsbogens 2026 ohne eigenen Kandidaten

- **Strukturmerkmale** (Qualifikation, Fallzahlen je Behandler, Qualitätszirkel, Morbiditätskonferenzen, Wartezeiten, Patientenbefragung alle 3 Jahre, Einweiserbefragung, Kooperationsverträge): keine Angaben je Patient:in, daher keine Kandidaten.
- **Patient-reported outcome measures (EB 10.5):** Das EB fragt nur, welche PROM-Systeme genutzt werden; Bestand `patientReportedSymptomWeb`, `qolEortcQlqC30`.
- **Toxizitätsbeurteilung und supportive Maßnahmen (EB 6.2.5, 6.2.10.a):** „patientenbezogen zu dokumentieren“; abgedeckt durch Bestand `adverseEventCtcae` und die Supportiv-Kandidaten der Teile 03 und 05.
- **Tabakentwöhnung (EB 1.9.2):** Angebot mit „dokumentierten Motivationsgesprächen“; Bestand `tobaccoCessationCounselling` (followup). Fundstelle beim nächsten Abgleich nachtragen.
- **Mesotheliom (Primärfall, Meldung an den Unfallversicherungsträger):** außerhalb des Lungenkarzinoms; Bezug zu `occupationalDiseaseSuspicionReport` (Teil 01).
- **Pathologie-Templates der DKG (15.04.2024):** beruhen auf der S3-Leitlinie 3.0 und sind durch die Templates der Version 5.1 überholt, die Teil 01 ausgewertet hat; keine zusätzlichen Angaben.
- **Abgleich Zentrum – § 65c-Register (EB 10.9.2, FAQ):** Prozess, kein Datenelement.

## Anhang E: Meldeanlässe

| Meldeanlass | SächsKRegG § 2 Abs. 3 | Meldevergütung § 2 (Mindestinhalt) | oBDS-Meldung | Elemente |
|---|---|---|---|---|
| Diagnose nach hinreichender Sicherung | Nr. 1 | a) Diagnose: ICD-10, Diagnosedatum, Hauptlokalisation, klinisches Stadium | Diagnose | `cancerDiagnosis`, `tumorLocalisation`, `clinicalTnmClassification`, `diagnosisConfirmationMethod`, `ecogPerformanceStatus` |
| Histologischer, zytologischer oder labortechnischer Befund | Nr. 2 | d) Befund: Histologiedatum, Diagnose, Grading, pTNM | Pathologie | `tumorHistology`, `histologicGrade`, `pathologicalTnmClassification`, `pathologyReportDate` |
| Beginn und Abschluss der Systemtherapie | Nr. 3 | c) cc) Beginn, Substanz, Intention | SYST (behandlungsbeginn, behandlungsende) | `systemicTherapyRegimen`, `systemicTherapyPeriod`, `systemicTherapySetting`, `systemicTherapyEndReason` |
| Abschluss der Operation bzw. Strahlentherapie | Nr. 4 | c) aa) OP-Datum, Prozedur; bb) Beginn, Zielgebiet, Intention | OP; ST (behandlungsbeginn, behandlungsende) | `lungResectionProcedure`, `radiotherapyCourse`, `postoperativeComplication`, `residualTumorClassification` |
| Therapierelevante Verlaufsänderung | Nr. 5 | b) Verlauf: Untersuchungsdatum, Anlass, Gesamtbeurteilung | Verlauf (statusaenderung) | `recistResponse`, `currentTumorStatus`, `recurrenceOrSecondPrimary` |
| Kalenderjährliche Nachsorgeuntersuchung | Nr. 6 (Sachsen) | b) Verlauf | Verlauf (vermutlich statusmeldung) | wie Nr. 5; `vitalStatus` |
| Tod | Nr. 7 | keine eigene Meldungsart | Tod | `dateOfDeath`, `causeOfDeath` |
| Tumorkonferenz | – (kein eigener Anlass im SächsKRegG) | – | Tumorkonferenz | `tumorBoardPresentation`, `tumorBoardTherapyRecommendation`, `tumorBoardRecommendationDeviation` |

Frist in Sachsen: vier Wochen ab Vorliegen des Meldeanlasses (§ 7 Abs. 1). Andere Länder wurden nicht geprüft.

## Anhang F: MII KDS Onkologie 2026.0.3 – Profile ohne Gegenstück im Bestand

Im Bestand genannt sind: Diagnose Primärtumor, Frühere Tumorerkrankung, Histologie ICD-O-3, Specimen, TNM-Klassifikation und T-Kategorie (bei `tnmStage`), Fernmetastasen, ECOG und Karnofsky, Operation (mit Intention), Strahlentherapie, Systemische Therapie (mit Medikation), Nebenwirkung (mit CTCAE-Version), Verlauf, Tumorkonferenz und Genetische Variante. Lungenrelevante Profile ohne Gegenstück im Bestand:

| Profil / Extension | Gegenstück unter den Kandidaten |
|---|---|
| TNM-Einzelprofile N, M, y, r, a, m; Extension c/p-Präfix, ITC- und SN-Suffix (TNM-Klassifikation und T-Kategorie nennt `tnmStage`) | `clinicalTnmClassification`, `pathologicalTnmClassification` (Teile 01, 03, 05) |
| mii-pr-onko-tnm-l-, -v-, -pn-kategorie | `lymphovascularPerineuralInvasion` (Teil 01) |
| mii-pr-onko-grading | `histologicGrade` (Teile 01, 05) |
| mii-pr-onko-residualstatus | `residualTumorClassification` (Teile 01, 02, 05) |
| mii-pr-onko-anzahl-untersuchte- / -befallene-lymphknoten | `examinedAndInvolvedLymphNodes` (Teil 01) |
| mii-pr-onko-tumorgroesse | `pathologicalTumorSize` (Teil 01) |
| mii-pr-onko-befund (Specimen nennt der Bestand bei `tumorHistology`) | `structuredPathologyReport`, `pathologySpecimen` (Teil 01) |
| mii-pr-onko-therapieempfehlung-operation, -medikation, -kombinationstherapie | `tumorBoardTherapyRecommendation` (Teil 01) |
| mii-pr-onko-studienteilnahme | `clinicalTrialParticipation` (Teile 02, 03, 05; hier A) |
| mii-pr-onko-tod | `dateOfDeath` (Teil 04), `causeOfDeath` (neu) |
| mii-pr-onko-weitere-klassifikationen | `sclcDiseaseExtent` (Teile 03, 05) |
| mii-ex-onko-operation-urgency | `surgeryUrgency` (neu) |
| mii-pr-onko-liste-evidenz-erstdiagnose | technische Liste der Befunde zur Erstdiagnose; kein Datenelement |
| mii-pr-onko-asa-klassifikation | ASA ist im oBDS Teil des Moduls Darm; für Lunge nicht vorgeschlagen |
| LogicalModel „Modellvorhaben Genomsequenzierung Onkologie“ | Angaben zu Vordiagnostik, molekularen Vorbefunden und Vortherapien; abgedeckt durch `molecularPathologyTesting`, `driverAlterationFinding`, `systemicTherapyRegimen`; Teilnahme am Modellvorhaben nicht als Kandidat vorgeschlagen |

Nicht lungenrelevant: Module Mamma, Kolorektal, Prostata, Melanom; Nuklearmedizin-Bestrahlung; TNM S-Kategorie.

## Anhang G: ZfKD, BKRG und „Krebs in Deutschland“

- **BKRG § 5 Abs. 1** (Lieferung der Landesregister an das ZfKD): Person (Geschlecht, Monat/Jahr der Geburt, Gemeindeschlüssel), Diagnose (ICD, Monat/Jahr, Histologie, Grading, Lymphknoten, Lokalisation mit Seite, Art der Diagnosesicherung, TNM), Therapie (OP, Strahlen- und Systemtherapie mit Tagen ab Diagnose), Verlauf (Rezidiv, Remission, Metastasen), Sterbefall (Monat/Jahr, Todesursachen, Tage ab Diagnose). Alles ist aus oBDS-Feldern ableitbar; neu nur `causeOfDeath`.
- **ZfKD-Lieferschema oBDS_v3.0.4_RKI:** zusätzlich Vitalstatus mit Datum, Grundleiden, Kennzeichen DCN (Fall nur über den Totenschein bekannt) und abgeleitete Tageszahlen. Daraus: `vitalStatus`. DCN ist ein Registermerkmal, kein Kandidat.
- **„Krebs in Deutschland für 2021–2023“ (erschienen 12/2025):** Auswertung von Inzidenz, Mortalität, Überleben, Stadien- und Histologieverteilung; kein zusätzlicher Feldbedarf. Die GEKID wird als Herausgeber nicht mehr genannt; die RKI-Meldung nennt das Deutsche Krebsregister e.V. (DKR) und das ZfKD.

## Anhang H: nNGM

- Die nNGM-Datenbank-Plattform (NDP) ist seit April 2022 produktiv. Erfasst werden laut Webseite epidemiologische, klinische (Therapien) und molekularpathologische (Diagnostik) Daten, Off-Label-Therapien sowie Therapien und Nachsorge; ein Patientenportal für ePROs ist in Entwicklung.
- Eine Feldliste ist nicht veröffentlicht. Folgen für den Katalog: `genomicNetworkEnrolment` (C) und eine neue Fundstelle für `offLabelUse`. Molekulare Testung und Ergebnisse sind durch die Kandidaten der Teile 01, 02 und 05 abgedeckt.

## Offene Punkte

1. **Abrufdatum:** Der Auftrag nennt als Abrufdatum 2026-12-03. Die Quellen wurden am 2026-12-04 gelesen; Dateien eines abgebrochenen Laufs vom Vortag waren unverändert. In den Fundstellen steht deshalb 2026-12-04.
2. **Widerspruch zum Modul Lunge:** basisdatensatz.de sagt, alle Leitlinien-QI seien abbildbar; die Rechenregeln der Plattform § 65c (Stand 02.06.2025, S3-Leitlinie 4.0) nennen nicht berechenbare QI. Für die aktuellen 15 QI der S3-Leitlinie 5.1 gibt es dort noch keine Rechenregeln. Klärung mit der AG Daten oder der Plattform § 65c.
3. **oBDS-Neufassung:** Ob Druck- und Änderungsansicht genau die am 02.11.2026 an das BMG übermittelte Fassung zeigen, ist nicht bestätigt (Kopfzeile noch „Neufassung 2021“; in der Gruppe Histologie fehlt das Grading). Nach der Veröffentlichung im Bundesanzeiger Standardziele nachziehen: PD-L1, Genetik (HGVS, Exon, Methode), Art des Eingriffs, Ausdehnung, Familienanamnese.
4. **Registerprozess im Katalog?** `cancerRegistryNotification`, `cancerRegistryPatientInformation` und `centreCaseStatus` sind Prozess- und Zertifizierungsangaben. Zu entscheiden: aufnehmen, eigener Abschnitt oder nur als Mapping.
5. **Landesrecht:** Nur das sächsische Krebsregistergesetz wurde gelesen. Meldeanlässe, Fristen und Widerspruchsregeln anderer Länder können abweichen.
6. **DKG-Vorschau 2027:** Erhebungsbogen, Datenblatt und FAQ 2027 sind noch nicht final. `oncologicalBaselineScreening` (A) und die Änderungen an den Kennzahlen 1c, 19, 22–25, 28 nach Erscheinen der finalen Fassung prüfen. Die organübergreifenden Erhebungsbögen Pathologie und Radioonkologie wurden nicht gelesen.
7. **TNM-Auflage:** Datenblatt 2026 nach TNM 8, Vorschau 2027 und S3-Leitlinie nach TNM 9. Für stadienbezogene Nenner muss die Auflage je Fall vorliegen (oBDS 8.2).
8. **Phasen (G1):** `socialServiceCounselling`, `palliativeNeedsAssessment`, `recurrenceOrSecondPrimary` und `ecogPerformanceStatus` gelten nach den Kennzahlen ab der Diagnose; die Bestandselemente liegen in followup, palliative oder surveillance.
9. **Abgeleitete Kennzahlen:** Für Kennzahl 4 (Zeit bis Therapiebeginn) wäre ein Element „Beginn der ersten tumorspezifischen Therapie“ möglich; vorgeschlagen ist es nicht.
10. **nNGM:** Feldliste beim nNGM oder einem Netzwerkzentrum anfragen, falls der Katalog die NDP bedienen soll.
11. **ZfKD-Dokumentation:** Gelesen wurden Schema und Beschreibung des Zenodo-Datensatzes, nicht die beigefügte Dokumentation (PDF).
12. **Zentrumsfall:** `centreCaseStatus` und `certifiedCentreCare` (Teil 03) nutzen beide das oBDS-Feld 2.1. Bei der Zusammenführung entscheiden: ein Element oder zwei.
13. **Sozialdienst:** `socialServiceCounselling` überschneidet sich mit dem Bestandselement `rehabilitationAndSocialCounselling`, das oBDS 25.1–25.3 schon mappt. Eigenes Element oder nur neue Fundstelle?
14. **„Krebs in Deutschland“:** Die Ausgabennummer („15. Ausgabe“) steht weder in der RKI-Meldung noch im edoc-Eintrag; nicht bestätigt.

## Geprüfte Quellen (Abruf 2026-12-04)

| Quelle | Aktuelle Fassung | Fundstelle | Ergebnis |
|---|---|---|---|
| oBDS Feldliste 2021 und 128 Feldseiten | Basisdatensatz 2021 (BAnz AT 12.07.2021 B4) | <https://www.basisdatensatz.de/basisdatensatz> | Felder 1.1–25.3; Pflicht/optional aus dem Schema |
| oBDS XML-Schema | 3.1.0 vom 14.10.2026 (Annahme durch die Register geplant ab 01.04.2027) | <https://basisdatensatz.de/xml/oBDS_v3.1.0.xsd> | identisch mit dem Abruf vom 2026-12-03 |
| oBDS Seiten „Module“, „Aktuelles“, „XML Schnittstelle“, Druckansicht und Änderungsansicht | Abruf 2026-12-04; Neufassung am 02.11.2026 an das BMG übermittelt | <https://www.basisdatensatz.de/module>, <https://www.basisdatensatz.de/aktuell.php>, <https://www.basisdatensatz.de/drucksatz>, <https://www.basisdatensatz.de/drucksatz_diff> | kein Modul Lunge; neue Felder der Neufassung |
| § 65c SGB V | geltende Fassung laut gesetze-im-internet.de | <https://www.gesetze-im-internet.de/sgb_5/__65c.html> | keine Meldeanlässe im Bundesrecht |
| Krebsregister-Meldevergütung-Vereinbarung | vom 09.01.2024, in Kraft seit 01.02.2024; kündbar frühestens zum 31.12.2027 | <https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung/qualitaetssicherung/klinische-krebsregister/2024-01-09-krebsregister-meldeverguetung-vb.pdf> | vier Meldungsarten mit Mindestinhalt |
| Sächsisches Krebsregistergesetz | vom 13.06.2024, gültig ab 29.06.2024 | <https://www.revosax.sachsen.de/vorschrift/20859-Saechsisches-Krebsregistergesetz> | sieben Meldeanlässe, Frist vier Wochen, Widerspruch |
| Bundeskrebsregisterdatengesetz | zuletzt geändert 22.03.2024 | <https://www.gesetze-im-internet.de/bkrg/BJNR270700009.html> | Lieferdatensatz an das ZfKD (§ 5) |
| DKG Erhebungsbogen Lungenkrebszentren | J2, Stand 11.12.2025 (Auditjahr 2026); Vorschau K1, 17.09.2026 (Auditjahr 2027) | <https://www.krebsgesellschaft.de/unsere-themen/zertifizierung/erhebungsboegen-und-dokumente> | Anforderungen mit Dokumentationspflicht |
| DKG Datenblatt Lungenkrebszentren | J2.1, Datei vom 01.09.2025; Vorschau K1.1, 16.09.2026 | wie oben | 36 Kennzahlen, Basisdaten, Matrix Ergebnisqualität |
| DKG FAQ Lungenkrebszentren | 27.11.2025; Vorschau 16.10.2026 | wie oben | Definition Therapieabbruch, Kennzahl 4 |
| DKG Templates Pathologiebericht Lungenkarzinom | 15.04.2024 (nach S3-Leitlinie 3.0) | wie oben | durch Teil 01 (Version 5.1) abgedeckt |
| MII KDS Modul Onkologie | 2026.0.3 („latest“), daneben 2027.0.0-ballot.1 | <https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.onkologie> | Profile und Extensions geprüft |
| Plattform § 65c, Rechenregeln Lungenkarzinom | Seitenstand 02.06.2025 (S3-Leitlinie 4.0) | <https://plattform65c.atlassian.net/wiki/spaces/LLQI/pages/132513940/Lungenkarzinom> | Berechenbarkeit der QI aus dem oBDS |
| ZfKD Lieferschema | oBDS_v3.0.4_RKI vom 26.05.2026, DOI 10.5281/zenodo.20397623 | <https://zenodo.org/records/20397623> | Vitalstatus, Todesursachen |
| Krebs in Deutschland | Ausgabe für 2021–2023, erschienen 12/2025 (RKI-Meldung 16.12.2025; Ausgabennummer nicht bestätigt) | <https://www.rki.de/DE/Aktuelles/Neuigkeiten-und-Presse/Meldungen-PM/Meldungen/2025-12-16_Krebs-in-D.html> | kein zusätzlicher Feldbedarf |
| nNGM Datenbank-Plattform | Webseite, zuletzt geändert 19.10.2026 | <https://nngm.de/ueber-das-nngm/nngm-datenbank-plattform-ndp/> | keine Feldliste veröffentlicht |

## Änderungen der Gegenprüfung

Gegenprüfung am 2026-12-04. Alle Quellen wurden neu von den Seiten der Herausgeber geladen (DKG-Dokumente, oBDS-Feldseiten, XML-Schema, Druck- und Änderungsansicht, Bundesanzeiger-PDF, SächsKRegG, BKRG, § 65c SGB V, Meldevergütung, Plattform § 65c über die Confluence-Schnittstelle, MII-Paket 2026.0.3, nNGM, RKI, Zenodo). Nur das ZfKD-Schema (Zenodo sperrte weitere Abrufe) stammt aus dem Lauf vom selben Tag; seine MD5-Prüfsumme stimmt mit der Angabe im Zenodo-Datensatz überein. Alle 95 Zitate wurden maschinell gegen die Textfassung geprüft; vier Zitate aus den Vorschau-PDFs 2027 brechen dort über Seiten oder Spalten um und wurden von Hand im Seitenlayout bestätigt.

**Bestätigt:** alle Fassungen und Daten im Kopf (oBDS 2021 = BAnz AT 12.07.2021 B4; XSD 3.1.0 vom 14.10.2026; DKG J2 11.12.2025, J2.1, FAQ 27.11.2025, K1 17.09.2026, K1.1, FAQ 16.10.2026; SächsKRegG gültig ab 29.06.2024; Meldevergütung vom 09.01.2024; BKRG zuletzt geändert 22.03.2024; Plattform § 65c Seitenversion 12 vom 02.06.2025; MII 2026.0.3 „latest“; ZfKD oBDS_v3.0.4_RKI vom 26.05.2026; nNGM 19.10.2026). Alle 15 oBDS-Feldnummern der Fundstellen, alle 36 Kennzahlen und Sollvorgaben des Datenblatts 2026, die Kapitelnummern des Erhebungsbogens, die XSD-Elemente und Kardinalitäten der Standardziele (außer den unten korrigierten), die MII-Profile, die QI-Angaben der Plattform § 65c, die Teile-Angaben gegen `kandidaten.json` (außer Nr. 32). Die 16 neuen Kandidaten sind laut `scripts/check-duplicates.py` alle EIGENSTÄNDIG gegen den Bestand.

**Korrigiert (in .md und .json):**

1. Nr. 1 und 46, Meldevergütung: Seite 3 statt Seite 2.
2. Nr. 5 und 37, BKRG: Die fehlenden Leerzeichen nach den Kommas waren ein Fehler der Textumwandlung; im Gesetz ist die Aufzählung eine Liste. Zitate mit Leerzeichen, Hinweis berichtigt.
3. Nr. 16, `surgeryUrgency`: ArtEingriff steht im XSD 3.1.0 unter Modul_Darm, nicht unter Modul_Allgemein.
4. Nr. 16, 24, 29, 30, oBDS-Neufassung: Die Druckansicht markiert die neuen Felder nicht; das tut die Änderungsansicht („(Neu)“). Beide Ansichten tragen im Kopf „Neufassung 2021“. Fassung, Fundstelle und Kopf des Dokuments entsprechend angepasst.
5. Nr. 5, `causeOfDeath`: Todesursache_ICD ist 1..n innerhalb der optionalen Menge_Todesursachen; MII-Profil genauer beschrieben (value = Todesursache, interpretation = tumorbedingt).
6. Nr. 4, `vitalStatus`: Die ZfKD-Datumsgenauigkeit ist T, M oder V (Schätzung), nicht „jahresgenau“; die Werte lebt/verstorben/unbekannt als Vorschlag gekennzeichnet.
7. Nr. 37, `diagnosisConfirmationMethod`: Die Werte 6 und 7 sind im XSD 3.1.0 noch erlaubt, nur als veraltet markiert.
8. Nr. 32, `stageIIIAN2Subgroup`: auch Kandidat in den Teilen 02 und 05, nicht nur 01 (auch in Anhang A).
9. Grad der Fundstellen: EB 1.2.1.a (Nr. 3), 1.7.5.b (Nr. 19) und 1.2.6.a (Nr. 42) sind Definitionen, keine Dokumentationspflicht; EB 9.1 zu MIDOS/IPOS (Nr. 34) sagt „erforderlich“, nicht „zu dokumentieren“; oBDS 19.2 (Nr. 12) ist nur Pflicht, wenn eine Therapieempfehlung gemeldet wird. Die Prioritäten ändern sich dadurch nicht, weil sie auf anderen Fundstellen (Kennzahlen) beruhen.
10. Nr. 8, `dischargeConversation`: EB 1.6.4 verlangt das Gespräch mit Kurzdokumentation, sagt aber nicht „ist zu dokumentieren“. Neue Fundstelle EB 2.1.8 („Pat.bezogen … zu dokumentieren“) trägt die Priorität A.
11. Anhang C, Kennzahl 1b 2027: nicht „getrennt“; 1b umfasst weiter Lokalrezidiv und/oder Fernmetastasen, 1c kommt für Fernmetastasen allein hinzu.
12. „Krebs in Deutschland“: Ausgabennummer „15.“ nicht bestätigt; ersetzt durch „für 2021–2023, erschienen 12/2025“.

**Ergänzte Hinweise:** Nr. 2 (verwandter Screening-Entwurf `screeningDataUseConsent`), Nr. 3 (Überschneidung mit `certifiedCentreCare`, Teil 03), Nr. 14 (Alternative: nur Fundstelle beim Bestandselement), Nr. 31 (in `kandidaten.json` Priorität A; B gilt nur für diese Fundstelle). Offene Punkte 12–14 neu.

**Nicht geändert:** Abrufdatum 2026-12-04 statt 2026-12-03 (die Quellen wurden am 4. gelesen; siehe Offener Punkt 1). Keine Kandidaten entfernt oder zusammengelegt: Alle 46 sind Datenelemente in der Körnung des Katalogs; Nr. 6 (`oligometastaticBurden`), Nr. 11 (`pathologyReportDate`) und Nr. 14 können bei der Zusammenführung in verwandten Kandidaten bzw. im Bestandselement aufgehen (siehe Hinweise). Zahlen: 46 Kandidaten (neu aus diesem Teil 16), Bezug neu 30 / ergänzt 12 / vorhanden 4, Priorität A 35 / B 9 / C 2.
