# Quellen-Extraktion 05: Onkopedia NSCLC und SCLC — Kandidaten für Datenelemente (2026-12-03)

> **Momentaufnahme (datiert, unveränderlich):** 2026-12-03. Am selben Tag gegengeprüft und korrigiert; was sich geändert hat, steht am Ende unter „Änderungen der Gegenprüfung“.
>
> **Auftrag der Maintainer:in (2026-12-03):** „Extrahiere aus folgenden Dokumenten die für die Lungenkrebsversorgung relevanten Datenelemente und überführe sie in den Katalog – recherchiere ggf. nach aktuellen Leitlinien und Informationsquellen, die zur Lungenkrebsversorgung hinzugezogen werden: … Onkopedia kleinzelliges / nicht-kleinzelliges Lungenkarzinom …“ Dieser Schritt findet und belegt nur Kandidaten.
>
> **Quellen und Stand:**
> - Onkopedia-Leitlinie „Lungenkarzinom, nicht-kleinzellig (NSCLC)“ (DGHO), **Stand April 2025**; auf der Seite als „aktuell gültige Version“ ausgewiesen. Der Katalog nennt denselben Stand: keine Abweichung. Druckfassung (PDF): 87 gezählte Seiten, erzeugt am 2026-03-31, trägt „Stand: April 2025“.
> - Onkopedia-Leitlinie „Lungenkarzinom, kleinzellig (SCLC)“ (DGHO), **Stand August 2026**; auf der Seite als „aktuell gültige Version“ ausgewiesen. Der Katalog nennt denselben Stand: keine Abweichung. Druckfassung (PDF): 53 gezählte Seiten, erzeugt am 2026-11-12, trägt „Stand: August 2026“. Letzte archivierte Fassung: Stand September 2025.
> - Adressen: <https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html> und <https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html>, Abruf 2026-12-03. Die Druckfassung ist auf beiden Seiten unter „Druckfassung“ verlinkt.
> - Die Gegenprüfung hat beide Seiten und beide Druckfassungen am 2026-12-03 selbst abgerufen. Stand und Vermerk „aktuell gültige Version“ sind bestätigt.
>
> **Leseweg:** HTML-Fassung auf onkopedia.com, Seitentext kapitelweise ausgelesen. Die Fundstellen nennen Kapitel, Tabelle, Abbildung oder Fußnote. Die Gegenprüfung hat die Seitenzahlen aus der Druckfassung ergänzt („Druckfassung S. …“ ist die gedruckte Seitenzahl am Seitenfuß) und die Bildtexte der Algorithmus-Abbildungen gelesen. Wie die Pfade in den Abbildungen verlaufen, wurde nicht ausgewertet. Nicht oder nur per Stichwortsuche gelesen: Epidemiologie und Pathogenese, die Kapitel zu den Einzelsubstanzen (NSCLC 6.2.3.x, SCLC 8.3.1.x außer Tarlatamab), SCLC Kap. 7, Literatur, Therapieprotokolle, Zulassungsstatus, „Änderungen gegenüber Vorversion“.
>
> **Zitate:** Jedes Zitat ist wörtlich, höchstens 300 Zeichen, Auslassungen mit „…“. In Tabellen und Abbildungen stehen die Teilstücke in verschiedenen Zellen oder Feldern. Schreibfehler der Quelle sind übernommen. Autor und Gegenprüfung haben jedes Teilstück unabhängig voneinander maschinell gegen den Seitentext geprüft: alle gefunden, alle im genannten Kapitel, alle auch in der Druckfassung.
>
> **Empfehlungsgrade:** Onkopedia vergibt weder Empfehlungsgrade noch Evidenzlevel. Im Feld „Grad“ steht deshalb „keine“, ergänzt um den Wortlaut der Quelle („soll“, „sollte“, „empfohlen“, Tabelle, Text).
>
> **Standards:** Genannt sind nur Ziele, deren Name am 2026-12-03 gesehen wurde. mCODE STU4 (Paket hl7.fhir.us.mcode 4.0.0) ist laut hl7.org die aktuell veröffentlichte Fassung und entspricht dem Katalog. Für den MII-Kerndatensatz Modul Onkologie hatte der Autor den Leitfaden v2025 benutzt; der Katalog nennt Paket 2026.0.3, und das ist laut Paketverzeichnis auch die neueste freigegebene Fassung (daneben eine Kommentierungsfassung 2027.0.0). Die Gegenprüfung hat deshalb alle MII-Ziele durch die Profilnamen aus Paket 2026.0.3 ersetzt. Geprüft ist jeweils nur, dass Profil, Erweiterung oder Werteliste so heißen; die Passung im Einzelnen ist nicht geprüft. Feldnummern des oBDS wurden nicht geprüft und fehlen deshalb.
>
> **Wertelisten:** Wo die Quelle keine Liste nennt, sind die Ausprägungen ein Vorschlag. Das steht dann im Feld „Werte / Einheit“.
>
> **Sensibel:** „ja“ bei Angaben mit erhöhtem Schutzbedarf über die übliche Behandlungsdokumentation hinaus (genetische Daten, HIV, Familienplanung, Angaben über Verwandte).
>
> **KI-Unterstützung:** Claude Code (Fable 5.2) mit KI-Sub-Agenten, Extraktion und Gegenprüfung in getrennten Läufen. Keine Person hat die Inhalte bisher geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Status:** Kandidaten, nicht fachlich geprüft, keine Aufnahme ohne Freigabe je Element (AGENTS.md Regel 1). Am Katalog wurde nichts geändert.

## Kurzfassung

- **64 Kandidaten** (vor der Gegenprüfung 69). Bezug zum Katalog: 50 neu, 11 ergänzen ein vorhandenes Element, 3 sind schon vorhanden.
- **Nach Abschnitt:** diagnostik-staging 17, pathologie-molekular 8, tumorboard-therapieentscheidung 7, operation 8, strahlentherapie 5, systemtherapie 10, supportiv 5, palliativ 4.
- **Ohne Kandidaten:** frueherkennung, rehabilitation, nachsorge, hausarzt, register-uebergreifend. Die Kapitel zu Rehabilitation und Nachsorge sind im Katalog schon vollständig zitiert; zur hausärztlichen Sicht und zur Tumordokumentation sagt Onkopedia nichts Eigenes. Für die Früherkennung sind die Screening-Entwürfe maßgeblich.
- **Priorität:** A 0, B 54, C 10. Kein Kandidat erreicht A, weil Onkopedia keine graduierten Empfehlungen, keine Qualitätsindikatoren und keine Pflichtfelder kennt. Wo Onkopedia „soll“ oder „unverzichtbar“ schreibt, steht das im Block; diese Kandidaten können auf A steigen, wenn S3-Leitlinie oder Register sie verlangen.
- **Herkunft:** 34 nur aus der NSCLC-Leitlinie, 7 nur aus der SCLC-Leitlinie, 23 aus beiden. 4 Kandidaten sind als sensibel markiert.
- **Schwerpunkt:** Angaben, an denen die Therapiealgorithmen der Leitlinien verzweigen: Staging-Untersuchungen, Stadien-Zusätze (Robinson, VLD/LD/ED), Biomarker (PD-L1, Treiberalterationen mit EGFR-Gruppe, immunhistochemische Marker), funktionelle Operabilität, Resektabilität, Art und Ergebnis der Operation, Bestrahlungsschema, Stellung und Ende der Systemtherapie, platinfreies Intervall, Muster des Progresses.
- **Einzige ausdrückliche Dokumentationsempfehlung:** SCLC Kap. 8.3.1.14 empfiehlt, die Begründung für einen späteren Einsatz von Tarlatamab in den Krankenunterlagen festzuhalten (Kandidat `offLabelUseJustification`).
- **Was die Quelle nicht liefert:** Grade und Evidenzlevel; Datendefinitionen, Kodes oder Wertelisten; Grenzwerte der funktionellen Operabilität (Verweis auf ERS/ESTS); Namen der Instrumente für geriatrisches Assessment und Ernährungsscreening; Angaben zu Psychoonkologie, Tabakentwöhnung, Symptomerfassung in der Palliativversorgung und Tumordokumentation.
- **Veraltet in der Quelle:** NSCLC Kap. 3.2 und die Zusammenfassung beschreiben die Früherkennung noch als geplant („Der Start ist für 2025 geplant“).
- **Widerspruch in der Quelle:** NSCLC Kap. 6.1.4.4 nennt Osimertinib nach Radiochemotherapie einen Off-Label-Einsatz, Abbildung 4 (Fußnote 7) nennt es zugelassen. Die NSCLC-Leitlinie führt außerdem UICC 8 und UICC 9 nebeneinander.

## Alle Kandidaten

| Nr | Name | Bezeichnung | Abschnitt | Priorität | Bezug zum Katalog | Fundstelle | Grad |
|--:|---|---|---|:-:|---|---|---|
| 1 | `occupationalCarcinogenExposure` | Berufliche Exposition gegenüber Lungenkarzinogenen | diagnostik-staging | C | neu | NSCLC Kap. 2.4, S. 9 | keine (Text, keine Empfehlung) |
| 2 | `familyHistoryLungCancer` | Familienanamnese Lungenkrebs | diagnostik-staging | C | neu | NSCLC Kap. 2.4, S. 9 | keine (Text, keine Empfehlung) |
| 3 | `presentingSymptomAtDiagnosis` | Symptome bei Erstdiagnose (oder Zufallsbefund) | diagnostik-staging | C | ergaenzt reasonForEncounter | NSCLC Kap. 4, S. 11 | keine (Text, keine Empfehlung) |
| 4 | `paraneoplasticSyndrome` | Paraneoplastisches Syndrom | diagnostik-staging | B | neu | SCLC Kap. 4, S. 9; SCLC Kap. 6.1.1.4.1.2, S. 22 | keine (Text, keine Empfehlung; Text mit Handlungsfolge) |
| 5 | `diagnosticLaboratoryPanel` | Basislabor bei Erstdiagnose | diagnostik-staging | B | ergaenzt laboratoryPanelSurveillance | NSCLC Kap. 5.2.1, Tab. 2, S. 12; SCLC Kap. 5.2.1, Tab. 2, S. 11 | keine (Tabelle, Spalte „Empfehlung“) |
| 6 | `stagingCtThoraxUpperAbdomen` | CT Thorax/Oberbauch mit Kontrastmittel bei Erstdiagnose | diagnostik-staging | B | neu | NSCLC Kap. 5.2.1, Tab. 2, S. 12; SCLC Kap. 5.2.1, Tab. 2, S. 11 | keine (Tabelle, Spalte „Empfehlung“) |
| 7 | `stagingPetCt` | FDG-PET-CT im Staging | diagnostik-staging | B | neu | NSCLC Kap. 5.2.1, Tab. 3, S. 13; SCLC Kap. 5.2.1, S. 11 | keine (Tabelle, Spalte „Anmerkung“; Text mit Handlungsfolge) |
| 8 | `stagingBrainImaging` | Schädel-MRT (ersatzweise CT) im Staging | diagnostik-staging | B | neu | NSCLC Kap. 5.2.1, Tab. 3, S. 13; SCLC Kap. 5.2.1, Tab. 2, S. 11 | keine (Tabelle, Spalte „Anmerkung“; Tabelle, Spalte „Empfehlung“) |
| 9 | `supplementaryStagingImaging` | Ergänzende Staging-Bildgebung | diagnostik-staging | C | neu | NSCLC Kap. 5.2.1, Tab. 3, S. 13; NSCLC Kap. 6.1.5, S. 30 | keine (Tabelle, Spalte „Anmerkung“; Text mit Handlungsfolge) |
| 10 | `tissueSamplingProcedure` | Verfahren der histologischen oder zytologischen Sicherung | diagnostik-staging | B | neu | NSCLC Kap. 5.2.1, Tab. 2, S. 12; SCLC Kap. 5.2.1, Tab. 2, S. 11 | keine (Tabelle, Spalte „Empfehlung“) |
| 11 | `mediastinalNodalStagingProcedure` | Invasives mediastinales Lymphknotenstaging | diagnostik-staging | B | neu | NSCLC Kap. 5.3.1.3, S. 18; SCLC Kap. 5.2.1, Tab. 2, S. 11 | keine („soll“; Tabelle, Spalte „Empfehlung“) |
| 12 | `tnmEditionAndSubcategory` | TNM-Auflage und neue Unterkategorien (UICC 9) | diagnostik-staging | B | vorhanden tnmStage | NSCLC Kap. 5.3.1, S. 13; NSCLC Kap. 6.1.4, S. 26; SCLC Kap. 5.3.2, S. 12 | keine (Text, keine Empfehlung) |
| 13 | `robinsonN2Subclass` | Subklassifikation des N2-Befalls nach Robinson | diagnostik-staging | B | neu | NSCLC Kap. 5.3.1.3, S. 18 | keine (Text mit Handlungsfolge) |
| 14 | `sclcVaStage` | SCLC-Stadium nach Veterans Administration (VLD / LD / ED) | diagnostik-staging | B | neu | SCLC Kap. 6.1.1, S. 16; SCLC Kap. 5.3.2, S. 15 | keine (Text, keine Empfehlung) |
| 15 | `distantMetastasisSite` | Lokalisation der Fernmetastasen | diagnostik-staging | B | neu | NSCLC Kap. 5.2.1, S. 12 | keine (Text, keine Empfehlung) |
| 16 | `oligometastaticDiseaseStatus` | Oligometastasierung (OMD) | diagnostik-staging | B | neu | NSCLC Kap. 6.1.6.1, S. 31 | keine (Text, keine Empfehlung; Text mit Handlungsfolge) |
| 17 | `brainMetastasisStatus` | Hirnmetastasen: Anzahl und Symptomatik | diagnostik-staging | B | ergaenzt brainMriFinding | NSCLC Kap. 6.3.4, S. 65; SCLC Kap. 6.1.1.4.1.3, S. 24 | keine (Text mit Handlungsfolge; „sollten“) |
| 18 | `adenocarcinomaGrowthPatternGrade` | Wachstumsmuster und Grading des Adenokarzinoms | pathologie-molekular | C | ergaenzt tumorHistology | NSCLC Kap. 5.3.2, Tab. 9, S. 19 | keine (Tabelle, keine Empfehlung) |
| 19 | `immunohistochemicalMarkerExpression` | Immunhistochemische Marker (TTF-1, CD56, Synaptophysin, Chromogranin) | pathologie-molekular | B | neu | SCLC Kap. 2.5, S. 8; NSCLC Kap. 6.1.6.2, Abb. 7, S. 35; NSCLC Kap. 6.1.6.2.2.1.2.1, S. 47 | keine („erforderlich“; Abbildungsfußnote; „sollte“) |
| 20 | `ki67ProliferationIndex` | Ki-67-Proliferationsindex | pathologie-molekular | B | neu | SCLC Kap. 2.5, S. 8 | keine („sollte“ (diagnostisches Kriterium)) |
| 21 | `pdl1TumorProportionScore` | PD-L1-Expression (Tumor Proportion Score) | pathologie-molekular | B | neu | NSCLC Kap. 5.2.1, S. 12; NSCLC Kap. 6.1.6.2, Abb. 7, S. 35 | keine („unverzichtbar“; Abbildungsfußnote) |
| 22 | `oncogenicDriverAlteration` | Therapierelevante genetische Alteration (Treiberalteration) | pathologie-molekular | B | neu | NSCLC Kap. 5.3.3.2, S. 20; NSCLC Kap. 5.3.3.1, S. 19; NSCLC Kap. 6.1.6.2, Abb. 6, S. 34 | keine („soll“; „erforderlich“; Abbildungsfußnote) |
| 23 | `molecularTestSpecimenType` | Untersuchungsmaterial der molekularen Diagnostik | pathologie-molekular | B | ergaenzt molecularRetestingCtdna | NSCLC Kap. 5.3.3.2, S. 20 | keine („soll“ / „empfohlen“) |
| 24 | `molecularTestMethod` | Methode der molekularen Diagnostik | pathologie-molekular | B | neu | NSCLC Kap. 5.3.3.2, S. 20 | keine („sollte“) |
| 25 | `molecularDiagnosticsTurnaroundTime` | Dauer der molekularen Diagnostik | pathologie-molekular | B | neu | NSCLC Kap. 5.3.3.2, S. 20 | keine („soll“) |
| 26 | `molecularTumorBoardReview` | Vorstellung im molekularen Tumorboard | tumorboard-therapieentscheidung | B | neu | NSCLC Kap. 6.1.6.2.1.3.1, S. 39; NSCLC Kap. 6.1.6.2.1.3.2, S. 40 | keine („sollte“; „sollten“) |
| 27 | `functionalOperabilityAssessment` | Funktionelle Operabilität | tumorboard-therapieentscheidung | B | neu | NSCLC Kap. 6.1.1, S. 23; NSCLC Kap. 6.1.4.3, S. 28 | keine (Text mit Handlungsfolge) |
| 28 | `geriatricAssessment` | Geriatrisches Assessment | tumorboard-therapieentscheidung | B | neu | NSCLC Kap. 5.6.2, S. 21; SCLC Kap. 5.6, S. 15 | keine („empfohlen“) |
| 29 | `pretherapeuticTumorBoardPresentation` | Vorstellung im interdisziplinären Tumorboard vor Therapiebeginn | tumorboard-therapieentscheidung | B | ergaenzt tumorBoardDecision | NSCLC Kap. 6.1, Abb. 4, S. 22; NSCLC Kap. 6.1.4.3, S. 28 | keine („soll“; Text mit Handlungsfolge) |
| 30 | `resectabilityAssessment` | Resektabilität | tumorboard-therapieentscheidung | B | ergaenzt tumorBoardDecision | NSCLC Kap. 6.1, Abb. 4, S. 22; NSCLC Kap. 6.1.4.1.2, S. 27 | keine (Abbildungsfußnote; „sollte“) |
| 31 | `clinicalTrialParticipation` | Studienteilnahme | tumorboard-therapieentscheidung | B | neu | NSCLC Kap. 6.1, S. 22; SCLC Kap. 6.1.1, S. 16 | keine („sollen“) |
| 32 | `performanceStatusLimitationCause` | Ursache des eingeschränkten Allgemeinzustands | tumorboard-therapieentscheidung | B | ergaenzt ecogPerformanceStatusSurveillance | SCLC Kap. 6.1.2.2, S. 29; SCLC Kap. 6.1.1.4.1.4, S. 24 | keine (Text mit Handlungsfolge) |
| 33 | `preoperativeLungFunctionAssessment` | Lungenfunktionsdiagnostik vor Operation | operation | B | ergaenzt pulmonaryFunctionTest | NSCLC Kap. 5.6.1, Tab. 10, S. 21 | keine (Tabelle, Spalte „Anmerkung“) |
| 34 | `cardiopulmonaryExerciseTest` | Spiroergometrie | operation | B | neu | NSCLC Kap. 5.6.1, Tab. 10, S. 21 | keine (Tabelle, Spalte „Anmerkung“) |
| 35 | `predictedPostoperativeLungFunction` | Erwartete postoperative Lungenfunktion | operation | B | neu | NSCLC Kap. 5.6.1, S. 20 | keine („zu berücksichtigen“) |
| 36 | `perioperativeCardiacRiskCategory` | Perioperatives kardiovaskuläres Risiko | operation | B | neu | NSCLC Kap. 5.6.1, Tab. 11, S. 21 | keine (Tabelle, keine Empfehlung) |
| 37 | `lungResectionType` | Art der Lungenresektion | operation | B | neu | NSCLC Kap. 6.2.1.1, S. 51; SCLC Kap. 6.1.1.1, S. 17 | keine („Standard“; „sollte“) |
| 38 | `lymphNodeDissectionExtent` | Ausmaß der Lymphknotenentfernung | operation | B | neu | NSCLC Kap. 6.2.1.2, S. 52 | keine („als Standard empfohlen“) |
| 39 | `residualTumorClassification` | Residualtumor (R-Klassifikation) | operation | B | neu | NSCLC Kap. 6.1.2, S. 23; SCLC Kap. 8.1, S. 33 | keine („nur indiziert“; Text, Zielvorgabe) |
| 40 | `pathologicResponseAfterNeoadjuvantTherapy` | Pathologisches Ansprechen nach neoadjuvanter Therapie | operation | B | neu | NSCLC Kap. 6.1, Abb. 4, S. 22 | keine (Abbildungsfußnote) |
| 41 | `radiotherapyTechniqueAndTarget` | Strahlentherapie: Zielgebiet und Technik | strahlentherapie | B | neu | NSCLC Kap. 6.2.2.1, S. 52; SCLC Kap. 6.1.1.3, S. 20 | keine (Aufzählung von Optionen; Text, keine Empfehlung) |
| 42 | `radiotherapyDoseFractionation` | Strahlentherapie: Dosis und Fraktionierung | strahlentherapie | B | neu | SCLC Kap. 6.1.1.2, S. 18; NSCLC Kap. 6.1.5, S. 30; SCLC Kap. 8.2.2, S. 34 | keine („bevorzugt“; Text mit Handlungsfolge; Aufzählung von Optionen) |
| 43 | `chemoradiotherapySequencing` | Abfolge von Chemo- und Strahlentherapie | strahlentherapie | B | neu | SCLC Kap. 6.1.1.2.2, S. 19; SCLC Kap. 6.1.1.2, S. 17; NSCLC Kap. 6.1.4.4, S. 29 | keine („präferiert“; „sollte“; Text mit Handlungsfolge) |
| 44 | `brainMetastasisLocalTherapy` | Lokale Therapie von Hirnmetastasen | strahlentherapie | B | neu | NSCLC Kap. 6.3.4, S. 65; SCLC Kap. 8.4.2, S. 39 | keine („empfohlen“; „Therapie der Wahl“) |
| 45 | `responseAfterChemoradiotherapy` | Ansprechen nach definitiver Radiochemotherapie | strahlentherapie | B | ergaenzt recistResponse | NSCLC Kap. 6.1, Abb. 4, S. 22; NSCLC Kap. 6.1.4.4, S. 30 | keine (Abbildungsfußnote; Text mit Handlungsfolge) |
| 46 | `systemicTherapySetting` | Stellung der Systemtherapie im Behandlungskonzept | systemtherapie | B | neu | NSCLC Kap. 6.2.3, S. 53 | keine (Text, keine Empfehlung) |
| 47 | `platinumEligibility` | Eignung für eine platinbasierte Chemotherapie | systemtherapie | B | neu | NSCLC Kap. 6.1.6.2.2.1.2.3, S. 50; SCLC Kap. 6.1.1.2, S. 17 | keine (Studienkriterium, keine Empfehlung; Text mit Handlungsfolge) |
| 48 | `remissionPressureAssessment` | Remissionsdruck | systemtherapie | C | neu | NSCLC Kap. 6.1.6.2.2.1.1, S. 45–46; NSCLC Kap. 6.1.6.2.2.1.2, S. 46 | keine (Text mit Handlungsfolge) |
| 49 | `chemotherapyCycleCount` | Anzahl der Therapiezyklen | systemtherapie | B | neu | NSCLC Kap. 6.1.6.2.2.1.2.1, S. 48; SCLC Kap. 6.1.1.4.1.7, S. 25 | keine („sollte“ / „sollten“; „sollte“) |
| 50 | `systemicTherapyEndReason` | Ende der Systemtherapie: Datum und Grund | systemtherapie | B | neu | NSCLC Kap. 6.1.6.2, Abb. 6, S. 34; SCLC Kap. 6.1.1.4.1.6, S. 25 | keine (Abbildungsfußnote; „sollte“) |
| 51 | `platinumFreeInterval` | Platinfreies bzw. therapiefreies Intervall (SCLC) | systemtherapie | B | neu | SCLC Kap. 6.1.2.2, S. 29; SCLC Kap. 8, S. 32 | keine (Text, Definition; Text mit Handlungsfolge) |
| 52 | `progressionPattern` | Muster des Progresses | systemtherapie | B | neu | NSCLC Kap. 6.1.6.2.1.1, S. 37; NSCLC Kap. 6.1.6.2.2.2, S. 51; SCLC Kap. 6.1.2, S. 26 | keine („soll“; „kann“; Text, Gliederung der Algorithmen) |
| 53 | `offLabelUseJustification` | Begründung bei Einsatz außerhalb der Zulassung | systemtherapie | B | neu | SCLC Kap. 8.3.1.14, S. 38; NSCLC Kap. 6.1.4.4, S. 30 | keine („wird empfohlen … zu dokumentieren“; „erforderlich“) |
| 54 | `cytokineReleaseSyndrome` | Zytokin-Freisetzungssyndrom unter Tarlatamab | systemtherapie | C | vorhanden adverseEventCtcae | SCLC Kap. 8.3.1.14, S. 38 | keine (Studienbeschreibung, keine Empfehlung) |
| 55 | `hivCoinfectionMonitoring` | HIV-Infektion: CD4-Zellzahl und Viruslast unter Tumortherapie | systemtherapie | C | neu | NSCLC Kap. 6.3.7, S. 66 | keine („sollte“) |
| 56 | `malnutritionScreening` | Screening auf Mangelernährung | supportiv | B | neu | NSCLC Kap. 5.6.3, S. 21 | keine („sollte“) |
| 57 | `nutritionalCounsellingOffer` | Angebot einer Ernährungsberatung | supportiv | B | neu | NSCLC Kap. 5.6.3, S. 21 | keine („sollten“) |
| 58 | `thromboembolismProphylaxis` | Medikamentöse Thromboseprophylaxe unter zielgerichteter Therapie | supportiv | B | neu | NSCLC Kap. 6.1.6.2.1.3.1, S. 39; NSCLC Kap. 6.1.6.2.1.9, S. 44 | keine („empfohlen“; „sollte“) |
| 59 | `fertilityPreservationCounselling` | Hinweis auf Maßnahmen zum Fertilitätserhalt | supportiv | B | neu | NSCLC Kap. 6.2.3.1, S. 53 | keine („sollen“) |
| 60 | `boneModifyingAgentTherapy` | Knochenmodifizierende Therapie bei Knochenmetastasen | supportiv | C | neu | NSCLC Kap. 6.3.3, S. 65 | keine (Text, Option) |
| 61 | `airwayStenosisIntervention` | Interventionelle Therapie bei Bronchus- oder Trachealstenose | palliativ | C | neu | NSCLC Kap. 6.3.1, S. 64 | keine („geeignet“) |
| 62 | `malignantPleuralEffusionTherapy` | Lokale Therapie des malignen Pleuraergusses | palliativ | B | neu | NSCLC Kap. 6.3.2, S. 65 | keine („Standard“) |
| 63 | `bestSupportiveCareDecision` | Entscheidung für Best Supportive Care | palliativ | B | ergaenzt treatmentDecisionDocumentation | SCLC Kap. 8, S. 32; NSCLC Kap. 6.1.6.2.2.1.2.3, S. 50 | keine („in der Regel angezeigt“; Text, Option) |
| 64 | `earlyPalliativeCareDiscussion` | Frühzeitiges Gespräch über Palliativtherapie | palliativ | B | vorhanden earlyPalliativeReferral | SCLC Kap. 8.4, S. 39 | keine („sollen“) |

## Kandidaten im Einzelnen

### 1. `occupationalCarcinogenExposure`

- **Bezeichnung:** Berufliche Exposition gegenüber Lungenkarzinogenen
- **Definition:** Angabe, ob und gegenüber welchem beruflichen Schadstoff die Patient:in exponiert war. Grundlage für die Prüfung einer Berufskrankheit.
- **Abschnitt:** diagnostik-staging · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** Arsen | Asbest | Beryllium | Cadmium | Chrom | Kokerei-Rohgase | Nickel | polyzyklische aromatische Kohlenwasserstoffe (PAK) | Siliziumdioxid (Liste nach Kap. 2.4; Passivrauchen nennt die Quelle ebenfalls, es steht im Katalog schon in smokingStatus); Dosis und Dauer nennt die Quelle nicht
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 2.4 Risikofaktoren; letzter Absatz; Druckfassung S. 9; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, keine Empfehlung) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Als Berufskrankheit ist Lungenkrebs in Deutschland bei beruflicher Exposition durch Arsen, Asbest, Beryllium, Cadmium, Chrom, Kokerei-Rohgase, Nickel, polyzyklische aromatische Kohlenwasserstoffe (PAK), Siliziumdioxid [10], und durch Passivrauchen anerkannt.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Onkopedia verlangt keine Dokumentation. Die ärztliche Anzeigepflicht bei Verdacht auf eine Berufskrankheit steht nicht in der Quelle (hier nicht bestätigt). riskFactorAndAlert im Katalog meint Allergien und Warnhinweise, nicht die Berufsanamnese. Das erweiterte Vorsorgeangebot der DGUV (Niedrigdosis-CT) wird in Kap. 2.4 nur erwähnt. Gegenprüfung: Der Katalog führt die fehlende Arbeitsanamnese schon als offenen Punkt bei patientContactMasterData, mit Fundstelle aus der S3-Leitlinie (Empf. 3.1) und dem Hinweis auf die Verdachtsanzeige. Für eine Aufnahme ist die S3-Leitlinie die tragende Quelle, nicht Onkopedia.

### 2. `familyHistoryLungCancer`

- **Bezeichnung:** Familienanamnese Lungenkrebs
- **Definition:** Angabe, ob Verwandte ersten Grades an Lungenkrebs erkrankt sind.
- **Abschnitt:** diagnostik-staging · **Priorität:** C · **Sensibel:** ja
- **Datentyp:** code · **Werte / Einheit:** ja | nein | unbekannt (Vorschlag; die Quelle nennt keine Werteliste)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 2.4 Risikofaktoren; Aufzählung „genetisch, endogen“; Druckfassung S. 9; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, keine Empfehlung) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Personen mit einer positiven Lungenkrebs-Anamnese bei einem oder mehreren Verwandten ersten Grades haben ein erhöhtes Erkrankungsrisiko.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Sensibel, weil Angaben über Dritte und ein mögliches erbliches Risiko betroffen sind. Gegenprüfung: Datentyp von boolean auf code gesetzt, weil drei Ausprägungen vorgeschlagen sind. Die Familienanamnese ist im Katalog als offener Punkt bei patientContactMasterData vermerkt (S3 Empf. 3.1); ein Element gibt es noch nicht.

### 3. `presentingSymptomAtDiagnosis`

- **Bezeichnung:** Symptome bei Erstdiagnose (oder Zufallsbefund)
- **Definition:** Symptome, mit denen das Lungenkarzinom aufgefallen ist, oder die Angabe, dass es ein Zufallsbefund der Bildgebung war.
- **Abschnitt:** diagnostik-staging · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** lokal tumorbedingt (z. B. Husten, Dyspnoe, Thoraxschmerzen, Hämoptysen, obere Einflussstauung, Heiserkeit) | metastasenbedingt (z. B. Knochen- oder Kopfschmerzen, neurologische Ausfälle, Ikterus) | allgemein (Gewichtsverlust, Schwäche, Fieber, Nachtschweiß) | asymptomatisch / Zufallsbefund (Gruppen nach Tab. 1)
- **Bezug zum Katalog:** ergaenzt reasonForEncounter
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 4 Klinisches Bild; Text vor Tabelle 1 und Tabelle 1; Druckfassung S. 11; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, keine Empfehlung) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Charakteristische Symptome sind in Tabelle 1 zusammengefasst. Im frühen Stadium ist das Lungenkarzinom oft asymptomatisch.“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 4 Klinisches Bild; Satz nach Tabelle 1; Druckfassung S. 11; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, keine Empfehlung) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Bei einem Teil der Pat. wird das Lungenkarzinom zufällig im Rahmen bildgebender Thoraxdiagnostik aus anderer Indikation entdeckt.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** reasonForEncounter erfasst den hausärztlichen Beratungsanlass, followUpHistoryFinding zitiert Tab. 1 schon für die Nachsorge. Neu wäre die Erfassung zum Zeitpunkt der Erstdiagnose mit der Ausprägung „Zufallsbefund“.

### 4. `paraneoplasticSyndrome`

- **Bezeichnung:** Paraneoplastisches Syndrom
- **Definition:** Art eines paraneoplastischen Syndroms bei Lungenkarzinom. Beim SCLC beeinflusst es die Entscheidung über eine Immuntherapie.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** SIADH | Cushing-Syndrom (ACTH) | Lambert-Eaton-Syndrom | andere Neuropathien | Trommelschlegelfinger | Osteoarthropathie | Hyperkalzämie (SCLC Tab. 1; NSCLC Tab. 1 nennt die Gruppen autoimmun, endokrin, hämatologisch, kutan, metabolisch, neurologisch, ossär, renal)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 4 Klinisches Bild; Absatz vor Tabelle 1 und Tabelle 1; Druckfassung S. 9; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, keine Empfehlung) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Eine Besonderheit des kleinzelligen Lungenkarzinoms ist das häufigere Auftreten paraneoplastischer Syndrome, am häufigsten mit endokrinen Krankheitsbildern.“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 6.1.1.4.1.2 Immuntherapie; Absatz vor Tabelle 8; Druckfassung S. 22; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text mit Handlungsfolge) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Bei Pat. mit humoral bedingten Paraneoplasien (Lambert-Eaton, andere Neuropathien) ist die Indikation zur Immuncheckpoint-Inhibitor-Therapie zurückhaltend zu sehen, ggf. Beginn erst nach Abklingen der Paraneoplasie.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** SCLC Kap. 4 nennt Antikörper zur Bestätigung eines neurologischen Syndroms (z. B. Anti-Hu, Anti-Ri, Anti-CRMP5). Sie sind hier nicht als eigene Elemente vorgeschlagen.

### 5. `diagnosticLaboratoryPanel`

- **Bezeichnung:** Basislabor bei Erstdiagnose
- **Definition:** Laboruntersuchungen bei neu aufgetretenen Symptomen oder Tumorverdacht, als ein Panel mit Datum.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** NSCLC: Blutbild, Elektrolyte, Nierenparameter, Leberparameter, LDH, Gerinnung. SCLC zusätzlich: Harnsäure, NSE ± CEA
- **Bezug zum Katalog:** ergaenzt laboratoryPanelSurveillance
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.2.1 Erstdiagnose; Tabelle 2, Zeile „Labor“; Druckfassung S. 12; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Tabelle, Spalte „Empfehlung“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Blutbild, Elektrolyte, Nierenparameter, Leberparameter, LDH, Gerinnung“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 5.2.1 Erstdiagnose; Tabelle 2, Stufe 1, Zeile „Labor“; Druckfassung S. 11; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Tabelle, Spalte „Empfehlung“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Blutbild, Elektrolyte, Harnsäure, Nierenparameter, Leberparameter, LDH, Gerinnung, NSE ± CEA“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** laboratoryPanelSurveillance beschreibt dasselbe Panel unter Systemtherapie und zitiert NSCLC Tab. 2 bereits. Neu sind der Zeitpunkt Erstdiagnose und die SCLC-Zusätze Harnsäure und NSE ± CEA. Einzelne Laborwerte sind bewusst nicht als Elemente vorgeschlagen.

### 6. `stagingCtThoraxUpperAbdomen`

- **Bezeichnung:** CT Thorax/Oberbauch mit Kontrastmittel bei Erstdiagnose
- **Definition:** Datum der kontrastmittelgestützten CT von Thorax und Oberbauch zur Bestätigung des Tumorverdachts und als Grundlage des Stagings.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** dateTime · **Werte / Einheit:** Datum; Alternative laut Quelle: MRT Thorax/Oberbauch mit Kontrastmittel, falls CT nicht durchführbar
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.2.1 Erstdiagnose; Tabelle 2, Zeile „CT Thorax / Oberbauch mit Kontrastmittel, oder FDG-PET-CT“; Druckfassung S. 12; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Tabelle, Spalte „Empfehlung“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Thorax / Oberbauch mit Kontrastmittel, oder FDG-PET-CT … Methode der ersten Wahl“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 5.2.1 Erstdiagnose; Tabelle 2, Stufe 1, Zeile „CT Thorax / Abdomen mit KM / FDG-PET-CT“; Druckfassung S. 11; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Tabelle, Spalte „Empfehlung“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Thorax / Abdomen mit KM … Methode der ersten Wahl“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Geschwister im Katalog: ctThoraxScan und ctAbdomenFollowUp (Nachsorge), restagingImagingDate (Verlauf). Der Befund gehört in ein eigenes Element oder in diagnosticReportDocument. Gegenprüfung: diagnosticReportDocument (Hausarztsicht) führt die Befunddokumente dieser Untersuchungen schon und zitiert dieselben Tabellen (NSCLC Tab. 2 und 3, SCLC Tab. 2). Neu wäre die strukturierte Angabe von Verfahren und Datum für die Diagnostik bei Erstdiagnose.

### 7. `stagingPetCt`

- **Bezeichnung:** FDG-PET-CT im Staging
- **Definition:** Datum der FDG-PET-CT zur Ausbreitungsdiagnostik vor einer kurativ gemeinten Therapie.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** dateTime · **Werte / Einheit:** Datum; Ergebnis als eigener Befund (z. B. Hochstufung LD nach ED beim SCLC)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.2.1 Erstdiagnose; Tabelle 3, Zeile „FDG-PET-CT“; Druckfassung S. 13; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Tabelle, Spalte „Anmerkung“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „FDG-PET-CT … bei kurativem Therapiekonzept“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 5.2.1 Erstdiagnose; Absatz nach Tabelle 2; Druckfassung S. 11; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text mit Handlungsfolge) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Dies rechtfertigt die Durchführung der PET-CT vor geplanter kurativer Therapie mittels simultaner Chemostrahlentherapie oder Operation [9, 66].“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Geschwister im Katalog: petCtFollowUp (Nachsorge). SCLC Tab. 2 ergänzt: PET-positive Befunde sollten histologisch oder zytologisch gesichert werden, wenn sie das Behandlungskonzept ändern. NSCLC Kap. 5.3.1.3 warnt vor falsch positiven PET-Befunden bei Retentionspneumonie, hoher Entzündung oder Sarkoidose. Gegenprüfung: diagnosticReportDocument (Hausarztsicht) führt die Befunddokumente dieser Untersuchungen schon und zitiert dieselben Tabellen (NSCLC Tab. 2 und 3, SCLC Tab. 2). Neu wäre die strukturierte Angabe von Verfahren und Datum für die Diagnostik bei Erstdiagnose.

### 8. `stagingBrainImaging`

- **Bezeichnung:** Schädel-MRT (ersatzweise CT) im Staging
- **Definition:** Datum und Verfahren der Schädelbildgebung zum Ausschluss oder Nachweis von Hirnmetastasen bei Erstdiagnose.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** dateTime · **Werte / Einheit:** Datum; Verfahren: MRT | CT (falls MRT nicht durchführbar)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.2.1 Erstdiagnose; Tabelle 3, Zeile „MRT Schädel“; Druckfassung S. 13; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Tabelle, Spalte „Anmerkung“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Methode der ersten Wahl zur Diagnostik zerebraler Metastasen“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 5.2.1 Erstdiagnose; Tabelle 2, Stufe 3; Druckfassung S. 11; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Tabelle, Spalte „Empfehlung“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „MRT Schädel … alternativ CT Schädel bei zweifelsfreiem Nachweis einer intrazerebralen Metastasierung“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Geschwister im Katalog: brainMriHighRisk (Nachsorge), brainMriUnderTherapy (Verlauf; zitiert schon die MRT bei Diagnosestellung für ALK-positive Tumoren, NSCLC Kap. 6.1.6.2.1.1). Gegenprüfung: diagnosticReportDocument (Hausarztsicht) führt die Befunddokumente dieser Untersuchungen schon und zitiert dieselben Tabellen (NSCLC Tab. 2 und 3, SCLC Tab. 2). Neu wäre die strukturierte Angabe von Verfahren und Datum für die Diagnostik bei Erstdiagnose.

### 9. `supplementaryStagingImaging`

- **Bezeichnung:** Ergänzende Staging-Bildgebung
- **Definition:** Weitere bildgebende Untersuchung im Staging, die CT, PET-CT und Schädel-MRT ergänzt oder ersetzt, mit Art und Datum.
- **Abschnitt:** diagnostik-staging · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** Sonographie Oberbauch | Knochenszintigraphie | CT Abdomen (einschl. Nebennieren, unterer Leberrand und Becken) | MRT Ganzkörper | MRT Thorax (Pancoast-Tumor)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.2.1 Erstdiagnose; Tabelle 3, Zeile „MRT Ganzkörper“; Druckfassung S. 13; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Tabelle, Spalte „Anmerkung“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Alternative, falls FDG-PET-CT nicht möglich; … bei fehlendem kurativen Therapieanspruch nicht indiziert“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.5 Pancoast-Tumor; erster Absatz; Druckfassung S. 30; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text mit Handlungsfolge) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Entscheidend für die Therapieplanung ist die optimale lokale Bildgebung mittels MRT Thorax.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Sammel-Element. Der Katalog führt Bildgebung sonst je Verfahren (z. B. abdominalUltrasoundFollowUp, chestXRayFollowUp). Ob hier ein Sammel-Element oder Einzel-Elemente passen, ist zu entscheiden. SCLC Tab. 2 nennt zusätzlich Röntgen Thorax in 2 Ebenen als Stufe 1. Gegenprüfung: diagnosticReportDocument (Hausarztsicht) führt die Befunddokumente dieser Untersuchungen schon und zitiert dieselben Tabellen (NSCLC Tab. 2 und 3, SCLC Tab. 2). Neu wäre die strukturierte Angabe von Verfahren und Datum für die Diagnostik bei Erstdiagnose.

### 10. `tissueSamplingProcedure`

- **Bezeichnung:** Verfahren der histologischen oder zytologischen Sicherung
- **Definition:** Verfahren, mit dem das Tumorgewebe oder die Zellen für die Diagnose gewonnen wurden, mit Datum und Entnahmeort.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** Bronchoskopie mit Biopsie (Alternativen bei peripherer Raumforderung: Bürste, Nadel) | transthorakale Biopsie | EUS/EBUS mit Biopsie | Mediastinoskopie | Thorakoskopie | Pleurapunktion
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.2.1 Erstdiagnose; Tabelle 2, Zeile „Transthorakale Biopsie“; Druckfassung S. 12; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Tabelle, Spalte „Empfehlung“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „bei bildgebendem Verdacht und peripherem Rundherd, ohne Möglichkeit der endoskopischen Sicherung der Diagnose“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 5.2.1 Erstdiagnose; Tabelle 2, Stufe 2 „Histologische oder zytologische Sicherung“; Druckfassung S. 11; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Tabelle, Spalte „Empfehlung“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Transthorakale Biopsie, Mediastinoskopie, Thorakoskopie … bei negativer Bronchoskopie ggf. Alternative zur Histologiegewinnung“
- **Standards (Profilname geprüft):** mCODE STU4 (hl7.fhir.us.mcode 4.0.0): Human Specimen Profile (für die Probe, nicht für das Verfahren); MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Specimen (Specimen; für die Probe, nicht für das Verfahren)
- **Hinweise:** Überschneidung mit dem Screening-Entwurf invasiveWorkupProcedure (Abklärung nach Screeningbefund, Datentyp string) und mit bronchoscopyFollowUp (Nachsorge). Für die Diagnostik bei Symptomen fehlt ein Element. Gegenprüfung: diagnosticReportDocument (Hausarztsicht) führt die Befunddokumente dieser Untersuchungen schon und zitiert dieselben Tabellen (NSCLC Tab. 2 und 3, SCLC Tab. 2). Neu wäre die strukturierte Angabe von Verfahren und Datum für die Diagnostik bei Erstdiagnose.

### 11. `mediastinalNodalStagingProcedure`

- **Bezeichnung:** Invasives mediastinales Lymphknotenstaging
- **Definition:** Verfahren und Ergebnis der histologischen oder zytologischen Sicherung des Lymphknotenstatus (N1, N2, N3) vor kurativ gemeinter Therapie.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** Verfahren: systematischer EBUS/EUS | videoassistierte Mediastinoskopie (VAM) | videoassistierte mediastinoskopische Lymphadenektomie (VAMLA) | videoassistierte Thorakoskopie (VATS) | Verzicht bei zweifelsfreier „bulky disease“ (Beschluss der Tumorkonferenz). Ergebnis: gesicherter N-Status
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.3.1.3 Stadium IIIA N2 nach Robinson; Absatz nach Tabelle 8; Druckfassung S. 18; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „soll“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „In der kurativen Situation und zur Stratifizierung für neoadjuvante Therapie soll zum präzisen N Staging, … eine histologische oder zytologische Sicherung mittels systematischem EBUS/EUS, oder - falls dies nicht gelingt - mittels chirurgischer Biopsie, … durchgeführt werden.“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 5.2.1 Erstdiagnose; Tabelle 2, Stufe 4, Zeile „Mediastinoskopie“; Druckfassung S. 11; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Tabelle, Spalte „Empfehlung“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Stellenwert beim SCLC nicht mehr gegeben (EBUS-Diagnostik ist adäquat und verlässlich)“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Onkopedia formuliert mit „soll“, vergibt aber keinen Grad. Ob die S3-Leitlinie dazu eine graduierte Empfehlung oder einen Qualitätsindikator hat, ist im S3-Auszug zu prüfen; dann wäre Priorität A zu erwägen. Gegenprüfung: Überschneidung mit tissueSamplingProcedure (EUS/EBUS mit Biopsie und Mediastinoskopie stehen in beiden Wertelisten). Bei Aufnahme beider ist die Abgrenzung nach Zweck festzulegen: Sicherung der Diagnose oder Staging der Lymphknoten.

### 12. `tnmEditionAndSubcategory`

- **Bezeichnung:** TNM-Auflage und neue Unterkategorien (UICC 9)
- **Definition:** Angabe, nach welcher TNM-Auflage (8 oder 9) klassifiziert wurde, mit den in der 9. Auflage neuen Unterkategorien für N2 und M1c.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** Auflage: UICC 8 | UICC 9. Neu in UICC 9: N2a (eine Station) | N2b (mehrere Stationen); M1c1 (mehrere Fernmetastasen in einem extrathorakalen Organ) | M1c2 (in mehreren Organen)
- **Bezug zum Katalog:** vorhanden tnmStage
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.3.1 Stadien; erster Absatz; Druckfassung S. 13; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, keine Empfehlung) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Mit Januar 2025 tritt die neue Klassifikation nach IASLC/UICC9 in Kraft“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.4 Stadium III – Übersicht; erster Absatz; Druckfassung S. 26; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, keine Empfehlung) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die neue TNM-Klassifikation sieht nun die Einteilung in N2a (singuläre LK-Metastase in ipsilateralen mediastinalen und / oder subkarinalen Lymphknoten) und N2b (multiple N2 LK Metastasen (ipsilateral mediastinal und / oder subkarinal)) vor.“
- **Fundstelle 3:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 5.3.2 Stadien; erster Satz, Tabellen 3 und 4; Druckfassung S. 12; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, keine Empfehlung) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Seit dem 1.1.2025 sind die Kriterien der 9. Auflage der TNM-Klassifikation für Lungenkarzinome in Kraft [53, 54], siehe Tabellen 3 und 4.“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_TNM_Klassifikation (Observation; TNM-Version in Observation.method, die Werteliste enthält „9. Auflage“); MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_TNM_N_Kategorie (Observation); MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_TNM_M_Kategorie (Observation); mCODE STU4 (hl7.fhir.us.mcode 4.0.0): TNM Stage Group Profile; mCODE STU4 (hl7.fhir.us.mcode 4.0.0): TNM Regional Nodes Category Profile; mCODE STU4 (hl7.fhir.us.mcode 4.0.0): TNM Distant Metastases Category Profile
- **Hinweise:** Gegenprüfung: tnmStage führt T-, N- und M-Kategorie, UICC-Stadiengruppe und TNM-Auflage schon in einem Element (Definition und oBDS-Zuordnung; dort ist vermerkt, dass TNM-Version 9 meldbar ist). N2a/N2b und M1c1/M1c2 sind Ausprägungen der N- und M-Kategorie in der 9. Auflage, kein neues Element; der Bezug wurde deshalb von „ergaenzt“ auf „vorhanden“ gesetzt. Offen bleibt nur, ob Wertebereich und Kodierung von tnmStage diese Ausprägungen tragen. Die NSCLC-Leitlinie führt UICC 8 (Tab. 4/5) und UICC 9 (Tab. 6/7) nebeneinander; die Therapiekapitel sprechen teils noch in UICC-7/8-Stadien.

### 13. `robinsonN2Subclass`

- **Bezeichnung:** Subklassifikation des N2-Befalls nach Robinson
- **Definition:** Einteilung des Stadiums III mit ipsilateralem mediastinalem Lymphknotenbefall nach Robinson. Sie steuert die Wahl zwischen Operation und Radiochemotherapie.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** IIIA1 | IIIA2 | IIIA3 (klinisch weiter: unilevel U | multilevel M) | IIIA4
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.3.1.3 Stadium IIIA N2 nach Robinson; erster Absatz und Tabelle 8; Druckfassung S. 18; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text mit Handlungsfolge) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Aufgrund der therapeutischen Relevanz wird das sehr heterogene Stadium IIIA mit ipsilateralem, mediastinalem Lymphknotenbefall zusätzlich nach Robinson eingeteilt [114], siehe Tabelle 8.“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Weitere_Klassifikationen (Observation; möglicher Träger, aber die Liste der Klassifikationen im Paket nennt Robinson nicht – Passung nicht bestätigt)
- **Hinweise:** Die Therapiekapitel 6.1.4.2 bis 6.1.4.4 sind nach dieser Einteilung gegliedert. Kap. 6.1.4 merkt an, dass sie vor PET und neoadjuvanter Chemoimmuntherapie entstanden ist und in UICC 9 teilweise durch N2a/N2b ersetzt wird.

### 14. `sclcVaStage`

- **Bezeichnung:** SCLC-Stadium nach Veterans Administration (VLD / LD / ED)
- **Definition:** Einteilung des kleinzelligen Lungenkarzinoms in Very Limited, Limited oder Extensive Disease. Die Therapieempfehlungen der Leitlinie bauen darauf auf.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** Very Limited Disease (T1-2 N0-1) | Limited Disease (T3-4 und/oder N2-3) | Extensive Disease (M1) (Zuordnung nach Tab. 6)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 6.1.1 Erstlinientherapie; erster Absatz; Druckfassung S. 16; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, keine Empfehlung) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die herkömmliche Einteilung in Very Limited, Limited und Extensive Disease (VLD, LD und ED) wird bei der Beschreibung der Therapieoptionen jedoch weitergeführt“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 5.3.2 Stadien; Tabellen 5 und 6; Druckfassung S. 15; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, keine Empfehlung) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die Zuordnung von TNM-Merkmalen zur Klassifikation der Veterans Administration Lung Study ist in Tabelle 6 zusammengefasst.“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Weitere_Klassifikationen (Observation; die Liste der Klassifikationen im Paket enthält den NCIt-Eintrag „Veterans Administration Lung Study Group Clinical Classification“; Ausprägungen VLD/LD/ED dort nicht geprüft)
- **Hinweise:** Gegenprüfung: Die Zuordnung der Werteliste steht in Tab. 6 und gleichlautend im Bildtext von SCLC Abbildung 4. Die Quelle empfiehlt zusätzlich die TNM/UICC-Klassifikation (Kap. 5.3.2). Das Stadium lässt sich aus TNM ableiten, wird in Befunden und Tumorboard-Protokollen aber meist direkt genannt. Mehrere Katalog-Elemente nutzen LD/ED schon als Bedingung (z. B. prophylacticCranialIrradiationStatus).

### 15. `distantMetastasisSite`

- **Bezeichnung:** Lokalisation der Fernmetastasen
- **Definition:** Organ oder Region, in der eine Fernmetastase nachgewiesen wurde, mit Datum des Nachweises.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** Lymphknoten | ipsi- oder kontralaterale Lunge | Skelett | Leber | Nebennieren | ZNS | weitere (Aufzählung nach Kap. 5.2.1)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.2.1 Erstdiagnose; Absatz vor Tabelle 3; Druckfassung S. 12; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, keine Empfehlung) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die häufigsten Lokalisationen sind Lymphknoten, ipsi- oder kontralaterale Lunge, Skelett, Leber, Nebennieren und ZNS.“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Fernmetastasen (Observation; Lokalisation PUL | OSS | HEP | BRA | LYM | MAR | PLE | PER | ADR | SKI | OTH | GEN); mCODE STU4 (hl7.fhir.us.mcode 4.0.0): Secondary Cancer Condition Profile
- **Hinweise:** Die Lokalisation steuert in der Quelle mehrere Entscheidungen: Hirn- und Nebennierenmetastasen (Kap. 6.3.4, 6.3.6), Knochenmetastasen (Kap. 6.3.3), Lebermetastasen bei der Wahl der Immunchemotherapie (Kap. 6.1.6.2.2.1.2.1). currentTumorStatus kennt nur „Metastasen“ ohne Ort.

### 16. `oligometastaticDiseaseStatus`

- **Bezeichnung:** Oligometastasierung (OMD)
- **Definition:** Angabe, ob eine Oligometastasierung vorliegt, mit Anzahl der Metastasen und der betroffenen Organe. Bei OMD kommt ein potenziell kuratives Konzept in Frage.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** OMD ja | nein; Anzahl Metastasen (integer; EORTC-Konsens: bis 5); Anzahl Organe (integer; bis 3)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.6.1 Stadium IVA mit oligometastatischer Erkrankung; erster Absatz; Druckfassung S. 31; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, keine Empfehlung) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Laut EORTC-Konsensus kann als OMD eine Situation mit bis zu 5 Metastasen in 3 Organen bezeichnet werden.“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.6.1 Stadium IVA mit oligometastatischer Erkrankung; zweiter Absatz; Druckfassung S. 31; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text mit Handlungsfolge) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Voraussetzungen hierzu sind ein komplettes Staging einschl. FDG-PET und Schädel MRT, die Abwesenheit von Knochenmark- oder Serosa-Befall (Pleura, Perikard, Mesenterium und Meningen) sowie eine lokal kurativ behandelbare Erkrankung“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Die Quelle nennt die Definition selbst umstritten. Der Wertebereich braucht deshalb die Angabe, nach welcher Definition eingestuft wurde.

### 17. `brainMetastasisStatus`

- **Bezeichnung:** Hirnmetastasen: Anzahl und Symptomatik
- **Definition:** Angabe, ob Hirnmetastasen vorliegen, wie viele es sind und ob sie Symptome machen. Daran hängt die Wahl zwischen Abwarten, Stereotaxie, Operation und Ganzhirnbestrahlung.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** keine | asymptomatisch | symptomatisch; Anzahl: solitär | begrenzte Zahl | multipel (Zahlen nennt die Quelle nur in einer Studienbeschreibung: 1, 2–4, mehr als 4; SCLC Kap. 6.1.1.4.1.3)
- **Bezug zum Katalog:** ergaenzt brainMriFinding
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.3.4 Hirnmetastasen; vorletzter Satz; Druckfassung S. 65; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text mit Handlungsfolge) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Bei Pat. mit kleinen und asymptomatischen Hirnmetastasen ist ein abwartendes Verhalten mit MRI-Kontrollen unter Systemtherapie eine Alternative zur primären Lokaltherapie [113].“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 6.1.1.4.1.3 Pat. mit ZNS-Metastasen; letzter Satz; Druckfassung S. 24; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollten“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Symptomatische Pat. mit multiplen intracerebralen Herden sollten hingegen weiterhin eine frühzeitige Ganzhirnbestrahlung erhalten.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Gegenprüfung: brainMriFinding erfasst den Hirnmetastasen-Status schon (neu, stabil, regredient, progredient, kein Nachweis, unklar), aber nur als MRT-Befund in Nachsorge und Verlauf; der Bezug wurde deshalb von „neu“ auf „ergaenzt“ gesetzt. Es fehlen dort Anzahl und Symptomatik als auswertbare Angaben und der Zeitpunkt Erstdiagnose.

### 18. `adenocarcinomaGrowthPatternGrade`

- **Bezeichnung:** Wachstumsmuster und Grading des Adenokarzinoms
- **Definition:** Vorherrschendes Wachstumsmuster des invasiven Adenokarzinoms und der daraus abgeleitete Grad.
- **Abschnitt:** pathologie-molekular · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** G1 lepidisch | G2 azinär, papillär | G3 mikropapillär, solide; davor: präinvasiv, minimal invasiv (Tab. 9)
- **Bezug zum Katalog:** ergaenzt tumorHistology
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.3.2 Histologie; Tabelle 9, Zeilen zum Adenokarzinom; Druckfassung S. 19; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Tabelle, keine Empfehlung) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „G1 lepidisch … G2 azinär, papillär … G3 mikropapillär, solide“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Grading (Observation); mCODE STU4 (hl7.fhir.us.mcode 4.0.0): Histologic Grade
- **Hinweise:** tumorHistology kodiert den Typ nach ICD-O-3. Das Grading nach Wachstumsmuster ist dort nicht enthalten. Die Quelle zieht daraus keine Therapiefolge.

### 19. `immunohistochemicalMarkerExpression`

- **Bezeichnung:** Immunhistochemische Marker (TTF-1, CD56, Synaptophysin, Chromogranin)
- **Definition:** Ergebnis der immunhistochemischen Färbung je Marker. Beim SCLC sichern mindestens zwei positive Marker die Diagnose; beim NSCLC spricht ein negatives TTF-1 gegen Pemetrexed.
- **Abschnitt:** pathologie-molekular · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** je Marker positiv | negativ: TTF-1, CD56, Synaptophysin, Chromogranin (Liste nach SCLC Kap. 2.5); Bedingung für die Diagnose SCLC: mindestens zwei positiv
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 2.5 Pathologie und molekulare Subgruppen; zweiter Absatz; Druckfassung S. 8; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „erforderlich“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Für die Diagnose eines kleinzellig-neuroendokrinen Lungenkarzinoms aus Biopsien, EBUS oder Zytologien ist der immunhistochemische Nachweis von mindestens zwei neuroendokrinen Markern (TTF-1, CD 56, Synaptophysin, Chromogranin) erforderlich.“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.6.2 Stadium IVB mit multiplen Metastasen; Abbildung 7, Fußnote 4; Druckfassung S. 35; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Abbildungsfußnote) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „TTF1 Negativität ist ein negativer Prädiktor für die Wirksamkeit von Pemetrexed“
- **Fundstelle 3:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.6.2.2.1.2.1 Nicht-Plattenepithelkarzinom; Abschnitt „Pembrolizumab“; Druckfassung S. 47; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollte“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „In der Subgruppe der TTF1 negativen Pat. sollte der Einsatz anderer Zytostatika anstelle von Pemetrexed berücksichtigt werden [40].“
- **Standards (Profilname geprüft):** mCODE STU4 (hl7.fhir.us.mcode 4.0.0): Tumor Marker Test Profile
- **Hinweise:** Gegenprüfung: zusammengeführt aus neuroendocrineMarkerExpression (SCLC, Diagnosesicherung) und ttf1Expression (NSCLC, Prädiktor für Pemetrexed), weil TTF-1 in beiden Kandidaten stand. TTF-1 dient auch der Typisierung (NSCLC Tab. 9: Plattenepithelkarzinom p40+, TTF1-); p40 ist hier nicht vorgeschlagen. Die molekularen SCLC-Subtypen (SCLC-A, -N, -P, -Y, -I) sind nicht vorgeschlagen: Laut SCLC Kap. 2.5 kann die Klassifikation „bislang nicht für eine Therapieentscheidung herangezogen werden“.

### 20. `ki67ProliferationIndex`

- **Bezeichnung:** Ki-67-Proliferationsindex
- **Definition:** Anteil Ki-67-positiver Tumorzellen in Prozent.
- **Abschnitt:** pathologie-molekular · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** decimal · **Werte / Einheit:** 0–100 %; beim SCLC laut Quelle über 70 %
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 2.5 Pathologie und molekulare Subgruppen; zweiter Absatz; Druckfassung S. 8; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollte“ (diagnostisches Kriterium)) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die Proliferationsrate mit Ki67 sollte über 70% Ki67 positiven Zellen liegen.“
- **Standards (Profilname geprüft):** mCODE STU4 (hl7.fhir.us.mcode 4.0.0): Tumor Marker Test Profile
- **Hinweise:** Dient der Abgrenzung des SCLC von Karzinoiden und anderen Differenzialdiagnosen.

### 21. `pdl1TumorProportionScore`

- **Bezeichnung:** PD-L1-Expression (Tumor Proportion Score)
- **Definition:** Anteil der Tumorzellen mit PD-L1-Expression in Prozent (TPS). Der Wert steuert Immuntherapie in fast allen Stadien.
- **Abschnitt:** pathologie-molekular · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** decimal · **Werte / Einheit:** 0–100 %; Entscheidungsschwellen der Quelle: < 1 %, ≥ 1 %, ≥ 50 %. Ersatzweise Immunzell-Score: IC ≥ 10 % (Abb. 7, Fußnote 2)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.2.1 Erstdiagnose; Absatz vor Tabelle 3; Druckfassung S. 12; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „unverzichtbar“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die Testung auf molekulare Marker sowie auf die Expression von PD-L1 ist ab Stadium IB unverzichtbar für die weitere Therapiestratifizierung.“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.6.2 Stadium IVB mit multiplen Metastasen; Abbildung 7, Fußnote 1; Druckfassung S. 35; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Abbildungsfußnote) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „PD-L1 TPS - Expression von PD-L1 auf Tumorzellen, quantifiziert nach dem Tumor Proportion Score (TPS)“
- **Standards (Profilname geprüft):** mCODE STU4 (hl7.fhir.us.mcode 4.0.0): Tumor Marker Test Profile
- **Hinweise:** Onkopedia formuliert „unverzichtbar“, vergibt aber keinen Grad; Priorität A ist zu erwägen, wenn S3-Leitlinie oder Register das Feld verlangen. Beim SCLC ist PD-L1 laut SCLC Kap. 6.1.1.4.1.5 nicht prädiktiv; das Element gilt also nur für NSCLC. Antikörperklon und Testverfahren nennt die Quelle nicht.

### 22. `oncogenicDriverAlteration`

- **Bezeichnung:** Therapierelevante genetische Alteration (Treiberalteration)
- **Definition:** Ergebnis der molekularen Diagnostik am Tumor je untersuchtem Gen: Art der Alteration und ob sie nachgewiesen wurde. Bei EGFR gehört die Mutationsgruppe dazu, nach der die Leitlinie die Therapie wählt.
- **Abschnitt:** pathologie-molekular · **Priorität:** B · **Sensibel:** ja
- **Datentyp:** CodeableConcept · **Werte / Einheit:** Stadium IV: ALK-Translokation | BRAF-V600E-Mutation | EGFR-Mutation Exon 18–21 | HER2-Mutation | KRAS-G12C-Mutation | c-MET-Exon-14-Skipping-Mutation | NTRK-Translokation | RET-Translokation | ROS1-Translokation. Operable Stadien: ALK-Translokation | EGFR del19 und L858R. Je Gen: nachgewiesen | nicht nachgewiesen | nicht untersucht. EGFR-Mutationsgruppe: del19 | L858R (Common Mutations) | UC I (TKI-sensitive atypische Mutationen) | UC II (T790M) | UC III (Exon-20-Insertionen, nicht TKI-sensitiv) | UC IV (weitere; nur in der Überschrift von Kap. 6.1.6.2.1.3.6)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.3.3.2 Stadium IV; erster Absatz mit Aufzählung; Druckfassung S. 20; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „soll“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die Diagnostik Therapie-relevanter Alterationen soll bei allen Pat. im Stadium IV vor Beginn einer medikamentösen Erstlinientherapie erfolgen.“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.3.3.1 Operable Stadien; erster Absatz mit Aufzählung; Druckfassung S. 19; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „erforderlich“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Erforderlich sind Testung auf Marker, die steuernd für die perioperative, systemische Therapie sind.“
- **Fundstelle 3:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.6.2 Stadium IVB mit multiplen Metastasen; Abbildung 6, Fußnote 3; Druckfassung S. 34; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Abbildungsfußnote) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „UC I – EGFR TKI-sensitive Punktmutationen oder Duplikationen in den Exonen 18-21 … UCII – Mutation T790M im Exon 20 allein oder in Kombination mit anderen Mutationen; UC III – nicht EGFR TKI-sensitive Exon 20 Insertionen“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Genetische_Variante (Observation); mCODE STU4 (hl7.fhir.us.mcode 4.0.0): Genomic Variant Profile; mCODE STU4 (hl7.fhir.us.mcode 4.0.0): Genomics Report Profile
- **Hinweise:** Der Katalog hat bisher nur das Ergebnis der erneuten Testung bei Resistenz (molecularResistanceFinding), nicht das Ausgangsergebnis. Tab. 3 nennt für Stadium IV „BRAF V600 Mutation“, Kap. 5.3.3.2 „BRAF V600E Mutation“. Onkopedia formuliert „soll“, vergibt aber keinen Grad; Priorität A ist zu erwägen, wenn S3-Leitlinie oder Register das Feld verlangen. Genetische Daten: sensibel. Gegenprüfung: Der Kandidat egfrMutationSubtype ist hier eingegliedert (dritte Fundstelle): Die Mutationsgruppe folgt aus der kodierten Variante und braucht kein eigenes Element.

### 23. `molecularTestSpecimenType`

- **Bezeichnung:** Untersuchungsmaterial der molekularen Diagnostik
- **Definition:** Material, an dem die molekulare Diagnostik erfolgte: Tumorgewebe oder Blut (Liquid Biopsy).
- **Abschnitt:** pathologie-molekular · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** Gewebe | Liquid Biopsy
- **Bezug zum Katalog:** ergaenzt molecularRetestingCtdna
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.3.3.2 Stadium IV; Absatz nach der Aufzählung; Druckfassung S. 20; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „soll“ / „empfohlen“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die Diagnostik soll am Gewebe erfolgen. Falls nicht genügend Material vorhanden oder die Biopsie einer informativen Läsion aufgrund des Punktionsrisikos nicht vertretbar ist, wird die Durchführung einer Liquid Biopsy empfohlen.“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Specimen (Specimen); mCODE STU4 (hl7.fhir.us.mcode 4.0.0): Human Specimen Profile
- **Hinweise:** molecularRetestingCtdna unterscheidet ctDNA und Re-Biopsie schon, aber nur bei Progress. Für die Erstdiagnostik fehlt die Angabe.

### 24. `molecularTestMethod`

- **Bezeichnung:** Methode der molekularen Diagnostik
- **Definition:** Verfahren der molekularen Diagnostik: DNA-basierte und RNA-basierte Sequenzierung.
- **Abschnitt:** pathologie-molekular · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** DNA-basierte Diagnostik | RNA-Sequenzierung | beide parallel
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.3.3.2 Stadium IV; vorletzter Absatz; Druckfassung S. 20; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollte“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die RNA Sequenzierung hat für Genfusionen (ALK, RET, ROS, NTRK) sowie für die c-MET Exon 14 Skipping Mutationen im Vergleich zu einer DNA-basierten Diagnostik eine höhere Sensitivität und sollte deswegen ergänzend bzw. parallel durchgeführt werden.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Andere Verfahren (z. B. Immunhistochemie, FISH) nennt die Quelle in diesem Kapitel nicht. Ein negatives Ergebnis ist nur mit der Methode richtig zu lesen.

### 25. `molecularDiagnosticsTurnaroundTime`

- **Bezeichnung:** Dauer der molekularen Diagnostik
- **Definition:** Zeit vom Auftrag bis zum Befund der molekularen Diagnostik in Arbeitstagen, abgeleitet aus Auftrags- und Befunddatum.
- **Abschnitt:** pathologie-molekular · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** integer · **Werte / Einheit:** Arbeitstage; Zielwert der Quelle: ≤ 10
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.3.3.2 Stadium IV; vorletzter Absatz; Druckfassung S. 20; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „soll“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die molekularbiologische Diagnostik soll zielgerichtet, umfassend, gewebesparend, integriert, qualitätsgesichert und zeitnah (≤10 Arbeitstage) erfolgen.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Als Datenelemente genügen Auftragsdatum und Befunddatum; die Dauer ist dann berechnet. Start- und Endpunkt der Frist legt die Quelle nicht fest.

### 26. `molecularTumorBoardReview`

- **Bezeichnung:** Vorstellung im molekularen Tumorboard
- **Definition:** Datum und Empfehlung der Beratung eines molekularen Befunds im molekularen Tumorboard.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** Datum; Anlass: Resistenzbiopsie | atypische EGFR-Mutation | BRAF-Mutation außerhalb V600 | sonstiger; Empfehlung als Text oder Dokumentverweis
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.6.2.1.3.1 EGFR Mutationen del19 und L858R (Common Mutations); Absatz zum Progress unter TKI; Druckfassung S. 39; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollte“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Das Ergebnis der Resistenzbiopsie sollte in einem molekularen Tumorboard besprochen werden.“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.6.2.1.3.2 Atypische EGFR Mutationen (Uncommon Mutations, UC); erster Absatz; Druckfassung S. 40; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollten“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Diese Einzelfallentscheidungen sollten in interdisziplinären molekularen Tumorboards getroffen werden.“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Tumorkonferenz (CarePlan; das Profil hat einen eigenen Abschnitt für die Empfehlung eines molekularen Tumorboards, „activity:extended“; Inhalt nicht geprüft)
- **Hinweise:** Kap. 6.1.6.2.1.2 nennt denselben Schritt für BRAF-Mutationen außerhalb V600: „Hier sollte ein molekulares Tumorboard konsultiert werden.“ tumorBoardDecision im Katalog meint das allgemeine Tumorboard. Gegenprüfung: Die MII führt ein eigenes Modul „Molekulares Tumorboard“; es wurde nicht gelesen.

### 27. `functionalOperabilityAssessment`

- **Bezeichnung:** Funktionelle Operabilität
- **Definition:** Ergebnis der Beurteilung, ob die Patient:in die geplante Resektion nach Lungenfunktion und kardiovaskulärem Risiko verträgt.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** funktionell operabel | funktionell inoperabel (weitere Abstufungen nennt die Quelle nicht)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.1 Stadium IA; zweiter Absatz; Druckfassung S. 23; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text mit Handlungsfolge) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die ablative Strahlentherapie (SABR oder SBRT) ist eine potenzielle Alternative als primäre Therapiemaßnahme, vor allem bei funktionell inoperablen Pat.“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.4.3 Stadium IIIA3, Stadium IIIB T3N2; erste Option der Aufzählung; Druckfassung S. 28; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text mit Handlungsfolge) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die Entscheidung im Tumorboard wird wesentlich von der funktionellen Operabilität, dem Allgemeinzustand, den vorhandenen Komorbiditäten und der lokalen Expertise des multimodalen Behandlungsteams bestimmt.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Verwandt: Screening-Entwurf medicalSuitabilityProfile (Eignung für eine kurative Behandlung vor Teilnahme am Screening) und tumorBoardDecision (Freitext).

### 28. `geriatricAssessment`

- **Bezeichnung:** Geriatrisches Assessment
- **Definition:** Angabe, ob und mit welchem Instrument ein geriatrisches Assessment erfolgte, mit Datum und Ergebnis.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** Instrument und Ergebnis; die Quelle hebt Tests zu Mobilität und Komorbidität hervor und nennt keine Instrumente beim Namen
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.6.2 Geriatrisches Assessment; erster Satz; Druckfassung S. 21; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „empfohlen“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Zur objektiven Erfassung des Allgemeinzustands wird die Verwendung von Instrumenten des Geriatrischen Assessment empfohlen, siehe Wissensdatenbank Geriatrisches Assessment.“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 5.6 Allgemeinzustand und Komorbidität; zweiter Absatz; Druckfassung S. 15; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „empfohlen“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Zur objektiven Erfassung des Allgemeinzustands wird bei älteren Pat. die Verwendung von Instrumenten des Geriatrischen Assessment empfohlen, siehe Wissensdatenbank Geriatrisches Assessment.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Die Instrumente stehen in der Onkopedia-Wissensdatenbank „Geriatrisches Assessment“ (nicht gelesen). Verwandt: standardizedAssessmentScore (Hausarztpraxis) und functionalStatus (Palliativ).

### 29. `pretherapeuticTumorBoardPresentation`

- **Bezeichnung:** Vorstellung im interdisziplinären Tumorboard vor Therapiebeginn
- **Definition:** Datum der Vorstellung im interdisziplinären Tumorboard mit Zeitpunkt im Verlauf und beteiligten Fachdisziplinen.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** dateTime · **Werte / Einheit:** Datum; Zeitpunkt: prätherapeutisch (Quelle) | postoperativ | nach Induktion | bei Rezidiv oder Progress (Vorschlag, nicht aus der Quelle); beteiligte Disziplinen
- **Bezug zum Katalog:** ergaenzt tumorBoardDecision
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1 Therapiestruktur; Abbildung 4, Fußnote 2; Druckfassung S. 22; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „soll“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die Festlegung der individuellen Therapie soll in einem interdisziplinären Tumorboard unter Beteiligung aller diagnostisch und therapeutische tätigen Disziplinen erfolgen.“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.4.3 Stadium IIIA3, Stadium IIIB T3N2; zweiter Absatz; Druckfassung S. 28; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text mit Handlungsfolge) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Das Vorgehen wird prätherapeutisch im Rahmen interdisziplinärer Tumorkonferenzen festgelegt.“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Tumorkonferenz (CarePlan; Typ der Therapieplanung: praeth | postop | postth | ther)
- **Hinweise:** tumorBoardDecision hält den Beschluss als Text für die Hausarztpraxis fest. Datum, Zeitpunkt im Verlauf und Disziplinen fehlen dort als eigene Angaben. Onkopedia formuliert „soll“, vergibt aber keinen Grad; Priorität A ist zu erwägen, wenn S3-Leitlinie oder Register das Feld verlangen. Gegenprüfung: Die MII-Werteliste kennt prätherapeutisch, postoperativ, posttherapeutisch und „Therapieplanung ohne Tumorkonferenz“; „nach Induktion“ und „bei Rezidiv oder Progress“ stehen dort nicht.

### 30. `resectabilityAssessment`

- **Bezeichnung:** Resektabilität
- **Definition:** Vor Therapiebeginn festgelegte Einschätzung, ob der Tumor vollständig (R0) entfernt werden kann.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** resektabel | potenziell resektabel | nicht resektabel
- **Bezug zum Katalog:** ergaenzt tumorBoardDecision
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1 Therapiestruktur; Abbildung 4, Fußnote 6; Druckfassung S. 22; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Abbildungsfußnote) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „In der Regel wird die Resektabilität vor Beginn der Therapie festgelegt.“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.4.1.2 Adjuvante systemische Therapie im resektablen Stadium III; zweiter Satz; Druckfassung S. 27; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollte“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Grundvoraussetzung der interdisziplinären Diskussion und kritischen Bewertung unter aktiver Beteiligung der Thoraxchirurgie sollte immer die Wahrscheinlichkeit des operativen Erreichens einer kompletten Tumorresektion (R0) sein.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Gegenprüfung: tumorBoardDecision nennt die Resektabilität in der Definition, aber nur als Freitext; der Bezug wurde deshalb von „neu“ auf „ergaenzt“ gesetzt. Neu wäre die kodierte Angabe. Abbildung 4 trennt die Pfade „resektabel“ und „nicht resektabel“ (im Bildtext geprüft); „potentiell resektabel“ steht in Tab. 8 (Stadium IIIA3).

### 31. `clinicalTrialParticipation`

- **Bezeichnung:** Studienteilnahme
- **Definition:** Angabe, ob die Behandlung in einer klinischen Studie geprüft, angeboten oder durchgeführt wurde, mit Studienkennung.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** geprüft, keine passende Studie | angeboten | eingeschlossen | abgelehnt; Studienkennung (z. B. Registernummer) – Vorschlag, die Quelle nennt keine Werteliste
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1 Therapiestruktur; zweiter Absatz; Druckfassung S. 22; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollen“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Wenn möglich und wann immer möglich, sollen Pat. im Rahmen klinischer Studien behandelt werden.“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 6.1.1 Erstlinientherapie; dritter Absatz (vor Abbildung 5); Druckfassung S. 16; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollen“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Wenn immer möglich, sollen Pat. im Rahmen klinischer Studien behandelt werden.“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Studienteilnahme (Observation; Werte J | N | U, Verweis auf die Studie)
- **Hinweise:** Onkopedia formuliert „sollen“, vergibt aber keinen Grad; Priorität A ist zu erwägen, wenn Register oder Zertifizierung das Feld verlangen (dort zu prüfen).

### 32. `performanceStatusLimitationCause`

- **Bezeichnung:** Ursache des eingeschränkten Allgemeinzustands
- **Definition:** Angabe, ob ein eingeschränkter ECOG-Status durch den Tumor oder durch Begleiterkrankungen bedingt ist.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** tumorbedingt | durch Komorbidität bedingt (beide aus der Quelle) | beides | unklar (Vorschlag)
- **Bezug zum Katalog:** ergaenzt ecogPerformanceStatusSurveillance
- **Fundstelle 1:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 6.1.2.2 Systemischer Progress – Zweitlinientherapie; Absatz zur disseminierten Progression; Druckfassung S. 29; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text mit Handlungsfolge) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Bei disseminierter Progression bzw. Rezidiv besteht bei Pat. mit ECOG PS 0-2 und mit krankheitsbedingtem ECOG PS 3 die Indikation zu einer systemischen Zweitlinientherapie.“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 6.1.1.4.1.4 Ältere Pat. mit Performance Score 2; Absatz zu Pat. mit Performance Score 2; Druckfassung S. 24; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text mit Handlungsfolge) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Im Falle einer durch Tumorlast bedingten PS2-Situation ist die Gabe einer zusätzlichen Immuntherapie trotz fehlender Studiendaten gerechtfertigt.“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Allgemeiner_Leistungszustand_ECOG (Observation; nur der ECOG-Wert, nicht die Ursache); mCODE STU4 (hl7.fhir.us.mcode 4.0.0): ECOG Performance Status Profile (nur der ECOG-Wert, nicht die Ursache)
- **Hinweise:** Der ECOG-Wert selbst ist vorhanden (ecogPerformanceStatus, ecogPerformanceStatusSurveillance). Neu ist die Ursache als Attribut. Ein eigenes Element für den ECOG-Status bei Erstdiagnose fehlt im Katalog; NSCLC Kap. 5.6 nennt ihn als übliche Angabe.

### 33. `preoperativeLungFunctionAssessment`

- **Bezeichnung:** Lungenfunktionsdiagnostik vor Operation
- **Definition:** Datum und Umfang der Lungenfunktionsprüfung zur Beurteilung der funktionellen Operabilität.
- **Abschnitt:** operation · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** Spirometrie mit FEV1 und TLCO (Methoden der ersten Wahl) | Ganzkörperplethysmographie | arterielle Blutgase in Ruhe (die Spiroergometrie aus derselben Tabelle ist der eigene Kandidat cardiopulmonaryExerciseTest)
- **Bezug zum Katalog:** ergaenzt pulmonaryFunctionTest
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.6.1 Klinische und funktionelle Operabilität; Tabelle 10, Zeile „Spirometrie: FEV1, TLCO“ und Fußnote 2; Druckfassung S. 21; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Tabelle, Spalte „Anmerkung“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Methoden der ersten Wahl … TLCO – CO-Transferfaktor (CO-Diffusionskapazität), früher und in den USA auch als DLCO bezeichnet“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** pulmonaryFunctionTest, fev1PercentPredicted und dlcoPercentPredicted gelten bisher nur für die Nachsorge. Vorschlag: dieselben Messwerte auch präoperativ führen; Ganzkörperplethysmographie und Blutgase in Ruhe als weitere Ausprägungen. Schwellenwerte nennt Onkopedia nicht, es verweist auf den Algorithmus von ERS und ESTS. Gegenprüfung: Die Anmerkung „Methoden der ersten Wahl“ steht in Tab. 10 in der Zeile „Spirometrie: FEV1, TLCO“.

### 34. `cardiopulmonaryExerciseTest`

- **Bezeichnung:** Spiroergometrie
- **Definition:** Datum und Ergebnis der Spiroergometrie vor einer geplanten Lungenresektion.
- **Abschnitt:** operation · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** Datum; Messgrößen und Schwellen nennt die Quelle nicht
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.6.1 Klinische und funktionelle Operabilität; Tabelle 10, Zeile „Spiroergometrie“; Druckfassung S. 21; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Tabelle, Spalte „Anmerkung“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „bei Pat. mit Einschränkung von FEV1 und / oder Diffusionskapazität (TLCO), oder anderen limitierenden kardiovaskulären Risiken bzw. Begleiterkrankungen“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Die maximale Sauerstoffaufnahme als übliche Messgröße steht nicht in Onkopedia (hier nicht bestätigt); dafür ist der S3-Auszug maßgeblich.

### 35. `predictedPostoperativeLungFunction`

- **Bezeichnung:** Erwartete postoperative Lungenfunktion
- **Definition:** Vor der Operation berechnete Lungenfunktion nach der geplanten Resektion.
- **Abschnitt:** operation · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** decimal · **Werte / Einheit:** Einheit und Messgrößen nennt die Quelle nicht (nur „zu erwartende postoperative Lungenfunktion“)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.6.1 Klinische und funktionelle Operabilität; erster Absatz; Druckfassung S. 20; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „zu berücksichtigen“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Wenn keine primären Kontraindikationen gegen eine Operation bestehen, sind vor allem die zu erwartende postoperative Lungenfunktion (siehe Tabelle 10) und das perioperative kardiovaskuläre Risiko zu berücksichtigen (siehe Tabelle 11).“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Messgrößen (z. B. erwartete FEV1 und TLCO in Prozent vom Soll) und Grenzwerte stehen nicht in Onkopedia; sie sind aus der S3-Leitlinie oder dem ERS/ESTS-Algorithmus zu übernehmen.

### 36. `perioperativeCardiacRiskCategory`

- **Bezeichnung:** Perioperatives kardiovaskuläres Risiko
- **Definition:** Einstufung des kardiovaskulären Risikos vor der Operation anhand klinischer Prädiktoren nach ACC/AHA.
- **Abschnitt:** operation · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** hoch (z. B. instabile koronare Herzkrankheit, dekompensierte Herzinsuffizienz, signifikante Arrhythmien, schwere Herzklappenerkrankung) | mittel (z. B. leichte Angina pectoris, früherer Myokardinfarkt, kompensierte Herzinsuffizienz, Diabetes mellitus) | gering (z. B. Alter > 70 Jahre, abnormes EKG, geringe Belastbarkeit, Z. n. Apoplex)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.6.1 Klinische und funktionelle Operabilität; Tabelle 11 (Titel und Zeilen); Druckfassung S. 21; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Tabelle, keine Empfehlung) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Klinische Prädiktoren eines erhöhten, perioperativen, kardiovaskulären Risikos (nach American College of Cardiology (ACC) und American Heart Association (AHA)) [66]“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Die Tabelle stützt sich auf eine ältere ACC/AHA-Quelle (Literaturstelle [66], nicht geöffnet). Ob die S3-Leitlinie ein anderes Instrument nennt, ist im S3-Auszug zu prüfen. comorbidity im Katalog führt die Diagnosen, nicht die Risikoklasse.

### 37. `lungResectionType`

- **Bezeichnung:** Art der Lungenresektion
- **Definition:** Art der durchgeführten Resektion am Primärtumor mit Datum und Zugang.
- **Abschnitt:** operation · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** Lobektomie (Standard) | anatomische Segmentresektion (Tumoren ≤ 2 cm) | Pneumonektomie | Lobektomie mit Bronchus- bzw. Gefäßmanschettenresektion | Keilresektion (nur SCLC-Datenbankanalyse). Zugang als eigenes Attribut: videoassistiert (VATS) | offen
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.2.1.1 Primärtumor; erster Absatz; Druckfassung S. 51; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „Standard“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die Operation ist die Hauptmodalität bei kurativem Anspruch, Voraussetzung ist die Durchführung einer anatomischen Lungenresektion, Standard ist die Lobektomie [82, 117].“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.2.1.1 Primärtumor; erster Absatz, zweiter Satz; Druckfassung S. 51; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollte“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Bei gegebener Resektabilität für ein minimal-invasives Operationsverfahren (cT1-3, cN0-1) sollte die Lobektomie videoassistiert durchgeführt werden (VATS-Lobektomie).“
- **Fundstelle 3:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 6.1.1.1 Stadium I-IIA (Very Limited Disease, VLD); Absatz zur Datenbankanalyse zum Ausmaß der Resektion; Druckfassung S. 17; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollte“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Somit sollte bei primärer Operation diese in Form einer Lobektomie mit systematischer Lymphadenektomie erfolgen.“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Operation (Procedure); mCODE STU4 (hl7.fhir.us.mcode 4.0.0): Cancer-Related Surgical Procedure Profile
- **Hinweise:** curativeTreatmentModality (Nachsorge) und cancerTreatmentHistory (Hausarztpraxis) fassen die Operation nur als Modalität zusammen, teils mit OPS-Dreistellern. Die Art der Resektion fehlt als eigene Angabe.

### 38. `lymphNodeDissectionExtent`

- **Bezeichnung:** Ausmaß der Lymphknotenentfernung
- **Definition:** Ausmaß der Lymphknotenentfernung bei der Tumoroperation.
- **Abschnitt:** operation · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** systematische Lymphknotendissektion | systematisches Lymphknotensampling | punktuelles Lymphknotensampling
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.2.1.2 Lymphknoten; Aufzählung; Druckfassung S. 52; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „als Standard empfohlen“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Systematische Lymphknotendissektion: Dabei werden in vordefinierten Kompartimenten (interlobär, hilär und mediastinal) alle Lymphknotenstationen und die dort vorhandenen Lymphknoten komplett entfernt. … Es wird als Standard empfohlen [117].“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Anzahl_Untersuchte_Lymphknoten und MII_PR_Onko_Anzahl_Befallene_Lymphknoten (Observation; Anzahl der Lymphknoten, nicht das Ausmaß der Dissektion – verwandt, nicht deckungsgleich)
- **Hinweise:** Kap. 6.1.4.2 macht die Entscheidung über eine postoperative Bestrahlung davon abhängig, ob eine systematische Dissektion erfolgte, und nennt kapselüberschreitende Lymphknotenmetastasen als weiteres Kriterium.

### 39. `residualTumorClassification`

- **Bezeichnung:** Residualtumor (R-Klassifikation)
- **Definition:** Angabe, ob nach der Resektion Tumor zurückgeblieben ist.
- **Abschnitt:** operation · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** R0 | R1 | R2
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.2 Stadium IB; zweiter Absatz; Druckfassung S. 23; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „nur indiziert“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Eine adjuvante Bestrahlung ist nur indiziert nach inkompletter Resektion (R1, R2), wenn eine Nachresektion nicht möglich ist.“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 8.1 Operation; dritter Absatz; Druckfassung S. 33; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, Zielvorgabe) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Ziel der Operation ist die R0 Resektion.“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Residualstatus (Observation; Codes R0 | R1 | R1(is) | R1(cy+) | R2 | RX | U)
- **Hinweise:** Die Ausprägungen R0, R1 und R2 werden in der Quelle verwendet, aber nicht definiert. Die R-Klassifikation steuert adjuvante Bestrahlung und Systemtherapie (Kap. 6.1.1 bis 6.1.4).

### 40. `pathologicResponseAfterNeoadjuvantTherapy`

- **Bezeichnung:** Pathologisches Ansprechen nach neoadjuvanter Therapie
- **Definition:** Am Operationspräparat festgestelltes Ansprechen auf die neoadjuvante Therapie.
- **Abschnitt:** operation · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** pCR (pathologische Komplettremission) | non-pCR
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1 Therapiestruktur; Abbildung 4, Fußnote 11; Druckfassung S. 22; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Abbildungsfußnote) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Der Stellenwert der Therapie mit Pembrolizumab bei Erreichen einer pathologischen Komplettremission (pCR) wird derzeit diskutiert. Möglicherweise profitieren insbesondere Pat. mit einer non-PCR von der adjuvanten CPI Therapie.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Abbildung 4 enthält die Beschriftungen „oder Non-pCR“ und „adjuvante Immuntherapie“ (Gegenprüfung: im Bildtext der Abbildung bestätigt; die Anordnung der Pfade wurde nicht ausgewertet). Weitere Abstufungen (z. B. Anteil vitaler Tumorzellen) nennt die Quelle nicht.

### 41. `radiotherapyTechniqueAndTarget`

- **Bezeichnung:** Strahlentherapie: Zielgebiet und Technik
- **Definition:** Zielgebiet und Technik einer Strahlentherapie mit Beginn und Ende; bei Schädelbestrahlung auch, ob der Hippocampus geschont wurde.
- **Abschnitt:** strahlentherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** Technik: stereotaktisch (SABR/SBRT) | konventionell fraktioniert | hyperfraktioniert (akzeleriert; CHART); Hippocampus-Schonung bei Schädelbestrahlung: ja | nein. Zielgebiet (aus mehreren Kapiteln zusammengestellt, keine Liste der Quelle): Primärtumor/Thorax | Mediastinum (postoperativ) | Schädel (prophylaktisch, Ganzhirn, stereotaktisch) | Knochen | Tumorbett
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.2.2.1 Alleinige Strahlentherapie; erster Absatz mit Aufzählung; Druckfassung S. 52; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Aufzählung von Optionen) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Optionen sind: … hyperfraktioniert (CHART) … konventionell fraktioniert mit ≥60 Gy … stereotaktisch“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 6.1.1.3 PCI: prophylaktische Schädelbestrahlung im Stadium LD; Absatz zur Hippocampus-Schonung; Druckfassung S. 20; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, keine Empfehlung) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Eine Hippocampus-Schonung reduziert somit nicht die Wirksamkeit der PCI und verschlechtert nicht das Überleben.“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Strahlentherapie (Procedure); MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Strahlentherapie_Bestrahlung_Strahlentherapie (Procedure; Zielgebiet in bodySite, Applikationsart und Boost als Erweiterungen); mCODE STU4 (hl7.fhir.us.mcode 4.0.0): Radiotherapy Course Summary Profile; mCODE STU4 (hl7.fhir.us.mcode 4.0.0): Radiotherapy Volume Profile
- **Hinweise:** curativeTreatmentModality kennt nur „alleinige Strahlentherapie“ und „Radiochemotherapie“ als Modalität. Technik und Zielgebiet fehlen. SCLC Kap. 8.2.3 nennt die symptomorientierte Bestrahlung, auch als Notfallmaßnahme bei oberer Einflussstauung oder Myelonkompression; die Intention (kurativ, palliativ) gehört deshalb als Attribut dazu. Gegenprüfung: Die Hippocampus-Schonung stammt aus dem aufgelösten Kandidaten pciDoseAndHippocampalSparing (zweite Fundstelle). Die Quelle empfiehlt sie nicht ausdrücklich; der Nutzen für die Kognition sei „nicht eindeutig gesichert“ (SCLC Kap. 6.1.1.3).

### 42. `radiotherapyDoseFractionation`

- **Bezeichnung:** Strahlentherapie: Dosis und Fraktionierung
- **Definition:** Gesamtdosis, Einzeldosis und Zahl der Fraktionen einer Strahlentherapie.
- **Abschnitt:** strahlentherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** Quantity · **Werte / Einheit:** Gesamtdosis in Gy; Einzeldosis in Gy; Fraktionen (Anzahl); Fraktionen pro Tag (1 oder 2). Beispiele der Quelle: SCLC 45 Gy mit 2 × 1,5 Gy täglich oder bis 66 Gy mit 1,8–2,0 Gy; Pancoast 40–50 Gy; PCI 25 Gy in 10 Fraktionen oder 30 Gy in 10–15 Fraktionen
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 6.1.1.2 Stadium IIB und III (Limited Disease, LD); dritter Absatz (Strahlentherapieoptionen, vor Tabelle 7); Druckfassung S. 18; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „bevorzugt“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die bevorzugten Strahlentherapieoptionen sind eine hyperfraktionierte, akzelerierte Strahlentherapie mit 2 x täglich 1,5 Gy bis zu einer Gesamtdosis von 45 Gy … oder eine konventionell fraktionierte, einmal tägliche Radiotherapie mit 1,8 bis 2,0 Gy ED und einer Gesamtdosis von bis zu 66 Gy.“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.5 Pancoast-Tumor; dritter Absatz; Druckfassung S. 30; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text mit Handlungsfolge) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die Strahlentherapie wird mit 40 – 50 Gy, konventionell dosiert oder hyperfraktioniert akzeleriert, durchgeführt.“
- **Fundstelle 3:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 8.2.2 Prophylaktische Schädelbestrahlung; erster Absatz mit Aufzählung; Druckfassung S. 34; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Aufzählung von Optionen) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Mögliche Bestrahlungsschemata sind … 25 Gy in 10 Fraktionen … 30 Gy in 10-15 Fraktionen“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Strahlentherapie_Bestrahlung_Strahlentherapie (Procedure; Erweiterungen Gesamtdosis und Einzeldosis); mCODE STU4 (hl7.fhir.us.mcode 4.0.0): Radiotherapy Dose Delivered To Volume Extension; mCODE STU4 (hl7.fhir.us.mcode 4.0.0): Radiotherapy Number of Sessions Extension
- **Hinweise:** SCLC Kap. 8.2.1 nennt für die konventionelle Fraktionierung 60–66 Gy, Kap. 6.1.1.2 „bis zu 66 Gy“. SCLC Kap. 8.2.1 verlangt zudem, Dosisreduktionen und Therapieabbrüche zu vermeiden; die Abweichung vom Plan wäre ein weiteres mögliches Attribut. Gegenprüfung: Das Schema der prophylaktischen Schädelbestrahlung aus dem aufgelösten Kandidaten pciDoseAndHippocampalSparing steht jetzt hier (dritte Fundstelle). Ob eine PCI erfolgte, steht in prophylacticCranialIrradiationStatus.

### 43. `chemoradiotherapySequencing`

- **Bezeichnung:** Abfolge von Chemo- und Strahlentherapie
- **Definition:** Angabe, ob Chemotherapie und Bestrahlung gleichzeitig oder nacheinander gegeben wurden, und in welchem Zyklus die Bestrahlung begann.
- **Abschnitt:** strahlentherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** simultan | sequenziell (konsekutiv); beim SCLC zusätzlich: Zyklus bei Beginn der Bestrahlung (integer; Ziel: spätestens Zyklus 3)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 6.1.1.2.2 Erläuterungen zur Simultanen Chemo-Strahlentherapie; Beginn des Kapitels; Druckfassung S. 19; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „präferiert“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die simultane Chemo-Strahlentherapie ist dem konsekutiven Vorgehen überlegen und ist daher die präferierte Therapieoption, sofern sie zeitgerecht und in der geplanten Dosierung verabreicht werden kann [68].“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 6.1.1.2 Stadium IIB und III (Limited Disease, LD); zweiter Absatz (Chemotherapie, vor Tabelle 7), letzter Satz; Druckfassung S. 17; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollte“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die Strahlentherapie sollte spätestens mit Beginn des dritten Zyklus gestartet werden.“
- **Fundstelle 3:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.4.4 Stadium IIIA4, Stadium IIIB; erster Absatz; Druckfassung S. 29; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text mit Handlungsfolge) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Bei der Radiochemotherapie ist die simultane Komponente der Behandlung einer alleinigen sequenziellen Applikation überlegen.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Gegenprüfung: Die MII-Erweiterung „Stellung zur OP“ (Strahlentherapie und Systemtherapie) beschreibt die Stellung zur Operation, nicht die Abfolge von Chemo- und Strahlentherapie. Ein passendes Standardziel ist nicht bestätigt.

### 44. `brainMetastasisLocalTherapy`

- **Bezeichnung:** Lokale Therapie von Hirnmetastasen
- **Definition:** Art und Datum der lokalen Behandlung von Hirnmetastasen oder die Entscheidung, zunächst nur zu kontrollieren.
- **Abschnitt:** strahlentherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** Resektion (mit Tumorbettbestrahlung) | Radiochirurgie / stereotaktische Bestrahlung | Ganzhirnbestrahlung (ggf. hippocampusschonend) | Abwarten mit MRT-Kontrollen unter Systemtherapie
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.3.4 Hirnmetastasen; zweiter Satz; Druckfassung S. 65; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „empfohlen“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Bei isolierten, resektablen Hirnmetastasen werden die lokale chirurgische Therapie oder die gezielte lokale Bestrahlung (Gamma-Knife, Cyber-Knife, stereotaktische Bestrahlung) empfohlen.“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 8.4.2 Hirnmetastasen; zweiter Satz; Druckfassung S. 39; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „Therapie der Wahl“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Bei symptomatischen Pat. mit multiplen Herden ist die Ganzhirnbestrahlung die Therapie der Wahl.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** NSCLC Kap. 6.1.6.1 rät bei Oligometastasierung von der Ganzhirnbestrahlung ab (kognitive und neurologische Langzeitfolgen). Die Steroidgabe bei symptomatischen Metastasen ist hier nicht als Element vorgeschlagen.

### 45. `responseAfterChemoradiotherapy`

- **Bezeichnung:** Ansprechen nach definitiver Radiochemotherapie
- **Definition:** Ansprechen des Tumors nach Abschluss der definitiven Radiochemotherapie. Es entscheidet mit über die Konsolidierung mit Durvalumab oder Osimertinib.
- **Abschnitt:** strahlentherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** CR | PR | NC (keine Veränderung) | Progress
- **Bezug zum Katalog:** ergaenzt recistResponse
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1 Therapiestruktur; Abbildung 4, Fußnote 4; Druckfassung S. 22; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Abbildungsfußnote) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „CR – komplette Remission, PR – partielle Remission, NC – keine Veränderung (no change)“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.4.4 Stadium IIIA4, Stadium IIIB; dritter Absatz; Druckfassung S. 30; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text mit Handlungsfolge) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Der definitiven Radiochemotherapie folgt Durvalumab für 1 Jahr als konsolidierende Immuntherapie bei Pat. ohne Krankheitsprogress, ohne Zeichen einer Pneumonitis und mit einer PD-L1-Expression ≥1 %, siehe Kapitel 6.1.4.3.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** recistResponse gilt bisher für die Verlaufskontrolle unter Systemtherapie und kennt SD statt NC. Vorschlag: dasselbe Element nach Radiochemotherapie nutzen. Beim SCLC gilt dasselbe für Durvalumab nach Chemo-Strahlentherapie (SCLC Kap. 6.1.1.2.1, „fehlendem Progress“). Gegenprüfung: Die weiteren Bedingungen der Konsolidierung (keine Pneumonitis, PD-L1 ≥ 1 %) standen in der Werteliste. Sie sind eigene Angaben (postTherapyComplication, pdl1TumorProportionScore) und dort gestrichen.

### 46. `systemicTherapySetting`

- **Bezeichnung:** Stellung der Systemtherapie im Behandlungskonzept
- **Definition:** Angabe, in welcher Rolle eine Systemtherapie gegeben wird.
- **Abschnitt:** systemtherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** neoadjuvant | adjuvant | perioperativ (neoadjuvant und adjuvant) | simultan zur Strahlentherapie | konsolidierend nach Radiochemotherapie | Erhaltung | nicht-kurativ (mit Therapielinie)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.2.3 Medikamentöse Therapie; erster Absatz; Druckfassung S. 53; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, keine Empfehlung) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Systemische Tumortherapie wird beim nicht-kleinzelligen Lungenkarzinom eingesetzt in der primären neoadjuvanten und der adjuvanten Situation, in Kombination mit Strahlentherapie und in der nicht-kurativ intendierten Behandlungssituation, siehe Abbildungen 4, 5, 6 und 7.“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Systemische_Therapie (Procedure; Erweiterungen „Stellung zur OP“: O | A | N | I | Z | S, und „Intention“); MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Systemische_Therapie_Medikation (MedicationStatement); mCODE STU4 (hl7.fhir.us.mcode 4.0.0): Cancer-Related Medication Request Profile; mCODE STU4 (hl7.fhir.us.mcode 4.0.0): Procedure Intent Extension
- **Hinweise:** treatmentIntent kennt nur kurativ und palliativ, treatmentStatus nur laufend, Erhaltung, abgeschlossen, therapiefrei. systemicTherapyRegimen nennt Erhaltung und Konsolidierung in der Definition, aber nicht als auswertbare Angabe. Gegenprüfung: Die MII-Erweiterung „Stellung zur OP“ kennt: ohne Bezug zur operativen Therapie, adjuvant, neoadjuvant, intraoperativ, additiv, Sonstiges. „Erhaltung“, „konsolidierend“ und „simultan zur Strahlentherapie“ fehlen dort.

### 47. `platinumEligibility`

- **Bezeichnung:** Eignung für eine platinbasierte Chemotherapie
- **Definition:** Ärztliche Einschätzung, ob eine platinbasierte Kombinationstherapie möglich ist; beim SCLC zusätzlich, ob Cisplatin möglich ist.
- **Abschnitt:** systemtherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** geeignet | nicht geeignet; Gründe laut Studie: ECOG 2/3, Alter ≥ 70 Jahre, substanzielle Komorbiditäten. SCLC: Cisplatin geeignet | nicht geeignet
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.6.2.2.1.2.3 Nicht für Platin-basierte Chemotherapie geeignet; Abschnitt „CPI“; Druckfassung S. 50; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Studienkriterium, keine Empfehlung) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die fehlende Eignung war definiert durch ECOG Status 2/3, Alter ≥70 Jahre oder ECOG Status 0/1 in Kombination mit substanziellen Komorbiditäten.“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 6.1.1.2 Stadium IIB und III (Limited Disease, LD); zweiter Absatz (Chemotherapie, vor Tabelle 7), vorletzter Satz; Druckfassung S. 17; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text mit Handlungsfolge) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Bei Cisplatin-unfitten Pat. ist Carboplatin eine Alternative.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Abbildung 7 verzweigt an dieser Angabe („geeignet für Platin-basierte Therapie“ / „nicht geeignet“). Eine feste Definition gibt Onkopedia nicht; das Zitat nennt die Einschlusskriterien der IPSOS-Studie. Gegenprüfung: Die Beschriftungen „geeignet für Platin-basierte Therapie“ und „nicht geeignet für Platin-basierte Therapie“ stehen im Bildtext von Abbildung 7.

### 48. `remissionPressureAssessment`

- **Bezeichnung:** Remissionsdruck
- **Definition:** Ärztliche Einschätzung, ob ein rasches Ansprechen nötig ist. Sie entscheidet bei hoher PD-L1-Expression zwischen Immuntherapie allein und Immunchemotherapie.
- **Abschnitt:** systemtherapie · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** boolean · **Werte / Einheit:** ja | nein; Gründe: belastende Symptomatik | hohe Tumorlast | rasches Tumorwachstum
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.6.2.2.1.1 PD-L1 ≥50 %; erster Absatz; Druckfassung S. 45–46; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text mit Handlungsfolge) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die Entscheidung über Mono- oder Kombinationstherapie wird wesentlich durch den Remissionsdruck gesteuert.“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.6.2.2.1.2 Geeignet für Platin-basierte Therapie; erster Absatz; Druckfassung S. 46; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text mit Handlungsfolge) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die Kombination eines CPI mit Platin-basierter Chemotherapie ist auch eine mögliche Alternative Pat. mit hoher PD-L1-Expression und Remissionsdruck durch belastende Symptomatik, hohe Tumorlast bzw. rasches Tumorwachstum.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Der Begriff ist nicht operationalisiert. Als eigenes Element nur sinnvoll, wenn die Begründung der Therapiewahl auswertbar sein soll; sonst Teil von tumorBoardDecision. Gegenprüfung: „Remissionsdruck“ steht nur an den zwei zitierten Textstellen und ist kein Knoten in Abbildung 7 (Bildtext geprüft). Der Kandidat ist ein Grenzfall zwischen Datenelement und Begründung der Therapiewahl.

### 49. `chemotherapyCycleCount`

- **Bezeichnung:** Anzahl der Therapiezyklen
- **Definition:** Zahl der gegebenen Zyklen einer Chemo- oder Immunchemotherapie, mit geplanter Zahl.
- **Abschnitt:** systemtherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** integer · **Werte / Einheit:** Anzahl; Vorgaben der Quelle: NSCLC Stadium IV 4 bzw. 4–6 Zyklen; SCLC 4 (bis 6) Zyklen; adjuvant nach SCLC-Resektion 4 Zyklen
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.6.2.2.1.2.1 Nicht-Plattenepithelkarzinom; Abschnitt „Kein Einsatz von CPI“; Druckfassung S. 48; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollte“ / „sollten“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Bei stabiler Erkrankung (Stable Disease) sollte die Platin-basierte Erstlinientherapie nach 4 Zyklen beendet werden. Bei Ansprechen sollten Kombinationstherapien nach 4-6 Zyklen beendet werden.“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 6.1.1.4.1.7 Durchführung der Therapie und Therapiedauer; zweiter Satz; Druckfassung S. 25; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollte“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Bei Ansprechen sollte die Kombinationstherapie über insgesamt 4 Zyklen durchgeführt werden.“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Systemische_Therapie (Procedure; das Profil hat kein Feld für die Zyklenzahl); mCODE STU4 (hl7.fhir.us.mcode 4.0.0): Cancer-Related Medication Administration Profile
- **Hinweise:** SCLC Kap. 6.1.1.4.1.1 nennt das Erreichen der vollen Platin-Zieldosis einen wichtigen prognostischen Faktor; die Dosisintensität wäre ein weiteres mögliches Attribut.

### 50. `systemicTherapyEndReason`

- **Bezeichnung:** Ende der Systemtherapie: Datum und Grund
- **Definition:** Datum und Grund, aus dem eine Systemtherapie beendet oder gewechselt wurde.
- **Abschnitt:** systemtherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** Progress | Unverträglichkeit / intolerable Toxizität | geplantes Ende (Zyklenzahl oder Dauer erreicht, z. B. 1 Jahr, 2 Jahre, 3 Jahre je nach Substanz) | weitere Gründe nennt die Quelle nicht
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.6.2 Stadium IVB mit multiplen Metastasen; Abbildung 6, Fußnote 8; Druckfassung S. 34; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Abbildungsfußnote) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „PD – progrediente Erkrankung; Therapiewechsel auch bei Unverträglichkeit indiziert“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 6.1.1.4.1.6 Erhaltungstherapie; ganzer Absatz; Druckfassung S. 25; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollte“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Nach kombinierter Chemo-Immuntherapie sollte die Immuntherapie als Erhaltung gemäß Zulassung für mindestens 2 Jahre oder bis zum Progress weitergeführt werden.“
- **Standards (Profilname geprüft):** MII KDS Modul Onkologie 2026.0.3: MII_PR_Onko_Systemische_Therapie (Procedure.outcome = Grund des Therapieendes: E | R | W | A | P | S | V | T | U); mCODE STU4 (hl7.fhir.us.mcode 4.0.0): Treatment Termination Reason Extension (in STU4 als „deprecated“ geführt)
- **Hinweise:** Begrenzte Therapiedauern in der Quelle: Durvalumab 1 Jahr nach Radiochemotherapie (NSCLC), Durvalumab 2 Jahre (SCLC LD), Alectinib adjuvant 2 Jahre, Osimertinib adjuvant 3 Jahre. Gegenprüfung: Die MII-Werteliste zum Therapieende (reguläres Ende, Abbruch wegen Nebenwirkungen, Abbruch wegen Progress, Patient verweigert, verstorben u. a.) deckt die vorgeschlagenen Ausprägungen ab.

### 51. `platinumFreeInterval`

- **Bezeichnung:** Platinfreies bzw. therapiefreies Intervall (SCLC)
- **Definition:** Zeit zwischen der letzten Gabe einer platinhaltigen Chemotherapie und dem festgestellten Progress. Daraus folgt die Einstufung als sensitives oder refraktäres Rezidiv.
- **Abschnitt:** systemtherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** integer · **Werte / Einheit:** Tage (oder Monate); Einstufung: refraktär (Progress unter Therapie oder innerhalb von 3 Monaten nach Therapieende) | sensitiv; Schwellen der Quelle: 60 bzw. 75 Tage, 4–12 Monate, mehr als (6–)12 Monate
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 6.1.2.2 Systemischer Progress – Zweitlinientherapie; Absatz zur disseminierten Progression; Druckfassung S. 29; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, Definition) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Während Daten aus der Zeit vor PD-L1-Inhibition in der Erstlinientherapie auf einen Chemotherapie-sensitiven Progress nach 60 Tagen platinfreiem Intervall (Zeitraum zwischen letzter Gabe platinhaltiger Chemotherapie und detektiertem Progress) hindeuten, …“
- **Fundstelle 2:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 8 Indikation zur Therapie und Differenzialtherapie; vierter Absatz; Druckfassung S. 32; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text mit Handlungsfolge) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Bei Therapierefrakterität mit Progress unter Therapie oder innerhalb von 3 Monaten nach Therapieende ist Topotecan die einzige geprüfte Substanz mit einem Vorteil gegenüber best supportive care.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Die Quelle nennt mehrere, nicht deckungsgleiche Schwellen (60 oder 75 Tage; 3 Monate; 4–12 Monate; über 12 Monate). Gespeichert werden sollte deshalb das Intervall selbst; die Einstufung ist abgeleitet. Berechenbar aus Datum der letzten Platingabe und Datum des Progresses. Gegenprüfung: SCLC Abbildung 8 (Bildtext geprüft) verzweigt nach „Chemofreie Zeit 0-3 Mo.“, „4-12 Mo.“ und „> 12 Mo.“; die Abbildung spricht von chemofreier Zeit, der Text von platinfreiem und therapiefreiem Intervall.

### 52. `progressionPattern`

- **Bezeichnung:** Muster des Progresses
- **Definition:** Angabe, wie die Erkrankung fortschreitet: an wenigen oder vielen Stellen, lokal oder systemisch, mit oder ohne Symptome.
- **Abschnitt:** systemtherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** Oligoprogress | Polyprogress; lokal / regional | systemisch / disseminiert; symptomatisch ja | nein
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.6.2.1.1 ALK Translokationen; Absatz zum Progress unter ALK-Inhibitor; Druckfassung S. 37; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „soll“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Bei deutlicher (symptomatischer) Polyprogression soll die Systemtherapie gewechselt werden.“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.6.2.2.2 Zweitlinientherapie; Absatz zur Oligoprogression; Druckfassung S. 51; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „kann“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Bei einer Oligoprogression unter einer laufenden Erhaltungstherapie mit einem CPI (Pembrolizumab, Atezolizumab, Cemiplimab, Nivolumab+Ipilimumab) kann eine Fortsetzung des ICI und eine Bestrahlung der oligoprogredienten Metastase angeboten werden.“
- **Fundstelle 3:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 6.1.2 Zweitlinientherapie; erster Absatz, Abbildungen 7 und 8; Druckfassung S. 26; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, Gliederung der Algorithmen) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „wobei zwischen lokalem Progress (Abbildung 7) und systemischem Progress (Abbildung 8) unterschieden wird“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** recistResponse kennt nur „PD“. Die Therapiewahl der Quelle hängt aber am Muster. Schwellen für „Oligo“ nennt die Quelle hier nicht.

### 53. `offLabelUseJustification`

- **Bezeichnung:** Begründung bei Einsatz außerhalb der Zulassung
- **Definition:** Dokumentierte Begründung und ggf. Kostenübernahmeantrag, wenn ein Arzneimittel außerhalb oder am Rand seiner Zulassung eingesetzt wird.
- **Abschnitt:** systemtherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** text · **Werte / Einheit:** Freitext oder Dokumentverweis; Antrag auf Kostenübernahme: gestellt | bewilligt | abgelehnt (Vorschlag; die Quelle nennt nur „Antrag … erforderlich“)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 8.3.1.14 Tarlatamab; zweiter Absatz; Druckfassung S. 38; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „wird empfohlen … zu dokumentieren“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Bis zur Klärung mit der European Medicines Agency wird empfohlen, die Begründung für den späteren Einsatz von Tarlatamab in den Krankenunterlagen zu dokumentieren“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.4.4 Stadium IIIA4, Stadium IIIB; vierter Absatz; Druckfassung S. 30; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „erforderlich“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Der Einsatz erfolgt im Off-Label-Use, für den Einzelfall ist ein Antrag auf Kostenübernahme bei der Krankenkasse erforderlich.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Einzige Stelle beider Leitlinien, die ausdrücklich eine Dokumentation in den Krankenunterlagen empfiehlt (Tarlatamab ab der dritten Linie). Die NSCLC-Aussage betrifft Osimertinib nach Radiochemotherapie und widerspricht Abbildung 4, Fußnote 7 derselben Leitlinie („Osimertinib ist zugelassen bei Pat., die nach definitiver Radiochemotherapie nicht progredient sind“); der Zulassungsstand ist vor einer Aufnahme zu prüfen.

### 54. `cytokineReleaseSyndrome`

- **Bezeichnung:** Zytokin-Freisetzungssyndrom unter Tarlatamab
- **Definition:** Auftreten und Schweregrad eines Zytokin-Freisetzungssyndroms (CRS) unter Tarlatamab.
- **Abschnitt:** systemtherapie · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** CRS ja | nein; Schweregrad über adverseEventCtcaeGrade
- **Bezug zum Katalog:** vorhanden adverseEventCtcae
- **Fundstelle 1:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 8.3.1.14 Tarlatamab; erster Absatz; Druckfassung S. 38; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Studienbeschreibung, keine Empfehlung) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Mit zunehmender Therapiedauer unter Tarlatamab nahm das CRS in Stärke und Frequenz sukzessive ab, ein Großteil der Pat. wurde im Rahmen der Studie während der ersten zwei Gaben stationär überwacht.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Gegenprüfung: Das Ereignis lässt sich mit adverseEventCtcae und adverseEventCtcaeGrade abbilden; der Bezug wurde von „ergaenzt“ auf „vorhanden“ gesetzt, der Name von cytokineReleaseSyndromeMonitoring gekürzt. Das vom Autor vorgeschlagene Attribut „Überwachung der ersten zwei Gaben: stationär | ambulant“ ist gestrichen: Die Quelle beschreibt an dieser Stelle nur die Studie und empfiehlt keine stationäre Überwachung. Zu prüfen bleibt, ob die Werteliste von adverseEventCtcae das CRS trägt; Onkopedia SCLC Kap. 8.3.1.14 kann dort als weitere Quelle dienen.

### 55. `hivCoinfectionMonitoring`

- **Bezeichnung:** HIV-Infektion: CD4-Zellzahl und Viruslast unter Tumortherapie
- **Definition:** Bei HIV-positiven Patient:innen: Verlaufswerte von CD4-Helferzellen und HIV-Viruslast sowie die antiretrovirale Therapie während der Tumortherapie.
- **Abschnitt:** systemtherapie · **Priorität:** C · **Sensibel:** ja
- **Datentyp:** CodeableConcept · **Werte / Einheit:** CD4-Zellzahl pro µl (Schwelle der Quelle: unter 200/µl); HIV-Viruslast; antiretrovirale Therapie: ungeboostertes Regime ja | nein
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.3.7 HIV-assoziierte Lungenkarzinome; dritter Absatz; Druckfassung S. 66; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollte“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Während der onkologischen Therapie sollte in regelmäßigen Abständen die Zahl der CD4 positiven Helferzellen sowie der HIV-Viruslast erfolgen.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Satzbau wie in der Quelle. Betrifft eine kleine Gruppe; die Werte liegen in der Regel in der HIV-Schwerpunktversorgung vor. HIV-Status: besonders sensibel. Gegenprüfung: Der Kandidat bündelt zwei Laborwerte und eine Angabe zur Medikation; Datentyp deshalb von Quantity auf CodeableConcept (Panel) gesetzt. Nach der Arbeitsdefinition („nicht jeder Laborwert“) ist er ein Grenzfall.

### 56. `malnutritionScreening`

- **Bezeichnung:** Screening auf Mangelernährung
- **Definition:** Datum, Instrument und Ergebnis eines Screenings auf Mangelernährung mit einem validierten Instrument.
- **Abschnitt:** supportiv · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** Instrument (in der Quelle nicht benannt); Ergebnis: Risiko ja | nein; wiederholt im Verlauf
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.6.3 Ernährungszustand; zweiter Satz; Druckfassung S. 21; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollte“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Allen Pat. sollte im Verlauf wiederholt ein Screening auf Mangelernährung mit einem validierten Tool [63] angeboten werden.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** bodyMassIndex und weightChangePercent zitieren dasselbe Kapitel, bilden aber kein Screening-Instrument ab. Das Instrument steht nur in Literaturstelle [63] (nicht geöffnet). Gegenprüfung: bodyMassIndex nennt Screening und Ernährungsberatung aus demselben Absatz schon in einem Hinweis.

### 57. `nutritionalCounsellingOffer`

- **Bezeichnung:** Angebot einer Ernährungsberatung
- **Definition:** Angabe, ob bei auffälligem Screening eine professionelle Ernährungsberatung angeboten wurde und ob sie stattfand.
- **Abschnitt:** supportiv · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** angeboten | durchgeführt | abgelehnt | nicht angeboten (Vorschlag; die Quelle nennt keine Werteliste)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 5.6.3 Ernährungszustand; dritter Satz; Druckfassung S. 21; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollten“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Bei Risikokonstellation im Screening sollten eine weitergehende Diagnostik und eine professionelle Ernährungsberatung angeboten werden.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Im selben Absatz: „Alle Pat. sollten zur Unterstützung der Körperzellmasse zu regelmäßigem Muskeltraining motiviert und angeleitet werden.“ Die Anleitung zum Training ist hier nicht als eigenes Element vorgeschlagen. Verwandt: ongoingSupportiveServices.

### 58. `thromboembolismProphylaxis`

- **Bezeichnung:** Medikamentöse Thromboseprophylaxe unter zielgerichteter Therapie
- **Definition:** Angabe, ob eine medikamentöse Thromboseprophylaxe gegeben wird, mit Substanzklasse, Beginn und Ende.
- **Abschnitt:** supportiv · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** ja | nein; Substanz: orales DOAK | niedermolekulares Heparin; Dauer (Quelle: erste 4 Monate unter Amivantamab + Lazertinib)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.6.2.1.3.1 EGFR Mutationen del19 und L858R (Common Mutations); Absatz zu Amivantamab + Lazertinib; Druckfassung S. 39; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „empfohlen“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Für die ersten 4 Monate der Therapie wird eine medikamentöse Thromboseprophylaxe mit einem oralen DOAK oder niedermolekularem Heparin empfohlen.“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.6.2.1.9 ROS1-Translokationen; Absatz zu thromboembolischen Ereignissen; Druckfassung S. 44; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollte“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Insbesondere bei Pat. mit Risikofaktoren wie Übergewicht, Einnahme von Kontrazeptiva und fehlender Bewegung sollte eine prophylaktische Antikoagulation empfohlen werden.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Kap. 6.1.6.2.1.1 nennt auch für ALK-positive Tumoren eine thrombotische Diathese, „die frühzeitig erkannt und behandelt werden sollte“. Das thromboembolische Ereignis selbst lässt sich mit adverseEventCtcae abbilden. Verwandt: currentMedicationPlan.

### 59. `fertilityPreservationCounselling`

- **Bezeichnung:** Hinweis auf Maßnahmen zum Fertilitätserhalt
- **Definition:** Angabe, ob Patient:innen mit nicht abgeschlossener Familienplanung vor einer Zytostatikatherapie auf den Fertilitätserhalt hingewiesen wurden.
- **Abschnitt:** supportiv · **Priorität:** B · **Sensibel:** ja
- **Datentyp:** code · **Werte / Einheit:** erfolgt | nicht zutreffend (Familienplanung abgeschlossen) | nicht erfolgt (Vorschlag; die Quelle nennt keine Werteliste)
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.2.3.1 Zytostatika; erster Absatz; Druckfassung S. 53; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollen“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Pat. mit nicht abgeschlossener Familienplanung sollen auf Maßnahmen zum Fertilitätserhalt hingewiesen werden, siehe Onkopedia Leitlinie - Fertilitätserhalt.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Sensibel, weil Familienplanung und Sexualleben berührt sind. Die verwiesene Onkopedia-Leitlinie Fertilitätserhalt wurde nicht gelesen.

### 60. `boneModifyingAgentTherapy`

- **Bezeichnung:** Knochenmodifizierende Therapie bei Knochenmetastasen
- **Definition:** Gabe einer knochenmodifizierenden Substanz bei Knochenmetastasen oder Hyperkalzämie, mit Substanzklasse und Beginn.
- **Abschnitt:** supportiv · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** Bisphosphonat | RANKL-Antikörper; Anlass: Knochenmetastasen | Hyperkalzämie
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.3.3 Knochenmetastasen; zweiter Absatz; Druckfassung S. 65; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, Option) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Systemische Maßnahmen sind die kausale Therapie und die Gabe von Knochen-modifizierenden Substanzen (Bisphosphonate, RANKL Antikörper).“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Sinngleich in SCLC Kap. 8.4.1. Als Medikation auch über currentMedicationPlan abbildbar. Lokale Maßnahmen (Bestrahlung, Operation bei Fraktur oder spinaler Kompression) fallen unter die Strahlentherapie- und Operations-Elemente.

### 61. `airwayStenosisIntervention`

- **Bezeichnung:** Interventionelle Therapie bei Bronchus- oder Trachealstenose
- **Definition:** Art und Datum einer endoskopischen Maßnahme bei tumorbedingter Stenose der zentralen Atemwege.
- **Abschnitt:** palliativ · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** Nd-YAG-Laser | Argon-Beamer | Kryotherapie | endoluminale Kleinraumbestrahlung (Brachytherapie) | Stent
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.3.1 Bronchus- und Trachealstenose; erster Absatz; Druckfassung S. 64; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „geeignet“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Je nach Befund sind tumorabtragende Methoden wie die Nd-YAG-Laser, Argon-Beamer- oder Kryotherapie, endoluminale Kleinraumbestrahlung oder prothetische Methoden (endoluminale Stents) zur Symptomlinderung geeignet.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Die Quelle nennt keine Rangfolge der Verfahren; Vergleichsstudien fehlen laut Kap. 6.3.1.

### 62. `malignantPleuralEffusionTherapy`

- **Bezeichnung:** Lokale Therapie des malignen Pleuraergusses
- **Definition:** Art und Datum der lokalen Behandlung eines malignen Pleuraergusses, mit den Voraussetzungen der Indikation.
- **Abschnitt:** palliativ · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept · **Werte / Einheit:** thorakoskopische Talkumpleurodese | Talkum über Katheter | getunnelte Pleuradrainage (Indwelling Pleural Catheter). Voraussetzungen: symptomatischer maligner Erguss, expansionsfähige Lunge, kein Ansprechen auf oder Kontraindikation gegen Systemtherapie
- **Bezug zum Katalog:** neu
- **Fundstelle 1:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.3.2 Maligner Pleuraerguss; Absatz nach der Aufzählung der Voraussetzungen; Druckfassung S. 65; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „Standard“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Basierend auf einer Metaanalyse von 36 randomisierten Studien mit insgesamt 1499 Pat. hat sich die thorakoskopische Talkumpleurodese als Standard etabliert [127].“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** Der Erguss selbst ist als Befund im Staging enthalten (M1a) und über die Pleurapunktion in tissueSamplingProcedure.

### 63. `bestSupportiveCareDecision`

- **Bezeichnung:** Entscheidung für Best Supportive Care
- **Definition:** Dokumentierte Entscheidung, auf eine tumorspezifische Therapie zu verzichten und rein symptomorientiert zu behandeln, mit Datum und Grund.
- **Abschnitt:** palliativ · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code · **Werte / Einheit:** Best Supportive Care ja | nein; Grund: stark reduzierter Allgemeinzustand | ausgeprägte Komorbidität | Wunsch der Patient:in (letzterer nicht in der Quelle)
- **Bezug zum Katalog:** ergaenzt treatmentDecisionDocumentation
- **Fundstelle 1:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 8 Indikation zur Therapie und Differenzialtherapie; letzter Absatz vor Kap. 8.1; Druckfassung S. 32; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „in der Regel angezeigt“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Bei stark reduziertem Allgemeinzustand ist in der Regel ein Best-Supportive-Care-Vorgehen angezeigt.“
- **Fundstelle 2:** [Onkopedia NSCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html), Stand April 2025, Kap. 6.1.6.2.2.1.2.3 Nicht für Platin-basierte Chemotherapie geeignet; letzter Punkt der Aufzählung; Druckfassung S. 50; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: Text, Option) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Best Supportive Care: Die supportive Behandlung erfolgt Symptom-orientiert.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** treatmentDecisionDocumentation hält die Entscheidung als Dokumentverweis fest. Neu wäre eine kodierte Ausprägung. Gegenprüfung: im Bildtext bestätigt – NSCLC Abbildung 5 enthält die Beschriftungen „stark reduzierter Allgemeinzustand, ausgeprägte Komorbidität“ und „patientenindividuelles Therapiekonzept einschl. Best Supportive Care“.

### 64. `earlyPalliativeCareDiscussion`

- **Bezeichnung:** Frühzeitiges Gespräch über Palliativtherapie
- **Definition:** Angabe, ob Notwendigkeit und Möglichkeiten der Palliativtherapie früh mit Patient:in und Angehörigen besprochen wurden.
- **Abschnitt:** palliativ · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** boolean · **Werte / Einheit:** ja | nein; Datum
- **Bezug zum Katalog:** vorhanden earlyPalliativeReferral
- **Fundstelle 1:** [Onkopedia SCLC](https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html), Stand August 2026, Kap. 8.4 Palliative Therapie - symptomorientiert; erster Absatz; Druckfassung S. 39; Abruf 2026-12-03
  - Grad: keine – Onkopedia vergibt keine Empfehlungsgrade (Wortlaut: „sollen“) · Evidenz: keine Angabe – Onkopedia weist keine Evidenzlevel aus
  - Zitat: „Die Notwendigkeit und die Möglichkeiten der Palliativtherapie sollen frühzeitig und umfassend mit allen Betroffenen besprochen werden.“
- **Standards (Profilname geprüft):** keine geprüft
- **Hinweise:** earlyPalliativeReferral deckt den Inhalt ab, zitiert bisher aber nur die S3-Leitlinien. Onkopedia SCLC Kap. 8.4 könnte dort als weitere Quelle ergänzt werden. Kein neues Element nötig.

## Schon im Katalog zitierte Onkopedia-Inhalte ohne neuen Kandidaten

Diese Stellen wurden gelesen. Sie sind laut `catalog/references.csv` schon bei vorhandenen Elementen zitiert und ergeben keinen neuen Kandidaten.

| Onkopedia-Stelle | Vorhandene Elemente |
|---|---|
| NSCLC Kap. 7, SCLC Kap. 9 (Rehabilitation) | `rehabilitationAndSocialCounselling`, `rehabilitationMeasure` |
| NSCLC Kap. 8.1 mit Tab. 12, SCLC Kap. 10.2 mit Tab. 9 (Nachsorge) | `followUpVisitDate`, `followUpInterval`, `ctThoraxScan`, `pulmonaryFunctionTest`, `brainMriHighRisk`, `structuredFollowUpPlan`, `recurrenceOrSecondPrimary`, `curativeRecurrencePotential` |
| NSCLC Kap. 8.2 (Kontrollen bei nicht-kurativer Therapie) | `surveillanceVisit`, `restagingImagingDate`, `patientReportedSymptomWeb`, `consultationModality` |
| NSCLC Kap. 6.1.6.2.1.1 (MRT bei ALK-positiven Tumoren) | `brainMriUnderTherapy`, `brainMetastasisRiskProfile` |
| NSCLC Kap. 5.3.3.2 und 6.1.6.2.1.x (Rebiopsie, Liquid Biopsy, Resistenz) | `molecularRetestingCtdna`, `molecularResistanceFinding` |
| NSCLC Kap. 6.2.2.1 (Strahlenpneumonitis) | `postTherapyComplication`, `dlcoPercentPredicted` |
| SCLC Kap. 6.1.1.3, 6.1.1.5, 8.2.2 (PCI) | `prophylacticCranialIrradiationStatus` |
| SCLC Kap. 6.1.1.4.1.6 und 6.1.1.4.1.7 (Erhaltung, Ansprechen nach 2–4 Zyklen) | `systemicTherapyRegimen`, `recistResponse`, `postInductionEvaluationDate` |
| NSCLC Kap. 5.6 (ECOG), Kap. 6.1.6 und 8 (Therapieintention) | `ecogPerformanceStatus`, `treatmentIntent` |
| NSCLC Kap. 5.2.1 Tab. 2 und 3, SCLC Kap. 5.2.1 Tab. 2 (Diagnostik bei Erstdiagnose, als Befunddokument) | `diagnosticReportDocument` |
| NSCLC Kap. 5.6.3 (Screening auf Mangelernährung, als Hinweis) | `bodyMassIndex`, `weightChangePercent` |

## Bewusst nicht vorgeschlagen

- Einzelne Laborwerte und Tumormarker (z. B. NSE, CEA, LDH einzeln); sie stehen im Panel `diagnosticLaboratoryPanel`.
- Überwachungswerte einzelner Arzneimittel aus den Substanzkapiteln (z. B. QTc-Zeit, linksventrikuläre Ejektionsfraktion). Diese Kapitel wurden nur per Stichwortsuche gelesen.
- Therapieempfehlungen als solche, Studienergebnisse, Zulassungsstatus.
- Die molekularen SCLC-Subtypen und die Prädiktoren der Immuntherapie beim SCLC (PD-L1, Tumormutationslast, HLA-Merkmal): laut Quelle bisher ohne Folge für die Therapie.
- Steroidgabe bei Hirnmetastasen, Anleitung zum Muskeltraining, HAART-Umstellung im Einzelnen.
- Früherkennung mit Niedrigdosis-CT (NSCLC Kap. 3.2, SCLC Kap. 3.2): Onkopedia nennt nur den Rechtsrahmen und ist älter als der Programmstart. Maßgeblich sind die Screening-Entwürfe (`ldctExamination`). Von der Gegenprüfung aus den Kandidaten genommen.
- Teilnahme an einem Netzwerk für molekulare Diagnostik (nNGM, NOWEL): NSCLC Kap. 5.3.3.2 nennt die Netzwerke nur als Vergütungsweg. Von der Gegenprüfung aus den Kandidaten genommen.

## Änderungen der Gegenprüfung

Zweiter, unabhängiger KI-Lauf am 2026-12-03. Die Gegenprüfung hat beide Leitlinien selbst abgerufen (HTML, Druckfassung, Bildtexte der Abbildungen) und die Datei danach korrigiert. `05-onkopedia-nsclc-sclc.json` enthält dieselben 64 Kandidaten.

**Geprüft und bestätigt**

- Stand beider Quellen und Übereinstimmung mit dem Katalog (`catalog/references.csv`).
- Alle Zitat-Teilstücke: jedes steht wörtlich im Seitentext, im genannten Kapitel (Nummer und Titel) und in der Druckfassung. Kein Zitat ist länger als 300 Zeichen.
- Alle genannten Fußnoten der Abbildungen (NSCLC Abb. 4, 6, 7) und Tabellenzeilen.
- Die Angaben zu Abbildungsbeschriftungen in den Hinweisen (z. B. „Non-pCR“, „resektabel“, „nicht geeignet für Platin-basierte Therapie“, „Best Supportive Care“) im Bildtext der Abbildungen.
- Alle genannten mCODE-Namen in der Artefaktliste von STU4 (4.0.0).
- Empfehlungsgrade: Onkopedia vergibt keine; kein Grad und keine Empfehlungsnummer ist erfunden.

**Entfernt (2)**

| Kandidat | Grund |
|---|---|
| `ldctScreeningExamination` | Kein Datenelement aus dieser Quelle: Das Zitat nennt nur den Rechtsrahmen, der Text ist älter als der Programmstart, und die Screening-Entwürfe decken den Inhalt ab. |
| `molecularDiagnosticsNetworkEnrolment` | Kein Datenelement aus dieser Quelle: Das Zitat nennt nNGM und NOWEL nur als Vergütungsweg. Wer die Netzwerke als Datenquelle will, muss sie selbst auswerten. |

**Zusammengeführt (3)**

| Aufgelöst | Jetzt in | Grund |
|---|---|---|
| `ttf1Expression` und `neuroendocrineMarkerExpression` | `immunohistochemicalMarkerExpression` | TTF-1 stand in beiden Kandidaten. |
| `egfrMutationSubtype` | `oncogenicDriverAlteration` | Die Mutationsgruppe folgt aus der kodierten Variante. |
| `pciDoseAndHippocampalSparing` | `radiotherapyDoseFractionation` (Schema) und `radiotherapyTechniqueAndTarget` (Hippocampus-Schonung) | Das PCI-Schema stand schon als Beispiel im Dosis-Kandidaten. |

**Bezug zum Katalog geändert (4)**

| Kandidat | Vorher | Jetzt | Grund |
|---|---|---|---|
| `tnmEditionAndSubcategory` | ergaenzt tnmStage | vorhanden tnmStage | tnmStage führt TNM-Auflage und Kategorien schon; N2a/N2b und M1c1/M1c2 sind nur Ausprägungen. |
| `brainMetastasisStatus` | neu | ergaenzt brainMriFinding | brainMriFinding erfasst den Hirnmetastasen-Status schon; es fehlen Anzahl und Symptomatik. |
| `resectabilityAssessment` | neu | ergaenzt tumorBoardDecision | tumorBoardDecision nennt die Resektabilität in der Definition, als Freitext. |
| `cytokineReleaseSyndrome` (vorher `cytokineReleaseSyndromeMonitoring`) | ergaenzt adverseEventCtcae | vorhanden adverseEventCtcae | Das Ereignis ist mit adverseEventCtcae abbildbar. Das Attribut „stationäre Überwachung“ ist gestrichen, weil die Quelle es nicht empfiehlt. |

**Fundstellen**

- Seitenzahlen der Druckfassung bei allen Fundstellen ergänzt (vorher: „HTML-Fassung ohne Seitenzahlen“).
- Lage im Kapitel korrigiert bei `clinicalTrialParticipation` (SCLC Kap. 6.1.1: dritter, nicht erster Absatz), `radiotherapyDoseFractionation`, `chemoradiotherapySequencing` und `platinumEligibility` (SCLC Kap. 6.1.1.2: Absatz genau benannt), `resectabilityAssessment` und `geriatricAssessment` (ein Satz, nicht der ganze Absatz), `preoperativeLungFunctionAssessment` (Tabellenzeile benannt; der Zweifel des Autors an der Zuordnung von „Methoden der ersten Wahl“ ist ausgeräumt).

**Standards**

- Alle MII-Ziele von Leitfaden v2025 auf Paket 2026.0.3 umgestellt (Stand des Katalogs). Zwei Namen des Autors gibt es dort so nicht mehr: „Lymphknotenuntersuchung“ (jetzt je ein Profil für untersuchte und befallene Lymphknoten) und „Extension: Bestrahlung“ (jetzt ein eigenes Profil mit Gesamtdosis und Einzeldosis).
- Neu belegt: Grund des Therapieendes (`systemicTherapyEndReason`), „Stellung zur OP“ (`systemicTherapySetting`), Typ der Tumorkonferenz (`pretherapeuticTumorBoardPresentation`), Residualstatus-Codes, Lokalisations-Codes der Fernmetastasen, Eintrag für die Klassifikation der Veterans Administration (`sclcVaStage`).
- Kein MII-Ziel gefunden für die Robinson-Klassifikation, für die Zyklenzahl und für die Abfolge von Chemo- und Strahlentherapie.

**Weitere Korrekturen**

- `familyHistoryLungCancer`: Datentyp code statt boolean (drei Ausprägungen). `hivCoinfectionMonitoring`: Datentyp CodeableConcept statt Quantity (Bündel aus drei Angaben).
- `occupationalCarcinogenExposure`: Passivrauchen aus der Werteliste genommen (steht in smokingStatus). Für diesen Kandidaten und `familyHistoryLungCancer` vermerkt, dass der Katalog die Lücke schon als offenen Punkt bei patientContactMasterData führt.
- `preoperativeLungFunctionAssessment`: Spiroergometrie aus der Werteliste genommen (eigener Kandidat). `responseAfterChemoradiotherapy`: Pneumonitis und PD-L1 aus der Werteliste genommen (eigene Angaben).
- Bei den fünf Kandidaten zur Diagnostik bei Erstdiagnose vermerkt, dass diagnosticReportDocument die Befunddokumente schon führt und dieselben Tabellen zitiert.
- Wertelisten, die nicht aus der Quelle stammen, als Vorschlag gekennzeichnet (`clinicalTrialParticipation`, `nutritionalCounsellingOffer`, `fertilityPreservationCounselling`, `offLabelUseJustification`, `pretherapeuticTumorBoardPresentation`, `performanceStatusLimitationCause`, `familyHistoryLungCancer`).

**Offen nach der Gegenprüfung**

- Die Kandidaten sind nicht gegen die anderen Dateien dieses Ordners abgeglichen. Viele (z. B. PD-L1, Treiberalterationen, R-Klassifikation, Tumorboard, Studienteilnahme) stehen mit Grad und Empfehlungsnummer vermutlich auch in den S3-Auszügen; dort entscheidet sich die Priorität A.
- oBDS-Feldnummern fehlen weiter.
- Grenzfälle, die die Maintainer:in entscheiden sollte: `remissionPressureAssessment` (Begründung statt Datenelement?), `hivCoinfectionMonitoring` (Laborwerte einer kleinen Gruppe), `molecularDiagnosticsTurnaroundTime` und `platinumFreeInterval` (berechnete Werte), `supplementaryStagingImaging` (Sammel-Element neben Einzel-Elementen).
- Die Abbildungen wurden nur als Text gelesen. Welche Beschriftung an welchem Pfad hängt, ist nicht geprüft.
