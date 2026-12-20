# Quellen-Extraktion 00: Übersicht – zusammengeführte Kandidaten aus den Teilen 01 bis 08 (2026-12-03, aktualisiert 2026-12-04)

> **Momentaufnahme 2026-12-03 (datiert, unveränderlich), aktualisiert am 2026-12-04.**
>
> **Auftrag der Maintainer:in (2026-12-03):** „Extrahiere aus folgenden Dokumenten die für die Lungenkrebsversorgung relevanten Datenelemente und überführe sie in den Katalog – recherchiere ggf. nach aktuellen Leitlinien und Informationsquellen, die zur Lungenkrebsversorgung hinzugezogen werden: S3-Leitlinie Lungenkrebs; S3-Leitlinie Palliativversorgung; Onkopedia kleinzelliges / nicht-kleinzelliges Lungenkarzinom; Lungenkrebsfrüherkennungsverordnung (und ähnliche Quellen); Krebsregister oder Krebsnetzwerke (Tumordokumentation); ggf. europäische oder internationale Quellen.“ Dieser Schritt findet und dokumentiert nur Kandidaten. Teilauftrag dieses Dokuments: die Kandidatenlisten zusammenführen, gegen Katalog und Screening-Entwürfe abgleichen, Phase, Priorität und Dokumentationspflicht vorschlagen und eine Reihenfolge für die Aufnahme nennen.
>
> **Eingang:** `01-s3-lungenkarzinom-diagnostik.json` (99), `02-s3-lungenkarzinom-therapie-nsclc.json` (53), `03-s3-lungenkarzinom-sclc-supportiv.json` (57), `04-s3-palliativmedizin.json` (54), `05-onkopedia-nsclc-sclc.json` (64), `06-frueherkennung.json` (60), `07-tumordokumentation-register.json` (46), `08-europaeisch-international.json` (18), zusammen 451 Kandidaten. Alle acht Teile vermerken eine Gegenprüfung durch einen zweiten KI-Lauf (Teile 01, 02, 03 und 05 am 2026-12-03, Teile 04, 06, 07 und 08 am 2026-12-04).
>
> **Stand dieser Fassung:** Die erste Fassung (2026-12-03) fasste die Teile 01 bis 06 zusammen, bevor die Teile 04 und 06 gegengeprüft waren und bevor es die Teile 07 (Tumordokumentation, Krebsregister, Zertifizierung) und 08 (europäische und internationale Quellen) gab. Die Aktualisierung vom 2026-12-04 hat die Korrekturen der Gegenprüfungen von 04 und 06 übernommen, die Teile 07 und 08 eingearbeitet und die Prioritäten nach der Dokumentationspflicht neu geprüft. Sie baut auf der ersten Fassung auf; Zusammenführungen, Bezüge, Phasen und Batches der ersten Fassung bleiben, wo nichts dagegen spricht. Was sich geändert hat, steht am Ende unter „Aktualisierung 2026-12-04“. Eine Gegenprüfung der Aktualisierung (2026-12-04) hat drei Prioritäten und zwei Bezüge berichtigt; Kurzfassung und Tabellen zeigen den Stand danach (Abschnitt „Änderungen der Gegenprüfung“ am Ende).
>
> **Quellen und Version:** siehe Tabelle „Quellen und aktuelle Fassungen“. Die vom Katalog zitierten Leitlinien liegen in derselben Fassung vor wie im Katalog; nichts ist nachzuziehen. Neuere Fassungen gibt es nur gegenüber den Screening-Entwürfen (ACR Lung-RADS v2026, BMV-Ä, StrlSchG) und bei Quellen, die der Katalog noch nicht zitiert (z. B. DKG-Vorschau 2027, oBDS-Neufassung, ESCAT v2, ERS/ESTS 2025).
>
> **Vorgehen:** Grundlage ist `kandidaten.json` der ersten Fassung (267 Kandidaten). Alle Felder, die aus den Teilen stammen (Fundstellen, Werte, Standardziele, Hinweise der Teile), wurden aus den gegengeprüften Dateien der Teile neu übernommen; Fundstellen werden je Kandidat in der Reihenfolge von `merged_from` zusammengesetzt. Ein Skript prüft, dass jeder der Kandidaten der acht Teile genau einmal in `merged_from` steht. Der Bezug neuer Kandidaten aus 07 und 08 wurde gegen `catalog/data-dictionary.csv`, die 53 Screening-Entwürfe (Branch `feat/screening-episode-preparation`) und die Kandidaten der Teile 01 bis 06 geprüft; die Teile 07 und 08 haben ihre neuen Kandidaten mit `scripts/check-duplicates.py` gegen den Bestand geprüft (alle EIGENSTÄNDIG). Zitate, Seiten, Grade, Feldnummern und Kennzahlen stammen unverändert aus den Teilen und wurden hier nicht erneut gegen die Quellen gelesen.
>
> **KI-Unterstützung:** Erste Fassung mit Claude Code (Fable 5.2) und KI-Sub-Agenten, Aktualisierung mit Claude Code (Opus 5.5). Keine Person hat die Inhalte bisher geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Status:** Kandidaten, nicht fachlich geprüft, keine Aufnahme ohne Freigabe je Element (AGENTS.md Regel 1). Im Repo wurden nur dieses Dokument und `kandidaten.json` geändert. Zuordnungen zu Phase, Batch und BPMN-Modell sind Vorschläge der KI.

## Kurzfassung

- **Gelesen:** 451 Kandidaten aus acht Dateien (01: 99, 02: 53, 03: 57, 04: 54, 05: 64, 06: 60, 07: 46, 08: 18). **Nach Zusammenführung:** 295. 90 davon fassen 246 Kandidaten zusammen, 205 blieben einzeln. Fundstellen: 954.
- **Bezug zum Katalog:** **158 neu**, 90 ergänzen ein vorhandenes Element (72 ergänzen 48 Bestandselemente, 18 ergänzen 16 Screening-Entwürfe), 47 sind vorhanden (7 Bestand, 40 Entwürfe; nichts zu tun).
- **Anteil der Teile 07 und 08:** 33 neue Einträge (17 aus Teil 07, 16 aus Teil 08), davon 23 neu und 10 Ergänzungen. Weitere 29 Kandidaten aus Teil 07 und 2 aus Teil 08 gingen in andere Kandidaten ein (27 Kandidaten aus Teil 07 tragen denselben Namen wie ein Kandidat der Teile 01 bis 06); vor allem DKG-Kennzahlen, oBDS-Pflichtfelder und Meldeanlässe geben bestehenden Kandidaten eine Dokumentationspflicht. Teil 08 nennt dazu 24 Zusatzfundstellen ohne eigenen Kandidaten (Hinweise in `notes`).
- **Gegenprüfungen der Teile 04 und 06 übernommen:** 5 Früherkennungs-Kandidaten aus Teil 06 fallen weg (3 in Entwürfe eingearbeitet, 2 als Zählwerte je Einrichtung entfernt). 6 Bezüge dieser Liste haben sich geändert (3 aus Teil 04, 2 aus Teil 06, dazu `prophylacticCranialIrradiationStatus` durch Teil 07); die vierte Bezugsänderung von Teil 04 (`lastTumorSpecificTherapyDate`) stand hier schon. Die Gegenprüfung hat `treatmentDecisionDocumentation` wieder zur Ergänzung gemacht (zwei Empfehlungen sind im Element nicht zitiert). Werte, Seiten, Grade und Standardziele wurden aus den korrigierten Teilen übernommen.
- **Priorität:** A 122, B 140, C 33. Unter den neuen: A 54, B 89, C 15. **A gilt jetzt nur bei Dokumentationspflicht:** 122 Kandidaten haben eine Fundstelle mit Pflicht (Feld `duty`; QI, Pathologie-Template, Register- oder Verordnungsfeld, DKG-Kennzahl oder -Anforderung, Empfehlung, die das Dokumentieren, Angeben, Festhalten oder Erfassen verlangt). Genau diese tragen A. Gegenüber der ersten Fassung sind 42 Kandidaten von A auf B gesunken (A beruhte nur auf einer Empfehlung zur Durchführung, zum Erfragen, Erheben oder Prüfen), 7 von B auf A gestiegen (davon 5 durch Teil 07).
- **Die Zahl „neu“ hängt an drei Entscheidungen:** 13 neue Kandidaten gibt es schon für eine andere Phase (Marker G1). 18 Ergänzungen betreffen Sammelelemente wie `tumorBoardDecision` und `cancerTreatmentHistory` (Marker G2). Je nach Entscheidung zu G1 und G2 liegt „neu“ zwischen 145 und 176. Dazu: 2 der 3 neuen Früherkennungs-Kandidaten wurden im Oktober 2026 schon einmal verworfen (Marker V); bleibt es dabei, sind es 156 neue.
- **Neue Phasenwerte (Schema-Änderung):** 51 neue Kandidaten brauchen `diagnostics`, 51 brauchen `treatment`, 3 brauchen `screening` (dazu 18 Ergänzungen an Entwürfen und 40 vorhandene Entwürfe). 53 neue Kandidaten passen in bestehende Phasen.
- **Reihenfolge:** 22 Batches mit höchstens 15 Kandidaten (Batches 21 und 22 neu für die Teile 07 und 08; andere Kandidaten aus 07 und 08 stehen in den fachlich passenden Batches 1 bis 17). Ohne neuen Phasenwert möglich: die Batches 11, 12, 13, 14, 15, 18, 22; dazu die Ergänzungen an Bestandselementen in den übrigen Batches.
- **Sensibel:** 77 Kandidaten (27 neue).

| Abschnitt | Kandidaten | neu | ergänzt | vorhanden | A | B | C | mit Pflicht |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| frueherkennung | 53 | 2 | 13 | 38 | 26 | 19 | 8 | 26 |
| diagnostik-staging | 42 | 28 | 11 | 3 | 11 | 29 | 2 | 11 |
| pathologie-molekular | 26 | 22 | 3 | 1 | 16 | 7 | 3 | 16 |
| tumorboard-therapieentscheidung | 22 | 8 | 14 | 0 | 9 | 12 | 1 | 9 |
| operation | 10 | 8 | 2 | 0 | 3 | 6 | 1 | 3 |
| strahlentherapie | 12 | 7 | 5 | 0 | 5 | 6 | 1 | 5 |
| systemtherapie | 18 | 11 | 5 | 2 | 6 | 9 | 3 | 6 |
| supportiv | 34 | 24 | 9 | 1 | 14 | 19 | 1 | 14 |
| rehabilitation | 3 | 1 | 2 | 0 | 0 | 0 | 3 | 0 |
| nachsorge | 4 | 1 | 2 | 1 | 1 | 2 | 1 | 1 |
| palliativ | 50 | 32 | 18 | 0 | 18 | 27 | 5 | 18 |
| register-uebergreifend | 21 | 14 | 6 | 1 | 13 | 4 | 4 | 13 |
| **Summe** | **295** | **158** | **90** | **47** | **122** | **140** | **33** | **122** |

| Vorgeschlagene Phase | neu | davon A | ergänzt | vorhanden | Phasenwert |
|---|--:|--:|--:|--:|---|
| `diagnostics` | 51 | 19 | 0 | 0 | neu (Schema-Änderung) |
| `treatment` | 51 | 22 | 0 | 0 | neu (Schema-Änderung) |
| `screening` | 3 | 0 | 18 | 40 | neu (Schema-Änderung; für die 53 Entwürfe und die neuen Früherkennungs-Kandidaten) |
| `palliative` | 44 | 12 | 16 | 1 | besteht |
| `surveillance` | 6 | 0 | 10 | 3 | besteht |
| `followup` | 3 | 1 | 15 | 1 | besteht |
| `primarycare` | 0 | 0 | 31 | 2 | besteht |

| Priorität | alle | neu | ergänzt | vorhanden | Grundlage |
|---|--:|--:|--:|--:|---|
| A | 122 | 54 | 49 | 19 | Fundstelle mit Dokumentationspflicht (Feld `duty` = true) |
| B | 140 | 89 | 32 | 19 | nützlich; empfohlen ohne Dokumentationspflicht, auch starke Empfehlungen („soll“) zur Durchführung |
| C | 33 | 15 | 9 | 9 | optional (Kann-Empfehlung, Hintergrund, ausgesetztes Kapitel ohne Pflicht) |

## Lesehilfe

- **Bezug zum Katalog** folgt einer Frage: Deckt die Definition eines Bestandselements oder Entwurfs den Inhalt **und** den Versorgungsschritt ab?
  - **vorhanden:** ja, und die Fundstelle ist dort schon zitiert oder nur Hintergrundtext. Nichts zu tun.
  - **ergänzt:** ja, aber die Quelle bringt eine noch nicht zitierte Empfehlung, einen QI, eine Kennzahl, ein Pflichtfeld, einen Wert, eine Zusatzangabe, ein Mapping oder eine neue Fassung eines zitierten Standards.
  - **neu:** nein. Das gilt auch, wenn es dieselbe Untersuchung nur für eine andere Phase gibt (Marker G1).
  - Internationale Quellen aus Teil 08, die einen Kandidaten nur bestätigen, ändern den Bezug nicht; sie stehen als „Zusatzfundstelle“ im Feld `notes`.
- **Marker** (in der Spalte „Bezug“ und im Feld `notes`):
  - **G1** – gleiche Untersuchung oder Angabe an einem anderen Versorgungsschritt. Beispiel: `stagingPetCt` neben `petCtFollowUp`.
  - **G2** – Detail eines Sammelelements. Das Bestandselement nennt den Inhalt in Definition oder Mapping, trägt ihn aber nicht als eigenen Wert. Beispiel: Datum der Tumorkonferenz in `tumorBoardDecision` (Freitext).
  - **G3** – Sammel-Element, wo der Katalog sonst je Verfahren ein Element führt.
  - **V** – Der Punkt lag der Gegenprüfung der Screening-Entwürfe vom Oktober 2026 schon vor und wurde dort verworfen oder mit einem Entwurf zusammengelegt (laut Teil 06).
  - **(Entwurf)** – der Bezug ist einer der 53 Screening-Entwürfe, nicht der Bestand.
- **Priorität und Pflicht (neu in dieser Fassung):**
  - **A** = mindestens eine Fundstelle zeigt eine Dokumentationspflicht. Als Pflicht zählen: Qualitätsindikator einer S3-Leitlinie (auch als Nenner oder Zähler), Pathologie-Template der S3-Leitlinie Lungenkarzinom (Tab. 46, 47), Pflichtfeld des oBDS (XML-Schema 3.1.0: 1..1, auch bedingt), gesetzlicher Meldeanlass oder Meldeinhalt (Landeskrebsregistergesetz, BKRG, Meldevergütung), Kennzahl oder Ergebnismatrix des DKG-Datenblatts, Anforderung des DKG-Erhebungsbogens mit „muss“ oder „ist zu dokumentieren“, Rechtsnorm der Früherkennung, die die Angabe verlangt (Priorität A in Teil 06), sonstiges Gesetz mit Aufzeichnungs- oder Anzeigepflicht, und eine Empfehlung oder ein Hintergrundtext, der das Dokumentieren, Angeben, Festhalten oder Erfassen der Angabe verlangt.
  - **Keine Pflicht:** starke Empfehlung („soll“) zur Durchführung, zum Erfragen, Prüfen oder Einschätzen ohne Dokumentationsforderung; Empfehlung, eine Anamnese oder Befunde zu „erheben“ (das ist Erfragen bzw. Durchführung; Gegenprüfung 2026-12-04); Kann-Empfehlung; Onkopedia; optionales oBDS-Feld; oBDS-Neufassung (nicht in Kraft); DKG-Anforderung mit „sollte“ oder ohne Dokumentationspflicht; wissenschaftliche Bewertung des BfS (fachliche Anforderung, nicht normativ; für die Früherkennung zählen nur Rechtsnormen); Fundstellen aus ausgesetzten Kapiteln (S3 LK Kap. 6.7 und 15); internationale Quellen (in Deutschland nicht verbindlich, siehe Teil 08).
  - **B** = nützlich, empfohlen ohne Dokumentationspflicht. **C** = optional.
  - Das Feld `duty` (true/false) sagt, ob eine solche Fundstelle vorliegt; `duty_basis` nennt sie in Kurzform. `priority_previous` ist die Priorität der ersten Fassung (`null` bei neuen Einträgen aus 07 und 08). Starke Empfehlungen ohne Dokumentationsforderung führen nicht mehr zu A; das war in der ersten Fassung die „weite Lesart“ (Entscheidung 11).
  - Die Prüfung der Wörter beruht bei den Teilen 04 und 08 auf Wiedergaben in eigenen Worten (keine wörtlichen Zitate). Ob dort „erfassen“ oder nur „erfragen“ steht, ist vor der Aufnahme am Kasten zu prüfen.
- **Abschnitt** ist der Versorgungsabschnitt des Auftrags. **Vorgeschlagene Phase** ist der Wert für das Feld `phase`: bei „neu“ ein Vorschlag, bei „ergänzt“ und „vorhanden“ die Phase des Bezugselements.
- **Quellen** nennt je Quelle bis zu fünf Empfehlungs- und QI-Nummern, bei anderen Quellen bis zu drei Fundstellen. Kürzel: S3 LK = S3-Leitlinie Lungenkarzinom, S3 Pall = Palliativmedizin, S3 PSO = Psychoonkologie, S3 Supp = Supportive Therapie, Onk = Onkopedia, LuKrFrühErkV = Lungenkrebs-Früherkennungs-Verordnung, KFE-RL = Krebsfrüherkennungs-Richtlinie des G-BA, TrG = Tragende Gründe des G-BA, BfS = wissenschaftliche Bewertung des Bundesamts für Strahlenschutz, EBM = Beschluss des Erweiterten Bewertungsausschusses, QS-V = Vereinbarung zur Strahlendiagnostik und -therapie, BMV-Ä = Bundesmantelvertrag Ärzte, ACR = Lung-RADS v2026, KBV = PraxisInfoSpezial, KVBB und KVBW = Berichtsvorlagen der Kassenärztlichen Vereinigungen, BÄK = Vorgaben zur Fortbildung, DRG/DGP/DGT = Supplement des Positionspapiers; oBDS = Feldliste des onkologischen Basisdatensatzes 2021, oBDS-Neufassung = Druck- und Änderungsansicht (nicht in Kraft), DKG-KN = Datenblatt Lungenkrebszentren (Kennzahlen), DKG-EB = Erhebungsbogen Lungenkrebszentren, SächsKRegG = Sächsisches Krebsregistergesetz, BKRG = Bundeskrebsregisterdatengesetz, Meldevergütung = Krebsregister-Meldevergütung-Vereinbarung, Plattform 65c = Rechenregeln der Plattform § 65c, MII = Kerndatensatz Modul Onkologie, nNGM = Datenbank-Plattform des nNGM; ESMO Early / NOA / OA = ESMO Living Guidelines NSCLC, NICE = NG122 und QS17, ICHOM = Lung Cancer Standard Set, ENCR = Empfehlungen des Europäischen Netzwerks der Krebsregister, mCODE = HL7 FHIR IG. Zitate, Seiten, Grade und Evidenzlevel stehen in `kandidaten.json` (Feld `references`).
- **Wiedergaben statt Zitate:** Teil 04 (Palliativmedizin) und Teil 08 bei ESMO, NICE, ERS, IASLC, ESCAT und EORTC enthalten keine wörtlichen Zitate, sondern Wiedergaben in eigenen Worten (Feld `paraphrase`). Teil 06 zitiert wörtlich nur amtliche Texte; aus Dokumenten von KBV, BÄK, KVen, ACR und Fachgesellschaften steht der Inhalt nur sinngemäß da. Teil 07 zitiert DKG-Dokumente nur in kurzen Stellen. Teil 04 trägt je Fundstelle einen Prüfvermerk (Feld `check`).
- **Namen, Datentypen und Wertelisten** sind Vorschläge. Bei zusammengeführten Kandidaten stammen Bezeichnung und Definition vom zuerst genannten Teil; wo das nicht reichte, ist die Definition neu gefasst (in `notes` steht dann „Definition für die Zusammenführung neu gefasst“).
- **Hinweise der Gegenprüfung und der Aktualisierung** beginnen im Feld `notes` mit „Gegenprüfung 00 (2026-12-03):“ bzw. „Gegenprüfung 00 (2026-12-04):“.

## Entscheidungen vor der Aufnahme

| # | Frage | Befund | Optionen | Vorschlag der KI |
|--:|---|---|---|---|
| 1 | Neue Phasenwerte `diagnostics` und `treatment` anlegen? | Das Schema kennt nur `followup`, `surveillance`, `palliative`, `primarycare`. 51 neue Kandidaten gehören zu Diagnostik und Pathologie, 51 zu Therapie, Therapieentscheidung und Registerprozess. Ein neuer Wert ist eine Schema-Änderung: zehn Stellen ändern (`docs/howto-add-element.md` §D), Minor-Version des Schemas, Reviewer:in in CODEOWNERS. Ohne Schema-Änderung möglich sind die Batches 11, 12, 13, 14, 15, 18, 22 und alle Ergänzungen an Bestandselementen. | a) beide Werte · b) nur ein Wert für beides · c) keinen Wert, alles nach `primarycare` (dort liegen heute `tnmStage`, `tumorHistology`, `tumorBoardDecision`) | a), vor Batch 2. Die Batches ohne Schema-Änderung können vorher beginnen. |
| 2 | Was geschieht mit den 53 Screening-Entwürfen? | Teil 06 hat alle 53 Entwürfe gegen Verordnung, Richtlinie und Umsetzungsdokumente gegengeprüft. 40 Kandidaten sind durch einen Entwurf abgedeckt, 18 ergänzen 16 Entwürfe (Batches 16 und 19). Teil 06 hat drei frühere Ergänzungen in die Entwürfe `eligibilityReport`, `screeningResultCategory` und `ctdiVol` eingearbeitet; diese bleiben „vorhanden“ bzw. „ergänzt“ wie zuvor. Ein neuer Phasenwert `screening` ist eine Schema-Änderung. Die Entwürfe liegen ungemergt auf einem Branch (PR #16). | a) Entwürfe erst aufnehmen (Phase `screening`), dann ergänzen · b) Rundherd- und Abklärungs-Entwürfe vor der Aufnahme auf die Diagnostik ausweiten · c) Batches 16, 19 und 20 zurückstellen | b) für die Rundherd-Entwürfe, sonst a). |
| 3 | Phasenwert `rehabilitation`? | Nur ein neuer Kandidat (`rehabilitationGoals`, Priorität C). Kapitel 15 der S3-Leitlinie ist ausgesetzt. Die vorhandenen Reha-Elemente liegen in `followup`. | a) kein neuer Wert · b) Wert anlegen | a) |
| 4 | G1: Je Phase ein eigenes Element oder Bestandselemente öffnen? | 13 neue Kandidaten: `postInductionRestaging`, `sharedDecisionDocumentation`, `stagingPetCt`, `stagingBrainImaging`, `stagingCtThoraxAbdomen`, `baselineLaboratoryPanel`, `pretherapeuticWeightLoss`, `initialClinicalEvaluation`, `tissueSamplingProcedure`, `chestXRayAtDiagnosis`, `driverAlterationFinding`, `molecularPathologyTesting`, `preoperativeLungFunction`. Die Gegenprüfung von Teil 04 hat `informalCaregiverPresence` und `psychiatricHistory` aus G1 genommen (jetzt Ergänzungen von `socialSituation` und `comorbidity`). Teil 07 nennt weitere Angaben, die laut DKG-Kennzahl ab der Diagnose gelten, deren Bezugselement aber in einer späteren Phase liegt (`socialServiceCounselling`, `palliativeNeedsAssessment`, `recurrenceOrSecondPrimary`, `ecogPerformanceStatus`). | a) neues Element je Phase · b) Bestandselement phasenübergreifend öffnen (dann 145 statt 158 neue) | a), weil ID und Definition an der Phase hängen. Fachlich zu bestätigen. |
| 5 | G2: Sammelelemente strukturieren oder aufteilen? | 19 Kandidaten, davon 18 Ergänzungen: `tumorBoardDecision` (8), `cancerTreatmentHistory` (4), `tnmStage` (2), `treatmentDecisionDocumentation` (2; dazu die Ergänzung des Elements selbst, ohne G2), `diagnosticReportDocument` (1), `systemicTherapyRegimen` (1); dazu `chemoradiotherapySequence` (neu · G2). Neu aus Teil 07: `tumorBoardRecommendationDeviation` und `tumorBoardRecommendationDisclosure`. DKG-Kennzahlen und oBDS brauchen mehrere dieser Angaben als Einzelwerte. | a) Sammelelement behalten und Teilangaben als eigene Elemente daneben stellen (dann 176 neue) · b) Sammelelement selbst strukturieren | a) für Tumorboard, Operation, Bestrahlung und TNM, weil QI, Kennzahlen und oBDS Einzelwerte brauchen. |
| 6 | Wie fein sollen Verfahren und Befunde geschnitten sein? | Die Teile schneiden verschieden. Vorgeschlagen: Lungenresektion als ein Element; Bestrahlung in drei Elementen; PD-L1 als zwei Elemente (TPS, IC-Score); Probenentnahme mit Komplikation als ein Element; molekulare Testung mit Material, Methode und Daten als ein Element; ergänzende Staging-Bildgebung als Sammel-Element (G3). Neu zusammengelegt: `centreCaseStatus` in `certifiedCentreCare` (dasselbe oBDS-Feld 2.1), `pathologyReportDate` in `structuredPathologyReport` (Befunddatum des Berichts), `surgicalComplicationGradeClavienDindo` in `postoperativeComplication` (Schweregrad derselben Komplikation), `vitalStatus` aus 07 und 08. Getrennt geblieben: `oligometastaticBurden` neben `oligometastaticDiseaseStatus`, `molecularActionabilityTier` neben `driverAlterationFinding`, `causeOfDeath` neben `treatmentRelatedDeath`, `tumorBoardRecommendationDeviation` neben `tumorBoardGuidelineDeviation`. | je Verfahren: ein Element mit Zusatzangaben · Einzelelemente | wie vorgeschlagen; je Batch bei der Freigabe prüfen. |
| 7 | Wohin mit Angaben, die in allen Abschnitten gelten? | Psychoonkologische Kette, Aufklärung und Einwilligung, Studienteilnahme, Angaben zu Angehörigen, Sterbedatum; neu aus Teil 07: Krebsregistermeldung, Information über die Meldung, Lebensstatus. Vorgeschlagen ist die Phase, in der die Angabe zuerst anfällt oder in der verwandte Elemente liegen (Meldung und Information: `diagnostics`; Lebensstatus: `followup`; Todesursache: `palliative`). | a) wie vorgeschlagen · b) alle nach `primarycare` („sektorenübergreifende Basisdaten“) · c) eigener Wert | a) |
| 8 | Phase für Resektat-Pathologie, Tumorboard und Therapiemerkmale? | Vorgeschlagen: Pathologie an der Biopsie → `diagnostics`, am Resektat → `treatment` (auch STAS aus Teil 08); Tumorboard → `treatment`; funktionelle Operabilität → `diagnostics`. `systemicTherapyRegimen` und `therapyLineNumber` liegen heute in `surveillance`, die neuen Therapiemerkmale kämen nach `treatment`. | a) wie vorgeschlagen · b) Pathologie ganz nach `diagnostics` · c) Therapiemerkmale nach `surveillance` | a); zusammen mit den Fragen 4 und 5 aus `04-bpmn-bezug.md` klären. |
| 9 | Robinson-Untergruppen IIIA1 bis IIIA4 aufnehmen? | QI 6, 7 und 12 der S3-Leitlinie und die DKG-Kennzahl 22 nutzen sie im Nenner. Laut Plattform § 65c können die Krebsregister QI 6 und 7 deshalb nur teilweise berechnen. Die Empfehlungen arbeiten seit Version 5 mit TNM 9 (N2a/N2b); die DKG wechselt mit dem Datenblatt 2027 auf TNM 9. | a) aufnehmen · b) warten, bis die QI umgestellt sind | a), wenn QI und Kennzahlen berechnet werden sollen. |
| 10 | Batches 17 und 18 zurückstellen? | Kapitel 6.7 (funktionelle Operabilität) und 15 (Rehabilitation) sind „ausgesetzt 2026“. Schwellenwerte können sich ändern. `fieldExerciseTest` (Teil 08) stützt sich auf NICE und ERS/ESTS 2025 (nur Abstract gelesen). | a) zurückstellen · b) ohne Schwellenwerte aufnehmen | a) |
| 11 | Welche Lesart von Priorität A gilt? | Diese Fassung wendet die enge Lesart an: A nur mit Dokumentationspflicht (Feld `duty`). Dadurch sind 42 Kandidaten von A auf B gesunken, die sich nur auf eine Empfehlung zur Durchführung, zum Erfragen, Erheben oder Prüfen stützen (40 in der Liste unter „Aktualisierung 2026-12-04“, dazu `occupationalHistory` und `psychiatricHistory` aus der Gegenprüfung). 7 sind gestiegen. Grenzfall „Erheben“: Die Gegenprüfung zählt das Erheben einer Anamnese oder von Befunden nicht als Pflicht (`occupationalHistory`, `psychiatricHistory`, `immunotherapyBaselineAssessment` jetzt B). Ungleich behandelt bleibt „sollte … dokumentieren/erfassen“: bei Leitlinien Pflicht (z. B. `treatmentLimitation`, `psychoOncologyCareDocumentation`), bei der DKG nicht (`malnutritionScreening`). | a) eng (wie hier) · b) weit (starke Empfehlungen ebenfalls A) · c) eng, aber „Erheben“ als Pflicht (dann 3 mehr A) | Entscheidung der Maintainer:in. Bei b) steigen die 42 Kandidaten wieder auf A; die Pflicht steht weiter im Feld `duty`. Die Sollte-Regel für Leitlinie und DKG angleichen. |
| 12 | Neue Früherkennungs-Kandidaten aus Teil 06 aufnehmen (Batch 20)? | Teil 06 hat seine neuen Kandidaten von 7 auf 3 verringert: Quartalsbericht und Jahresbefundzahl sind keine Angaben je Person und entfallen; Bildqualität und Vereinbarung zu Zufallsbefunden ergänzen jetzt `lungRadsCategory` (Entwurf) bzw. `patientGoalsAndPreferences`. Von den 3 neuen wurden 2 im Oktober 2026 verworfen (Marker V); nur `screeningImageDataTransfer` ist bisher nicht entschieden. | a) bei der Entscheidung vom Oktober 2026 bleiben (dann 156 neue) · b) einzeln neu entscheiden | Entscheidung der Maintainer:in. Für `screeningImageDataTransfer` ist sie in jedem Fall nötig. |
| 13 | ACR Lung-RADS v2026 in die Entwürfe übernehmen? | Das ACR hat im November 2026 Lung-RADS v2026 veröffentlicht. Die Entwürfe zitieren v2022. Die S3-Leitlinie (Empf. 5.9) schreibt für Deutschland die modifizierte Lung-RADS 2022 mit Volumenverdopplungszeit vor; laut Supplement des DRG/DGP/DGT-Positionspapiers beruht sie auf Lung-RADS 2022. Betroffen laut Teil 06: `lungRadsCategory`, `recommendedManagement`, `noduleMalignancyProbability`, `incidentalFinding`, `screeningResultCategory`, `noduleSizeMeasurement`, `noduleVolumeDoublingTime`, `pulmonaryNoduleFinding`. | a) bei der deutschen Fassung 2022 bleiben und die Abweichung vermerken · b) auf v2026 umstellen · c) beide Fassungen führen | a), bis die deutsche Fassung nachzieht. Neue Standards nur mit Zustimmung (AGENTS.md Regel 2). |
| 14 | Registerprozess und Zertifizierung im Katalog? (neu) | Teil 07 bringt Prozess- und Zertifizierungsangaben: `cancerRegistryNotification` (Meldeanlass, Meldedatum), `cancerRegistryPatientInformation` (Information und Widerspruch), Zentrums-/Primärfall (jetzt in `certifiedCentreCare`), `dischargeConversation`, `genomicNetworkEnrolment`. Meldeanlässe stehen im Landesrecht; gelesen wurde nur Sachsen. | a) als Datenelemente aufnehmen · b) nur als Mapping auf oBDS bzw. Datenblatt führen · c) eigener Abschnitt | a) für Meldung, Information und Zentrumsfall, weil sie Pflichtangaben sind; Landesrecht anderer Länder vorher prüfen. |
| 15 | Abgeleitete Kennzahlen als Elemente? (neu) | `timeFromDiagnosisToTreatment`, `hospitalDaysLastMonthOfLife`, die 30-Tage-Letalität (in `postoperativeComplication`) und `treatmentRelatedDeath` lassen sich aus anderen Angaben berechnen. Der Katalog führt schon abgeleitete Werte (`bodyMassIndex`, `weightChangePercent`). DKG-Kennzahl 4 (Zeit bis Therapiebeginn) ist ebenfalls abgeleitet. | a) als Elemente führen · b) in eine Auswertungsschicht verschieben | b) für reine Zeitspannen; a) für Angaben mit eigener Bewertung (therapiebedingter Tod). |
| 16 | Internationale Quellen und DKG-Vorschau 2027 als Grundlage? (neu) | Teil 08 vergibt höchstens B, weil keine seiner Quellen in Deutschland verbindlich ist; nach dem Wortlaut der Regel wäre bei 4 Kandidaten A möglich (NICE-Qualitätsstatements, ENCR). `oncologicalBaselineScreening` stützt sich nur auf die Vorschau des Erhebungsbogens 2027 (noch nicht final); bei weiteren Kandidaten kommen Kennzahlen der Vorschau 2027 dazu. | a) wie hier (Vorschau 2027 zählt als Pflicht, internationale Quellen nicht) · b) Vorschau erst nach Veröffentlichung der finalen Fassung zählen | a), mit erneuter Prüfung, sobald die finale Fassung 2027 erscheint. |

### Entscheidungen der Maintainer:in (2026-12-04)

Abgefragt in drei Runden am 2026-12-04. Die Tabellen dieses Dokuments zeigen den Stand vor diesen Entscheidungen; geändert ist nur die Priorität von `malnutritionScreening` (Entscheidung 11).

| # | Entscheidung | Folge |
|--:|---|---|
| 1 | a) Phasenwerte `diagnostics` und `treatment` anlegen | Schema, Vorlage, Katalog-Skript, Erhebungsmappe, Issue-Formular, FSH-Ableitung und CODEOWNERS am 2026-12-04 erweitert (`docs/howto-add-element.md` §D). |
| 2, 12, 13 | Früherkennung nach dieser Bearbeitung erneut vorstellen | Batches 16, 19 und 20 (24 Kandidaten) zurückgestellt, ebenso die Fragen 12 (Batch 20) und 13 (Lung-RADS v2026). Kein Phasenwert `screening` in diesem Schritt. |
| 3, 7, 8 | a) wie vorgeschlagen | Kein Phasenwert `rehabilitation`; Phasen der übergreifenden Angaben, der Pathologie, des Tumorboards und der Therapiemerkmale wie vorgeschlagen. |
| 4 | a) G1: eigenes Element je Phase | Die 13 G1-Kandidaten bleiben neue Elemente; Hinweis auf das Element der anderen Phase in `issues`. |
| 5 | a) G2: Teilangaben als eigene Elemente neben dem Sammelelement | 18 Ergänzungen mit Marker G2 werden neue Elemente mit `isPartOf` auf das Sammelelement (Tumorboard-Angaben, pTNM, Operation, Bestrahlung, Ende der Lokaltherapie und Therapiezeitraum nach `treatment`; cTNM und strukturierter Pathologiebefund nach `diagnostics`; Therapieziel, Therapiebegrenzung und letzte tumorspezifische Therapie nach `palliative`). |
| 9 | a) Robinson-Untergruppen aufnehmen | `stageIIIAN2Subgroup` mit Hinweis auf TNM 9 (N2a/N2b). |
| 10 | a) Batches 17 und 18 zurückstellen | 11 Kandidaten warten auf die überarbeiteten Kapitel 6.7 und 15 der S3-Leitlinie. |
| 11 | Eng, Sollte-Regel angeglichen | A nur mit Dokumentationspflicht; „sollte … dokumentieren/erfassen“ zählt bei Leitlinie und DKG gleich. Dadurch steigt `malnutritionScreening` von B auf A (DKG-EB 1.9.3). Gesamt jetzt A 123, B 139, C 33. Keine weiteren DKG-Fundstellen dieser Art gefunden. |
| 14 | a) Registerprozess als Datenelemente | Meldung, Information und Widerspruch, Zentrumsfall (in `certifiedCentreCare`); Hinweis auf Landesrecht (nur Sachsen gelesen). |
| 15 | Reine Zeitspannen nicht als Element | `timeFromDiagnosisToTreatment` und `hospitalDaysLastMonthOfLife` entfallen (gehören in eine Auswertungsschicht), ebenso die 30-Tage-Letalität als Wert; `treatmentRelatedDeath` wird ein Element. |
| 16 | a) Vorschau 2027 zählt, internationale Quellen nicht | Erneute Prüfung, sobald die finale Fassung 2027 erscheint. |
| – | Codings jetzt recherchieren | Codes für alle Entwürfe am MII TermServ gesucht und geprüft (SNOMED CT 20260701 bzw. Germany Edition 20261115, LOINC 2.83); Ergebnisse in `09-entwuerfe/`. |
| – | Zitate: nur Fundstelle bei Wiedergaben | Für die S3-Leitlinie Palliativmedizin (Teil 04) und ESMO, NICE, ERS, IASLC, ESCAT, EORTC (Teil 08) kein `quote` im Element, nur Kapitel, Empfehlung, Grad und URL. |

**Umfang nach den Entscheidungen:** 213 Kandidaten in den Batches 1–15, 21 und 22 → 161 neue Elemente (143 neue Kandidaten ohne die 3 Zeitspannen `timeFromDiagnosisToTreatment`, `hospitalDaysLastMonthOfLife` und `treatmentFreeInterval`, dazu 18 G2-Teilangaben) und 49 Ergänzungen an 40 Bestandselementen. Zurückgestellt: 35 Kandidaten (Batches 16–20). Die Entwürfe liegen unter `entwuerfe/` (neue Elemente unter `entwuerfe/neu/`, geänderte Kopien von Bestandselementen unter `entwuerfe/ergaenzungen/`); aufgenommen wird nur, was die Maintainer:in je Element freigibt.

**Stand nach der Gesamtprüfung (2026-12-04):** 186 neue Entwürfe (161 + 25 zusätzliche Entwürfe; `histologicGrade` von `diagnostics` nach `treatment` verschoben) und 42 Kopien von Bestandselementen (40 + 2 wegen der neuen id von `advanceCarePlanning`). Entscheidungen: [`10-gesamtpruefung/01-entscheidungen.md`](10-gesamtpruefung/01-entscheidungen.md); Umsetzung und Prüfläufe: [`10-gesamtpruefung/02-umsetzung.md`](10-gesamtpruefung/02-umsetzung.md).

## Vorgeschlagene Phasenwerte und BPMN-Modelle

Modelle nach dem Inventar in `docs/reviews/2026-11-28-nutzbarkeit-umsetzung/04-bpmn-bezug.md` (Pfad-Repo, Tag `v0.6.3-rc.1`). Die Zuordnung ist ein Vorschlag auf Modell-Ebene, nicht auf Ebene einzelner Schritte.

| Phasenwert | Neue Kandidaten | davon A | Aus den Abschnitten | BPMN-Modell |
|---|--:|--:|---|---|
| `diagnostics` (neu) | 51 | 19 | diagnostik-staging 28, pathologie-molekular 12, tumorboard-therapieentscheidung 1, operation 6, register-uebergreifend 4 | `diagnostic` (9 Aufgaben; ein erweitertes Modell mit 38 Aufgaben liegt nur auf dem Branch `refinement/update-diagnostic-staging`). Den hausärztlichen Weg vor der Diagnose beschreibt `initial-entry`. Die Operabilitätsprüfung liegt nur auf dem Branch `refinement/update-treatment-planning`. |
| `treatment` (neu) | 51 | 22 | pathologie-molekular 10, tumorboard-therapieentscheidung 5, operation 2, strahlentherapie 7, systemtherapie 8, supportiv 13, register-uebergreifend 6 | `treatment` (5 Aufgaben, 16 Qualitätsindikatoren), dazu `tumor-board`, `molecular-tumor-board` und `patient-consultation`. Im übergreifenden Modell sind das die Gruppen „Behandlungsplanung“ und „Behandlung“. |
| `screening` (neu) | 3 | 0 | frueherkennung 2, register-uebergreifend 1 | `screening` (28 Aufgaben). Gebraucht für die 53 Entwürfe und die neuen Kandidaten aus Teil 06. |
| `palliative` (besteht) | 44 | 12 | tumorboard-therapieentscheidung 2, supportiv 8, palliativ 32, register-uebergreifend 2 | `palliative-care` (Entwurf) |
| `surveillance` (besteht) | 6 | 0 | systemtherapie 3, supportiv 3 | kein eigenes Modell; am nächsten die Aufgabe „Systemtherapie“ in `treatment` |
| `followup` (besteht) | 3 | 1 | rehabilitation 1, nachsorge 1, register-uebergreifend 1 | `aftercare` |
| `primarycare` (besteht) | 0 | 0 | – | kein Modell gleichen Zuschnitts |
| `rehabilitation` (nicht vorgeschlagen) | 0 | 0 | – (ein Kandidat, vorgeschlagen für `followup`) | kein eigenes Modell; im übergreifenden Modell gibt es die Aufgabe „Rehabilitation (optional)“ |

Das übergreifende Modell (`overarching`) hat keinen eigenen Phasenwert. `surveillance` meint im Katalog die Verlaufskontrolle unter Systemtherapie; ob sie fachlich zum Abschnitt Behandlung gehört, ist laut `04-bpmn-bezug.md` offen.

## Quellen und aktuelle Fassungen

Stand der Prüfung: 2026-12-03 und 2026-12-04. Jeder Teil hat die Fassung seiner Quellen an der Datei oder Seite des Herausgebers geprüft, die Gegenprüfung jedes Teils ein zweites Mal (Teile 04, 06, 07 und 08 am 2026-12-04 mit erneutem Abruf). Diese Übersicht übernimmt die Angaben der Teile; sie hat die Quellen nicht selbst erneut abgerufen. Die Spalte „Fundstellen hier“ zählt die Einträge im Feld `references` von `kandidaten.json`.

| Teil | Quelle | Aktuelle Fassung | Im Katalog zitiert | Abweichung | Fundstellen hier |
|---|---|---|---|---|--:|
| 01–03 | S3-Leitlinie Prävention, Diagnostik, Therapie und Nachsorge des Lungenkarzinoms (AWMF 020-007OL) | Langversion 5.1, Juli 2026. Die Herausgeberseite führt „Version 5“ als aktuell; keine neuere Fassung oder Konsultationsfassung angekündigt. Gültig längstens bis Mai 2031. | 5.1 (Juli 2026) | keine | 370 |
| 04 | S3-Leitlinie Palliativmedizin (AWMF 128-001OL) | Langversion 3.0, Juli 2026. Gegenprüfung 2026-12-04: Die Herausgeberseite führt „Version 3“; die PDF dort hat dieselbe Größe und dasselbe Änderungsdatum (24.07.2026) wie die gelesene. Gültig längstens bis 20.07.2031. QI-Kapitel laut Leitlinie noch in Überarbeitung. | 3.0 (Juli 2026) | keine | 136 |
| 03 | S3-Leitlinie Psychoonkologie (AWMF 032-051OL) | Langversion 2.1, August 2023. Keine neuere Fassung angekündigt. | 2.1 (August 2023) | keine | 13 |
| 03 | S3-Leitlinie Supportive Therapie (AWMF 032-054OL) | Langversion 2.1, Juni 2026 (Monat nicht an der PDF bestätigt). | 2.1 (Juni 2026) | keine in der Versionsnummer | 18 |
| 05 | Onkopedia „Lungenkarzinom, nicht-kleinzellig (NSCLC)“ (DGHO) | Stand April 2025, als aktuell gültig ausgewiesen | Stand April 2025 | keine | 74 |
| 05 | Onkopedia „Lungenkarzinom, kleinzellig (SCLC)“ (DGHO) | Stand August 2026, als aktuell gültig ausgewiesen | Stand August 2026 | keine | 36 |
| 01 | StrlSchG § 85, SGB VII § 202 | geltende Fassung laut gesetze-im-internet.de am 2026-12-03 | nicht zitiert | – | 2 |
| 06 | LuKrFrühErkV (BMUV) | vom 15.05.2024, in Kraft seit 01.07.2024; kein Änderungsvermerk (Gegenprüfung 2026-12-04) | nicht zitiert; Entwürfe: dieselbe | keine | 33 |
| 06 | KFE-RL des G-BA, §§ 37–46 und Anlage I | zuletzt geändert am 18.12.2025, in Kraft seit 12.03.2026. Die Beschlüsse vom 15.10.2026 (noch nicht in Kraft) und 16.10.2025 (Mammographie, Teile ab 01.01.2027) ändern §§ 37–46 und Anlage I nicht. | dieselbe (`screeningProgramEnrolment`) | keine | 33 |
| 06 | Tragende Gründe des G-BA (Beschluss vom 18.06.2025; dazu Versicherteninformation vom 18.12.2025) | unverändert | nicht zitiert; Entwürfe: dieselben | keine | 17 |
| 06 | BfS, wissenschaftliche Bewertung nach § 84 Abs. 3 StrlSchG | BAnz AT 06.12.2021 B4. Berichtsnummer 34/21 oder 35/21 nicht geklärt (DORIS am 2026-12-03 und 2026-12-04 in Wartung). | nicht zitiert | – | 26 |
| 06 | StrlSchG §§ 5, 83–85 | zuletzt geändert am 22.10.2026 (BGBl. 2026 I Nr. 318); geändert ist nur ein Verweis in § 88 Abs. 3 S. 2, die zitierten Stellen sind wortgleich | nicht zitiert; Entwürfe: Abruf 14.10.2026 | nach den Entwürfen geändert, ohne Folgen | 8 |
| 06 | StrlSchV §§ 114, 119, 124, 127 | zuletzt geändert am 23.10.2024 | nicht zitiert | keine | 3 |
| 06 | Vereinbarung zur Strahlendiagnostik und -therapie (§ 135 Abs. 2 SGB V) | in der ab 01.04.2026 geltenden Fassung | nicht zitiert; Entwürfe: dieselbe | keine | 7 |
| 06 | EBM: Beschluss des Erweiterten Bewertungsausschusses, 87. Sitzung | vom 11.03.2026, Wirkung zum 01.04.2026. Beschluss BA 854 (Wirkung 01.10.2026) in der Gegenprüfung gelesen: Auch Praktische Ärzte und Ärzte ohne Gebietsbezeichnung dürfen GOP 01875 und 01876 berechnen. | nicht zitiert; Entwürfe: EBA 87 | BA 854 nach den Entwürfen | 11 |
| 06 | BMV-Ä | Fassung vom 1. November 2026 | nicht zitiert; Entwürfe: Fassung 01.04.2026 | neue Fassung; zitierte Stelle wortgleich | 3 |
| 06 | BGB § 630f | Standangabe: zuletzt geändert am 30.11.2026 (BGBl. 2026 I Nr. 361); Wortlaut von § 630f am 2026-12-03 und 2026-12-04 gleich | nicht zitiert | ob § 630f geändert wurde, nicht geprüft | 1 |
| 06 | KBV PraxisInfoSpezial, BÄK-Vorgaben zur Fortbildung, Berichtsvorlagen KVBB und KVBW | KBV: Oktober 2026; BÄK: 1. Auflage, 12.12.2025; KVBW: Juni 2026; KVBB ohne Standangabe (PDF-Metadaten 12.05.2026) | nicht zitiert; Entwürfe: dieselben | keine | 16 |
| 06 | ACR Lung-RADS | v2026, Release Date November 2026; die ACR-Seite führt v2026 als aktuell, v2022 im Archiv | nicht zitiert; Entwürfe: v2022 | **neue Version** gegenüber den Entwürfen (Entscheidung 13) | 8 |
| 06 | DRG/DGP/DGT-Positionspapier mit Supplement (modifizierte Lung-RADS 2022) | RöFo 2024; 196(2): 134–153; Supplement Tabelle S1: auf Basis Lung-RADS 2022 | nicht zitiert; Entwürfe: dasselbe | keine | 2 |
| 07 | oBDS – einheitlicher onkologischer Basisdatensatz (Feldliste 2021) | Basisdatensatz 2021 (BAnz AT 12.07.2021 B4) mit XML-Schema 3.1.0 vom 14.10.2026 (Annahme durch die Register ab 01.04.2027 geplant). Kein Modul Lunge. | Schema 3.1.0 als Standardziel | keine | 15 |
| 07 | oBDS-Neufassung „oBDS 2026“ (Druck- und Änderungsansicht) | am 02.11.2026 beim BMG eingereicht, noch nicht im Bundesanzeiger; Felder u. a. zu PD-L1, HGVS, Exon, Art des Eingriffs | nicht zitiert | noch nicht in Kraft | 4 |
| 07 | Meldeanlässe: Sächsisches Krebsregistergesetz; Krebsregister-Meldevergütung-Vereinbarung; BKRG | SächsKRegG vom 13.06.2024 (gültig ab 29.06.2024); Meldevergütung vom 09.01.2024 (in Kraft seit 01.02.2024); BKRG zuletzt geändert am 22.03.2024. § 65c SGB V nennt keine Meldeanlässe. | nicht zitiert | – | 8 |
| 07 | DKG Erhebungsbogen und Datenblatt Lungenkrebszentren | Auditjahr 2026: Erhebungsbogen J2 (11.12.2025), Datenblatt J2.1 (01.09.2025), FAQ (27.11.2025). Auditjahr 2027 nur als Vorschau: K1 (17.09.2026), K1.1 (16.09.2026), FAQ (16.10.2026). | nicht zitiert | – (Vorschau 2027 noch nicht final) | 61 |
| 07 | Plattform § 65c, Rechenregeln Lungenkarzinom | Seitenstand 02.06.2025, bezogen auf die S3-Leitlinie 4.0; für die 15 QI der Version 5.1 noch keine Rechenregeln | nicht zitiert | bezieht sich auf eine ältere Leitlinienfassung | 3 |
| 07 | MII-Kerndatensatz Modul Onkologie | Paket 2026.0.3 („latest“); daneben 2027.0.0-ballot.1 | 2026.0.3 | keine | 2 |
| 07 | ZfKD-Lieferschema; „Krebs in Deutschland“; nNGM | oBDS_v3.0.4_RKI vom 26.05.2026; Ausgabe für 2021–2023, erschienen 12/2025 (Ausgabennummer nicht bestätigt); nNGM-Webseite zuletzt geändert 19.10.2026, keine Feldliste veröffentlicht | nicht zitiert | – | 2 |
| 08 | ESMO Living Guidelines NSCLC (Early and Locally Advanced; Non-Oncogene-Addicted; Oncogene-addicted); ESMO CPG SCLC | Early v1.3 (August 2026); NOA v1.2 (Januar 2025, Update der Systemtherapie 2025); OA v1.4 (November 2026); SCLC: Ann Oncol 2021, keine neuere Fassung | nicht zitiert | – | 8 |
| 08 | ESCAT | v2, Ann Oncol 2026;37(12) (online 21.10.2026); die ESMO-Leitlinien verwenden noch die Fassung 2018 | nicht zitiert | neue Version gegenüber den ESMO-Leitlinien | 1 |
| 08 | ICHOM Lung Cancer Set; EORTC QLQ-LC29 | Set-Version 4.1.0 (Februar 2023), Primärpublikation 2016; QLQ-LC29 validiert (Lancet Oncol 2020) | nicht zitiert (Katalog: QLQ-C30-Manual) | ICHOM nennt noch QLQ-LC13 und CTCAE 4.0 | 17 |
| 08 | HL7 FHIR IG mCODE | STU4, Paket 4.0.0 (2025-02-16) | STU4 als Standardziel | keine | 2 |
| 08 | UICC/IASLC TNM-Klassifikation; IASLC-Vorschläge | 9. Auflage (UICC-Seite 16.07.2026); IASLC-Vorschläge J Thorac Oncol 2024;19(5) und (7), nur Abstracts gelesen. Die eine Fundstelle ist der IASLC-Vorschlag zu STAS (2024;19(7)). | TNM 9 im Bestand | keine | 1 |
| 08 | ENCR-Empfehlungen | Standarddatensatz 2023; Treatment 2025; Recurrence 2025; Inzidenzdatum 2022; Diagnosesicherung 2022; Method of Detection 2001 | nicht zitiert | – | 4 |
| 08 | ERS/ESTS und ERS | ERS/ESTS 2025 (Fitness für kurative Therapie, ersetzt 2009); ERS 2023 (Qualität); ERS 2026 zu IPF und Lungenkrebs (online 19.11.2026); zur Früherkennung ERS Technical Standard 2023 und ESR/ERS 2020 (nur Zusatzfundstellen); nur Abstracts gelesen | nicht zitiert | – | 3 |
| 08 | NICE NG122 und QS17 | NG122 zuletzt aktualisiert 08.03.2024, kleinere Änderungen 02/2026 und 11/2026; QS17 08.07.2026, kleinere Änderung 11/2026 | nicht zitiert | – | 6 |
| 08 | Empfehlung des Rates 2022/C 473/01; SOLACE und EC-LuC | Ratsempfehlung vom 09.12.2022; SOLACE abgeschlossen 31.03.2026; EC-LuC noch ohne Empfehlungen | nicht zitiert | – (nur Zusatzfundstellen) | 0 |

Summe der Fundstellen: 954. Standardziele (oBDS 3.1.0, MII 2026.0.3, mCODE STU4, ICD-10-GM 2026, ZfKD-Schema) stehen im Feld `standards`; ihre fachliche Passung ist nicht geprüft. Nicht geprüft in diesem Schritt: alle Codes, die Detailseite des AWMF-Registers, das Landesrecht außer Sachsen, die Volltexte von ERS/ESTS 2025, ERS 2023 und ERS 2026.

## Reihenfolge der Aufnahme

Kriterien: zuerst, was Qualitätsindikatoren und Kennzahlen berechenbar macht und was eine Quelle ausdrücklich zu dokumentieren verlangt; zusammen, was fachlich zusammengehört; am Ende, was an ausgesetzten Kapiteln oder an offenen Entscheidungen hängt. „Vorhanden“ steht in keinem Batch. Die Batches 19 und 20 kamen mit Teil 06 dazu, die Batches 21 und 22 mit den Teilen 07 und 08; die übrigen Kandidaten aus 07 und 08 stehen in den fachlich passenden Batches. Die Nummern der Batches 1 bis 20 bleiben.

| Batch | Thema | Kandidaten | neu | ergänzt | A | B | C | mit Pflicht | Braucht neuen Phasenwert |
|--:|---|--:|--:|--:|--:|--:|--:|--:|---|
| 1 | Tumorboard und Therapieentscheidung | 15 | 7 | 8 | 9 | 6 | 0 | 9 | `treatment` (7) |
| 2 | Staging und Stadium | 15 | 11 | 4 | 7 | 8 | 0 | 7 | `diagnostics` (11) |
| 3 | Diagnosesicherung und Erstdiagnostik | 14 | 13 | 1 | 5 | 7 | 2 | 5 | `diagnostics` (13) |
| 4 | Anamnese und Risikofaktoren | 10 | 5 | 5 | 2 | 5 | 3 | 2 | `diagnostics` (5) |
| 5 | Pathologie an der Biopsie und Biomarker | 15 | 13 | 2 | 8 | 3 | 4 | 8 | `diagnostics` (13) |
| 6 | Operation und Pathologie am Resektat | 15 | 12 | 3 | 11 | 3 | 1 | 11 | `treatment` (12) |
| 7 | Strahlentherapie und Radiochemotherapie | 13 | 7 | 6 | 5 | 7 | 1 | 5 | `treatment` (7) |
| 8 | Systemtherapie | 15 | 11 | 4 | 4 | 9 | 2 | 4 | `treatment` (8) |
| 9 | Supportivtherapie | 15 | 15 | 0 | 6 | 9 | 0 | 6 | `treatment` (12) |
| 10 | Psychoonkologie, Sozialdienst und Angehörige | 13 | 5 | 8 | 7 | 6 | 0 | 7 | `treatment` (1) |
| 11 | Palliativ: Versorgungsplanung und Entscheidungen | 15 | 6 | 9 | 7 | 7 | 1 | 7 | nein |
| 12 | Palliativ: Symptome | 14 | 11 | 3 | 7 | 5 | 2 | 7 | nein |
| 13 | Palliativ: Psyche und Spiritualität | 8 | 3 | 5 | 3 | 5 | 0 | 3 | nein |
| 14 | Sterbephase und Lebensende | 12 | 11 | 1 | 5 | 6 | 1 | 5 | nein |
| 15 | Atemnot und tumorbedingte Komplikationen | 10 | 9 | 1 | 1 | 8 | 1 | 1 | nein |
| 16 | Screening-Entwürfe und Lungenrundherd | 10 | 0 | 10 | 3 | 7 | 0 | 3 | `screening` (10, Entwürfe) |
| 17 | Funktionelle Operabilität (Kap. 6.7 ausgesetzt) | 7 | 7 | 0 | 0 | 7 | 0 | 0 | `diagnostics` (7) |
| 18 | Rehabilitation und Nachsorge | 4 | 2 | 2 | 0 | 0 | 4 | 0 | nein |
| 19 | Früherkennung: Ergänzungen aus Verordnung, Richtlinie und Lung-RADS v2026 (Teil 06) | 11 | 0 | 11 | 5 | 5 | 1 | 5 | `screening` (8, Entwürfe) |
| 20 | Früherkennung: neue Kandidaten aus Teil 06 | 3 | 3 | 0 | 0 | 3 | 0 | 0 | `screening` (3) |
| 21 | Krebsregister, Zertifizierung und Ergebnisqualität (Teile 07 und 08) | 6 | 6 | 0 | 3 | 3 | 0 | 3 | `diagnostics` (2), `treatment` (4) |
| 22 | Follow-up-Status und Verlauf unter Therapie: Ergänzungen ohne neuen Phasenwert (Teile 07 und 08) | 8 | 1 | 7 | 5 | 2 | 1 | 5 | nein |
| | **Summe** | **248** | **158** | **90** | **103** | **121** | **24** | **103** | |

Ohne neuen Phasenwert möglich: Batches 11, 12, 13, 14, 15, 18, 22 (alle Kandidaten in `palliative`, `followup`, `surveillance` oder `primarycare`). In den übrigen Batches können die Kandidaten, deren vorgeschlagene Phase schon besteht, ebenfalls ohne Schema-Änderung aufgenommen werden (meist Ergänzungen an Bestandselementen): Batch 1 (8), Batch 2 (4), Batch 3 (1), Batch 4 (5), Batch 5 (2), Batch 6 (3), Batch 7 (6), Batch 8 (7), Batch 9 (3), Batch 10 (12), Batch 19 (3).

## Kandidaten je Batch

### Batch 1 – Tumorboard und Therapieentscheidung

Zuerst, weil die Tumorkonferenz jede neu diagnostizierte Patient:in betrifft und Leitlinie, DKG-Kennzahlen und oBDS hier ausdrücklich Dokumentation verlangen. Acht Kandidaten ergänzen nur `tumorBoardDecision` bzw. `ecogPerformanceStatusSurveillance`. Neu aus Teil 07: die Abweichung von der Empfehlung der Tumorkonferenz (DKG-EB 1.2.8, oBDS 19.2); Teil 07 hebt `certifiedCentreCare` (mit dem Zentrums-/Primärfall) und `clinicalTrialParticipation` auf A.

Qualitätsindikatoren mit Fundstelle in diesem Batch: S3 LK QI 5, 11. DKG-Kennzahlen: 1a, 2a, 3, 7, 22 (2027).

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 1 | `certifiedCentreCare` | Behandlung in einem zertifizierten Zentrum / interdisziplinären Betreuungskonzept | register-uebergreifend | `treatment` | A | ja | S3 LK: Empf. 8.76 · oBDS: Feld 2.1 · DKG-EB: EB 1.2.1.a · DKG-KN: KN 1a | neu |
| 2 | `clinicalTrialParticipation` | Studienteilnahme | register-uebergreifend | `treatment` | A | ja | Onk NSCLC: Kap. 6.1 · Onk SCLC: Kap. 6.1.1 · S3 LK: Empf. 8.19, 8.119, Kap. 7.3.2 · DKG-KN: KN 7 · DKG-EB: EB 1.7.5.b · oBDS: Feld 24.1 | neu |
| 3 | `treatmentInformedConsent` | Aufklärung und Einwilligung zu einer Behandlungsmaßnahme (Dokument) | register-uebergreifend | `treatment` | A | ja | S3 LK: Kap. 7.1 | neu |
| 4 | `operabilityAssessment` | Operabilität (technisch, funktionell, onkologisch) | tumorboard-therapieentscheidung | `primarycare` | A | ja | S3 LK: Empf. 8.24, 8.26, QI 11, Kap. 6.7 · Onk NSCLC: Kap. 6.1.1, 6.1.4.3 · DKG-KN: KN 22 (2027) | ergänzt `tumorBoardDecision` · G2 |
| 5 | `resectabilityClassification` | Einstufung der Resektabilität durch das initiale Tumorboard | tumorboard-therapieentscheidung | `primarycare` | A | ja | S3 LK: Empf. 8.28, 8.30 · Onk NSCLC: Kap. 6.1, 6.1.4.1.2 | ergänzt `tumorBoardDecision` · G2 |
| 6 | `tumorBoardGuidelineDeviation` | Abweichung der Tumorboard-Entscheidung von der Leitlinie (mit Begründung) | tumorboard-therapieentscheidung | `primarycare` | A | ja | S3 LK: Empf. 17.2, 17.4 | ergänzt `tumorBoardDecision` · G2 |
| 7 | `tumorBoardPresentation` | Vorstellung im Thorax-Onkologischen Tumorboard (Datum, Art) | tumorboard-therapieentscheidung | `primarycare` | A | ja | S3 LK: Empf. 8.18, 8.79, 17.1, QI 5 · Onk NSCLC: Kap. 6.1, 6.1.4.3 · DKG-KN: KN 2a, 3 · DKG-EB: EB 1.2.4 | ergänzt `tumorBoardDecision` · G2 |
| 8 | `tumorBoardRecommendationDeviation` | Abweichung von der Empfehlung der Tumorkonferenz (Grund, geänderte Therapie) | tumorboard-therapieentscheidung | `primarycare` | A | ja | DKG-EB: EB 1.2.8 · oBDS: Feld 19.2 | ergänzt `tumorBoardDecision` · G2 |
| 9 | `tumorBoardTherapyRecommendation` | Therapieempfehlung der Tumorkonferenz (kodiert) | tumorboard-therapieentscheidung | `primarycare` | A | ja | S3 LK: QI 11 | ergänzt `tumorBoardDecision` · G2 |
| 10 | `molecularTumorBoardPresentation` | Vorstellung im molekularen Tumorboard | tumorboard-therapieentscheidung | `treatment` | B | nein | S3 LK: Empf. 8.117, 8.138, 8.141 · Onk NSCLC: Kap. 6.1.6.2.1.3.1, 6.1.6.2.1.3.2 · DKG-EB: EB 1.2.12 | neu |
| 11 | `postInductionRestaging` | Re-Staging nach neoadjuvanter Therapie | tumorboard-therapieentscheidung | `treatment` | B | nein | S3 LK: Empf. 8.24, 8.31 | neu · G1 |
| 12 | `secondOpinionInformation` | Hinweis auf das Recht auf eine Zweitmeinung | tumorboard-therapieentscheidung | `treatment` | B | nein | S3 LK: Kap. 7.3.2 | neu |
| 13 | `sharedDecisionDocumentation` | Partizipative Entscheidungsfindung (Ergebnis, Bedenkzeit) | tumorboard-therapieentscheidung | `treatment` | B | nein | S3 LK: Empf. 7.1, 9.37, Kap. 7.3.1 | neu · G1 |
| 14 | `palliativeCareInTreatmentPlanning` | Palliativversorgung in der Behandlungsplanung berücksichtigt | tumorboard-therapieentscheidung | `primarycare` | B | nein | S3 Pall: Empf. 5.32 | ergänzt `tumorBoardDecision` · G2 |
| 15 | `performanceStatusLimitationCause` | Ursache des eingeschränkten Allgemeinzustands | tumorboard-therapieentscheidung | `surveillance` | B | nein | Onk SCLC: Kap. 6.1.1.4.1.4, 6.1.2.2 | ergänzt `ecogPerformanceStatusSurveillance` |

Zusammengeführt:

- `certifiedCentreCare` ← 03 `certifiedCentreCare`, 07 `centreCaseStatus`
- `clinicalTrialParticipation` ← 05 `clinicalTrialParticipation`, 02 `clinicalTrialParticipation`, 03 `clinicalTrialParticipation`, 07 `clinicalTrialParticipation`
- `operabilityAssessment` ← 02 `operabilityAssessment`, 01 `functionalOperability`, 05 `functionalOperabilityAssessment`, 07 `operabilityAssessment`
- `resectabilityClassification` ← 02 `resectabilityClassification`, 05 `resectabilityAssessment`
- `tumorBoardGuidelineDeviation` ← 02 `tumorBoardGuidelineDeviation`, 01 `guidelineDeviationReason`, 03 `guidelineDeviationJustification`
- `tumorBoardPresentation` ← 02 `tumorBoardPresentation`, 01 `pretherapeuticTumorBoard`, 03 `tumorBoardPresentation`, 05 `pretherapeuticTumorBoardPresentation`, 07 `tumorBoardPresentation`
- `molecularTumorBoardPresentation` ← 02 `molecularTumorBoardPresentation`, 05 `molecularTumorBoardReview`, 07 `molecularTumorBoardPresentation`

### Batch 2 – Staging und Stadium

Stadium und Staging-Untersuchungen stehen im Nenner fast aller Qualitätsindikatoren der Lungenleitlinie und der DKG-Kennzahlen. Die Staging-Bildgebung selbst ist nach der engen Lesart B, außer der PET/CT (QI 9, Kennzahl 10).

Qualitätsindikatoren mit Fundstelle in diesem Batch: S3 LK QI 2, 5, 6, 7, 9, 12. DKG-Kennzahlen: 10, 22, 26.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 16 | `distantMetastasisSite` | Lokalisation der Fernmetastasen | diagnostik-staging | `diagnostics` | A | ja | S3 LK: St. 8.152, Empf. 8.154, Kap. 6.5.1, 6.5.1.1.4, 8.6.14 · Onk NSCLC: Kap. 5.2.1 | neu |
| 17 | `mediastinalLymphNodeImagingFinding` | Bildgebender Befund mediastinaler Lymphknoten | diagnostik-staging | `diagnostics` | A | ja | S3 LK: Empf. 6.17, Kap. 6.3.2.3 | neu |
| 18 | `stageIIIAN2Subgroup` | Untergruppe des Stadiums IIIA(N2) nach Robinson (IIIA1–IIIA4) | diagnostik-staging | `diagnostics` | A | ja | S3 LK: QI 6, 7, 12, Kap. 6.5, 6.5.1.1.2 · Onk NSCLC: Kap. 5.3.1.3 · DKG-KN: KN 22 · Plattform 65c: QI 6, 7 | neu |
| 19 | `stagingPetCt` | Ganzkörper-FDG-PET/CT zum Staging | diagnostik-staging | `diagnostics` | A | ja | S3 LK: Empf. 6.6, 6.8, 8.65, QI 9, Kap. 8.5.4 · Onk NSCLC: Kap. 5.2.1 · Onk SCLC: Kap. 5.2.1 · DKG-KN: KN 10 · Plattform 65c: QI 9 | neu · G1 |
| 20 | `cancerDiagnosis` | Krebsdiagnose mit Datum der Erstdiagnose | register-uebergreifend | `primarycare` | A | ja | S3 LK: QI 5 | ergänzt `cancerDiagnosis` |
| 21 | `clinicalTnmClassification` | Klinische TNM-Klassifikation (cTNM) mit Zusätzen und Auflage | diagnostik-staging | `primarycare` | A | ja | S3 LK: Empf. 6.45, 9.1, Kap. 6.5, 6.5.1 · Onk NSCLC: Kap. 5.3.1, 6.1.4 · Onk SCLC: Kap. 5.3.2 | ergänzt `tnmStage` · G2 |
| 22 | `ecogPerformanceStatus` | ECOG Performance Status (bei Erstdiagnose) | register-uebergreifend | `followup` | A | ja | S3 LK: St. 9.2, QI 2, Kap. 6.2 · oBDS: Feld 12.1 · DKG-KN: KN 26 | ergänzt `ecogPerformanceStatus` |
| 23 | `mediastinalNodalDiseasePattern` | Muster des Lymphknotenbefalls (N1/N2: Anzahl, Größe, bulky, infiltrativ) | diagnostik-staging | `diagnostics` | B | nein | S3 LK: St. 8.27, Empf. 8.30, Kap. 8.5.1 | neu |
| 24 | `mediastinalNodalStagingProcedure` | Pathologische Abklärung der mediastinalen Lymphknoten (invasives Staging) | diagnostik-staging | `diagnostics` | B | nein | S3 LK: Empf. 6.18, 6.19, 9.5 · Onk NSCLC: Kap. 5.3.1.3 · Onk SCLC: Kap. 5.2.1 | neu |
| 25 | `oligometastaticDiseaseStatus` | Oligometastasierung (OMD) – Prüfung und Art | diagnostik-staging | `diagnostics` | B | nein | S3 LK: Empf. 6.6, 8.81, St. 8.153 · Onk NSCLC: Kap. 6.1.6.1 | neu |
| 26 | `sclcDiseaseExtent` | SCLC-Ausbreitung nach VALG (Very Limited / Limited / Extensive Disease) | diagnostik-staging | `diagnostics` | B | nein | S3 LK: Empf. 9.1, Kap. 9.2 · Onk SCLC: Kap. 5.3.2, 6.1.1 · oBDS: Feld 9.2 | neu |
| 27 | `stagingBrainImaging` | MRT des Hirnschädels im Staging | diagnostik-staging | `diagnostics` | B | nein | S3 LK: Empf. 6.5 · Onk NSCLC: Kap. 5.2.1 · Onk SCLC: Kap. 5.2.1 | neu · G1 |
| 28 | `stagingCtThoraxAbdomen` | Staging-CT von Thorax und Abdomen mit Kontrastmittel | diagnostik-staging | `diagnostics` | B | nein | S3 LK: Empf. 6.4, 6.5 · Onk NSCLC: Kap. 5.2.1 · Onk SCLC: Kap. 5.2.1 | neu · G1 |
| 29 | `supplementaryStagingImaging` | Ergänzende oder ersetzende Staging-Bildgebung | diagnostik-staging | `diagnostics` | B | nein | Onk NSCLC: Kap. 5.2.1, 6.1.5 · S3 LK: Empf. 6.6, 6.10 | neu · G3 |
| 30 | `brainMetastasisStatus` | Hirnmetastasen: Anzahl und Symptomatik | diagnostik-staging | `followup` | B | nein | S3 LK: Empf. 9.28, St. 9.30 · Onk NSCLC: Kap. 6.3.4 · Onk SCLC: Kap. 6.1.1.4.1.3 | ergänzt `brainMriFinding` |

Zusammengeführt:

- `distantMetastasisSite` ← 01 `distantMetastasisSite`, 02 `distantMetastasisSiteAndCount`, 05 `distantMetastasisSite`
- `stageIIIAN2Subgroup` ← 02 `stageIIIAN2Subgroup`, 01 `stageIIIAN2Subgroup`, 05 `robinsonN2Subclass`, 07 `stageIIIAN2Subgroup`
- `stagingPetCt` ← 01 `stagingPetCt`, 05 `stagingPetCt`, 02 `radiotherapyPlanningPetCt`, 07 `stagingPetCt`
- `clinicalTnmClassification` ← 01 `clinicalTnmClassification`, 05 `tnmEditionAndSubcategory`, 03 `tnmStage`
- `ecogPerformanceStatus` ← 01 `ecogPerformanceStatus`, 03 `ecogPerformanceStatus`, 07 `ecogPerformanceStatus`
- `mediastinalNodalStagingProcedure` ← 01 `mediastinalNodalStagingProcedure`, 05 `mediastinalNodalStagingProcedure`, 03 `preoperativeMediastinalStaging`
- `oligometastaticDiseaseStatus` ← 02 `oligometastaticDiseaseStatus`, 01 `oligometastaticDiseaseStatus`, 05 `oligometastaticDiseaseStatus`
- `sclcDiseaseExtent` ← 03 `sclcDiseaseExtent`, 05 `sclcVaStage`, 07 `sclcDiseaseExtent`
- `stagingBrainImaging` ← 01 `stagingBrainImaging`, 05 `stagingBrainImaging`
- `stagingCtThoraxAbdomen` ← 01 `stagingCtThoraxAbdomen`, 05 `stagingCtThoraxUpperAbdomen`
- `supplementaryStagingImaging` ← 05 `supplementaryStagingImaging`, 01 `extrathoracicStagingAlternative`, 01 `chestMriLocalExtent`
- `brainMetastasisStatus` ← 03 `brainMetastasisStatus`, 05 `brainMetastasisStatus`

### Batch 3 – Diagnosesicherung und Erstdiagnostik

Diagnosesicherung und Basisbefunde bei Erstdiagnose. Die Probenentnahme überschneidet sich mit dem Screening-Entwurf `invasiveWorkupProcedure`; sie ist hier als neuer Kandidat für die Diagnostik geführt (Entscheidungen 2 und 4). Neu aus Teil 07: Ausmaß der Oligometastasierung (DKG-EB 1.2.5) und Mitteilung der Diagnose; aus Teil 08: pathologische Sicherung einer solitären Metastase. `diagnosisConfirmationMethod` ist durch oBDS-Pflichtfeld 5.7 jetzt A.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 31 | `baselineLaboratoryPanel` | Basislabor bei Erstdiagnostik (einschließlich LDH) | diagnostik-staging | `diagnostics` | A | ja | S3 LK: Empf. 8.34, St. 9.2, Kap. 6.2, 8.5.1, 9.2 · Onk NSCLC: Kap. 5.2.1 · Onk SCLC: Kap. 5.2.1 | neu · G1 |
| 32 | `diagnosisConfirmationMethod` | Art der Diagnosesicherung (histologisch, zytologisch, klinisch mit Begründung) | diagnostik-staging | `diagnostics` | A | ja | S3 LK: Empf. 6.20, 6.45, 8.12 · oBDS: Feld 5.7 · BKRG: § 5 Abs. 1 Nr. 2 Buchst. e | neu |
| 33 | `diagnosticReferenceLevelExceedance` | Begründung bei Überschreitung der diagnostischen Referenzwerte | diagnostik-staging | `diagnostics` | A | ja | S3 LK: Kap. 6.3.1 · StrlSchG: § 85 | neu |
| 34 | `oligometastaticBurden` | Ausmaß der Oligometastasierung (Zahl, Lokalisation, größter Durchmesser) | diagnostik-staging | `diagnostics` | A | ja | DKG-EB: EB 1.2.5 | neu |
| 35 | `pretherapeuticWeightLoss` | Gewichtsverlust vor Therapiebeginn | diagnostik-staging | `diagnostics` | A | ja | S3 LK: Empf. 8.34, Kap. 6.7.6.1 | neu · G1 |
| 36 | `diagnosisCommunication` | Mitteilung der Diagnose (Datum, persönlich) | diagnostik-staging | `diagnostics` | B | nein | DKG-EB: EB 2.1.6 | neu |
| 37 | `initialClinicalEvaluation` | Klinische Erstevaluation (Anamnese und körperliche Untersuchung) | diagnostik-staging | `diagnostics` | B | nein | S3 LK: Empf. 6.1, Kap. 6.2 | neu · G1 |
| 38 | `metastasisPathologicalConfirmation` | Pathologische Sicherung einer solitären Metastase oder des Mediastinalbefalls bei Oligometastasierung | diagnostik-staging | `diagnostics` | B | nein | ESMO NOA: Staging and Risk Assessment [IV, A] · ESMO OA: Staging and Risk Assessment [IV, A] | neu |
| 39 | `paraneoplasticSyndrome` | Paraneoplastisches Syndrom | diagnostik-staging | `diagnostics` | B | nein | S3 LK: Empf. 6.2, Kap. 6.2 · Onk SCLC: Kap. 6.1.1.4.1.2 | neu |
| 40 | `pleuralEffusionWorkup` | Pleurapunktion mit Zytologie (Thorakozentese) | diagnostik-staging | `diagnostics` | B | nein | S3 LK: Empf. 6.25, 6.26 | neu |
| 41 | `tissueSamplingProcedure` | Verfahren der Gewebe- oder Zellgewinnung (auch Bronchoskopie, mit Komplikation) | diagnostik-staging | `diagnostics` | B | nein | S3 LK: Empf. 6.13, 6.14, 6.15, 6.16, 6.23 u. a. · Onk NSCLC: Kap. 5.2.1 · Onk SCLC: Kap. 5.2.1 | neu · G1 |
| 42 | `presentingSymptom` | Symptome bei Erstdiagnose (Initialsymptome) | diagnostik-staging | `primarycare` | B | nein | S3 LK: Kap. 6.1.1 · Onk NSCLC: Kap. 4 | ergänzt `reasonForEncounter` |
| 43 | `chestXRayAtDiagnosis` | Röntgen Thorax in zwei Ebenen (Erstdiagnostik) | diagnostik-staging | `diagnostics` | C | nein | S3 LK: Empf. 6.3 | neu · G1 |
| 44 | `somatostatinReceptorImaging` | Somatostatin-Rezeptor-Diagnostik bei neuroendokrinem Tumor | diagnostik-staging | `diagnostics` | C | nein | S3 LK: Empf. 6.11 | neu |

Zusammengeführt:

- `baselineLaboratoryPanel` ← 01 `baselineLaboratoryPanel`, 05 `diagnosticLaboratoryPanel`, 03 `lactateDehydrogenase`, 02 `serumLdhPretherapeutic`
- `diagnosisConfirmationMethod` ← 01 `diagnosisConfirmationMethod`, 02 `treatmentWithoutHistologicalConfirmation`, 07 `diagnosisConfirmationMethod`
- `pretherapeuticWeightLoss` ← 02 `pretherapeuticWeightLoss`, 01 `weightLossAtDiagnosis`
- `paraneoplasticSyndrome` ← 01 `paraneoplasticSyndrome`, 05 `paraneoplasticSyndrome`
- `tissueSamplingProcedure` ← 01 `tissueSamplingProcedure`, 05 `tissueSamplingProcedure`, 01 `diagnosticBronchoscopy`, 01 `diagnosticProcedureComplication`
- `presentingSymptom` ← 01 `presentingSymptom`, 05 `presentingSymptomAtDiagnosis`

### Batch 4 – Anamnese und Risikofaktoren

Arbeits- und Familienanamnese verlangt die Leitlinie für jede Patient:in (zu erfragen bzw. zu erheben, nach der Gegenprüfung ohne Dokumentationspflicht, daher B); die Verdachtsanzeige einer Berufskrankheit ist gesetzliche Pflicht. Neu aus Teil 08: interstitielle Lungenerkrankung als Entscheidungsgröße und Bildungsabschluss (ICHOM). `psychiatricHistory` ist nach der Gegenprüfung von Teil 04 eine Ergänzung von `comorbidity` und steht weiter in Batch 13.

Als sensibel markiert: `occupationalDiseaseSuspicionReport`, `familyHistoryOfCancer`, `occupationalCarcinogenExposure`, `occupationalHistory`, `tobaccoDependenceSeverity`.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 45 | `occupationalDiseaseSuspicionReport` | Verdachtsanzeige einer Berufskrankheit | register-uebergreifend | `diagnostics` | A | ja | S3 LK: Kap. 4.3 · SGB VII: § 202 | neu |
| 46 | `smokingStatus` | Rauchstatus (ab Diagnose, auch während der Chemo-Strahlentherapie) | register-uebergreifend | `followup` | A | ja | S3 LK: Empf. 4.2, 9.14 | ergänzt `smokingStatus` |
| 47 | `familyHistoryOfCancer` | Familienanamnese maligner Erkrankungen | diagnostik-staging | `diagnostics` | B | nein | S3 LK: Empf. 3.1, Kap. 3.7.17 · Onk NSCLC: Kap. 2.4 | neu |
| 48 | `geriatricAssessment` | Geriatrisches Assessment | tumorboard-therapieentscheidung | `diagnostics` | B | nein | Onk NSCLC: Kap. 5.6.2 · Onk SCLC: Kap. 5.6 · S3 LK: Empf. 8.33, Kap. 6.7.7, 8.5.1 | neu |
| 49 | `occupationalCarcinogenExposure` | Berufliche Exposition gegenüber Lungenkarzinogenen | diagnostik-staging | `diagnostics` | B | nein | S3 LK: Kap. 3.7.16, 6.2 · Onk NSCLC: Kap. 2.4 | neu |
| 50 | `occupationalHistory` | Arbeitsanamnese (chronologisch-tabellarisch) | diagnostik-staging | `diagnostics` | B | nein | S3 LK: Empf. 3.1, 6.1, Kap. 3.7 | neu |
| 51 | `interstitialLungDiseaseStatus` | Interstitielle Lungenerkrankung als Entscheidungsgröße vor kurativer Therapie | tumorboard-therapieentscheidung | `primarycare` | B | nein | ESMO Early: Pre-treatment Risk Assessment [III, B], Radiotherapy [III, B] · ERS IPF: Abstract (PubMed) | ergänzt `comorbidity` |
| 52 | `comorbidityIndexScore` | Komorbiditätsscore (z. B. Charlson) | tumorboard-therapieentscheidung | `primarycare` | C | nein | S3 LK: Empf. 8.1, Kap. 8.1 | ergänzt `comorbidity` |
| 53 | `educationalLevel` | Höchster Bildungsabschluss | register-uebergreifend | `primarycare` | C | nein | ICHOM: Abschnitt Case-mix variables, Tab. 1 | ergänzt `socialSituation` |
| 54 | `tobaccoDependenceSeverity` | Schweregrad der Tabakabhängigkeit (Fagerström-Test) | supportiv | `primarycare` | C | nein | S3 LK: Kap. 4.2.1 | ergänzt `standardizedAssessmentScore` |

Zusammengeführt:

- `smokingStatus` ← 03 `smokingStatus`, 01 `smokingStatus`
- `familyHistoryOfCancer` ← 01 `familyHistoryOfCancer`, 05 `familyHistoryLungCancer`
- `geriatricAssessment` ← 05 `geriatricAssessment`, 02 `geriatricAssessment`, 01 `geriatricAssessment`
- `occupationalCarcinogenExposure` ← 01 `occupationalCarcinogenExposure`, 05 `occupationalCarcinogenExposure`

### Batch 5 – Pathologie an der Biopsie und Biomarker

PD-L1 und die molekulare Ersttestung fehlen im Katalog ganz. Ohne sie sind mehrere Qualitätsindikatoren, DKG-Kennzahlen (24, 25, 31, 32) und Therapieempfehlungen nicht anwendbar. Neu aus Teil 08: Eignung der Probe für die Biomarkertestung und ESCAT-Stufe; aus Teil 07: Teilnahme am nNGM.

Qualitätsindikatoren mit Fundstelle in diesem Batch: S3 LK QI 1, 3, 10, 13. DKG-Kennzahlen: 23 (2027), 24, 24b (2027), 25 (2027), 31, 32. Als sensibel markiert: `driverAlterationFinding`, `molecularPathologyTesting`, `tumorClonalityAnalysis`, `molecularActionabilityTier`.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 55 | `driverAlterationFinding` | Ergebnis der Testung auf therapierelevante molekulare Veränderungen | pathologie-molekular | `diagnostics` | A | ja | S3 LK: Empf. 6.58, 6.61, 8.46, 8.151, QI 1 u. a. · Onk NSCLC: Kap. 5.3.3.1, 5.3.3.2, 6.1.6.2 · DKG-KN: KN 23 (2027) · oBDS-Neufassung: Feld 23.4 | neu · G1 |
| 56 | `histologicGrade` | Histopathologisches Grading | pathologie-molekular | `diagnostics` | A | ja | S3 LK: Empf. 6.55, 6.56 · Onk NSCLC: Kap. 5.3.2 | neu |
| 57 | `molecularPathologyTesting` | Molekularpathologische Untersuchung (Durchführung und Umfang) | pathologie-molekular | `diagnostics` | A | ja | S3 LK: Empf. 6.59, 6.61, 6.63, 6.64, QI 1 u. a. · Onk NSCLC: Kap. 5.3.3.2 · DKG-KN: KN 24, 24b (2027), 25 (2027) · Plattform 65c: QI 1, 10 | neu · G1 |
| 58 | `pathologySpecimen` | Untersuchungsmaterial (Art, Größe, Lokalisation) | pathologie-molekular | `diagnostics` | A | ja | S3 LK: Empf. 6.46, Kap. 19.2 | neu |
| 59 | `pdl1ImmuneCellScore` | PD-L1-Expression: Immune Cell Score (IC-Score) | pathologie-molekular | `diagnostics` | A | ja | S3 LK: Empf. 6.62, Kap. 6.6.10 | neu |
| 60 | `pdl1TumorProportionScore` | PD-L1-Expression: Tumour Proportion Score (TPS) | pathologie-molekular | `diagnostics` | A | ja | S3 LK: Empf. 6.60, 6.62, 8.49, 8.68, QI 13 · Onk NSCLC: Kap. 5.2.1, 6.1.6.2 · DKG-KN: KN 32, 31 · DKG-EB: EB 6.2.10.b · oBDS-Neufassung: Feld 26.1 | neu |
| 61 | `proliferationIndexKi67` | Proliferationsfraktion (Ki67/MiB1) bei neuroendokrinen Lungentumoren | pathologie-molekular | `diagnostics` | A | ja | S3 LK: Empf. 6.51, Kap. 6.6.5 · Onk SCLC: Kap. 2.5 | neu |
| 62 | `structuredPathologyReport` | Pathologiebericht Lungenkarzinom (Biopsie / Resektionspräparat) | pathologie-molekular | `primarycare` | A | ja | S3 LK: Empf. 6.46, Kap. 19.1 · DKG-EB: EB 2.1.5 · oBDS: Feld 6.1 | ergänzt `diagnosticReportDocument` · G2 |
| 63 | `immunohistochemicalMarkerExpression` | Immunhistochemische Marker (TTF-1, CD56, Synaptophysin, Chromogranin) | pathologie-molekular | `diagnostics` | B | nein | Onk SCLC: Kap. 2.5 · Onk NSCLC: Kap. 6.1.6.2, 6.1.6.2.2.1.2.1 | neu |
| 64 | `specimenAdequacyForBiomarkerTesting` | Eignung der Probe für Subtypisierung und Biomarkertestung | pathologie-molekular | `diagnostics` | B | nein | NICE QS17: St. 6 · NICE NG122: 1.2.11 · ESMO NOA: Pathology and Molecular Biology [IV, A] | neu |
| 65 | `tumorClonalityAnalysis` | Klonalitätsanalyse bei multiplen Lungentumoren | pathologie-molekular | `diagnostics` | B | nein | S3 LK: Empf. 6.53 | neu |
| 66 | `genomicNetworkEnrolment` | Teilnahme am nationalen Netzwerk Genomische Medizin Lungenkrebs (nNGM) | register-uebergreifend | `diagnostics` | C | nein | nNGM: NDP | neu |
| 67 | `molecularActionabilityTier` | Klinische Handlungsrelevanz einer molekularen Veränderung (ESCAT-Stufe) | pathologie-molekular | `diagnostics` | C | nein | ESMO Early: Startseite der Living Guideline, Abschnitt „E · ESCAT: Abstract | neu |
| 68 | `tumorCellContent` | Tumorzellanteil der untersuchten Probe | pathologie-molekular | `diagnostics` | C | nein | S3 LK: Empf. 6.63 | neu |
| 69 | `histologicTransformation` | Histologische Transformation unter zielgerichteter Therapie (SCLC-Transformation) | pathologie-molekular | `primarycare` | C | nein | S3 LK: Empf. 8.122 | ergänzt `tumorHistology` |

Zusammengeführt:

- `driverAlterationFinding` ← 01 `driverAlterationFinding`, 02 `therapyRelevantMolecularAlteration`, 05 `oncogenicDriverAlteration`, 07 `driverAlterationFinding`
- `histologicGrade` ← 01 `histologicGrade`, 05 `adenocarcinomaGrowthPatternGrade`
- `molecularPathologyTesting` ← 01 `molecularPathologyTesting`, 01 `liquidBiopsyAtDiagnosis`, 05 `molecularTestSpecimenType`, 05 `molecularTestMethod`, 05 `molecularDiagnosticsTurnaroundTime`, 07 `molecularPathologyTesting`
- `pdl1TumorProportionScore` ← 01 `pdl1TumorProportionScore`, 02 `pdl1Expression`, 05 `pdl1TumorProportionScore`, 07 `pdl1TumorProportionScore`
- `proliferationIndexKi67` ← 01 `proliferationIndexKi67`, 05 `ki67ProliferationIndex`
- `structuredPathologyReport` ← 01 `structuredPathologyReport`, 07 `pathologyReportDate`

### Batch 6 – Operation und Pathologie am Resektat

Operation und die Angaben des Pathologie-Templates für Resektate. Der R-Status ist Eingangsgröße der adjuvanten Therapie. DKG-Kennzahlen 11a bis 17 brauchen Resektion, Zugang, Komplikationen und R-Status; `postoperativeComplication` ist dadurch A und enthält jetzt den Clavien-Dindo-Grad (Teil 08). Neu: STAS (Teil 08) und Art des Eingriffs (oBDS-Neufassung, Teil 07).

Qualitätsindikatoren mit Fundstelle in diesem Batch: S3 LK QI 6, 10. DKG-Kennzahlen: 11a, 13, 14, 15, 16, 17.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 70 | `additionalTumorFoci` | Weitere Tumorherde im Resektat | pathologie-molekular | `treatment` | A | ja | S3 LK: Empf. 6.46, Kap. 19.2 | neu |
| 71 | `examinedAndInvolvedLymphNodes` | Anzahl untersuchter und befallener Lymphknoten | pathologie-molekular | `treatment` | A | ja | S3 LK: Kap. 6.6.3, 19.2 | neu |
| 72 | `lymphNodeDissectionExtent` | Ausmaß der Lymphknotendissektion | operation | `treatment` | A | ja | S3 LK: Empf. 8.16, 8.38, Kap. 8.5.2, 19.2 · Onk NSCLC: Kap. 6.2.1.2 | neu |
| 73 | `pathologicalTumorSize` | Tumorgröße am Präparat | pathologie-molekular | `treatment` | A | ja | S3 LK: Empf. 6.46, Kap. 19.2 | neu |
| 74 | `resectionMarginDistance` | Abstand des Tumors zu den Resektionsrändern | pathologie-molekular | `treatment` | A | ja | S3 LK: Empf. 6.46, 8.14, Kap. 19.1, 19.2 | neu |
| 75 | `residualTumorClassification` | Residualtumor-Klassifikation (R) | pathologie-molekular | `treatment` | A | ja | S3 LK: Empf. 6.45, 6.54, 8.13, 8.41, QI 10 u. a. · Onk NSCLC: Kap. 6.1.2 · Onk SCLC: Kap. 8.1 · DKG-KN: KN 16, 17 | neu |
| 76 | `tumorExtentAndPleuralInvasion` | Tumorausdehnung und Infiltration (Pleura, Thoraxwand, Nachbarstrukturen) | pathologie-molekular | `treatment` | A | ja | S3 LK: Empf. 6.46, Kap. 6.6.2 | neu |
| 77 | `tumorRegressionGrade` | Regressionsgrad nach neoadjuvanter Therapie (Junker, pCR) | pathologie-molekular | `treatment` | A | ja | S3 LK: Empf. 6.57, Kap. 6.6.9, 19.2 · Onk NSCLC: Kap. 6.1 | neu |
| 78 | `lungResectionProcedure` | Lungenresektion (Art, OPS-Kode, Datum, Zugang) | operation | `primarycare` | A | ja | S3 LK: Empf. 8.9, 8.14, 8.15, 8.36, 8.37 u. a. · Onk NSCLC: Kap. 6.2.1.1 · Onk SCLC: Kap. 6.1.1.1 · DKG-KN: KN 11a, 13 | ergänzt `cancerTreatmentHistory` · G2 |
| 79 | `pathologicalTnmClassification` | Pathologische TNM-Klassifikation (pTNM, ypTNM) | pathologie-molekular | `primarycare` | A | ja | S3 LK: Empf. 6.52, Kap. 19.2 | ergänzt `tnmStage` · G2 |
| 80 | `postoperativeComplication` | Postoperative Komplikation (30 Tage) und perioperative Sterblichkeit | operation | `followup` | A | ja | S3 LK: Kap. 8.3.2 · DKG-KN: KN 15, 14 · oBDS: Feld 13.5 · ICHOM: Tab. 2, Abschnitt „Complications“, Abstract | ergänzt `postTherapyComplication` |
| 81 | `lymphovascularPerineuralInvasion` | Lymphgefäß-, Venen- und Perineuralinvasion (L, V, Pn) | pathologie-molekular | `treatment` | B | nein | S3 LK: Kap. 6.5.1 | neu |
| 82 | `nonNeoplasticLungFinding` | Veränderungen des tumorfreien Lungengewebes | pathologie-molekular | `treatment` | B | nein | S3 LK: Empf. 6.46, 6.47 | neu |
| 83 | `spreadThroughAirSpaces` | Tumorausbreitung über die Alveolarräume (STAS) | pathologie-molekular | `treatment` | B | nein | ESMO Early: Clinical and Pathological Staging [III, B] · IASLC: Abstract | neu |
| 84 | `surgeryUrgency` | Art des Eingriffs (elektiv oder Notfall) | operation | `treatment` | C | nein | oBDS-Neufassung: Feld 13.6 · MII: mii-ex-onko-operation-urgency | neu |

Zusammengeführt:

- `lymphNodeDissectionExtent` ← 02 `lymphNodeDissectionExtent`, 05 `lymphNodeDissectionExtent`
- `resectionMarginDistance` ← 01 `resectionMarginDistance`, 02 `resectionMarginDistance`
- `residualTumorClassification` ← 01 `residualTumorClassification`, 02 `residualTumorStatus`, 05 `residualTumorClassification`, 07 `residualTumorClassification`
- `tumorRegressionGrade` ← 02 `pathologicalRegressionGrade`, 01 `tumorRegressionGrade`, 05 `pathologicResponseAfterNeoadjuvantTherapy`
- `lungResectionProcedure` ← 01 `lungResectionProcedure`, 02 `lungResectionDate`, 02 `lungResectionType`, 05 `lungResectionType`, 02 `surgicalApproach`, 07 `lungResectionProcedure`
- `postoperativeComplication` ← 02 `postoperativeComplication`, 07 `postoperativeComplication`, 08 `surgicalComplicationGradeClavienDindo`

### Batch 7 – Strahlentherapie und Radiochemotherapie

Bestrahlungsserie, Dosis, Technik und die Abfolge der Radiochemotherapie; dazu das Ansprechen als Bedingung für Konsolidierung und Schädelbestrahlung. DKG-Kennzahlen 19, 22 und 26 kommen dazu.

Qualitätsindikatoren mit Fundstelle in diesem Batch: S3 LK QI 7, 8, 11, 12, 13, 15. DKG-Kennzahlen: 19, 22, 22 (2027), 26. Als sensibel markiert: `neurocognitiveStatusBeforePci`.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 85 | `chemoradiotherapySequence` | Abfolge von Strahlen- und Chemotherapie (simultan / sequenziell) | strahlentherapie | `treatment` | A | ja | S3 LK: Empf. 8.63, 8.73, 9.15, QI 7, 8 · Onk SCLC: Kap. 6.1.1.2, 6.1.1.2.2 · Onk NSCLC: Kap. 6.1.4.4 · DKG-KN: KN 22, 26, 22 (2027) | neu · G2 |
| 86 | `radiotherapyTechnique` | Bestrahlungstechnik (einschließlich Hippocampus-Schonung) | strahlentherapie | `treatment` | A | ja | S3 LK: Empf. 8.10, 8.72, QI 11, Kap. 8.5.4, 9.5.2.4 · Onk NSCLC: Kap. 6.2.2.1 · Onk SCLC: Kap. 6.1.1.3 · S3 Supp: Empf. 11.141 · DKG-KN: KN 19 · oBDS-Neufassung: Feld 14.7 | neu |
| 87 | `curativeTreatmentModality` | Kurative Therapiemodalität (multimodales Konzept) | tumorboard-therapieentscheidung | `followup` | A | ja | S3 LK: QI 12 | ergänzt `curativeTreatmentModality` |
| 88 | `radiotherapyCourse` | Strahlentherapie-Serie (Zielgebiet, Beginn, Ende, Unterbrechung) | strahlentherapie | `primarycare` | A | ja | S3 LK: Empf. 8.51, 8.65, 8.67, 9.9, 9.13 u. a. | ergänzt `cancerTreatmentHistory` · G2 |
| 89 | `responseAfterChemoradiotherapy` | Ansprechen nach Radiochemotherapie bzw. Primärtherapie | strahlentherapie | `surveillance` | A | ja | S3 LK: Empf. 8.68, 8.69, 9.17, 16.6, QI 13 u. a. · Onk NSCLC: Kap. 6.1, 6.1.4.4 | ergänzt `recistResponse` |
| 90 | `biologicallyEffectiveDose` | Biologisch effektive Dosis (BED10) bei Stereotaxie | strahlentherapie | `treatment` | B | nein | S3 LK: Empf. 8.11, Kap. 8.3.1 | neu |
| 91 | `localAblativeTherapyOfMetastases` | Lokal ablative Therapie von Metastasen | strahlentherapie | `treatment` | B | nein | S3 LK: Empf. 8.78, 8.156, 8.157 · Onk NSCLC: Kap. 6.3.4 · Onk SCLC: Kap. 8.4.2 | neu |
| 92 | `palliativeRadiotherapyIndicationReview` | Prüfung der Indikation zur palliativen Bestrahlung („Orte der Not“) | strahlentherapie | `treatment` | B | nein | S3 LK: Empf. 9.32 | neu |
| 93 | `radiotherapyDoseFractionation` | Strahlentherapie: Dosis und Fraktionierung | strahlentherapie | `treatment` | B | nein | Onk SCLC: Kap. 6.1.1.2, 8.2.2 · Onk NSCLC: Kap. 6.1.5 · S3 LK: Empf. 8.11, 8.62, 8.66, 8.74 | neu |
| 94 | `localTherapyCompletionDate` | Abschlussdatum der lokal-ablativen bzw. multimodalen Therapie | nachsorge | `primarycare` | B | nein | S3 LK: Empf. 16.5, 16.7 | ergänzt `cancerTreatmentHistory` · G2 |
| 95 | `neurocognitiveStatusBeforePci` | Neurologischer und kognitiver Zustand vor der Entscheidung zur PCI | strahlentherapie | `followup` | B | nein | S3 LK: Empf. 9.37 | ergänzt `prophylacticCranialIrradiationStatus` |
| 96 | `radiationToxicity` | Akute Strahlentherapie-Toxizität (Pneumonitis, Ösophagitis) | strahlentherapie | `surveillance` | B | nein | S3 LK: Kap. 8.3.1, 8.5.4 | ergänzt `adverseEventCtcae` |
| 97 | `organAtRiskDose` | Dosisbelastung der Risikoorgane (Lunge, Herz, Ösophagus) | strahlentherapie | `treatment` | C | nein | S3 LK: Empf. 8.11, 8.65 | neu |

Zusammengeführt:

- `chemoradiotherapySequence` ← 03 `chemoradiotherapySequence`, 01 `chemoradiotherapyTiming`, 02 `radiochemotherapySequence`, 05 `chemoradiotherapySequencing`, 07 `chemoradiotherapySequence`
- `radiotherapyTechnique` ← 02 `radiotherapyTechnique`, 05 `radiotherapyTechniqueAndTarget`, 03 `hippocampalSparingWholeBrainRadiotherapy`, 07 `radiotherapyTechnique`
- `radiotherapyCourse` ← 01 `radiotherapyCourse`, 03 `radiotherapyCourse`, 02 `radiotherapyPeriod`, 02 `radiotherapyTargetVolume`
- `responseAfterChemoradiotherapy` ← 01 `responseAfterChemoradiotherapy`, 02 `responseAfterDefinitiveRadiochemotherapy`, 03 `remissionStatusAfterPrimaryTherapy`, 05 `responseAfterChemoradiotherapy`
- `localAblativeTherapyOfMetastases` ← 02 `localAblativeTherapyOfMetastases`, 05 `brainMetastasisLocalTherapy`
- `radiotherapyDoseFractionation` ← 05 `radiotherapyDoseFractionation`, 02 `radiotherapyTotalDose`, 02 `radiotherapyFractionation`

### Batch 8 – Systemtherapie

Beginn, Ende, Stellung und Verlauf der Systemtherapie. Neu durch Teil 07: Therapieabbruch (DKG-EB 1.2.1.b) jetzt A; aus Teil 08: Körperoberfläche (mCODE). `immunotherapyBaselineAssessment` ist nach der Gegenprüfung wieder B (Sollte-Empfehlung, Befunde zu erheben).

Qualitätsindikatoren mit Fundstelle in diesem Batch: S3 LK QI 2, 3, 6, 12, 13, 14, 16. DKG-Kennzahlen: 21, 23, 28, 28 (2027). Als sensibel markiert: `immunotherapyRiskFactors`, `hivCoinfectionMonitoring`.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 98 | `systemicTherapyEndReason` | Grund für das Ende der Systemtherapie | systemtherapie | `treatment` | A | ja | S3 LK: Empf. 8.89 · Onk NSCLC: Kap. 6.1.6.2 · Onk SCLC: Kap. 6.1.1.4.1.6 · DKG-EB: EB 1.2.1.b · oBDS: Feld 16.7 | neu |
| 99 | `systemicTherapySetting` | Stellung der Systemtherapie im Behandlungskonzept und zur Operation | systemtherapie | `treatment` | A | ja | S3 LK: Empf. 8.56, 8.58, QI 6, 12, 13 · Onk NSCLC: Kap. 6.2.3 · DKG-KN: KN 21, 23 | neu |
| 100 | `systemicTherapyPeriod` | Systemtherapie: Beginn und Ende | systemtherapie | `surveillance` | A | ja | S3 LK: Empf. 8.42, 8.111, QI 2, 6 | ergänzt `systemicTherapyRegimen` · G2 |
| 101 | `systemicTherapyRegimen` | Systemtherapie-Regime (alle Stadien, mit Konsolidierung und Erhaltung) | systemtherapie | `surveillance` | A | ja | S3 LK: Empf. 8.43, 8.98, 9.18, 9.19, 9.20 u. a. · DKG-KN: KN 28, 28 (2027) | ergänzt `systemicTherapyRegimen` |
| 102 | `bodySurfaceArea` | Körperoberfläche | systemtherapie | `treatment` | B | nein | mCODE: Body Surface Area, Normalization Basis | neu |
| 103 | `offLabelUse` | Einsatz außerhalb der Zulassung (mit Begründung) | systemtherapie | `treatment` | B | nein | Onk SCLC: Kap. 8.3.1.14 · Onk NSCLC: Kap. 6.1.4.4 · S3 LK: Empf. 8.119, 8.137 · nNGM: NDP | neu |
| 104 | `plannedSystemicTherapyDuration` | Geplante Dauer der Systemtherapie | systemtherapie | `treatment` | B | nein | S3 LK: Empf. 8.46, 8.48, 8.86 | neu |
| 105 | `platinumEligibility` | Eignung für eine platinbasierte Chemotherapie | systemtherapie | `treatment` | B | nein | Onk NSCLC: Kap. 6.1.6.2.2.1.2.3 · Onk SCLC: Kap. 6.1.1.2 | neu |
| 106 | `progressionPattern` | Progressionsmuster (Oligoprogression, systemischer Progress, ZNS) | systemtherapie | `surveillance` | B | nein | S3 LK: Empf. 8.120, 8.129 · Onk NSCLC: Kap. 6.1.6.2.1.1, 6.1.6.2.2.2 · Onk SCLC: Kap. 6.1.2 | neu |
| 107 | `systemicTherapyCycleCount` | Zahl der applizierten Zyklen | systemtherapie | `treatment` | B | nein | S3 LK: Empf. 8.64, 8.85, 8.88, 9.6, 9.12 · Onk NSCLC: Kap. 6.1.6.2.2.1.2.1 · Onk SCLC: Kap. 6.1.1.4.1.7 | neu |
| 108 | `treatmentFreeInterval` | Therapiefreies bzw. platinfreies Intervall (SCLC) | systemtherapie | `surveillance` | B | nein | S3 LK: Empf. 9.25, Kap. 9.6.2 · Onk SCLC: Kap. 6.1.2.2 | neu |
| 109 | `immunotherapyBaselineAssessment` | Basisbefunde vor Therapie mit Immuncheckpoint-Inhibitoren | supportiv | `surveillance` | B | nein | S3 Supp: Empf. 13.1 | ergänzt `laboratoryPanelSurveillance` |
| 110 | `immunotherapyRiskFactors` | Risikofaktoren und Gegenanzeigen für eine Immuntherapie | systemtherapie | `primarycare` | B | nein | S3 LK: Empf. 8.87, 8.88 | ergänzt `riskFactorAndAlert` |
| 111 | `hivCoinfectionMonitoring` | HIV-Infektion: CD4-Zellzahl und Viruslast unter Tumortherapie | systemtherapie | `surveillance` | C | nein | Onk NSCLC: Kap. 6.3.7 | neu |
| 112 | `remissionPressureAssessment` | Remissionsdruck | systemtherapie | `treatment` | C | nein | Onk NSCLC: Kap. 6.1.6.2.2.1.1, 6.1.6.2.2.1.2 | neu |

Zusammengeführt:

- `systemicTherapyEndReason` ← 02 `systemicTherapyEndReason`, 05 `systemicTherapyEndReason`, 07 `systemicTherapyEndReason`
- `systemicTherapySetting` ← 01 `systemicTherapySetting`, 02 `therapySettingRelativeToSurgery`, 05 `systemicTherapySetting`, 07 `systemicTherapySetting`
- `systemicTherapyPeriod` ← 02 `systemicTherapyPeriod`, 01 `systemicTherapyStartDate`
- `systemicTherapyRegimen` ← 02 `systemicTherapyRegimen`, 01 `systemicTherapyRegimen`, 03 `systemicTherapyRegimen`, 03 `consolidationMaintenanceTherapy`, 07 `systemicTherapyRegimen`
- `offLabelUse` ← 05 `offLabelUseJustification`, 02 `offLabelUse`, 07 `offLabelUse`
- `progressionPattern` ← 02 `progressionPattern`, 05 `progressionPattern`
- `systemicTherapyCycleCount` ← 02 `systemicTherapyCycleCount`, 03 `chemotherapyCycleCount`, 05 `chemotherapyCycleCount`
- `treatmentFreeInterval` ← 03 `treatmentFreeInterval`, 05 `platinumFreeInterval`

### Batch 9 – Supportivtherapie

Vorbeugung und Erkennung von Therapiefolgen nach der S3-Leitlinie Supportive Therapie und Onkopedia. Laut Teil 03 ist keiner der Qualitätsindikatoren dieser Leitlinie mit dem onkologischen Basisdatensatz berechenbar. Neu aus Teil 07: onkologisches Basisscreening (nur Vorschau des Erhebungsbogens 2027).

Qualitätsindikatoren mit Fundstelle in diesem Batch: S3 Supp QI 1, 2, 4. Als sensibel markiert: `fertilityPreservationCounselling`.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 113 | `antiemeticProphylaxis` | Antiemetische Prophylaxe | supportiv | `treatment` | A | ja | S3 Supp: Empf. 5.4, QI 1 | neu |
| 114 | `audiometryBeforeCisplatin` | Tonaudiometrie vor cisplatinbasierter Chemotherapie | supportiv | `treatment` | A | ja | S3 Supp: Empf. 9.1, QI 4 | neu |
| 115 | `dentalExamBeforeAntiresorptiveTherapy` | Zahnärztliche Untersuchung vor Bisphosphonat- oder Denosumab-Therapie | supportiv | `treatment` | A | ja | S3 Supp: Empf. 10.12, QI 2 | neu |
| 116 | `emetogenicRiskLevel` | Emetogenes Risiko der Tumortherapie | supportiv | `treatment` | A | ja | S3 Supp: St. 5.2, QI 1 | neu |
| 117 | `extravasationEvent` | Paravasat (Ereignis und Dokumentation) | supportiv | `treatment` | A | ja | S3 Supp: Empf. 12.20 | neu |
| 118 | `oncologicalBaselineScreening` | Onkologisches Basisscreening (vier Kerndimensionen) | supportiv | `treatment` | A | ja | DKG-EB: EB 1.2.13 | neu |
| 119 | `boneProtectiveTherapy` | Osteoprotektive Therapie (Bisphosphonat / Denosumab) | supportiv | `treatment` | B | nein | S3 Supp: Empf. 10.9, 10.37 · Onk NSCLC: Kap. 6.3.3 | neu |
| 120 | `cardiovascularBaselineRisk` | Kardiovaskuläre Basis-Risikobewertung vor kardiotoxischer Tumortherapie | supportiv | `treatment` | B | nein | S3 Supp: Empf. 14.2 | neu |
| 121 | `febrileNeutropeniaRiskClass` | Risiko der febrilen Neutropenie (Risikoklasse) vor jedem Therapiezyklus | supportiv | `treatment` | B | nein | S3 Supp: Empf. 4.3, St. 4.5 · S3 LK: Kap. 12 | neu |
| 122 | `fertilityPreservationCounselling` | Hinweis auf Maßnahmen zum Fertilitätserhalt | supportiv | `treatment` | B | nein | Onk NSCLC: Kap. 6.2.3.1 | neu |
| 123 | `immuneRelatedAdverseEventEducation` | Aufklärung über Zeichen immunvermittelter Nebenwirkungen | supportiv | `treatment` | B | nein | S3 Supp: Empf. 13.2 | neu |
| 124 | `malnutritionScreening` | Screening auf Mangelernährung | supportiv | `surveillance` | A | ja | Onk NSCLC: Kap. 5.6.3 · DKG-EB: EB 1.9.3 | neu |
| 125 | `neurotoxicityAssessment` | Neurologischer Ausgangsbefund und Neurotoxizitäts-Anamnese | supportiv | `treatment` | B | nein | S3 Supp: Empf. 9.15 | neu |
| 126 | `nutritionalCounsellingOffer` | Angebot einer Ernährungsberatung | supportiv | `surveillance` | B | nein | Onk NSCLC: Kap. 5.6.3 | neu |
| 127 | `thromboembolismProphylaxis` | Thromboembolie: Risikohinweis und medikamentöse Prophylaxe | supportiv | `surveillance` | B | nein | Onk NSCLC: Kap. 6.1.6.2.1.3.1, 6.1.6.2.1.9 · S3 LK: Empf. 8.140 | neu |

Zusammengeführt:

- `boneProtectiveTherapy` ← 03 `boneProtectiveTherapy`, 05 `boneModifyingAgentTherapy`
- `malnutritionScreening` ← 05 `malnutritionScreening`, 07 `malnutritionScreening`
- `thromboembolismProphylaxis` ← 05 `thromboembolismProphylaxis`, 02 `thromboembolismRiskCounselling`

### Batch 10 – Psychoonkologie, Sozialdienst und Angehörige

Psychoonkologische Kette (Screening, Unterstützungswunsch, Gespräch, Information), Sozialdienst und Angaben zu Angehörigen. Gilt ab der Diagnose in allen Abschnitten (Entscheidung 7). Das diagnostische Gespräch ergänzt nach der Gegenprüfung `psychoOncologyContact`, wie Betreuungsdokumentation und Beratungsangebot. DKG-Kennzahlen 5 und 6 verlangen Distress-Screening und Sozialdienst-Beratung.

Qualitätsindikatoren mit Fundstelle in diesem Batch: S3 PSO QI 1, 2, 3, 4, 6. DKG-Kennzahlen: 5, 6. Als sensibel markiert: `psychoOncologicalDiagnosticInterview`, `psychoOncologyCareDocumentation`, `psychosocialCounsellingOffer`, `psychosocialDistressScreening`, `bereavementSupportOffer`, `caregiverSupportOffer`, `consentToInvolveRelatives`, `subjectivePsychosocialSupportNeed`, `informalCaregiverPresence`.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 128 | `psychoOncologicalDiagnosticInterview` | Psychoonkologisches diagnostisches Gespräch | supportiv | `primarycare` | A | ja | S3 PSO: Empf. 7.6, QI 4 | ergänzt `psychoOncologyContact` |
| 129 | `psychoOncologyCareDocumentation` | Kernmerkmale der psychoonkologischen Betreuung (Basis- und Verlaufsdokumentation) | supportiv | `primarycare` | A | ja | S3 PSO: Kap. 12.2.4 | ergänzt `psychoOncologyContact` |
| 130 | `psychoOncologySupportInformation` | Information über psychoonkologische Unterstützungsangebote | supportiv | `followup` | A | ja | S3 PSO: Empf. 4.10, QI 1 · S3 LK: Empf. 8.77 | ergänzt `psychoOncologyReferral` |
| 131 | `psychosocialCounsellingOffer` | Angebot einer psychosozialen Beratung | supportiv | `primarycare` | A | ja | S3 PSO: Empf. 8.2, QI 6 | ergänzt `psychoOncologyContact` |
| 132 | `psychosocialDistressScreening` | Screening auf psychosoziale Belastung (Instrument, Datum, Ergebnis) | supportiv | `followup` | A | ja | S3 PSO: Empf. 7.2, 7.3, 7.4, QI 3 · S3 LK: Kap. 11 · DKG-KN: KN 5 · DKG-EB: EB 1.4.2 | ergänzt `distressThermometerScore` |
| 133 | `selfHelpGroupInformation` | Information über Angebote der Krebs-Selbsthilfe | supportiv | `followup` | A | ja | S3 PSO: Empf. 4.7, QI 2 · S3 LK: Empf. 8.77, Kap. 7.3.2 | ergänzt `rehabilitationAndSocialCounselling` |
| 134 | `socialServiceCounselling` | Beratung durch den Sozialdienst (stationär oder ambulant) | supportiv | `followup` | A | ja | DKG-KN: KN 6 · DKG-EB: EB 1.5.2 · oBDS: Feld 25.1 | ergänzt `rehabilitationAndSocialCounselling` |
| 135 | `bereavementSupportOffer` | Trauerbegleitung für Angehörige angeboten | palliativ | `palliative` | B | nein | S3 Pall: Empf. 7.11, 7.12, 7.13 | neu |
| 136 | `caregiverSupportOffer` | Unterstützungsangebot für Angehörige | supportiv | `palliative` | B | nein | S3 Pall: Empf. 7.9, 7.10 · S3 LK: Empf. 7.6 | neu |
| 137 | `consentToInvolveRelatives` | Zustimmung zur Information und Einbeziehung der Angehörigen | palliativ | `palliative` | B | nein | S3 Pall: Empf. 6.14, 7.8 | neu |
| 138 | `hospiceVolunteerSupport` | Ehrenamtliche Hospizbegleitung | palliativ | `palliative` | B | nein | S3 Pall: Empf. 5.31 | neu |
| 139 | `subjectivePsychosocialSupportNeed` | Subjektiver psychosozialer Unterstützungsbedarf | supportiv | `treatment` | B | nein | S3 PSO: Empf. 7.5 | neu |
| 140 | `informalCaregiverPresence` | Angehörige / Bezugspersonen vorhanden | palliativ | `primarycare` | B | nein | S3 Pall: Empf. 7.4, Kap. 7.2 | ergänzt `socialSituation` |

Zusammengeführt:

- `psychosocialDistressScreening` ← 03 `psychosocialDistressScreening`, 07 `psychosocialDistressScreening`
- `selfHelpGroupInformation` ← 03 `selfHelpGroupInformation`, 02 `selfHelpGroupInformation`
- `caregiverSupportOffer` ← 04 `caregiverSupportOffer`, 03 `relativesSupportNeeds`

### Batch 11 – Palliativ: Versorgungsplanung und Entscheidungen

Bestehende Phase `palliative`. Neun Kandidaten verfeinern vorhandene Elemente; mehrere Punkte stehen dort schon als offene Punkte in der YAML-Datei. `treatmentDecisionDocumentation` führt Teil 04 als „vorhanden“; nach der Regel der Lesehilfe ist es eine Ergänzung (Empf. 21.4 und 21.40 sind im Element nicht zitiert) und steht wieder in diesem Batch. Neu aus Teil 07: Einstufung als nicht heilbare Erkrankung (DKG-EB 9.1).

Qualitätsindikatoren mit Fundstelle in diesem Batch: S3 Pall QI 4, 9, 10, 11. DKG-Kennzahlen: 30. Als sensibel markiert: `illnessDisclosureStatus`, `treatmentDecisionDocumentation`, `treatmentLimitation`, `decisionMakingCapacity`, `preferredPlaceOfCareAndDeath`, `advanceCarePlanning`, `emergencyPlanDocument`, `healthCareProxyPerson`, `palliativeCareOfferDate`, `prognosisEstimate`.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 141 | `illnessDisclosureStatus` | Stand der Aufklärung über Erkrankung und Prognose | palliativ | `palliative` | A | ja | S3 Pall: Empf. 6.4, Kap. 6.3 · S3 LK: Empf. 7.3, 7.4 | neu |
| 142 | `incurableDiseaseStatus` | Einstufung als nicht heilbare Krebserkrankung | palliativ | `palliative` | A | ja | DKG-EB: EB 9.1 | neu |
| 143 | `goalOfCare` | Therapieziel (dokumentiert, einschließlich Best Supportive Care) | tumorboard-therapieentscheidung | `palliative` | A | ja | S3 Pall: Empf. 8.4, 8.8, 21.40, QI 9, Kap. 8.3 · Onk SCLC: Kap. 8 · Onk NSCLC: Kap. 6.1.6.2.2.1.2.3 | ergänzt `treatmentDecisionDocumentation` · G2 |
| 144 | `palliativeNeedsAssessment` | Erfassung der Bedürfnisse und Belastungen (mehrdimensional) | palliativ | `palliative` | A | ja | S3 Pall: Empf. 5.1, 5.2, QI 4, 10 · DKG-KN: KN 30 · DKG-EB: EB 9.1 | ergänzt `symptomAssessmentInstrument` |
| 145 | `specialisedPalliativeCareService` | Struktur der spezialisierten Palliativversorgung (in Anspruch genommen) | palliativ | `palliative` | A | ja | S3 Pall: Empf. 5.7, QI 11 | ergänzt `palliativeCareTier` |
| 146 | `treatmentDecisionDocumentation` | Dokumentation der Entscheidungen und Maßnahmen zur Behandlung – Sterbephase | palliativ | `palliative` | A | ja | S3 Pall: Empf. 21.4, 21.40 | ergänzt `treatmentDecisionDocumentation` |
| 147 | `treatmentLimitation` | Therapiebegrenzung / Behandlungsgrenzen | tumorboard-therapieentscheidung | `palliative` | A | ja | S3 Pall: Empf. 6.12, 8.2, 21.29, Kap. 6.5, 21.5 | ergänzt `treatmentDecisionDocumentation` · G2 |
| 148 | `decisionMakingCapacity` | Einwilligungsfähigkeit | tumorboard-therapieentscheidung | `palliative` | B | nein | S3 Pall: St. 8.7, Empf. 8.9 | neu |
| 149 | `ethicsConsultation` | Ethikberatung | tumorboard-therapieentscheidung | `palliative` | B | nein | S3 Pall: Empf. 8.3 | neu |
| 150 | `preferredPlaceOfCareAndDeath` | Gewünschter Betreuungs- und Sterbeort | palliativ | `palliative` | B | nein | S3 Pall: Empf. 6.12, Kap. 21.3 · S3 LK: Empf. 7.8 | neu |
| 151 | `advanceCarePlanning` | Vorausschauende Versorgungsplanung (Advance Care Planning) – Status | palliativ | `palliative` | B | nein | S3 Pall: Empf. 6.11, 6.13, Kap. 6.5 | ergänzt `advanceCarePlanning` |
| 152 | `emergencyPlanDocument` | Notfallplan / Notfallbogen | palliativ | `palliative` | B | nein | S3 Pall: Empf. 16.20, Kap. 6.5, 21.4.1 | ergänzt `advanceDirectiveDocument` |
| 153 | `healthCareProxyPerson` | Vorsorgebevollmächtigte:r / rechtliche Betreuer:in (Person) | palliativ | `palliative` | B | nein | S3 Pall: Empf. 6.12, 6.14, 8.9 | ergänzt `advanceDirectiveDocument` |
| 154 | `palliativeCareOfferDate` | Datum des Angebots der Palliativberatung | palliativ | `surveillance` | B | nein | S3 LK: Empf. 8.2, 8.3 · Onk SCLC: Kap. 8.4 · DKG-EB: EB 9.1 | ergänzt `earlyPalliativeReferral` |
| 155 | `prognosisEstimate` | Prognoseeinschätzung (Surprise Question / Prognose-Score) | palliativ | `palliative` | C | nein | S3 Pall: Kap. 5.2 | neu |

Zusammengeführt:

- `illnessDisclosureStatus` ← 04 `illnessDisclosureStatus`, 03 `disclosureProcessStatus`
- `goalOfCare` ← 04 `goalOfCare`, 05 `bestSupportiveCareDecision`
- `palliativeNeedsAssessment` ← 04 `palliativeNeedsAssessment`, 07 `palliativeNeedsAssessment`
- `preferredPlaceOfCareAndDeath` ← 04 `preferredPlaceOfCareAndDeath`, 03 `preferredPlaceOfCareAndDeath`
- `palliativeCareOfferDate` ← 02 `palliativeCareOfferDate`, 05 `earlyPalliativeCareDiscussion`, 07 `palliativeCareOfferDate`

### Batch 12 – Palliativ: Symptome

Symptome, die im Katalog fehlen (Fatigue, Schlaf, Übelkeit, Obstipation, Mundtrockenheit), und Verfeinerungen der Schmerz-Elemente. Maligne Wunde und Darmobstruktion sind laut Teil 04 für Lungenkrebs selten relevant (Einschätzung der KI).

Qualitätsindikatoren mit Fundstelle in diesem Batch: S3 Pall QI 2, 3, 7, 8. Als sensibel markiert: `malignantWoundAssessment`.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 156 | `dryMouth` | Mundtrockenheit (Xerostomie) | palliativ | `palliative` | A | ja | S3 Pall: Empf. 21.21, QI 7 | neu |
| 157 | `fatigueIntensity` | Fatigue – Screening und Intensität | palliativ | `palliative` | A | ja | S3 Pall: Empf. 11.1, 11.2, Kap. 11.3 | neu |
| 158 | `laxativeProphylaxisWithOpioid` | Laxans-Prophylaxe unter Opioidtherapie | supportiv | `palliative` | A | ja | S3 Pall: Empf. 10.24, 14.2, QI 3 | neu |
| 159 | `malignantWoundAssessment` | Maligne Wunde – Anamnese und Wundassessment | palliativ | `palliative` | A | ja | S3 Pall: Empf. 16.1, QI 8, Kap. 16.2 | neu |
| 160 | `oralCare` | Mundpflege durchgeführt | palliativ | `palliative` | A | ja | S3 Pall: Empf. 21.21, QI 7 | neu |
| 161 | `opioidTherapyStatus` | Opioidtherapie (Wirkstoff, Stufe, Applikationsweg) | palliativ | `palliative` | A | ja | S3 Pall: Empf. 10.3, 10.4, 10.10–10.19, QI 3 | ergänzt `opioidDailyOmme` |
| 162 | `painIntensityNrs` | Tumorschmerz-Intensität (NRS 0–10) – Zeitbezug und Erfassungsart | palliativ | `palliative` | A | ja | S3 Pall: Empf. 10.1, 10.2, QI 2, Kap. 10.2 | ergänzt `painIntensityNrs` |
| 163 | `breakthroughPain` | Schmerzexazerbation (Durchbruchschmerz) | palliativ | `palliative` | B | nein | S3 Pall: Empf. 10.38, 10.40, Kap. 10.11 | neu |
| 164 | `constipationAssessment` | Obstipation – Stuhlverhalten | palliativ | `palliative` | B | nein | S3 Pall: Empf. 14.1, Kap. 14.2 | neu |
| 165 | `malignantBowelObstruction` | Maligne intestinale Obstruktion (MIO) | palliativ | `palliative` | B | nein | S3 Pall: Empf. 15.1, 15.3, Kap. 15.1 | neu |
| 166 | `nauseaVomitingAssessment` | Übelkeit und Erbrechen – Vorliegen und Belastung | palliativ | `palliative` | B | nein | S3 Pall: Empf. 13.1, 13.2, Kap. 13.2 | neu |
| 167 | `sleepDisturbance` | Schlafstörung und Tagesschläfrigkeit | palliativ | `palliative` | B | nein | S3 Pall: Empf. 12.1, 12.2, 12.3, Kap. 12.2 | neu |
| 168 | `painLocalisation` | Schmerzlokalisation und Ausbreitung | palliativ | `palliative` | C | nein | S3 Pall: Kap. 10.2 | neu |
| 169 | `painType` | Schmerztyp – Ursache und Erkennungsinstrument | palliativ | `palliative` | C | nein | S3 Pall: QI 2, Kap. 10.2 | ergänzt `painType` |

### Batch 13 – Palliativ: Psyche und Spiritualität

Besonders schutzbedürftige Angaben: Depression, Suizidalität, Todeswunsch, spirituelle Bedürfnisse. Ein Zugriffskonzept ist vor der Aufnahme nötig.

Als sensibel markiert: `suicidalityAssessment`, `anxietyHadsScore`, `spiritualCareDocumentation`, `depressionDiagnosisSeverity`, `psychiatricConsultation`, `depressionScreeningTwoQuestions`, `psychiatricHistory`, `wishToDie`.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 170 | `suicidalityAssessment` | Suizidalität (Gedanken, Absichten, Pläne) | palliativ | `palliative` | A | ja | S3 Pall: Empf. 20.5, 20.7, 20.13 | neu |
| 171 | `anxietyHadsScore` | Angst-Screening – Instrument und Ergebnis | palliativ | `palliative` | A | ja | S3 Pall: Empf. 17.1, 17.2, 17.4, Kap. 17.2 | ergänzt `anxietyHadsScore` |
| 172 | `spiritualCareDocumentation` | Spirituelle Bedürfnisse und Interventionen (Inhalt) | palliativ | `palliative` | A | ja | S3 Pall: Empf. 19.3, 19.6, 19.8 | ergänzt `spiritualNeedsAssessment` |
| 173 | `depressionDiagnosisSeverity` | Depression – Diagnose mit Schweregrad | palliativ | `palliative` | B | nein | S3 Pall: Empf. 18.1, 18.5, Kap. 18.3.3 | neu |
| 174 | `psychiatricConsultation` | Psychiatrisches / psychotherapeutisches Konsil | palliativ | `palliative` | B | nein | S3 Pall: Empf. 17.8, 20.12 | neu |
| 175 | `depressionScreeningTwoQuestions` | Depressions-Screening (2-Fragen-Test) | palliativ | `palliative` | B | nein | S3 Pall: Empf. 18.2, 18.3, 18.4, Kap. 18.3.1 | ergänzt `phq9DepressionScore` |
| 176 | `psychiatricHistory` | Psychische Vorerkrankungen (Anamnese) | palliativ | `primarycare` | B | nein | S3 Pall: Empf. 17.1 | ergänzt `comorbidity` |
| 177 | `wishToDie` | Todeswunsch – Form, Ausprägung, Verlauf | palliativ | `palliative` | B | nein | S3 Pall: Empf. 20.3, 20.5, 20.6 | ergänzt `wishToDie` |

### Batch 14 – Sterbephase und Lebensende

Das Sterbedatum ist Bezugspunkt mehrerer Qualitätsindikatoren der Palliativleitlinie, der DKG-Kennzahl 14 und der Überlebensanalysen; es ist oBDS-Pflichtfeld der Todesmeldung. Das QI-Kapitel der Palliativleitlinie wird laut Leitlinie noch überarbeitet (Teil 04). Neu: Todesursache (oBDS, BKRG; Teil 07), tatsächlicher Sterbeort und Krankenhaustage am Lebensende (ICHOM; Teil 08).

Qualitätsindikatoren mit Fundstelle in diesem Batch: S3 Pall QI 4, 5, 6, 11. Als sensibel markiert: `palliativeSedation`, `dyingPhaseInformationGiven`.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 178 | `causeOfDeath` | Todesursache und tumorbedingter Tod | register-uebergreifend | `palliative` | A | ja | oBDS: Feld 20.2, 20.3 · BKRG: § 5 Abs. 1 Nr. 5 · DKG-KN: Matrix Ergebnisqualität | neu |
| 179 | `dateOfDeath` | Sterbedatum | register-uebergreifend | `palliative` | A | ja | S3 Pall: QI 4, 6, 11 · oBDS: Feld 20.1 · MII: mii-pr-onko-tod | neu |
| 180 | `palliativeSedation` | Gezielte (palliative) Sedierung | palliativ | `palliative` | A | ja | S3 Pall: Empf. 20.14, 21.34, 21.35, Kap. 21.5.1 | neu |
| 181 | `terminalRestlessness` | Unruhe in der Sterbephase (erfasst) | palliativ | `palliative` | A | ja | S3 Pall: Empf. 21.22–21.24, QI 5 | neu |
| 182 | `lastTumorSpecificTherapyDate` | Letzte tumorspezifische Therapie (Datum, Art) | palliativ | `primarycare` | A | ja | S3 Pall: Empf. 21.28, QI 6 | ergänzt `cancerTreatmentHistory` · G2 |
| 183 | `artificialNutritionHydration` | Künstliche Ernährung und Flüssigkeitszufuhr (Status) | palliativ | `palliative` | B | nein | S3 Pall: Empf. 21.15, 21.36 | neu |
| 184 | `deathRattle` | Rasselatmung | palliativ | `palliative` | B | nein | S3 Pall: Empf. 21.1, 21.15 | neu |
| 185 | `deliriumAssessment` | Delir – Symptome erkannt | palliativ | `palliative` | B | nein | S3 Pall: Empf. 21.11, Kap. 21.4.2 | neu |
| 186 | `dyingPhaseInformationGiven` | Information über den nahenden Tod erfolgt | palliativ | `palliative` | B | nein | S3 Pall: Empf. 21.5 | neu |
| 187 | `icdDeactivation` | ICD-Schockfunktion deaktiviert | palliativ | `palliative` | B | nein | S3 Pall: Empf. 21.33, Kap. 6.5 | neu |
| 188 | `placeOfDeath` | Tatsächlicher Sterbeort | palliativ | `palliative` | B | nein | ICHOM: Tab. 2, Abschnitt „Quality measures at the end of life“ | neu |
| 189 | `hospitalDaysLastMonthOfLife` | Krankenhaus- und Intensivtage in den letzten 30 Lebenstagen | palliativ | `palliative` | C | nein | ICHOM: Tab. 2, Abschnitt Quality measures at the end of life | neu |

Zusammengeführt:

- `dateOfDeath` ← 04 `dateOfDeath`, 07 `dateOfDeath`

### Batch 15 – Atemnot und tumorbedingte Komplikationen

Atemnot und die lungentypischen Komplikationen aus Kapitel 10 der Lungenleitlinie mit den Eingriffen dagegen; neu aus Teil 08 die metastatische Rückenmarkkompression. Vorgeschlagene Phase `palliative`; fachlich zu bestätigen.

Qualitätsindikatoren mit Fundstelle in diesem Batch: S3 Pall QI 1.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 190 | `dyspneaIntensityNrs` | Atemnot-Intensität (NRS 0–10) – Zeitbezug | palliativ | `palliative` | A | ja | S3 Pall: Empf. 9.1, QI 1, Kap. 9.2 | ergänzt `dyspneaIntensityNrs` |
| 191 | `centralAirwayObstruction` | Tracheobronchiale Tumorobstruktion (zentrale Atemwegsstenose) | supportiv | `palliative` | B | nein | S3 LK: Empf. 10.10, 10.18 | neu |
| 192 | `dyspneaProxyAssessment` | Atemnot – Fremdeinschätzung | palliativ | `palliative` | B | nein | S3 Pall: Empf. 21.8, Kap. 9.2 | neu |
| 193 | `dyspneaTreatableCause` | Behandelbare Ursache der Atemnot | palliativ | `palliative` | B | nein | S3 Pall: Empf. 4.4, Kap. 9.2 | neu |
| 194 | `hemoptysis` | Hämoptysen (Schweregrad) | supportiv | `palliative` | B | nein | S3 LK: Empf. 10.4, 10.6, Kap. 10.2 | neu |
| 195 | `interventionalSymptomProcedure` | Interventionelle Maßnahme zur Symptomkontrolle (Art, Datum) | supportiv | `palliative` | B | nein | S3 LK: Empf. 8.78, 10.2, 10.6 · Onk NSCLC: Kap. 6.3.1, 6.3.2 | neu |
| 196 | `malignantPleuralEffusion` | Maligner Pleuraerguss (Nachweis, Rezidiv, Symptomatik, Ausdehnungsfähigkeit der Lunge) | supportiv | `palliative` | B | nein | S3 LK: Empf. 10.1, 10.2 | neu |
| 197 | `metastaticSpinalCordCompression` | Metastatische Rückenmarkkompression | supportiv | `palliative` | B | nein | ESMO NOA: Role of Palliative Radiotherapy (RT) in Stage [II, B] | neu |
| 198 | `superiorVenaCavaSyndrome` | Vena-cava-superior-Syndrom | supportiv | `palliative` | B | nein | S3 LK: Empf. 10.8, Kap. 10.3 | neu |
| 199 | `dyspneaEpisodes` | Atemnotattacken | palliativ | `palliative` | C | nein | S3 Pall: Kap. 9.2 | neu |

Zusammengeführt:

- `interventionalSymptomProcedure` ← 03 `interventionalSymptomProcedure`, 05 `airwayStenosisIntervention`, 05 `malignantPleuralEffusionTherapy`

### Batch 16 – Screening-Entwürfe und Lungenrundherd

Nur Ergänzungen an Screening-Entwürfen aus der S3-Leitlinie (Kapitel 5 und 6.4); die Fundstellen aus Teil 06 sind bei den gleichnamigen Entwürfen angehängt. Hängt an Entscheidung 2 und gehört mit den Batches 19 und 20 zusammen.

Als sensibel markiert: `eligibilityCheckResult`, `medicalSuitabilityProfile`, `pulmonaryNoduleFinding`.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 200 | `eligibilityCheckResult` | Ergebnis der Zulässigkeitsprüfung (Alter, Raucheranamnese, Karenz) | frueherkennung | `screening` | A | ja | S3 LK: St. 5.2 · LuKrFrühErkV: § 3 Nr. 1 · QS-V: § 13e Abs. 1 · TrG: zu § 39 Nr. 1 und § 41 Abs. 1 | ergänzt `eligibilityCheckResult` (Entwurf) |
| 201 | `ldctExamination` | Niedrigdosis-CT zur Früherkennung (mit Datum für Fristen) | frueherkennung | `screening` | A | ja | S3 LK: Empf. 5.13 · KFE-RL: § 44 S. 1 · StrlSchG: § 85 Abs. 1 S. 2 Nr. 2 | ergänzt `ldctExamination` (Entwurf) |
| 202 | `medicalSuitabilityProfile` | Medizinisches Eignungsprofil | frueherkennung | `screening` | A | ja | S3 LK: Empf. 5.4, 5.5 · LuKrFrühErkV: § 2 Abs. 1 S. 1 Nr. 3 Buchst. b · KVBB: Nr. 1 · KVBW: Angaben des Arztes | ergänzt `medicalSuitabilityProfile` (Entwurf) |
| 203 | `noduleFollowUpPlan` | CT-Verlaufskontrolle eines Lungenrundherds (Intervalle, Abschluss) | diagnostik-staging | `screening` | B | nein | S3 LK: Empf. 6.34, 6.39 | ergänzt `recommendedControlInterval` (Entwurf) |
| 204 | `noduleSizeMeasurement` | Rundherdgröße (Durchmesser, Volumen) | diagnostik-staging | `screening` | B | nein | S3 LK: Empf. 6.33 · LuKrFrühErkV: Anlage zu § 4 Abs. 1 S. 1 · BfS: Kap. 3.8.1 · ACR: Note 2 (Nodule Measurement) | ergänzt `noduleSizeMeasurement` (Entwurf) |
| 205 | `noduleVolumeDoublingTime` | Volumenverdopplungszeit (VDT) des Rundherds | diagnostik-staging | `screening` | B | nein | S3 LK: Empf. 6.35, 6.36 · LuKrFrühErkV: Anlage zu § 4 Abs. 1 S. 1 · TrG: zu § 41 | ergänzt `noduleVolumeDoublingTime` (Entwurf) |
| 206 | `noduleWorkupDecision` | Interdisziplinäre Entscheidung zur Abklärung eines Lungenrundherds | diagnostik-staging | `screening` | B | nein | S3 LK: Empf. 6.37, 6.43 | ergänzt `recommendedManagement` (Entwurf) |
| 207 | `packYears` | Packungsjahre (Raucheranamnese in der Diagnostik) | diagnostik-staging | `screening` | B | nein | S3 LK: Kap. 6.2 | ergänzt `packYearsCalculated` (Entwurf) |
| 208 | `priorImagingComparison` | Vergleich mit Voraufnahmen | diagnostik-staging | `screening` | B | nein | S3 LK: Empf. 6.28 | ergänzt `priorScreeningImagesAvailability` (Entwurf) |
| 209 | `pulmonaryNoduleFinding` | Lungenrundherd (Einzelbefund), auch als Zufallsbefund | diagnostik-staging | `screening` | B | nein | S3 LK: Empf. 6.29 · LuKrFrühErkV: Anlage zu § 4 Abs. 1 S. 1 · BfS: Kap. 3.7.1 · ACR: Tabelle und Notes 10–11 | ergänzt `pulmonaryNoduleFinding` (Entwurf) |

Zusammengeführt:

- `eligibilityCheckResult` ← 01 `eligibilityCheckResult`, 06 `eligibilityCheckResult`
- `ldctExamination` ← 01 `ldctExamination`, 06 `ldctExamination`
- `medicalSuitabilityProfile` ← 01 `medicalSuitabilityProfile`, 06 `medicalSuitabilityProfile`
- `noduleSizeMeasurement` ← 01 `noduleSizeMeasurement`, 06 `noduleSizeMeasurement`
- `noduleVolumeDoublingTime` ← 01 `noduleVolumeDoublingTime`, 06 `noduleVolumeDoublingTime`
- `pulmonaryNoduleFinding` ← 01 `pulmonaryNoduleFinding`, 06 `pulmonaryNoduleFinding`

### Batch 17 – Funktionelle Operabilität (Kap. 6.7 ausgesetzt)

Alle Fundstellen stammen aus dem ausgesetzten Kapitel 6.7, aus Onkopedia oder aus internationalen Quellen (Teil 08: Shuttle-Walk-Test). Zurückstellen, bis das Kapitel überarbeitet ist (Entscheidung 10).

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 210 | `bloodGasAnalysisAtRest` | Blutgasanalyse und Sauerstoffsättigung in Ruhe | operation | `diagnostics` | B | nein | S3 LK: Empf. 6.70, Kap. 6.7.3 | neu |
| 211 | `fieldExerciseTest` | Einfacher Belastungstest vor kurativer Therapie (z. B. Shuttle-Walk-Test) | diagnostik-staging | `diagnostics` | B | nein | NICE NG122: 1.4.13 · ERS/ESTS: Abstract (Europe PMC) | neu |
| 212 | `lungPerfusionScintigraphy` | Quantitative Lungenperfusionsszintigrafie | operation | `diagnostics` | B | nein | S3 LK: Empf. 6.70, Kap. 6.3.1 | neu |
| 213 | `maximalOxygenUptake` | Maximale Sauerstoffaufnahme (VO2max, Spiroergometrie) | operation | `diagnostics` | B | nein | S3 LK: Empf. 6.71, Kap. 6.7.4 · Onk NSCLC: Kap. 5.6.1 | neu |
| 214 | `predictedPostoperativeLungFunction` | Prädiktive postoperative Lungenfunktion (ppoFEV1, ppoTLCO) | operation | `diagnostics` | B | nein | S3 LK: Kap. 6.7.2.3, 6.7.2.4 · Onk NSCLC: Kap. 5.6.1 | neu |
| 215 | `preoperativeCardiacAssessment` | Präoperative kardiovaskuläre Abklärung (EKG, Echokardiografie) | operation | `diagnostics` | B | nein | S3 LK: Empf. 6.72 · Onk NSCLC: Kap. 5.6.1 | neu |
| 216 | `preoperativeLungFunction` | Lungenfunktion vor Therapie (FEV1 absolut und % Soll, DLCO/TLCO) | operation | `diagnostics` | B | nein | S3 LK: Empf. 6.69, 8.31, Kap. 6.7.2.1 · Onk NSCLC: Kap. 5.6.1 | neu · G1 |

Zusammengeführt:

- `maximalOxygenUptake` ← 01 `maximalOxygenUptake`, 02 `spiroergometryPeakOxygenUptake`, 05 `cardiopulmonaryExerciseTest`
- `predictedPostoperativeLungFunction` ← 01 `predictedPostoperativeLungFunction`, 05 `predictedPostoperativeLungFunction`
- `preoperativeCardiacAssessment` ← 01 `preoperativeCardiacAssessment`, 05 `perioperativeCardiacRiskCategory`
- `preoperativeLungFunction` ← 02 `preoperativeLungFunction`, 01 `preoperativeFev1Absolute`, 01 `dlcoPercentPredicted`, 05 `preoperativeLungFunctionAssessment`

### Batch 18 – Rehabilitation und Nachsorge

Kapitel 15 (Rehabilitation) ist ausgesetzt; alle Kandidaten haben Priorität C.

Als sensibel markiert: `rehabilitationGoals`, `rehabilitationNeed`.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 217 | `rehabilitationGoals` | Gemeinsam besprochene Rehabilitationsziele | rehabilitation | `followup` | C | nein | S3 LK: Empf. 15.3 | neu |
| 218 | `skeletalMriFollowUp` | MRT bei Verdacht auf Knochenmetastasen in der Nachsorge | nachsorge | `followup` | C | nein | S3 LK: Kap. 16.4 | neu |
| 219 | `rehabilitationNeed` | Rehabilitationsbedarf (Folgestörungen und Kontextfaktoren) | rehabilitation | `followup` | C | nein | S3 LK: Empf. 15.5 | ergänzt `rehabilitationMeasure` |
| 220 | `rehabilitationTreatmentComponents` | Behandlungselemente der pneumologisch-onkologischen Rehabilitation | rehabilitation | `followup` | C | nein | S3 LK: Empf. 15.1, Kap. 15 | ergänzt `rehabilitationMeasure` |

### Batch 19 – Früherkennung: Ergänzungen aus Verordnung, Richtlinie und Lung-RADS v2026 (Teil 06)

Ergänzungen, die mit Teil 06 sichtbar wurden: neue Merkmale an Entwürfen oder Bestandselementen und Entwürfe, für die Teil 06 einen Änderungsbedarf nennt (ACR Lung-RADS v2026, fehlende Merkmale oder Fundstellen). Nach der Gegenprüfung von Teil 06 sind drei frühere Kandidaten in Entwürfen aufgegangen und zwei aus Batch 20 hierher gewechselt. Hängt an den Entscheidungen 2 und 13. `birthDate`, `tobaccoCessationOutcome` und `incidentalFindingsHandlingAgreement` ergänzen Bestandselemente und können unabhängig von den Entwürfen entschieden werden.

Als sensibel markiert: `abnormalResultDiscussion`, `clarificationReferral`, `screeningResultCategory`, `incidentalFinding`, `lungRadsCategory`, `noduleMalignancyProbability`, `tobaccoCessationOutcome`, `incidentalFindingsHandlingAgreement`.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 221 | `abnormalResultDiscussion` | Besprechung eines abklärungsbedürftigen Befunds | frueherkennung | `screening` | A | ja | KFE-RL: § 42 Abs. 3 Nr. 2 · EBM: GOP 01880 · TrG: zu § 42 Abs. 2 und 3 | ergänzt `abnormalResultDiscussion` (Entwurf) |
| 222 | `birthDate` | Geburtsdatum (taggenau, für das Alterskriterium der Früherkennung) | frueherkennung | `primarycare` | A | ja | LuKrFrühErkV: § 2 Abs. 1 S. 1 Nr. 1 · KFE-RL: § 1 Abs. 2 Buchst. c · KVBW: Allgemeine Angaben zum Versicherten | ergänzt `birthYear` · V |
| 223 | `clarificationReferral` | Überweisung zur Abklärung an eine spezialisierte Einrichtung | frueherkennung | `screening` | A | ja | S3 LK: Empf. 5.11 · KFE-RL: § 42 Abs. 3 Nr. 2, § 3 · BMV-Ä: § 13 Abs. 4 S. 5 · TrG: zu § 42 Abs. 2 und 3 | ergänzt `clarificationReferral` (Entwurf) |
| 224 | `recommendedManagement` | Empfehlung für das weitere Vorgehen | frueherkennung | `screening` | A | ja | KFE-RL: § 44 S. 1 · QS-V: § 13f · ACR: Tabelle | ergänzt `recommendedManagement` (Entwurf) |
| 225 | `screeningResultCategory` | Abschließendes Ergebnis der Früherkennungsuntersuchung | frueherkennung | `screening` | A | ja | LuKrFrühErkV: § 1 Abs. 5, § 7 Abs. 2 S. 1 · KFE-RL: § 44 S. 1, § 44 S. 2 · TrG: zu § 42 Abs. 2 und 3, zu § 42 Abs. 1, gemeinsame Beurteilung · EBM: GOP 01881, Teil A Nr. 3 · BfS: Kap. 3.9.1.1 · KBV: Tabelle der Leistungen, GOP 01881 · QS-V: § 13g Abs. 1 Buchst. a | ergänzt `screeningResultCategory` (Entwurf) |
| 226 | `incidentalFinding` | Klinisch relevanter Nebenbefund mit Empfehlung | frueherkennung | `screening` | B | nein | BfS: Kap. 3.7.1, Kap. 3.9.1.1 · ACR: Note 15 (S Modifier) | ergänzt `incidentalFinding` (Entwurf) |
| 227 | `ldctImageQualityAssessment` | Diagnostische Bildqualität der LDCT und Wiederholung wegen Qualitätsmangel | frueherkennung | `screening` | B | nein | LuKrFrühErkV: § 7 Abs. 1 S. 2 Nr. 2 · BfS: Kap. 3.9.1.1 · ACR: Tabelle | ergänzt `lungRadsCategory` (Entwurf) · V |
| 228 | `lungRadsCategory` | Lung-RADS-Kategorie (V-Lung-RADS 2022) | frueherkennung | `screening` | B | nein | S3 LK: Empf. 5.9 · TrG: zu § 42 Abs. 2 und 3 · KFE-RL: § 43 Abs. 2 S. 2 Nr. 4 (Fortbildungsinhalt) · BÄK: Kap. 3 · ACR: Titelzeile | ergänzt `lungRadsCategory` (Entwurf) |
| 229 | `noduleMalignancyProbability` | Malignitätswahrscheinlichkeit des Lungenrundherds | diagnostik-staging | `screening` | B | nein | S3 LK: Empf. 6.29, 6.30 · BfS: Kap. 3.7.2 · ACR: Note 13 (Category 4B) | ergänzt `noduleMalignancyProbability` (Entwurf) |
| 230 | `tobaccoCessationOutcome` | Teilnahme an einer Tabakentwöhnung und ihr Ergebnis | frueherkennung | `followup` | B | nein | BfS: Kap. 3.9.1.1 | ergänzt `tobaccoCessationCounselling` |
| 231 | `incidentalFindingsHandlingAgreement` | Vereinbarung zum Umgang mit Zufallsbefunden | frueherkennung | `primarycare` | C | nein | BfS: Kap. 3.4.1.1 Nr. 4 | ergänzt `patientGoalsAndPreferences` · V |

Zusammengeführt:

- `clarificationReferral` ← 01 `clarificationReferral`, 06 `clarificationReferral`
- `lungRadsCategory` ← 01 `lungRadsCategory`, 06 `lungRadsCategory`
- `noduleMalignancyProbability` ← 01 `noduleMalignancyProbability`, 06 `noduleMalignancyProbability`

### Batch 20 – Früherkennung: neue Kandidaten aus Teil 06

Drei Kandidaten, die kein Entwurf deckt. Zwei davon lagen der Gegenprüfung der Screening-Entwürfe vom Oktober 2026 schon vor und wurden dort verworfen (Marker V); nur `screeningImageDataTransfer` ist bisher nicht entschieden. Hängt an Entscheidung 12.

Als sensibel markiert: `lungCancerDetectionMode`, `lungCancerRiskModelScore`.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 232 | `lungCancerDetectionMode` | Entdeckungsweg des Lungenkarzinoms (Früherkennung, Intervallkarzinom, außerhalb) | register-uebergreifend | `screening` | B | nein | BfS: Kap. 3.9.1.3, Kap. 3.9.1.2 · TrG: zu § 46 Abs. 2 | neu · V |
| 233 | `lungCancerRiskModelScore` | Modellbasiertes Lungenkrebsrisiko (Risikoprofil) | frueherkennung | `screening` | B | nein | BfS: Kap. 3.3.2.3 | neu · V |
| 234 | `screeningImageDataTransfer` | Weitergabe der Bilddaten und Befunde der Früherkennungs-LDCT | frueherkennung | `screening` | B | nein | StrlSchG: § 85 Abs. 3 S. 1 Nr. 3 · EBM: GOP 01880 · BfS: Kap. 3.1 | neu |

### Batch 21 – Krebsregister, Zertifizierung und Ergebnisqualität (Teile 07 und 08)

Prozess- und Ergebnisangaben aus Krebsregister, Zertifizierung und internationalen Datensätzen. Meldung und Information über die Meldung sind Pflichtangaben (Landesrecht, oBDS). Zeit bis Therapiebeginn und therapiebedingter Tod sind abgeleitet bzw. Ergebnisgrößen (Entscheidung 15). Hängt an den Entscheidungen 1, 7 und 14.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 235 | `cancerRegistryNotification` | Meldung an das klinische Krebsregister (Meldeanlass, Meldedatum) | register-uebergreifend | `diagnostics` | A | ja | SächsKRegG: § 2 Abs. 3 Satz 1 Nr. 1–3, § 2 Abs. 3 Satz 1 Nr. 4–7, § 7 Abs. 1 · Meldevergütung: § 2 Abs. 1 Satz 3 Buchst. a · oBDS: Feld 1.2 | neu |
| 236 | `cancerRegistryPatientInformation` | Information der Patient:in über die Krebsregistermeldung und Widerspruch | register-uebergreifend | `diagnostics` | A | ja | oBDS: Feld 1.1 · SächsKRegG: § 9 Abs. 1 Satz 1–2 | neu |
| 237 | `dischargeConversation` | Entlassungsgespräch (Kurzdokumentation) | register-uebergreifend | `treatment` | A | ja | DKG-EB: EB 1.6.4, 2.1.8 | neu |
| 238 | `reasonForNoAnticancerTreatment` | Grund für keine tumorspezifische Therapie | tumorboard-therapieentscheidung | `treatment` | B | nein | ENCR: Tab. 5, Abschnitt „Defining Treatment and Types of Treatments“ | neu |
| 239 | `timeFromDiagnosisToTreatment` | Zeit von der Diagnose bis zum Beginn der ersten Therapie | register-uebergreifend | `treatment` | B | nein | ICHOM: Abschnitt Other outcomes, Tab. 2 · ERS Qualität: Abstract · NICE NG122: 1.2.30 | neu |
| 240 | `treatmentRelatedDeath` | Therapiebedingter Tod (innerhalb von 30 oder 90 Tagen) | register-uebergreifend | `treatment` | B | nein | ICHOM: Tab. 2 | neu |

### Batch 22 – Follow-up-Status und Verlauf unter Therapie: Ergänzungen ohne neuen Phasenwert (Teile 07 und 08)

Ergänzungen an Bestandselementen in `followup`, `surveillance` und `primarycare`, dazu der Lebensstatus mit Datum der letzten Information (neu, `followup`). DKG-Kennzahlen 1b, 27 und 29, die Dokumentationspflicht des Ansprechens (DKG-EB 6.2.10.a) und die Meldevergütung geben diesen Elementen eine Pflicht-Fundstelle. Ohne Schema-Änderung möglich.

Qualitätsindikatoren mit Fundstelle in diesem Batch: S3 LK QI 15. DKG-Kennzahlen: 1b, 1c (2027), 27, 29.

| Nr | Name | Bezeichnung | Abschnitt | vorgeschlagene Phase | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 241 | `vitalStatus` | Lebensstatus mit Datum der letzten Information (Follow-up-Status) | register-uebergreifend | `followup` | A | ja | DKG-EB: EB 10.6.1 · DKG-KN: Matrix Ergebnisqualität · ENCR: Tab. 1 · ICHOM: Tab. 2 | neu |
| 242 | `adverseEventCtcaeGrade` | CTCAE-Grad einer Nebenwirkung | systemtherapie | `surveillance` | A | ja | DKG-KN: KN 29 | ergänzt `adverseEventCtcaeGrade` |
| 243 | `prophylacticCranialIrradiationStatus` | Prophylaktische Schädelbestrahlung (PCI) — Status | strahlentherapie | `followup` | A | ja | S3 LK: Empf. 9.17, QI 15 · DKG-KN: KN 27 | ergänzt `prophylacticCranialIrradiationStatus` |
| 244 | `recistResponse` | Therapieansprechen (Evaluation alle 3 Monate) | systemtherapie | `surveillance` | A | ja | DKG-EB: EB 6.2.10.a · Meldevergütung: § 2 Abs. 1 Satz 3 Buchst. b | ergänzt `recistResponse` |
| 245 | `recurrenceOrSecondPrimary` | Rezidiv oder Zweittumor | nachsorge | `followup` | A | ja | DKG-KN: KN 1b, 1c (2027) · DKG-EB: EB 1.2.6.a | ergänzt `recurrenceOrSecondPrimary` |
| 246 | `lungCancerQualityOfLifeLc29` | Lungenkrebsspezifische Lebensqualität (EORTC QLQ-LC29) | register-uebergreifend | `surveillance` | B | nein | ICHOM: Tab. 2, Abschnitt „Degree of health“ · EORTC: Modulseite, Validierung (Abstract) | ergänzt `qolEortcQlqC30` |
| 247 | `tumorBoardRecommendationDisclosure` | Aufklärung über die Empfehlung der Tumorkonferenz | tumorboard-therapieentscheidung | `primarycare` | B | nein | DKG-EB: EB 1.6.5, 1.2.9 | ergänzt `tumorBoardDecision` · G2 |
| 248 | `namedKeyContact` | Benannte feste Ansprechperson im Behandlungsverlauf | register-uebergreifend | `primarycare` | C | nein | NICE QS17: St. 3 · NICE NG122: 1.1.1 | ergänzt `coTreatingProviderContact` |

Zusammengeführt:

- `vitalStatus` ← 07 `vitalStatus`, 08 `vitalStatus`
- `prophylacticCranialIrradiationStatus` ← 03 `prophylacticCranialIrradiationStatus`, 01 `prophylacticCranialIrradiationStatus`, 07 `prophylacticCranialIrradiationStatus`

## Vorhanden – nichts zu tun

Diese 47 Kandidaten sind durch ein Bestandselement oder einen Screening-Entwurf abgedeckt; die Fundstelle ist dort schon zitiert oder nur Hintergrundtext. 40 davon sind Screening-Entwürfe, die Teil 06 gegen Verordnung, Richtlinie und Umsetzungsdokumente abgeglichen hat. `treatmentDecisionDocumentation` (laut Teil 04 „vorhanden“) steht nach der Gegenprüfung als Ergänzung in Batch 11, weil zwei Empfehlungen zur Sterbephase im Element fehlen; `prophylacticCranialIrradiationStatus` ist durch Teil 07 zur Ergänzung geworden (Batch 22).

| Nr | Name | Bezeichnung | Abschnitt | Phase des Bezugs | Priorität | Pflicht | Quellen | Bezug |
|--:|---|---|---|---|:-:|:-:|---|---|
| 249 | `cadAnalysisReport` | CAD-Auswertung als erweiterte Bilddokumentation | frueherkennung | `screening` | A | ja | LuKrFrühErkV: Anlage zu § 4 Abs. 1 S. 1 · QS-V: § 11 Abs. 5 | vorhanden `cadAnalysisReport` (Entwurf) |
| 250 | `creditableSmokingDurationYears` | Anrechenbare Dauer des Zigarettenkonsums (Jahre) | frueherkennung | `screening` | A | ja | LuKrFrühErkV: § 2 Abs. 1 S. 1 Nr. 3 Buchst. a Doppelbuchst. aa · KVBB: Nr. 1, Zeile „Zeitraum“ | vorhanden `creditableSmokingDurationYears` (Entwurf) |
| 251 | `ctdiVol` | Volumen-CT-Dosisindex (CTDIvol) der Spiral-LDCT | frueherkennung | `screening` | A | ja | LuKrFrühErkV: § 1 Abs. 1 S. 1 Nr. 1, § 1 Abs. 1 S. 2, § 1 Abs. 1 S. 1 Nr. 2 · StrlSchG: § 85 Abs. 1 S. 2 Nr. 3 Buchst. a, § 85 Abs. 1a | vorhanden `ctdiVol` (Entwurf) |
| 252 | `eligibilityReport` | Bericht gemäß § 2 Abs. 1 Nr. 3 LuKrFrühErkV (Prüfbericht) | frueherkennung | `screening` | A | ja | LuKrFrühErkV: § 2 Abs. 1 S. 1 Nr. 3 · KFE-RL: § 39 Nr. 1, § 39 Nr. 1 S. 2, § 40 S. 3 u. a. · TrG: zu § 39 Nr. 1 Satz 2 · KVBB: gesamtes Formular, Nr. 5 · EBM: GOP 01875 | vorhanden `eligibilityReport` (Entwurf) |
| 253 | `justifyingIndication` | Rechtfertigende Indikation (§ 83 StrlSchG) | diagnostik-staging | `screening` | A | ja | S3 LK: Kap. 6.3.1 · LuKrFrühErkV: § 3 Nr. 2 · StrlSchG: § 85 Abs. 1 S. 2 Nr. 1 · StrlSchV: § 119 Abs. 3 S. 2 | vorhanden `justifyingIndication` (Entwurf) |
| 254 | `lastQualifyingChestCtDate` | Datum der letzten befundungsgeeigneten Thorax-CT | frueherkennung | `screening` | A | ja | LuKrFrühErkV: § 2 Abs. 1 S. 1 Nr. 2 · KFE-RL: § 38 Abs. 2 | vorhanden `lastQualifyingChestCtDate` (Entwurf) |
| 255 | `ldctInformedConsent` | Aufklärung durch den Erstbefunder und Einwilligung in die LDCT | frueherkennung | `screening` | A | ja | KFE-RL: § 41 Abs. 2 · StrlSchV: § 124 Abs. 1 · BGB: § 630f Abs. 2 S. 1 · TrG: zu § 42, Stichwort „Einwilligung der versicherten Person“ | vorhanden `ldctInformedConsent` (Entwurf) |
| 256 | `ldctReferral` | Überweisung zur Niedrigdosis-CT an den Erstbefunder | frueherkennung | `screening` | A | ja | BMV-Ä: § 13 Abs. 4 S. 1 · EBM: GOP 01875 · KBV: Abschnitt „Auswahl der Risikopersonen“ | vorhanden `ldctReferral` (Entwurf) |
| 257 | `packYearsCalculated` | Packungsjahre (jahrweise nach § 1 Abs. 2 LuKrFrühErkV) | frueherkennung | `screening` | A | ja | LuKrFrühErkV: § 1 Abs. 2 S. 1–2, § 2 Abs. 1 S. 1 Nr. 3 Buchst. a Doppelbuchst. bb · KVBW: Feld „Schätzung der Packungsjahre“ | vorhanden `packYearsCalculated` (Entwurf) |
| 258 | `patientInformationLeafletProvided` | Aushändigung der G-BA-Versicherteninformation (Fassung, Format) | frueherkennung | `screening` | A | ja | LuKrFrühErkV: § 2 Abs. 1 S. 2 · EBM: GOP 01876 | vorhanden `patientInformationLeafletProvided` (Entwurf) |
| 259 | `priorScreeningImagesAvailability` | Vorliegen von Voraufnahmen und Vorbefunden (§ 4 Abs. 2) | frueherkennung | `screening` | A | ja | LuKrFrühErkV: § 4 Abs. 2 S. 1 Nr. 1, § 4 Abs. 2 S. 2 · EBM: GOP 01871 | vorhanden `priorScreeningImagesAvailability` (Entwurf) |
| 260 | `readerAssessmentCategory` | Befundkategorie je Befunder (Erst-/Zweitbefund) | frueherkennung | `screening` | A | ja | QS-V: § 13f · LuKrFrühErkV: § 1 Abs. 4 | vorhanden `readerAssessmentCategory` (Entwurf) |
| 261 | `recommendedControlInterval` | Empfohlenes Kontrollintervall bis zur nächsten Untersuchung (Monate) | frueherkennung | `screening` | A | ja | LuKrFrühErkV: § 5 Abs. 3 S. 2 · KFE-RL: § 42 Abs. 3 Nr. 1 · EBM: GOP 01872 | vorhanden `recommendedControlInterval` (Entwurf) |
| 262 | `resultTransmissionConsentReferrer` | Einwilligung in die Befundübermittlung an die berichterstellende Praxis | frueherkennung | `screening` | A | ja | KFE-RL: § 42 Abs. 2 S. 2 | vorhanden `resultTransmissionConsentReferrer` (Entwurf) |
| 263 | `screeningInformationConsultation` | Informations- und Beratungsgespräch (Erstberatung) | frueherkennung | `screening` | A | ja | LuKrFrühErkV: § 2 Abs. 1 S. 1 Nr. 4 · KFE-RL: § 40 S. 1 · EBM: GOP 01876 | vorhanden `screeningInformationConsultation` (Entwurf) |
| 264 | `screeningReadingEvent` | Befundungsvorgang der Niedrigdosis-CT (Erst-/Zweitbefund, ohne/mit CAD) | frueherkennung | `screening` | A | ja | S3 LK: Empf. 5.8 · LuKrFrühErkV: § 5 Abs. 1, § 6 Abs. 1 S. 2 · StrlSchG: § 85 Abs. 1 S. 2 Nr. 4 · QS-V: § 18 Abs. 2 Nr. 7 | vorhanden `screeningReadingEvent` (Entwurf) |
| 265 | `secondReadingRequest` | Veranlassung der Zweitbefundung (Konsiliarauftrag, Datenübermittlung) | frueherkennung | `screening` | A | ja | KFE-RL: § 42 Abs. 1 S. 2, § 42 Abs. 1 S. 4 · EBM: GOP 01878 · BMV-Ä: § 24 Abs. 4 Nr. 4 | vorhanden `secondReadingRequest` (Entwurf) |
| 266 | `structuredScreeningReport` | Strukturierter Befundbericht der Lungenkrebsfrüherkennung | frueherkennung | `screening` | A | ja | KFE-RL: § 42 Abs. 2 S. 1 · TrG: zu § 42 Abs. 2 und 3 · BfS: Kap. 3.7.1 | vorhanden `structuredScreeningReport` (Entwurf) |
| 267 | `tobaccoCessationOfferScreening` | Angebot einer Tabakentwöhnung im Screening (Opt-out) | frueherkennung | `screening` | A | ja | S3 LK: Empf. 4.5, 5.7 · KFE-RL: § 40 S. 2 · BfS: Kap. 3.4.1.1 Nr. 1 | vorhanden `tobaccoCessationOfferScreening` (Entwurf) |
| 268 | `brainMriUnderTherapy` | Schädel-MRT als Überwachung statt PCI (SCLC) | nachsorge | `surveillance` | B | nein | S3 LK: Empf. 9.26 | vorhanden `brainMriUnderTherapy` |
| 269 | `cigaretteConsumptionPeriod` | Konsumabschnitt Zigarettenrauchen | frueherkennung | `screening` | B | nein | LuKrFrühErkV: § 1 Abs. 2 S. 2 · BfS: Kap. 3.4.1.1 | vorhanden `cigaretteConsumptionPeriod` (Entwurf) |
| 270 | `cigarettesPerDayInPeriod` | Zigaretten pro Tag im Jahresdurchschnitt je Konsumabschnitt | frueherkennung | `screening` | B | nein | LuKrFrühErkV: § 1 Abs. 2 S. 2–3 | vorhanden `cigarettesPerDayInPeriod` (Entwurf) |
| 271 | `comorbidity` | Komorbiditäten (bei Diagnostik und Therapieplanung) | diagnostik-staging | `primarycare` | B | nein | S3 LK: Empf. 6.67, Kap. 6.2 | vorhanden `comorbidity` |
| 272 | `eligibilityProfileReviewDueDate` | Fälligkeit der erneuten Prüfung des Eignungsprofils | frueherkennung | `screening` | B | nein | S3 LK: Empf. 5.6 · KFE-RL: § 38 Abs. 1 S. 1 · KBV: Abschnitt „Erstbefundung durch Radiologen“ | vorhanden `eligibilityProfileReviewDueDate` (Entwurf) |
| 273 | `invasiveWorkupProcedure` | Folge- und Abklärungsmaßnahme nach Screeningbefund (inkl. Komplikation) | diagnostik-staging | `screening` | B | nein | TrG: zu § 46 Abs. 2 · BfS: Kap. 3.8.1 | vorhanden `invasiveWorkupProcedure` (Entwurf) |
| 274 | `ldctAcquisitionParameters` | Aufnahme- und Rekonstruktionsparameter nach Anlage zu § 4 (mit Konformität) | frueherkennung | `screening` | B | nein | LuKrFrühErkV: § 4 Abs. 1, § 7 Abs. 1 S. 2 Nr. 3 · StrlSchV: § 114 Abs. 1 S. 1 Nr. 2 | vorhanden `ldctAcquisitionParameters` (Entwurf) |
| 275 | `molecularRetestingCtdna` | Molekulares Retesting bei erworbener Resistenz | systemtherapie | `surveillance` | B | nein | S3 LK: Empf. 6.65, 6.66 | vorhanden `molecularRetestingCtdna` |
| 276 | `participationDecision` | Teilnahmeentscheidung der versicherten Person | frueherkennung | `screening` | B | nein | KFE-RL: Anlage I, Einleitung · BfS: Kap. 3.4.1.1 Nr. 3 · KVBB: Nr. 4 | vorhanden `participationDecision` (Entwurf) |
| 277 | `resultCommunicationToPatient` | Übermittlung des Befundberichts (Zeitpunkt, Weg, Empfänger) | frueherkennung | `screening` | B | nein | QS-V: § 13e Abs. 5 · KFE-RL: Anlage I, Abschnitt „Mögliche Ergebnisse“ · StrlSchG: § 85 Abs. 3 S. 3 | vorhanden `resultCommunicationToPatient` (Entwurf) |
| 278 | `screeningCaseConference` | Interdisziplinäre Fallkonferenz zum abklärungsbedürftigen Screening-Befund | frueherkennung | `screening` | B | nein | S3 LK: Empf. 5.9, 5.12 · BfS: Kap. 3.7.1, Kap. 3.8.1 · TrG: zu § 42 Abs. 2 und 3 · ACR: Note 7 (Multidisciplinary Discussion) | vorhanden `screeningCaseConference` (Entwurf) |
| 279 | `screeningDataUseConsent` | Einwilligung in zentrale Speicherung, Registerabgleich und Forschung | frueherkennung | `screening` | B | nein | S3 LK: Empf. 5.13 · KFE-RL: § 46 Abs. 2 · TrG: zu § 46 Abs. 2 · BfS: Kap. 3.4.1.1 Nr. 5 | vorhanden `screeningDataUseConsent` (Entwurf) |
| 280 | `screeningExaminationType` | Art der Früherkennungsuntersuchung und Runde | frueherkennung | `screening` | B | nein | LuKrFrühErkV: § 2 Abs. 2 · TrG: zu § 46 Abs. 2 | vorhanden `screeningExaminationType` (Entwurf) |
| 281 | `smokingInterruptionPeriod` | Vollständige Rauchunterbrechung | frueherkennung | `screening` | B | nein | LuKrFrühErkV: § 1 Abs. 2 S. 4 · KBV: Abschnitt „Teilnahme am Programm“ | vorhanden `smokingInterruptionPeriod` (Entwurf) |
| 282 | `smokingStatusScreening` | Raucherstatus bei Anspruchsprüfung | frueherkennung | `screening` | B | nein | KFE-RL: § 37 Abs. 1 S. 1 · KVBW: Angaben zum Raucherstatus | vorhanden `smokingStatusScreening` (Entwurf) |
| 283 | `symptomAndLungCancerCareStatus` | Asymptomatik und kein laufender Lungenkrebs-Behandlungskontext | frueherkennung | `screening` | B | nein | KFE-RL: § 38 Abs. 3 · StrlSchG: § 5 Abs. 16 · BfS: Kap. 3.3.1 · KVBB: Nr. 1 | vorhanden `symptomAndLungCancerCareStatus` (Entwurf) |
| 284 | `tobaccoCessationCounselling` | Raucherentwöhnungsangebot | supportiv | `followup` | B | nein | S3 LK: Empf. 4.3, 4.4 | vorhanden `tobaccoCessationCounselling` |
| 285 | `tumorHistology` | Histologie (WHO-Typisierung) | pathologie-molekular | `primarycare` | B | nein | S3 LK: Empf. 6.50 | vorhanden `tumorHistology` |
| 286 | `workupOutcome` | Ergebnis der Abklärung eines abklärungsbedürftigen Befunds | frueherkennung | `screening` | B | nein | S3 LK: Empf. 5.13 · TrG: zu § 46 Abs. 2 · BfS: Kap. 3.9.1.1 | vorhanden `workupOutcome` (Entwurf) |
| 287 | `coronaryArteryCalcification` | Koronararterienverkalkung (visuell, optional Agatston) | frueherkennung | `screening` | C | nein | BfS: Kap. 3.7.1 · DRG/DGP/DGT: Tabelle S1, Anmerkung 15 | vorhanden `coronaryArteryCalcification` (Entwurf) |
| 288 | `cytokineReleaseSyndrome` | Zytokin-Freisetzungssyndrom unter Tarlatamab | systemtherapie | `surveillance` | C | nein | Onk SCLC: Kap. 8.3.1.14 | vorhanden `adverseEventCtcae` |
| 289 | `decisionAidResponse` | Entscheidungshilfe der Versicherteninformation (Antworten) | frueherkennung | `screening` | C | nein | KFE-RL: Anlage I | vorhanden `decisionAidResponse` (Entwurf) |
| 290 | `emphysemaSeverity` | Lungenemphysem – Ausprägung | frueherkennung | `screening` | C | nein | BfS: Kap. 3.7.1 · DRG/DGP/DGT: Tabelle S1, Anmerkung 15 | vorhanden `emphysemaSeverity` (Entwurf) |
| 291 | `karnofskyPerformanceStatus` | Karnofsky-Index | register-uebergreifend | `palliative` | C | nein | S3 LK: Kap. 6.2 | vorhanden `functionalStatus` |
| 292 | `otherTobaccoNicotineProductUse` | Weitere Tabak- und Nikotinprodukte (nicht anrechenbar) | frueherkennung | `screening` | C | nein | TrG: zu § 39 Nr. 1 Satz 1 2. Halbsatz | vorhanden `otherTobaccoNicotineProductUse` (Entwurf) |
| 293 | `participantExperienceFeedback` | Rückmeldung der Teilnehmenden (PREM, Belastung) | frueherkennung | `screening` | C | nein | KFE-RL: § 37 Abs. 1 S. 2 | vorhanden `participantExperienceFeedback` (Entwurf) |
| 294 | `screeningEpisode` | Teilnahme-Episode und Status in der Früherkennung | frueherkennung | `screening` | C | nein | KFE-RL: § 38 Abs. 1 S. 1 · BfS: Kap. 3.8.1 | vorhanden `screeningEpisode` (Entwurf) |
| 295 | `screeningInvitation` | Aufforderung, Wiedereinladung, Erinnerung (Recall) | frueherkennung | `screening` | C | nein | KFE-RL: § 43 Abs. 2 S. 2 Nr. 2 (Fortbildungsinhalt) · KBV: Abschnitt „Erstbefundung durch Radiologen“ | vorhanden `screeningInvitation` (Entwurf) |

Zusammengeführt:

- `justifyingIndication` ← 01 `justifyingIndication`, 06 `justifyingIndication`
- `screeningReadingEvent` ← 01 `screeningReadingEvent`, 06 `screeningReadingEvent`
- `tobaccoCessationOfferScreening` ← 01 `tobaccoCessationOfferScreening`, 06 `tobaccoCessationOfferScreening`
- `eligibilityProfileReviewDueDate` ← 01 `eligibilityProfileReviewDueDate`, 06 `eligibilityProfileReviewDueDate`
- `screeningCaseConference` ← 01 `screeningCaseConference`, 06 `screeningCaseConference`
- `screeningDataUseConsent` ← 01 `screeningDataUseConsent`, 06 `screeningDataUseConsent`
- `workupOutcome` ← 01 `workupOutcome`, 06 `workupOutcome`

## Zusatzfundstellen aus Teil 08

Teil 08 nennt 24 Stellen aus internationalen Quellen, die vorhandene Kandidaten oder Bestandselemente bestätigen oder präzisieren. Sie sind keine eigenen Kandidaten und stehen nicht im Feld `references` (Teil 08 führt sie nur in der .md). Bei den unten genannten Kandidaten steht ein Hinweis in `notes`; Einzelheiten in `08-europaeisch-international.md`, Abschnitt „Zusätzliche Fundstellen“.

| Nr (Teil 08) | Kandidat bzw. Element | Folge laut Teil 08 |
|--:|---|---|
| 1 | `smokingStatus` | Wertedefinitionen angleichen (ICHOM, ESMO) |
| 2 | `tumorLocalisation` (Bestand, kein Kandidat) | Seitenlokalisation: Fundstelle ENCR; oBDS-Feld gehört in Teil 07 |
| 3 | `dateOfDeath`, `causeOfDeath` | Todesursache: Abgleich mit Teil 07 |
| 4 | `recurrenceOrSecondPrimary` | Werteliste prüfen (ENCR 2025) |
| 5 | `cancerDiagnosis` | Regel für das Diagnosedatum festlegen (ENCR 2022) |
| 6 | `diagnosisConfirmationMethod` | Werteliste angleichen (ENCR 2022) |
| 7 | `lungCancerDetectionMode` | Fundstelle und Werteliste ergänzen (ENCR 2001) |
| 8 | `clinicalTnmClassification`, `pathologicalTnmClassification` | bestätigt; ESMO NOA verlangt noch TNM 8 |
| 9 | `preoperativeCardiacAssessment` | ThRCRI als Score-Wert ergänzen |
| 10 | `predictedPostoperativeLungFunction`, `maximalOxygenUptake` | Schwellen ergänzen (S3 Kap. 6.7 ausgesetzt) |
| 11 | `lymphNodeDissectionExtent` | Werteliste ergänzen |
| 12 | `tumorClonalityAnalysis` | Fundstelle |
| 13 | `stagingBrainImaging` | Fundstelle |
| 14 | `baselineLaboratoryPanel` | Werteliste ergänzen |
| 15 | `cardiovascularBaselineRisk` | Fundstelle |
| 16 | `comorbidityIndexScore` | Instrument ergänzen (SCQ) |
| 17 | `treatmentIntent` (Bestand, kein Kandidat) | Abweichung zur deutschen Lesart prüfen (Oligometastasierung) |
| 18 | `ecogPerformanceStatus`, `adverseEventCtcaeGrade` | Zeitpunkte; CTCAE-Version prüfen |
| 19 | `firstFollowUpVisitDate` (Bestand, kein Kandidat) | Fundstelle (nicht verbindlich) |
| 20 | `palliativeCareOfferDate` (Bezug `earlyPalliativeReferral`) | Fundstelle |
| 21 | `sharedDecisionDocumentation` | Fundstelle; Volltext lesen |
| 22 | `workupOutcome`, `screeningDataUseConsent` | Fundstellen |
| 23 | `incidentalFinding`, `coronaryArteryCalcification`, `emphysemaSeverity` | Hinweis |
| 24 | `systemicTherapyEndReason` | Wert „reguläres Ende mit Dosisreduktion“ ergänzen; früherer Kandidat `treatmentCompletionStatus` entfällt |

## Wo der Bezug von den Teilen abweicht

Die Teile haben „ergänzt“ teils weiter gefasst (auch: Element an eine andere Phase gebunden) und „vorhanden“ auch dann vergeben, wenn eine Fundstelle oder Kennzahl noch nachzutragen ist. Diese Übersicht wendet die Regel der Lesehilfe einheitlich an. Betroffen sind 49 der 295 Kandidaten (2 davon aus der Gegenprüfung der Aktualisierung).

| Name | Bezug hier | Bezug in den Teilen | Grund |
|---|---|---|---|
| `operabilityAssessment` | ergänzt `tumorBoardDecision` · G2 | 02 `operabilityAssessment`: ergänzt tumorBoardDecision; 01 `functionalOperability`: neu; 05 `functionalOperabilityAssessment`: neu; 07 `operabilityAssessment`: ergänzt tumorBoardDecision | Mindestens ein Teil führte den Kandidaten als neu; das Bezugselement nennt den Inhalt schon. G2. |
| `sharedDecisionDocumentation` | neu · G1 | 03 `sharedDecisionDocumentation`: ergänzt treatmentDecisionDocumentation | G1: Bestandselement ist an eine andere Phase gebunden. |
| `stagingPetCt` | neu · G1 | 01 `stagingPetCt`: ergänzt petCtFollowUp; 05 `stagingPetCt`: neu; 02 `radiotherapyPlanningPetCt`: neu; 07 `stagingPetCt`: neu | G1: Bestandselement ist an eine andere Phase gebunden. |
| `cancerDiagnosis` | ergänzt `cancerDiagnosis` | 01 `cancerDiagnosis`: vorhanden cancerDiagnosis | Empfehlung, QI oder Geltungsbereich ist im Element noch nicht geführt. |
| `clinicalTnmClassification` | ergänzt `tnmStage` · G2 | 01 `clinicalTnmClassification`: ergänzt tnmStage; 05 `tnmEditionAndSubcategory`: vorhanden tnmStage; 03 `tnmStage`: vorhanden tnmStage | Empfehlung, QI oder Geltungsbereich ist im Element noch nicht geführt. |
| `ecogPerformanceStatus` | ergänzt `ecogPerformanceStatus` | 01 `ecogPerformanceStatus`: vorhanden ecogPerformanceStatus; 03 `ecogPerformanceStatus`: vorhanden ecogPerformanceStatus; 07 `ecogPerformanceStatus`: ergänzt ecogPerformanceStatus | Empfehlung, QI oder Geltungsbereich ist im Element noch nicht geführt. |
| `mediastinalNodalDiseasePattern` | neu | 02 `mediastinalNodalDiseasePattern`: ergänzt tnmStage | Die Definition des genannten Elements deckt den Inhalt nicht ab. |
| `stagingBrainImaging` | neu · G1 | 01 `stagingBrainImaging`: ergänzt brainMriHighRisk; 05 `stagingBrainImaging`: neu | G1: Bestandselement ist an eine andere Phase gebunden. |
| `stagingCtThoraxAbdomen` | neu · G1 | 01 `stagingCtThoraxAbdomen`: ergänzt ctThoraxScan; 05 `stagingCtThoraxUpperAbdomen`: neu | G1: Bestandselement ist an eine andere Phase gebunden. |
| `baselineLaboratoryPanel` | neu · G1 | 01 `baselineLaboratoryPanel`: ergänzt laboratoryPanelSurveillance; 05 `diagnosticLaboratoryPanel`: ergänzt laboratoryPanelSurveillance; 03 `lactateDehydrogenase`: ergänzt laboratoryPanelSurveillance; 02 `serumLdhPretherapeutic`: ergänzt laboratoryPanelSurveillance | G1: Bestandselement ist an eine andere Phase gebunden. |
| `pretherapeuticWeightLoss` | neu · G1 | 02 `pretherapeuticWeightLoss`: ergänzt weightChangePercent; 01 `weightLossAtDiagnosis`: ergänzt weightChangePercent | G1: Bestandselement ist an eine andere Phase gebunden. |
| `initialClinicalEvaluation` | neu · G1 | 01 `initialClinicalEvaluation`: ergänzt physicalExaminationFinding | G1: Bestandselement ist an eine andere Phase gebunden. |
| `tissueSamplingProcedure` | neu · G1 | 01 `tissueSamplingProcedure`: ergänzt invasiveWorkupProcedure; 05 `tissueSamplingProcedure`: neu; 01 `diagnosticBronchoscopy`: ergänzt bronchoscopyFollowUp; 01 `diagnosticProcedureComplication`: ergänzt invasiveWorkupProcedure | Gegenprüfung: G1. Der Entwurf gilt nur nach einem Screening-Befund, `bronchoscopyFollowUp` nur für die Nachsorge. |
| `chestXRayAtDiagnosis` | neu · G1 | 01 `chestXRayAtDiagnosis`: ergänzt chestXRayFollowUp | G1: Bestandselement ist an eine andere Phase gebunden. |
| `smokingStatus` | ergänzt `smokingStatus` | 03 `smokingStatus`: vorhanden smokingStatus; 01 `smokingStatus`: vorhanden smokingStatus | Empfehlung, QI oder Geltungsbereich ist im Element noch nicht geführt. |
| `histologicGrade` | neu | 01 `histologicGrade`: neu; 05 `adenocarcinomaGrowthPatternGrade`: ergänzt tumorHistology | Die Definition des genannten Elements deckt den Inhalt nicht ab. |
| `molecularPathologyTesting` | neu · G1 | 01 `molecularPathologyTesting`: neu; 01 `liquidBiopsyAtDiagnosis`: ergänzt molecularRetestingCtdna; 05 `molecularTestSpecimenType`: ergänzt molecularRetestingCtdna; 05 `molecularTestMethod`: neu; 05 `molecularDiagnosticsTurnaroundTime`: neu; 07 `molecularPathologyTesting`: neu | G1: Bestandselement ist an eine andere Phase gebunden. |
| `structuredPathologyReport` | ergänzt `diagnosticReportDocument` · G2 | 01 `structuredPathologyReport`: ergänzt diagnosticReportDocument; 07 `pathologyReportDate`: neu | Aktualisierung: `pathologyReportDate` (Teil 07: neu) ist eingearbeitet; das Befunddatum ist eine Angabe dieses Berichts. |
| `histologicTransformation` | ergänzt `tumorHistology` | 02 `histologicTransformation`: vorhanden tumorHistology | Empfehlung, QI oder Geltungsbereich ist im Element noch nicht geführt. |
| `lungResectionProcedure` | ergänzt `cancerTreatmentHistory` · G2 | 01 `lungResectionProcedure`: ergänzt cancerTreatmentHistory; 02 `lungResectionDate`: ergänzt cancerTreatmentHistory; 02 `lungResectionType`: ergänzt cancerTreatmentHistory; 05 `lungResectionType`: neu; 02 `surgicalApproach`: neu; 07 `lungResectionProcedure`: ergänzt cancerTreatmentHistory | Mindestens ein Teil führte den Kandidaten als neu; das Bezugselement nennt den Inhalt schon. G2. |
| `chemoradiotherapySequence` | neu · G2 | 03 `chemoradiotherapySequence`: ergänzt curativeTreatmentModality; 01 `chemoradiotherapyTiming`: neu; 02 `radiochemotherapySequence`: ergänzt curativeTreatmentModality; 05 `chemoradiotherapySequencing`: neu; 07 `chemoradiotherapySequence`: neu | Die Definition des genannten Elements deckt den Inhalt nicht ab. |
| `radiotherapyTechnique` | neu | 02 `radiotherapyTechnique`: neu; 05 `radiotherapyTechniqueAndTarget`: neu; 03 `hippocampalSparingWholeBrainRadiotherapy`: ergänzt prophylacticCranialIrradiationStatus; 07 `radiotherapyTechnique`: neu | Die Definition des genannten Elements deckt den Inhalt nicht ab. |
| `curativeTreatmentModality` | ergänzt `curativeTreatmentModality` | 01 `curativeTreatmentModality`: vorhanden curativeTreatmentModality | Empfehlung, QI oder Geltungsbereich ist im Element noch nicht geführt. |
| `responseAfterChemoradiotherapy` | ergänzt `recistResponse` | 01 `responseAfterChemoradiotherapy`: ergänzt recistResponse; 02 `responseAfterDefinitiveRadiochemotherapy`: vorhanden ctThoraxFinding; 03 `remissionStatusAfterPrimaryTherapy`: ergänzt recistResponse; 05 `responseAfterChemoradiotherapy`: ergänzt recistResponse | Empfehlung, QI oder Geltungsbereich ist im Element noch nicht geführt. |
| `systemicTherapyRegimen` | ergänzt `systemicTherapyRegimen` | 02 `systemicTherapyRegimen`: ergänzt systemicTherapyRegimen; 01 `systemicTherapyRegimen`: vorhanden systemicTherapyRegimen; 03 `systemicTherapyRegimen`: vorhanden systemicTherapyRegimen; 03 `consolidationMaintenanceTherapy`: ergänzt systemicTherapyRegimen; 07 `systemicTherapyRegimen`: ergänzt systemicTherapyRegimen | Empfehlung, QI oder Geltungsbereich ist im Element noch nicht geführt. |
| `systemicTherapyCycleCount` | neu | 02 `systemicTherapyCycleCount`: neu; 03 `chemotherapyCycleCount`: ergänzt systemicTherapyRegimen; 05 `chemotherapyCycleCount`: neu | Die Definition des genannten Elements deckt den Inhalt nicht ab. |
| `immuneRelatedAdverseEventEducation` | neu | 03 `immuneRelatedAdverseEventEducation`: ergänzt immuneRelatedAdverseEvent | Die Definition des genannten Elements deckt den Inhalt nicht ab. |
| `psychoOncologicalDiagnosticInterview` | ergänzt `psychoOncologyContact` | 03 `psychoOncologicalDiagnosticInterview`: neu | Gegenprüfung: `psychoOncologyContact` führt durchgeführte psychoonkologische Gespräche, auch außerhalb des Zentrums; das diagnostische Gespräch ist eine Art davon (wie Betreuungsdokumentation und Beratungsangebot). |
| `caregiverSupportOffer` | neu | 04 `caregiverSupportOffer`: neu; 03 `relativesSupportNeeds`: ergänzt caregiverBurden | Die Definition des genannten Elements deckt den Inhalt nicht ab. |
| `treatmentDecisionDocumentation` | ergänzt `treatmentDecisionDocumentation` | 04 `treatmentDecisionDocumentation`: vorhanden treatmentDecisionDocumentation | Gegenprüfung: Empf. 21.4 und 21.40 sind im Element nicht zitiert; nach der Lesehilfe eine Ergänzung. |
| `palliativeCareOfferDate` | ergänzt `earlyPalliativeReferral` | 02 `palliativeCareOfferDate`: ergänzt earlyPalliativeReferral; 05 `earlyPalliativeCareDiscussion`: vorhanden earlyPalliativeReferral; 07 `palliativeCareOfferDate`: ergänzt earlyPalliativeReferral | Empfehlung, QI oder Geltungsbereich ist im Element noch nicht geführt. |
| `eligibilityCheckResult` | ergänzt `eligibilityCheckResult` (Entwurf) | 01 `eligibilityCheckResult`: vorhanden eligibilityCheckResult; 06 `eligibilityCheckResult`: vorhanden eligibilityCheckResult | Empfehlung, QI oder Geltungsbereich ist im Element noch nicht geführt. |
| `ldctExamination` | ergänzt `ldctExamination` (Entwurf) | 01 `ldctExamination`: vorhanden ldctExamination; 06 `ldctExamination`: vorhanden ldctExamination | Empfehlung, QI oder Geltungsbereich ist im Element noch nicht geführt. |
| `medicalSuitabilityProfile` | ergänzt `medicalSuitabilityProfile` (Entwurf) | 01 `medicalSuitabilityProfile`: vorhanden medicalSuitabilityProfile; 06 `medicalSuitabilityProfile`: vorhanden medicalSuitabilityProfile | Empfehlung, QI oder Geltungsbereich ist im Element noch nicht geführt. |
| `noduleSizeMeasurement` | ergänzt `noduleSizeMeasurement` (Entwurf) | 01 `noduleSizeMeasurement`: vorhanden noduleSizeMeasurement; 06 `noduleSizeMeasurement`: vorhanden noduleSizeMeasurement | Empfehlung, QI oder Geltungsbereich ist im Element noch nicht geführt. |
| `noduleVolumeDoublingTime` | ergänzt `noduleVolumeDoublingTime` (Entwurf) | 01 `noduleVolumeDoublingTime`: vorhanden noduleVolumeDoublingTime; 06 `noduleVolumeDoublingTime`: vorhanden noduleVolumeDoublingTime | Empfehlung, QI oder Geltungsbereich ist im Element noch nicht geführt. |
| `pulmonaryNoduleFinding` | ergänzt `pulmonaryNoduleFinding` (Entwurf) | 01 `pulmonaryNoduleFinding`: vorhanden pulmonaryNoduleFinding; 06 `pulmonaryNoduleFinding`: vorhanden pulmonaryNoduleFinding | Empfehlung, QI oder Geltungsbereich ist im Element noch nicht geführt. |
| `preoperativeLungFunction` | neu · G1 | 02 `preoperativeLungFunction`: ergänzt fev1PercentPredicted; 01 `preoperativeFev1Absolute`: ergänzt fev1PercentPredicted; 01 `dlcoPercentPredicted`: vorhanden dlcoPercentPredicted; 05 `preoperativeLungFunctionAssessment`: ergänzt pulmonaryFunctionTest | G1: Bestandselement ist an eine andere Phase gebunden. |
| `abnormalResultDiscussion` | ergänzt `abnormalResultDiscussion` (Entwurf) | 06 `abnormalResultDiscussion`: vorhanden abnormalResultDiscussion | Gegenprüfung: Teil 06 nennt ein Merkmal, das im Entwurf fehlt (Information über spezialisierte Einrichtungen, Frist von 14 Tagen). |
| `clarificationReferral` | ergänzt `clarificationReferral` (Entwurf) | 01 `clarificationReferral`: vorhanden clarificationReferral; 06 `clarificationReferral`: vorhanden clarificationReferral | Gegenprüfung: Teil 06 nennt eine Fundstelle, die im Entwurf fehlt (§ 13 Abs. 4 S. 5 BMV-Ä). |
| `recommendedManagement` | ergänzt `recommendedManagement` (Entwurf) | 06 `recommendedManagement`: vorhanden recommendedManagement | Gegenprüfung: Teil 06 nennt Änderungsbedarf (ACR Lung-RADS v2026: PET/CT bei 4A gestrichen). |
| `screeningResultCategory` | ergänzt `screeningResultCategory` (Entwurf) | 06 `screeningResultCategory`: vorhanden screeningResultCategory | Gegenprüfung: Teil 06 nennt Änderungsbedarf (zitierte ACR-Note in v2026 neu nummeriert). |
| `incidentalFinding` | ergänzt `incidentalFinding` (Entwurf) | 06 `incidentalFinding`: vorhanden incidentalFinding | Gegenprüfung: Teil 06 nennt Änderungsbedarf (Wortlaut der zitierten ACR-Note in v2026 geändert). |
| `lungRadsCategory` | ergänzt `lungRadsCategory` (Entwurf) | 01 `lungRadsCategory`: vorhanden lungRadsCategory; 06 `lungRadsCategory`: vorhanden lungRadsCategory | Gegenprüfung: Teil 06 nennt Änderungsbedarf (ACR Lung-RADS v2026; der Entwurf zitiert v2022). |
| `noduleMalignancyProbability` | ergänzt `noduleMalignancyProbability` (Entwurf) | 01 `noduleMalignancyProbability`: vorhanden noduleMalignancyProbability; 06 `noduleMalignancyProbability`: vorhanden noduleMalignancyProbability | Gegenprüfung: Teil 06 nennt Änderungsbedarf (ACR Lung-RADS v2026: Risikomodell bei 4B). |
| `adverseEventCtcaeGrade` | ergänzt `adverseEventCtcaeGrade` | 07 `adverseEventCtcaeGrade`: vorhanden adverseEventCtcaeGrade | Aktualisierung: Teil 07 bringt eine DKG-Kennzahl bzw. Anforderung, die das Bestandselement noch nicht zitiert. |
| `prophylacticCranialIrradiationStatus` | ergänzt `prophylacticCranialIrradiationStatus` | 03 `prophylacticCranialIrradiationStatus`: vorhanden prophylacticCranialIrradiationStatus; 01 `prophylacticCranialIrradiationStatus`: vorhanden prophylacticCranialIrradiationStatus; 07 `prophylacticCranialIrradiationStatus`: vorhanden prophylacticCranialIrradiationStatus | Aktualisierung: Teil 07 bringt eine DKG-Kennzahl bzw. Anforderung, die das Bestandselement noch nicht zitiert. |
| `recistResponse` | ergänzt `recistResponse` | 07 `recistResponse`: vorhanden recistResponse | Aktualisierung: Teil 07 bringt eine DKG-Kennzahl bzw. Anforderung, die das Bestandselement noch nicht zitiert. |
| `recurrenceOrSecondPrimary` | ergänzt `recurrenceOrSecondPrimary` | 07 `recurrenceOrSecondPrimary`: vorhanden recurrenceOrSecondPrimary | Aktualisierung: Teil 07 bringt eine DKG-Kennzahl bzw. Anforderung, die das Bestandselement noch nicht zitiert. |

## Offene Punkte und Grenzen

- **Nicht erneut geprüft:** Zitate, Seiten, Grade, Evidenzlevel, Feldnummern, Kennzahlen und Standardziele stammen aus den gegengeprüften Teilen; diese Übersicht hat sie nicht noch einmal gegen die Quellen gelesen. Alle acht Teile vermerken eine Gegenprüfung.
- **Wiedergaben statt Zitate:** Teil 04 enthält keine wörtlichen Zitate (Urheberrechtshinweis der Leitlinie, Kap. 1.6); Teil 08 zitiert nur frei nutzbare Texte. Ob die Maintainer:in Zitate selbst übernimmt, entscheidet sie (Teil 04, Offener Punkt 1). Die Pflicht-Einstufung der Kandidaten aus Teil 04 beruht auf den Wiedergaben und dem Prüfvermerk zur Stärke der Empfehlung.
- **Grenzfälle der engen Lesart:** Empfehlungen, die das Erfragen, Prüfen, Einschätzen oder Erkennen verlangen (vor allem Teil 04), gelten hier nicht als Dokumentationspflicht; Empfehlungen, die das Erfassen einer Angabe verlangen, gelten als Pflicht. Das Erheben einer Anamnese oder von Befunden gilt nach der Gegenprüfung nicht als Pflicht (`occupationalHistory`, `psychiatricHistory`, `immunotherapyBaselineAssessment` jetzt B; Entscheidung 11 c). Drei Einstufungen sind von Hand gesetzt (`mediastinalLymphNodeImagingFinding`, `clinicalTnmClassification`, `anxietyHadsScore`: Pflicht; bei `anxietyHadsScore` beruht sie auf der Wiedergabe „erfasst das Team“ in Empf. 17.4), sechs Treffer der Wortsuche sind von Hand verworfen (`lymphovascularPerineuralInvasion`, `painLocalisation`, `advanceCarePlanning`, `constipationAssessment`, `noduleVolumeDoublingTime`, `painType`); die Gründe stehen in `notes` bzw. unter „Aktualisierung 2026-12-04“.
- **QI-Kapitel der Palliativleitlinie vorläufig:** Die Indikatoren können sich mit der Überarbeitung ändern (Teil 04). Vor einer Aufnahme der QI-getragenen Palliativ-Kandidaten den Stand erneut prüfen.
- **DKG-Vorschau 2027:** Erhebungsbogen K1, Datenblatt K1.1 und FAQ 2027 sind nicht final. `oncologicalBaselineScreening` trägt A nur durch die Vorschau; bei `driverAlterationFinding`, `molecularPathologyTesting`, `systemicTherapyRegimen` und `recurrenceOrSecondPrimary` kommen Kennzahlen der Vorschau zu geltenden Fundstellen dazu. Nach Erscheinen der finalen Fassung prüfen (Entscheidung 16).
- **oBDS-Neufassung:** am 02.11.2026 eingereicht, nicht in Kraft. Felder zu PD-L1, HGVS, Exon, Art des Eingriffs und IMRT/VMAT gelten als „nicht in Kraft“ und begründen keine Pflicht. Nach der Veröffentlichung Standardziele nachziehen (Teil 07, Offener Punkt 3).
- **Widerspruch zur Berechenbarkeit der QI:** basisdatensatz.de sagt, alle Leitlinien-QI seien mit dem oBDS abbildbar; die Rechenregeln der Plattform § 65c (Stand S3-Leitlinie 4.0) nennen nicht berechenbare QI (PET/CT-Staging, Robinson-Untergruppe, molekulare Marker). Klärung mit der Plattform § 65c (Teil 07).
- **Landesrecht:** Meldeanlässe, Fristen und Widerspruchsregeln stehen im Landesrecht; gelesen wurde nur das sächsische Krebsregistergesetz.
- **Dubletten-Skript:** Die Teile 07 und 08 haben ihre neuen Kandidaten mit `scripts/check-duplicates.py` gegen den Bestand geprüft (alle EIGENSTÄNDIG); das Skript vergleicht nur mit dem Bestand, nicht mit den Entwürfen und nicht mit den Kandidaten der anderen Teile. Den Abgleich mit den Teilen 01 bis 06 haben 07 und 08 per Namens- und Textsuche gemacht; diese Übersicht hat die Zusammenführungen von Hand entschieden.
- **Zusammenführungen sind Vorschläge.** Wo zwei Kandidaten nah beieinander liegen, aber getrennt blieben, steht das in `notes` (z. B. `oligometastaticBurden` und `oligometastaticDiseaseStatus`; `tumorBoardRecommendationDeviation` und `tumorBoardGuidelineDeviation`; `causeOfDeath` und `treatmentRelatedDeath`; `placeOfDeath` und `preferredPlaceOfCareAndDeath`; `interstitialLungDiseaseStatus`, `nonNeoplasticLungFinding` und `immunotherapyRiskFactors`).
- **Phasen und BPMN-Modelle** sind Einschätzungen der KI. Schritt-genaue Zuordnungen gibt es nicht; das Pfad-Repo plant laut `04-bpmn-bezug.md` eine Ummodellierung.
- **Auffälligkeiten in den Quellen** (aus den Teilen): Die QI-Tabelle der Lungenleitlinie passt an mehreren Stellen nicht zu den Empfehlungskästen (QI 1, 6, 8, 11, 14); das QI-Kapitel der Palliativleitlinie wird noch überarbeitet; Onkopedia NSCLC führt UICC 8 und 9 nebeneinander; das DKG-Datenblatt 2026 arbeitet mit TNM 8, die Vorschau 2027 und die S3-Leitlinie mit TNM 9; die ESMO-Leitlinie NOA verlangt noch TNM 8; ICHOM nennt noch QLQ-LC13 und CTCAE 4.0; die deutsche Lung-RADS-Fassung 2022 und ACR Lung-RADS v2026 weichen voneinander ab; die Anlagen II und III der KFE-RL sind nicht belegt.
- **Quellenfehler in den Entwürfen** (laut Teil 06, bei Übernahme korrigieren): drei Zitate unter falscher URL, ein KVBW-Satz nicht in der verlinkten PDF, drei ACR-Zitate ohne geprüfte Quelle.
- **Nutzungsbedingungen:** NICE-Inhalte sind außerhalb des Vereinigten Königreichs nur mit Zustimmung nutzbar; ICHOM und EORTC haben eigene Bedingungen. In YAML-Dateien nur Verweise mit Empfehlungsnummer (Teil 08).
- **Pflichten bei der Aufnahme:** Audit-Eintrag in `docs/audit-log.md` (in diesem Schritt nicht geschrieben), Glossar-Einträge für neue Begriffe (z. B. VALG, OMD, TPS, IC-Score, Robinson, BED, CTDIvol, GAD-2, RDOS, RASS-PAL, CAM, MIO, SpNQ, oBDS, DKG-Kennzahl, Primärfall, STAS, ILD, ESCAT, ISCED, Clavien-Dindo, QLQ-LC29, ThRCRI, ENCR, ICHOM), Dubletten-Prüfung je YAML, Zugriffskonzept für die 77 sensiblen Kandidaten.
- **Dateien:** `kandidaten.json` enthält alle 295 Kandidaten in der Reihenfolge der Spalte „Nr“, mit den Schlüsseln der Teile und zusätzlich `merged_from`, `proposed_phase`, `batch` (`null` bei „vorhanden“), `duty`, `duty_basis` und `priority_previous`.

## Aktualisierung 2026-12-04

Aktualisierung am 2026-12-04 durch einen KI-Lauf (Claude Code, Opus 5.5). Keine Person hat das Ergebnis bisher geprüft. Grundlage: erste Fassung dieser Übersicht mit Gegenprüfung vom 2026-12-03 (267 Kandidaten) und die gegengeprüften Teile 04 und 06 sowie die neuen Teile 07 und 08 (jeweils .md und .json).

### Was übernommen wurde

- **Teil 04 (Gegenprüfung 2026-12-04):** Alle 136 Fundstellen mit Prüfvermerk (`check`), korrigierten Seiten, Graden und Wiedergaben; 6 neue Fundstellen (Empf. 8.8, 10.2, 10.3, 10.4; S. 117, S. 558); geänderte Werte bei 8 Kandidaten (u. a. `wishToDie` mit den Formen aus Abb. 18, `suicidalityAssessment`, `spiritualCareDocumentation`, `palliativeSedation`, `dyspneaTreatableCause`, `dryMouth`); Standardziele bei `dateOfDeath`, `dryMouth`, `depressionDiagnosisSeverity`; neue Definition bei `treatmentDecisionDocumentation`. Vier Bezüge: Nr. 11 `informalCaregiverPresence` → ergänzt `socialSituation`, Nr. 17 `treatmentDecisionDocumentation` → vorhanden, Nr. 37 `psychiatricHistory` → ergänzt `comorbidity` (die erste Fassung führte beide als „neu · G1“), Nr. 45 `lastTumorSpecificTherapyDate` → ergänzt `cancerTreatmentHistory` (stimmte hier schon).
- **Teil 06 (Gegenprüfung 2026-12-04):** 60 statt 65 Kandidaten. Eingearbeitet in Entwürfe: `reportingPhysicianSelfDeclaration` → `eligibilityReport`, `consensusConferenceOnDiscordantReadings` → `screeningResultCategory`, `ctdiVolExceedanceReason` → `ctdiVol`. Entfernt (Zählwerte je Einrichtung bzw. Ärztin oder Arzt): `screeningQuarterlyReport` (Fundstellen jetzt bei `screeningResultCategory`), `readerAnnualScreeningVolume` (Fundstelle jetzt bei `screeningReadingEvent`). Bezüge: `ldctImageQualityAssessment` → ergänzt `lungRadsCategory` (Entwurf), `incidentalFindingsHandlingAgreement` → ergänzt `patientGoalsAndPreferences`; beide wechseln von Batch 20 nach 19. Marker V jetzt bei 5 statt 10 Kandidaten. Korrigierte Fundstellen (z. B. `packYearsCalculated`, BfS-Seiten, StrlSchV § 114) und Hinweise übernommen; Datentyp `screeningImageDataTransfer` = Reference.
- **Teil 07:** 46 Kandidaten. 17 neue Einträge (11 neu, 6 Ergänzungen, darunter `recurrenceOrSecondPrimary`, `adverseEventCtcaeGrade` und `recistResponse`, die Teil 07 als „vorhanden“ führte, deren Bestandselemente die DKG-Fundstellen aber nicht zitieren). 27 Kandidaten gingen mit ihren Fundstellen in gleichnamige Kandidaten ein; `centreCaseStatus` in `certifiedCentreCare` und `pathologyReportDate` in `structuredPathologyReport`. `prophylacticCranialIrradiationStatus` wird durch Kennzahl 27 von „vorhanden“ zur Ergänzung.
- **Teil 08:** 18 Kandidaten. 16 neue Einträge (12 neu, 4 Ergänzungen). `surgicalComplicationGradeClavienDindo` ging in `postoperativeComplication` ein, `vitalStatus` in den gleichnamigen Kandidaten aus Teil 07. Die 24 Zusatzfundstellen stehen als Hinweis in `notes` (Tabelle oben).

### Priorität nach Dokumentationspflicht

*Stand der Aktualisierung vor ihrer Gegenprüfung. Die Gegenprüfung hat `immunotherapyBaselineAssessment` wieder auf B gesetzt und `occupationalHistory` sowie `psychiatricHistory` von A auf B; siehe „Änderungen der Gegenprüfung“.*

Jede Fundstelle wurde nach der Regel der Lesehilfe eingestuft (Wortsuche in Zitat bzw. Wiedergabe, Grad und Fundstelle; zehn Fälle von Hand). 125 Kandidaten haben eine Pflicht-Fundstelle und tragen A.

| Name | vorher | jetzt | Bezug | Grund |
|---|:-:|:-:|---|---|
| `postInductionRestaging` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `certifiedCentreCare` | B | A | neu | Pflicht: DKG Kennzahl 1a |
| `clinicalTrialParticipation` | B | A | neu | Pflicht: DKG Kennzahl 7 |
| `mediastinalNodalStagingProcedure` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `oligometastaticDiseaseStatus` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `stagingBrainImaging` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `stagingCtThoraxAbdomen` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `supplementaryStagingImaging` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `initialClinicalEvaluation` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `pleuralEffusionWorkup` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `tissueSamplingProcedure` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `diagnosisConfirmationMethod` | B | A | neu | Pflicht: oBDS Feld 5.7; BKRG § 5 Abs. 1 Nr. 2 Buchst. e |
| `familyHistoryOfCancer` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `nonNeoplasticLungFinding` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `postoperativeComplication` | B | A | ergänzt | Pflicht: DKG Kennzahl 15; DKG Kennzahl 14; oBDS Feld 13.5 |
| `localAblativeTherapyOfMetastases` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `radiotherapyDoseFractionation` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `systemicTherapyEndReason` | B | A | neu | Pflicht: DKG EB 1.2.1.b |
| `immunotherapyBaselineAssessment` | B | A | ergänzt | Pflicht: S3 Supp Empf. 13.1 |
| `cardiovascularBaselineRisk` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `febrileNeutropeniaRiskClass` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `immuneRelatedAdverseEventEducation` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `neurotoxicityAssessment` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `emetogenicRiskLevel` | B | A | neu | Pflicht: S3 Supp QI 1 |
| `caregiverSupportOffer` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `informalCaregiverPresence` | A | B | ergänzt | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `subjectivePsychosocialSupportNeed` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `psychoOncologyCareDocumentation` | B | A | ergänzt | Pflicht: S3 PSO Kap. 12.2.4 (Hintergrund) |
| `preferredPlaceOfCareAndDeath` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `emergencyPlanDocument` | A | B | ergänzt | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `healthCareProxyPerson` | A | B | ergänzt | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `constipationAssessment` | A | B | neu | Wortsuche von Hand verworfen (siehe `notes`) |
| `nauseaVomitingAssessment` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `sleepDisturbance` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `depressionDiagnosisSeverity` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `depressionScreeningTwoQuestions` | A | B | ergänzt | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `wishToDie` | A | B | ergänzt | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `deliriumAssessment` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `dyspneaProxyAssessment` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `interventionalSymptomProcedure` | A | B | neu | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `priorImagingComparison` | A | B | ergänzt | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `pulmonaryNoduleFinding` | A | B | ergänzt | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `lungRadsCategory` | A | B | ergänzt | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `noduleMalignancyProbability` | A | B | ergänzt | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `brainMriUnderTherapy` | A | B | vorhanden | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `screeningCaseConference` | A | B | vorhanden | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `tobaccoCessationCounselling` | A | B | vorhanden | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |
| `tumorHistology` | A | B | vorhanden | nur Empfehlung zur Durchführung, zum Erfragen oder Prüfen |

### Kennzahlen vorher und nachher

*Spalte „Aktualisierung“: Stand vor der Gegenprüfung; die berichtigten Zahlen stehen in der Kurzfassung und unter „Änderungen der Gegenprüfung“.*

| Kennzahl | erste Fassung (01–06, 2026-12-03) | Aktualisierung (01–08, 2026-12-04) |
|---|--:|--:|
| Kandidaten der Teile | 392 | 451 |
| Kandidaten nach Zusammenführung | 267 | 295 |
| neu / ergänzt / vorhanden | 142 / 77 / 48 | 159 / 88 / 48 |
| Priorität A / B / C | 147 / 93 / 27 | 125 / 137 / 33 |
| neu: A / B / C | 74 / 56 / 12 | 56 / 88 / 15 |
| mit Dokumentationspflicht | nicht ausgewiesen (85 der 147 A mit QI-, Template- oder Rechtsfundstelle) | 125 |
| neu nach Phase: `diagnostics` / `treatment` / `screening` | 42 / 44 / 7 | 51 / 52 / 3 |
| neu nach Phase: `palliative` / `surveillance` / `followup` | 41 / 6 / 2 | 44 / 6 / 3 |
| Marker G1 (neu) / G2 (ergänzt) / V | 15 / 16 / 10 | 13 / 18 / 5 |
| Spanne für „neu“ je nach G1 und G2 | 127 bis 158 | 146 bis 177 |
| sensibel (davon neu) | 77 (31) | 77 (28) |
| Batches | 20 | 22 |
| Fundstellen | 810 | 954 |
| Abweichungen vom Bezug der Teile | 43 | 47 |

### Nicht geprüft

- Zitate, Seiten, Empfehlungsnummern, Grade, Evidenzlevel, Feldnummern, Kennzahlen und Standardziele wurden in diesem Schritt nicht erneut gegen die Quellen gelesen; sie stammen aus den gegengeprüften Teilen.
- Die Pflicht-Einstufung beruht bei Teil 04 auf Wiedergaben in eigenen Worten. Ob die Wortsuche bei Teil 01 bis 03 alle Dokumentationsforderungen in Hintergrundtexten erfasst hat, ist nur für die Kandidaten geprüft, deren Priorität sich geändert hat.
- Die neuen Einträge aus 07 und 08 haben keinen eigenen Lauf von `scripts/check-duplicates.py` in diesem Schritt; die Teile haben ihn gemacht.
- Die Nummern in der Spalte „Nr“ sind neu vergeben; die Nummern der ersten Fassung gelten nicht mehr.

## Gegenprüfung der ersten Fassung (2026-12-03, unverändert)

Der folgende Abschnitt ist der Bericht der Gegenprüfung vom 2026-12-03 in der damaligen Form. Nummern, Zahlen und Batches beziehen sich auf die erste Fassung (Teile 01 bis 06, 267 Kandidaten).


Gegenprüfung am 2026-12-03 durch einen zweiten KI-Lauf (Claude Code, Fable 5.2). Keine Person hat das Ergebnis bisher geprüft. Geprüft wurden diese Übersicht und `kandidaten.json` in der Autorfassung (218 Kandidaten aus den Teilen 01 bis 05).

#### Geprüft ohne Befund

- **Zahlen:** Alle Zahlen der Kurzfassung der Autorfassung stimmten mit `kandidaten.json` überein (218 Kandidaten; 135 neu, 65 ergänzt, 18 vorhanden; A 122, B 77, C 19; Phasen, Abschnitte, Batches, 66 Zusammenführungen aus 175 Kandidaten, 45 sensible, 35 Abweichungen, 55 A-Kandidaten mit QI-, Template- oder Gesetzesfundstelle). Auch jede Tabellenzeile stimmte mit dem JSON-Eintrag überein.
- **Vollständigkeit der Teile 01 bis 05:** Jeder der 327 Kandidaten steht genau einmal in `merged_from`, mit richtigem Namen, Bezug, Priorität und Abschnitt. Alle 643 Fundstellen und alle Standardziele sind unverändert übernommen (Vergleich je Kandidat).
- **Ziele von „ergänzt“ und „vorhanden“:** Jedes genannte Ziel gibt es im Bestand (`catalog/data-dictionary.csv`) oder unter den 53 Entwürfen.
- **„neu“ gegen Bestand und Entwürfe:** Textsuche in den 112 Element-Dateien und den 53 Entwürfen nach den Themen der neuen Kandidaten, dazu ein Vergleich von Namen und Bezeichnungen. Außer den zwei korrigierten Fällen (unten Nr. 2 und 3) fand sich kein neuer Kandidat, der in Wahrheit vorhanden ist. Mehrere Bestandselemente vermerken selbst, dass ein eigenes Element fehlt (Fremdeinschätzung der Atemnot in `dyspneaIntensityNrs`, Suizidalität in `wishToDie`, Arbeitsanamnese in `patientContactMasterData`).
- **Zusammenführungen:** Alle 66 Gruppen nach Namen und Bezeichnung durchgesehen, die auffälligen mit Definition und Hinweis. Wo eine Gruppe Verschiedenes zusammenführt (z. B. die PET/CT zur Bestrahlungsplanung in `stagingPetCt`), steht das in `notes`. Ein Namens- und Bezeichnungsvergleich aller Kandidaten fand kein Paar, das zu Unrecht getrennt blieb.
- **Priorität A:** Jeder A-Kandidat hat mindestens eine Fundstelle der Arten QI, Rechtsnorm, Template, Empfehlungsgrad A, konsensbasierte Empfehlung oder Statement, oder eine ausdrückliche Dokumentationsforderung im Hintergrundtext (`distantMetastasisSite`). Kein A-Kandidat stützt sich nur auf Onkopedia oder nur auf ein ausgesetztes Kapitel. Keine Herabstufung. Bei den A-Kandidaten aus Teil 04 ließ sich die Stärke der Empfehlung („soll“) nur an der Wiedergabe prüfen; bei `pdl1ImmuneCellScore`, `tumorExtentAndPleuralInvasion` und `screeningCaseConference` zeigt das Zitat nur einen Ausschnitt ohne das Verb. Nach dem Einarbeiten von Teil 06 gilt dasselbe; bei `structuredScreeningReport` (vorhanden) ist die stärkste Fundstelle eine Soll-Vorschrift der Richtlinie. Ob die weite Lesart gilt, bleibt Entscheidung 11.
- **Batches:** Keiner hat mehr als 15 Kandidaten; die Zuschnitte sind fachlich zusammenhängend. Einzelne Kandidaten passen nur lose zum Thema ihres Batches (z. B. `performanceStatusLimitationCause` und `certifiedCentreCare` in Batch 1); umgebaut wurde nichts.
- **BPMN:** Aufgabenzahlen, Modellnamen und die Angaben zu den Branch-Modellen stimmen mit `04-bpmn-bezug.md` überein. Eine Angabe ist berichtigt (unten Nr. 6).
- **Personenbezug und Pfade:** In den 14 Dateien des Ordners stehen keine Namen von Personen, keine E-Mail-Adressen, keine lokalen Pfade und keine Nutzernamen (Mustersuche).
- **Versionen:** Die Herausgeberseiten wurden am 2026-12-03 erneut abgerufen (siehe Tabelle „Quellen und aktuelle Fassungen“). Kein Unterschied zum Katalog. Offen blieb nur der Monat der Leitlinie Supportive Therapie 2.1.

#### Geändert

| Nr | Was | Vorher | Nachher | Grund |
|--:|---|---|---|---|
| 1 | Teil 06 (Früherkennung) eingearbeitet | nicht einbezogen (65 Kandidaten, 167 Fundstellen) | 16 Kandidaten in gleichnamige vorhandene Kandidaten eingearbeitet, 49 als eigene Kandidaten aufgenommen | Die Datei lag im Ordner; der Auftrag der Maintainer:in nennt die Früherkennungsverordnung ausdrücklich. In der Autorfassung kamen 32 der 53 Entwürfe nicht vor; jetzt sind alle 53 abgeglichen. |
| 2 | `tissueSamplingProcedure` | ergänzt `invasiveWorkupProcedure` (Entwurf), Phase `diagnostics` | neu · G1 | Der Entwurf gilt laut Definition nur nach einem Screening-Befund, `bronchoscopyFollowUp` nur für die Nachsorge. Phase und Batch widersprachen dem Bezug (Regel der Lesehilfe: Phase des Bezugselements). |
| 3 | `lastTumorSpecificTherapyDate` | neu, Phase `palliative` | ergänzt `cancerTreatmentHistory` · G2, Phase `primarycare` | In Wahrheit vorhanden als Teilangabe: `cancerTreatmentHistory` verlangt den Zeitraum jeder Behandlung und ist auf Beginn und Ende im oBDS abgebildet. Gleiche Regel wie bei `localTherapyCompletionDate`. |
| 4 | Sieben Screening-Entwürfe mit Änderungsbedarf | vorhanden (drei in der Autorfassung: `lungRadsCategory`, `noduleMalignancyProbability`, `clarificationReferral`; vier in Teil 06: `recommendedManagement`, `incidentalFinding`, `screeningResultCategory`, `abnormalResultDiscussion`) | ergänzt (Entwurf), Batch 19 | Teil 06 nennt für sie eine neue Fassung eines zitierten Standards (ACR Lung-RADS v2026) oder ein fehlendes Merkmal. „Nichts zu tun“ traf nicht zu. |
| 5 | Batches | 18 Batches, 200 Kandidaten | 20 Batches, 219 Kandidaten; Batch 19 (12 Ergänzungen) und Batch 20 (7 neue) für Teil 06; Reihenfolge in Batch 14 angepasst | Folge aus Nr. 1, 3 und 4. Die Nummern der Batches 1 bis 18 bleiben. |
| 6 | BPMN-Tabelle, Zeile `rehabilitation` | „kein Modell“ | kein eigenes Modell; Aufgabe „Rehabilitation (optional)“ im übergreifenden Modell | Das Inventar in `04-bpmn-bezug.md` führt diese Aufgabe. |
| 7 | Priorität und Sensibilität durch Teil 06 | `ldctExamination` B, `justifyingIndication` B; 9 Kandidaten „nicht sensibel“ | `ldctExamination` A, `justifyingIndication` A; sensibel: `eligibilityCheckResult`, `medicalSuitabilityProfile`, `pulmonaryNoduleFinding`, `clarificationReferral`, `lungRadsCategory`, `noduleMalignancyProbability`, `screeningCaseConference`, `tobaccoCessationOfferScreening`, `workupOutcome` | Regel der Übersicht: höchste Priorität der Teile; sensibel, wenn ein Teil es so einstuft. Teil 06 belegt beide mit Muss-Vorschriften. |
| 8 | Entscheidungen | 11 Fragen | 13 Fragen; Zahlen in den Fragen 1, 2, 4, 5 und 11 neu berechnet | Neu: Frage 12 (neue Kandidaten aus Teil 06, davon 6 im Oktober 2026 verworfen) und Frage 13 (ACR Lung-RADS v2026). |
| 9 | Hinweise in `notes` | – | Zusätze bei `treatmentInformedConsent`, `diagnosticReferenceLevelExceedance`, `ecogPerformanceStatus`, `diagnosisConfirmationMethod` | Querverweise auf Teil 06 und auf Entscheidung 4. |
| 10 | Dubletten-Skript | 135 neue geprüft | für acht Kandidaten nachgeholt, alle „eigenständig“ | `tissueSamplingProcedure` und die sieben neuen aus Teil 06 waren nicht geprüft. |
| 11 | Quellentabelle | 10 Zeilen, 643 Fundstellen | 22 Zeilen, 810 Fundstellen; Angaben der Herausgeberseiten ergänzt | Quellen aus Teil 06; eigener Abruf der Gegenprüfung. |
| 12 | Spalte „Quellen“ bei `presentingSymptom` | „Onk NSCLC:“ ohne Angabe | „Onk NSCLC: Kap. 4“ | Die Kapitelangabe fehlte in der Tabelle; im JSON stand sie. |

#### Kennzahlen vorher und nachher

| Kennzahl | Autorfassung (01–05) | nach der Gegenprüfung (01–06) |
|---|--:|--:|
| Kandidaten der Teile | 327 | 392 |
| Kandidaten nach Zusammenführung | 218 | 267 |
| neu | 135 | 142 |
| ergänzt | 65 | 77 |
| vorhanden | 18 | 48 |
| Priorität A / B / C | 122 / 77 / 19 | 147 / 93 / 27 |
| neu: A / B / C | 72 / 52 / 11 | 74 / 56 / 12 |
| neu nach Phase: `diagnostics` / `treatment` / `screening` | 41 / 44 / 0 | 42 / 44 / 7 |
| neu nach Phase: `palliative` / `surveillance` / `followup` | 42 / 6 / 2 | 41 / 6 / 2 |
| Marker G1 (neu) / G2 (ergänzt) | 14 / 15 | 15 / 16 |
| Spanne für „neu“ je nach G1 und G2 | 121 bis 150 | 127 bis 158 |
| sensibel (davon neu) | 45 (27) | 77 (31) |
| Batches | 18 | 20 |
| Fundstellen | 643 | 810 |
| Abweichungen vom Bezug der Teile | 35 | 43 |

Von den 218 Kandidaten aus den Teilen 01 bis 05 sind nach der Gegenprüfung 135 neu (A 72, B 52, C 11), 68 ergänzt und 15 vorhanden.

#### Nicht geprüft

- Zitate, Seiten, Empfehlungsnummern, Grade, Evidenzlevel und Standardziele der Teile wurden auch in dieser Gegenprüfung nicht erneut gegen die Quellen gelesen. Für die Teile 04 und 06 steht eine eigene Gegenprüfung aus.
- Die Inhalte von ACR Lung-RADS v2026 hat die Gegenprüfung nicht gelesen; bestätigt ist nur die Veröffentlichung.
- Die Einstufung der sieben Entwürfe als „ergänzt“ (Nr. 4) beruht auf den Hinweisen von Teil 06, nicht auf einem eigenen Vergleich der Entwurfsdateien mit den Quellen.
- Die Gegenprüfung hat selbst keine Fundstellen, Zitate, Nummern oder Codes hinzugefügt oder verändert; alle stammen aus den Teilen 01 bis 06.

## Änderungen der Gegenprüfung

Gegenprüfung der Aktualisierung am 2026-12-04 durch einen zweiten KI-Lauf (Claude Code, Opus 5.5). Keine Person hat das Ergebnis bisher geprüft. Geprüft wurden diese Übersicht und `kandidaten.json` in der Fassung der Aktualisierung, per Skript und durch Lesen. Vergleichsgrundlage: die acht Teildateien (.json und .md), `catalog/data-dictionary.csv` (112 Elemente), die Element-Dateien in `elements/` und die 53 Entwürfe auf dem Branch `feat/screening-episode-preparation` (nur gelesen). Im Repo wurden nur diese beiden Dateien geändert. Kurzfassung, Tabellen und Batches oben zeigen den Stand nach der Gegenprüfung; die Abschnitte „Aktualisierung 2026-12-04“ und „Gegenprüfung der ersten Fassung“ bleiben als Bericht stehen.

### Geprüft ohne Befund

- **Zahlen:** Alle Zahlen der Kurzfassung, der Abschnitts-, Phasen-, Prioritäts-, BPMN- und Batch-Tabellen stimmten in der Fassung der Aktualisierung mit `kandidaten.json` überein (295 Kandidaten, 954 Fundstellen, 77 sensibel, 90 Zusammenführungen aus 246 Kandidaten, G1 13, G2 18). Jede der 295 Tabellenzeilen stimmte mit ihrem JSON-Eintrag überein (Name, Bezeichnung, Abschnitt, Phase, Priorität, Pflicht, Bezug, Nr).
- **Vollständigkeit:** Jeder der 451 Kandidaten der acht Teile steht genau einmal in `merged_from`, mit dem Namen aus der Teildatei. Kein Kandidat fehlt. Anteil von 07 und 08 (17 und 16 eigene Einträge, 29 und 2 eingegangen, 27 gleichnamige) bestätigt.
- **Zusammenführungen:** Die 27 gleichnamigen Kandidaten aus Teil 07 und `vitalStatus` aus Teil 08 gehören fachlich zusammen. Die drei Zusammenlegungen mit anderem Namen (`centreCaseStatus`, `pathologyReportDate`, `surgicalComplicationGradeClavienDindo`) sind vertretbar, aber Definition bzw. Werteliste nannten den eingebrachten Inhalt nicht (unten Nr. 6 und 7).
- **Ziele von „ergänzt“ und „vorhanden“:** Jedes Ziel gibt es im Bestand oder unter den Entwürfen. Die vorgeschlagene Phase ist in allen Fällen die Phase des Bezugselements.
- **„neu“ gegen Bestand und Entwürfe:** Kein Name gleicht einem Element oder Entwurf (auch ohne Groß-/Kleinschreibung). Alle 159 Definitionen gegen die 112 Bestandsdefinitionen und die 53 Entwürfe gelesen. Ein Fall berichtigt (Nr. 4). Nah, aber eigenständig, und in `notes` schon vermerkt: `diagnosisCommunication` und `illnessDisclosureStatus`; `incurableDiseaseStatus` und `treatmentIntent`; `dischargeConversation` und `dischargeOrVisitReport`; `occupationalHistory` und `patientContactMasterData`; `screeningImageDataTransfer` und `secondReadingRequest` bzw. `priorScreeningImagesAvailability` (Entwürfe); `fatigueIntensity` und `patientReportedSymptomWeb`.
- **Pflicht:** Für alle 125 Kandidaten mit `duty` = true die Fundstellen gelesen. QI, Pathologie-Template, oBDS-Pflichtfeld, Rechtsnorm, DKG-Kennzahl und DKG-Anforderung mit „muss“ bzw. „ist zu dokumentieren“ tragen die Pflicht. Bei den Kandidaten, deren Pflicht nur auf einer Empfehlung oder einem Hintergrundtext beruht, waren drei falsch eingestuft (Nr. 1 bis 3). Gegenrichtung: 16 Kandidaten ohne Pflicht, deren Fundstellen Wörter wie „dokumentieren“, „Kennzahl“, „QI“ oder „Muss-Vorschrift“ enthalten, durchgesehen; alle sind nach der Regel richtig (Kann-Empfehlung, Onkopedia, DKG „sollte“, BfS, ausgesetztes Kapitel, Instrumentenliste eines QI, Gerätevorgabe der Verordnung, Pflicht zur Überlassung statt zur Dokumentation).
- **Batches:** Kein Batch hat mehr als 15 Kandidaten (nach der Gegenprüfung höchstens 15). Die Zuschnitte sind fachlich zusammenhängend; Batch 21 mischt `diagnostics` und `treatment`, passt aber zum Thema Registerprozess.
- **Quellentabelle:** Fassungen und Spalte „Fundstellen hier“ gegen die Teildateien und das Feld `references` geprüft (954 Fundstellen, alle einer Zeile zugeordnet). Zwei Zeilen ergänzt (Nr. 11). Die offene BfS-Berichtsnummer (34/21 oder 35/21) steht so auch in Teil 06.
- **Personenbezug und Pfade:** Mustersuche in allen 18 Dateien des Ordners: keine E-Mail-Adressen, keine lokalen Pfade, keine Nutzernamen; Personennamen nur als Autor:innen zitierter Veröffentlichungen.

### Geändert

| Nr | Was | Vorher | Nachher | Grund |
|--:|---|---|---|---|
| 1 | `immunotherapyBaselineAssessment` | A, Pflicht ja (in der Aktualisierung von B gestiegen) | B, Pflicht nein | Empf. 13.1 (S3 Supp) ist eine Sollte-Empfehlung, Ausgangsbefunde zu erheben, also Untersuchungen durchzuführen. Keine Dokumentationsforderung. |
| 2 | `occupationalHistory` | A, Pflicht ja (von Hand gesetzt) | B, Pflicht nein | Empf. 3.1 verlangt, Risikofaktoren zu erfragen und eine Arbeitsanamnese zu erheben, nicht sie zu dokumentieren. Gleiche Einstufung wie `familyHistoryOfCancer` und `occupationalCarcinogenExposure` aus derselben Empfehlung. |
| 3 | `psychiatricHistory` | A, Pflicht ja | B, Pflicht nein | Empf. 17.1 (S3 Pall) laut Wiedergabe: Anamnese „erheben“; Teil 04 gibt dieselbe Empfehlung bei `anxietyHadsScore` als „wird … gefragt“ wieder. Erfragen ist nach der Lesehilfe keine Pflicht. |
| 4 | `psychoOncologicalDiagnosticInterview` | neu, Phase `treatment` | ergänzt `psychoOncologyContact`, Phase `primarycare` | Das Bestandselement führt durchgeführte psychoonkologische Gespräche, auch außerhalb des Zentrums; das diagnostische Gespräch ist eine Art davon. Gleiche Einstufung wie die zwei anderen Kandidaten zu `psychoOncologyContact` in Batch 10. |
| 5 | `treatmentDecisionDocumentation` | vorhanden, kein Batch | ergänzt, Batch 11 | Empf. 21.4 und 21.40 sind im Element nicht zitiert (Textsuche in der YAML-Datei). Nach der Lesehilfe ist das eine Ergänzung, wie bei `recistResponse` und `adverseEventCtcaeGrade`. |
| 6 | `certifiedCentreCare` | Definition nur „Zugang“ zu einem interdisziplinären Konzept | Definition und Werteliste mit Zentrumsfall/Primärfall nach oBDS-Feld 2.1 | Die Priorität A stützt sich auf den Primärfall (DKG-Kennzahl 1a) aus `centreCaseStatus`; die Definition muss ihn nennen. |
| 7 | `structuredPathologyReport`, `postoperativeComplication` | Werteliste ohne den eingebrachten Inhalt | Befunddatum bzw. Clavien-Dindo als zu prüfende Werteliste ergänzt | Folge der Zusammenlegung mit `pathologyReportDate` bzw. `surgicalComplicationGradeClavienDindo`. |
| 8 | `duty_basis` bei `ecogPerformanceStatus`, `baselineLaboratoryPanel` | mit St. 9.2 („erhoben“) | ohne St. 9.2 | Folge von Nr. 1 bis 3; die Pflicht bleibt über QI, oBDS, Kennzahl bzw. Empf. 8.34 („erfasst“). |
| 9 | `notes` bei 5 Kandidaten aus Teil 06 | „Teil 06 Nr. 61 … 65“ | mit Hinweis auf die jetzige Nummer (56 bis 60) | Teil 06 hat nach seiner Gegenprüfung 60 statt 65 Kandidaten. |
| 10 | Lesehilfe, Offene Punkte, Entscheidung 11 | „Erheben“ zählte als Pflicht (nur unter „Offene Punkte“); BfS nicht genannt | „Erheben“ und BfS ausdrücklich unter „Keine Pflicht“; Entscheidung 11 mit Option c und dem Hinweis zu „sollte“ | Regel an einer Stelle eindeutig; die Lesehilfe nannte „Erheben“ nicht. |
| 11 | Quellentabelle | IASLC-Zeile ohne die zitierte Arbeit; ERS ohne Screening-Papiere | IASLC-Vorschläge J Thorac Oncol 2024;19(5) und (7) genannt; ERS Technical Standard 2023 und ESR/ERS 2020 ergänzt | Angaben aus Teil 08. |
| 12 | Tabellen, Batch-Texte, Nr | Zahlen der Aktualisierung | neu berechnet; Zeilen in Batch 4, 8, 11, 13 nach Priorität umsortiert, Nr ab 46 neu vergeben; zwei Zeilen in „Wo der Bezug von den Teilen abweicht“ | Folge von Nr. 1 bis 5. `kandidaten.json` steht in derselben Reihenfolge. |

### Kennzahlen vorher und nachher

| Kennzahl | Aktualisierung | nach der Gegenprüfung |
|---|--:|--:|
| neu / ergänzt / vorhanden | 159 / 88 / 48 | 158 / 90 / 47 |
| Priorität A / B / C | 125 / 137 / 33 | 122 / 140 / 33 |
| neu: A / B / C | 56 / 88 / 15 | 54 / 89 / 15 |
| mit Dokumentationspflicht | 125 | 122 |
| neu nach Phase: `diagnostics` / `treatment` / `screening` | 51 / 52 / 3 | 51 / 51 / 3 |
| neu nach Phase: `palliative` / `surveillance` / `followup` | 44 / 6 / 3 | 44 / 6 / 3 |
| ergänzt nach Phase: `primarycare` / `palliative` | 30 / 15 | 31 / 16 |
| gegenüber der ersten Fassung: A → B / B → A | 40 / 8 | 42 / 7 |
| Spanne für „neu“ je nach G1 und G2 | 146 bis 177 | 145 bis 176 |
| „neu“ bei Entscheidung 12 a) | 157 | 156 |
| sensibel (davon neu) | 77 (28) | 77 (27) |
| Kandidaten in Batches | 247 | 248 |
| Abweichungen vom Bezug der Teile | 47 | 49 |
| Fundstellen | 954 | 954 |

### Nicht geprüft und offen

- Die Quellen wurden nicht erneut abgerufen. Zitate, Seiten, Grade, Feldnummern und Kennzahlen sind nur gegen die Teildateien geprüft, nicht gegen die Quellen.
- Die Pflicht-Einstufung der Kandidaten aus Teil 04 beruht weiter auf Wiedergaben. Grenzfälle für die Maintainer:in: `anxietyHadsScore` (A nur über „erfasst das Team“ in Empf. 17.4), `incidentalFinding` (B, obwohl das BfS „sind zu dokumentieren“ schreibt), `malnutritionScreening` (B, DKG „sollte … erfasst werden“). Zählt die Maintainer:in „Erheben“ als Pflicht, kehren Nr. 1 bis 3 zu A zurück.
- „Vorhanden“ ist nur bei den 7 Bestandselementen gegen die YAML-Dateien geprüft, nicht bei den 40 Entwürfen.
- Kein eigener Lauf von `scripts/check-duplicates.py` in dieser Gegenprüfung.
- Ein Audit-Eintrag in `docs/audit-log.md` ist nicht geschrieben (Auftrag: nur diese beiden Dateien).
