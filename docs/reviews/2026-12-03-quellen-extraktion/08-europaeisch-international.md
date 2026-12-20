# Quellen-Extraktion 08: Europäische und internationale Quellen – Datenelement-Kandidaten über die deutschen Quellen hinaus

> **Momentaufnahme 2026-12-03 (datiert, unveränderlich).** Kandidatenliste, kein Katalog-Inhalt.
>
> **Auftrag der Maintainer:in (2026-12-03):** „Extrahiere aus folgenden Dokumenten die für die Lungenkrebsversorgung relevanten Datenelemente und überführe sie in den Katalog – recherchiere ggf. nach aktuellen Leitlinien und Informationsquellen, die zur Lungenkrebsversorgung hinzugezogen werden: S3-Leitlinie Lungenkrebs; S3-Leitlinie Palliativversorgung; Onkopedia kleinzelliges / nicht-kleinzelliges Lungenkarzinom; Lungenkrebsfrüherkennungsverordnung (und ähnliche Quellen); Krebsregister oder Krebsnetzwerke (Tumordokumentation); ggf. europäische oder internationale Quellen.“ Dieser Schritt findet und dokumentiert nur Kandidaten. Teilauftrag dieses Dokuments: europäische und internationale Quellen, die in der Lungenkrebsversorgung oder für ihre Daten tatsächlich genutzt werden; nur Kandidaten mit klarem Nutzen für die Versorgung in Deutschland, die über die deutschen Quellen der Teile 01–06 hinausgehen (höchstens 40).
>
> **Quellen und aktuelle Fassung (Stand 2026-12-03):** ESMO Living Guidelines NSCLC – Early and Locally Advanced v1.3 (August 2026), Non-Oncogene-Addicted Metastatic v1.2 (Januar 2025), Oncogene-addicted Metastatic v1.4 (November 2026) · ESMO CPG SCLC (Ann Oncol 2021, keine neuere Fassung) · ESCAT v2 (Ann Oncol 2026;37(12), online Oktober 2026) · ICHOM Lung Cancer Set 4.1.0 (Februar 2023) mit Primärpublikation 2016 · EORTC QLQ-LC29 · HL7 mCODE STU4 (4.0.0) · UICC/IASLC TNM 9. Auflage · ENCR-Empfehlungen (Standarddatensatz 2023, Therapie 2025, Rezidiv/Progression 2025, Inzidenzdatum 2022, Diagnosesicherung 2022) · Empfehlung des Rates 2022/C 473/01 · SOLACE (abgeschlossen 03/2026) · ERS/ESTS 2025 (Fitness für kurative Therapie), ERS 2026 (idiopathische Lungenfibrose und Lungenkrebs, online 19.11.2026; ergänzt in der Gegenprüfung), ERS 2023 (Qualität), ERS 2023 und ESR/ERS 2020 (Screening) · NICE NG122 (zuletzt aktualisiert 03/2024, kleinere Änderungen bis 11/2026) und QS17 (07/2026). Einzelheiten in „Quellen und aktuelle Fassungen“.
>
> **Lesart:** Seiten und PDF der Herausgeber wurden am 2026-12-03 in einen temporären Arbeitsordner außerhalb des Repos geladen, PDF mit `pdftotext` in Text gewandelt und gelesen. Am 2026-12-04 wurden nachgeprüft: aktuelle Fassung der ESMO-SCLC-Leitlinie, Nachfolger der ERS/ESTS-Leitlinie 2009, Amtsblatt-Fundstelle der Ratsempfehlung und Stand der EU-Lungenkrebs-Initiative EC-LuC. Keine Quelldatei liegt im Repo. Wörtlich zitiert wird nur aus frei nutzbaren Texten (ICHOM-Primärpublikation unter CC BY-NC 4.0, ENCR, mCODE); ESMO, NICE, ERS/ESTS, IASLC, ESCAT, EORTC und die Validierungsstudie zu QLQ-LC29 stehen sinngemäß im Feld `paraphrase`. Alle 21 wörtlichen Zitate wurden maschinell gegen den Quelltext geprüft und gefunden. Die Gegenprüfung am 2026-12-04 hat alle Quellen neu abgerufen und jedes Zitat, jeden Grad und jede Fassung nachgeprüft (siehe „Änderungen der Gegenprüfung“).
>
> **KI-Unterstützung:** Claude Code (Fable 5.2 für die Teile 01–06, Opus 5.5 ab 2026-12-04) mit KI-Sub-Agenten; dieser Teil entstand mit Opus 5.5. Keine Person hat die Inhalte bisher geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Status:** Kandidaten, nicht fachlich geprüft, keine Aufnahme ohne Freigabe je Element (AGENTS.md Regel 1). Im Repo wurden nur dieses Dokument und die gleichnamige JSON-Datei angelegt.

## Kurzfassung

- **Ergebnis:** 18 Kandidaten, die über die deutschen Quellen der Teile 01–06 hinausgehen; dazu 24 Zusatzfundstellen für vorhandene Kandidaten und Elemente (kein eigener Kandidat). Die Gegenprüfung hat den früheren Kandidaten `treatmentCompletionStatus` zur Zusatzfundstelle gemacht (oBDS und Teil 02/05 decken ihn ab).
- **Bezug zum Katalog:** 13 neu, 5 ergänzen ein Bestandselement (`comorbidity`, `coTreatingProviderContact`, `qolEortcQlqC30`, `socialSituation`, `postTherapyComplication`).
- **Priorität:** A 0, B 14, C 4. Kein A, weil keine dieser Quellen in Deutschland verbindlich ist (siehe Lesehilfe). Nach dem Wortlaut der Regel wäre bei 4 Kandidaten A möglich (zwei NICE-Qualitätsstatements, zwei Angaben aus ENCR-Datensätzen).
- **Abschnitte:** register-uebergreifend 6, pathologie-molekular 3, tumorboard-therapieentscheidung 2, diagnostik-staging 2, palliativ 2, supportiv 1, operation 1, systemtherapie 1.
- **Was die Quellen beitragen:**
  - ICHOM: Ergebnis- und Fallmix-Größen, die dem Katalog fehlen: therapiebedingter Tod, tatsächlicher Sterbeort, Krankenhaustage am Lebensende, Komplikationsgrad nach Clavien-Dindo, Zeit bis zur Therapie, lungenspezifische Lebensqualität, Bildungsabschluss. Der Therapieabschluss mit Dosisreduktion steht als Zusatzfundstelle bei `systemicTherapyEndReason`.
  - ESMO: STAS im Resektat, interstitielle Lungenerkrankung als Entscheidungsgröße, Sicherung einer solitären Metastase, Rückenmarkkompression, ESCAT-Stufe.
  - NICE: Eignung der Probe für Biomarker, Shuttle-Walk-Test, feste Ansprechperson. mCODE: Körperoberfläche. ENCR: Grund für keine Therapie, Vitalstatus (Standardziel in der MII: Modul Person, Profil Vitalstatus).
  - IASLC/TNM 9, EU-Ratsempfehlung, SOLACE und die ERS-Screening-Papiere bringen keine eigenen Kandidaten; sie stützen Kandidaten der Teile 01 und 06.
- **Neuere Fassungen als in den Bezugsdokumenten:** ESCAT v2 (Oktober 2026) statt ESCAT 2018 in den ESMO-Leitlinien; EORTC QLQ-LC29 statt QLQ-LC13 bei ICHOM; ERS/ESTS 2025 statt 2009. Neu seit 19.11.2026: ERS-Leitlinie zu idiopathischer Lungenfibrose und Lungenkrebs (stützt Kandidat 2). Die ESMO-Leitlinie für metastasiertes NSCLC ohne Treibermutation verlangt noch TNM 8, die mit Treibermutation TNM 9. Die ICHOM-Primärpublikation nennt TNM 7, der ICHOM-Flyer 4.1.0 noch CTCAE 4.0, und zwar für alle akuten Komplikationen einschließlich der Operation.
- **Sensibel:** 1 Kandidat (ESCAT-Stufe, genetische Tumordaten).
- **Katalog:** zitiert bisher keine dieser Quellen; als internationale Quellen stehen in `catalog/references.csv` nur OCP Lung (AU) und das EORTC-QLQ-C30-Manual.
- **Überschneidung mit dem Teil Krebsregister:** Seitenlokalisation, Todesursache und Verlauf deckt das oBDS; sie stehen hier nur als Zusatzfundstelle. Vitalstatus und Grund für keine Therapie sind mit diesem Teil abzugleichen.
- **Nicht gelesen:** Volltext ERS/ESTS 2025 und ERS 2023 (Abonnement) sowie ERS 2026 zu IPF und Lungenkrebs (nur Abstract gelesen), ICHOM Reference Guide und Data Dictionary (Registrierung), SOLACE-Paket GIP, TNM-Bände, NICE-Evidenzberichte. EC-LuC hat noch keine Empfehlungen veröffentlicht.

## Lesehilfe

- **Auswahl:** Aufgenommen ist nur, was in den Teilen 01–06 (`kandidaten.json`, 267 Kandidaten) und im Katalog fehlt und in der deutschen Versorgung einen klaren Nutzen hat. Was eine internationale Quelle nur bestätigt oder präzisiert, steht in „Zusätzliche Fundstellen“. Was eine deutsche Pflichtquelle (oBDS) schon abdeckt, gehört in den Teil Krebsregister. Gegen die Teile 01–06 per Namens- und Textsuche geprüft; gegen den Bestand mit `scripts/check-duplicates.py` (2026-12-04): alle 19 Kandidaten EIGENSTÄNDIG. Die Gegenprüfung hat die 18 verbliebenen Kandidaten zusätzlich per Stichwortsuche gegen `catalog/data-dictionary.csv`, `kandidaten.json` und die 53 Screening-Entwürfe geprüft.
- **Priorität:** A = die Quelle verlangt die Angabe ausdrücklich (Qualitätsindikator, Pflichtangabe eines Datensatzes, Empfehlung zur Dokumentation) **und** die Quelle gilt in Deutschland. Keine Quelle dieses Teils gilt in Deutschland verbindlich; deshalb höchstens B, analog zur Regel „Onkopedia allein führt nie zu A“ in `00-uebersicht.md`. B = graduierte Empfehlung, Datensatz- oder Qualitätsstandard. C = optional, nur erwähnt oder ohne deutsche Entsprechung. Wo die Regel dem Wortlaut nach A ergäbe, steht das in den Hinweisen.
- **Grade:** ESMO nennt [Evidenzlevel I–V, Empfehlungsgrad A–E]; hier steht der Grad in `recommendation_grade`, das Level in `evidence_level`. NICE vergibt keine Grade; angegeben sind Empfehlungsnummer und Jahr der Evidenzprüfung. ICHOM, ENCR und mCODE sind Konsens-Datensätze ohne Grad.
- **Zitate und Wiedergaben:** Wörtliche Zitate (`quote`) nur aus frei nutzbaren Texten; Auslassungen sind mit … markiert. Sonst steht eine Wiedergabe in eigenen Worten im Feld `paraphrase`, `quote` bleibt leer (wie in Teil 04).
- **Bezug zum Katalog:** „neu“ = kein passendes Bestandselement; „ergaenzt“ = das genannte Bestandselement müsste erweitert werden. Bezüge auf Kandidaten der Teile 01–06 stehen in den Hinweisen. Die Phase ist offen (siehe `00-uebersicht.md`, Entscheidungen 1, 4 und 7).
- **Standardziele:** nur, wo heute im Schema oder in der Artefaktliste nachgesehen; fachliche Passung nicht geprüft. Codes schlägt dieses Dokument nicht vor.
- **Namen, Datentypen und Wertelisten** sind Vorschläge. Wo die Quelle keine Werte nennt, steht das dabei.

## Quellen und aktuelle Fassungen

| Quelle | Was sie ist | Aktuelle Fassung (Stand 2026-12-03) | Lizenz / Zugang | Gelesen | Kandidaten |
|---|---|---|---|---|--:|
| ESMO Living Guideline Early and Locally Advanced NSCLC | Leitlinie der European Society for Medical Oncology, laufend aktualisiert (Living Guideline) | v1.3, August 2026; Grundlage: CPG Ann Oncol 2025;36(11):1245–1262 | frei lesbar; urheberrechtlich geschützt, daher nur Wiedergabe | Diagnostik, Staging, Risiko, Chirurgie, Strahlentherapie, Systemtherapie, Nachsorge | 3 |
| ESMO Living Guideline Non-Oncogene-Addicted Metastatic NSCLC | wie oben, Stadium IV ohne Treibermutation | v1.2, Januar 2025 (Zitierhinweis der Seite); Grundlage: CPG Ann Oncol 2023;34(4):358–376; Seite verweist zusätzlich auf ein Update der Systemtherapie-Empfehlungen in Ann Oncol 2025;36(19):1223–1227 | wie oben | Pathologie, Staging, Nachsorge, lokale Verfahren | 2 |
| ESMO Living Guideline Oncogene-addicted Metastatic NSCLC | wie oben, Stadium IV mit Treibermutation | v1.4, November 2026; Grundlage: CPG Ann Oncol 2023;34(4):339–357 | wie oben | Diagnostik, Staging, Nachsorge | 0 |
| ESMO CPG Small-cell lung cancer | Europäische Leitlinie zum SCLC | Ann Oncol 2021;32(7):839–853; keine neuere Fassung und keine Living Guideline (ESMO-Seite 2026-12-03, Websuche 2026-12-04) | NIH-Autorenmanuskript frei lesbar; nur Wiedergabe | Staging und Erstdiagnostik | 0 |
| ESCAT | ESMO-Skala der klinischen Handlungsrelevanz molekularer Zielstrukturen | v2, Ann Oncol 2026;37(12):1628–1643 (online 21.10.2026); die ESMO-Leitlinien verwenden noch die Fassung 2018 | Abstract gelesen; Volltext nicht | Abstract | 0 |
| ICHOM Lung Cancer Set of Patient-Centered Outcome Measures | Internationaler Konsens-Datensatz für Ergebnis- und Fallmix-Größen | Set-Version 4.1.0, revidiert Februar 2023 (Flyer); Website: Status „Completed“; Primärpublikation Mak et al., Eur Respir J 2016;48(3):852–860. Flyer und Website nennen nur Ergebnisgrößen; die Fallmix-Größen der Fassung 4.1.0 sind nicht bestätigt | Set: © ICHOM, Quellenangabe Pflicht, kommerzielle Einschränkungen, Reference Guide nur nach Registrierung (nicht gelesen); Primärpublikation CC BY-NC 4.0, daher wörtliche Zitate | Tab. 1 und 2, Methoden- und Ergebnistext | 7 |
| EORTC QLQ-LC29 | Lungenkrebs-Modul zum Lebensqualitätsfragebogen QLQ-C30 | Aktualisierung des QLQ-LC13, Status „validated“; Validierung Lancet Oncol 2020;21(5):723–732 | Fragebogen auf Anfrage; Nutzungsbedingungen nicht gelesen | Modulseite, Abstract | 0 |
| HL7 FHIR IG mCODE | Minimaler onkologischer Datensatz als FHIR-Profile (US Realm) | STU4, Paket 4.0.0 vom 2025-02-16 (aktuelle veröffentlichte Fassung; daneben CI-Build) | frei zugänglich (HL7 International) | Artefaktliste, Profilbeschreibungen | 1 |
| UICC/IASLC TNM-Klassifikation | Internationale Stadieneinteilung | 9. Auflage (UICC-Seite, zuletzt aktualisiert 16.07.2026); IASLC-Vorschläge J Thorac Oncol 2024;19(5) und (7) | TNM-Band nicht frei; Abstracts gelesen | UICC-Seite; Abstracts zu N, M, Stadiengruppen, STAS | 0 |
| ENCR-Empfehlungen | Empfehlungen des Europäischen Netzwerks der Krebsregister (JRC) | Standarddatensatz 2023; Treatment Data Recording 2025; Recurrence, Progression and Transformation 2025; Inzidenzdatum 2022 (deutsche Fassung); Diagnosesicherung 2022 (deutsche Fassung, Version 2 vom 23.05.2025); Method of Detection 2001. Neuester Eintrag der Liste: Datenqualitätsprüfungen ECIS 2026 (ohne Datenelemente) | Weiterverwendung mit Quellenangabe erlaubt | die genannten PDF vollständig | 2 |
| Empfehlung des Rates zum Krebsscreening | EU-Ratsempfehlung, ersetzt 2003/878/EG | vom 09.12.2022, ABl. C 473 vom 13.12.2022, S. 1–10 (2022/C 473/01); gelesen als Ratsdokument ST 14770/22 (DE) | amtliches Dokument, Weiterverwendung mit Quellenangabe | Anlage Nr. 10–15, Anhang Lungenkrebs | 0 |
| SOLACE und EC-LuC | EU4Health-Projekt zur Lungenkrebs-Früherkennung; EU-Initiative zu Lungenkrebs-Leitlinien (JRC) | SOLACE: Laufzeit 01.04.2023–31.03.2026, abgeschlossen; Nachfolge European Lung Cancer Screening Alliance. EC-LuC: Leitlinien und Qualitätssicherung angekündigt, noch nichts veröffentlicht (2026-12-04) | Projektpapiere CC BY 4.0; GIP nicht gelesen | Projektseiten, drei Artikel in Insights into Imaging (2024, 2026) | 0 |
| ERS/ESTS und ERS | Leitlinien und Statements europäischer Fachgesellschaften | Fitness für kurative Therapie: ERS/ESTS 2025 (Eur Respir J 2025;66(5):2500156), ersetzt 2009; Qualität: ERS 2023 (Eur Respir J 2023;61(2):2103201); Screening: ERS Technical Standard 2023 (Eur Respir J 2023;61(6):2300128), ESR/ERS 2020 (Eur Respir J 2020;55(2):1900506); IPF und Lungenkrebs: ERS-Leitlinie, Eur Respir J 2026, online 19.11.2026 (doi:10.1183/13993003.01271-2026; in der Gegenprüfung gefunden) | Abonnement; nur Abstracts | Abstracts | 0 |
| NICE NG122 und QS17 | Leitlinie und Qualitätsstandard für England und Wales | NG122: veröffentlicht 28.03.2019, zuletzt aktualisiert 08.03.2024, kleinere Änderungen 02/2026 und 11/2026; QS17: zuletzt aktualisiert 08.07.2026, kleinere Änderung 11/2026 | Nutzung außerhalb des Vereinigten Königreichs nur mit Zustimmung; daher nur Wiedergabe | NG122 Kap. 1.1–1.19; QS17 Statements 2–6 | 3 |

Die Spalte „Kandidaten“ zählt die Kandidaten, bei denen die Quelle die erste Fundstelle ist. ICHOM liefert dabei die Ergebnis- und Fallmix-Größen, ESMO und NICE die klinischen Merkmale.

## Übersicht aller Kandidaten

| Nr | Name | Bezeichnung | Abschnitt | Priorität | Bezug zum Katalog | Hauptquelle |
|--:|---|---|---|:-:|---|---|
| 1 | `spreadThroughAirSpaces` | Tumorausbreitung über die Alveolarräume (STAS) | pathologie-molekular | B | neu | ESMO Early v1.3; IASLC |
| 2 | `interstitialLungDiseaseStatus` | Interstitielle Lungenerkrankung als Entscheidungsgröße vor kurativer Therapie | tumorboard-therapieentscheidung | B | ergaenzt `comorbidity` | ESMO Early v1.3 |
| 3 | `molecularActionabilityTier` | Klinische Handlungsrelevanz einer molekularen Veränderung (ESCAT-Stufe) | pathologie-molekular | C | neu | ESMO Early v1.3; ESCAT v2 |
| 4 | `metastasisPathologicalConfirmation` | Pathologische Sicherung einer solitären Metastase oder des Mediastinalbefalls bei Oligometastasierung | diagnostik-staging | B | neu | ESMO NOA v1.2, OA v1.4 |
| 5 | `metastaticSpinalCordCompression` | Metastatische Rückenmarkkompression | supportiv | B | neu | ESMO NOA v1.2 |
| 6 | `specimenAdequacyForBiomarkerTesting` | Eignung der Probe für Subtypisierung und Biomarkertestung | pathologie-molekular | B | neu | NICE QS17 St. 6; NG122 1.2.11; ESMO NOA |
| 7 | `fieldExerciseTest` | Einfacher Belastungstest vor kurativer Therapie (z. B. Shuttle-Walk-Test) | diagnostik-staging | B | neu | NICE NG122 1.4.13; ERS/ESTS 2025 |
| 8 | `namedKeyContact` | Benannte feste Ansprechperson im Behandlungsverlauf | register-uebergreifend | C | ergaenzt `coTreatingProviderContact` | NICE QS17 St. 3; NG122 1.1.1 |
| 9 | `lungCancerQualityOfLifeLc29` | Lungenkrebsspezifische Lebensqualität (EORTC QLQ-LC29) | register-uebergreifend | B | ergaenzt `qolEortcQlqC30` | ICHOM Tab. 2; EORTC |
| 10 | `educationalLevel` | Höchster Bildungsabschluss | register-uebergreifend | C | ergaenzt `socialSituation` | ICHOM Tab. 1 |
| 11 | `timeFromDiagnosisToTreatment` | Zeit von der Diagnose bis zum Beginn der ersten Therapie | register-uebergreifend | B | neu | ICHOM Tab. 2; ERS 2023; NG122 1.2.30 |
| 12 | `surgicalComplicationGradeClavienDindo` | Schwere postoperativer Komplikationen nach Clavien-Dindo | operation | B | ergaenzt `postTherapyComplication` | ICHOM Tab. 2 |
| 13 | `treatmentRelatedDeath` | Therapiebedingter Tod (innerhalb von 30 oder 90 Tagen) | register-uebergreifend | B | neu | ICHOM Tab. 2 |
| 14 | `placeOfDeath` | Tatsächlicher Sterbeort | palliativ | B | neu | ICHOM Tab. 2 |
| 15 | `hospitalDaysLastMonthOfLife` | Krankenhaus- und Intensivtage in den letzten 30 Lebenstagen | palliativ | C | neu | ICHOM Tab. 2 |
| 16 | `bodySurfaceArea` | Körperoberfläche | systemtherapie | B | neu | mCODE STU4 |
| 17 | `reasonForNoAnticancerTreatment` | Grund für keine tumorspezifische Therapie | tumorboard-therapieentscheidung | B | neu | ENCR Treatment 2025, Tab. 5 |
| 18 | `vitalStatus` | Vitalstatus mit Datum der letzten Information | register-uebergreifend | B | neu | ENCR Standard dataset 2023, Tab. 1 |

Der frühere Kandidat 16 `treatmentCompletionStatus` ist in der Gegenprüfung entfallen; er steht jetzt als Zusatzfundstelle 24.

## Kandidaten im Einzelnen

### 1 `spreadThroughAirSpaces` — Tumorausbreitung über die Alveolarräume (STAS)

- **Definition:** Angabe im Pathologiebefund des Resektats, ob Tumorzellen jenseits des Randes des Haupttumors in den Lufträumen des umgebenden Lungengewebes nachweisbar sind (spread through air spaces).
- **Abschnitt:** pathologie-molekular · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** nachgewiesen | nicht nachgewiesen | nicht beurteilbar (Vorschlag; die Quellen nennen keine Werteliste)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - ESMO Living Guideline Early and Locally Advanced NSCLC, v1.3 (August 2026); Grundlage: ESMO CPG, Ann Oncol 2025;36(11):1245–1262: Staging and Risk Assessment › Clinical and Pathological Staging, Empfehlung zur Angabe von spread through air spaces. Grad: B; Evidenzlevel: III. Sinngemäß: Die Angabe von STAS im Befund kann empfohlen werden, weil STAS ein ungünstiger Prognosefaktor ist und in künftige TNM-Revisionen eingehen könnte. — <https://www.esmo.org/guidelines/living-guidelines/esmo-living-guideline-early-and-locally-advanced-nsclc/staging-and-risk-assessment/clinical-and-pathological-staging>, Abruf 2026-12-03
  - IASLC Staging Project for Lung Cancer (Travis et al.), J Thorac Oncol 2024;19(7):1028–1051: Abstract, Conclusions. Grad: keiner (Vorschlag des Staging-Projekts); Evidenzlevel: n/a. Sinngemäß: Das Staging-Projekt empfiehlt, STAS in der 9. TNM-Auflage als histologischen Deskriptor zu führen. Grundlage: 4061 resezierte NSCLC im pathologischen Stadium I; STAS bei 22,9 %, mit schlechterem rezidivfreiem und Gesamtüberleben, unabhängig von der viszeralen Pleurainvasion. — <https://doi.org/10.1016/j.jtho.2024.03.015>, Abruf 2026-12-03
- **Hinweise:** In den Teilen 01–06 und im Katalog nicht vorhanden (Textsuche nach „STAS“ und „spread through“). Gehört als Merkmal zum Pathologiebericht des Resektats (Kandidat structuredPathologyReport, Teil 01), neben L, V und Pn (Kandidat lymphovascularPerineuralInvasion). Ändert die T-Kategorie nicht. Das DKG-Template Pathologiebericht Lungenkarzinom – Resektionspräparat (Dateistand 15.04.2024) nennt STAS nicht (Textsuche, Gegenprüfung 2026-12-04; ob diese Vorlage die aktuelle ist, nicht bestätigt). Die TNM-Bände selbst wurden nicht gelesen; ESMO und IASLC nur sinngemäß wiedergegeben.

### 2 `interstitialLungDiseaseStatus` — Interstitielle Lungenerkrankung als Entscheidungsgröße vor kurativer Therapie

- **Definition:** Angabe, ob eine interstitielle Lungenerkrankung (ILD), etwa eine Lungenfibrose, vermutet wird oder gesichert ist, und ob sie vor der Therapieentscheidung multidisziplinär mit ILD-Expertise beurteilt wurde.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** kein Hinweis | Verdacht auf ILD | ILD gesichert (Art, z. B. idiopathische Lungenfibrose); multidisziplinäre ILD-Beurteilung erfolgt ja/nein (Vorschlag; die Quelle nennt keine Werteliste)
- **Bezug zum Katalog:** ergaenzt `comorbidity`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - ESMO Living Guideline Early and Locally Advanced NSCLC, v1.3 (August 2026); Grundlage: ESMO CPG, Ann Oncol 2025;36(11):1245–1262: Staging and Risk Assessment › Pre-treatment Risk Assessment, Empfehlung zu Patient:innen mit vermuteter oder gesicherter ILD. Grad: B; Evidenzlevel: III. Sinngemäß: Wegen der schwierigen Diagnose und der behandlungsbedingten Risiken kann empfohlen werden, bei vermuteter oder gesicherter ILD multidisziplinäre ILD-Expert:innen in die Therapieentscheidung einzubeziehen. — <https://www.esmo.org/guidelines/living-guidelines/esmo-living-guideline-early-and-locally-advanced-nsclc/staging-and-risk-assessment/pre-treatment-risk-assessment>, Abruf 2026-12-03
  - ESMO Living Guideline Early and Locally Advanced NSCLC, v1.3 (August 2026); Grundlage: ESMO CPG, Ann Oncol 2025;36(11):1245–1262: Management of Resectable Stage I–III NSCLC › Radiotherapy, Empfehlung zur Stereotaxie bei interstitieller Lungenfibrose. Grad: B; Evidenzlevel: III. Sinngemäß: Eine stereotaktische Bestrahlung kann für Teilgruppen von Patient:innen mit interstitieller Lungenfibrose nach multidisziplinärer Beratung und gemeinsamer Entscheidung mit der Patient:in empfohlen werden. — <https://www.esmo.org/guidelines/living-guidelines/esmo-living-guideline-early-and-locally-advanced-nsclc/management-of-early-and-locally-advanced-nsclc/management-of-resectable-stage-i-nsclc/management-of-resectable-stage-i-iii-nsclc-radiotherapy>, Abruf 2026-12-03
  - ERS clinical practice guidelines for the management of patients with idiopathic pulmonary fibrosis and lung cancer, Eur Respir J 2026, online 19.11.2026 (PMID 43057869); Heft und Seiten noch nicht vergeben: Abstract (PubMed), Results, Conclusion. Grad: Volltext nicht gelesen (11 bedingte Empfehlungen nach GRADE laut Abstract); Evidenzlevel: n/a. Sinngemäß: Erste ERS-Leitlinie zu idiopathischer Lungenfibrose und Lungenkrebs: elf bedingte Empfehlungen zu Operation, Stereotaxie, Radiochemotherapie, Chemo-, Immun- und zielgerichteter Therapie. Im lokal fortgeschrittenen Stadium rät sie wegen sehr häufiger akuter Exazerbationen von gleichzeitiger Radiochemotherapie ab. Die Behandlung verlangt eine multidisziplinäre Abwägung der konkurrierenden Risiken in Zentren mit ILD- und onkologischer Erfahrung. — <https://doi.org/10.1183/13993003.01271-2026>, Abruf 2026-12-04
- **Hinweise:** comorbidity (primarycare) führt Diagnosen nach ICD-10-GM, aber nicht ihre Rolle für die Therapieentscheidung. Nah am Kandidaten immunotherapyRiskFactors (Teil 02, ergänzt riskFactorAndAlert); vor der Aufnahme zusammenführen oder abgrenzen. Die ILD als eigene Angabe fehlt in den Teilen 01–06. Gegenprüfung 2026-12-04: Teil 01 hat den Kandidaten nonNeoplasticLungFinding (Lungenfibrose im tumorfreien Gewebe des Resektats, pathologischer Befund); der Screening-Entwurf incidentalFinding nennt die interstitielle Lungenauffälligkeit (ILA) als Beispiel eines Nebenbefunds. Beide erfassen den Befund, nicht seine Rolle für die Therapieentscheidung. Die ERS-Leitlinie zu IPF und Lungenkrebs (online 19.11.2026) ist neu und stützt den Kandidaten; nur das Abstract wurde gelesen.

### 3 `molecularActionabilityTier` — Klinische Handlungsrelevanz einer molekularen Veränderung (ESCAT-Stufe)

- **Definition:** Einstufung einer nachgewiesenen genomischen Veränderung nach der ESMO Scale for Clinical Actionability of molecular Targets (ESCAT), mit Angabe der verwendeten ESCAT-Version.
- **Abschnitt:** pathologie-molekular · **Priorität:** C · **Sensibel:** ja
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** ESCAT 2018 (so in den ESMO-Leitlinien): Stufen I bis V und X, mit Unterstufen wie I-A; ESCAT v2 (Ann Oncol 2026;37(12), online Oktober 2026): Stufe I proven / inferred / extrapolated, Stufe II mit drei Unterstufen, X-A / X-B, dazu eine vierstufige Resistenzskala. Version immer mit angeben.
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - ESMO Living Guideline Early and Locally Advanced NSCLC, v1.3 (August 2026); Grundlage: ESMO CPG, Ann Oncol 2025;36(11):1245–1262: Startseite der Living Guideline, Abschnitt „ESMO-MCBS and ESCAT“ (Notes and References), ESCAT-Hinweis. Grad: keiner (Erläuterung); Evidenzlevel: n/a. Sinngemäß: ESCAT-Werte (Mateo 2018) gelten nur für Veränderungen aus genomischen Analysen (PCR, NGS, ISH). Die Leitlinie nennt die Stufen I bis V und X und versieht ihre Biomarker-Empfehlungen mit ESCAT-Werten, z. B. EGFR-Mutation „ESCAT I-A“. — <https://www.esmo.org/guidelines/living-guidelines/esmo-living-guideline-early-and-locally-advanced-nsclc>, Abruf 2026-12-03
  - ESCAT version 2 (El Helali et al.), Ann Oncol 2026;37(12):1628–1643, online 21.10.2026, doi:10.1016/j.annonc.2026.09.008: Abstract, Results. Grad: keiner (Klassifikation); Evidenzlevel: n/a. Sinngemäß: ESCAT v2 gliedert Stufe I in proven, inferred und extrapolated, Stufe II in drei Unterstufen nach Evidenzart und Stufe X in X-A und X-B; neu sind Kriterien für tumoragnostische Zulassungen und eine vierstufige Skala für Resistenz-Biomarker. — <https://doi.org/10.1016/j.annonc.2026.09.008>, Abruf 2026-12-03
- **Hinweise:** Eher ein Attribut zu den Kandidaten driverAlterationFinding (Teil 01) und zum Bestandselement molecularResistanceFinding als ein eigenes Element. Nutzen vor allem im molekularen Tumorboard (Kandidat molecularTumorBoardPresentation). Die ESMO-Leitlinien verwenden ESCAT 2018; seit Oktober 2026 gibt es ESCAT v2 (siehe Offene Punkte). Sensibel wie alle genetischen Tumordaten.

### 4 `metastasisPathologicalConfirmation` — Pathologische Sicherung einer solitären Metastase oder des Mediastinalbefalls bei Oligometastasierung

- **Definition:** Angabe, ob bei nur einer Metastasenlokalisation in der Bildgebung die Metastase und bei Oligometastasierung der mediastinale Lymphknotenbefall zytologisch oder histologisch gesichert wurde, mit Ergebnis.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept + dateTime
- **Werte / Einheit:** Sicherung: histologisch | zytologisch | nicht erfolgt (mit Grund); Ergebnis: bestätigt | nicht bestätigt; gesicherter Ort; Datum (Vorschlag)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - ESMO Living Guideline Non-Oncogene-Addicted Metastatic NSCLC, v1.2 (Januar 2025, laut Zitierhinweis der Seite); Grundlage: ESMO CPG, Ann Oncol 2023;34(4):358–376: Staging and Risk Assessment, Empfehlung zur solitären Metastase. Grad: A; Evidenzlevel: IV. Sinngemäß: Liegt in der Bildgebung nur eine Metastasenlokalisation vor, soll versucht werden, das Stadium IV zytologisch oder histologisch zu bestätigen. — <https://www.esmo.org/guidelines/living-guidelines/esmo-living-guideline-non-oncogene-addicted-metastatic-non-small-cell-lung-cancer/staging-and-risk-assessment>, Abruf 2026-12-03
  - ESMO Living Guideline Oncogene-addicted Metastatic NSCLC, v1.4 (November 2026); Grundlage: ESMO CPG, Ann Oncol 2023;34(4):339–357: Staging and Risk Assessment, Empfehlung zur Oligometastasierung. Grad: A; Evidenzlevel: IV. Sinngemäß: Bei Oligometastasierung soll der mediastinale Befall pathologisch bestätigt werden, wenn das Ergebnis den Therapieplan beeinflussen kann. — <https://www.esmo.org/guidelines/living-guidelines/esmo-living-guideline-oncogene-addicted-metastatic-nsclc/staging-and-risk-assessment>, Abruf 2026-12-03
- **Hinweise:** Ergänzt die Kandidaten oligometastaticDiseaseStatus und distantMetastasisSite (Teil 01) um die Sicherung; die mediastinale Sicherung überschneidet sich mit mediastinalNodalStagingProcedure (Teil 01). Vor der Aufnahme prüfen, ob eine Zusatzangabe an diesen Kandidaten genügt. B statt A, weil ESMO in Deutschland nicht verbindlich ist (siehe Lesehilfe).

### 5 `metastaticSpinalCordCompression` — Metastatische Rückenmarkkompression

- **Definition:** Drohende oder manifeste Kompression des Rückenmarks durch Metastasen, mit neurologischen Ausfällen, Datum der Feststellung und eingeleiteter Behandlung. Onkologischer Notfall.
- **Abschnitt:** supportiv · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept + dateTime
- **Werte / Einheit:** Status: drohend | manifest; neurologisches Defizit ja/nein; Behandlung: Strahlentherapie | Operation | Kortikosteroid | keine (Vorschlag)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - ESMO Living Guideline Non-Oncogene-Addicted Metastatic NSCLC, v1.2 (Januar 2025, laut Zitierhinweis der Seite); Grundlage: ESMO CPG, Ann Oncol 2023;34(4):358–376: Locoregional Therapy › Role of Palliative Radiotherapy (RT) in Stage IV Disease, Empfehlung zur Rückenmarkkompression. Grad: B; Evidenzlevel: II. Sinngemäß: Neurologische Symptome durch Rückenmarkkompression lassen sich durch eine frühe Strahlentherapie lindern; eine frühe Bestrahlung wird deshalb geraten. — <https://www.esmo.org/guidelines/living-guidelines/esmo-living-guideline-non-oncogene-addicted-metastatic-non-small-cell-lung-cancer/locoregional-therapy/role-of-palliative-radiotherapy-rt-in-stage-iv-disease>, Abruf 2026-12-03
- **Hinweise:** Die S3-LL Lungenkarzinom nennt die drohende Querschnittslähmung nur als Beispiel für rasch einzuleitende lokale Maßnahmen (zitiert bei den Kandidaten localAblativeTherapyOfMetastases und interventionalSymptomProcedure); ein eigenes Element fehlt in den Teilen 01–06. Reiht sich neben superiorVenaCavaSyndrome, centralAirwayObstruction und hemoptysis (Teil 03) ein.

### 6 `specimenAdequacyForBiomarkerTesting` — Eignung der Probe für Subtypisierung und Biomarkertestung

- **Definition:** Angabe, ob das bei der Diagnostik gewonnene Material für die histologische Subtypisierung und alle angeforderten prädiktiven Biomarker ausgereicht hat oder eine erneute Probenentnahme nötig war.
- **Abschnitt:** pathologie-molekular · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** ausreichend für Diagnose und Biomarker | ausreichend nur für die Diagnose | nicht ausreichend; erneute Probenentnahme ja/nein mit Datum (Vorschlag)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - NICE QS17 Lung cancer in adults, zuletzt aktualisiert 08.07.2026; kleinere Änderung November 2026: Quality statement 6: Tissue sampling [2012, updated 2019], Statement und Quality measures (Process a–c). Grad: keiner (Qualitätsstatement); Evidenzlevel: n/a. Sinngemäß: Erwachsene mit NSCLC im Stadium 3 oder 4 sollen bei der Gewebeentnahme Proben erhalten, die für die pathologische Diagnose und prädiktive Biomarker geeignet sind. Messgrößen: Anteil mit einem zweiten diagnostischen Eingriff für Subtyp oder Biomarker; Anteil mit Subtyp „not otherwise specified“; Anteil, der erfolgreich auf alle relevanten Biomarker getestet wurde. — <https://www.nice.org.uk/guidance/qs17/chapter/Quality-statement-6-Tissue-sampling>, Abruf 2026-12-03
  - NICE NG122 Lung cancer: diagnosis and management, veröffentlicht 28.03.2019, zuletzt aktualisiert 08.03.2024; kleinere Änderungen bis November 2026: Diagnosis and staging, Empf. 1.2.11 [2011, amended 2019]. Grad: keiner (NICE-Empfehlung ohne Grad); Evidenzlevel: n/a. Sinngemäß: Bei der Probenentnahme sicherstellen, dass das Material ohne unvertretbares Risiko für Diagnose, Subtypisierung und molekulare Marker ausreicht. — <https://www.nice.org.uk/guidance/ng122/chapter/Diagnosis-and-staging>, Abruf 2026-12-03
  - ESMO Living Guideline Non-Oncogene-Addicted Metastatic NSCLC, v1.2 (Januar 2025, laut Zitierhinweis der Seite); Grundlage: ESMO CPG, Ann Oncol 2023;34(4):358–376: Pathology and Molecular Biology, Empfehlungen zu Gewebemenge und NSCLC-NOS. Grad: A; Evidenzlevel: IV. Sinngemäß: Es soll genug Gewebe für histologische Diagnose und molekulare Testung gewonnen werden; bei unzureichender Erstprobe kann eine erneute Biopsie nötig sein. Der Anteil „NSCLC not otherwise specified“ soll mit Immunhistochemie unter 10 % gehalten werden. — <https://www.esmo.org/guidelines/living-guidelines/esmo-living-guideline-non-oncogene-addicted-metastatic-non-small-cell-lung-cancer/pathology-and-molecular-biology>, Abruf 2026-12-03
- **Hinweise:** Nah an den Kandidaten tumorCellContent, pathologySpecimen, molecularPathologyTesting (Teil 01; enthält nach der Konsolidierung liquidBiopsyAtDiagnosis mit dem Grund „Gewebe nicht ausreichend, erneute Biopsie nicht vertretbar“, S3-LL Empf. 6.64) und driverAlterationFinding (Ergebnis „nicht auswertbar“). Neu ist die Angabe, ob die Probe ausreichte und neu entnommen werden musste. Nach dem Wortlaut der Prioritätsregel wäre A möglich (Qualitätsstatement mit Messgrößen); B, weil NICE in Deutschland nicht gilt.

### 7 `fieldExerciseTest` — Einfacher Belastungstest vor kurativer Therapie (z. B. Shuttle-Walk-Test)

- **Definition:** Durchführung und Ergebnis eines Belastungstests ohne Spiroergometrie zur Einschätzung der Belastbarkeit vor einer Lungenresektion bei mittlerem bis hohem Risiko für postoperative Atemnot.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept + Quantity
- **Werte / Einheit:** Test (z. B. Shuttle-Walk-Test); zurückgelegte Strecke in m; NICE nennt mehr als 400 m als Grenze guter Funktion. Weitere Testarten erst nach Lektüre der ERS/ESTS-Leitlinie 2025 ergänzen.
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - NICE NG122 Lung cancer: diagnosis and management, veröffentlicht 28.03.2019, zuletzt aktualisiert 08.03.2024; kleinere Änderungen bis November 2026: Management › Assessing people with NSCLC for treatment with curative intent › Lung function, Empf. 1.4.13 [2011]. Grad: keiner (NICE: „consider“); Evidenzlevel: n/a. Sinngemäß: Bei mittlerem bis hohem Risiko für postoperative Atemnot einen Shuttle-Walk-Test erwägen; eine Strecke über 400 m gilt als gute Funktion. — <https://www.nice.org.uk/guidance/ng122/chapter/Management>, Abruf 2026-12-03
  - ERS/ESTS Clinical practice guideline on assessing fitness for curative-intent lung cancer treatment (Brunelli et al.), Eur Respir J 2025;66(5):2500156, online 13.11.2025; parallel Eur J Cardiothorac Surg 2025;67(11); ersetzt ERS/ESTS 2009: Abstract (Europe PMC), PMID 41232938. Grad: Volltext nicht gelesen; Evidenzlevel: n/a. Sinngemäß: Die Leitlinie gibt Empfehlungen zu Lungenfunktion, seitengetrennter Lungenfunktion, Belastungstests, kardialer Abklärung, Prähabilitation, Sublobärresektion, Risiko-Scores und Komorbiditäten. Den Wortlaut der Empfehlungen konnte dieser Lauf nicht lesen (Abonnement). — <https://doi.org/10.1183/13993003.00156-2025>, Abruf 2026-12-04
- **Hinweise:** Ergänzt die Kandidaten maximalOxygenUptake und predictedPostoperativeLungFunction (Teil 01); Kap. 6.7 der S3-LL ist ausgesetzt. Die ERS/ESTS-Leitlinie 2025 löst die Fassung von 2009 ab und ist vor der Aufnahme zu lesen. Name bewusst allgemein gehalten, bis die Testarten feststehen.

### 8 `namedKeyContact` — Benannte feste Ansprechperson im Behandlungsverlauf

- **Definition:** Name, Rolle und Erreichbarkeit einer festen Ansprechperson (z. B. onkologische Fachpflegekraft oder Lotsin), die die Patient:in über die Behandlungsabschnitte begleitet, mit Datum der Benennung.
- **Abschnitt:** register-uebergreifend · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** Reference + date
- **Werte / Einheit:** Person und Rolle; Kontaktweg; Datum der Benennung; Name der Patient:in mitgeteilt ja/nein (Vorschlag)
- **Bezug zum Katalog:** ergaenzt `coTreatingProviderContact`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - NICE QS17 Lung cancer in adults, zuletzt aktualisiert 08.07.2026; kleinere Änderung November 2026: Quality statement 3: Lung cancer clinical nurse specialist [2012, updated 2019], Statement und Quality measures (Process a–c). Grad: keiner (Qualitätsstatement); Evidenzlevel: n/a. Sinngemäß: Erwachsene mit vermutetem oder gesichertem Lungenkrebs haben Zugang zu einer namentlich benannten spezialisierten Pflegefachkraft. Messgrößen u. a.: Anteil, bei dem diese Fachkraft bei der Diagnosemitteilung anwesend war, und Anteil, dem ihr Name genannt wurde. — <https://www.nice.org.uk/guidance/qs17/chapter/Quality-statement-3-Lung-cancer-clinical-nurse-specialist>, Abruf 2026-12-03
  - NICE NG122 Lung cancer: diagnosis and management, veröffentlicht 28.03.2019, zuletzt aktualisiert 08.03.2024; kleinere Änderungen bis November 2026: Support from clinical nurse specialists; Follow-up and patient perspectives, Empf. 1.1.1 [2011] und 1.19.3 [2011]. Grad: keiner (NICE-Empfehlung ohne Grad); Evidenzlevel: n/a. Sinngemäß: Eine spezialisierte Pflegefachkraft soll in allen Phasen zur Unterstützung von Patient:in und Angehörigen verfügbar sein; Patient:innen sollen wissen, wie sie diese zwischen den Terminen erreichen. — <https://www.nice.org.uk/guidance/ng122/chapter/Support-from-clinical-nurse-specialists>, Abruf 2026-12-03
- **Hinweise:** Die Rolle „lung cancer clinical nurse specialist“ gibt es in der deutschen Regelversorgung so nicht; vergleichbar sind Lotsen- oder Fallmanagement-Modelle. coTreatingProviderContact listet alle Mitbehandelnden, aber keine feste Hauptansprechperson. Nach dem Wortlaut der Regel wäre A möglich (Qualitätsstatement); C wegen fehlender Entsprechung in Deutschland.

### 9 `lungCancerQualityOfLifeLc29` — Lungenkrebsspezifische Lebensqualität (EORTC QLQ-LC29)

- **Definition:** Patientenberichtete lungenkrebsspezifische Symptome und Nebenwirkungen mit dem EORTC-Modul QLQ-LC29 als Ergänzung zum QLQ-C30, mit Erhebungszeitpunkt.
- **Abschnitt:** register-uebergreifend · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** decimal (Skalenwert 0–100 je Skala) + dateTime
- **Werte / Einheit:** Fünf Mehr-Item-Skalen (Husten, Kurzatmigkeit, Angst vor Progression, Haarprobleme, operationsbezogene Symptome) und 15 Einzelitems laut Validierungsstudie; Zeitpunkte nach ICHOM: vor der Therapie, 3, 6 und 12 Monate nach Therapiebeginn, danach jährlich
- **Bezug zum Katalog:** ergaenzt `qolEortcQlqC30`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - ICHOM Lung Cancer Standard Set (Mak et al., Eur Respir J 2016;48(3):852–860), Set-Version 4.1.0 (Flyer, revidiert Februar 2023); zitiert wird die Primärpublikation 2016 (CC BY-NC 4.0): Table 2 (Outcomes), Zeilen „Dyspnoea“ und „Cough“, Eur Respir J 2016;48:852–860, Tab. 2. Grad: keiner (Standard Set, Konsens); Evidenzlevel: n/a. „Tracked via EORTC QLQ-LC13“ — <https://doi.org/10.1183/13993003.02049-2015>, Abruf 2026-12-03
  - ICHOM Lung Cancer Standard Set (Mak et al., Eur Respir J 2016;48(3):852–860), Set-Version 4.1.0 (Flyer, revidiert Februar 2023); zitiert wird die Primärpublikation 2016 (CC BY-NC 4.0): Abschnitt „Degree of health“ (Zeitpunkte der patientenberichteten Größen), Eur Respir J 2016;48:852–860, Fließtext. Grad: keiner (Standard Set, Konsens); Evidenzlevel: n/a. „We recommend assessing patient-reported outcomes prior to treatment as a baseline (or at diagnosis if no treatment was pursued), at 3, 6 and 12 months following initiation of treatment, and then annually“ — <https://doi.org/10.1183/13993003.02049-2015>, Abruf 2026-12-03
  - EORTC Quality of Life Group: QLQ-LC29, Modulseite, Status „validated“: Projektseite „Lung Cancer (update of QLQ-LC13)“, Summary, Achievements. Grad: keiner (Instrument); Evidenzlevel: n/a. Sinngemäß: QLQ-LC29 ist die Aktualisierung des QLQ-LC13 mit zusätzlichen Items zu Nebenwirkungen zielgerichteter Therapien und der Operation; das Modul ist als validiert geführt; der Fragebogen wird auf Anfrage abgegeben. — <https://qol.eortc.org/questionnaire/qlq-lc29/>, Abruf 2026-12-03
  - Koller et al., Psychometric properties of the updated EORTC module QLQ-LC29, Lancet Oncol 2020;21(5):723–732: Abstract, Findings. Grad: keiner (Validierungsstudie); Evidenzlevel: n/a. Sinngemäß: Internationale Feldstudie mit 523 Patient:innen in 12 Ländern; Struktur aus fünf Mehr-Item-Skalen und 15 Einzelitems, gute Reliabilität. — <https://doi.org/10.1016/S1470-2045(20)30093-0>, Abruf 2026-12-03
- **Hinweise:** qolEortcQlqC30 (surveillance) erfasst nur die Globalskala des QLQ-C30. ICHOM nennt noch das Vorgängermodul QLQ-LC13; die EORTC führt QLQ-LC29 als dessen Aktualisierung (Abweichung, siehe Offene Punkte). Nutzungsbedingungen der EORTC nicht gelesen; der Fragebogen wird über eine Anfrage bezogen. Ob der Name dem Muster von qolEortcQlqC30 folgen soll (etwa qolEortcQlqLc29), ist zu entscheiden.

### 10 `educationalLevel` — Höchster Bildungsabschluss

- **Definition:** Von der Patient:in angegebener höchster Bildungsabschluss als Näherung für den sozioökonomischen Status, zur Risikoadjustierung beim Vergleich von Behandlungsergebnissen.
- **Abschnitt:** register-uebergreifend · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Stufen der International Standard Classification of Education (ISCED), je Land zugeordnet; Version der ISCED nicht geprüft
- **Bezug zum Katalog:** ergaenzt `socialSituation`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - ICHOM Lung Cancer Standard Set (Mak et al., Eur Respir J 2016;48(3):852–860), Set-Version 4.1.0 (Flyer, revidiert Februar 2023); zitiert wird die Primärpublikation 2016 (CC BY-NC 4.0): Abschnitt Case-mix variables, Eur Respir J 2016;48:852–860, Fließtext. Grad: keiner (Standard Set, Konsens); Evidenzlevel: n/a. „We recommend collecting the patient-reported highest level of education as a surrogate measurement of SES“ — <https://doi.org/10.1183/13993003.02049-2015>, Abruf 2026-12-03
  - ICHOM Lung Cancer Standard Set (Mak et al., Eur Respir J 2016;48(3):852–860), Set-Version 4.1.0 (Flyer, revidiert Februar 2023); zitiert wird die Primärpublikation 2016 (CC BY-NC 4.0): Table 1 (Case-mix), Fußnote ¶ zu „Educational level“, Eur Respir J 2016;48:852–860, Tab. 1. Grad: keiner (Standard Set, Konsens); Evidenzlevel: n/a. „level of schooling defined in each country as per the International Standard Classification of Education“ — <https://doi.org/10.1183/13993003.02049-2015>, Abruf 2026-12-03
- **Hinweise:** socialSituation (primarycare) nennt die berufliche Situation, nicht die Bildung. Nicht im Sinne der Lesehilfe sensibel, aber freiwillige Selbstauskunft. ICHOM nennt daneben die ethnische Zugehörigkeit; die ist hier nicht aufgenommen (siehe „Bewusst nicht aufgenommen“). Gegenprüfung 2026-12-04: Ob die Set-Version 4.1.0 den Bildungsstand noch führt, ist nicht bestätigt; Flyer und Website nennen nur Ergebnisgrößen, Reference Guide und Data Dictionary wurden nicht gelesen.

### 11 `timeFromDiagnosisToTreatment` — Zeit von der Diagnose bis zum Beginn der ersten Therapie

- **Definition:** Anzahl der Tage zwischen dem Diagnosedatum und dem Beginn der ersten tumorspezifischen Behandlung. Abgeleitete Größe aus vorhandenen Datumsangaben.
- **Abschnitt:** register-uebergreifend · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** integer (Tage), abgeleitet
- **Werte / Einheit:** Tage; Diagnosedatum nach der ENCR-Regel zum Inzidenzdatum; Therapiebeginn = erste tumorspezifische Maßnahme
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - ICHOM Lung Cancer Standard Set (Mak et al., Eur Respir J 2016;48(3):852–860), Set-Version 4.1.0 (Flyer, revidiert Februar 2023); zitiert wird die Primärpublikation 2016 (CC BY-NC 4.0): Abschnitt Other outcomes, Eur Respir J 2016;48:852–860, Fließtext. Grad: keiner (Standard Set, Konsens); Evidenzlevel: n/a. „We therefore recommend collecting the time from diagnosis of lung cancer to initiation of treatment.“ — <https://doi.org/10.1183/13993003.02049-2015>, Abruf 2026-12-03
  - ICHOM Lung Cancer Standard Set (Mak et al., Eur Respir J 2016;48(3):852–860), Set-Version 4.1.0 (Flyer, revidiert Februar 2023); zitiert wird die Primärpublikation 2016 (CC BY-NC 4.0): Table 2 (Outcomes), Zeile „Time from diagnosis to treatment“, Eur Respir J 2016;48:852–860, Tab. 2. Grad: keiner (Standard Set, Konsens); Evidenzlevel: n/a. „Diagnosed using pathology: starting first treatment“ — <https://doi.org/10.1183/13993003.02049-2015>, Abruf 2026-12-03
  - ERS guideline on various aspects of quality in lung cancer care (Blum et al.), Eur Respir J 2023;61(2):2103201: Abstract, Qualitätsmaßnahme 1. Grad: Volltext nicht gelesen (GRADE); Evidenzlevel: n/a. Sinngemäß: Die ERS-Leitlinie gibt unter anderem Empfehlungen zur Vermeidung von Verzögerungen in der Diagnostik- und Therapiephase. — <https://doi.org/10.1183/13993003.03201-2021>, Abruf 2026-12-03
  - NICE NG122 Lung cancer: diagnosis and management, veröffentlicht 28.03.2019, zuletzt aktualisiert 08.03.2024; kleinere Änderungen bis November 2026: Diagnosis and staging, Empf. 1.2.30 [2005, amended 2019]. Grad: keiner (NICE-Empfehlung ohne Grad); Evidenzlevel: n/a. Sinngemäß: Patient:innen, deren Lungenkrebs für eine radikale Behandlung, eine Chemotherapie oder eine symptomlindernde Bestrahlung in Frage kommt, ohne unangemessene Verzögerung behandeln. — <https://www.nice.org.uk/guidance/ng122/chapter/Diagnosis-and-staging>, Abruf 2026-12-03
- **Hinweise:** Kein eigenes Erfassungsfeld nötig, wenn cancerDiagnosis (Datum) und die Therapiedaten vorliegen (Kandidaten lungResectionProcedure, radiotherapyCourse, systemicTherapyPeriod). Zu entscheiden, ob abgeleitete Kennzahlen in den Katalog gehören. ICHOM verweist für das Diagnosedatum auf die ENCR-Empfehlung von 1995 (laut ENCR 2022 überarbeitet 1997); heute gilt die ENCR-Empfehlung zum Inzidenzdatum von 2022 (siehe Zusatzfundstellen). Abgeleitete Werte gibt es im Katalog schon (bodyMassIndex, weightChangePercent; Screening-Entwurf packYearsCalculated).

### 12 `surgicalComplicationGradeClavienDindo` — Schwere postoperativer Komplikationen nach Clavien-Dindo

- **Definition:** Schweregrad der Komplikationen nach einer Lungenresektion nach der Clavien-Dindo-Klassifikation. ICHOM wertet Ereignisse ab Grad III als schwerwiegend und erfasst sie während oder bis sechs Monate nach der Behandlung.
- **Abschnitt:** operation · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Clavien-Dindo-Grad I | II | IIIa | IIIb | IVa | IVb | V; für ICHOM: Ereignis ab Grad III ja/nein
- **Bezug zum Katalog:** ergaenzt `postTherapyComplication`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - ICHOM Lung Cancer Standard Set (Mak et al., Eur Respir J 2016;48(3):852–860), Set-Version 4.1.0 (Flyer, revidiert Februar 2023); zitiert wird die Primärpublikation 2016 (CC BY-NC 4.0): Table 2 (Outcomes), Zeile „Major surgical complications“, Eur Respir J 2016;48:852–860, Tab. 2. Grad: keiner (Standard Set, Konsens); Evidenzlevel: n/a. „Presence or absence of grade ≥3 event by Clavien–Dindo classification“ — <https://doi.org/10.1183/13993003.02049-2015>, Abruf 2026-12-03
  - ICHOM Lung Cancer Standard Set (Mak et al., Eur Respir J 2016;48(3):852–860), Set-Version 4.1.0 (Flyer, revidiert Februar 2023); zitiert wird die Primärpublikation 2016 (CC BY-NC 4.0): Abschnitt „Complications“, Eur Respir J 2016;48:852–860, Fließtext. Grad: keiner (Standard Set, Konsens); Evidenzlevel: n/a. „For patients treated with surgery, the consensus was to use the Clavien–Dindo classification“ — <https://doi.org/10.1183/13993003.02049-2015>, Abruf 2026-12-03
  - ICHOM Lung Cancer Standard Set (Mak et al., Eur Respir J 2016;48(3):852–860), Set-Version 4.1.0 (Flyer, revidiert Februar 2023); zitiert wird die Primärpublikation 2016 (CC BY-NC 4.0): Abstract, Eur Respir J 2016;48:852–860, Abstract. Grad: keiner (Standard Set, Konsens); Evidenzlevel: n/a. „complications during or within 6 months of treatment“ — <https://doi.org/10.1183/13993003.02049-2015>, Abruf 2026-12-03
- **Hinweise:** Der Kandidat postoperativeComplication (Teil 02) vermerkt, dass die S3-LL kein Graduierungssystem nennt; ICHOM liefert es. Das oBDS-Schema 3.1.0 führt Clavien-Dindo nur im Prostata-Modul (Element KomplPostOP_ClavienDindo), nicht für die Lunge (Schema geprüft). Für Strahlen- und Systemtherapie nutzt ICHOM CTCAE Grad ≥ 3; das deckt adverseEventCtcaeGrade. Gegenprüfung 2026-12-04: Flyer und Website der Set-Version 4.1.0 schreiben zu den akuten Komplikationen (Operation, Strahlen- und Systemtherapie) „Recorded via“ CTCAE Version 4.0. Ob 4.1.0 für Operationen noch Clavien-Dindo verlangt, ist nicht bestätigt (Data Dictionary nicht gelesen).

### 13 `treatmentRelatedDeath` — Therapiebedingter Tod (innerhalb von 30 oder 90 Tagen)

- **Definition:** Angabe, ob ein Tod innerhalb von 30 oder 90 Tagen nach einer tumorspezifischen Behandlung dieser Behandlung zugeschrieben wird, für Operation, Strahlen- und Systemtherapie.
- **Abschnitt:** register-uebergreifend · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** ja | nein | unklar; Bezugsbehandlung; Frist 30 | 90 Tage (Vorschlag)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - ICHOM Lung Cancer Standard Set (Mak et al., Eur Respir J 2016;48(3):852–860), Set-Version 4.1.0 (Flyer, revidiert Februar 2023); zitiert wird die Primärpublikation 2016 (CC BY-NC 4.0): Table 2 (Outcomes), Zeile „Treatment-related mortality“, Eur Respir J 2016;48:852–860, Tab. 2. Grad: keiner (Standard Set, Konsens); Evidenzlevel: n/a. „Death attributable to lung cancer treatment within 30 or 90 days“ — <https://doi.org/10.1183/13993003.02049-2015>, Abruf 2026-12-03
- **Hinweise:** Der Kandidat postoperativeComplication (Teil 02) erfasst die perioperative Sterblichkeit nur nach Operation, dateOfDeath (Teil 04) nur das Datum. Das oBDS-Schema 3.1.0 kennt beim Tod nur „Tod tumorbedingt“ und Todesursachen nach ICD (Tod_Typ, geprüft), keinen Therapiebezug. Die Todesursache selbst gehört in den Teil Krebsregister (siehe Zusatzfundstellen).

### 14 `placeOfDeath` — Tatsächlicher Sterbeort

- **Definition:** Ort, an dem die Patient:in gestorben ist.
- **Abschnitt:** palliativ · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** ICHOM nennt Krankenhaus, Pflegeheim, Hospiz, eigene Wohnung. Vorschlag: zu Hause | Pflegeeinrichtung | stationäres Hospiz | Palliativstation | Krankenhaus (andere Station) | Intensivstation | sonstiger Ort | unbekannt
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - ICHOM Lung Cancer Standard Set (Mak et al., Eur Respir J 2016;48(3):852–860), Set-Version 4.1.0 (Flyer, revidiert Februar 2023); zitiert wird die Primärpublikation 2016 (CC BY-NC 4.0): Table 2 (Outcomes), Zeile „Place of death“, Eur Respir J 2016;48:852–860, Tab. 2. Grad: keiner (Standard Set, Konsens); Evidenzlevel: n/a. „Where patient died“ — <https://doi.org/10.1183/13993003.02049-2015>, Abruf 2026-12-03
  - ICHOM Lung Cancer Standard Set (Mak et al., Eur Respir J 2016;48(3):852–860), Set-Version 4.1.0 (Flyer, revidiert Februar 2023); zitiert wird die Primärpublikation 2016 (CC BY-NC 4.0): Abschnitt „Quality measures at the end of life“, Eur Respir J 2016;48:852–860, Fließtext. Grad: keiner (Standard Set, Konsens); Evidenzlevel: n/a. „our group recommends capturing place of death, i.e. in a hospital, care home, hospice or the patient's own residence“ — <https://doi.org/10.1183/13993003.02049-2015>, Abruf 2026-12-04
- **Hinweise:** Gegenstück zum Kandidaten preferredPlaceOfCareAndDeath (Teile 03/04, gewünschter Ort); erst beide zusammen zeigen, ob der Wunsch erfüllt wurde. Laut Teil 04 verlangt die S3-LL Palliativmedizin den tatsächlichen Sterbeort nicht. ICHOM nennt als Datenquelle ein Sterberegister.

### 15 `hospitalDaysLastMonthOfLife` — Krankenhaus- und Intensivtage in den letzten 30 Lebenstagen

- **Definition:** Zahl der Tage im Krankenhaus oder auf der Intensivstation in den letzten 30 Tagen vor dem Tod. Abgeleitete Größe für die Intensität der Versorgung am Lebensende.
- **Abschnitt:** palliativ · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** integer (Tage), abgeleitet
- **Werte / Einheit:** Tage gesamt; davon Intensivstation
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - ICHOM Lung Cancer Standard Set (Mak et al., Eur Respir J 2016;48(3):852–860), Set-Version 4.1.0 (Flyer, revidiert Februar 2023); zitiert wird die Primärpublikation 2016 (CC BY-NC 4.0): Table 2 (Outcomes), Zeile „Duration of time spent in hospital at end of life“, Eur Respir J 2016;48:852–860, Tab. 2. Grad: keiner (Standard Set, Konsens); Evidenzlevel: n/a. „Number of days patient spent in hospital or ICU in last 30 days“ — <https://doi.org/10.1183/13993003.02049-2015>, Abruf 2026-12-03
  - ICHOM Lung Cancer Standard Set (Mak et al., Eur Respir J 2016;48(3):852–860), Set-Version 4.1.0 (Flyer, revidiert Februar 2023); zitiert wird die Primärpublikation 2016 (CC BY-NC 4.0): Abschnitt Quality measures at the end of life, Eur Respir J 2016;48:852–860, Fließtext. Grad: keiner (Standard Set, Konsens); Evidenzlevel: n/a. „Outcomes such as frequent hospitalisations and intensive care unit (ICU) admissions near the end of life have been assessed, and suggest improper use of aggressive intervention“ — <https://doi.org/10.1183/13993003.02049-2015>, Abruf 2026-12-03
- **Hinweise:** Ableitbar aus Aufenthaltsdaten und dem Sterbedatum (Kandidat dateOfDeath, Teil 04); verwandt mit lastTumorSpecificTherapyDate. Zu entscheiden, ob abgeleitete Kennzahlen in den Katalog gehören. ICHOM bezieht die Angabe auf alle Patient:innen mit Erkrankung im Endstadium (Tab. 2).

### 16 `bodySurfaceArea` — Körperoberfläche

- **Definition:** Gemessene oder aus Körpergröße und -gewicht berechnete Körperoberfläche mit Datum und Berechnungsformel; Bezugsgröße für die Dosierung vieler Zytostatika.
- **Abschnitt:** systemtherapie · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** Quantity (m²) + dateTime
- **Werte / Einheit:** m²; Formel (z. B. nach DuBois oder Mosteller); Körpergröße (cm) und Körpergewicht (kg) mit Datum
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** mCODE STU4 (4.0.0): StructureDefinition mcode-body-surface-area (in der Artefaktliste unter „Other“ geprüft, 2026-12-03 und 2026-12-04); fachliche Passung nicht geprüft
- **Fundstellen:**
  - HL7 FHIR IG mCODE, STU4, Paket 4.0.0 (2025-02-16): Artifacts Summary › Other, Profil „Body Surface Area“ (mcode-body-surface-area). Grad: keiner (Profil); Evidenzlevel: n/a. „Entire body surface area, either measured or calculated.“ — <https://hl7.org/fhir/us/mcode/STU4/artifacts.html>, Abruf 2026-12-03
  - HL7 FHIR IG mCODE, STU4, Paket 4.0.0 (2025-02-16): Artifacts Summary › Other, Extension „Normalization Basis“. Grad: keiner (Profil); Evidenzlevel: n/a. „The method (e.g., body weight, body surface area, flat dose, age) used to normalize the medication dosage.“ — <https://hl7.org/fhir/us/mcode/STU4/artifacts.html>, Abruf 2026-12-03
- **Hinweise:** Verwandt: bodyMassIndex (primarycare) und weightChangePercent (surveillance); Körpergröße und -gewicht führt der Katalog nicht als Einzelwerte. Die Teile 01–06 nennen die Körperoberfläche nicht. Dass die Dosierung von Zytostatika auf die Körperoberfläche bezogen wird, ist fachlich zu bestätigen; die Quelle nennt sie nur als eine mögliche Bezugsgröße.

### 17 `reasonForNoAnticancerTreatment` — Grund für keine tumorspezifische Therapie

- **Definition:** Grund, aus dem nach der Diagnose keine tumorspezifische Behandlung begonnen wurde.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** nach ENCR: Watchful Waiting | Active Surveillance | Watchful Waiting oder Active Surveillance | Ablehnung | nur symptomatische Behandlung | nicht spezifiziert | Tod der Patient:in
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** oBDS 3.1.0 (XSD vom 14.10.2026), nur teilweise deckungsgleich: Tumorkonferenz, Therapieempfehlung „KW“ (keine weitere tumorspezifische Therapie empfohlen) und Abweichung_Patientenwunsch (im Schema geprüft)
- **Fundstellen:**
  - ENCR Recommendation: Treatment Data Recording (phase I), 2025 (Dokumentversion 27-09-2024, PDF Januar 2025): 5. Reason for no treatment, Table 5, Variable „Reason for no anticancer treatment“ (Spalte Coding), S. 17 (PDF-Seite). Grad: keiner (Registerempfehlung, Tier 1); Evidenzlevel: n/a. „1 → Watchful waiting 2 → Active surveillance 3 → Watchful waiting or active surveillance 4 → Refusal 5 → Symptomatic treatment only 6 → Unspecified 7 → Patient’s death“ — <https://encr.eu/sites/default/files/Recommendations/ENCR-Recommendation_Treatment_EN_Jan2025.pdf>, Abruf 2026-12-03
  - ENCR Recommendation: Treatment Data Recording (phase I), 2025 (Dokumentversion 27-09-2024, PDF Januar 2025): Defining Treatment and Types of Treatments, S. 4 (PDF-Seite). Grad: keiner (Registerempfehlung); Evidenzlevel: n/a. „Tier 1 consists in the minimum required information“ — <https://encr.eu/sites/default/files/Recommendations/ENCR-Recommendation_Treatment_EN_Jan2025.pdf>, Abruf 2026-12-03
- **Hinweise:** Das Zitat gibt die Spalte „Coding“ der Tabelle wieder; Code 9 steht für fehlend oder unbekannt. Nah an den Kandidaten goalOfCare (Best Supportive Care, Teile 04/05) und tumorBoardGuidelineDeviation (Teile 01–03). Nutzen: Ausschlussgründe in Qualitätsindikatoren, z. B. Ablehnung, auswertbar machen. Abgleich mit dem Teil Krebsregister nötig. Nach dem Wortlaut der Regel wäre A möglich (ENCR-Mindestangabe); B, weil die ENCR-Empfehlung in Deutschland nicht verbindlich ist.

### 18 `vitalStatus` — Vitalstatus mit Datum der letzten Information

- **Definition:** Angabe, ob die Patient:in lebt oder verstorben ist, mit dem Datum, zu dem diese Information zuletzt gesichert wurde (letzter Kontakt oder Abgleich).
- **Abschnitt:** register-uebergreifend · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept + date
- **Werte / Einheit:** Vorschlag nach MII KDS (CodeSystem Vitalstatus): lebt (L) | verstorben (T) | unbekannt, nicht mehr auffindbar (A) | unbekannt, Nachsorge nicht mehr nötig (N) | unbekannt, anderenorts in Betreuung (B) | unbekannt, verweigert weitere Betreuung (V) | unbekannt (X); Zeitpunkt der Feststellung; Informationsquelle
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** MII KDS Base 2026.0.1 (Modul Person): StructureDefinition Vitalstatus (mii-pr-person-vitalstatus, Observation, <https://www.medizininformatik-initiative.de/fhir/core/modul-person/StructureDefinition/Vitalstatus>), CodeSystem Vitalstatus mit L, T, A, N, B, V, X; das logische Modell führt Zeitpunkt der Feststellung und Informationsquelle (im Paket geprüft 2026-12-04); fachliche Passung nicht geprüft
- **Fundstellen:**
  - ENCR Recommendation: Standard dataset, 2023 (PDF März 2023): Table 1, Zeile „Vital status“, S. 3. Grad: keiner (Registerempfehlung, Standarddatensatz); Evidenzlevel: n/a. „Needed for the study of survival“ — <https://encr.eu/sites/default/files/Recommendations/ENCR-Recommendation-standard-dataset_Mar2023.pdf>, Abruf 2026-12-03
  - ENCR Recommendation: Standard dataset, 2023 (PDF März 2023): Table 1, Zeile „Date of death or date of last follow-up“, S. 3. Grad: keiner (Registerempfehlung, Standarddatensatz); Evidenzlevel: n/a. „Date of death or date of last follow-up (dd/mm/yyyy)“ — <https://encr.eu/sites/default/files/Recommendations/ENCR-Recommendation-standard-dataset_Mar2023.pdf>, Abruf 2026-12-03
  - ICHOM Lung Cancer Standard Set (Mak et al., Eur Respir J 2016;48(3):852–860), Set-Version 4.1.0 (Flyer, revidiert Februar 2023); zitiert wird die Primärpublikation 2016 (CC BY-NC 4.0): Table 2 (Outcomes), Zeilen „Cause of death“ und „Overall survival“ (Zeitpunkt), Eur Respir J 2016;48:852–860, Tab. 2. Grad: keiner (Standard Set, Konsens); Evidenzlevel: n/a. „1 year post-initiation of treatment tracked annually for life“ — <https://doi.org/10.1183/13993003.02049-2015>, Abruf 2026-12-03
- **Hinweise:** Verwandt: lastPracticeContactDate (nur Hausarztpraxis) und der Kandidat dateOfDeath (Teil 04). Im oBDS-Schema 3.1.0 wurde kein eigenes Feld für das Datum der letzten Information gefunden (Textsuche im Schema). Die Krebsregister führen Vitalstatusinformationen; Abgleich mit dem Teil Krebsregister nötig. Nach dem Wortlaut der Regel wäre A möglich (ENCR-Standarddatensatz). Gegenprüfung 2026-12-04: Die MII führt den Vitalstatus im Modul Person (Paket de.medizininformatikinitiative.kerndatensatz.base 2026.0.1) mit Werteliste, Zeitpunkt der Feststellung und Informationsquelle.

## Zusätzliche Fundstellen für vorhandene Kandidaten und Elemente

Keine neuen Kandidaten. Die Tabelle nennt, was eine internationale Quelle zu einem Bestandselement, einem Screening-Entwurf oder einem Kandidaten der Teile 01–06 beiträgt. ESMO und NICE sind sinngemäß wiedergegeben.

| Nr | Bezug | Quelle und Fundstelle | Aussage | Folge |
|--:|---|---|---|---|
| 1 | `smokingStatus` (Bestand; Kandidat Teile 01–05) | ICHOM, Tab. 1, Fußnote ƒ; ESMO OA-mNSCLC, Diagnosis [IV, A]; ESMO NOA-mNSCLC, Staging [IV, A] | ICHOM: Status bei Diagnose; nie geraucht = unter 100 Zigaretten im Leben, ehemals = Rauchstopp mindestens 1 Jahr vor Diagnose. ESMO nutzt dieselbe Grenze von 100 Zigaretten und verlangt eine genaue Rauchanamnese. | Wertedefinitionen angleichen |
| 2 | `tumorLocalisation` (Bestand; Seite ist dort offener Punkt) | ENCR Standarddatensatz 2023, Tab. 1, Zeile Laterality | Die Seite soll bei allen soliden Tumoren paariger Organe erfasst werden, die Lunge ist ausdrücklich genannt; beidseitige Fälle getrennt registrieren. | Fundstelle ergänzen; oBDS-Feld Seitenlokalisation (Schema 3.1.0 geprüft) gehört in den Teil Krebsregister |
| 3 | Todesursache (Kandidat `dateOfDeath`, Teil 04; Teil Krebsregister) | ENCR Standarddatensatz 2023, Tab. 1; ICHOM, Tab. 2, Zeile Cause of death | ENCR: Todesursache nach der Todesursachenstatistik des Gebiets. ICHOM: Tod durch Lungenkrebs laut Totenschein, jährlich. | oBDS Tod_tumorbedingt und Todesursache_ICD (Schema geprüft); Kandidat im Teil Krebsregister |
| 4 | `recurrenceOrSecondPrimary` (Bestand) | ENCR Recurrence, Progression and Transformation 2025, Tab. 1 und 2 | Episode Rezidiv, Progression oder Transformation mit Datum, Lokalisation lokal / regional / fern, Diagnosesicherung (Tier 1), Morphologie und rTNM (Tier 2). Rezidiv setzt eine vorherige komplette Remission voraus. | Werteliste prüfen; oBDS-Verlauf deckt den Tumorstatus je Kompartiment |
| 5 | `cancerDiagnosis` (Bestand; Kandidat Teil 01) | ENCR Inzidenzdatum 2022 (deutsche Fassung) | Gewählt wird das zeitlich erste von sieben Ereignissen; tritt innerhalb von drei Monaten ein Ereignis höherer Priorität ein, gilt dieses. Höchste Priorität hat die erste histologische oder zytologische Sicherung (Entnahmedatum vor Eingangs- und Befunddatum), dann der molekulare Test, die stationäre Aufnahme und die ambulante Konsultation. | Regel für das Diagnosedatum festlegen; auch für `timeFromDiagnosisToTreatment` |
| 6 | `diagnosisConfirmationMethod` (Kandidat Teile 01/02) | ENCR Diagnosesicherung 2022 (deutsche Fassung), Tab. 1 | Codes 0–9 von „nur Todesbescheinigung“ bis „zytogenetisch/molekular“; der höchste zutreffende Code gilt. | Werteliste angleichen |
| 7 | `lungCancerDetectionMode` (Kandidat Teil 06) | ENCR Method of Detection in Relation to Screening, März 2001 | Codes: im Screening entdeckt, Intervallkarzinom (lokale Definition), andere, unbekannt; nur für organisierte Programme sinnvoll. | Fundstelle und Werteliste ergänzen |
| 8 | `clinicalTnmClassification`, `pathologicalTnmClassification` (Kandidaten Teil 01) | ENCR Standarddatensatz 2023, Tab. 2; IASLC-Vorschläge zur 9. Auflage (J Thorac Oncol 2024;19(5) und (7)) | (y)cTNM und (y)pTNM; je Inzidenzjahr die verwendete TNM-Auflage festhalten. 9. Auflage mit N2a/N2b und M1c1/M1c2. | bestätigt die Kandidaten; ESMO NOA-mNSCLC verlangt noch TNM 8 (Abweichung) |
| 9 | `preoperativeCardiacAssessment` (Kandidat Teile 01/05) | ESMO Early, Pre-treatment Risk Assessment [IV, A]; NICE NG122 1.4.3–1.4.4; Brunelli et al., Ann Thorac Surg 2010;90(1):199–203 | Kardiale Abklärung vor Resektion einschließlich des rekalibrierten Thoracic Revised Cardiac Risk Index (ThRCRI); NICE: kardiologische Abklärung bei aktiver Herzerkrankung, mindestens 3 Risikofaktoren oder schlechter Belastbarkeit. | ThRCRI als Score-Wert ergänzen |
| 10 | `predictedPostoperativeLungFunction`, `maximalOxygenUptake` (Kandidaten Teil 01) | ESMO Early, Pre-treatment Risk Assessment [IV, A]; NICE NG122 1.4.11, 1.4.12, 1.4.14 | ppoFEV1 und ppoDLCO ab 60 % ohne weitere Tests; unter 30 % VO2max messen; VO2max unter 10 ml/kg/min: sublobäre oder nicht-operative Optionen besprechen. NICE: über 15 ml/kg/min gilt als gute Funktion. | Schwellen ergänzen (S3 Kap. 6.7 ausgesetzt) |
| 11 | `lymphNodeDissectionExtent` (Kandidat Teil 02) | ESMO Early, Surgery [III, A] | Drei mediastinale und drei hiläre Lymphknotenstationen entfernen (IASLC-Vorgabe). | Werteliste ergänzen |
| 12 | `tumorClonalityAnalysis` (Kandidat Teil 01) | ESMO Early, Clinical and Pathological Staging [III, A] | Bei mehreren Tumoren gleichen histologischen Typs NGS zur Unterscheidung von Mehrfach-Primärtumor und intrapulmonaler Metastase. | Fundstelle |
| 13 | `stagingBrainImaging` (Kandidat Teil 01) | ESMO Early [III, A]; ESMO NOA- und OA-mNSCLC, Staging [IV, B] bzw. [IV, A] bei neurologischen Zeichen | MRT des Schädels bei Stadium II–III vor kurativer Therapie; bei Stadium IV erwägen, bei neurologischen Zeichen erforderlich. | Fundstelle |
| 14 | `baselineLaboratoryPanel` (Kandidat Teil 01) | ESMO SCLC 2021, Staging [V, A]; ESMO NOA-mNSCLC, Staging [IV, A] | SCLC: u. a. Natrium, Kalium, Kalzium, Glukose, LDH, Kreatinin; NSCLC Stadium IV: zusätzlich endokrine und serologische Tests vor Immuncheckpoint-Inhibitoren. | Werteliste ergänzen |
| 15 | `cardiovascularBaselineRisk` (Kandidat Teil 03) | ESMO OA-mNSCLC, Staging [IV, A] | EKG vor zielgerichteter Therapie mit kardialem Risiko (z. B. QT-Verlängerung). | Fundstelle |
| 16 | `comorbidityIndexScore` (Kandidat Teil 02) | ICHOM, Tab. 1 | Komorbidität als Selbstauskunft mit dem modifizierten Self-Administered Comorbidity Questionnaire (SCQ). | Instrument ergänzen |
| 17 | `treatmentIntent` (Bestand) | ICHOM, Tab. 1, Fußnote ## | ICHOM zählt Best Supportive Care und die Behandlung einer Oligometastasierung zur palliativen Intention. | Abweichung zur deutschen Lesart prüfen (Oligometastasierung mit kurativem Ansatz) |
| 18 | `ecogPerformanceStatus`, `adverseEventCtcaeGrade` (Bestand) | ICHOM, Tab. 1 und 2; ICHOM-Flyer 4.1.0 | ECOG bei Diagnose, 1 Jahr nach Therapiebeginn und danach jährlich; schwere Toxizität als CTCAE (Version 4) Grad ≥ 3 innerhalb von 6 Monaten. Der Flyer 4.1.0 nennt CTCAE 4.0 für alle akuten Komplikationen. | Zeitpunkte; CTCAE-Version im Katalog prüfen (Katalog: v5.0/v6.0) |
| 19 | `firstFollowUpVisitDate` (Bestand) | NICE NG122 1.19.1 [2011] | Erster Nachsorgetermin bei einer Spezialist:in („specialist“) innerhalb von 6 Wochen nach Therapieende, danach regelmäßige Termine. | Fundstelle (nicht verbindlich) |
| 20 | `earlyPalliativeReferral` (Bestand) | ESMO OA-mNSCLC, Follow-up [I, A]; ERS 2023 (Abstract) | Frühe Palliativversorgung parallel zur onkologischen Behandlung im Stadium IV. | Fundstelle |
| 21 | `sharedDecisionDocumentation` (Kandidat Teil 03) | ERS 2023 (Abstract) | Nutzen von Entscheidungshilfen für Patient:innen als Qualitätsmaßnahme. | Fundstelle; Volltext lesen |
| 22 | `workupOutcome`, `screeningDataUseConsent` (Screening-Entwürfe, Teil 06) | Empfehlung des Rates 2022/C 473/01, Anlage Nr. 12 und Anhang „Lungenkrebs“; ESR/ERS 2020 und ERS Technical Standard 2023 (Abstracts) | Rat: Daten zu allen Screening-Untersuchungen, Abklärungen und Enddiagnosen einschließlich Stadium erfassen und auswerten; Lungenkrebs-Screening schrittweise einführen, mit Primär- und Sekundärprävention. ESR/ERS: Tabakentwöhnung und zentrales Register. | Fundstellen |
| 23 | `incidentalFinding`, `coronaryArteryCalcification`, `emphysemaSeverity` (Screening-Entwürfe) | SOLACE-Umfrage unter Radiolog:innen, Insights Imaging 2026 (CC BY 4.0) | Radiolog:innen in Europa sind uneins, welche Nebenbefunde zu berichten sind; verpflichtend nur bei klinischer Relevanz. | Hinweis; kein neuer Kandidat |
| 24 | `systemicTherapyEndReason` (Kandidat Teile 02/05); Ende der Strahlentherapie (Teil Krebsregister) | ICHOM, Tab. 1, Zeile „Completed treatment“ (Fallmix, Zeitpunkt nach der Behandlung); oBDS-Schema 3.1.0, Element Ende_Grund (Schema geprüft 2026-12-04) | ICHOM erfasst nach der Behandlung, ob sie mit oder ohne Dosisreduktion abgeschlossen wurde. Das oBDS kennt bei der Systemtherapie schon „R – reguläres Ende mit Dosisreduktion“ und „W – reguläres Ende mit Substanzwechsel“, bei der Strahlentherapie „F – Zieldosis erreicht mit Unterbrechung > 3 Kalendertage“. | Früherer Kandidat 16 `treatmentCompletionStatus` entfällt; Werteliste von `systemicTherapyEndReason` um „reguläres Ende mit Dosisreduktion“ ergänzen |

## Bewusst nicht aufgenommen

- **Ethnische Zugehörigkeit** (ICHOM): in Europa kaum erhebbar, so auch der ENCR-Standarddatensatz 2023; das von ENCR genannte Ersatzmerkmal Geburtsland hat keinen klaren Versorgungsnutzen.
- **Thoracoscore** (NICE NG122 1.4.1, 2011): in der deutschen Versorgung nicht als Standard belegt; Risiko-Scores erst nach Lektüre der ERS/ESTS-Leitlinie 2025 prüfen.
- **Prähabilitation** (ERS/ESTS 2025): laut Abstract ein Thema der Leitlinie; Wortlaut nicht gelesen, daher kein Kandidat.
- **ESMO-MCBS** und Zulassungsstatus (ESMO): beschreiben Therapien, nicht die Patient:in.
- **Tumormarker im Serum** (mCODE-Profil Tumor Marker Test): keine Empfehlung zur routinemäßigen Bestimmung in den gelesenen Lungenkrebs-Quellen gefunden.
- **Weitere mCODE-Profile** (Cancer Disease Status, Radiotherapy Course Summary, Genomics Report, Tumor Size, Human Specimen, Comorbidities): haben im Katalog oder in den Teilen 01–06 ein Gegenstück (`currentTumorStatus`, Strahlentherapie-, Molekular- und Pathologie-Kandidaten, `comorbidity`).
- **Struktur- und Prozessmerkmale** (NICE-Strukturmaße, ERS-Mindestmengen, EU-Programmorganisation, SOLACE-Rekrutierungswege): keine Angaben je Patient:in.

## Offene Punkte

1. **Priorität internationaler Quellen:** Hier höchstens B (siehe Lesehilfe). Soll ein NICE-Qualitätsstatement oder eine Angabe aus einem ENCR-Datensatz A begründen? Betroffen: `specimenAdequacyForBiomarkerTesting`, `namedKeyContact`, `reasonForNoAnticancerTreatment`, `vitalStatus`.
2. **Abgeleitete Größen:** `timeFromDiagnosisToTreatment` und `hospitalDaysLastMonthOfLife` lassen sich aus anderen Angaben berechnen. Zu entscheiden, ob solche Kennzahlen in den Katalog gehören oder in eine Auswertungsschicht. Der Katalog enthält schon abgeleitete Werte (`bodyMassIndex`, `weightChangePercent`).
3. **ICHOM:** Die Primärpublikation nennt TNM 7, der Flyer 4.1.0 (2023) noch CTCAE 4.0 und QLQ-LC13. Laut Flyer gilt CTCAE 4.0 für alle akuten Komplikationen, auch nach Operation; die Primärpublikation nennt dafür Clavien-Dindo. Welche Fallmix-Größen 4.1.0 noch führt, ist nicht bestätigt. Nutzungsbedingungen (kommerzielle Einschränkungen) und der Reference Guide sowie das Data Dictionary (Registrierung) sind vor einer Übernahme zu klären.
4. **EORTC QLQ-LC29:** Nutzungsbedingungen klären; Namensmuster gegenüber `qolEortcQlqC30` festlegen.
5. **ESCAT-Version:** Die ESMO-Leitlinien verwenden ESCAT 2018, seit Oktober 2026 gibt es v2. Vor einer Aufnahme festlegen, welche Version gilt; neue Standards nur mit Zustimmung (AGENTS.md Regel 2).
6. **ERS/ESTS 2025:** ersetzt die Fassung von 2009; Volltext nicht frei. Er kann weitere Kandidaten bringen (Belastungstests, Risiko-Scores, Prähabilitation, seitengetrennte Lungenfunktion) und betrifft die Kandidaten aus dem ausgesetzten Kap. 6.7 der S3-LL.
7. **ESMO NOA-mNSCLC:** Der Zitierhinweis nennt v1.2 (Januar 2025), die Seite verweist aber auf ein Update der Systemtherapie-Empfehlungen von 2025; die aktuelle Online-Version ist damit nicht eindeutig. Der Text verlangt noch TNM 8, die anderen ESMO-NSCLC-Leitlinien TNM 9.
8. **Abgleich mit dem Teil Krebsregister:** Seitenlokalisation, Todesursache, Verlauf, Vitalstatus, Grund für keine Therapie und Grund für das Therapieende (oBDS Ende_Grund, Zusatzfundstelle 24); dort führt das oBDS.
9. **NICE-Inhalte:** außerhalb des Vereinigten Königreichs nur mit Zustimmung nutzbar. In YAML-Dateien nur Verweise mit Empfehlungsnummer, keine Zitate.
10. **Audit-Log und Glossar:** nicht angefasst. Bei einer Aufnahme nachzutragen u. a.: STAS, ILD, IPF, ILA, ESCAT, ISCED, Clavien-Dindo, QLQ-LC29, ThRCRI, ENCR, ICHOM, mCODE, Shuttle-Walk-Test.
11. **ERS-Leitlinie IPF und Lungenkrebs (online 19.11.2026):** neu und in den Teilen 01–06 nicht berücksichtigt. Nur das Abstract wurde gelesen. Aufnahme als Quelle nur nach Zustimmung (AGENTS.md Regel 2); danach den Volltext auf weitere Angaben prüfen (z. B. präoperative Abklärung, antifibrotische Therapie, akute Exazerbation).
12. **Vitalstatus:** Die MII führt ihn im Modul Person (Paket Base 2026.0.1). Zu entscheiden, ob der Kandidat die MII-Werteliste übernimmt.

## Geprüfte Quellen (Abruf 2026-12-03, Nachprüfung 2026-12-04)

- ESMO Living Guideline Early and Locally Advanced NSCLC: <https://www.esmo.org/guidelines/living-guidelines/esmo-living-guideline-early-and-locally-advanced-nsclc>
- ESMO Living Guideline Non-Oncogene-Addicted Metastatic NSCLC: <https://www.esmo.org/guidelines/living-guidelines/esmo-living-guideline-non-oncogene-addicted-metastatic-non-small-cell-lung-cancer>
- ESMO Living Guideline Oncogene-addicted Metastatic NSCLC: <https://www.esmo.org/guidelines/living-guidelines/esmo-living-guideline-oncogene-addicted-metastatic-nsclc>
- ESMO CPG Small-cell lung cancer (2021): <https://www.esmo.org/guidelines/lung-and-chest-tumours/small-cell-lung-cancer>
- ESCAT v2 (Abstract): <https://doi.org/10.1016/j.annonc.2026.09.008>
- ICHOM Lung Cancer Set: <https://www.ichom.org/patient-centered-outcome-measure/lung-cancer/>
- ICHOM-Flyer Set-Version 4.1.0: <https://www.ichom.org/wp-content/uploads/2024/01/22-Lung-Cancer-Flyer.pdf>
- ICHOM Primärpublikation (Mak et al. 2016): <https://doi.org/10.1183/13993003.02049-2015>
- EORTC QLQ-LC29: <https://qol.eortc.org/questionnaire/qlq-lc29/>
- Koller et al. 2020 (Abstract): <https://doi.org/10.1016/S1470-2045(20)30093-0>
- HL7 mCODE STU4, Artefaktliste: <https://hl7.org/fhir/us/mcode/STU4/artifacts.html>
- UICC und TNM: <https://www.uicc.org/who-we-are/about-uicc/uicc-and-tnm>
- IASLC STAS (Abstract): <https://doi.org/10.1016/j.jtho.2024.03.015>
- ENCR-Empfehlungen (Liste und PDF): <https://encr.eu/ENCR-Recommendations>
- Empfehlung des Rates 2022/C 473/01 (Ratsdokument ST 14770/22): <https://data.consilium.europa.eu/doc/document/ST-14770-2022-INIT/de/pdf>
- SOLACE (EU-Kommission, HaDEA): <https://health.ec.europa.eu/non-communicable-diseases/cancer/europes-beating-cancer-plan-eu4health-financed-projects/projects/solace_en>
- EC-LuC (JRC): <https://cancer-screening-and-care.jrc.ec.europa.eu/en/ec-luc>
- ERS/ESTS 2025 (Europe PMC, Abstract): <https://doi.org/10.1183/13993003.00156-2025>
- ERS 2023 Qualität (Abstract): <https://doi.org/10.1183/13993003.03201-2021>
- ERS 2026 IPF und Lungenkrebs (Abstract, Gegenprüfung): <https://doi.org/10.1183/13993003.01271-2026>
- ERS Technical Standard Screening 2023 (Abstract): <https://doi.org/10.1183/13993003.00128-2023>
- ESR/ERS Statement Screening 2020 (Abstract): <https://doi.org/10.1183/13993003.00506-2019>
- NICE NG122: <https://www.nice.org.uk/guidance/ng122>
- NICE QS17: <https://www.nice.org.uk/guidance/qs17>
- oBDS XML-Schema 3.1.0 (Abgleich): <https://basisdatensatz.de/xml/oBDS_v3.1.0.xsd>
- MII KDS Base 2026.0.1, Paket mit Modul Person (Abgleich, Gegenprüfung): <https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.base/2026.0.1>

## Änderungen der Gegenprüfung

Gegenprüfung am 2026-12-04 (Opus 5.5, KI-Sub-Agent, Rolle Skeptiker). Alle Quellen wurden neu bei den Herausgebern abgerufen (ESMO-Seiten über die eingebetteten Seitendaten, NICE-Seiten, ENCR-PDF, ICHOM-Seite und -Flyer, Volltext der ICHOM-Primärpublikation über Europe PMC, ESMO-SCLC-Volltext über PubMed Central, mCODE-Artefaktliste und Paketliste, EORTC-Modulseite, UICC-Seite, Ratsdokument ST 14770/22, SOLACE-Projektseite, PubMed-Abstracts, oBDS-XSD, MII-Paket). Keine Quelldatei liegt im Repo.

**Bestätigt:**
- Fassungen: ESMO Early v1.3 (August 2026), NOA v1.2 (Januar 2025), OA v1.4 (November 2026); ESMO SCLC 2021 ohne neuere Fassung; ICHOM 4.1.0 (Februar 2023); mCODE STU4 4.0.0 (2025-02-16, weiter aktuell); NICE NG122 (zuletzt aktualisiert 08.03.2024, kleinere Änderungen 02/2026 und 11/2026) und QS17 (08.07.2026, kleinere Änderung 11/2026); UICC-Seite (letzte Aktualisierung 16.07.2026); ENCR-Liste (neuester Eintrag 2026); Ratsempfehlung vom 09.12.2022, ABl. C 473, S. 1–10; SOLACE 01.04.2023–31.03.2026; ERS/ESTS 2025 (online 13.11.2025, parallel Eur J Cardiothorac Surg 2025;67(11)).
- Alle 21 wörtlichen Zitate stehen so im Quelltext. Alle ESMO-Grade ([III, B], [IV, A], [II, B], [I, A], [V, A] usw.) und alle NICE-Empfehlungsnummern (1.1.1, 1.2.11, 1.2.30, 1.4.1, 1.4.3, 1.4.4, 1.4.11–1.4.14, 1.19.1, 1.19.3) und Jahresmarken stimmen. Zahlen bestätigt: IASLC STAS 4061 Fälle, 22,9 %; QLQ-LC29 523 Patient:innen, 12 Länder, 5 Skalen und 15 Einzelitems; NICE 400 m und 15 ml/kg/min; ESMO 60 %, 30 %, 10 ml/kg/min.
- oBDS 3.1.0: Clavien-Dindo nur im Prostata-Modul; beim Tod nur Tod_tumorbedingt und Todesursache_ICD; Therapieempfehlung „KW“ und Abweichung_Patientenwunsch vorhanden; kein Feld für Vitalstatus oder Datum der letzten Information.
- Bezug zum Katalog: Die fünf genannten Bestandselemente gibt es; für die „neu“-Kandidaten fand die Stichwortsuche in Katalog, `kandidaten.json` und Screening-Entwürfen kein Gegenstück.

**Korrigiert:**
- Kandidat `treatmentCompletionStatus` (bisher Nr. 16) entfernt und als Zusatzfundstelle 24 geführt. Grund: Das oBDS-Schema 3.1.0 kennt beim Ende der Systemtherapie schon „reguläres Ende mit Dosisreduktion“; der Rest deckt `systemicTherapyEndReason` (Teile 02/05) ab. Die alte Aussage „Neu ist nur die Dosisreduktion“ und der Hinweis, Ende_Grund gebe es nur bei der Strahlentherapie, waren falsch. Nummern 17–19 werden 16–18.
- `placeOfDeath`: ICHOM nennt doch Orte (Krankenhaus, Pflegeheim, Hospiz, eigene Wohnung). Wertefeld korrigiert, Zitat als zweite Fundstelle ergänzt.
- `lungCancerQualityOfLifeLc29`: Fundstelle des Zitats zu den Zeitpunkten ist der Abschnitt „Degree of health“, nicht „Patient-reported outcomes“.
- `surgicalComplicationGradeClavienDindo`: Abschnitt heißt „Complications“, nicht „Acute complications of treatment“.
- `bodySurfaceArea`: Profil und Extension stehen in der mCODE-Artefaktliste unter „Other“, nicht unter „Structures: Resource Profiles“ bzw. „Extensions“.
- `molecularActionabilityTier` und Quellentabelle: ESCAT v2 jetzt mit Heft und Seiten (Ann Oncol 2026;37(12):1628–1643).
- `specimenAdequacyForBiomarkerTesting`: Das Ergebnis „nicht auswertbar“ steht bei driverAlterationFinding, nicht bei molecularPathologyTesting; Überschneidung mit dem dort eingegangenen liquidBiopsyAtDiagnosis ergänzt.
- Zusatzfundstelle 19: NICE nennt eine „specialist“, nicht ausdrücklich eine Fachärzt:in.

**Ergänzt:**
- `interstitialLungDiseaseStatus`: neue ERS-Leitlinie zu IPF und Lungenkrebs (online 19.11.2026, nur Abstract) als Fundstelle; Abgrenzung zu nonNeoplasticLungFinding (Teil 01) und zum Screening-Entwurf incidentalFinding (ILA).
- `vitalStatus`: Standardziel MII KDS Modul Person, Profil Vitalstatus mit CodeSystem (im Paket Base 2026.0.1 geprüft); Werteliste daran angelehnt.
- `surgicalComplicationGradeClavienDindo` und Offener Punkt 3: Der ICHOM-Flyer 4.1.0 nennt CTCAE 4.0 für alle akuten Komplikationen; ob 4.1.0 für Operationen noch Clavien-Dindo verlangt, ist nicht bestätigt.
- `educationalLevel`: Ob die Set-Version 4.1.0 den Bildungsstand noch führt, ist nicht bestätigt.
- `spreadThroughAirSpaces`: Das DKG-Template Pathologiebericht (Resektionspräparat, Dateistand 15.04.2024) nennt STAS nicht; Aktualität der Vorlage nicht bestätigt.
- `timeFromDiagnosisToTreatment` und Offener Punkt 2: Hinweis auf abgeleitete Werte im Bestand.
- Offene Punkte 11 (ERS-Leitlinie IPF) und 12 (MII-Vitalstatus).

**Nicht bestätigt, aber belassen:**
- Kandidaten-Granularität: `timeFromDiagnosisToTreatment` und `hospitalDaysLastMonthOfLife` sind abgeleitete Größen; `molecularActionabilityTier` ist eher ein Attribut von driverAlterationFinding; `surgicalComplicationGradeClavienDindo` könnte als Graduierung in postoperativeComplication (Teil 02) aufgehen. Die Entscheidung bleibt bei der Maintainer:in.
- Fallmix-Größen der ICHOM-Fassung 4.1.0, die Nutzungsbedingungen von ICHOM, EORTC und NICE im Detail und die Volltexte von ERS/ESTS 2025, ERS 2023 und ERS 2026 wurden nicht gelesen.
