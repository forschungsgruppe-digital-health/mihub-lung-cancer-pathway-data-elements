# Nachprüfung der Nachsorge-Elemente gegen S3, Onkopedia, S3 Tabak und DKG (2026-12-20)

Geprüft wurden die 34 Nachsorge-Elemente und die noch nicht freigegebenen Entwürfe der Quellen-Extraktion, soweit sie die Nachsorge betreffen. KI-Prüfung mit KI-Gegenprüfung (Claude Code, Opus 5.5); **klinisch nicht reviewt**. Die Maintainer:in hat am 2026-12-20 über jede Änderung einzeln entschieden (Abschnitt 0).

**Quellen:** S3-LL Lungenkarzinom 5.1 (07/2026) · Onkopedia NSCLC (04/2025) und SCLC (08/2026) · S3-LL Rauchen und Tabakabhängigkeit 3.1 (Gültigkeit bis 31.12.2025 abgelaufen, laut AWMF-Register in Überarbeitung, Abruf 2026-12-20) · DKG-Erhebungsbogen Lungenkrebszentren K1 (11.12.2026) und Datenblatt K1.1 (Datei vom 15.12.2026, im Folgenden „K1-1“), beide für das Auditjahr 2027.

**Lesehilfe:** Dateinamen mit Zeilenangaben (z. B. „s3-lungenkarzinom-5.1.txt Z. 25463“) meinen Textfassungen der Quellen, die aus urheberrechtlichen Gründen nicht im Repo liegen; maßgeblich sind Kapitel, Empfehlung und Seite. Zeilenangaben zu YAML-Dateien gelten für den Stand vor den Änderungen. „Ergänzungskopie“ und „Entwurf“ meinen Dateien unter `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/`. Kürzel wie „dkg-01“ sind die Nummern der Befunde.

**Nicht geprüft:** S3-LL Psychoonkologie, S3-LL Supportive Therapie, G-BA KFE-RL, OCP Lung, AG LONKO und die Fragen und Antworten der DKG zum Datenblatt.

## 0 Entscheidungen und Umsetzung

46 Befunde an 20 Elementen; dazu Hinweise aus der Gegenprüfung (Abschnitt 5). Vorgelegt wurden 24 Elemente, alle 24 wurden einzeln freigegeben und umgesetzt. Keine Änderung ist brechend (howto §C); IDs und Versionsnummern bleiben gleich.

| Nr. | Element | Änderung | weiter offen |
| --- | --- | --- | --- |
| 1 | `recurrenceOrSecondPrimary` | Kardinalität 0..1 → 0..* mit Datum je Ereignis; Zweitkarzinom jeder Entität mit Verweis auf `cancerDiagnosis`; S3-Fundstelle in Empfehlung (EK) und Hintergrundtext geteilt; DKG-EB 10.6.1 und 10.3.2 neu | Aufteilung in eigene Elemente und Lokalisation (Issue #31); eigener Wert für das regionäre Lymphknotenrezidiv; Zählregeln der DKG-Kennzahlen 1b/1c nicht aufgenommen |
| 2 | `postTherapyComplication` | Definition um bleibende oder anhaltende Toxizitäten der Systemtherapie erweitert und gegen irAE und CTCAE-Ereignisse abgegrenzt; Code 767659008 neu; Onkopedia-Fundstellen ergänzt, 6–24 Monate neutral gefasst | Ototoxizität (275482009) und Nierenschaden (53556002) als Werte; Zuordnung zur auslösenden Therapie (Issue #29) |
| 3 | `brainMriHighRisk` | Label „Schädel-MRT in der Nachsorge“; anlassbezogene MRT (Verdacht; SCLC LD vor Resektion des Primärtumors) in Definition und Trigger; S3 Empf. 9.37 neu | Raster für Mischtumoren und SCLC mit PCI; Zuständigkeit für die MRT nach alleiniger Radiochirurgie |
| 4 | `tobaccoCessationCounselling` | Trigger um Folgekontakte nach Rauchstopp erweitert; Bupropion mit Code 719509001; Statusregel angeboten/durchgeführt/abgelehnt (Festlegung des Projekts); 3 Fundstellen neu, Seiten ergänzt | Motivational Interviewing als Wert; eigenes Element für die Phase `treatment` |
| 5 | `curativeTreatmentModality` | Wert 1255831008 (zielgerichtete Therapie) nur als Komponente neben lokaler Therapie; S3 Empf. 8.21, 8.46–8.48 und 8.69 neu | Zählt eine noch laufende Systemtherapie zur abgeschlossenen kurativen Therapie? |
| 6 | `curativeRecurrencePotential` | Kardinalität 0..1 → 0..* (eine Einschätzung je Ereignis); Rezidivdiagnostik schon bei Verdacht; 6–8 Wochen nur Onkopedia NSCLC Kap. 8.1; Fundstelle „Text nach Tab. 9“ | 6–8-Wochen-Intervall klinisch klären (bestand schon) |
| 7 | `distressThermometerScore` | Kardinalität 0..1 → 0..*; Visitenraster als Festlegung des Projekts gekennzeichnet | Bezugsrahmen der Kardinalität (katalogweit, §17.3) |
| 8 | `ecogPerformanceStatus` | Kardinalität 0..1 → 0..*; LOINC-Antwortcodes LA9622-7 „Fully active, able to carry on all pre-disease performance without restriction“ bis LA9626-8 „Completely disabled. Cannot carry on any selfcare. Totally confined to bed or chair“ berichtigt | Datentyp gegenüber dem MII-Profil (bestand schon) |
| 9 | `smokingStatus` | Definition: „ehemals“ gilt zum Zeitpunkt der Erhebung; DKG-EB 2.1.2 neu | Konsummenge und -zeiten; Produktart des Tabakrauchens |
| 10 | `petCtFollowUp` | Trigger und Definition: PET-CT vor Resektion des persistierenden oder progredienten Primärtumors (SCLC LD); Fundstellen berichtigt; Verweis `dependsOn` auf `curativeRecurrencePotential` entfernt, weil das PET-CT schon bei Rezidivverdacht und damit vor der Einschätzung liegt | – |
| 11 | `ctThoraxScan` | Trigger nach dem Wortlaut von S3 Empf. 16.6; „einmalig“ entfernt | – |
| 12 | `prophylacticCranialIrradiationStatus` | Trigger: Einteilung VLD/LD und PCI nach operierter LD; S3 Empf. 9.11 neu; Empf. 9.26 auf S. 443 berichtigt; S3-Aussage zur MRT nach PCI ergänzt | T1–2 N1 (Stadium IIB): VLD oder LD? |
| 13 | `rehabilitationMeasure` | Trigger: Operation, Strahlentherapie, medikamentöse Tumortherapie, auch kombiniert | – |
| 14 | `pulmonaryFunctionTest` | „(6–24 Monate)“ als Ende des Pneumonitis-Risikos aus der Frequenz gestrichen | – |
| 15 | `laboratoryTestFollowUp` | Hinweis und Fundstelle: Tumormarker auch in der Rezidivdiagnostik nicht routinemäßig (S3 Kap. 6.2, S. 113) | – |
| 16 | `brainMriFinding` | gebündelte S3-Fundstelle geteilt: Empf. 9.26 (A, LoE 2) als eigene Referenz | – |
| 17 | `dlcoPercentPredicted` | Fundstelle Onkopedia NSCLC Kap. 6.2.2.1 neutral gefasst | – |
| 18 | `psychoOncologyReferral` | Geltungsbereich von S3 Empf. 8.77 ergänzt | – |
| 19 | `ctThoraxFinding` | nur offener Punkt | Befund vor Durvalumab ohne Wert für lokale Progression (Entscheidung D43) |
| 20 | `brainMetastasisRiskProfile` | nur offener Punkt | kleinzellige Karzinome und Mischtumoren bei tumor_entity NSCLC |
| 21 | `firstFollowUpVisitDate` | nur offener Punkt | Bezugsdatum der 8-Wochen-Frist |
| 22 | `rehabilitationAndSocialCounselling` | nur offener Punkt | Rehabilitations-Information vor Therapieende; Sozialdienstberatung bei Rezidiv (Kennzahl 6) |
| 23 | `ecogPerformanceStatusSurveillance` | LOINC-Antwortcodes in der Mapping-Notiz berichtigt | – |
| 24 | `laboratoryResultsReport` | Hinweis: Tumormarker auch in der Rezidivdiagnostik nicht empfohlen | – |

Ohne Änderung: `structuredFollowUpPlan` (Befund dkg-17 betrifft nur einen Rückverweis, sobald der Entwurf `dischargeConversation` übernommen ist). Abschnitte 2 und 3 sind nicht entschieden: Für die Lücken gibt es zum Teil Entwürfe, die mit der Quellen-Extraktion vorgelegt werden.

## 1 Befunde an bestehenden Nachsorge-Elementen

### brainMriFinding (s3-bildgebung-plan-09)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Eine einzige S3-Referenz bündelt Empfehlungen verschiedener Grade und trägt EK / n/a. Das erste Zitat stammt aber aus Empf. 9.26 (Grad A, LoE 2). Die in section zuerst genannte Empf. 16.8 (EK, S. 498) fehlt dagegen in locator und quote.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 25463-25480, Empf. 9.26 (A, LoE 2, Konsens), S. 443; Z. 28661-28669, Empf. 16.8 (EK, Starker Konsens), S. 498
- **Vorschlag der Prüfung:** Empf. 9.26 als eigene Referenz führen (A, LoE 2, S. 443), wie in brainMriUnderTherapy. In der verbleibenden EK-Referenz Empf. 16.8, S. 498 im Fundort und mit Kurzzitat ergänzen. Die Ergänzungskopie ebenso anpassen.
- **Gegenprüfung im Wortlaut:** Das erste Zitat stammt aus Empf. 9.26 (A, LoE 2, Konsens, S. 443; Z. 25463-25479), die Referenz trägt EK und n/a. Empf. 16.8 (EK, S. 498) steht zuerst in der section, fehlt aber in locator und quote (YAML Z. 104-117). Der richtige Grad von 9.26 ist in section und locator genannt, der Fehler betrifft also nur die strukturierten Felder und den Fundort. Die Ergänzungskopie ändert daran nichts.

### brainMriHighRisk (s3-bildgebung-plan-02)

- **Schwere:** mittel · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Eine Schädel-MRT wegen neurologischer Symptome in der kurativen Nachsorge ist bei Standardrisiko nicht erfassbar. brainMriHighRisk gilt nur bei erhöhtem Risiko, brainMriUnderTherapy nur im Stadium IV unter bzw. nach Systemtherapie. S3 Tab. 44 nennt die MRT bei Hirnmetastasen ohne Beschränkung auf Hochrisiko. Kap. 16.3.4 rät nur bei klinisch unauffälligen Patient:innen ohne Risikoindikation vom Screening ab. Auch brainMriFinding hat dann keine zugehörige Prozedur.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 28737, Tab. 44, S. 499; Z. 28540-28543, Kap. 16.3.4, S. 496; ergänzend Z. 7489-7492, Kap. 6.3.2.4, S. 127 (MRT soll bei symptomatischen Patienten; Staging-Kontext)
- **Vorschlag der Prüfung:** Trigger und Definition um „klinischer Verdacht auf Hirnmetastasen (ad-hoc, unabhängig vom Risikoprofil; S3 Tab. 44)“ erweitern und das Label neutraler fassen (z. B. „Schädel-MRT in der Nachsorge“). Alternativ im Element festhalten, wo die symptomgetriggerte MRT erfasst wird.
- **Gegenprüfung im Wortlaut:** Definition und Trigger von brainMriHighRisk verlangen erhöhtes Risiko bzw. SCLC LD ohne PCI. brainMriUnderTherapy gilt laut Definition nur im Stadium IV unter bzw. nach Systemtherapie; stagingBrainImaging (Entwurf) nur im Staging bei Erstdiagnose. Tab. 44 (Z. 28737) nennt die MRT bei Hirnmetastasen ohne Risikobeschränkung, Kap. 16.3.4 (Z. 28540-28543) rät nur bei klinisch unauffälligen Patient:innen ab. brainMriFinding verweist nur auf die beiden genannten Prozeduren. Kein issue, kein Entwurf, keine Entscheidung gefunden.

### brainMriHighRisk (onkopedia-03)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Die anlassbezogene MRT Schädel vor Resektion eines persistierenden oder wieder progredienten Primärtumors nach Radiochemotherapie (SCLC LD) ist in keinem Trigger abgebildet. brainMriHighRisk kennt nur die Routine-Raster, stagingBrainImaging gilt nur vor der Ersttherapie, brainMriUnderTherapy nur für das fortgeschrittene Stadium. petCtFollowUp nennt die MRT nur in der Fundstelle.
- **Fundstelle:** onkopedia-sclc.txt Z. 457 (Kap. 6.1.2.1)
- **Vorschlag der Prüfung:** Trigger ergänzen: SCLC LD, ad hoc vor Resektion des persistierenden oder progredienten Primärtumors nach Radiochemotherapie (Onkopedia SCLC Kap. 6.1.2.1).
- **Gegenprüfung im Wortlaut:** SCLC Z. 457 nennt die MRT Schädel zum Ausschluss einer zerebralen Metastasierung vor der Resektion des persistierenden oder progredienten Primärtumors nach Radiochemotherapie, allerdings nur „im Einzelfall“. Kein Trigger bildet das ab: brainMriHighRisk enthält nur Routineraster, brainMriUnderTherapy nur Stadium IV bzw. ED, der Entwurf stagingBrainImaging „nur Staging vor der Therapie“ und der Entwurf postInductionRestaging nur NSCLC. Ergänzung: Die MRT steht nicht nur in der Fundstelle von petCtFollowUp, sondern korrekt auch in der section von recurrenceOrSecondPrimary. Ein Ad-hoc-Trigger in brainMriHighRisk passt nicht zur jetzigen Definition (MRT bei erhöhtem Risiko); sie müsste mit angepasst werden. Status: neu.

### brainMriHighRisk (onkopedia-04)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** brainMriHighRisk und brainMetastasisRiskProfile führen unter NSCLC auch „kleinzellige Karzinome oder Mischtumoren“ (wörtlich aus Onkopedia NSCLC Kap. 8.1). Für das reine SCLC LD ohne PCI ist das Raster der Tab. 9 im frequency_pattern eindeutig zugeordnet. Unklar ist das Raster nur für Mischtumoren und für SCLC mit PCI; als offenen Punkt zur klinischen Klärung aufnehmen, ohne Festlegung.
- **Fundstelle:** onkopedia-nsclc.txt Z. 942 (Kap. 8.1) gegen onkopedia-sclc.txt Z. 581 (Kap. 10.2, Tab. 9)
- **Vorschlag der Prüfung:** Als offenen Punkt aufnehmen oder klarstellen: Bei SCLC (auch kombiniert) gilt das Raster der Onkopedia SCLC Tab. 9; das 6–9-Monats-Raster gilt für NSCLC. Klinisch bestätigen lassen.
- **Gegenprüfung im Wortlaut:** Die Quellen stimmen (NSCLC Z. 942, SCLC Z. 581). Der behauptete Rasterkonflikt besteht für das reine SCLC LD ohne PCI aber nicht: frequency_pattern ordnet nach Entität zu („NSCLC: Q6-9M-Y1-Y3 · SCLC LD ohne PCI: Q3M-Y1;Q6M-Y2;Q12M-Y3“), und der Trigger trennt ebenso. Offen bleibt, dass unter NSCLC Punkt (b) „kleinzellige Karzinome oder Mischtumoren“ stehen, die keine NSCLC sind. Eine Regel für Mischtumoren und für SCLC mit PCI fehlt. Gleiches gilt für brainMetastasisRiskProfile (tumor_entity nur NSCLC). Der Vorschlag, kombinierte Tumoren der Tab. 9 zuzuordnen, ist nicht belegt: Im Text von Onkopedia SCLC fand ich keine Aussage zu kombinierten Karzinomen. Status: neu.

### brainMriHighRisk (s3-bildgebung-plan-01)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** Für "SCLC LD ohne PCI" nennt das Element aus der S3 nur den ungraduierten Hintergrundtext Kap. 16.3.4. Die graduierte Empf. 9.37 (0, LoE 3, S. 450) fehlt; sie nennt bei > 70 Jahren oder Komorbidität die engmaschige ZNS-MRT als Alternative zur PCI, ohne festes Intervall.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 25872-25887, Empf. 9.37, Kap. 9.7.2, S. 450; ergänzend Z. 28542-28545, Kap. 16.3.4, S. 496 (Risikosituation LD-SCLC)
- **Vorschlag der Prüfung:** Eigene Referenz S3 Empf. 9.37 (0, LoE 3, S. 450) ergänzen. Im Trigger beim Fall „SCLC LD ohne PCI“ nennen: ältere bzw. komorbide Patient:innen, S3 ohne festes Intervall („engmaschig“), Intervall aus Onkopedia SCLC Tab. 9.
- **Gegenprüfung im Wortlaut:** Empf. 9.37 (Grad 0, LoE 3, modifiziert 2026, Starker Konsens, S. 450; Z. 25872-25897) fehlt in brainMriHighRisk tatsächlich. "Nur mit Onkopedia belegt" stimmt aber nicht ganz: Die S3-Referenz des Elements (YAML Z. 74-79) nennt bereits Kap. 16.3.4 mit der Risikosituation LD-SCLC. Das Element hängt zudem per dependsOn an prophylacticCranialIrradiationStatus, das 9.37 vollständig zitiert. Nicht in issues und nicht in einem Entwurf: Status neu.

### brainMriHighRisk (s3-bildgebung-plan-07)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** Nach alleiniger Radiochirurgie limitierter Hirnmetastasen hält der S3-Hintergrundtext (Kap. 8.6.14, S. 398, ohne Grad) eine kraniale MRT alle 2-3 Monate für notwendig. Weder brainMriHighRisk noch brainMriUnderTherapy nennt diesen Fall. Welches der beiden Elemente zuständig ist (OMD-Nachsorge oder Stadium IV), ist festzulegen.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 23331-23335, Kap. 8.6 (Stereotaktische Bestrahlung von Oligometastasen, Hintergrundtext ohne Grad), S. 398; Z. 28284-28291, Empf. 16.1 (OMD), S. 492
- **Vorschlag der Prüfung:** Trigger um „nach alleiniger Radiochirurgie von Hirnmetastasen bei OMD: alle 2-3 Monate, Dauer nicht festgelegt (S3 Kap. 8.6, Hintergrundtext, S. 398)“ ergänzen. Verknüpfung zum Entwurf localAblativeTherapyOfMetastases prüfen.
- **Gegenprüfung im Wortlaut:** Die Textstelle ist vorhanden (Z. 23333-23335, S. 398) und kein Element oder Entwurf nennt das Intervall. Die Kapitelangabe ist aber ungenau: Die Stelle steht in Kap. 8.6.14. Sie spricht von limitierter Hirnmetastasierung nach alleiniger Radiochirurgie (zitierte Studie: maximal 3 Metastasen). Die Zuordnung zur Nachsorge nach Empf. 16.1 (OMD) ist eine Ableitung, keine Aussage der Leitlinie.

### ctThoraxFinding (s3-bildgebung-plan-04)

- **Schwere:** mittel · **Gegenprüfung:** bestätigt · **Status:** durch-entwurf-abgedeckt (entwuerfe/neu/treatment/responseAfterChemoradiotherapy.yaml (Wert Progress = 271299001); Abgrenzung offen in 10-gesamtpruefung/03-offene-punkte.md, D43)
- **Befund:** Das Element gilt „nach jedem CT Thorax in der Nachsorge“, ctThoraxScan schließt das CT nach Empf. 16.6 ein. Die dort gestellte Frage (Ausschluss einer Progression vor Durvalumab, NSCLC III) lässt sich aber nicht beantworten: Es gibt nur stabil, Rezidiv, Metastasierung, Zweitkarzinom und unklar, keinen Wert für lokalen Progress eines Resttumors. Empf. 16.6 ist im Element auch nicht zitiert.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 28619-28630, Empf. 16.6 (A, LoE 2, Starker Konsens, geprüft 2026), S. 497
- **Vorschlag der Prüfung:** Nach D43 vorgehen: Befund vor Durvalumab nur in responseAfterChemoradiotherapy führen und den Trigger von ctThoraxFinding auf die Zeit nach Abschluss der gesamten Therapie begrenzen. Wird D43 anders entschieden, hier einen Wert für Progress ergänzen und Empf. 16.6 zitieren.
- **Gegenprüfung im Wortlaut:** Empf. 16.6 (A, LoE 2, Starker Konsens, S. 497; Z. 28619-28630) stimmt. ctThoraxFinding hat keinen Befundwert für lokalen Progress (LOINC 97509-4 „Cancer disease progression“ ist ein Merkmalscode, kein Antwortwert) und zitiert 16.6 nicht. Status durch-entwurf-abgedeckt trifft zu: D43 empfiehlt, den Befund nur in responseAfterChemoradiotherapy zu führen und den Trigger bei der nächsten Version anzupassen (03-offene-punkte.md Z. 444-451 und 963). D43 ist noch offen. D44 empfiehlt für Progress den Code 419835002 statt 271299001.

### ctThoraxScan (s3-bildgebung-plan-08)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Der Trigger gibt Empf. 16.6 enger und anders wieder als die Leitlinie. Dort steht „nach lokal ablativer Therapie“ des NSCLC im Stadium III, nicht „nach Radiochemotherapie“. Das Wort „einmalig“ (auch in evidence.section) steht nicht in der Empfehlung. Trigger und evidence.section desselben Elements nennen zudem verschiedene Populationen.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 28619-28630, Empf. 16.6 (A, LoE 2, geprüft 2026), S. 497
- **Vorschlag der Prüfung:** Trigger: „nach lokal ablativer Therapie NSCLC Stadium III zum Ausschluss einer Progression vor Durvalumab (S3 Empf. 16.6)“. „einmalig“ streichen oder als Kataloglesart kennzeichnen. Die Eingrenzung auf Radiochemotherapie, falls gewünscht, mit Empf. 8.68 (S. 274) belegen.
- **Gegenprüfung im Wortlaut:** Empf. 16.6 sagt "nach lokal ablativer Therapie" und enthält kein "einmalig" (Z. 28619-28630). Der Trigger (YAML Z. 56-57) schreibt "einmalig nach Radiochemotherapie", die section (Z. 77-78) "einmaliges CT Thorax nach lokal ablativer Therapie". Fachlich ist die Eingrenzung vertretbar, weil Empf. 8.68 Durvalumab nach definitiver Radiochemotherapie vorsieht; sie ist aber nicht belegt. Reine Genauigkeitsfrage.

### curativeRecurrencePotential (onkopedia-08)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Die section der Onkopedia-SCLC-Fundstelle nennt „Tab. 9 Fußnote“; die Aussage zum lokalisierten Rezidiv ist Fließtext nach der Tabelle.
- **Fundstelle:** onkopedia-sclc.txt Z. 583 (Fließtext Kap. 10.2); Z. 582 (Legende)
- **Vorschlag der Prüfung:** Ersetzen durch „Kap. 10.2, Text nach Tab. 9“.
- **Gegenprüfung im Wortlaut:** Gleicher Sachverhalt wie onkopedia-07 (SCLC Z. 582 Legende, Z. 583 Fließtext). Betroffen ist nur die section der Onkopedia-SCLC-Fundstelle; der locator nennt bereits „Absatz nach Tab. 9“. Status: neu.

### curativeRecurrencePotential (onkopedia-11)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** bereits-offener-punkt (issues[0] des Elements (6–8-Wochen-Intervall nur Onkopedia-gestützt))
- **Befund:** Die Definition belegt das 6–8-Wochen-Intervall nur mit „Onkopedia“. Die Aussage steht ausschließlich in Onkopedia NSCLC Kap. 8.1; Onkopedia SCLC Kap. 10.2 nennt kein solches Intervall. Das Element gilt für beide Entitäten. Der offene Punkt 1 verlangt die Kennzeichnung als Einzelaussage, in der Definition fehlt sie noch.
- **Fundstelle:** onkopedia-nsclc.txt Z. 934 (Kap. 8.1); onkopedia-sclc.txt Z. 575–583 (Kap. 10.2, ohne Entsprechung)
- **Vorschlag der Prüfung:** Bis zur klinischen Klärung in der Definition „(nur Onkopedia NSCLC Kap. 8.1)“ schreiben.
- **Gegenprüfung im Wortlaut:** Das 6–8-Wochen-Intervall bei kurativem Potenzial steht nur in Onkopedia NSCLC Kap. 8.1 (Z. 934). Onkopedia SCLC enthält es nicht; die weiteren NSCLC-Treffer (Z. 743, Z. 944) betreffen die palliative Situation. Die Definition schreibt nur „(Onkopedia)“. Der Status bereits-offener-punkt ist richtig: issues[0] verlangt wörtlich, die Aussage bis zur Klärung als Onkopedia-Einzelaussage zu kennzeichnen. followUpInterval nennt die Quelle im Anzeigetext schon vollständig.

### curativeTreatmentModality (s3-bildgebung-plan-03)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Der Wertebereich enthält als systemische Komponenten nur Chemotherapie und Checkpoint-Inhibitoren. Die zielgerichtete Therapie fehlt, obwohl S3 5.1 sie als Teil kurativer Konzepte empfiehlt: Osimertinib adjuvant (Empf. 8.21 B; 8.46 und 8.47 A), Alectinib adjuvant (Empf. 8.48 B) und Osimertinib-Konsolidierung nach Radiochemotherapie im Stadium III (Empf. 8.69 EK). Auch value_set.notes erwähnt sie nicht.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 13180 (Empf. 8.21, S. 223); Z. 14792 und 14812 (Empf. 8.46, 8.47, S. 253); Z. 14837 (Empf. 8.48, S. 254); Z. 16052 (Empf. 8.69, S. 274)
- **Vorschlag der Prüfung:** Wert „zielgerichtete Therapie“ ergänzen (SNOMED-CT-Code am MII TermServ ermitteln) und in value_set.notes wie Chemo- und Immuntherapie nur als Komponente neben einem lokal ablativen Verfahren zulassen. Die Entwürfe systemicTherapySetting und systemicTherapyRegimenTreatment erfassen Stellung bzw. Regime in Phase treatment, schließen aber diese Wertelücke nicht. Die Ergänzungskopie des Elements enthält den Wert ebenfalls nicht.
- **Gegenprüfung im Wortlaut:** Empf. 8.21 (B, S. 223), 8.46 und 8.47 (A, S. 253), 8.48 (B, S. 254) und 8.69 (EK, S. 274) sind richtig wiedergegeben; Wertebereich und notes nennen keine zielgerichtete Therapie. D45 betrifft nur "neoadjuvant" (andere Achse) und entscheidet das nicht. Abgestuft, weil die Bindung extensible ist, die Definition "inkl. systemischer Therapie" sagt und die Steuerung von CT, Lungenfunktion und MRT nicht davon abhängt. Die Osimertinib-Konsolidierung nach 8.69 läuft bis zum Progress, ist also keine abgeschlossene Therapie. Ein Code steht schon im Katalog: cancerTreatmentHistory führt 1255831008 (Targeted chemotherapy for cancer), er muss nicht neu gesucht werden.

### distressThermometerScore (dkg-13)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** durch-entwurf-abgedeckt (entwuerfe/neu/follow-up/psychosocialDistressScreening.yaml)
- **Befund:** Kennzahl 5 zählt jede psychoonkologisch gescreente Patient:in, unabhängig vom Instrument; Nenner sind Primärfälle sowie neue Lokalrezidive und Fernmetastasen (1b + 1c). Der Bestand erfasst in der Nachsorge nur den Score des Distress-Thermometers; ein Screening mit anderem Instrument ist dort nicht dokumentierbar.
- **Fundstelle:** dkg-datenblatt-K1-1-2026-12-15.txt, Zeile 460, Kennzahl 5; dkg-eb-K1-2026-12-11.txt, Zeile 165, EB 1.4.2
- **Vorschlag der Prüfung:** Entwurf psychosocialDistressScreening freigeben; distressThermometerScore bleibt Teilangabe.
- **Gegenprüfung im Wortlaut:** Kennzahl 5 (Z. 460) zählt gescreente Patient:innen ohne Instrumentvorgabe, Nenner 1a + 1b + 1c. In followup gibt es nur den Score des Distress-Thermometers. Das Element selbst ist richtig definiert, die Lücke liegt im Bestand und ist durch psychosocialDistressScreening vollständig abgedeckt (Entscheidung ergaenzungen-1 a), distressThermometerScore als Teilangabe).

### distressThermometerScore (s3-klinik-psychosozial-03)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** Das Screening bei jeder Nachsorgevisite (Q3M-Y1-Y2;Q6M-Y3-Y5) ist eine Projektfestlegung nach dem Visitenraster von Empf. 16.7 und nicht als solche gekennzeichnet. Keine der genannten Leitlinien gibt dieses Intervall für das Belastungsscreening vor.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 28643-28653 (Empf. 16.7, EK, S. 498); Z. 28289-28291 (Empf. 16.1, EK, S. 492)
- **Vorschlag der Prüfung:** Trigger wie im Entwurf psychosocialDistressScreening fassen (in angemessenen Abständen, bei Statusänderung, wenn klinisch indiziert; S3-LL Psychoonkologie Empf. 7.3). Das Visitenraster als Vorschlag des Projekts kennzeichnen oder die Frequenz auf ad-hoc bzw. per-encounter setzen. Dasselbe Raster steht auch im Entwurf psychosocialDistressScreening.
- **Gegenprüfung im Wortlaut:** Empf. 16.7 (Z. 28643-28653) nennt kein Belastungsscreening, 16.1 kein Intervall. Das Element behauptet das aber auch nicht: Der Trigger nennt 16.7 nur als "Raster" der Visiten, die S3-Referenz führt 16.7 nicht als Beleg. Die Zusatzanlässe Therapieende und Rezidiv sind durch OCP Principle 4 belegt, ebenso "throughout survivorship". Es fehlt nur die Kennzeichnung als Projektfestlegung, wie bei ecogPerformanceStatus. Die Ergänzungskopie bringt Empf. 7.3 der S3-LL Psychoonkologie (angemessene Abstände) als Beleg, behält das Raster aber bei.

### firstFollowUpVisitDate (s3-bildgebung-plan-05)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** durch-entwurf-abgedeckt (entwuerfe/neu/treatment/localTherapyCompletionDate.yaml)
- **Befund:** Die 8-Wochen-Frist aus Empf. 16.4, 16.5 („soll“) und 16.7 rechnet ab dem Therapieabschluss. Weder dieses Element noch ein anderes followup-Element führt dieses Bezugsdatum, die Frist ist daher nicht prüfbar. Die S3 benennt den Bezugspunkt zudem unterschiedlich: Abschluss der lokalen Therapie (16.4), der Strahlentherapie (16.5), der Therapie (16.7).
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 28580-28589 (Empf. 16.4, S. 497), Z. 28597-28606 (Empf. 16.5, S. 497), Z. 28643-28651 (Empf. 16.7, S. 498)
- **Vorschlag der Prüfung:** Bei Übernahme des Entwurfs dependsOn localTherapyCompletionDate ergänzen. Die dort offene Frage, ob adjuvante bzw. konsolidierende Systemtherapie zum Abschluss zählt, vorher entscheiden.
- **Gegenprüfung im Wortlaut:** Die drei Bezugspunkte stehen so in der S3 (Z. 28588-28589, 28605-28606, 28649-28650). Kein followup-Element führt das Abschlussdatum, der Entwurf localTherapyCompletionDate deckt es ab und enthält die offene Frage zur adjuvanten bzw. konsolidierenden Therapie schon. Ergänzung: cancerTreatmentHistory (primarycare) nennt den Zeitraum in der Definition, der Datentyp trägt ihn aber nicht (dort offener Punkt).

### laboratoryTestFollowUp (s3-klinik-psychosozial-07)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** constraints_de stützt den Verzicht auf routinemäßige Tumormarker nur auf Kap. 16.3.4. Kap. 6.2 (S. 113, Hintergrundtext ohne Grad) nennt ausdrücklich auch die Rezidivdiagnostik und fehlt als ergänzende Fundstelle.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 6680-6683 (Kap. 6.2, Hintergrundtext, S. 113)
- **Vorschlag der Prüfung:** constraints_de ergänzen: auch in der Rezidivdiagnostik keine routinemäßige Bestimmung von Tumormarkern (S3 Kap. 6.2, S. 113, Hintergrundtext ohne Grad). Fundstelle in die S3-Referenz aufnehmen.
- **Gegenprüfung im Wortlaut:** Kap. 6.2 (Z. 6680-6683, S. 113) schließt die routinemäßige Bestimmung auch in der Rezidivdiagnostik aus. "Nicht abgedeckt" geht aber zu weit: constraints_de untersagt die routinemäßige Bestimmung in der Nachsorge insgesamt, und die Abklärung eines Rezidivverdachts am Nachsorgetermin gehört dazu. Es fehlt die ausdrückliche Nennung und die zweite Fundstelle. Dasselbe gilt für laboratoryResultsReport (primarycare, constraints_de).

### petCtFollowUp (onkopedia-07)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Die Fundstelle „Tab. 9 Fußnote“ (Definition, Trigger, section) stimmt nicht. Die Aussage zum PET-CT bei Rezidivverdacht ist Fließtext nach Tab. 9; unter der Tabelle steht nur eine Abkürzungslegende. Der locator des Elements nennt die Stelle bereits richtig als Text unter Tab. 9.
- **Fundstelle:** onkopedia-sclc.txt Z. 583 (Fließtext Kap. 10.2); Z. 582 (Legende)
- **Vorschlag der Prüfung:** Ersetzen durch „Onkopedia SCLC Kap. 10.2, Text nach Tab. 9“.
- **Gegenprüfung im Wortlaut:** SCLC Z. 582 ist nur die Abkürzungslegende. Die PET-CT-Aussage steht in Z. 583 als Fließtext von Kap. 10.2. „Tab. 9 Fußnote“ steht in definition_de, care_process.trigger und section; der locator ist richtig („Text unter Tab. 9“). bronchoscopyFollowUp und recurrenceOrSecondPrimary zitieren dieselbe Stelle korrekt. Reine Fundstellenkorrektur. Status: neu.

### petCtFollowUp (onkopedia-09)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Die section gibt Kap. 6.1.2.1 verkürzt als PET-CT und MRT Schädel vor Re-Resektion/CRT wieder. Onkopedia nennt die MRT Schädel nur vor der Resektion des persistierenden oder progredienten Primärtumors nach Radiochemotherapie. Vor der Re-Resektion eines Zweittumors und vor der Radiochemotherapie eines lokoregionären Rezidivs wird nur das PET-CT genannt, beim Zweittumor ggf. mit mediastinalem Staging.
- **Fundstelle:** onkopedia-sclc.txt Z. 454, 456 und 457 (Kap. 6.1.2.1)
- **Vorschlag der Prüfung:** section fassen als: „Kap. 6.1.2.1 (PET-CT vor Re-Resektion und vor Radiochemotherapie des Rezidivs; PET-CT und MRT Schädel vor Resektion des Primärtumors nach Radiochemotherapie)“.
- **Gegenprüfung im Wortlaut:** Die MRT Schädel steht in Kap. 6.1.2.1 nur in Z. 457 (Resektion des persistierenden oder progredienten Primärtumors nach Radiochemotherapie). Z. 454 (Zweittumor) und Z. 456 (Radiochemotherapie des lokoregionären Rezidivs) nennen nur das PET-CT, Z. 454 zusätzlich ggf. mediastinales Staging. Die section „PET-CT + MRT Schädel vor Re-Resektion/CRT“ ist damit falsch verkürzt. Beim Primärtumor gehört laut Z. 457 ebenfalls „ggf. weiteres mediastinales Staging“ dazu; im Vorschlag ergänzen. recurrenceOrSecondPrimary gibt die Stelle bereits richtig wieder. Status: neu.

### postTherapyComplication (onkopedia-01)

- **Schwere:** mittel · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** Definition und Werteliste erfassen in der Phase followup keine Folgen der Systemtherapie, obwohl beide Onkopedia-Leitlinien die medikamentöse Tumortherapie als Ursache von Therapiefolgestörungen nennen. Der Entwurf adverseEventCtcaeTreatment verweist Folgen nach Therapieende auf dieses Element, dessen Definition sie nicht einschließt. Abgedeckt sind sie bisher nur als Hausarztdiagnose (treatmentSideEffectOrComplication) und für irAE. Polyneuropathie, Ototoxizität und Nephrotoxizität nennt Onkopedia als schwere Cisplatin-Nebenwirkungen, nicht als bleibende Folgen; Codes dafür klinisch bestätigen lassen.
- **Fundstelle:** onkopedia-nsclc.txt Z. 930 (Kap. 7), Z. 934 (Kap. 8.1), Z. 814 (Cisplatin); onkopedia-sclc.txt Z. 570 (Kap. 9), Z. 575 (Kap. 10.2), Z. 533 (Kap. 8.3.1.4)
- **Vorschlag der Prüfung:** Definition um bleibende Folgen der Systemtherapie im kurativen bzw. multimodalen Konzept ergänzen und Codes für Polyneuropathie, Ototoxizität und Nierenschaden prüfen. Abgrenzung zu adverseEventCtcaeTreatment (während der Therapie) und immuneRelatedAdverseEvent festhalten.
- **Gegenprüfung im Wortlaut:** Der Kern stimmt: Definition und Werteliste nennen nur Folgen von OP, RT/RCT und Schädelbestrahlung. Beide Onkopedia-Leitlinien führen die medikamentöse Tumortherapie als Ursache von Therapiefolgestörungen (NSCLC Z. 930, SCLC Z. 570) und Nebenwirkungen als Nachsorgeziel (Z. 934, Z. 575). Nicht haltbar sind zwei Teile. (1) „Nirgends landen“ ist falsch: treatmentSideEffectOrComplication (primarycare, generalizes dieses Element) erfasst Nebenwirkungen nach jeder Tumorbehandlung, immuneRelatedAdverseEvent ausdrücklich auch irAE nach Therapieende. Der Entwurf adverseEventCtcaeTreatment deckt „während oder kurz nach“ der Therapie ab. (2) Die Cisplatin-Stellen (NSCLC Z. 814, SCLC Z. 533) listen schwere Nebenwirkungen Grad 3/4, keine bleibenden Folgen nach kurativer Therapie. Die enge Definition folgt zudem S3 Empf. 16.4/16.5 (nur OP und Strahlentherapie). issues[1] sieht „systemische Therapie“ als auslösende Therapie schon vor, die inhaltliche Lücke ist dort aber nicht benannt. Status: neu, mit Bezug zu issues[1].

### postTherapyComplication (s3-klinik-psychosozial-01)

- **Schwere:** mittel · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** Die Definition schließt Toxizitäten der Systemtherapie (z. B. Polyneuropathie nach Platin) nicht ein, obwohl Empf. 16.1 allgemein Toxizitäten der Therapie nennt und der Entwurf adverseEventCtcaeTreatment Folgen nach Therapieabschluss hierher verweist. Die offenen Punkte berühren das nur teilweise (irAE-Abgrenzung; Teilangabe auslösende Therapie mit Wert "systemische Therapie"). Immunvermittelte Ereignisse nach Therapieende erfasst immuneRelatedAdverseEvent.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 28284-28294 (Empf. 16.1, EK, S. 492); Z. 28366-28369 (Kap. 16.3, S. 493)
- **Vorschlag der Prüfung:** Definition um Toxizitäten der Systemtherapie im Rahmen der multimodalen Therapie (einschließlich immunvermittelter) erweitern oder ausdrücklich ausschließen und das zuständige Element nennen. Den Verweis in constraints_de des Entwurfs adverseEventCtcaeTreatment entsprechend angleichen.
- **Gegenprüfung im Wortlaut:** Definition und Codes decken nur OP-, RT- und Schädelbestrahlungsfolgen ab, Empf. 16.1 nennt allgemein Komplikationen und Toxizitäten der Therapie. Der Entwurf adverseEventCtcaeTreatment verweist Folgen nach Therapieabschluss hierher (constraints_de Z. 91-92). Zu weit geht die Aussage, nur die irAE-Abgrenzung sei vermerkt: Der zweite offene Punkt schlägt "systemische Therapie" als auslösende Therapie vor. Empf. 16.4 und 16.5 beschränken sich selbst auf Komplikationen nach OP bzw. Strahlentherapie. immuneRelatedAdverseEvent gilt ausdrücklich auch nach Therapieende, treatmentSideEffectOrComplication (primarycare) nennt Chemotherapiefolgen.

### prophylacticCranialIrradiationStatus (onkopedia-05)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu (Nur teilweise: Entwurf mihub.lung.diagnostics.sclcDiseaseExtent.v0.1 legt die Definition nach Tab. 6 fest, nennt die Abweichung in Kap. 6.1.1.2 aber nicht.)
- **Befund:** Die Steuerbedingung LD ohne PCI ist für T1–2 N1 (Stadium IIB) nicht eindeutig. Der Trigger setzt Stadium I/II mit VLD gleich (S3). Onkopedia SCLC ordnet in Tab. 6 N0–1 ebenfalls der VLD zu, zählt im Therapiekapitel aber Stadium IIB und jeden N1-Befall zur LD (VLD nur I–IIA ohne Lymphknotenbefall). Ob diese Gruppe ohne PCI das MRT-Raster der Tab. 9 erhält, bleibt offen, ebenso für VLD ohne PCI, da Tab. 9 nur LD nennt. Außerdem empfiehlt Onkopedia nach Operation bei LD eine PCI; der Trigger kennt die postoperative PCI nur für Stadium I/II.
- **Fundstelle:** onkopedia-sclc.txt Z. 308–309 (Tab. 6), Z. 328–329 (Kap. 6.1.1.1), Z. 335–336 (Kap. 6.1.1.2), Z. 505 (Kap. 8.1), Z. 581 (Tab. 9); s3-lungenkarzinom-5.1.txt Z. 23782–23786 (VLD/LD), Z. 23869 (Kap. 9.4), Z. 24290 (Kap. 9.5)
- **Vorschlag der Prüfung:** Verwendete LD-/VLD-Definition nennen (Tab. 6 bzw. S3) und die abweichende Zuordnung von N1/Stadium IIB in Onkopedia Kap. 6.1.1.2 als offenen Punkt führen; Trigger um operierte LD ergänzen. Im Entwurf sclcDiseaseExtent denselben Hinweis in constraints_de aufnehmen. Gilt auch für brainMriHighRisk.
- **Gegenprüfung im Wortlaut:** Alle Teilaussagen sind belegt. Tab. 6 ordnet T1–2 N0–1 der VLD zu (Z. 308–309). Kap. 6.1.1.1 begrenzt VLD auf Stadium I–IIA ohne Lymphknotenbefall (Z. 328–329). Kap. 6.1.1.2 zählt IIB und N1 zur LD (Z. 335–336). T1–2 N1 M0 ist nach Tab. 4 Stadium IIB (Z. 275–278). S3 führt VLD als T1-2 N0-1 (Z. 23782–23786, 23869). Z. 505 empfiehlt postoperativ bei LD eine PCI; der Trigger kennt die postoperative PCI nur für „Stadium I/II, VLD“. Einordnung: Die N1-Zuordnung ist eine Unstimmigkeit innerhalb von Onkopedia SCLC, kein Katalogfehler. Zusätzlich ist „Stadium I/II, VLD“ im Trigger ungenau, weil IIB auch T3 N0 und T1 N2a umfasst (Z. 276, 279), die Tab. 6 und S3 der LD zuordnen. Im Element ist das kein offener Punkt. Der Entwurf sclcDiseaseExtent legt Tab. 6 fest, nennt die Abweichung aber nicht. Status: neu, teilweise durch Entwurf abgedeckt.

### prophylacticCranialIrradiationStatus (s3-bildgebung-plan-10)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Falsche Seite für Empf. 9.26: Das Element nennt S. 442, die Empfehlung steht auf S. 443. S. 442 enthält nur Abb. 25. brainMriFinding und brainMriUnderTherapy nennen richtig S. 443. Der Fehler steht auch in der Ergänzungskopie.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 25453 (Seitenkopf 443) und Z. 25463 (Empf. 9.26); Z. 25444 (Seitenkopf 442)
- **Vorschlag der Prüfung:** „S. 442“ durch „S. 443“ ersetzen, im Element und in entwuerfe/ergaenzungen/follow-up/prophylacticCranialIrradiationStatus.yaml (Z. 132).
- **Gegenprüfung im Wortlaut:** Seitenkopf 443 steht in Z. 25453, Empf. 9.26 in Z. 25463; S. 442 (Z. 25444) enthält nur Abb. 25. Das Element und die Ergänzungskopie nennen jeweils in Z. 132 "S. 442". Ein Abgleich aller S3-Empfehlungen in den Fundorten der followup-Elemente ergab keine weitere falsche Seite.

### prophylacticCranialIrradiationStatus (s3-bildgebung-plan-11)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Trigger und offener Punkt stützen sich auf Empf. 9.11 (primär definitive Chemo-Strahlentherapie im Stadium I/II, bei Remission PCI). Diese Empfehlung ist aber nicht unter evidence belegt. Sie ist evidenzbasiert, Grad A/0, LoE 2, Starker Konsens, geprüft 2026. Die Referenz zu Empf. 9.7 deckt nur den Weg über die adjuvante Chemotherapie ab.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 24188-24206, Empf. 9.11, S. 418
- **Vorschlag der Prüfung:** Referenz Empf. 9.11 ergänzen: S. 418, LoE 2, Grad A für den „soll“-Teil zur PCI bei Remission. Den gedruckten Grad A/0 in section nennen, wie bei Empf. 16.5.
- **Gegenprüfung im Wortlaut:** Empf. 9.11 (evidenzbasiert, A/0, LoE 2, Starker Konsens, geprüft 2026, S. 418; Z. 24188-24207) wird in trigger (YAML Z. 66) und issues (Z. 230) genannt, fehlt aber unter evidence. Die PCI bei Remission steht dort als "soll". Auch die Ergänzungskopie hat die Referenz nicht.

### psychoOncologyReferral (dkg-15)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** durch-entwurf-abgedeckt (entwuerfe/ergaenzungen/primary-care/psychoOncologyContact.yaml (offener Punkt); entwuerfe/neu/treatment/subjectivePsychosocialSupportNeed.yaml)
- **Befund:** EB 1.4.2 verlangt die fortlaufende Dokumentation der psychoonkologischen Versorgung (Häufigkeit und Dauer). Die Häufigkeit ist aus psychoOncologyContact (0..*) ableitbar, Datum und Dauer je Kontakt fehlen. Das Datum regelt die Empfehlung D57; die Dauer ist in D55 zurückgestellt. psychoOncologyReferral selbst ist nicht fehlerhaft.
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt, Zeile 165, EB 1.4.2 (Dokumentation und Evaluation; Umfang und Versorgung)
- **Vorschlag der Prüfung:** psychoOncologyReferral bei der Vermittlung belassen; Datum und Dauer je Kontakt in psychoOncologyContact aufnehmen und EB 1.4.2 (K1) dort zitieren.
- **Gegenprüfung im Wortlaut:** EB 1.4.2 ist richtig wiedergegeben; psychoOncologyReferral erfasst nur die Vermittlung. Die Anzahl fehlt in psychoOncologyContact aber nicht: Das Element hat 0..*, die Häufigkeit ergibt sich aus den Einträgen. Es fehlen Datum und Dauer. Für das Datum liegt eine Empfehlung vor (03-offene-punkte, D57), Dauer und Zahl sollen nach D55 zurückgestellt und nicht im primarycare-Element geführt werden; der Vorschlag widerspricht dieser Empfehlung. D55 ist noch keine Entscheidung der Maintainer:in.

### psychoOncologyReferral (s3-klinik-psychosozial-08)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Empf. 8.77 wird ohne Population zitiert. Sie steht in Kap. 8.6 und gilt für NSCLC im Stadium IV ohne Indikation zur definitiven Lokaltherapie, nicht allgemein für die Nachsorge. rehabilitationAndSocialCounselling nennt diese Einschränkung bei derselben Empfehlung, dieses Element nicht.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 16642-16681 (Kap. 8.6.1, Empf. 8.77, EK, geprüft 2026, S. 287)
- **Vorschlag der Prüfung:** In der section ergänzen: Empf. 8.77 (EK, geprüft 2026; Kap. 8.6.1, Stadium IV). Das dort geforderte Ansprechen der Angebote deckt der Entwurf psychoOncologySupportInformation ab.
- **Gegenprüfung im Wortlaut:** Empf. 8.77 steht in Kap. 8.6.1, NSCLC Stadium IV ohne Indikation zur definitiven Lokaltherapie (Z. 16642-16681, S. 287). Die section von psychoOncologyReferral nennt nur "EK, geprüft 2026"; rehabilitationAndSocialCounselling ergänzt bei derselben Empfehlung "Kap. 8.6 Stadium IV". Im Entwurf psychoOncologySupportInformation ist der Kontext als offener Punkt vermerkt, im Bestandselement und in seiner Kopie nicht.

### pulmonaryFunctionTest (onkopedia-06)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** frequency_pattern gibt das Ende des Pneumonitis-Risikos mit 6–24 Monaten an. Onkopedia nennt in Kap. 8.1 dafür keine Zahl, und constraints_de desselben Elements hält fest, dass der Bezug der 6–24 Monate (Pneumonitis oder Fibrose) unklar ist. Dieselbe Festlegung auf die Pneumonitis steht in den Fundstellen von dlcoPercentPredicted (section: Strahlenpneumonitis 6–24 Monate nach RT-Ende).
- **Fundstelle:** onkopedia-nsclc.txt Z. 942 (Kap. 8.1), Z. 796 (Kap. 6.2.2.1)
- **Vorschlag der Prüfung:** In frequency_pattern „(6–24 Monate)“ streichen oder als „Zeitfenster laut Kap. 6.2.2.1, Bezug unklar“ kennzeichnen; section in dlcoPercentPredicted neutral fassen.
- **Gegenprüfung im Wortlaut:** NSCLC Z. 942 nennt für das Ende des Pneumonitis-Risikos keine Zahl. In Z. 796 folgt die Angabe 6–24 Monate direkt auf den Satz zur pulmonalen Fibrose; der Bezug ist offen. constraints_de von pulmonaryFunctionTest hält genau das fest, frequency_pattern setzt „(6–24 Monate)“ trotzdem als Ende des Pneumonitis-Risikos. dlcoPercentPredicted schreibt in der section „Strahlenpneumonitis 6–24 Monate nach RT-Ende“. audit-log §13.2 nennt das Risikofenster nur für constraints_de, und dieses Feld wurde in der Zweitprüfung 2026-10-14 geändert; eine Entscheidung für den Eintrag im frequency_pattern ist nicht dokumentiert. Kein offener Punkt, kein Entwurf. Status: neu.

### recurrenceOrSecondPrimary (dkg-01)

- **Schwere:** hoch · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Kardinalität 0..1 lässt nur ein Ereignis je Patient:in zu. Die DKG verlangt Lokalrezidiv, ggf. regionäres Lymphknotenrezidiv und Fernmetastasen mit zumindest jeweils der ersten Progression, zusätzlich Zweitmalignome. Ein Lokalrezidiv mit späterer Fernmetastase oder ein Zweitmalignom daneben ist nicht abbildbar. Der offene Punkt zur Aufteilung des Elements nennt die Kardinalität nicht, der Ergänzungsentwurf lässt sie unverändert.
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt, Zeile 355, EB 10.6.1; Zeile 350, EB 10.3.2
- **Vorschlag der Prüfung:** Kardinalität auf 0..* lockern (laut howto-add-element nicht brechend): ein Eintrag je Ereignis mit Art und Datum.
- **Gegenprüfung im Wortlaut:** Element Zeile 13: cardinality 0..1; EB 10.6.1 (Z. 355) verlangt Lokalrezidiv, ggf. Lymphknotenrezidiv und Fernmetastasen, zumindest jeweils die erste Progression, dazu Zweitmalignome. Offener Punkt des Elements und Ergänzungsentwurf nennen die Kardinalität nicht (diff geprüft). Lockern ist laut howto-add-element §C nicht brechend. Einschränkung: Der Bezugsrahmen der Kardinalität (je Kontakt, Fall, Patient:in) ist im Katalog nicht festgelegt (audit-log Z. 842); das ändert den Befund nicht, weil GLOSSARY §21 0..1 als höchstens einmal liest und ctThoraxFinding bereits 0..* führt.

### recurrenceOrSecondPrimary (dkg-02)

- **Schwere:** mittel · **Gegenprüfung:** bestätigt · **Status:** durch-entwurf-abgedeckt (entwuerfe/ergaenzungen/follow-up/recurrenceOrSecondPrimary.yaml (nur offener Punkt))
- **Befund:** Das Ereignisdatum fehlt: Wert ist nur ein CodeableConcept, Definition und Werteliste nennen kein Datum. Die DKG verlangt Ereignisse mit Datumsangabe; ohne Datum sind weder die 3-Monats-Regel für neue Fernmetastasen noch lokalrezidivfreies Überleben und Überleben ab Progression berechenbar. Der Entwurf führt das Datum nur als offenen Punkt und zitiert EB 10.3.2 nicht.
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt, Zeile 350, EB 10.3.2; Zeile 364, EB 10.8; Zeile 142, EB 1.2.6.a
- **Vorschlag der Prüfung:** Datum der Feststellung verbindlich als Komponente oder eigenes Element festlegen und EB 10.3.2 und 10.8 als Fundstelle ergänzen.
- **Gegenprüfung im Wortlaut:** Wert ist nur CodeableConcept, Definition ohne Datum; EB 10.3.2 (Z. 350) nennt Ereignisse mit Datumsangabe, EB 10.8 (Z. 364) LRFS und PPS als gültig für LZ. Der Entwurf führt das fehlende Datum als offenen Punkt und zitiert 10.3.2 nicht. Milder als hoch: Die Mappings nennen das Datum bereits (oBDS 17.1, MII Feststellungsdatum), der Punkt ist im Entwurf erkannt, EB 10.3.2 beschreibt nur Selektionsmöglichkeiten des Dokumentationssystems, und 10.8 gilt nur, sofern die Kurven generiert werden können.

### recurrenceOrSecondPrimary (dkg-06)

- **Schwere:** mittel · **Gegenprüfung:** bestätigt · **Status:** bereits-offener-punkt
- **Befund:** Für das regionäre Lymphknotenrezidiv hat die Werteliste keinen eigenen Wert, obwohl die Definition das regionale Rezidiv nennt. Die DKG führt es als eigene Progressionsart und als Ereignis der Matrix (Fußnote 9).
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt, Zeile 355, EB 10.6.1; dkg-datenblatt-K1-1-2026-12-15.txt, Zeile 619, Matrix Fußnote 9
- **Vorschlag der Prüfung:** Bei der Entscheidung über die Aufteilung oBDS 17.4 = R als eigenen Wert aufnehmen; die DKG-Fundstelle stützt die Dringlichkeit.
- **Gegenprüfung im Wortlaut:** Die Definition nennt das regionale Rezidiv, die Werteliste hat dafür keinen Wert. Der offene Punkt des Elements hält das fest (17.4 = R ohne eigenen Code), der Entwurf ergänzt, dass am MII TermServ kein SNOMED-Code gefunden wurde. Die DKG-Fundstellen stimmen (EB Z. 355, Datenblatt Z. 619). Status bereits-offener-punkt ist richtig.

### recurrenceOrSecondPrimary (s3-klinik-psychosozial-02)

- **Schwere:** mittel · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** Mit 0..1 und einem einzelnen CodeableConcept ist gleichzeitiges Lokalrezidiv plus Fernmetastasierung nicht abbildbar. Ob spätere Ereignisse einen neuen Eintrag erlauben, ist offen, weil der Bezugsrahmen der Kardinalität nicht festgelegt ist. Kein Widerspruch zur Leitlinie, sondern eine Modellierungslücke.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 28220-28230 (Kap. 16.1, S. 491); Z. 28289-28291 (Empf. 16.1, S. 492)
- **Vorschlag der Prüfung:** Kardinalität auf 0..* ändern (je Ereignis ein Eintrag) oder in den offenen Punkt zur Aufteilung in Rezidiv/Metastasierung und Zweitkarzinom aufnehmen.
- **Gegenprüfung im Wortlaut:** Kardinalität 0..1 stimmt, und die S3 behandelt Rezidiv, Fernmetastasen und Zweitkarzinom als getrennte Ereignisse (Z. 28220-28230). "Je Patient:in nur ein Ereignis" ist aber nicht festgelegt: Der Bezugsrahmen der Kardinalität ist im Katalog offen (Audit-Log Z. 842), andere wiederholt erhobene Elemente stehen ebenfalls auf 0..1. Unabhängig davon lässt ein Einzelwert gleichzeitiges Lokalrezidiv und Fernmetastasierung nicht zu; ctThoraxFinding löst das mit 0..*. Der offene Punkt zur Aufteilung nennt die Kardinalität nicht, die Ergänzungskopie führt nur das fehlende Datum und das Rezidiv als Episode. Eine Lockerung auf 0..* ist nicht brechend.

### recurrenceOrSecondPrimary (dkg-03)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** durch-entwurf-abgedeckt (entwuerfe/ergaenzungen/follow-up/recurrenceOrSecondPrimary.yaml (offener Punkt zu Kennzahlen 1b/1c))
- **Befund:** Kein Fehler des Elements. Offen ist nur eine dokumentierte Ableitungsregel für die Kennzahlen 1b und 1c (Initialstadium, R0 bzw. ablative Stereotaxie, Abstand mindestens 3 Monate); der Entwurf nennt die Kriterien bereits und verweist sie in die Auswertungsschicht. Es fehlen dort nur die Verweise auf tnmStage, curativeTreatmentModality und residualTumorClassification.
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt, Zeile 142, EB 1.2.6.a; dkg-datenblatt-K1-1-2026-12-15.txt, Zeilen 449–450, Kennzahlen 1b und 1c
- **Vorschlag der Prüfung:** Definition breit lassen; Ableitungsregel für 1b und 1c dokumentieren und auf tnmStage, curativeTreatmentModality und residualTumorClassification (Entwurf) verweisen.
- **Gegenprüfung im Wortlaut:** Die Zähldefinitionen sind richtig wiedergegeben (EB 1.2.6.a, Z. 142; Datenblatt Z. 449-450). Der Entwurf nennt sie aber schon (UICC I, Stadium I-III, mindestens 3 Monate) und ordnet beide Kennzahlen der Auswertungsschicht zu. Eine breitere klinische Definition ist keine Abweichung; dass 399409002 nicht die erste Metastase kennzeichnet, ist kein Codierfehler.

### recurrenceOrSecondPrimary (dkg-05)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** Das Element sagt nicht, ob das metachrone Zweitkarzinom jede Entität oder nur die Lunge meint; einziger ICD-Code ist C34.9. Die DKG nennt Zweitmalignome ohne Einschränkung. Entität und Lokalisation erfasst cancerDiagnosis (primarycare), es fehlt aber der Verweis dorthin. Die Seite des Tumors ist bereits offener Punkt in tumorLocalisation.
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt, Zeile 355, EB 10.6.1; Zeile 131, EB 1.2.1.a
- **Vorschlag der Prüfung:** Definition auf Zweitmalignome jeder Entität erweitern oder ausdrücklich auf die Lunge begrenzen; Entität, Lokalisation und Seite über cancerDiagnosis und tumorLocalisation (primarycare) verknüpfen.
- **Gegenprüfung im Wortlaut:** Organübergreifend in der Überschrift von EB 10.6.1 bezieht sich auf die Geltung für alle Organzentren (EB 10.7.0: Kapitel 10 ist in allen Erhebungsbögen identisch), nicht auf die Entität des Zweitmalignoms. 878806005 ist entitätsneutral, die Bindung extensible; C34.9 schließt andere ICD-Codes nicht aus. cancerDiagnosis (primarycare, 1..*) nennt Zweitkarzinome anderer Lokalisation ausdrücklich. Die fehlende Seite ist bereits offener Punkt in tumorLocalisation. Die Zählregel zur Gegenseite (EB 1.2.1.a, Z. 131) ist richtig wiedergegeben.

### recurrenceOrSecondPrimary (s3-klinik-psychosozial-06)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Die S3-Referenz trägt den Grad EK aus Empf. 16.1 und 16.2. Der locator nennt aber nur Hintergrundtext (Kap. 16.1, S. 491; Kap. 16.3.4, S. 496), und auch das Zitat stammt nur aus diesem ungraduierten Text. Die graduierte Fundstelle auf S. 492 fehlt.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 28284-28310 (Empf. 16.1 und 16.2, EK, geprüft 2026, S. 492)
- **Vorschlag der Prüfung:** Locator um Empf. 16.1/16.2 (EK, Starker Konsens, geprüft 2026), S. 492 ergänzen und ein kurzes Zitat daraus aufnehmen, oder Hintergrundtext (n/a) und Empfehlung (EK) als zwei Referenzen führen.
- **Gegenprüfung im Wortlaut:** Die Referenz trägt EK und nennt Empf. 16.1 und 16.2 in der section. Der locator (YAML Z. 103) führt nur S. 491 und S. 496, das Zitat stammt vollständig aus dem Hintergrundtext. Die Empfehlungen stehen auf S. 492 (Z. 28284-28310). Die Ergänzungskopie korrigiert das nicht.

### rehabilitationAndSocialCounselling (dkg-16)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** durch-entwurf-abgedeckt (entwuerfe/neu/treatment/socialServiceCounselling.yaml; entwuerfe/ergaenzungen/follow-up/rehabilitationAndSocialCounselling.yaml)
- **Befund:** rehabilitationAndSocialCounselling mischt Information, Vermittlung und Beratung und führt das Datum nur im Mapping; die Sozialdienstberatung nach Kennzahl 6 ist daraus nicht sicher ableitbar. Der Entwurf socialServiceCounselling deckt sie einschließlich Rezidiv und Fernmetastasen mit Datum ab. Zu klären ist nur die Doppelzuständigkeit: Der Ergänzungsentwurf nennt die Beratung beim Rezidiv auch für das followup-Element.
- **Fundstelle:** dkg-datenblatt-K1-1-2026-12-15.txt, Zeile 463, Kennzahl 6; dkg-eb-K1-2026-12-11.txt, Zeile 176, EB 1.5.2
- **Vorschlag der Prüfung:** Bei der Freigabe festlegen, dass Sozialdienstberatungen bei Rezidiv oder Fernmetastasen mit Datum in socialServiceCounselling stehen; Fundstellen auf K1 und K1-1 umstellen.
- **Gegenprüfung im Wortlaut:** Kennzahl 6 (Z. 463) und EB 1.5.2 (Z. 176) stimmen. Das Element hat aber 0..*, einen Auslöser bei erkanntem Bedarf und Aktualisierung ad hoc, und die Mappings nennen das Datum (oBDS 25.3, Procedure.performed). Der Entwurf socialServiceCounselling enthält Rezidiv, Fernmetastasen und Datum bereits in der Definition. Offen bleibt nur, welches Element bei Rezidiv gilt, weil der Ergänzungsentwurf Kennzahl 6 auch für die Nachsorge beansprucht.

### rehabilitationAndSocialCounselling (s3-klinik-psychosozial-05)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** Kein Widerspruch im Element. Offen bleibt nur: Die Information über Rehabilitation bei der Therapieaufklärung (Kap. 7.3.2) bzw. begleitend im Stadium IV (Empf. 8.77) erfasst kein Element oder Entwurf der Phase treatment; socialServiceCounselling nimmt sie ausdrücklich aus.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 11562-11573 (Kap. 7.3.2, S. 196); Z. 16647-16681 (Kap. 8.6, Empf. 8.77, EK, S. 287)
- **Vorschlag der Prüfung:** Trigger ergänzen: erste Information bei der Therapieaufklärung bzw. im Stadium IV begleitend zur Behandlung, Wiederholung bei Therapieabschluss. Alternativ in der section vermerken, dass Kap. 7.3.2 und Empf. 8.77 den Zeitpunkt in der Nachsorge nicht belegen.
- **Gegenprüfung im Wortlaut:** Die Fundstellen stimmen (Z. 11562-11573, S. 196; Z. 16672-16681, S. 287), ein Widerspruch ist es nicht. Die sections kennzeichnen beide Stellen schon als "Aufklärung über Behandlungsmaßnahmen" bzw. "Kap. 8.6 Stadium IV", der Trigger enthält auch "bei erkanntem Bedarf im Nachsorge-/Verlaufsplan". Das Element liegt bewusst in followup; nach G1 erhalten andere Phasen eigene Elemente, der Entwurf socialServiceCounselling grenzt genau so ab. Die Alternative des Vorschlags ist damit weitgehend erfüllt.

### rehabilitationMeasure (onkopedia-10)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** Die Klammer „(OP, RCT)“ im Trigger folgt S3 Empf. 15.5 (ausgesetzt). Beide Onkopedia-Leitlinien fassen die Ursachen weiter: Operation, Strahlentherapie, medikamentöse Tumortherapie und Komorbidität. Klammer erweitern oder als Beispiele kennzeichnen; der erste Teil des Triggers gilt schon unabhängig von der Therapie.
- **Fundstelle:** onkopedia-nsclc.txt Z. 930 (Kap. 7); onkopedia-sclc.txt Z. 570 (Kap. 9)
- **Vorschlag der Prüfung:** Klammer ändern in „(OP, Strahlentherapie, medikamentöse Tumortherapie, auch kombiniert)“.
- **Gegenprüfung im Wortlaut:** Beide Leitlinien nennen Operation, Strahlentherapie, medikamentöse Tumortherapie und Komorbidität (NSCLC Z. 930, SCLC Z. 570). Das Wort „alleinige“ Strahlentherapie steht dort nicht. Die Klammer „(OP, RCT)“ entspricht der im Element zitierten S3 Empf. 15.5 (Z. 28183–28191: Operierte und Patienten nach kombinierter Radiochemotherapie; Kapitel ausgesetzt) und ist kein Übertragungsfehler. Der erste Teil des Triggers („Antrag / Antritt einer Rehabilitationsmaßnahme“) gilt unabhängig von der Therapie, es wird also niemand ausgeschlossen. Es bleibt eine Unvollständigkeit gegenüber Onkopedia. Status: neu.

### smokingStatus (dkg-19)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** smokingStatus führt nur den Status. Rauchbeginn, Rauchende und Packungsjahre, die EB 2.1.2 für die Lungensprechstunde empfiehlt, fehlen in followup. Packungsjahre sind als Kandidat mit der Früherkennung zurückgestellt und in screeningProgramEnrolment als fehlend vermerkt; EB 2.1.2 wäre eine zusätzliche, nicht verpflichtende Fundstelle.
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt, Zeile 219, EB 2.1.2
- **Vorschlag der Prüfung:** Rauchbeginn, Rauchende und Packungsjahre als Komponenten oder eigene Elemente vorsehen, EB 2.1.2 als Empfehlung zitieren; stark/leicht aus den Packungsjahren ableiten.
- **Gegenprüfung im Wortlaut:** EB 2.1.2 (Z. 219) ist richtig wiedergegeben, aber ausdrücklich eine Empfehlung für die Lungensprechstunde. Das Element weicht damit von keiner Vorgabe ab. Status neu stimmt nur zum Teil: packYears und packYearsCalculated sind Kandidaten in Batch 16 bzw. 19 und nach den Entscheidungen 2, 12, 13 zurückgestellt; das Fehlen von Packungsjahren, Rauch- und Karenzdauer steht als offener Punkt in screeningProgramEnrolment. Neu ist die Fundstelle EB 2.1.2.

### smokingStatus (tabak-01)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** bereits-offener-punkt (smokingStatus issues[0] (verwandte Produkte) und issues[1] (Achsenmischung))
- **Befund:** Der Punkt ist im Kern bereits offen (issues[0], issues[1]). Zu ergänzen ist nur: Die Tabak-LL will laut Hintergrundtext (Kap. 3.3.5, S. 48; Kap. 3.2.5, S. 41) auch die Produktart erfragen. Shisha, Pfeife, Zigarre und Zigarillo wären eine Angabe 'Produktart' zum Tabakrauchen, rauchloser Tabak gehört zu den verwandten Produkten.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 3438-3449, Empf. 4.2, S. 61; s3-tabak-3.1.txt Z. 2069-2071 (Kap. 3.3.5, S. 48) und Z. 1744-1747 (Kap. 3.2.5, S. 41); onkopedia-nsclc.txt Z. 243 (Wasserpfeifen)
- **Vorschlag der Prüfung:** Offenen Punkt zur Achsentrennung entscheiden. Bei der Achse „verwandte Produkte“ Shisha, Pfeife, Zigarre, Zigarillo und rauchlosen Tabak ergänzen.
- **Gegenprüfung im Wortlaut:** Quelle und Wertebereich stimmen: Empf. 4.2 (A, S. 61); 1..1 required lässt nur einen Code zu. Die Achsenmischung ist bereits offener Punkt (issues[1]), verwandte Produkte sind issues[0]. Neu ist nur die Liste der Produktarten. Sie steht im Hintergrundtext der Tabak-LL (Z. 2069-2071, Z. 1744-1747), nicht in einer Empfehlung. Shisha, Pfeife, Zigarre und Zigarillo sind Tabakrauchen und über 'Smoker' bereits abgedeckt; sie gehören nicht auf die Achse 'verwandte Produkte'. Onkopedia Z. 243 beschreibt nur das Risiko, keine Erfassung. Der zurückgestellte Screening-Entwurf otherTobaccoNicotineProductUse (06-frueherkennung.md Z. 651-660) nennt dieselbe Produktliste.

### smokingStatus (tabak-03)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** DKG-EB 2.1.2 (Auditjahr 2027) empfiehlt die Einteilung in current smoker, ex heavy smoker, light smoker und Nie-Raucher. Der Wertebereich unterscheidet nicht nach Intensität („Occasional“ ist nicht „light“), und das EB ist nicht als Quelle genannt. Der offene Punkt zur ISiK-Abbildung ordnet LA18981-3 „Heavy tobacco smoker“ und LA18982-1 „Light tobacco smoker“ keinem Wert zu.
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt Z. 219, Nr. 2.1.2
- **Vorschlag der Prüfung:** DKG-EB 2.1.2 als Fundstelle ergänzen (source: andere). Im offenen Punkt zur LOINC-Abbildung entscheiden, ob starker und leichter Konsum aufgenommen oder aus Zigaretten/Tag abgeleitet wird.
- **Gegenprüfung im Wortlaut:** DKG-EB 2.1.2 (Z. 219) empfiehlt diese Einteilung wörtlich. Der Wertebereich kennt keine Intensität, das EB ist nicht zitiert. Im offenen Punkt zur ISiK-Abbildung fehlen LA18981-3 „Heavy tobacco smoker“ und LA18982-1 „Light tobacco smoker“; sie stehen nur in den Mapping-Hinweisen. Einschränkung zum Vorschlag: Das EB nennt 'ex heavy smoker', also ehemals starke Rauchende. Das ist mit einer Stufe 'starker Konsum' allein nicht abgebildet. Es ist eine Empfehlung, keine Pflicht. Mit tabak-02 gemeinsam entscheiden (gleiche Fundstelle).

### structuredFollowUpPlan (dkg-17)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** durch-entwurf-abgedeckt (entwuerfe/neu/treatment/dischargeConversation.yaml)
- **Befund:** Kein Mangel von structuredFollowUpPlan. Dass der individuelle Nachsorgeplan im Entlassungsgespräch angesprochen wurde (EB 1.6.4), fehlt im Bestand und ist durch den Entwurf dischargeConversation vollständig abgedeckt; offen ist höchstens ein Gegenverweis.
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt, Zeile 186, EB 1.6.4
- **Vorschlag der Prüfung:** Definition (S3 Empf. 16.1) unverändert lassen; nach Freigabe von dischargeConversation einen Verweis setzen.
- **Gegenprüfung im Wortlaut:** EB 1.6.4 (Z. 186) stimmt, betrifft aber das Entlassungsgespräch, nicht den Nachsorgeplan als solchen. structuredFollowUpPlan folgt S3 Empf. 16.1 und weicht von keiner Quelle ab. Der Entwurf dischargeConversation erfasst das Gespräch mit dem Thema Nachsorgeplan vollständig und verweist in constraints_de schon auf structuredFollowUpPlan.

### tobaccoCessationCounselling (tabak-08)

- **Schwere:** mittel · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** Das Element heißt 'Angebot', führt aber Codes für Maßnahmen und keinen Status. Ein Angebot nach Empf. 4.4 und DKG-EB 1.9.2 ist daher nicht von einer durchgeführten Maßnahme zu unterscheiden. Die Angabe 'angenommen/abgelehnt' wäre eine sinnvolle Ergänzung, ist aber in den Quellen nicht gefordert. Für das Motivationsgespräch fehlt ein eindeutiger Wert; Kurzintervention (771155005) kommt ihm nahe.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 3461-3489, Empf. 4.3 und 4.4, S. 62; dkg-eb-K1-2026-12-11.txt Z. 212, Nr. 1.9.2
- **Vorschlag der Prüfung:** Status (angeboten, angenommen, abgelehnt, durchgeführt) ergänzen und im Mapping Procedure.status bzw. statusReason nennen. Motivationsgespräch als eigene Ausprägung mit Datum führen.
- **Gegenprüfung im Wortlaut:** Richtig ist: Das Element heißt 'Angebot', die Codes bezeichnen Maßnahmen (710081004, 151159008, 719591006), und kein Mapping nennt einen Status. Empf. 4.4 fordert das Anbieten, also ist 'angeboten' nicht von 'durchgeführt' zu trennen. Die Unterscheidung 'angenommen/abgelehnt' verlangt keine der genannten Quellen; sie ist abgeleitet. Motivationsgespräche sind teilweise abbildbar: 771155005 (Kurzintervention), 225323000 (Aufklärung), Datum über Procedure.performed[x]. Die Vermittlung hat mit 395700008 einen eigenen Code.

### tobaccoCessationCounselling (tabak-11)

- **Schwere:** mittel · **Gegenprüfung:** teilweise bestätigt · **Status:** neu (Kein Entwurf. Kandidat 230 tobaccoCessationOutcome (Teilnahme und Ergebnis) ist mit Batch 19 zurückgestellt.)
- **Befund:** Der Trigger endet mit dem Rauchstopp, weil er nur bei aktuell Rauchenden greift. Empf. 4.7.3.2 (A) und S3-LL Kap. 4.2 (S. 62) sehen nach stationärem Beginn aber mindestens einen Monat Weiterbetreuung vor. Der Trigger ist um die Nachbetreuung nach kürzlichem Rauchstopp zu ergänzen. Teilnahme und Ergebnis sind als Kandidat 230 zurückgestellt.
- **Fundstelle:** s3-tabak-3.1.txt Z. 7025-7036, Empf. 4.7.3.2 (A, LoE 1a), S. 160; Z. 2119-2121, Kap. 3.3.5, S. 49; Z. 4636-4643, Empf. 4.4.3.5, S. 106; s3-lungenkarzinom-5.1.txt Z. 3510-3512, Kap. 4.2, S. 62
- **Vorschlag der Prüfung:** Trigger um „nach kürzlichem Rauchstopp (Nachbetreuung, Rückfallprophylaxe)“ erweitern. Folgekontakt und Ergebnis (abstinent, reduziert, Rückfall) als offenen Punkt aufnehmen und Kandidat 230 damit verknüpfen.
- **Gegenprüfung im Wortlaut:** Empf. 4.7.3.2 (A, LoE 1a, S. 160) und S3 Kap. 4.2 (Z. 3510-3512, S. 62) stimmen. Der Trigger greift nur bei 'Smoker' und 'Occasional smoker', das ist belegt. 'Nicht erfassbar' geht zu weit: Die Kardinalität ist 0..*, Folgekontakte lassen sich als weitere Einträge mit Datum führen. Das Ergebnis ist aus dem Verlauf von smokingStatus ableitbar; so steht es auch in 06-frueherkennung.md Z. 847. Teilnahme und Ergebnis sind als Kandidat 230 mit Batch 19 durch Entscheidung zurückgestellt. Craving ist nur Hintergrundtext, die Rückfallprophylaxe Grad 0.

### tobaccoCessationCounselling (dkg-20)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** tobaccoCessationCounselling hat keinen Status (angeboten, angenommen, abgelehnt); ein abgelehntes Angebot ist nicht dokumentierbar. Beratungsgespräche sind über die vorhandenen Codes erfassbar. EB 1.9.2 fehlt als Fundstelle und ist im Bericht 07, Anhang D, schon zum Nachtragen vorgemerkt.
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt, Zeile 212, EB 1.9.2
- **Vorschlag der Prüfung:** Status des Angebots und das Motivationsgespräch abbilden; EB 1.9.2 als Fundstelle ergänzen.
- **Gegenprüfung im Wortlaut:** EB 1.9.2 (Z. 212) stimmt; Status angeboten oder abgelehnt fehlt trotz des Namens Raucherentwöhnungsangebot. Nicht haltbar ist, dass ein Wert für das Gespräch fehlt: 771155005 Brief intervention, 225323000 und 702388001 decken Beratungsgespräche ab, nur ein eigener Code für Motivationsgespräch fehlt. Die Fundstelle EB 1.9.2 ist im Bericht 07, Anhang D (Z. 821), bereits zum Nachtragen vorgemerkt.

### tobaccoCessationCounselling (s3-klinik-psychosozial-04)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Empf. 4.4 (Grad A) verlangt, die pharmakologische Therapie anzubieten; auch das Label lautet Raucherentwöhnungsangebot. Der Wertebereich enthält nur Maßnahmen (z. B. Nikotinersatztherapie, Vareniclin, Beratung), kein Merkmal für angeboten, abgelehnt oder durchgeführt. Ob das geforderte Angebot erfolgte, ist bei abgelehnter Therapie nicht erkennbar.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 3478-3490 (Empf. 4.4, A, LoE 1, S. 62); Z. 3461-3473 (Empf. 4.3, S. 62)
- **Vorschlag der Prüfung:** Status (angeboten / durchgeführt / abgelehnt) als Teilangabe ergänzen, z. B. mit den Statuscodes des Entwurfs psychosocialCounsellingOffer, oder im Element festlegen, dass der Status über Procedure.status bzw. ServiceRequest.status geführt wird.
- **Gegenprüfung im Wortlaut:** Empf. 4.4 (A, LoE 1, S. 62; Z. 3478-3490) verlangt das Anbieten. Die sieben Codes bezeichnen Maßnahmen, keiner steht für angeboten oder abgelehnt; auch die Mappings (Procedure, ServiceRequest, MedicationRequest) legen keine Statusregel fest. Keine issues, keine Ergänzungskopie. Der zurückgestellte Kandidat tobaccoCessationOutcome (Batch 19) betrifft Teilnahme und Ergebnis, nicht das Angebot; den Wert "durchgeführt" damit abstimmen.

### tobaccoCessationCounselling (tabak-09)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** DKG-EB 1.9.2 (Angebot professioneller Tabakentwöhnung für alle rauchenden Pat. mit dokumentierten Motivationsgesprächen) fehlt als Beleg. Der Extraktionsbericht 07 (Anhang D) hat das Nachtragen bereits vorgemerkt, es ist nicht umgesetzt und es gibt keinen Entwurf dazu.
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt Z. 212, Nr. 1.9.2; Vormerkung: 07-tumordokumentation-register.md Z. 821
- **Vorschlag der Prüfung:** Fundstelle DKG-EB K1, Nr. 1.9.2, Auditjahr 2027, ergänzen (source: andere, Grad n/a).
- **Gegenprüfung im Wortlaut:** DKG-EB 1.9.2 (Z. 212) steht so in der Quelle. Weder das Element noch ein Entwurf nennt die Nummer; eine Entwurfskopie von tobaccoCessationCounselling gibt es nicht. Das Nachtragen ist in 07-tumordokumentation-register.md Z. 821 vorgemerkt, der Status ist also 'vorgemerkt, nicht umgesetzt' statt 'neu'. 'andere' ist im Schema als source zulässig. Die Vormerkung bezieht sich auf das EB 2026, beim Nachtragen das Auditjahr angeben.

### tobaccoCessationCounselling (tabak-10)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** Bupropion fehlt als weitere Option (Tabak-LL Empf. 4.4.3.2.1, A; S3-LL Kap. 4.2.1 'zur Verfügung'). Wegen 'z. B.' in Empf. 4.4 und extensible-Bindung ist das eine Ergänzung, kein Fehler. Im Wertebereich fehlen außerdem Codes für Kurs, Telefonberatung und DiGA; Definition und Anleitung nennen sie bereits.
- **Fundstelle:** s3-tabak-3.1.txt Z. 4553-4559, Empf. 4.4.3.2.1, S. 104; Z. 2271-2279, Empf. 4.1.3.4 (A), S. 52; Z. 2305-2312, Empf. 4.1.3.6 (A), S. 53; s3-lungenkarzinom-5.1.txt Z. 3464-3467, Empf. 4.3, S. 62, und Z. 3600-3619, Kap. 4.2.1, S. 64
- **Vorschlag der Prüfung:** Bupropion als dritte Option ergänzen. Cytisin nur als Hinweis (Tabak-LL Grad 0, laut S3-LL in Deutschland nicht vertrieben). Codes für Bupropion, Gruppenkurs, Telefonberatung und digitale Anwendung am MII TermServ prüfen.
- **Gegenprüfung im Wortlaut:** Bupropion fehlt tatsächlich. Empf. 4.4.3.2.1 (A, LoE 1a, S. 104) und S3 Kap. 4.2.1 (S. 64) stimmen. Es ist aber kein Fehler: Empf. 4.4 nennt Nikotinersatz und Vareniclin nur als Beispiele, die Bindung ist extensible. Laut S3 bestätigte das IQWiG den Nutzen nur für Nikotinersatz und Vareniclin, nur diese sind erstattungsfähig. Die DEGAM-Fußnote sieht Bupropion erst nach unzureichendem Nikotinersatz vor. Kurs, Telefonberatung und DiGA stehen in Definition und Anleitung, nur Codes fehlen. ATC-Codes wurden bei der Zweitprüfung 2026-10 bewusst entfernt, also nicht wieder aufnehmen.

### tobaccoCessationCounselling (tabak-13)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Die Referenz zur Tabak-LL stützt sich auch auf Empf. 4.1.3.1 (Kurzberatung, A, LoE 1a), der Locator nennt dafür aber keine Seite. Nummer, Grad und LoE stimmen.
- **Fundstelle:** s3-tabak-3.1.txt Z. 2221-2233, Empf. 4.1.3.1, S. 51
- **Vorschlag der Prüfung:** Im Locator „Empf. 4.1.3.1 (S. 51)“ ergänzen.
- **Gegenprüfung im Wortlaut:** section nennt Empf. 4.1.3.1 (A, LoE 1a), der Locator führt nur 4.4.3.1, 4.4.3.3.1 und 4.7.3.6 mit Seiten auf. Empf. 4.1.3.1 steht auf S. 51 (Z. 2221-2233). Dasselbe gilt für die in section genannte ABC-Methode aus Kap. 4.1.5 (Z. 2434-2438): Auch dafür fehlt die Seite (S. 56).

## 2 Lücken (kein Element im Bestand)

### Lücke: vitalStatus (dkg-08)

- **Schwere:** hoch · **Gegenprüfung:** bestätigt · **Status:** durch-entwurf-abgedeckt (entwuerfe/neu/follow-up/vitalStatus.yaml; Sterbedatum in entwuerfe/neu/palliative/dateOfDeath.yaml)
- **Befund:** Im Bestand fehlen Lebensstatus, Datum der letzten Information und Lost to Follow-up. Die DKG verlangt für alle Zentrumspatient:innen Sterbefälle und Lost to Follow-up sowie den Follow-up-Status mit letzter Aktualisierung; für die Rezertifizierung ist eine Follow-up-Quote von mindestens 80 % gefordert.
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt, Zeile 355, EB 10.6.1; Zeile 350, EB 10.3.2; Zeile 368, EB 10.9.3.b; dkg-datenblatt-K1-1-2026-12-15.txt, Zeile 596
- **Vorschlag der Prüfung:** Entwurf vitalStatus vorrangig zur Freigabe vorlegen; EB 10.3.2 und 10.9.3.b als Fundstellen ergänzen.
- **Gegenprüfung im Wortlaut:** Im Bestand gibt es kein Element für Lebensstatus, letzte Information oder Lost to Follow-up (Suche ohne Treffer). EB 10.6.1, 10.3.2 und 10.9.3.b (mindestens 80 %) sind richtig wiedergegeben. Der Entwurf vitalStatus deckt die Lücke, dateOfDeath das Sterbedatum; EB 10.3.2 und 10.9.3.b fehlen dort als Fundstellen.

### Lücke: tumorStatusFollowUp (dkg-07)

- **Schwere:** mittel · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** In der Phase followup fehlt ein Element für die Gesamtbeurteilung des Tumorstatus (tumorfrei / nicht tumorfrei, mit Datum), aus dem die vier Matrixspalten ableitbar wären. currentTumorStatus (primarycare, oBDS 17.2) trägt die Angabe inhaltlich und ist in der Quellen-Extraktion dafür vorgesehen; nach G1 bräuchte followup ein eigenes Element. Nicht festgelegt ist der Ausgangsstatus nach Abschluss der Primärtherapie (nur Teilangaben in residualTumorClassification und responseAfterChemoradiotherapy, beide Entwurf).
- **Fundstelle:** dkg-datenblatt-K1-1-2026-12-15.txt, Zeile 596 (Spaltenköpfe), Zeilen 611–614 (Fußnote 6), Zeile 621 (obligat)
- **Vorschlag der Prüfung:** Element der Phase followup für die Gesamtbeurteilung des Tumorstatus mit Datum anlegen (Werte nach oBDS 17.2), erstmals nach Abschluss der Primärtherapie, dann je Nachsorgetermin; die vier Matrixspalten daraus und aus recurrenceOrSecondPrimary ableiten.
- **Gegenprüfung im Wortlaut:** Matrixspalten, Fußnote 6 und Pflicht sind richtig belegt (Z. 596, 611-614, 621), und die Phase followup hat kein solches Element. Überzogen ist die Aussage, nichts decke es ab: currentTumorStatus (primarycare, 0..*) ist eine Gesamtbeurteilung mit Werten für rezidivfrei/kein Nachweis, stabil und Progress, wird laut care_process von Onkolog:innen im KIS bei jeder onkologischen Verlaufsbeurteilung erfasst und ist auf oBDS 17.2 gemappt. Der Bericht 07 (Anhang C, Z. 814) ordnet die Matrix ausdrücklich diesem Element zu. Den Ausgangsstatus berühren die Entwürfe residualTumorClassification und responseAfterChemoradiotherapy.

### Lücke: causeOfDeath (dkg-11)

- **Schwere:** mittel · **Gegenprüfung:** bestätigt · **Status:** durch-entwurf-abgedeckt (entwuerfe/neu/palliative/causeOfDeath.yaml)
- **Befund:** Die Matrix trennt tumorbedingt verstorben von nicht tumorbedingt verstorben bzw. Todesursache unbekannt. Im Bestand gibt es dafür kein Element.
- **Fundstelle:** dkg-datenblatt-K1-1-2026-12-15.txt, Zeile 596 (Spaltenköpfe); dkg-eb-K1-2026-12-11.txt, Zeile 355, EB 10.6.1
- **Vorschlag der Prüfung:** Entwurf zur Freigabe vorlegen und klarstellen, dass er auch für Todesfälle während der Nachsorge gilt (Phase palliative); Verweis von vitalStatus setzen.
- **Gegenprüfung im Wortlaut:** Die Matrixspalten (Z. 596) trennen tumorbedingt von nicht tumorbedingt bzw. unbekannt, im Bestand fehlt ein Element. Der Entwurf causeOfDeath (palliative) deckt es mit J/N/U nach oBDS 20.2 ab und zitiert die Matrix. Auf vitalStatus verweist er nicht. EB 10.6.1 verlangt nur Sterbefälle, nicht die Ursache; Beleg ist die Matrix.

### Lücke: oncologicalBaselineScreening (dkg-21)

- **Schwere:** mittel · **Gegenprüfung:** bestätigt · **Status:** durch-entwurf-abgedeckt (entwuerfe/neu/treatment/oncologicalBaselineScreening.yaml; entwuerfe/neu/follow-up/psychosocialDistressScreening.yaml; entwuerfe/neu/surveillance/malnutritionScreening.yaml)
- **Befund:** EB 1.2.13 verlangt ein onkologisches Basisscreening mit vier Kerndimensionen (psychosoziale Belastungen, körperliche Symptome, Mangelernährungsrisiko, sozialrechtliche Fragen) bei Erstkontakt und im weiteren Verlauf. Im Bestand der Phase followup deckt nur distressThermometerScore eine Dimension teilweise ab. Der Entwurf liegt in treatment und bezeichnet die Anforderung als Vorschau, nicht final; K1 liegt seit 11.12.2026 vor.
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt, Zeile 151, EB 1.2.13; Zeilen 44–46 (Auditjahr, Version, Stand)
- **Vorschlag der Prüfung:** Vorschau-Hinweise in den Entwürfen streichen und K1 vom 11.12.2026 zitieren; ein Element für followup nach Entscheidung r4-10 bei Bearbeitung der Phase prüfen.
- **Gegenprüfung im Wortlaut:** EB 1.2.13 (Z. 151) nennt die vier Kerndimensionen, Erstkontakt und weiteren Verlauf; K1 trägt Stand 11.12.2026 (Z. 44-46). In followup gibt es als Screening nur distressThermometerScore. Der Entwurf kennzeichnet K1 noch als Vorschau vom 17.09.2026, nicht final. Aufnahme in treatment und die spätere Prüfung weiterer Phasen sind entschieden (Entscheidung 16 a), r4-4, r4-10); die Nachprüfung an der finalen Fassung ist vorgesehen und jetzt fällig.

### Lücke: tobaccoExposureQuantity (tabak-02)

- **Schwere:** mittel · **Gegenprüfung:** teilweise bestätigt · **Status:** neu (Teilweise: screeningProgramEnrolment issues[0] nennt Packungsjahre, Rauchdauer und Karenzdauer als fehlend, nur für die Zulässigkeitsprüfung. Kandidat 207 packYears ist mit Batch 16 (Früherkennung) zurückgestellt.)
- **Befund:** Konsummenge und Konsumzeiten sind im Katalog nicht erfassbar. Packungsjahre nach S3 Kap. 6.2 sind als Kandidat 207 zurückgestellt. Neu ist nur DKG-EB 2.1.2 als Beleg außerhalb der Früherkennung (Empfehlung: Jahr Beginn, Jahr Ende, Packungen, Packungsjahre). Anhang 2 der Tabak-LL stützt Rauchbeginn, Raucherjahre, Menge pro Tag und Packungsjahre, nicht das Datum des Rauchstopps.
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt Z. 219, Nr. 2.1.2; s3-lungenkarzinom-5.1.txt Z. 6651-6654, Kap. 6.2, S. 112 (Hintergrundtext); s3-tabak-3.1.txt Z. 10817-10821, Anhang 2, S. 242, und Z. 2089, Kap. 3.3.5, S. 48
- **Vorschlag der Prüfung:** Eigenes Element oder Komponenten zu smokingStatus vorsehen: Zigaretten/Tag, Beginn, Ende (Rauchstopp-Datum), Packungsjahre. Bei der Wiedervorlage von Kandidat 207 DKG-EB 2.1.2 als zusätzlichen Beleg außerhalb der Früherkennung vorlegen.
- **Gegenprüfung im Wortlaut:** Die Lücke besteht: Packungsjahre kommen in den Elementen und Entwürfen nur in smokingStatus (Mapping-Hinweis) und in screeningProgramEnrolment vor. DKG-EB 2.1.2 (Z. 219) und S3 Kap. 6.2 (Z. 6651-6654, S. 112) stimmen. Falsch ist, Anhang 2 der Tabak-LL enthalte alle Angaben: Er fragt Lebensjahr des Rauchbeginns, Raucherjahre, Zahl pro Tag, heutigen Konsum und Packungsjahre ab, aber kein Jahr des Endes und kein Rauchstopp-Datum. DKG-EB 2.1.2 nennt 'Packungen', nicht Zigaretten pro Tag, und nur als Empfehlung. Der Status 'neu' gilt nur für den DKG-Beleg: Kap. 6.2 ist Kandidat 207 packYears, mit Batch 16 durch Entscheidung zurückgestellt (00-uebersicht.md Z. 116). Auch cigaretteConsumptionPeriod, cigarettesPerDayInPeriod und smokingInterruptionPeriod liegen als Screening-Entwürfe vor.

### Lücke: smokingHistoryDiagnostics (tabak-04)

- **Schwere:** mittel · **Gegenprüfung:** bestätigt · **Status:** neu (Nur als Hinweis: Entwurf smokingStatus (ergaenzungen/follow-up), issues[3], nennt die Geltung ab Diagnose und Entscheidung G1, aber weder Empf. 3.1 noch Kap. 6.2.)
- **Befund:** Empf. 3.1 (EK, modifiziert 2026) verlangt bei jedem Lungenkarzinom die Anamnese von Rauchen, beruflichen Noxen und Familienanamnese. Für die beiden letzten gibt es Entwürfe in diagnostics, für das Rauchen nicht. smokingStatus liegt in followup und zitiert Empf. 3.1 nicht.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 2214-2222, Empf. 3.1, Kap. 3.7, S. 42; ergänzend Z. 6651-6654, Kap. 6.2, S. 112
- **Vorschlag der Prüfung:** Nach Entscheidung G1 ein eigenes Raucheranamnese-Element in diagnostics anlegen (Beleg Empf. 3.1, Kap. 6.2). Mindestens Empf. 3.1 im offenen Punkt des Entwurfs smokingStatus nachtragen.
- **Gegenprüfung im Wortlaut:** Empf. 3.1 (EK, modifiziert 2026, S. 42, Z. 2214-2222) nennt Rauchen, berufliche Noxen und Familienanamnese. In diagnostics gibt es nur occupationalHistory, occupationalCarcinogenExposure und familyHistoryOfCancer; initialClinicalEvaluation nennt das Rauchen nicht. smokingStatus (Bestand und Entwurf) zitiert Empf. 3.1 nicht. covered_by ist unvollständig: patientContactMasterData (primarycare) führt Empf. 3.1 einschließlich Rauchen schon als offenen Punkt, schlägt dort aber nur ein Element zur Arbeitsanamnese vor. Packungsjahre nach Kap. 6.2 sind Kandidat 207 (zurückgestellt). Empf. 3.1 verlangt das Erfragen, nicht die Dokumentation.

### Lücke: followUpInformationSource (dkg-10)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** Die Matrix trennt Follow-up-Daten vom Krebsregister und vom Zentrum (bzw. Quelle nicht bekannt). Diese Quelle erfasst kein Element; vitalStatus nennt sie nur im Mapping-Hinweis. Die Aufteilung auf die Spalten O und P ist damit nicht ableitbar, die Follow-up-Quote selbst schon (Status und Datum der letzten Information).
- **Fundstelle:** dkg-datenblatt-K1-1-2026-12-15.txt, Zeile 596 (Spaltenköpfe), Zeilen 607–609 (Fußnoten 3 und 4); dkg-eb-K1-2026-12-11.txt, Zeile 365, EB 10.9.1
- **Vorschlag der Prüfung:** Quelle der letzten Information als Komponente in vitalStatus aufnehmen (Krebsregister, Zentrum, Quelle nicht bekannt, keine Rückmeldung); die Quote gehört in die Auswertungsschicht.
- **Gegenprüfung im Wortlaut:** Die Spalten und das Verbot doppelter Zuordnung stimmen (Z. 596, 609); Quelle der Information ist kein Wert und keine Komponente von vitalStatus. Falsch ist, dass die Follow-up-Quote ohne Quelle nicht ableitbar sei: Sie ist (O + P) / N, braucht also nur, ob eine Rückmeldung vorliegt, und das ergibt sich aus Status und Datum der letzten Information.

### Lücke: Histologische Sicherung bei Rezidivverdacht (onkopedia-02)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** Für das lokoregionäre Rezidiv fehlen ein Verfahren der Gewebesicherung außer Bronchoskopie (z. B. transthorakale Biopsie, EBUS) und die Angabe, ob das Rezidiv histologisch gesichert ist (Onkopedia SCLC Kap. 10.2, Kap. 6.1.2.1). Die Diagnosesicherung ist in der Entwurfskopie von recurrenceOrSecondPrimary bereits als Prüfpunkt genannt, dort nur mit ENCR als Fundstelle; Onkopedia SCLC ergänzen.
- **Fundstelle:** onkopedia-sclc.txt Z. 583 (Kap. 10.2, Text nach Tab. 9), Z. 455 und 456 (Kap. 6.1.2.1)
- **Vorschlag der Prüfung:** Entscheiden: eigenes followup-Element (Verfahren und Ergebnis der Rezidivsicherung, dependsOn recurrenceOrSecondPrimary) oder Teilangabe Diagnosesicherung an recurrenceOrSecondPrimary. Der offene Punkt in dessen Entwurfskopie nennt die Diagnosesicherung bisher nur als ENCR-Zusatzfundstelle; Onkopedia SCLC Kap. 10.2 und 6.1.2.1 dort ergänzen.
- **Gegenprüfung im Wortlaut:** Die Quellen stimmen (SCLC Z. 583; Z. 456 „nach histologischer Sicherung“). Z. 455 betrifft aber den intrapulmonalen Zweittumor, nicht das Rezidiv. Ein Zweittumor ist ein neuer Primärtumor, und der Entwurf diagnosisConfirmationMethod gilt je Primärtumor; dieser Fall wäre dort also abgedeckt. Das histologische Ergebnis einer Biopsie ist über tumorHistology (primarycare, 0..*, Ergänzung bei Rebiopsie) abbildbar. Offen bleiben das Verfahren außer Bronchoskopie und die Angabe „Rezidiv gesichert ja/nein“. Letztere steht als Prüfpunkt „Diagnosesicherung“ schon in der Entwurfskopie recurrenceOrSecondPrimary. Der Abgleich vom 2026-10-13 führte die Lücke bereits (N5 „MISSING“, Vorschlag recurrenceWorkup); umgesetzt wurden laut audit-log §13.2 nur PET-CT und Bronchoskopie. Eine dokumentierte Ablehnung des Rests habe ich nicht gefunden. Status: teilweise durch Entwurf abgedeckt (ergaenzungen/follow-up/recurrenceOrSecondPrimary.yaml).

### Lücke: postTherapyComplicationTreatment (s3-klinik-psychosozial-09)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** Die Behandlung posttherapeutischer Komplikationen (Empf. 16.4 EK, 16.5 B) ist im Katalog nicht erfasst. Eine Dokumentationspflicht leitet sich daraus nicht ab; ob eine Teilangabe nötig ist, ist eine optionale Entscheidung.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 28580-28592 (Empf. 16.4, EK, S. 497); Z. 28597-28606 (Empf. 16.5, A/B, LoE 2, S. 497)
- **Vorschlag der Prüfung:** Entscheiden, ob die Behandlung als Teilangabe zu postTherapyComplication (z. B. eingeleitet ja/nein, Art) erfasst oder als bewusst nicht erfasst in issues vermerkt wird.
- **Gegenprüfung im Wortlaut:** Empf. 16.4 und 16.5 sagen "erfasst und behandelt" (Z. 28583-28586, 28600-28603), und ein Element für die Behandlung wurde weder im Bestand noch in den Entwürfen gefunden. Verlangt wird aber die Behandlung, nicht ihre Dokumentation. Der Abgleich von Kap. 16 mit den 34 followup-Elementen (Teil 03) nennt für beide Empfehlungen nur das Bezugsdatum als Lücke. Das ist eine Modellierungsoption, kein Fehler des Katalogs.

### Lücke: tobaccoDependenceSeverity (tabak-05)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** durch-entwurf-abgedeckt (entwuerfe/ergaenzungen/primary-care/standardizedAssessmentScore.yaml (SNOMED 762991003), nur Phase primarycare)
- **Befund:** Empf. 3.2.3.2 der Tabak-LL (A, LoE Ib) verlangt den Fagerström-Test (FTZA) zur weiterführenden Diagnostik. Im Bestand ist der Punktwert nicht erfassbar. tobaccoCessationCounselling nennt nur die Erstattungsschwelle von 6 Punkten als Text.
- **Fundstelle:** s3-tabak-3.1.txt Z. 1680-1700, Empf. 3.2.3.2, S. 39 f.; Fragebogen Z. 10838-10892, Anhang 2, S. 243 f.
- **Vorschlag der Prüfung:** Entwurf übernehmen und um Empf. 3.2.3.2 als Beleg ergänzen. tobaccoCessationCounselling darauf verweisen lassen. Klären, ob nach G1 ein Element in followup nötig ist.
- **Gegenprüfung im Wortlaut:** Empf. 3.2.3.2 (A, LoE Ib, S. 39 f.) und der Fragebogen (S. 243 f.) stimmen. Im Bestand steht der Test nur als Text in tobaccoCessationCounselling. Der Entwurf standardizedAssessmentScore ergänzt SNOMED 762991003, nur für primarycare. Der Status 'durch-entwurf-abgedeckt' trifft zu. Die Empfehlung gilt für die weiterführende Diagnostik, nicht für alle Rauchenden. Laut S3-LL Lungenkarzinom (Z. 3608-3610, S. 64) soll Pharmakotherapie unabhängig vom Schweregrad angeboten werden.

### Lücke: readinessToQuitSmoking (tabak-07)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** Aufhörbereitschaft und frühere Aufhörversuche sind nicht erfassbar. Die Tabak-LL nennt sie nur im Hintergrundtext (Kap. 3.2.5, S. 41; Kap. 3.3.5, S. 48) und im Anamnesebogen (Anhang 2, S. 243). Die S3-LL Lungenkarzinom macht Beratung und Pharmakotherapie nicht davon abhängig (Empf. 4.3, 4.4). Mögliche Ergänzung, keine Pflichtlücke.
- **Fundstelle:** s3-tabak-3.1.txt Z. 1741-1742, Kap. 3.2.5, S. 41 (Hintergrundtext); Z. 2235-2243, Empf. 4.1.3.2, S. 51; Z. 2258-2265, Empf. 4.1.3.3, S. 52; Z. 2093-2097, Kap. 3.3.5, S. 48; Z. 10831-10834, Anhang 2, S. 243
- **Vorschlag der Prüfung:** Element oder Komponente „Aufhörbereitschaft“ prüfen, dazu Anzahl und Hilfsmittel früherer Aufhörversuche. Belegstärke kennzeichnen: Erhebung nur Hintergrundtext, Interventionen Grad B.
- **Gegenprüfung im Wortlaut:** Die Fundstellen stimmen, und der Katalog hat kein Feld dafür. Die Erhebung ist aber nur Hintergrundtext der abgelaufenen Tabak-LL; die Grad-B-Empfehlungen betreffen Interventionen. Für das Lungenkarzinom hängt das Angebot nicht von der Bereitschaft ab: Empf. 4.3 und 4.4 (A) gelten für alle Rauchenden. Das dort genannte ABC-Schema kommt laut Tabak-LL ohne Abfrage der Motivation aus (Z. 2442-2445); nur die 5A-Methode fragt sie ab. Es ist damit eine mögliche Ergänzung, keine Abweichung.

## 3 Korrekturen an noch nicht freigegebenen Entwürfen

### vitalStatus (dkg-09)

- **Schwere:** mittel · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Der Entwurf setzt in Definition und Erfassungshinweis fehlende Information mit Lost to Follow-up gleich. Seine eigene Werteliste trennt aber A (nicht mehr auffindbar, lost to follow-up) von X (unbekannt). Auch die DKG setzt das nicht gleich: Die Matrix hat eine eigene Spalte Keine Rückmeldung, und bei Matrizen vom Krebsregister gelten Patient:innen ohne meldepflichtiges Ereignis am Stichtag als tumorfrei (passives Follow-up). Das Zitat der Fußnote 9 im Entwurf bricht vor dieser Aussage ab.
- **Fundstelle:** dkg-datenblatt-K1-1-2026-12-15.txt, Zeile 619 (Fußnote 9), Zeile 596 (Spalte Keine Rückmeldung); dkg-eb-K1-2026-12-11.txt, Zeile 355, EB 10.6.1
- **Vorschlag der Prüfung:** Satz zu fehlender Information streichen; A nur bei erfolgloser Nachverfolgung, sonst X. Fußnote 9 vollständig wiedergeben und beide DKG-Fundstellen auf K1 bzw. K1-1 umstellen.
- **Gegenprüfung im Wortlaut:** Definition und Erfassungshinweis des Entwurfs setzen fehlende Information mit Lost to Follow-up gleich, die eigene Werteliste trennt A (lost to follow-up) von X (unbekannt). Die Matrix führt Keine Rückmeldung als eigene Spalte (Z. 596); Fußnote 9 (Z. 619) wertet beim Registerbezug fehlende Ereignisse als tumorfrei. Das Zitat im Entwurf endet vor dieser Aussage. Entscheidung r3-8 betrifft nur die Werteliste, nicht diesen Satz.

### psychosocialDistressScreening (dkg-14)

- **Schwere:** mittel · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Die Entwürfe psychosocialDistressScreening und distressThermometerScore zitieren aus EB 1.4.2 (J2) Passagen, die in K1 gestrichen sind: Screening zu psychischen Belastungen, Ergebnis dokumentieren und Anteil der überschwellig Belasteten darstellen. K1 verlangt ein Screening zu psychosozialen Belastungen im Rahmen des onkologischen Basisscreenings. Die Quote überschwellig Belasteter ist nur noch Empfehlung in EB 1.2.13; die offenen Punkte beider Entwürfe leiten sie noch aus EB 1.4.2 ab.
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt, Zeile 165, EB 1.4.2 (Streichungen); Zeile 151, EB 1.2.13
- **Vorschlag der Prüfung:** Zitat und offene Punkte auf EB 1.4.2 und 1.2.13 in Version K1 umstellen, Kennzahl 5 auf Datenblatt K1-1.
- **Gegenprüfung im Wortlaut:** In EB 1.4.2 (Z. 165) sind psychischen, Ergebnis dokumentieren und Anteil der überschwellig Belasteten gestrichen; neu ist das Screening im Rahmen des Basisscreenings. EB 1.2.13 (Z. 151) empfiehlt die Quote nur noch. Beide Entwürfe zitieren genau die gestrichenen Passagen und leiten den Anteil in den offenen Punkten aus 1.4.2 ab. Weiterhin verlangt 1.4.2, die Versorgung der überschwellig Belasteten fortlaufend zu dokumentieren.

### prophylacticCranialIrradiationStatus (dkg-23)

- **Schwere:** mittel · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Der Ergänzungsentwurf belegt den PCI-Status mit DKG-Kennzahl 27 nach J2.1. In K1-1 ist Kennzahl 27 die Chemo-Immuntherapie bei SCLC Stadium IV; eine Kennzahl zur prophylaktischen Schädelbestrahlung enthält K1-1 nicht mehr. Fundstelle und offener Punkt sind für das Auditjahr 2027 falsch zugeordnet.
- **Fundstelle:** dkg-datenblatt-K1-1-2026-12-15.txt, Zeile 521, Kennzahl 27 (Textsuche nach PCI und Schädel ohne Treffer)
- **Vorschlag der Prüfung:** Kennzahl 27 aus Fundstelle und offenem Punkt streichen oder als nur bis Auditjahr 2026 gültig kennzeichnen; QI 15 der S3-LL bleibt als Beleg.
- **Gegenprüfung im Wortlaut:** K1-1 Z. 521: Kennzahl 27 ist die Chemo-Immuntherapie bei SCLC Stadium IV; die Suche nach PCI, Schädel und Hirn ergibt im Datenblatt keinen Treffer. Der Entwurf belegt den Status mit Kennzahl 27 aus J2.1 in Fundstelle und offenem Punkt. Für das Auditjahr 2026 war das richtig, ab 2027 nicht mehr. QI 15 steht weiter in der S3-LL 5.1 (Z. 29587).

### smokingStatus (tabak-12)

- **Schwere:** mittel · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Der Entwurf will „ehemals“ als Rauchstopp mindestens 1 Jahr vor der Diagnose definieren. Diese Definition gilt dem Status bei Diagnose. In der Nachsorge würde ein Rauchstopp bei oder nach Diagnose damit nicht als „ehemals“ gelten. Gerade diese Gruppe unterscheidet die S3-LL von weiter Rauchenden, weil das Zweitkarzinomrisiko deutlich niedriger ist.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 3802-3815, Kap. 4.2.3.4, S. 67; Entwurf: ergaenzungen/follow-up/smokingStatus.yaml, letzter offener Punkt
- **Vorschlag der Prüfung:** Im Entwurf festhalten, dass die ICHOM-Definition nur für den Status bei Diagnose gilt. Für followup „ehemals“ auf den Erhebungszeitpunkt beziehen und das Rauchstopp-Datum mitführen.
- **Gegenprüfung im Wortlaut:** Der letzte offene Punkt im Entwurf schlägt 'ehemals' als Rauchstopp mindestens 1 Jahr vor der Diagnose vor. Der Extraktionsbericht 08 (Z. 336) hält fest, dass ICHOM den Status bei Diagnose meint; dieser Bezug fehlt im Entwurf. S3 Kap. 4.2.3.4 (S. 67, Z. 3802-3815) unterscheidet Patient:innen mit Rauchstopp nach der Diagnose von weiter Rauchenden (HR 0,31). Für followup würde die Definition diese Gruppe falsch zuordnen. Es ist nur ein offener Punkt, noch keine umgesetzte Definition.

### recurrenceOrSecondPrimary (dkg-04)

- **Schwere:** niedrig · **Gegenprüfung:** teilweise bestätigt · **Status:** neu
- **Befund:** Der Entwurf zitiert für 1b und EB 1.2.6.a den Stand Auditjahr 2026 und für 1c eine Vorschau. Mit K1 (11.12.2026) und K1-1 (15.12.2026) liegen die Fassungen für 2027 vor: 1b zählt nur noch Lokalrezidive, 1c Fernmetastasen. Die in Entscheidung 16 a) vorgesehene Nachprüfung ist jetzt fällig. Den Inhalt der neuen Definition nennt der offene Punkt schon, die Fundstellen nicht.
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt, Zeile 142, EB 1.2.6.a; dkg-datenblatt-K1-1-2026-12-15.txt, Zeilen 449–450, Kennzahlen 1b und 1c
- **Vorschlag der Prüfung:** Im Entwurf alle drei Fundstellen und den offenen Punkt auf EB K1 und Datenblatt K1-1 umstellen; 1b und 1c getrennt zitieren.
- **Gegenprüfung im Wortlaut:** Die Fundstellen stehen tatsächlich auf J2.1, J2 und K1.1-Vorschau, und 1b zählt in K1-1 nur noch das Lokalrezidiv. Die Beschränkung auf UICC-Stadium I fehlt aber nur im Zitat; der offene Punkt des Entwurfs nennt sie. Die J2-Angaben sind korrekt als Auditjahr 2026 gekennzeichnet. Die erneute Prüfung nach Erscheinen der finalen Fassung ist in Entscheidung 16 a) vorgesehen.

### causeOfDeath (dkg-12)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Definition und Erfassungshinweis des Entwurfs fragen nach dem Tod an der Tumorerkrankung; das lässt sich als nur das Lungenkarzinom lesen. Die DKG zählt den tumorbedingten Tod bezüglich jeder Tumorentität, also auch den Tod an einem Zweitmalignom.
- **Fundstelle:** dkg-datenblatt-K1-1-2026-12-15.txt, Zeile 596, Spalte Tumorbedingt gestorben
- **Vorschlag der Prüfung:** Formulieren: an einer Tumorerkrankung (jeder Entität) oder deren Folgen; Fundstelle auf Datenblatt K1-1 umstellen.
- **Gegenprüfung im Wortlaut:** Definition und Erfassungshinweis sagen an der Tumorerkrankung; die Matrixspalte gilt bezüglich jeder Tumorentität (Z. 596), oBDS 20.2 spricht von einer Tumorerkrankung. Der Entwurf zitiert beide Stellen richtig, nur die eigene Formulierung ist enger lesbar. Es geht um den Wortlaut eines Entwurfs, daher niedrig.

### dischargeConversation (dkg-18)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Der Entwurf nennt in Codierungshinweis, Erfassungshinweis und Zitat die Übergabe eines Nachsorgepasses. K1 hat diesen Zusatz gestrichen; verlangt ist nur noch der individuelle Nachsorgeplan als Gesprächsthema. Zitiert wird die Version J2.
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt, Zeile 186, EB 1.6.4 (Streichung)
- **Vorschlag der Prüfung:** Nachsorgepass aus Codierungs- und Erfassungshinweis streichen; EB 1.6.4 und 2.1.8 nach K1 zitieren.
- **Gegenprüfung im Wortlaut:** In K1 ist der Zusatz zur Übergabe des Nachsorgepasses gestrichen (Z. 186). Der Entwurf nennt ihn in value_set.notes, instruction_de und im Zitat aus J2. Da er dort nur mit ggf. steht, ist die Folge gering. EB 2.1.8 ist in den für den Entwurf zitierten Teilen unverändert (Z. 225).

### tumorBoardPresentation (dkg-24)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Der Entwurf fragt, wie die Vorstellung bei Rezidiv oder Fernmetastasen nach Kennzahl 2b erfasst wird, und zitiert Kennzahl 2a. K1 hat 2b gestrichen; im Datenblatt K1-1 gibt es nur noch Kennzahl 2 für Primärfälle. Die Vorstellungspflicht bei neuem Rezidiv oder Fernmetastasierung besteht nach EB 1.2.4 weiter.
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt, Zeile 142, EB 1.2.6.a (Streichung), Zeile 140, EB 1.2.4; dkg-datenblatt-K1-1-2026-12-15.txt, Zeile 451, Kennzahl 2
- **Vorschlag der Prüfung:** Offenen Punkt auf EB 1.2.4 stützen, Kennzahl 2a in 2 ändern und 2b streichen.
- **Gegenprüfung im Wortlaut:** In EB 1.2.6.a (Z. 142) ist Kennzahl 2b gestrichen, das Datenblatt führt nur Kennzahl 2 (Z. 451); EB 1.2.4 (Z. 140) verlangt die Vorstellung bei neuem Rezidiv oder Fernmetastasierung weiter, und der Entwurf zitiert 1.2.4 bereits. Hinweis: Der Erhebungsbogen K1 schreibt bei den Primärfällen weiterhin Kennzahl 2a, nur das Datenblatt 2. Beim Umstellen daher das Datenblatt K1-1 als Quelle der Nummer nennen.

### standardizedAssessmentScore (Entwurf primary-care) (tabak-06)

- **Schwere:** niedrig · **Gegenprüfung:** bestätigt · **Status:** neu
- **Befund:** Der offene Punkt im Entwurf sagt zum Fagerström-Test, eine Empfehlung zur Erhebung gebe es nicht und die Quelle nenne keinen Wertebereich. Das gilt nur für die S3-LL Lungenkarzinom. Die dort in Kap. 4.2.1 in Bezug genommene Tabak-LL empfiehlt den Test mit Grad A und gibt Punktwerte von 0 bis 10 mit vier Stufen an.
- **Fundstelle:** s3-tabak-3.1.txt Z. 1680-1700, Empf. 3.2.3.2 (A, LoE Ib), S. 39 f.; Z. 10889-10892, Anhang 2, S. 244; Verweis: s3-lungenkarzinom-5.1.txt Z. 3570-3573, S. 63
- **Vorschlag der Prüfung:** Satz im Entwurf berichtigen, Fundstelle Empf. 3.2.3.2 ergänzen und Wertebereich 0–10 eintragen. Hinweis aufnehmen: Die Erstattung wertet ab 6 Punkten als schwer, die Tabak-LL nennt 6–7 „mittlere bis starke“ und erst 8–10 „starke Abhängigkeit“.
- **Gegenprüfung im Wortlaut:** Der offene Punkt im Entwurf sagt, eine Empfehlung zur Erhebung gebe es nicht und die Quelle nenne keinen Wertebereich. Er beginnt mit 'Laut S3-LL Lungenkarzinom', für diese Quelle stimmt das. Als allgemeine Aussage ist es falsch: Empf. 3.2.3.2 ist Grad A, Anhang 2 (Z. 10889-10892, S. 244) nennt 0-2, 3-5, 6-7 und 8-10 Punkte. Die S3-LL Lungenkarzinom verweist in Kap. 4.2.1 (S. 63) auf die Tabak-LL. Die abweichende Schwelle (ab 6 Punkten 'schwer' bei der Erstattung) ist richtig beschrieben. Es ist eher eine missverständliche Aussage als ein Widerspruch. Beim Nachtragen angeben, dass die Gültigkeit der Tabak-LL abgelaufen ist.

## 4 Widerlegte Befunde (nichts zu tun)

### Lücke: selfHelpGroupInformation (dkg-22)

- **Schwere:** niedrig · **Gegenprüfung:** widerlegt · **Status:** durch-entwurf-abgedeckt (entwuerfe/neu/follow-up/selfHelpGroupInformation.yaml)
- **Befund:** EB 1.6.9 sieht den Zugang zu Selbsthilfegruppen in allen Phasen der Therapie vor. Im Bestand der Nachsorge fehlt dazu ein Element. EB 1.6.8 und 1.6.9 sind Strukturvorgaben für das Zentrum (Benennung, Vereinbarung) und verlangen keine patientenbezogene Dokumentation.
- **Fundstelle:** dkg-eb-K1-2026-12-11.txt, Zeilen 190–191, EB 1.6.8 und 1.6.9
- **Gegenprüfung im Wortlaut:** Keine Abweichung von der DKG-Quelle: EB 1.6.8 und 1.6.9 (Z. 190-191) regeln Benennung und schriftliche Vereinbarungen des Zentrums, nicht die Dokumentation je Patient:in; der Befund räumt das selbst ein. Die Lücke ergibt sich aus der S3-LL Psychoonkologie (Empf. 4.7, QI 2) und ist mit diesen Fundstellen im Entwurf selfHelpGroupInformation abgedeckt (ergaenzungen-22). Es bleibt nichts zu tun.

### Lücke: skeletalMriFollowUp (s3-bildgebung-plan-06)

- **Schwere:** niedrig · **Gegenprüfung:** widerlegt · **Status:** neu
- **Befund:** Tab. 44 nennt die MRT in der Nachsorge für Hirn- und Knochenmetastasen. Der Katalog bildet nur die Schädel-MRT ab. Es ist die einzige Zeile der Tab. 44 ohne vollständiges Gegenstück. Die Lücke ist als Kandidat skeletalMriFollowUp (Priorität C) dokumentiert, es gibt aber weder einen Entwurf noch einen offenen Punkt in einem Element.
- **Fundstelle:** s3-lungenkarzinom-5.1.txt Z. 28737, Tab. 44 (Zeile MRT), S. 499 (Indikationstabelle ohne Empfehlungsgrad)
- **Gegenprüfung im Wortlaut:** Die Lücke besteht (Tab. 44, Z. 28737), ist aber nicht neu und nicht unentschieden. skeletalMriFollowUp ist Kandidat Nr. 218 in Batch 18 (00-uebersicht.md Z. 717-726). Die Maintainer:in hat Batches 17 und 18 am 2026-12-04 zurückgestellt (Entscheidung 10 a). Status: dokumentierte Maintainer-Entscheidung, nicht neu aufrollen. Hinweis: Die Begründung (Warten auf Kap. 6.7 und 15) passt nicht zu diesem Kandidaten, der auf Kap. 16.4 beruht; im Audit-Log wurde die Zurückstellung nicht gefunden.

## 5 Zusatzhinweise der Gegenprüfung (nicht noch einmal gegengeprüft)

- prophylacticCranialIrradiationStatus und brainMriUnderTherapy: Die S3 macht eine Aussage zur MRT nach PCI, die im Katalog fehlt. Nach durchgeführter PCI erübrigen sich weitere regelmäßige Schädel-MRT-Kontrollen, bei Verzicht sollten sie alle 3 Monate erfolgen (s3-lungenkarzinom-5.1.txt Z. 25509-25511, Kap. 9.6.3.1, Hintergrundtext zum ED-SCLC ohne Grad, S. 443; ergänzend Z. 25716-25717, S. 447). Das Audit-Log führt die MRT nach PCI als offenen Punkt und nennt nur, dass Onkopedia keine Vorgabe macht (docs/audit-log.md Z. 525, §13.8 Nr. 4). Schwere: niedrig.
- distressThermometerScore und ecogPerformanceStatus: Kardinalität 0..1 (jeweils YAML Z. 13), obwohl die eigene Frequenz wiederholte Erhebung vorsieht (Q3M-Y1-Y2;Q6M-Y3-Y5 bzw. per-encounter). Andere wiederholt erhobene followup-Elemente und der Entwurf psychosocialDistressScreening stehen auf 0..*. Gleiche Art wie s3-klinik-psychosozial-02; bezogen auf den Visitenrhythmus aus Empf. 16.7 (Z. 28643-28653, S. 498). Vorbehalt: Der Bezugsrahmen der Kardinalität ist katalogweit offen (docs/audit-log.md Z. 842). Schwere: niedrig.
- curativeRecurrencePotential, definition_de: Die Definition macht die ergänzende Rezidivdiagnostik (PET-CT, histologische Sicherung) zur möglichen Folge eines „ja“ der Tumorkonferenz („kann … ergänzt werden“). Onkopedia SCLC Kap. 10.2 (onkopedia-sclc.txt Z. 583) verlangt sie schon beim Verdacht auf ein lokalisiertes oder lokal behandelbares Rezidiv („ist … zu ergänzen“), also vor der Einschätzung des kurativen Potenzials. Reihenfolge und Verbindlichkeit sind falsch wiedergegeben. Vorschlag: Satzteil streichen oder als Voraussetzung der Einschätzung formulieren. Schweregrad niedrig bis mittel, kein offener Punkt im Element.
- petCtFollowUp, care_process.trigger und definition_de: Das PET-CT vor der Resektion des persistierenden oder wieder progredienten Primärtumors nach Radiochemotherapie (SCLC LD) fehlt. Onkopedia SCLC Kap. 6.1.2.1 (onkopedia-sclc.txt Z. 457) nennt es zum Ausschluss eines N2-/N3-Befalls. Der Trigger kennt nur den erneuten thoraxchirurgischen Eingriff bei Rezidiv/Zweittumor und den Rezidivverdacht; ein persistierender Primärtumor ist keines von beiden. Die Stelle ist im Element bereits zitiert. Schweregrad niedrig, zusammen mit onkopedia-03 und onkopedia-09 umsetzen.
- tobaccoCessationCounselling (Phasenlücke, Gegenstück zu tabak-04): Empf. 4.3 und 4.4 gelten ab der Diagnose, das Element gibt es nur in followup. Die S3-LL Lungenkarzinom betont den frühen Beginn (Z. 3535-3537, S. 63) und die Entwöhnung vor der Operation (Z. 3709-3717, Kap. 4.2.3.1, S. 66; Z. 11160-11163, Kap. 6.7.7). Die Tabak-LL fordert sie bei geplanter Operation (Empf. 4.7.3.3, A, LoE 1a, Z. 7041-7054, S. 160 f.). Dazu Empf. 9.14 (B, LoE 3, Z. 24474 ff., S. 424): Rauchstopp unter Chemo-Strahlentherapie. In diagnostics und treatment gibt es weder Element noch Entwurf. Der Bericht 01 (Nr. 7, Hinweise) vermerkt die Geltung ab Diagnose, das Element hat dazu keinen offenen Punkt. Vorschlag: offenen Punkt mit Verweis auf Entscheidung G1 ergänzen, Element für treatment prüfen.
- Weitere Entwürfe mit verschobenen oder entfallenen DKG-Kennzahlen (gleiche Art wie dkg-23). In K1-1 (dkg-datenblatt-K1-1-2026-12-15.txt) ist die Chemo-Immuntherapie bei SCLC Kennzahl 27 (Z. 521), die PD-L1-Testung im Stadium III Kennzahl 28 (Z. 524). Keine Kennzahl mehr gibt es für CTCAE Grad V (bisher 29), Symptomerfassung mit MIDOS/IPOS (bisher 30) und PD-L1-Testung im Stadium IV (bisher 32). Betroffen: ergaenzungen/surveillance/systemicTherapyRegimen.yaml (Z. 220, 230; auch als Kennzahl 28 (2027) zitiert), neu/treatment/systemicTherapyRegimenTreatment.yaml (Z. 176, 186), ergaenzungen/surveillance/adverseEventCtcaeGrade.yaml (Z. 120), neu/treatment/adverseEventCtcaeTreatment.yaml (Z. 116), ergaenzungen/palliative/symptomAssessmentInstrument.yaml (Z. 120), neu/palliative/palliativeNeedsAssessment.yaml (Z. 167), neu/treatment/palliativeNeedsAssessmentTreatment.yaml (Z. 70), neu/diagnostics/pdl1TumorProportionScore.yaml (Z. 104, 114). Die Pflicht zum Screening mit MIDOS oder IPOS besteht nach EB 9.1 (dkg-eb-K1-2026-12-11.txt, Z. 331) weiter.
- distressThermometerScore: Kardinalität 0..1 (elements/follow-up/distressThermometerScore.yaml, Z. 13) widerspricht der eigenen Frequenz Q3M-Y1-Y2;Q6M-Y3-Y5 (Z. 48) und EB 1.2.13 (dkg-eb-K1-2026-12-11.txt, Z. 151: Screening bei Erstkontakt und im weiteren Verlauf). Gleiche Art wie dkg-01; der Ergänzungsentwurf ändert sie nicht, der Entwurf psychosocialDistressScreening hat 0..*. Vorbehalt: Der Bezugsrahmen der Kardinalität ist im Katalog nicht festgelegt (audit-log Z. 842).
- Offener Punkt D55 (docs/reviews/2026-12-03-quellen-extraktion/10-gesamtpruefung/03-offene-punkte.md, ab Z. 553) empfiehlt, Dauer und Zahl psychoonkologischer Kontakte zurückzustellen, weil kein QI, keine Kennzahl und kein oBDS-Feld sie brauche. EB 1.4.2 in K1 (dkg-eb-K1-2026-12-11.txt, Z. 165) verlangt aber, die Zahl der psychoonkologisch versorgten Patient:innen mit Häufigkeit und Dauer zu erfassen. Die Begründung ist vor der Entscheidung zu ergänzen.
