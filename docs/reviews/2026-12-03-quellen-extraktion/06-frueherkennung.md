# Quellen-Extraktion 06: Früherkennung von Lungenkrebs mit Niedrigdosis-CT (LuKrFrühErkV, KFE-RL und Umsetzungsdokumente)

> **Momentaufnahme 2026-12-03 (datiert, unveränderlich).** Kandidatenliste, kein Katalog-Inhalt. Am 2026-12-04 gegengeprüft und korrigiert; was sich geändert hat, steht am Ende unter „Änderungen der Gegenprüfung“ (Abschnitt 7).
>
> **Auftrag der Maintainer:in (2026-12-03):** „Extrahiere aus folgenden Dokumenten die für die Lungenkrebsversorgung relevanten Datenelemente und überführe sie in den Katalog – recherchiere ggf. nach aktuellen Leitlinien und Informationsquellen […]: […] Lungenkrebsfrüherkennungsverordnung (und ähnliche Quellen) […].“ Dieser Schritt findet und belegt nur Kandidaten.
>
> **Quellen (alle am 2026-12-03 von den Seiten der Herausgeber abgerufen; Fassungen und gelesene Teile in Abschnitt 2):** LuKrFrühErkV vom 15.05.2024 · KFE-RL in der Fassung vom 18.12.2025 (in Kraft 12.03.2026), §§ 37–46 und Anlage I · Tragende Gründe des G-BA vom 18.06.2025 · G-BA-Beschluss vom 15.10.2026 (noch nicht in Kraft) · BfS-Bewertung (BAnz AT 06.12.2021 B4), Kapitel 3 · StrlSchG §§ 5, 83–85 · StrlSchV §§ 114, 119, 124, 127 · QS-Vereinbarung Strahlendiagnostik (ab 01.04.2026) · EBM-Beschluss EBA 87 · BMV-Ä · KBV PraxisInfoSpezial (Oktober 2026) · BÄK-Vorgaben zur Fortbildung (12.12.2025) · Berichtsvorlagen KVBB und KVBW · ACR Lung-RADS v2026. Die Gegenprüfung hat alle Quellen am 2026-12-04 erneut abgerufen (die Dateien waren byteidentisch) und zusätzlich gelesen: G-BA-Beschluss vom 16.10.2025 mit Servicedokument, BGBl. 2026 I Nr. 318, Beschluss BA 854, ACR Lung-RADS v2022, Supplement des DRG/DGP/DGT-Positionspapiers, Tragende Gründe zur Versicherteninformation.
>
> **Wie gelesen:** HTML und PDF der Herausgeber in einen temporären Arbeitsordner außerhalb des Repos geladen, mit `pdftotext` in Text gewandelt und gelesen; Fassungsstände zusätzlich über die Richtlinien- und Themenseiten von G-BA, KBV und ACR geprüft. Keine Quelldatei liegt im Repo.
>
> **Vorarbeit gelesen:** 53 YAML-Entwürfe und Dossier auf Branch `feat/screening-episode-preparation` (`docs/screening/`, Stand 2026-10-15), nur lesend über `git show`.
>
> **KI-Unterstützung:** Extraktion mit Claude Code (Fable 5.2) und KI-Sub-Agenten, Gegenprüfung mit Claude Code (Opus 5.5). Jedes wörtliche Zitat wurde maschinell gegen den abgerufenen Quelltext geprüft: in der Erstfassung 143, nach der Gegenprüfung 142, alle gefunden; Stelle und Seite jeder Fundstelle hat die Gegenprüfung einzeln nachgesehen. Keine Person hat die Inhalte geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Status:** Kandidaten, nicht fachlich geprüft, keine Aufnahme ohne Freigabe je Element (AGENTS.md Regel 1). Rechtliche Einordnungen sind keine Rechtsberatung.

## 1 Kurzfassung

- **60 Kandidaten** (nach der Gegenprüfung; vorher 65): 53 „vorhanden“ (alle 53 Screening-Entwürfe), 4 „ergaenzt“, 3 „neu“. 168 Fundstellen, davon 142 mit wörtlichem Zitat.
- **Nach Versorgungsabschnitt:** frueherkennung 54 · diagnostik-staging 3 · register-uebergreifend 2 · tumorboard-therapieentscheidung 1.
- **Nach Priorität:** A 27 · B 23 · C 10.
- **Rechtsstand seit den Entwürfen (2026-10-15):** LuKrFrühErkV unverändert (kein Änderungsvermerk). KFE-RL: geltende Fassung unverändert. Zwei Beschlüsse sind beschlossen, aber für die Früherkennung von Lungenkrebs ohne Folgen: der Beschluss vom 15.10.2026 (Mammographie-Altersgrenze, noch nicht in Kraft) und der Beschluss vom 16.10.2025 (Widerspruchsrecht im Mammographie-Screening, gestuft, Teile ab 01.01.2027). Beide ändern §§ 37–46 und Anlage I nicht. StrlSchG am 22.10.2026 geändert (BGBl. 2026 I Nr. 318); geändert ist nur ein Verweis in § 88 Abs. 3 S. 2, die zitierten Stellen in §§ 5 und 85 sind wortgleich. BMV-Ä liegt in einer Fassung vom 1. November 2026 vor; § 13 Abs. 4 S. 1 ist wortgleich. EBM: Seit 01.10.2026 (Beschluss BA 854) dürfen auch Praktische Ärzte und Ärzte ohne Gebietsbezeichnung die GOP 01875 und 01876 berechnen.
- **Zitate der Entwürfe (Gegenprüfung):** 113 Zitate aus Quellen, die am 2026-12-04 vorlagen, maschinell geprüft: 106 am angegebenen Ort wiedergefunden. Nicht am angegebenen Ort: 3 Sätze stehen in einer anderen Quelle als der angegebenen URL (§ 119 Abs. 3 StrlSchV und § 5 Abs. 16 StrlSchG unter der URL von § 85 StrlSchG; ein Satz der Tragenden Gründe zur Versicherteninformation unter der URL des Beschlusses). 1 Satz unter der URL der KVBW-Vorlage steht nicht in dieser PDF. 3 ACR-Zitate stammen nicht aus Lung-RADS, stehen aber unter der Lung-RADS-URL; ihre Quelle ist nicht geprüft. Die 24 Zitate aus der S3-Leitlinie prüft das Leitlinien-Paket.
- **(a) Von Verordnung, Richtlinie oder Vertragsrecht gestützt:** 26 Entwürfe mit Pflicht- oder Soll-Vorschrift (Nr. 1–26), 11 weitere nur mittelbar (Nr. 27–37).
- **(b) Von keinem Entwurf gedeckt:** 3 neue Kandidaten (Nr. 58–60) und 4 Ergänzungen (Nr. 54–57). Hinter keinem steht eine Dokumentationspflicht; Normen stehen nur hinter dem Alterskriterium (Nr. 55) und der Überlassung der Bilddaten (Nr. 60). Fünf der sieben Punkte lagen der Gegenprüfung 10/2026 schon vor und wurden dort verworfen; das steht jeweils im Hinweis. Bisher nicht betrachtet: `tobaccoCessationOutcome` und `screeningImageDataTransfer`. Fünf Punkte der Erstfassung hat die Gegenprüfung zusammengelegt oder entfernt (Abschnitt 7).
- **(c) Vom Rechtstext nicht mehr gestützt:** kein Entwurf hat seine Stütze durch eine Rechtsänderung verloren. 6 Entwürfe hatten nie eine Stütze in den Rechtstexten (Nr. 48–53); 10 stützen sich nur auf Begründung, Anlage I, Umsetzungsdokumente oder die BfS-Bewertung (Nr. 38–47).
- **Geändert hat sich eine internationale Quelle:** Das ACR hat Lung-RADS v2026 veröffentlicht (PDF „Release Date: November 2026“; die ACR-Seite führt v2026 als aktuelle Fassung, v2022 im Archiv). Die Entwürfe zitieren v2022. Bestätigte Änderungen gegenüber v2022: PET/CT bei 4A gestrichen; bei 4B keine diagnostische Thorax-CT mehr als Option; Wachstum ≥ 2 mm statt > 1,5 mm; Durchmesser auf ganze Millimeter statt eine Dezimale; keine Volumenangaben in mm³; Kategorie 0 heißt „Inconclusive“; Noten neu nummeriert. Betroffen: `noduleSizeMeasurement`, `noduleVolumeDoublingTime`, `recommendedManagement`, `noduleMalignancyProbability`, `lungRadsCategory`, `incidentalFinding` (Wortlaut Note 15). Die deutsche modifizierte Lung-RADS mit Volumenverdopplungszeit beruht laut Supplement des DRG/DGP/DGT-Positionspapiers (Tabelle S1) auf Lung-RADS 2022; Tragende Gründe und BÄK-Vorgaben verweisen unverändert auf sie und sagen zu v2026 nichts.
- **Was die Quellen nicht regeln:** Aufbau und Felder des strukturierten Befundberichts (Anlagen II und III der KFE-RL sind „[nicht belegt]“) · Einladung und Erinnerung · Nebenbefunde · Risikomodelle · Rückmeldung des Abklärungsergebnisses, Stadium, Resektion, Komplikationen, Intervallkarzinome (Monitoring erst bis Ende 2028 angekündigt) · Registerabgleich · Datenformate und Terminologien.
- **Standards:** Keine Zuordnung zu oBDS, MII KDS oder mCODE geprüft; die Entwürfe tragen eigene Zuordnungen (Stand 2026-10-15).
- **Nicht in diesem Paket:** S3-Leitlinie Lungenkarzinom Kap. 5 (eigenes Paket) und die europäische Leitlinie zur Lungenkrebsfrüherkennung (nach Websuchen vom 2026-12-03 und 2026-12-04 nicht als veröffentlicht bestätigt).

## 2 Quellen und Fassungen

| Quelle | Aktuelle Fassung am 2026-12-03 (Gegenprüfung 2026-12-04) | Fassung in Entwürfen bzw. Katalog | Gelesen | Abweichung |
|---|---|---|---|---|
| LuKrFrühErkV (BMUV) | vom 15.05.2024, BGBl. 2024 I Nr. 162, in Kraft 01.07.2024; kein Änderungsvermerk | Entwürfe: dieselbe; Katalog: nicht zitiert | gesetze-im-internet.de, HTML, vollständig | keine |
| G-BA KFE-RL, §§ 37–46, Anlage I | zuletzt geändert 18.12.2025, BAnz AT 11.03.2026 B4, in Kraft 12.03.2026 | Entwürfe und Katalog (`screeningProgramEnrolment`): dieselbe | g-ba.de, PDF 62-492-4074, S. 4–5, 26–42; Beschlussliste der Richtlinie | keine. Beschluss vom 15.10.2026 (Mammographie-Altersgrenze und weitere Änderungen) noch nicht in Kraft; Beschluss vom 16.10.2025 (Widerspruchsrecht Mammographie-Screening, BAnz AT 15.01.2026 B2, Teile ab 01.01.2027). Beschlusstext 15.10.2026 und Servicedokument 16.10.2025 gelesen: §§ 37–46 und Anlage I unverändert |
| G-BA Tragende Gründe, Beschluss 18.06.2025 | unverändert (Beschluss in Kraft 05.09.2025) | Entwürfe: dieselben | g-ba.de, PDF 40-268-11634, S. 3, 14–30 | keine |
| G-BA Tragende Gründe zur Versicherteninformation, Beschluss 18.12.2025 | unverändert | Entwurf `participationDecision` zitiert sie unter der URL des Beschlusses | g-ba.de, PDF 40-268-12220 (nur Zitatprüfung, Gegenprüfung) | URL im Entwurf falsch zugeordnet |
| BfS, wissenschaftliche Bewertung nach § 84 Abs. 3 StrlSchG | BAnz AT 06.12.2021 B4; URN urn:nbn:de:0221-2021082028027 | Dossier: als BfS-35/21 geführt | bundesanzeiger.de, PDF, Kapitel 3 (S. 56–83) | Berichtsnummer: Der Bundesanzeiger druckt BfS-34/21, die DORIS-Datei zur selben URN heißt BfS-35-21. DORIS war am 2026-12-03 und 2026-12-04 in Wartung; nicht aufgelöst |
| StrlSchG | zuletzt geändert durch Art. 12 Abs. 4 G v. 22.10.2026, BGBl. 2026 I Nr. 318 | Entwürfe: „geltende Fassung, Abruf 14.10.2026“ | gesetze-im-internet.de, §§ 5, 83, 84, 85; recht.bund.de, BGBl. 2026 I Nr. 318 | nach den Entwürfen geändert; Art. 12 Abs. 4 ändert nur einen Verweis in § 88 Abs. 3 S. 2; zitierte Stellen wortgleich |
| StrlSchV | zuletzt geändert durch Art. 10 G v. 23.10.2024, BGBl. 2024 I Nr. 324 | Entwürfe: geltende Fassung | gesetze-im-internet.de, §§ 114, 119, 124, 127 | keine |
| BGB § 630f | Standangabe: zuletzt geändert durch Art. 1 G v. 30.11.2026, BGBl. 2026 I Nr. 361 | Entwürfe: geltende Fassung | gesetze-im-internet.de, § 630f | Wortlaut am 2026-12-03 und 2026-12-04 gleich („Behandlungsakte“); ob das Gesetz vom 30.11.2026 § 630f geändert hat, nicht geprüft |
| QS-Vereinbarung Strahlendiagnostik (§ 135 Abs. 2 SGB V) | in der ab 01.04.2026 geltenden Fassung | Entwürfe: dieselbe | kbv.de, PDF, §§ 11, 13e–13g, 18 | keine |
| EBM: Beschluss EBA, 87. Sitzung | 11.03.2026, Wirkung 01.04.2026 | Entwürfe: derselbe | gkv-spitzenverband.de, PDF, 14 Seiten (Beschluss S. 1–9, Entscheidungserhebliche Gründe S. 10–14) | keine. Beschluss BA 854 (Wirkung 01.10.2026) am 2026-12-04 gelesen: vierte Bestimmung zu Abschnitt 1.7.2 um Praktische Ärzte und Ärzte ohne Gebietsbezeichnung erweitert |
| BMV-Ä | Titelseite: „vom 1. November 2026“ | Entwürfe: Fassung 01.04.2026 | kbv.de, PDF, § 13 Abs. 4, § 24 Abs. 4 | neue Fassung; § 13 Abs. 4 S. 1 wortgleich. § 13 Abs. 4 S. 5 (Veranlassung bei abklärungsbedürftigem Befund) zitieren die Entwürfe nicht |
| KBV PraxisInfoSpezial | Stand Oktober 2026 | Entwürfe: derselbe | kbv.de, PDF, 10 Seiten | keine |
| BÄK-Vorgaben zur Fortbildung nach § 43 KFE-RL | 1. Auflage, 12.12.2025 | Dossier: dieselbe | bundesaerztekammer.de, PDF, 11 Seiten | keine |
| Berichtsvorlagen KVBB und KVBW | KVBB ohne Standangabe (PDF-Metadaten: 12.05.2026); KVBW Juni 2026 | Entwürfe: dieselben | kvbb.de und kvbawue.de, je 1 Seite | keine. Beide betreffen den Bericht der zuweisenden Praxis, nicht den Befundbericht |
| ACR Lung-RADS | v2026, Release Date November 2026 | Entwürfe: v2022 | acr.org, PDF Assessment Categories v2026 (3 Seiten); Gegenprüfung zusätzlich PDF v2022 (2 Seiten) | **neue Version**; Noten neu nummeriert, Inhalte geändert (siehe Kurzfassung) |
| DRG/DGP/DGT-Positionspapier mit Supplement (modifizierte Lung-RADS 2022) | RöFo 2024; 196(2): 134–153, doi:10.1055/a-2178-2846 (laut PubMed) | Entwürfe: dasselbe | Gegenprüfung: Supplement-PDF (thieme-connect.de, 16 Seiten); Artikel selbst nicht gelesen | Tabelle S1: modifiziert auf Basis der Lung-RADS-Klassifikation von 2022 |

Urheberrecht: Wörtlich zitiert werden nur amtliche Texte (Gesetze, Verordnungen, Richtlinie mit Anlage I, Beschlüsse und Begründungen des G-BA, Bekanntmachung des BfS im Bundesanzeiger, EBM-Beschluss, QS-Vereinbarung, BMV-Ä). Aus KBV-, BÄK-, KV-, ACR- und Fachgesellschafts-Dokumenten steht der Inhalt nur sinngemäß da (26 Fundstellen).

## 3 Abgleich mit den 53 Entwürfen

**Was die Entwürfe schon abdecken.** Alle Schritte, die Verordnung und Richtlinie je versicherter Person vorschreiben: Anspruchsprüfung mit Bericht und Selbsterklärung (LuKrFrühErkV § 2 Abs. 1 S. 1 Nr. 2–3; KFE-RL §§ 38, 39 Nr. 1, § 43 Abs. 2 S. 3), Information (§ 2 Abs. 1 S. 1 Nr. 4; KFE-RL § 40), Zulässigkeitsprüfung und rechtfertigende Indikation (§ 3; KFE-RL § 41 Abs. 1), Voraufnahmen (§ 4 Abs. 2), Aufklärung (KFE-RL § 41 Abs. 2), Durchführung und Technik mit Dosisgrenze (§ 1 Abs. 1, § 4 Abs. 1 mit Anlage), Erst- und Zweitbefundung mit gemeinsamer Beurteilung und Konsensuskonferenz (§ 5; KFE-RL § 42 Abs. 1; EBM 01881), Befundbericht und Mitteilung (KFE-RL § 42 Abs. 2–3), Dokumentation in der Akte (KFE-RL § 44 S. 1; QS-Vereinbarung § 13f).

**Was fehlt.** Das taggenaue Alter, die Weitergabe der Bilddaten und fünf Punkte, die nur die BfS-Bewertung oder die Begründung des G-BA nennen (Entwöhnungsergebnis, Bildqualität, Risikomodell, Vereinbarung zu Zufallsbefunden, Entdeckungsweg). Pflichten, die nicht je Person entstehen (Quartalsbericht der Erstbefunder, Jahresbefundzahlen je Befunder), sind keine Datenelemente in der Körnung des Katalogs; sie sind aus `ldctExamination`, `screeningResultCategory` und `screeningReadingEvent` zählbar (Dossier, Entscheidung E18).

**Reihenfolge der Tabelle.**

- Nr. 1–26: Entwurf vorhanden; eine Rechtsnorm verlangt die Angabe, die Handlung oder die Dokumentation (26).
- Nr. 27–37: Entwurf vorhanden; die Norm setzt die Angabe voraus (Rechengrundlage, Kriterium, Technik), verlangt sie aber nicht als eigene Dokumentation (11).
- Nr. 38–47: Entwurf vorhanden; Stütze nur in amtlicher Begründung, Anlage I, Umsetzungsdokument oder BfS-Bewertung (10).
- Nr. 48–53: Entwurf vorhanden; keine Stütze in den geprüften Rechtstexten (6).
- Nr. 54–57: ergänzt einen Entwurf oder ein Katalogelement (4).
- Nr. 58–60: neu (von keinem Entwurf gedeckt) (3).

**Priorität.** A = eine Rechtsnorm oder Abrechnungsbestimmung verlangt die Angabe oder ihre Dokumentation. B = die Quelle setzt die Angabe voraus oder empfiehlt sie, ohne Dokumentationspflicht. C = optional. Maßstab sind die hier geprüften Quellen; Empfehlungsgrade der S3-Leitlinie können die Einstufung im Leitlinien-Paket anheben.

**Sensibel.** „ja“, wenn der Inhalt über das allgemeine Gesundheitsdatum hinaus heikel ist: Suchtverhalten (Raucheranamnese), Krebsverdacht oder -diagnose, Eignungs- oder Prognoseurteil, psychische Belastung, persönliche Abwägung, Leistungsdaten einzelner Ärzt:innen. Vorläufig: Die Werteliste `sensitivity` aus dem Vorschlag vom 2026-11-28 (Paket 10) führt „Lebensstil/Sucht“ und „Befundmitteilung/Prognose“ nur als Optionen.

## 4 Kandidaten im Überblick

Die Spalte „Grad“ nennt die Verbindlichkeit der zitierten Stelle. Ob daraus eine Dokumentationspflicht für das Element folgt, zeigt die Priorität. Je Kandidat steht hier die erste Fundstelle; alle weiteren stehen in Abschnitt 5.

| Nr | Name | Bezeichnung | Abschnitt | Priorität | Bezug zum Katalog | Fundstelle | Grad |
|--:|---|---|---|:-:|---|---|---|
| 1 | `eligibilityReport` | Bericht gemäß § 2 Abs. 1 Nr. 3 LuKrFrühErkV (Prüfbericht) | frueherkennung | A | vorhanden `eligibilityReport` (Entwurf) | LuKrFrühErkV § 2 Abs. 1 S. 1 Nr. 3 | Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung |
| 2 | `creditableSmokingDurationYears` | Anrechenbare Dauer des Zigarettenkonsums (Jahre) | frueherkennung | A | vorhanden `creditableSmokingDurationYears` (Entwurf) | LuKrFrühErkV § 2 Abs. 1 S. 1 Nr. 3 Buchst. a Doppelbuchst. aa | Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung |
| 3 | `packYearsCalculated` | Packungsjahre (jahrweise nach § 1 Abs. 2 LuKrFrühErkV) | frueherkennung | A | vorhanden `packYearsCalculated` (Entwurf) | LuKrFrühErkV § 1 Abs. 2 S. 1–2 | Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung |
| 4 | `lastQualifyingChestCtDate` | Datum der letzten befundungsgeeigneten Thorax-CT | frueherkennung | A | vorhanden `lastQualifyingChestCtDate` (Entwurf) | LuKrFrühErkV § 2 Abs. 1 S. 1 Nr. 2 | Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung |
| 5 | `medicalSuitabilityProfile` | Medizinisches Eignungsprofil | frueherkennung | A | vorhanden `medicalSuitabilityProfile` (Entwurf) | LuKrFrühErkV § 2 Abs. 1 S. 1 Nr. 3 Buchst. b | Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung |
| 6 | `eligibilityCheckResult` | Ergebnis der Zulässigkeitsprüfung in der Praxis | frueherkennung | A | vorhanden `eligibilityCheckResult` (Entwurf) | LuKrFrühErkV § 3 Nr. 1 | Rechtsnorm, Muss-Vorschrift |
| 7 | `screeningInformationConsultation` | Informations- und Beratungsgespräch (Erstberatung) | frueherkennung | A | vorhanden `screeningInformationConsultation` (Entwurf) | LuKrFrühErkV § 2 Abs. 1 S. 1 Nr. 4 | Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung |
| 8 | `patientInformationLeafletProvided` | Aushändigung der G-BA-Versicherteninformation (Fassung, Format) | frueherkennung | A | vorhanden `patientInformationLeafletProvided` (Entwurf) | LuKrFrühErkV § 2 Abs. 1 S. 2 | Rechtsnorm, Muss-Vorschrift |
| 9 | `tobaccoCessationOfferScreening` | Information über und Angebot einer Tabakentwöhnung (Opt-out) | frueherkennung | A | vorhanden `tobaccoCessationOfferScreening` (Entwurf) | KFE-RL § 40 S. 2 | Rechtsnorm, Muss-Vorschrift |
| 10 | `ldctReferral` | Überweisung zur Niedrigdosis-CT an den Erstbefunder | frueherkennung | A | vorhanden `ldctReferral` (Entwurf) | BMV-Ä § 13 Abs. 4 S. 1 | Vertragsnorm, Muss-Vorschrift |
| 11 | `justifyingIndication` | Rechtfertigende Indikation (§ 83 Abs. 3 StrlSchG) mit Zeitpunkt | frueherkennung | A | vorhanden `justifyingIndication` (Entwurf) | LuKrFrühErkV § 3 Nr. 2 | Rechtsnorm, Muss-Vorschrift |
| 12 | `priorScreeningImagesAvailability` | Vorliegen von Voraufnahmen und Vorbefunden (§ 4 Abs. 2) | frueherkennung | A | vorhanden `priorScreeningImagesAvailability` (Entwurf) | LuKrFrühErkV § 4 Abs. 2 S. 1 Nr. 1 | Rechtsnorm, Muss-Vorschrift |
| 13 | `ldctInformedConsent` | Aufklärung durch den Erstbefunder und Einwilligung in die LDCT | frueherkennung | A | vorhanden `ldctInformedConsent` (Entwurf) | KFE-RL § 41 Abs. 2 | Rechtsnorm, Muss-Vorschrift |
| 14 | `resultTransmissionConsentReferrer` | Einwilligung in die Befundübermittlung an die berichterstellende Praxis | frueherkennung | A | vorhanden `resultTransmissionConsentReferrer` (Entwurf) | KFE-RL § 42 Abs. 2 S. 2 | Rechtsnorm, Muss-Vorschrift |
| 15 | `ldctExamination` | Niedrigdosis-CT des Thorax zur Früherkennung (Durchführung) | frueherkennung | A | vorhanden `ldctExamination` (Entwurf) | KFE-RL § 44 S. 1 | Rechtsnorm, Muss-Vorschrift |
| 16 | `ctdiVol` | Volumen-CT-Dosisindex (CTDIvol) der Spiral-LDCT | frueherkennung | A | vorhanden `ctdiVol` (Entwurf) | LuKrFrühErkV § 1 Abs. 1 S. 1 Nr. 1 | Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung |
| 17 | `screeningReadingEvent` | Befundungsvorgang (Rolle, ohne/mit CAD, Software, Person) | frueherkennung | A | vorhanden `screeningReadingEvent` (Entwurf) | LuKrFrühErkV § 5 Abs. 1 | Rechtsnorm, Muss-Vorschrift |
| 18 | `cadAnalysisReport` | CAD-Auswertung als erweiterte Bilddokumentation | frueherkennung | A | vorhanden `cadAnalysisReport` (Entwurf) | LuKrFrühErkV Anlage zu § 4 Abs. 1 S. 1, Zeile „Software zur computerassistierten Detektion“ | Rechtsnorm, Muss-Vorschrift |
| 19 | `readerAssessmentCategory` | Befundkategorie je Befunder (Erst-/Zweitbefund) | frueherkennung | A | vorhanden `readerAssessmentCategory` (Entwurf) | QS-Vereinbarung § 13f | Vertragsnorm, Muss-Vorschrift |
| 20 | `secondReadingRequest` | Veranlassung der Zweitbefundung (Konsiliarauftrag, Datenübermittlung) | frueherkennung | A | vorhanden `secondReadingRequest` (Entwurf) | KFE-RL § 42 Abs. 1 S. 2 | Rechtsnorm, Muss-Vorschrift |
| 21 | `screeningResultCategory` | Abschließendes Ergebnis der Früherkennungsuntersuchung | frueherkennung | A | vorhanden `screeningResultCategory` (Entwurf) | LuKrFrühErkV § 1 Abs. 5 | Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung |
| 22 | `recommendedManagement` | Empfehlung für das weitere Vorgehen | frueherkennung | A | vorhanden `recommendedManagement` (Entwurf) | KFE-RL § 44 S. 1 | Rechtsnorm, Muss-Vorschrift |
| 23 | `recommendedControlInterval` | Empfohlenes Kontrollintervall bis zur nächsten Untersuchung (Monate) | frueherkennung | A | vorhanden `recommendedControlInterval` (Entwurf) | LuKrFrühErkV § 5 Abs. 3 S. 2 | Rechtsnorm, Muss-Vorschrift |
| 24 | `abnormalResultDiscussion` | Besprechung eines abklärungsbedürftigen Befunds | frueherkennung | A | vorhanden `abnormalResultDiscussion` (Entwurf) | KFE-RL § 42 Abs. 3 Nr. 2 | Rechtsnorm, Muss-Vorschrift |
| 25 | `clarificationReferral` | Einleitung der Abklärung: Überweisung an spezialisierte Einrichtung | diagnostik-staging | A | vorhanden `clarificationReferral` (Entwurf) | KFE-RL § 42 Abs. 3 Nr. 2 | Rechtsnorm, Muss-Vorschrift |
| 26 | `structuredScreeningReport` | Strukturierter Befundbericht der Lungenkrebsfrüherkennung | frueherkennung | A | vorhanden `structuredScreeningReport` (Entwurf) | KFE-RL § 42 Abs. 2 S. 1 | Rechtsnorm, Soll-Vorschrift |
| 27 | `smokingStatusScreening` | Raucherstatus bei Anspruchsprüfung | frueherkennung | B | vorhanden `smokingStatusScreening` (Entwurf) | KFE-RL § 37 Abs. 1 S. 1 | Rechtsnorm, Ziel- bzw. Ankündigungsbestimmung |
| 28 | `cigaretteConsumptionPeriod` | Konsumabschnitt Zigarettenrauchen | frueherkennung | B | vorhanden `cigaretteConsumptionPeriod` (Entwurf) | LuKrFrühErkV § 1 Abs. 2 S. 2 | Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung |
| 29 | `cigarettesPerDayInPeriod` | Zigaretten pro Tag im Jahresdurchschnitt je Konsumabschnitt | frueherkennung | B | vorhanden `cigarettesPerDayInPeriod` (Entwurf) | LuKrFrühErkV § 1 Abs. 2 S. 2–3 | Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung |
| 30 | `smokingInterruptionPeriod` | Vollständige Rauchunterbrechung | frueherkennung | B | vorhanden `smokingInterruptionPeriod` (Entwurf) | LuKrFrühErkV § 1 Abs. 2 S. 4 | Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung |
| 31 | `symptomAndLungCancerCareStatus` | Asymptomatik und kein laufender Lungenkrebs-Behandlungskontext | frueherkennung | B | vorhanden `symptomAndLungCancerCareStatus` (Entwurf) | KFE-RL § 38 Abs. 3 | Rechtsnorm, Abgrenzung des Anspruchs (kurative Versorgung statt Früherkennung) |
| 32 | `screeningExaminationType` | Art der Früherkennungsuntersuchung und Runde | frueherkennung | B | vorhanden `screeningExaminationType` (Entwurf) | LuKrFrühErkV § 2 Abs. 2 | Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung |
| 33 | `ldctAcquisitionParameters` | Aufnahme- und Rekonstruktionsparameter nach Anlage zu § 4 (mit Konformität) | frueherkennung | B | vorhanden `ldctAcquisitionParameters` (Entwurf) | LuKrFrühErkV § 4 Abs. 1 | Rechtsnorm, Muss-Vorschrift |
| 34 | `resultCommunicationToPatient` | Übermittlung des Befundberichts (Zeitpunkt, Weg, Empfänger) | frueherkennung | B | vorhanden `resultCommunicationToPatient` (Entwurf) | QS-Vereinbarung § 13e Abs. 5 | Vertragsnorm, Soll-Vorschrift |
| 35 | `pulmonaryNoduleFinding` | Lungenrundherd (Einzelbefund je Rundherd) | frueherkennung | B | vorhanden `pulmonaryNoduleFinding` (Entwurf) | LuKrFrühErkV Anlage zu § 4 Abs. 1 S. 1, Zeile „Software zur computerassistierten Detektion“ | Rechtsnorm, Muss-Vorschrift |
| 36 | `noduleSizeMeasurement` | Rundherdgröße (Volumen, mittlerer Durchmesser, solide Komponente) | frueherkennung | B | vorhanden `noduleSizeMeasurement` (Entwurf) | LuKrFrühErkV Anlage zu § 4 Abs. 1 S. 1, Zeile „Software zur computerassistierten Detektion“ | Rechtsnorm, Muss-Vorschrift |
| 37 | `noduleVolumeDoublingTime` | Volumenverdopplungszeit (VDT) des Rundherds | frueherkennung | B | vorhanden `noduleVolumeDoublingTime` (Entwurf) | LuKrFrühErkV Anlage zu § 4 Abs. 1 S. 1, Zeile „Software zur computerassistierten Detektion“ | Rechtsnorm, Muss-Vorschrift |
| 38 | `lungRadsCategory` | Lung-RADS-Kategorie (V-Lung-RADS 2022) mit Version und S-Modifikator | frueherkennung | B | vorhanden `lungRadsCategory` (Entwurf) | G-BA TrG 18.06.2025 zu § 42 Abs. 2 und 3 | amtliche Begründung, nicht normativ |
| 39 | `otherTobaccoNicotineProductUse` | Weitere Tabak- und Nikotinprodukte (nicht anrechenbar) | frueherkennung | C | vorhanden `otherTobaccoNicotineProductUse` (Entwurf) | G-BA TrG 18.06.2025 zu § 39 Nr. 1 Satz 1 2. Halbsatz | amtliche Begründung, nicht normativ |
| 40 | `screeningDataUseConsent` | Einwilligung in zentrale Speicherung, Registerabgleich und Forschung | register-uebergreifend | B | vorhanden `screeningDataUseConsent` (Entwurf) | KFE-RL § 46 Abs. 2 | Rechtsnorm, Ziel- bzw. Ankündigungsbestimmung |
| 41 | `incidentalFinding` | Klinisch relevanter Nebenbefund mit Empfehlung | frueherkennung | B | vorhanden `incidentalFinding` (Entwurf) | BfS-Bewertung 2021 Kap. 3.7.1 | fachliche Anforderung des BfS, nicht normativ |
| 42 | `screeningCaseConference` | Interdisziplinäre Fallkonferenz zum abklärungsbedürftigen Befund | tumorboard-therapieentscheidung | B | vorhanden `screeningCaseConference` (Entwurf) | BfS-Bewertung 2021 Kap. 3.7.1 | fachliche Anforderung des BfS, nicht normativ |
| 43 | `invasiveWorkupProcedure` | Folge- und Abklärungsmaßnahme nach Screeningbefund (inkl. Komplikation) | diagnostik-staging | B | vorhanden `invasiveWorkupProcedure` (Entwurf) | G-BA TrG 18.06.2025 zu § 46 Abs. 2 | amtliche Begründung, nicht normativ |
| 44 | `workupOutcome` | Ergebnis der Abklärung eines abklärungsbedürftigen Befunds | diagnostik-staging | B | vorhanden `workupOutcome` (Entwurf) | G-BA TrG 18.06.2025 zu § 46 Abs. 2 | amtliche Begründung, nicht normativ |
| 45 | `participationDecision` | Teilnahmeentscheidung der versicherten Person | frueherkennung | B | vorhanden `participationDecision` (Entwurf) | KFE-RL Anlage I, Einleitung | Bestandteil der Richtlinie, keine Dokumentationspflicht |
| 46 | `decisionAidResponse` | Entscheidungshilfe der Versicherteninformation (Antworten) | frueherkennung | C | vorhanden `decisionAidResponse` (Entwurf) | KFE-RL Anlage I, Abschnitt „Unterstützung Ihrer Entscheidung“ | Bestandteil der Richtlinie, keine Dokumentationspflicht |
| 47 | `screeningEpisode` | Teilnahme-Episode und Status in der Früherkennung | frueherkennung | C | vorhanden `screeningEpisode` (Entwurf) | KFE-RL § 38 Abs. 1 S. 1 | Kontextstelle: regelt den Sachverhalt, verlangt dieses Datenelement nicht |
| 48 | `screeningInvitation` | Aufforderung, Wiedereinladung, Erinnerung (Recall) | frueherkennung | C | vorhanden `screeningInvitation` (Entwurf) | KFE-RL § 43 Abs. 2 S. 2 Nr. 2 (Fortbildungsinhalt) | keine Anforderung in den geprüften Rechtstexten (nächstliegende Stelle zitiert) |
| 49 | `eligibilityProfileReviewDueDate` | Fälligkeit der erneuten Prüfung des Eignungsprofils | frueherkennung | C | vorhanden `eligibilityProfileReviewDueDate` (Entwurf) | KFE-RL § 38 Abs. 1 S. 1 | keine Anforderung in den geprüften Rechtstexten (nächstliegende Stelle zitiert) |
| 50 | `participantExperienceFeedback` | Rückmeldung der Teilnehmenden (PREM, Belastung) | frueherkennung | C | vorhanden `participantExperienceFeedback` (Entwurf) | KFE-RL § 37 Abs. 1 S. 2 | keine Anforderung in den geprüften Rechtstexten (nächstliegende Stelle zitiert) |
| 51 | `noduleMalignancyProbability` | Malignitätswahrscheinlichkeit des Rundherds | frueherkennung | C | vorhanden `noduleMalignancyProbability` (Entwurf) | BfS-Bewertung 2021 Kap. 3.7.2, nach Tabelle 21 | keine Anforderung in den geprüften Rechtstexten (nächstliegende Stelle zitiert) |
| 52 | `coronaryArteryCalcification` | Koronararterienverkalkung (visuell, optional Agatston) | frueherkennung | C | vorhanden `coronaryArteryCalcification` (Entwurf) | BfS-Bewertung 2021 Kap. 3.7.1 | keine Anforderung in den geprüften Rechtstexten (nächstliegende Stelle zitiert) |
| 53 | `emphysemaSeverity` | Lungenemphysem – Ausprägung | frueherkennung | C | vorhanden `emphysemaSeverity` (Entwurf) | BfS-Bewertung 2021 Kap. 3.7.1 | keine Anforderung in den geprüften Rechtstexten (nächstliegende Stelle zitiert) |
| 54 | `tobaccoCessationOutcome` | Teilnahme an einer Tabakentwöhnung und ihr Ergebnis | frueherkennung | B | ergaenzt `tobaccoCessationCounselling` (Katalog) | BfS-Bewertung 2021 Kap. 3.9.1.1 | fachliche Anforderung des BfS, nicht normativ |
| 55 | `birthDate` | Geburtsdatum (taggenau, für das Alterskriterium der Früherkennung) | frueherkennung | A | ergaenzt `birthYear` (Katalog) | LuKrFrühErkV § 2 Abs. 1 S. 1 Nr. 1 | Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung |
| 56 | `ldctImageQualityAssessment` | Diagnostische Bildqualität der LDCT und Wiederholung wegen Qualitätsmangel | frueherkennung | B | ergaenzt `lungRadsCategory` (Entwurf) | LuKrFrühErkV § 7 Abs. 1 S. 2 Nr. 2 | Rechtsnorm, Anforderung an das Qualitätssicherungssystem |
| 57 | `incidentalFindingsHandlingAgreement` | Vereinbarung zum Umgang mit Zufallsbefunden | frueherkennung | C | ergaenzt `patientGoalsAndPreferences` (Katalog) | BfS-Bewertung 2021 Kap. 3.4.1.1 Nr. 4 | fachliche Anforderung des BfS, nicht normativ |
| 58 | `lungCancerRiskModelScore` | Modellbasiertes Lungenkrebsrisiko (Risikoprofil) | frueherkennung | B | neu | BfS-Bewertung 2021 Kap. 3.3.2.3 | fachliche Anforderung des BfS, nicht normativ |
| 59 | `lungCancerDetectionMode` | Entdeckungsweg des Lungenkarzinoms (Früherkennung, Intervallkarzinom, außerhalb) | register-uebergreifend | B | neu | BfS-Bewertung 2021 Kap. 3.9.1.3 | fachliche Anforderung des BfS, nicht normativ |
| 60 | `screeningImageDataTransfer` | Weitergabe der Bilddaten und Befunde der Früherkennungs-LDCT | frueherkennung | B | neu | StrlSchG § 85 Abs. 3 S. 1 Nr. 3 | Rechtsnorm, Muss-Vorschrift |

## 5 Kandidaten im Einzelnen

Felder je Kandidat: Definition · Abschnitt · Datentyp · Werte/Einheit · Bezug zum Katalog · Priorität · sensibel · Fundstellen (Quelle, Fassung, Stelle, Seite, Grad, Evidenz, Zitat, URL, Abruf) · Standards · Hinweise. Wörtliche Zitate stehen in »…«. Empfehlungs- und Evidenzgrade im Sinn einer Leitlinie gibt es in diesen Quellen nicht; unter „Grad“ steht die Verbindlichkeit der Stelle, unter „Evidenz“ „entfällt“.

### Gruppe: Entwurf vorhanden; eine Rechtsnorm verlangt die Angabe, die Handlung oder die Dokumentation

#### 1 · `eligibilityReport` — Bericht gemäß § 2 Abs. 1 Nr. 3 LuKrFrühErkV (Prüfbericht)

- **Definition:** Formfreier Bericht mit Zigarettenkonsum, Eignungsprofil, Anamnese und bestätigter Information; Aushändigung (auch ePA) und Vorlage beim Erstbefunder.
- **Abschnitt:** frueherkennung · **Datentyp:** Reference
- **Werte/Einheit:** Dokument, formfrei. Pflichtinhalt: Zigarettenkonsum (Dauer ≥ 25 Jahre, ≥ 15 Packungsjahre), medizinisches Eignungsprofil mit anamnestischen Daten, Bestätigung der Information. Anlage: Selbsterklärung der berichterstellenden Ärztin oder des Arztes nach KFE-RL § 43 Abs. 2 S. 3 (abgegeben ja/nein, Datum, erklärende Person).
- **Bezug zum Katalog:** vorhanden `eligibilityReport` (Entwurf) · **Priorität:** A · **Sensibel:** ja
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 2 Abs. 1 S. 1 Nr. 3; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung; Evidenz: entfällt. Zitat: »die über einen Bericht einer Person, die die Anforderungen nach § 6 Absatz 3 erfüllt, verfügen, aus dem Folgendes hervorgeht« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 39 Nr. 1; S. 26 (Richtlinien-PDF). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  3. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 39 Nr. 1 S. 2; S. 26 (Richtlinien-PDF). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  4. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 40 S. 3; S. 27 (Richtlinien-PDF). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  5. G-BA Tragende Gründe zum Beschluss „Einführung der Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie bei Rauchern“, Beschluss vom 18.06.2025, in Kraft seit 05.09.2025 — zu § 39 Nr. 1 Satz 2; S. 17 (PDF). Grad: amtliche Begründung (Tragende Gründe), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/40-268-11634/2025-06-18_KFE-RL_Einf-Lungenkrebsfrueherkennung-Niedrigdosis-CT-Raucher_TrG.pdf> (Abruf 2026-12-03)
  6. KV Brandenburg: Musterbericht „Lungenkrebs-Screening – Bericht zur Prüfung der Anspruchsberechtigung (§ 2 LuKrFrühErkV)“, ohne Standangabe im Dokument (PDF-Metadaten: erstellt 12.05.2026) — gesamtes Formular; S. 1 (PDF); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Ankreuzfelder für Alter, CT-Abstand, Dauer, Packungsjahre, bekannte Lungenkrebserkrankung, schwere Vorerkrankung, Informationsinhalte, Aushändigung, Überweisungswunsch, Selbsterklärung. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.kvbb.de/fileadmin/user_upload/pdf/Genehmigungspflichtige_Leistungen/Lungenkrebs-Frueherkennung/Musterbericht_LDCT.pdf> (Abruf 2026-12-03)
  7. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 43 Abs. 2 S. 3; S. 28 (Richtlinien-PDF). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  8. Beschluss des Erweiterten Bewertungsausschusses, 87. Sitzung, Teil A (EBM, GOP 01871–01881), vom 11.03.2026, Wirkung zum 01.04.2026 — GOP 01875, obligater Leistungsinhalt; S. 4 (PDF). Grad: Abrechnungsbestimmung (EBM), obligater Leistungsinhalt; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung_1/aerztliche_versorgung/verguetung_und_leistungen/beschluesse_ba_eba_de_eg/87_sitzung_eba/EBA_87_Lungenkrebsfrueherkennung.pdf> (Abruf 2026-12-03)
  9. KV Brandenburg: Musterbericht „Lungenkrebs-Screening – Bericht zur Prüfung der Anspruchsberechtigung (§ 2 LuKrFrühErkV)“, ohne Standangabe im Dokument (PDF-Metadaten: erstellt 12.05.2026) — Nr. 5; S. 1 (PDF); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Ankreuzfeld „Selbsterklärung“ mit Datum, Unterschrift und Praxisstempel. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.kvbb.de/fileadmin/user_upload/pdf/Genehmigungspflichtige_Leistungen/Lungenkrebs-Frueherkennung/Musterbericht_LDCT.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/eligibilityReport.yaml), nicht im Katalog. Stütze: Verordnung und Richtlinie. Form frei: Anlagen II und III der KFE-RL sind in der geltenden Fassung „[nicht belegt]“ (S. 42). EBM 01875 ist „einmal im Krankheitsfall“ berechnungsfähig; ob je Runde ein neuer Bericht nötig ist, regeln Verordnung und Richtlinie nicht ausdrücklich. Zusammengelegt (Gegenprüfung 2026-12-04): Der frühere Kandidat reportingPhysicianSelfDeclaration steht jetzt hier. Der Entwurf führt die Selbsterklärung schon als Anlage des Berichts (statt des 10/2026 verworfenen Elements); in seinen Fundstellen fehlt KFE-RL § 43 Abs. 2 S. 3. Die Erklärung dient dem Strahlenschutzverantwortlichen zur Prüfung nach § 6 Abs. 3 LuKrFrühErkV (Tragende Gründe, S. 17). Angabe über Behandelnde. Zuweiserkreis: Seit 01.10.2026 dürfen laut Beschluss des Bewertungsausschusses (854. Sitzung, am 2026-12-04 gelesen) auch Praktische Ärzte und Ärzte ohne Gebietsbezeichnung, die Leistungen der EBM-Kapitel 3 oder 13 abrechnen dürfen, die GOP 01875 und 01876 berechnen. § 6 Abs. 3 Nr. 2 LuKrFrühErkV verlangt dagegen den Facharzt oder mindestens das dritte Weiterbildungsjahr in Innerer Medizin, Allgemeinmedizin oder Arbeitsmedizin. Rechtlich nicht bewertet. Der Entwurf zitiert außerdem einen Satz zur Nutzung des Musterberichts unter der URL der KVBW-Vorlage; in dieser PDF steht der Satz nicht.

#### 2 · `creditableSmokingDurationYears` — Anrechenbare Dauer des Zigarettenkonsums (Jahre)

- **Definition:** Rauchdauer nach Zählregel § 2 Abs. 1 Nr. 3 a aa LuKrFrühErkV (Unterbrechungen < 10 Jahre zählen mit), aus Abschnitten abgeleitet; Kriterium ≥ 25 Jahre.
- **Abschnitt:** frueherkennung · **Datentyp:** Quantity
- **Werte/Einheit:** Jahre; Kriterium ≥ 25. Jahre vor und während einer vollständigen Unterbrechung zählen nur bei Unterbrechung < 10 Jahre.
- **Bezug zum Katalog:** vorhanden `creditableSmokingDurationYears` (Entwurf) · **Priorität:** A · **Sensibel:** ja
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 2 Abs. 1 S. 1 Nr. 3 Buchst. a Doppelbuchst. aa; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung; Evidenz: entfällt. Zitat: »mit einer Dauer von mindestens 25 Jahren, wobei die Jahre vor einer vollständigen Unterbrechung des Rauchens und die Jahre der vollständigen Unterbrechung selbst nur mitgezählt werden, wenn die Unterbrechung weniger als zehn Jahre beträgt« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. KV Brandenburg: Musterbericht „Lungenkrebs-Screening – Bericht zur Prüfung der Anspruchsberechtigung (§ 2 LuKrFrühErkV)“, ohne Standangabe im Dokument (PDF-Metadaten: erstellt 12.05.2026) — Nr. 1, Zeile „Zeitraum“; S. 1 (PDF); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Ankreuzfeld für die Dauer von mindestens 25 Jahren. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.kvbb.de/fileadmin/user_upload/pdf/Genehmigungspflichtige_Leistungen/Lungenkrebs-Frueherkennung/Musterbericht_LDCT.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/creditableSmokingDurationYears.yaml), nicht im Katalog. Stütze: Verordnung. Aus dem Bericht muss das Kriterium hervorgehen, nicht der Zahlenwert. Die KV-Vorlagen fragen nur Ja/Nein ab.

#### 3 · `packYearsCalculated` — Packungsjahre (jahrweise nach § 1 Abs. 2 LuKrFrühErkV)

- **Definition:** Summe je anrechenbares Jahr aus Zigaretten/Tag ÷ 20; ohne Konsum vor Unterbrechungen ≥ 10 Jahre; nur Zigaretten. Kriterium ≥ 15.
- **Abschnitt:** frueherkennung · **Datentyp:** Quantity
- **Werte/Einheit:** Packungsjahre (Summe je Jahr: Zigaretten pro Tag im Jahresdurchschnitt ÷ 20); Kriterium ≥ 15.
- **Bezug zum Katalog:** vorhanden `packYearsCalculated` (Entwurf) · **Priorität:** A · **Sensibel:** ja
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 1 Abs. 2 S. 1–2; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung; Evidenz: entfällt. Zitat: »Packungsjahr ist die Einheit, in der der Zigarettenkonsum angegeben wird. Zur Ermittlung des Zigarettenkonsums in Packungsjahren ist für jedes Jahr des Zigarettenkonsums die im Jahresdurchschnitt pro Tag gerauchte Anzahl der Zigaretten durch 20 zu teilen.« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 2 Abs. 1 S. 1 Nr. 3 Buchst. a Doppelbuchst. bb; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung; Evidenz: entfällt. Zitat: »von mindestens 15 Packungsjahren« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  3. KV Baden-Württemberg: „Bericht Lungenkrebs-Screening – Unverbindliche Vorlage für den überweisenden Arzt“, Stand Juni 2026 — Feld „Schätzung der Packungsjahre“; S. 1 (PDF); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Rechenfeld: Zigaretten pro Tag ÷ 20 × Raucherjahre. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.kvbawue.de/api-file-fetcher?fid=5382> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/packYearsCalculated.yaml), nicht im Katalog. Stütze: Verordnung. Die Verordnung rechnet jahrweise. KBV (PraxisInfoSpezial S. 4) und die KVBW-Vorlage nennen die vereinfachte Formel (Packungen pro Tag × Jahre).

#### 4 · `lastQualifyingChestCtDate` — Datum der letzten befundungsgeeigneten Thorax-CT

- **Definition:** Datum der letzten befundungsgeeigneten Lungen-CT (Screening oder anderer Anlass) mit Anlass; reguläre LDCT frühestens zwölf Monate danach.
- **Abschnitt:** frueherkennung · **Datentyp:** string
- **Werte/Einheit:** Datum; Anlass (Früherkennung oder anderer Grund); Kriterium: mindestens 12 Monate zurück.
- **Bezug zum Katalog:** vorhanden `lastQualifyingChestCtDate` (Entwurf) · **Priorität:** A · **Sensibel:** nein
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 2 Abs. 1 S. 1 Nr. 2; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung; Evidenz: entfällt. Zitat: »bei denen die letzte Untersuchung der Lunge mittels Computertomographie, die qualitativ zur Befundung im Hinblick auf ein Lungenkarzinom geeignet gewesen ist, mindestens zwölf Monate zurückliegt« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 38 Abs. 2; S. 26 (Richtlinien-PDF). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/lastQualifyingChestCtDate.yaml), nicht im Katalog. Stütze: Verordnung und Richtlinie. Ausnahme nach kontrollbedürftigem Befund (LuKrFrühErkV § 2 Abs. 2). Die Vorlagen von KVBB und KVBW führen das Kriterium nur als Ja/Nein.

#### 5 · `medicalSuitabilityProfile` — Medizinisches Eignungsprofil

- **Definition:** Ärztliche Beurteilung der Eignung für kurativ intendierte Behandlung und ausreichender Lebenserwartung, inkl. hoher Komorbiditätslast.
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** geeignet | nicht geeignet | geeignet mit Hinweis. Inhalt nicht legaldefiniert.
- **Bezug zum Katalog:** vorhanden `medicalSuitabilityProfile` (Entwurf) · **Priorität:** A · **Sensibel:** ja
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 2 Abs. 1 S. 1 Nr. 3 Buchst. b; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung; Evidenz: entfällt. Zitat: »ein medizinisches Eignungsprofil der zu untersuchenden Person und die hierfür relevanten anamnestischen Daten« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. KV Brandenburg: Musterbericht „Lungenkrebs-Screening – Bericht zur Prüfung der Anspruchsberechtigung (§ 2 LuKrFrühErkV)“, ohne Standangabe im Dokument (PDF-Metadaten: erstellt 12.05.2026) — Nr. 1, Anamnese; S. 1 (PDF); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Feld „schwere Vorerkrankung bekannt“ mit Freitext. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.kvbb.de/fileadmin/user_upload/pdf/Genehmigungspflichtige_Leistungen/Lungenkrebs-Frueherkennung/Musterbericht_LDCT.pdf> (Abruf 2026-12-03)
  3. KV Baden-Württemberg: „Bericht Lungenkrebs-Screening – Unverbindliche Vorlage für den überweisenden Arzt“, Stand Juni 2026 — Angaben des Arztes; S. 1 (PDF); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Bestätigung der medizinischen Eignung als Ankreuzfeld. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.kvbawue.de/api-file-fetcher?fid=5382> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/medicalSuitabilityProfile.yaml), nicht im Katalog. Stütze: Verordnung; KFE-RL § 39 Nr. 1 verlangt, dass das Vorliegen des Eignungsprofils aus dem Bericht hervorgeht. Was dazugehört, sagen die Rechtstexte nicht.

#### 6 · `eligibilityCheckResult` — Ergebnis der Zulässigkeitsprüfung in der Praxis

- **Definition:** Ergebnis der Prüfung nach § 2 je Kriterium und gesamt mit Datum; bei Nichterfüllung strukturierter Absagegrund.
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** erfüllt | nicht erfüllt | Nachweis unvollständig; je Kriterium und gesamt, mit Datum.
- **Bezug zum Katalog:** vorhanden `eligibilityCheckResult` (Entwurf) · **Priorität:** A · **Sensibel:** ja
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 3 Nr. 1; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »die Zulässigkeitsvoraussetzungen nach § 2 prüft und« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. Vereinbarung zur Strahlendiagnostik und -therapie nach § 135 Abs. 2 SGB V (KBV, GKV-Spitzenverband), vom 10.02.1993 in der ab 01.04.2026 geltenden Fassung — § 13e Abs. 1; S. 14 (PDF). Grad: Vertragsnorm (Bundesmantelvertrag bzw. QS-Vereinbarung), Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.kbv.de/documents/infothek/rechtsquellen/bundesmantelvertrag/anlage-03-qualitaetssicherung/qs-vereinbarung-strahlendiagnostik.pdf> (Abruf 2026-12-03)
  3. G-BA Tragende Gründe zum Beschluss „Einführung der Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie bei Rauchern“, Beschluss vom 18.06.2025, in Kraft seit 05.09.2025 — zu § 39 Nr. 1 und § 41 Abs. 1; S. 17 (PDF). Grad: amtliche Begründung (Tragende Gründe), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/40-268-11634/2025-06-18_KFE-RL_Einf-Lungenkrebsfrueherkennung-Niedrigdosis-CT-Raucher_TrG.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/eligibilityCheckResult.yaml), nicht im Katalog. Stütze: Verordnung, Richtlinie (§ 41 Abs. 1), QS-Vereinbarung, EBM 01871. Pflicht ist die Prüfung. Ein negatives Ergebnis oder ein Absagegrund ist nirgends vorgeschrieben.

#### 7 · `screeningInformationConsultation` — Informations- und Beratungsgespräch (Erstberatung)

- **Definition:** Mündliches Informationsgespräch der berichterstellenden Ärzt:in (gemeinsame Entscheidungsfindung) mit Datum, Dauer, Person und Kontaktform.
- **Abschnitt:** frueherkennung · **Datentyp:** string
- **Werte/Einheit:** Datum/Zeit; Dauer (EBM 01876: je vollendete 5 Minuten, höchstens dreimal je Sitzung); Kontaktform; informierende Person.
- **Bezug zum Katalog:** vorhanden `screeningInformationConsultation` (Entwurf) · **Priorität:** A · **Sensibel:** nein
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 2 Abs. 1 S. 1 Nr. 4; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung; Evidenz: entfällt. Zitat: »in einem mündlichen Gespräch und durch Aushändigung von Informationen in Textform über Folgendes informiert wurden« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 40 S. 1; S. 27 (Richtlinien-PDF). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  3. Beschluss des Erweiterten Bewertungsausschusses, 87. Sitzung, Teil A (EBM, GOP 01871–01881), vom 11.03.2026, Wirkung zum 01.04.2026 — GOP 01876, obligater Leistungsinhalt; S. 4 (PDF). Grad: Abrechnungsbestimmung (EBM), obligater Leistungsinhalt; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung_1/aerztliche_versorgung/verguetung_und_leistungen/beschluesse_ba_eba_de_eg/87_sitzung_eba/EBA_87_Lungenkrebsfrueherkennung.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/screeningInformationConsultation.yaml), nicht im Katalog. Stütze: Verordnung und Richtlinie. Die vier Pflichtinhalte stehen in LuKrFrühErkV § 2 Abs. 1 S. 1 Nr. 4 Buchst. a–d. Eine Dokumentation je Thema verlangt keine Norm; die KVBB-Vorlage hat dafür Ankreuzfelder.

#### 8 · `patientInformationLeafletProvided` — Aushändigung der G-BA-Versicherteninformation (Fassung, Format)

- **Definition:** Aushändigung der Versicherteninformation nach Anlage I KFE-RL mit Datum, Fassung und Format (Druck, elektronisch, Leichte Sprache).
- **Abschnitt:** frueherkennung · **Datentyp:** string
- **Werte/Einheit:** ja/nein; Datum; Fassung; Format (Druck, elektronisch, Leichte Sprache).
- **Bezug zum Katalog:** vorhanden `patientInformationLeafletProvided` (Entwurf) · **Priorität:** A · **Sensibel:** nein
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 2 Abs. 1 S. 2; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »In den Informationen in Textform ist darüber hinaus auf das Strahlenrisiko hinzuweisen.« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. Beschluss des Erweiterten Bewertungsausschusses, 87. Sitzung, Teil A (EBM, GOP 01871–01881), vom 11.03.2026, Wirkung zum 01.04.2026 — GOP 01876, obligater Leistungsinhalt; S. 4 (PDF). Grad: Abrechnungsbestimmung (EBM), obligater Leistungsinhalt; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung_1/aerztliche_versorgung/verguetung_und_leistungen/beschluesse_ba_eba_de_eg/87_sitzung_eba/EBA_87_Lungenkrebsfrueherkennung.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/patientInformationLeafletProvided.yaml), nicht im Katalog. Stütze: Verordnung, KFE-RL § 40 S. 1 mit Anlage I, EBM 01876. Der G-BA führt daneben eine Fassung in Leichter Sprache (PDF vom 25.06.2026). Ob sie Anlage I ersetzen darf, sagen die Rechtstexte nicht.

#### 9 · `tobaccoCessationOfferScreening` — Information über und Angebot einer Tabakentwöhnung (Opt-out)

- **Definition:** Information über und Angebot einer Tabakentwöhnung (Kurzberatung, Kurs, Telefon/Digital, Medikation) mit Reaktion (angenommen, Opt-out, später).
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** informiert ja/nein; Angebot angenommen | abgelehnt (Opt-out) | später.
- **Bezug zum Katalog:** vorhanden `tobaccoCessationOfferScreening` (Entwurf) · **Priorität:** A · **Sensibel:** ja
- **Fundstellen:**
  1. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 40 S. 2; S. 27 (Richtlinien-PDF). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  2. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.4.1.1 Nr. 1; S. 67 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/tobaccoCessationOfferScreening.yaml), nicht im Katalog. Stütze: Richtlinie nur für die Information. Das konkrete Angebot mit Reaktion steht in der BfS-Bewertung und laut Entwurf in der S3-Leitlinie (Empf. 4.5, 5.7; hier nicht geprüft). Bezug zum Katalog: tobaccoCessationCounselling (followup).

#### 10 · `ldctReferral` — Überweisung zur Niedrigdosis-CT an den Erstbefunder

- **Definition:** Überweisung an eine Radiologie mit Genehmigung als Erstbefunder zur Screening-LDCT, zusammen mit Bericht und Selbsterklärung.
- **Abschnitt:** frueherkennung · **Datentyp:** Reference
- **Werte/Einheit:** Überweisung mit Datum und Empfänger (Radiologie mit Genehmigung als Erstbefunder).
- **Bezug zum Katalog:** vorhanden `ldctReferral` (Entwurf) · **Priorität:** A · **Sensibel:** nein
- **Fundstellen:**
  1. Bundesmantelvertrag – Ärzte (BMV-Ä), Fassung „vom 1. November 2026“ laut Titelseite (Entwürfe: Fassung 01.04.2026) — § 13 Abs. 4 S. 1; S. 23 (PDF). Grad: Vertragsnorm (Bundesmantelvertrag bzw. QS-Vereinbarung), Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.kbv.de/documents/infothek/rechtsquellen/bundesmantelvertrag/bmv-aerzte.pdf> (Abruf 2026-12-03)
  2. Beschluss des Erweiterten Bewertungsausschusses, 87. Sitzung, Teil A (EBM, GOP 01871–01881), vom 11.03.2026, Wirkung zum 01.04.2026 — GOP 01875, obligater Leistungsinhalt; S. 4 (PDF). Grad: Abrechnungsbestimmung (EBM), obligater Leistungsinhalt; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung_1/aerztliche_versorgung/verguetung_und_leistungen/beschluesse_ba_eba_de_eg/87_sitzung_eba/EBA_87_Lungenkrebsfrueherkennung.pdf> (Abruf 2026-12-03)
  3. KBV PraxisInfoSpezial „Lungenkrebs-Früherkennung mit Niedrigdosis-Computertomographie bei starken Raucherinnen und Rauchern“, Stand Oktober 2026 — Abschnitt „Auswahl der Risikopersonen“; S. 5 (PDF); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Sind alle Voraussetzungen erfüllt, überweist die Praxis an eine Radiologie (Erstbefunder). Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.kbv.de/documents/infothek/publikationen/praxisinfo/praxisinfospezial-lungenkrebs-frueherkennung.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/ldctReferral.yaml), nicht im Katalog. Stütze: Bundesmantelvertrag und EBM, nicht Verordnung oder Richtlinie. BMV-Ä liegt heute in einer Fassung vom 1. November 2026 vor; § 13 Abs. 4 S. 1 ist gegenüber dem Zitat im Entwurf unverändert. Bezug zum Katalog: referralOrder (primarycare).

#### 11 · `justifyingIndication` — Rechtfertigende Indikation (§ 83 Abs. 3 StrlSchG) mit Zeitpunkt

- **Definition:** Rechtfertigende Indikation des Erstbefunders unter Berücksichtigung des Berichts, mit Zeitpunkt, Person und Befragung zu früheren Strahlenanwendungen.
- **Abschnitt:** frueherkennung · **Datentyp:** string
- **Werte/Einheit:** gestellt | nicht gestellt; Zeitpunkt; stellende Person; Befragung zu früheren Strahlenanwendungen.
- **Bezug zum Katalog:** vorhanden `justifyingIndication` (Entwurf) · **Priorität:** A · **Sensibel:** nein
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 3 Nr. 2; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »die rechtfertigende Indikation nach § 83 Absatz 3 des Strahlenschutzgesetzes für die Untersuchung zur Lungenkrebsfrüherkennung bei der zu untersuchenden Person unter Berücksichtigung des Berichts nach § 2 Absatz 1 Satz 1 Nummer 3 stellt« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. Strahlenschutzgesetz (StrlSchG), vom 27.06.2017, zuletzt geändert durch Art. 12 Abs. 4 G v. 22.10.2026 (BGBl. 2026 I Nr. 318) — § 85 Abs. 1 S. 2 Nr. 1; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »Angaben zur rechtfertigenden Indikation und den Zeitpunkt der Indikationsstellung« <https://www.gesetze-im-internet.de/strlschg/__85.html> (Abruf 2026-12-03)
  3. Strahlenschutzverordnung (StrlSchV), vom 29.11.2018, zuletzt geändert durch Art. 10 G v. 23.10.2024 (BGBl. 2024 I Nr. 324) — § 119 Abs. 3 S. 2; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »Zu diesem Zweck ist die zu untersuchende oder zu behandelnde Person über frühere Anwendungen ionisierender Strahlung oder radioaktiver Stoffe, die für die vorgesehene Anwendung von Bedeutung sein können, zu befragen.« <https://www.gesetze-im-internet.de/strlschv_2018/__119.html> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/justifyingIndication.yaml), nicht im Katalog. Stütze: Verordnung und Strahlenschutzrecht. Das StrlSchG wurde am 22.10.2026 geändert (BGBl. 2026 I Nr. 318), also nach den Entwürfen; der Wortlaut von § 85 Abs. 1 stimmt mit den Zitaten der Entwürfe überein. Das Änderungsgesetz ändert im StrlSchG nur einen Verweis in § 88 Abs. 3 S. 2 (BGBl. 2026 I Nr. 318, Art. 12 Abs. 4; am 2026-12-04 gelesen). Der Entwurf führt das Zitat aus § 119 Abs. 3 S. 2 StrlSchV unter der URL von § 85 StrlSchG; der Wortlaut steht in § 119 StrlSchV.

#### 12 · `priorScreeningImagesAvailability` — Vorliegen von Voraufnahmen und Vorbefunden (§ 4 Abs. 2)

- **Definition:** Status der Voraufnahmen und Vorbefunde der letzten (zwei) Früherkennungsuntersuchungen (vorliegend, keine, angefordert, Verzicht mit Grund) mit Verweis.
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** vorliegend | nicht zutreffend (Erstuntersuchung) | angefordert | Verzicht (nicht möglich oder unverhältnismäßiger Aufwand).
- **Bezug zum Katalog:** vorhanden `priorScreeningImagesAvailability` (Entwurf) · **Priorität:** A · **Sensibel:** nein
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 4 Abs. 2 S. 1 Nr. 1; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »die Computertomographieaufnahmen einschließlich der dazugehörigen Befunde, die bei den letzten beiden vorangegangenen Untersuchungen zur Lungenkrebsfrüherkennung erstellt worden sind, vorliegen oder« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 4 Abs. 2 S. 2; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »kann im Einzelfall auf das Vorliegen der Unterlagen verzichtet werden« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  3. Beschluss des Erweiterten Bewertungsausschusses, 87. Sitzung, Teil A (EBM, GOP 01871–01881), vom 11.03.2026, Wirkung zum 01.04.2026 — GOP 01871, obligater Leistungsinhalt; S. 2 (PDF). Grad: Abrechnungsbestimmung (EBM), obligater Leistungsinhalt; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung_1/aerztliche_versorgung/verguetung_und_leistungen/beschluesse_ba_eba_de_eg/87_sitzung_eba/EBA_87_Lungenkrebsfrueherkennung.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/priorScreeningImagesAvailability.yaml), nicht im Katalog. Stütze: Verordnung, KFE-RL § 41 Abs. 1 S. 2, QS-Vereinbarung § 13e Abs. 2, EBM 01871/01872. Pflicht ist das Vorliegen; den Status oder den Verzichtsgrund zu dokumentieren verlangt keine Norm ausdrücklich. Verzichtsgründe nennen die Tragenden Gründe (S. 18). Der Entwurf zitiert außerdem ACR Lung-RADS v2022 Note 9; der Satz steht in v2026 wortgleich als Note 4.

#### 13 · `ldctInformedConsent` — Aufklärung durch den Erstbefunder und Einwilligung in die LDCT

- **Definition:** Aufklärung vor der LDCT (§ 630e BGB, Strahlenrisiko, Beteiligte, Datenaustausch) mit Ergebnis, Datum, Person und Abschriften.
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** aufgeklärt ja/nein; Einwilligung erteilt | abgelehnt; Datum; aufklärende Person.
- **Bezug zum Katalog:** vorhanden `ldctInformedConsent` (Entwurf) · **Priorität:** A · **Sensibel:** nein
- **Fundstellen:**
  1. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 41 Abs. 2; S. 27 (Richtlinien-PDF). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  2. Strahlenschutzverordnung (StrlSchV), vom 29.11.2018, zuletzt geändert durch Art. 10 G v. 23.10.2024 (BGBl. 2024 I Nr. 324) — § 124 Abs. 1; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »dass eine Person, an der ionisierende Strahlung oder radioaktive Stoffe angewendet werden, vor der Anwendung über das Risiko der Strahlenanwendung informiert wird« <https://www.gesetze-im-internet.de/strlschv_2018/__124.html> (Abruf 2026-12-03)
  3. Bürgerliches Gesetzbuch (BGB), Neufassung vom 02.01.2002, laut gesetze-im-internet.de zuletzt geändert durch Art. 1 G v. 30.11.2026 (BGBl. 2026 I Nr. 361); ob diese Änderung § 630f berührt, nicht geprüft — § 630f Abs. 2 S. 1; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »Eingriffe und ihre Wirkungen, Einwilligungen und Aufklärungen« <https://www.gesetze-im-internet.de/bgb/__630f.html> (Abruf 2026-12-03)
  4. G-BA Tragende Gründe zum Beschluss „Einführung der Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie bei Rauchern“, Beschluss vom 18.06.2025, in Kraft seit 05.09.2025 — zu § 42, Stichwort „Einwilligung der versicherten Person“; S. 19 (PDF). Grad: amtliche Begründung (Tragende Gründe), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/40-268-11634/2025-06-18_KFE-RL_Einf-Lungenkrebsfrueherkennung-Niedrigdosis-CT-Raucher_TrG.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/ldctInformedConsent.yaml), nicht im Katalog. Stütze: Richtlinie, QS-Vereinbarung § 13e Abs. 3, StrlSchV, BGB. § 630f BGB spricht in der heute abgerufenen Fassung von „Behandlungsakte“, die KFE-RL (§ 44) von „Patientenakte“.

#### 14 · `resultTransmissionConsentReferrer` — Einwilligung in die Befundübermittlung an die berichterstellende Praxis

- **Definition:** Einwilligung, dass der Befundbericht auch an die berichterstellende Praxis geht; ohne Einwilligung erhält ihn nur die versicherte Person.
- **Abschnitt:** frueherkennung · **Datentyp:** string
- **Werte/Einheit:** erteilt | nicht erteilt | widerrufen.
- **Bezug zum Katalog:** vorhanden `resultTransmissionConsentReferrer` (Entwurf) · **Priorität:** A · **Sensibel:** nein
- **Fundstellen:**
  1. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 42 Abs. 2 S. 2; S. 27 (Richtlinien-PDF). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/resultTransmissionConsentReferrer.yaml), nicht im Katalog. Stütze: Richtlinie (bedingt: nur wenn der Befundbericht auch an die berichterstellende Praxis gehen soll). Die Anlage I (S. 34) nennt dieselbe Bedingung.

#### 15 · `ldctExamination` — Niedrigdosis-CT des Thorax zur Früherkennung (Durchführung)

- **Definition:** Durchgeführte LDCT nach § 4 und Anlage mit Zeitpunkt, Art, Einrichtung und Verweis auf die DICOM-Studie; Bezug für Fristen und Intervalle.
- **Abschnitt:** frueherkennung · **Datentyp:** string
- **Werte/Einheit:** Zeitpunkt; Art der Anwendung; Einrichtung; Verweis auf die Bildstudie.
- **Bezug zum Katalog:** vorhanden `ldctExamination` (Entwurf) · **Priorität:** A · **Sensibel:** nein
- **Fundstellen:**
  1. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 44 S. 1; S. 29 (Richtlinien-PDF). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  2. Strahlenschutzgesetz (StrlSchG), vom 27.06.2017, zuletzt geändert durch Art. 12 Abs. 4 G v. 22.10.2026 (BGBl. 2026 I Nr. 318) — § 85 Abs. 1 S. 2 Nr. 2; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »den Zeitpunkt und die Art der Anwendung« <https://www.gesetze-im-internet.de/strlschg/__85.html> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/ldctExamination.yaml), nicht im Katalog. Stütze: Richtlinie und StrlSchG. Aufbewahrung zehn Jahre (StrlSchG § 85 Abs. 2 Nr. 2 Buchst. a). Bezug zum Katalog: ctThoraxScan (followup). Zählgrundlage für die „Anzahl untersuchter Personen“ im Quartalsbericht an die KV (KFE-RL § 44 S. 2; Fundstellen bei screeningResultCategory).

#### 16 · `ctdiVol` — Volumen-CT-Dosisindex (CTDIvol) der Spiral-LDCT

- **Definition:** Mittlerer CTDIvol der Spiralaufnahme (mGy, ohne Übersicht) aus dem Dosisbericht; Definitionsmerkmal der LDCT (≤ 1,3 mGy).
- **Abschnitt:** frueherkennung · **Datentyp:** Quantity
- **Werte/Einheit:** mGy; Grenze 1,3 mGy für die Spiralaufnahme, ohne Übersichtsaufnahme; höher nur im Einzelfall wegen der Körperstatur. Merkmal: Grenze überschritten ja/nein; Grund (zulässig ist nur die Körperstatur).
- **Bezug zum Katalog:** vorhanden `ctdiVol` (Entwurf) · **Priorität:** A · **Sensibel:** nein
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 1 Abs. 1 S. 1 Nr. 1; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung; Evidenz: entfällt. Zitat: »ein Volumen-Computertomographie-Dosisindex von 1,3 Milligray nicht überschritten wird oder« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 1 Abs. 1 S. 2; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung; Evidenz: entfällt. Zitat: »Auf den Volumen-Computertomographie-Dosisindex der Niedrigdosis-Computertomographie wird der Volumen-Computertomographie-Dosisindex der dazugehörigen Übersichtsaufnahme nicht angerechnet.« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  3. Strahlenschutzgesetz (StrlSchG), vom 27.06.2017, zuletzt geändert durch Art. 12 Abs. 4 G v. 22.10.2026 (BGBl. 2026 I Nr. 318) — § 85 Abs. 1 S. 2 Nr. 3 Buchst. a; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »Angaben zur Exposition … der untersuchten oder behandelten Person oder zur Ermittlung dieser Exposition« <https://www.gesetze-im-internet.de/strlschg/__85.html> (Abruf 2026-12-03)
  4. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 1 Abs. 1 S. 1 Nr. 2; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung; Evidenz: entfällt. Zitat: »ein höherer Volumen-Computertomographie-Dosisindex als 1,3 Milligray im Einzelfall aufgrund der Körperstatur der zu untersuchenden Person notwendig ist« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  5. Strahlenschutzgesetz (StrlSchG), vom 27.06.2017, zuletzt geändert durch Art. 12 Abs. 4 G v. 22.10.2026 (BGBl. 2026 I Nr. 318) — § 85 Abs. 1a; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift für diagnostische Referenzwerte; ob sie die 1,3-mGy-Grenze der Verordnung erfasst, ist nicht bestätigt; Evidenz: entfällt. Zitat: »Der Strahlenschutzverantwortliche hat dafür zu sorgen, dass eine Überschreitung diagnostischer Referenzwerte sowie die Gründe für diese Überschreitung aufgezeichnet werden.« <https://www.gesetze-im-internet.de/strlschg/__85.html> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/ctdiVol.yaml), nicht im Katalog. Stütze: Verordnung (Begriffsmerkmal) und StrlSchG (Aufzeichnung von Angaben zur Exposition). Eine bestimmte Dosisgröße schreibt § 85 nicht vor; der Entwurf stuft deshalb „mittelbar“ ein. Zusammengelegt (Gegenprüfung 2026-12-04): Der frühere Kandidat ctdiVolExceedanceReason steht jetzt hier. Der Entwurf führt Konformität (≤ 1,3 mGy) und Grund einer Überschreitung (Körperstatur) schon als Attribut (statt des 10/2026 verworfenen ctdiVolExceedanceJustification). Die Verordnung lässt die Überschreitung nur im Einzelfall wegen der Körperstatur zu; den Grund aufzuzeichnen verlangt sie nicht. § 85 Abs. 1a StrlSchG verlangt das für diagnostische Referenzwerte; ob es für die Früherkennungs-LDCT einen solchen Wert gibt, ist nicht bestätigt.

#### 17 · `screeningReadingEvent` — Befundungsvorgang (Rolle, ohne/mit CAD, Software, Person)

- **Definition:** Befundungsschritt mit Rolle (Erst-/Zweitbefunder), Modus (ohne, dann mit CAD), Zeitpunkt, Person und Software-Version; Zweitbefund unabhängig.
- **Abschnitt:** frueherkennung · **Datentyp:** Reference
- **Werte/Einheit:** Rolle (Erst- oder Zweitbefunder); Modus (zuerst ohne, dann mit CAD); Zeitpunkt; befundende Person.
- **Bezug zum Katalog:** vorhanden `screeningReadingEvent` (Entwurf) · **Priorität:** A · **Sensibel:** nein
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 5 Abs. 1; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »die Computertomographieaufnahme zunächst ohne und anschließend unter Nutzung einer Software zur computerassistierten Detektion befundet (Erstbefunder)« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 6 Abs. 1 S. 2; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »muss die folgende Anzahl an Untersuchungen der Lunge mittels Niedrigdosis-Computertomographie zur Lungenkrebsfrüherkennung befunden und dokumentieren« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  3. Strahlenschutzgesetz (StrlSchG), vom 27.06.2017, zuletzt geändert durch Art. 12 Abs. 4 G v. 22.10.2026 (BGBl. 2026 I Nr. 318) — § 85 Abs. 1 S. 2 Nr. 4; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »den erhobenen Befund einer Untersuchung« <https://www.gesetze-im-internet.de/strlschg/__85.html> (Abruf 2026-12-03)
  4. Vereinbarung zur Strahlendiagnostik und -therapie nach § 135 Abs. 2 SGB V (KBV, GKV-Spitzenverband), vom 10.02.1993 in der ab 01.04.2026 geltenden Fassung — § 18 Abs. 2 Nr. 7; S. 20 (PDF). Grad: Kontextstelle: Jahresbericht der KV über die Erfüllung der Mindestzahlen; verlangt dieses Datenelement nicht; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.kbv.de/documents/infothek/rechtsquellen/bundesmantelvertrag/anlage-03-qualitaetssicherung/qs-vereinbarung-strahlendiagnostik.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/screeningReadingEvent.yaml), nicht im Katalog. Stütze: Verordnung, KFE-RL § 42 Abs. 1 und § 44, StrlSchG. Software-Version und Befundzeitpunkt sind nicht normiert. Enthält den Namen der befundenden Person (Angabe über Behandelnde). Zählgrundlage der Mindestzahlen je Befunder (LuKrFrühErkV § 6 Abs. 1 S. 2 und Abs. 2 S. 2; QS-Vereinbarung § 13g Abs. 1). Die Jahreszahl je Befunder ist ein Strukturdatum der Ärztin oder des Arztes und kein Kandidat mehr (Gegenprüfung 2026-12-04, siehe Abschnitt 7).

#### 18 · `cadAnalysisReport` — CAD-Auswertung als erweiterte Bilddokumentation

- **Definition:** Gespeicherte CAD-Auswertung (Detektion, Volumetrie, VDT) als erweiterte Bilddokumentation, z. B. DICOM Chest CAD SR.
- **Abschnitt:** frueherkennung · **Datentyp:** Reference
- **Werte/Einheit:** Dokument oder Bildobjekt mit Detektion, Volumetrie und Volumenverdopplungszeit.
- **Bezug zum Katalog:** vorhanden `cadAnalysisReport` (Entwurf) · **Priorität:** A · **Sensibel:** nein
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — Anlage zu § 4 Abs. 1 S. 1, Zeile „Software zur computerassistierten Detektion“; BGBl. 2024 I Nr. 162, S. 5 (Fundstelle der Anlage laut amtlicher HTML-Fassung). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »Detektion und Volumetrie von Lungenrundherden sowie Berechnung der Volumenverdopplungszeit und Speicherung der Auswertung als erweiterte Bilddokumentation zur strukturierten Befundung« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. Vereinbarung zur Strahlendiagnostik und -therapie nach § 135 Abs. 2 SGB V (KBV, GKV-Spitzenverband), vom 10.02.1993 in der ab 01.04.2026 geltenden Fassung — § 11 Abs. 5; S. 9 (PDF). Grad: Vertragsnorm (Bundesmantelvertrag bzw. QS-Vereinbarung), Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.kbv.de/documents/infothek/rechtsquellen/bundesmantelvertrag/anlage-03-qualitaetssicherung/qs-vereinbarung-strahlendiagnostik.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/cadAnalysisReport.yaml), nicht im Katalog. Stütze: Anlage der Verordnung (Fundstelle der Anlage: BGBl. 2024 I Nr. 162, S. 5). Ein Speicherformat ist nicht vorgeschrieben.

#### 19 · `readerAssessmentCategory` — Befundkategorie je Befunder (Erst-/Zweitbefund)

- **Definition:** Rechtliche Kategorie (unauffällig, kontroll-, abklärungsbedürftig) je Befunder mit Text, Datum und Rolle.
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** unauffällig | kontrollbedürftig | abklärungsbedürftig; je Befunder, mit Datum und Rolle.
- **Bezug zum Katalog:** vorhanden `readerAssessmentCategory` (Entwurf) · **Priorität:** A · **Sensibel:** ja
- **Fundstellen:**
  1. Vereinbarung zur Strahlendiagnostik und -therapie nach § 135 Abs. 2 SGB V (KBV, GKV-Spitzenverband), vom 10.02.1993 in der ab 01.04.2026 geltenden Fassung — § 13f; S. 15 (PDF). Grad: Vertragsnorm (Bundesmantelvertrag bzw. QS-Vereinbarung), Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.kbv.de/documents/infothek/rechtsquellen/bundesmantelvertrag/anlage-03-qualitaetssicherung/qs-vereinbarung-strahlendiagnostik.pdf> (Abruf 2026-12-03)
  2. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 1 Abs. 4; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung; Evidenz: entfällt. Zitat: »aufgrund dessen bereits vor Ablauf von zwölf Monaten eine erneute Untersuchung zur Lungenkrebsfrüherkennung medizinisch indiziert ist, ohne dass ein konkreter Krankheitsverdacht besteht« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/readerAssessmentCategory.yaml), nicht im Katalog. Stütze: QS-Vereinbarung, KFE-RL § 44 S. 1, Verordnung § 1 Abs. 4 und 5. „Unauffällig“ ist nicht legaldefiniert. Die BÄK-Vorgaben (S. 8) nennen die drei Kategorien „negativ“, „kontrollbedürftig“, „abklärungsbedürftig“.

#### 20 · `secondReadingRequest` — Veranlassung der Zweitbefundung (Konsiliarauftrag, Datenübermittlung)

- **Definition:** Konsiliarauftrag des Erstbefunders an eine:n Zweitbefunder:in mit Datum, Empfänger und sicherer Übermittlung der Bilder.
- **Abschnitt:** frueherkennung · **Datentyp:** Reference
- **Werte/Einheit:** Auftrag mit Datum, Empfänger und Übermittlungsweg der Bilder.
- **Bezug zum Katalog:** vorhanden `secondReadingRequest` (Entwurf) · **Priorität:** A · **Sensibel:** nein
- **Fundstellen:**
  1. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 42 Abs. 1 S. 2; S. 27 (Richtlinien-PDF). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  2. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 42 Abs. 1 S. 4; S. 27 (Richtlinien-PDF). Grad: Rechtsnorm, Soll-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  3. Beschluss des Erweiterten Bewertungsausschusses, 87. Sitzung, Teil A (EBM, GOP 01871–01881), vom 11.03.2026, Wirkung zum 01.04.2026 — GOP 01878, obligater Leistungsinhalt; S. 5 (PDF). Grad: Abrechnungsbestimmung (EBM), obligater Leistungsinhalt; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung_1/aerztliche_versorgung/verguetung_und_leistungen/beschluesse_ba_eba_de_eg/87_sitzung_eba/EBA_87_Lungenkrebsfrueherkennung.pdf> (Abruf 2026-12-03)
  4. Bundesmantelvertrag – Ärzte (BMV-Ä), Fassung „vom 1. November 2026“ laut Titelseite (Entwürfe: Fassung 01.04.2026) — § 24 Abs. 4 Nr. 4; S. 37 (PDF). Grad: Vertragsnorm (Bundesmantelvertrag bzw. QS-Vereinbarung), Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.kbv.de/documents/infothek/rechtsquellen/bundesmantelvertrag/bmv-aerzte.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/secondReadingRequest.yaml), nicht im Katalog. Stütze: Verordnung § 5 Abs. 2, Richtlinie, EBM, BMV-Ä (bedingt: nur bei kontroll- oder abklärungsbedürftigem Erstbefund). Den Auftrag selbst zu dokumentieren verlangt keine Norm. Bezug zum Katalog: referralOrder (primarycare).

#### 21 · `screeningResultCategory` — Abschließendes Ergebnis der Früherkennungsuntersuchung

- **Definition:** Abschließende Rechtskategorie (unauffällig, kontroll-, abklärungsbedürftig) mit Datum: Erstbefund oder Ergebnis der gemeinsamen Beurteilung.
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** unauffällig | kontrollbedürftig | abklärungsbedürftig; Grundlage (Erstbefund allein oder gemeinsame Beurteilung); Datum. Merkmal: Konsensuskonferenz bei abweichenden Befunden ja/nein, mit Datum und Form (Präsenz, Video).
- **Bezug zum Katalog:** vorhanden `screeningResultCategory` (Entwurf) · **Priorität:** A · **Sensibel:** ja
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 1 Abs. 5; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung; Evidenz: entfällt. Zitat: »Ein abklärungsbedürftiger Befund ist ein Befund, der mit so hoher Wahrscheinlichkeit auf ein Lungenkarzinom hindeutet, dass ein konkreter Krankheitsverdacht besteht und eine zeitnahe klinische Abklärung angezeigt ist.« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 44 S. 1; S. 29 (Richtlinien-PDF). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  3. G-BA Tragende Gründe zum Beschluss „Einführung der Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie bei Rauchern“, Beschluss vom 18.06.2025, in Kraft seit 05.09.2025 — zu § 42 Abs. 2 und 3, Stichwort „Befundübermittlung“; S. 20 (PDF). Grad: amtliche Begründung (Tragende Gründe), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/40-268-11634/2025-06-18_KFE-RL_Einf-Lungenkrebsfrueherkennung-Niedrigdosis-CT-Raucher_TrG.pdf> (Abruf 2026-12-03)
  4. Beschluss des Erweiterten Bewertungsausschusses, 87. Sitzung, Teil A (EBM, GOP 01871–01881), vom 11.03.2026, Wirkung zum 01.04.2026 — GOP 01881; S. 7 (PDF). Grad: Abrechnungsbestimmung (EBM), Leistungslegende; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung_1/aerztliche_versorgung/verguetung_und_leistungen/beschluesse_ba_eba_de_eg/87_sitzung_eba/EBA_87_Lungenkrebsfrueherkennung.pdf> (Abruf 2026-12-03)
  5. G-BA Tragende Gründe zum Beschluss „Einführung der Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie bei Rauchern“, Beschluss vom 18.06.2025, in Kraft seit 05.09.2025 — zu § 42 Abs. 1, gemeinsame Beurteilung; S. 19 (PDF). Grad: amtliche Begründung (Tragende Gründe), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/40-268-11634/2025-06-18_KFE-RL_Einf-Lungenkrebsfrueherkennung-Niedrigdosis-CT-Raucher_TrG.pdf> (Abruf 2026-12-03)
  6. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.9.1.1; S. 80 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
  7. KBV PraxisInfoSpezial „Lungenkrebs-Früherkennung mit Niedrigdosis-Computertomographie bei starken Raucherinnen und Rauchern“, Stand Oktober 2026 — Tabelle der Leistungen, GOP 01881; S. 9 (PDF); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Berechnungsfähig, wenn bei abweichenden Befunden eine gesonderte Abstimmung nötig ist; rechnen beide Befunder ab. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.kbv.de/documents/infothek/publikationen/praxisinfo/praxisinfospezial-lungenkrebs-frueherkennung.pdf> (Abruf 2026-12-03)
  8. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 44 S. 2; S. 29–30 (Richtlinien-PDF). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  9. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 7 Abs. 2 S. 1; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »dass für eine Prozess- und Ergebnisevaluation der Untersuchung zur Lungenkrebsfrüherkennung bei rauchenden Personen anonymisierte Daten über folgende Punkte erhoben und aufgezeichnet werden« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  10. Beschluss des Erweiterten Bewertungsausschusses, 87. Sitzung, Teil A (EBM, GOP 01871–01881), vom 11.03.2026, Wirkung zum 01.04.2026 — Teil A Nr. 3, Bestimmung 7 zum Abschnitt 1.7.2 EBM; S. 2 (PDF). Grad: Abrechnungsbestimmung (EBM), Berechnungsvoraussetzung; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung_1/aerztliche_versorgung/verguetung_und_leistungen/beschluesse_ba_eba_de_eg/87_sitzung_eba/EBA_87_Lungenkrebsfrueherkennung.pdf> (Abruf 2026-12-03)
  11. Vereinbarung zur Strahlendiagnostik und -therapie nach § 135 Abs. 2 SGB V (KBV, GKV-Spitzenverband), vom 10.02.1993 in der ab 01.04.2026 geltenden Fassung — § 13g Abs. 1 Buchst. a; S. 15 (PDF). Grad: Vertragsnorm (Bundesmantelvertrag bzw. QS-Vereinbarung), Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.kbv.de/documents/infothek/rechtsquellen/bundesmantelvertrag/anlage-03-qualitaetssicherung/qs-vereinbarung-strahlendiagnostik.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/screeningResultCategory.yaml), nicht im Katalog. Stütze: Verordnung § 1 Abs. 4 und 5, § 5 Abs. 3, Richtlinie § 44. Die Zählung der Kategorien speist den Quartalsbericht an die KV (KFE-RL § 44 S. 2) und die anonymisierte Aufzeichnung nach § 7 Abs. 2 LuKrFrühErkV. Der Quartalsbericht selbst ist ein Zählwert je Einrichtung und Quartal und kein Kandidat mehr (Gegenprüfung 2026-12-04, siehe Abschnitt 7); seine Fundstellen stehen jetzt hier. Der Entwurf zitiert zusätzlich ACR Lung-RADS v2022 Note 9; in v2026 steht der Satz als Note 4. Zusammengelegt (Gegenprüfung 2026-12-04): Der frühere Kandidat consensusConferenceOnDiscordantReadings steht jetzt hier. Der Entwurf führt die Konsensuskonferenz bei Dissens schon als optionalen Zusatz (jointAssessment wurde 10/2026 hier eingegliedert). Ob die Befunde abweichen, ergibt sich aus readerAssessmentCategory je Befunder; die BfS-Bewertung nennt die Abweichung als Qualitätsaspekt.

#### 22 · `recommendedManagement` — Empfehlung für das weitere Vorgehen

- **Definition:** Empfohlenes weiteres Vorgehen: reguläre LDCT nach ≥ 12 Monaten, vorgezogene LDCT, Kurzintervall, bei 4A Kontrolle oder PET/CT, Abklärung.
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** reguläre LDCT nach mindestens 12 Monaten | vorgezogene Kontroll-LDCT | Abklärung.
- **Bezug zum Katalog:** vorhanden `recommendedManagement` (Entwurf) · **Priorität:** A · **Sensibel:** nein
- **Fundstellen:**
  1. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 44 S. 1; S. 29 (Richtlinien-PDF). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  2. Vereinbarung zur Strahlendiagnostik und -therapie nach § 135 Abs. 2 SGB V (KBV, GKV-Spitzenverband), vom 10.02.1993 in der ab 01.04.2026 geltenden Fassung — § 13f; S. 15 (PDF). Grad: Vertragsnorm (Bundesmantelvertrag bzw. QS-Vereinbarung), Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.kbv.de/documents/infothek/rechtsquellen/bundesmantelvertrag/anlage-03-qualitaetssicherung/qs-vereinbarung-strahlendiagnostik.pdf> (Abruf 2026-12-03)
  3. ACR Lung-RADS v2026 Assessment Categories, v2026, Release Date November 2026 (Entwürfe: v2022) — Tabelle, Kategorie 4A, Spalte Management; S. 1 (PDF „Lung-RADS-2026-Assessment-Categories“); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: In v2026 lautet das Management bei 4A: LDCT nach 3 Monaten und/oder Überweisung zur klinischen Abklärung; PET/CT ist dort keine Option mehr. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.acr.org/Clinical-Resources/Clinical-Tools-and-Reference/Reporting-and-Data-Systems/Lung-RADS> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/recommendedManagement.yaml), nicht im Katalog. Stütze: Richtlinie und QS-Vereinbarung (bei gemeinsamer Beurteilung). Der Entwurf nennt „bei 4A Kontrolle oder PET/CT“ nach S3 Tab. 17 (hier nicht geprüft). ACR Lung-RADS v2026 hat PET/CT bei 4A gestrichen: Die deutsche Tabelle und das ACR-Original laufen auseinander. Bei 4B nennt v2026 die diagnostische Thorax-CT nicht mehr als Option; v2022 nannte sie. Die deutsche modifizierte Fassung beruht laut DRG/DGP/DGT-Supplement (Tabelle S1, am 2026-12-04 gelesen) auf Lung-RADS 2022.

#### 23 · `recommendedControlInterval` — Empfohlenes Kontrollintervall bis zur nächsten Untersuchung (Monate)

- **Definition:** Empfohlenes Kontrollintervall in Monaten ab LDCT bei kontrollbedürftigem Befund (< 12, z. B. 3 oder 6); daraus Fälligkeitsdatum.
- **Abschnitt:** frueherkennung · **Datentyp:** Quantity
- **Werte/Einheit:** Monate (< 12).
- **Bezug zum Katalog:** vorhanden `recommendedControlInterval` (Entwurf) · **Priorität:** A · **Sensibel:** nein
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 5 Abs. 3 S. 2; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »Handelt es sich nach der gemeinsamen Beurteilung um einen kontrollbedürftigen Befund, ist eine gemeinsame Empfehlung für den Zeitpunkt der nächsten Untersuchung zur Lungenkrebsfrüherkennung abzugeben.« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 42 Abs. 3 Nr. 1; S. 28 (Richtlinien-PDF). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  3. Beschluss des Erweiterten Bewertungsausschusses, 87. Sitzung, Teil A (EBM, GOP 01871–01881), vom 11.03.2026, Wirkung zum 01.04.2026 — GOP 01872, Anmerkung; S. 3 (PDF). Grad: Abrechnungsbestimmung (EBM), Berechnungsvoraussetzung; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung_1/aerztliche_versorgung/verguetung_und_leistungen/beschluesse_ba_eba_de_eg/87_sitzung_eba/EBA_87_Lungenkrebsfrueherkennung.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/recommendedControlInterval.yaml), nicht im Katalog. Stütze: Verordnung, Richtlinie, EBM (bedingt: nur bei kontrollbedürftigem Befund). Die Einheit „Monate“ kommt aus dem EBM. Bezug zum Katalog: followUpInterval, plannedFollowUpAppointment. Der Entwurf zitiert ACR Lung-RADS v2022 Note 2; der Satz steht in v2026 wortgleich in Note 5.

#### 24 · `abnormalResultDiscussion` — Besprechung eines abklärungsbedürftigen Befunds

- **Definition:** Besprechung des abklärungsbedürftigen Befunds und der Abklärung mit der Person (persönlich, Telefon, Video), möglichst vor dem schriftlichen Bericht.
- **Abschnitt:** frueherkennung · **Datentyp:** dateTime
- **Werte/Einheit:** Datum/Zeit; Form (persönlich, Telefon, Video).
- **Bezug zum Katalog:** vorhanden `abnormalResultDiscussion` (Entwurf) · **Priorität:** A · **Sensibel:** ja
- **Fundstellen:**
  1. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 42 Abs. 3 Nr. 2; S. 28 (Richtlinien-PDF). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  2. Beschluss des Erweiterten Bewertungsausschusses, 87. Sitzung, Teil A (EBM, GOP 01871–01881), vom 11.03.2026, Wirkung zum 01.04.2026 — GOP 01880, obligater Leistungsinhalt; S. 6 (PDF). Grad: Abrechnungsbestimmung (EBM), obligater Leistungsinhalt; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung_1/aerztliche_versorgung/verguetung_und_leistungen/beschluesse_ba_eba_de_eg/87_sitzung_eba/EBA_87_Lungenkrebsfrueherkennung.pdf> (Abruf 2026-12-03)
  3. G-BA Tragende Gründe zum Beschluss „Einführung der Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie bei Rauchern“, Beschluss vom 18.06.2025, in Kraft seit 05.09.2025 — zu § 42 Abs. 2 und 3; S. 21 (PDF). Grad: amtliche Begründung (Tragende Gründe), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/40-268-11634/2025-06-18_KFE-RL_Einf-Lungenkrebsfrueherkennung-Niedrigdosis-CT-Raucher_TrG.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/abnormalResultDiscussion.yaml), nicht im Katalog. Stütze: Richtlinie, QS-Vereinbarung § 13e Abs. 5, EBM 01880 (bedingt: nur bei abklärungsbedürftigem Befund). EBM 01880 gilt nur binnen 14 Tagen nach der LDCT und verlangt zusätzlich die Information über spezialisierte Einrichtungen; das fehlt im Entwurf als Merkmal.

#### 25 · `clarificationReferral` — Einleitung der Abklärung: Überweisung an spezialisierte Einrichtung

- **Definition:** Unverzüglich eingeleitete Abklärung: Überweisung zur spezialisierten Einrichtung (Sprechstunde, Fallkonferenz), auch wegen Nebenbefunden.
- **Abschnitt:** diagnostik-staging · **Datentyp:** Reference
- **Werte/Einheit:** Überweisung oder Veranlassung mit Datum und Ziel-Einrichtung.
- **Bezug zum Katalog:** vorhanden `clarificationReferral` (Entwurf) · **Priorität:** A · **Sensibel:** ja
- **Fundstellen:**
  1. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 42 Abs. 3 Nr. 2; S. 28 (Richtlinien-PDF). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  2. Bundesmantelvertrag – Ärzte (BMV-Ä), Fassung „vom 1. November 2026“ laut Titelseite (Entwürfe: Fassung 01.04.2026) — § 13 Abs. 4 S. 5; S. 23 (PDF). Grad: Vertragsnorm (Bundesmantelvertrag bzw. QS-Vereinbarung), Muss-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.kbv.de/documents/infothek/rechtsquellen/bundesmantelvertrag/bmv-aerzte.pdf> (Abruf 2026-12-03)
  3. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 3; S. 5 (Richtlinien-PDF). Grad: Rechtsnorm, Soll-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  4. G-BA Tragende Gründe zum Beschluss „Einführung der Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie bei Rauchern“, Beschluss vom 18.06.2025, in Kraft seit 05.09.2025 — zu § 42 Abs. 2 und 3; S. 21 (PDF). Grad: amtliche Begründung (Tragende Gründe), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/40-268-11634/2025-06-18_KFE-RL_Einf-Lungenkrebsfrueherkennung-Niedrigdosis-CT-Raucher_TrG.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/clarificationReferral.yaml), nicht im Katalog. Stütze: Richtlinie und BMV-Ä. § 13 Abs. 4 S. 5 BMV-Ä gibt den Radiolog:innen der Früherkennung das Recht, bei abklärungsbedürftigem Befund Leistungen zu veranlassen; der Entwurf zitiert diese Stelle nicht. Bezug zum Katalog: referralOrder (primarycare).

#### 26 · `structuredScreeningReport` — Strukturierter Befundbericht der Lungenkrebsfrüherkennung

- **Definition:** Strukturierter Befundbericht mit Befunden, V-Lung-RADS, Rechtskategorie, Empfehlung und verständlicher Erläuterung; an die Person, mit Einwilligung an die Praxis.
- **Abschnitt:** frueherkennung · **Datentyp:** Reference
- **Werte/Einheit:** Dokument. Frist: soll innerhalb von 14 Tagen nach der Aufnahme an die versicherte Person gehen.
- **Bezug zum Katalog:** vorhanden `structuredScreeningReport` (Entwurf) · **Priorität:** A · **Sensibel:** ja
- **Fundstellen:**
  1. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 42 Abs. 2 S. 1; S. 27 (Richtlinien-PDF). Grad: Rechtsnorm, Soll-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  2. G-BA Tragende Gründe zum Beschluss „Einführung der Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie bei Rauchern“, Beschluss vom 18.06.2025, in Kraft seit 05.09.2025 — zu § 42 Abs. 2 und 3; S. 21 (PDF). Grad: amtliche Begründung (Tragende Gründe), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/40-268-11634/2025-06-18_KFE-RL_Einf-Lungenkrebsfrueherkennung-Niedrigdosis-CT-Raucher_TrG.pdf> (Abruf 2026-12-03)
  3. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.7.1; S. 75 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/structuredScreeningReport.yaml), nicht im Katalog. Stütze: Richtlinie (Soll) und QS-Vereinbarung § 13e Abs. 5. Aufbau und Felder des Berichts sind nicht geregelt: Anlagen II und III der KFE-RL sind „[nicht belegt]“. Eine bundesweite Vorlage habe ich bei G-BA und KBV nicht gefunden; die BÄK-Vorgaben verlangen nur, dass die Fortbildung der zuweisenden Ärzt:innen eine Vorlage für deren Bericht bereitstellt (S. 5). Bezug zum Katalog: diagnosticReportDocument (primarycare).

### Gruppe: Entwurf vorhanden; die Norm setzt die Angabe voraus (Rechengrundlage, Kriterium, Technik), verlangt sie aber nicht als eigene Dokumentation

#### 27 · `smokingStatusScreening` — Raucherstatus bei Anspruchsprüfung

- **Definition:** Status des Tabakrauchens (täglich, gelegentlich, ehemals, nie, unbekannt) bei Anspruchsprüfung und Folgekontakten; steuert Unterbrechungsregel und Entwöhnungsangebot.
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** raucht täglich | raucht gelegentlich | ehemals | nie | unbekannt.
- **Bezug zum Katalog:** vorhanden `smokingStatusScreening` (Entwurf) · **Priorität:** B · **Sensibel:** ja
- **Fundstellen:**
  1. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 37 Abs. 1 S. 1; S. 26 (Richtlinien-PDF). Grad: Rechtsnorm, Ziel- bzw. Ankündigungsbestimmung; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  2. KV Baden-Württemberg: „Bericht Lungenkrebs-Screening – Unverbindliche Vorlage für den überweisenden Arzt“, Stand Juni 2026 — Angaben zum Raucherstatus; S. 1 (PDF); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Fragen: aktiver Raucher ja/nein; falls nein, Rauchstopp vor weniger als zehn Jahren ja/nein. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.kvbawue.de/api-file-fetcher?fid=5382> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/smokingStatusScreening.yaml), nicht im Katalog. Stütze: nur mittelbar. Der Status allein entscheidet nicht über den Anspruch; maßgeblich sind Dauer und Packungsjahre. Bezug zum Katalog: smokingStatus (followup).

#### 28 · `cigaretteConsumptionPeriod` — Konsumabschnitt Zigarettenrauchen

- **Definition:** Zeitraum (Beginn, Ende, mind. Jahr) mit annähernd gleichem Zigarettenkonsum; Abschnitte bilden die Raucheranamnese, erster Beginn = Rauchbeginn.
- **Abschnitt:** frueherkennung · **Datentyp:** Period
- **Werte/Einheit:** Beginn und Ende je Abschnitt, mindestens als Jahr.
- **Bezug zum Katalog:** vorhanden `cigaretteConsumptionPeriod` (Entwurf) · **Priorität:** B · **Sensibel:** ja
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 1 Abs. 2 S. 2; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung; Evidenz: entfällt. Zitat: »ist für jedes Jahr des Zigarettenkonsums die im Jahresdurchschnitt pro Tag gerauchte Anzahl der Zigaretten durch 20 zu teilen« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.4.1.1; S. 67 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/cigaretteConsumptionPeriod.yaml), nicht im Katalog. Stütze: nur mittelbar (Rechengrundlage). Die Gliederung in Abschnitte ist eine Modellentscheidung des Entwurfs. Die KV-Vorlagen fragen keine Abschnitte ab.

#### 29 · `cigarettesPerDayInPeriod` — Zigaretten pro Tag im Jahresdurchschnitt je Konsumabschnitt

- **Definition:** Im Jahresdurchschnitt pro Tag gerauchte Zigaretten je Konsumabschnitt; Basis der Packungsjahre (÷ 20), NELSON-Kriterien und PLCOm2012.
- **Abschnitt:** frueherkennung · **Datentyp:** Quantity
- **Werte/Einheit:** Zigaretten pro Tag im Jahresdurchschnitt.
- **Bezug zum Katalog:** vorhanden `cigarettesPerDayInPeriod` (Entwurf) · **Priorität:** B · **Sensibel:** ja
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 1 Abs. 2 S. 2–3; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung; Evidenz: entfällt. Zitat: »die im Jahresdurchschnitt pro Tag gerauchte Anzahl der Zigaretten durch 20 zu teilen. Die nach Satz 2 errechneten Ergebnisse der einzelnen Jahre sind zu addieren.« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/cigarettesPerDayInPeriod.yaml), nicht im Katalog. Stütze: nur mittelbar (Rechengrundlage der Packungsjahre). Laut Tragenden Gründen (S. 17) zählen nur Zigaretten.

#### 30 · `smokingInterruptionPeriod` — Vollständige Rauchunterbrechung

- **Definition:** Zeitraum vollständiger Rauchunterbrechung; Konsum und Jahre davor sowie Unterbrechungsjahre zählen nur bei Unterbrechung unter zehn Jahren.
- **Abschnitt:** frueherkennung · **Datentyp:** Period
- **Werte/Einheit:** Beginn und Ende der vollständigen Unterbrechung; Schwelle 10 Jahre.
- **Bezug zum Katalog:** vorhanden `smokingInterruptionPeriod` (Entwurf) · **Priorität:** B · **Sensibel:** ja
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 1 Abs. 2 S. 4; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung; Evidenz: entfällt. Zitat: »Der Zigarettenkonsum vor einer vollständigen Unterbrechung des Rauchens ist nur dann mitzuzählen, wenn die vollständige Unterbrechung weniger als zehn Jahre beträgt.« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. KBV PraxisInfoSpezial „Lungenkrebs-Früherkennung mit Niedrigdosis-Computertomographie bei starken Raucherinnen und Rauchern“, Stand Oktober 2026 — Abschnitt „Teilnahme am Programm“; S. 4 (PDF); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Bei ehemaligen starken Raucher:innen soll der Rauchstopp weniger als zehn Jahre zurückliegen. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.kbv.de/documents/infothek/publikationen/praxisinfo/praxisinfospezial-lungenkrebs-frueherkennung.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/smokingInterruptionPeriod.yaml), nicht im Katalog. Stütze: nur mittelbar. Dass ein laufender Rauchstopp wie eine Unterbrechung zählt, steht nicht im Verordnungstext; G-BA und KBV legen es so aus.

#### 31 · `symptomAndLungCancerCareStatus` — Asymptomatik und kein laufender Lungenkrebs-Behandlungskontext

- **Definition:** Feststellung, ob die Person asymptomatisch ist und nicht wegen Lungenkrebs in (Nach-)Behandlung; sonst kurative Versorgung statt Früherkennung.
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** asymptomatisch ja/nein; wegen Lungenkrebs in Behandlung oder Nachbehandlung ja/nein; konkreter Verdacht ja/nein.
- **Bezug zum Katalog:** vorhanden `symptomAndLungCancerCareStatus` (Entwurf) · **Priorität:** B · **Sensibel:** ja
- **Fundstellen:**
  1. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 38 Abs. 3; S. 26 (Richtlinien-PDF). Grad: Rechtsnorm, Abgrenzung des Anspruchs (kurative Versorgung statt Früherkennung); Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  2. Strahlenschutzgesetz (StrlSchG), vom 27.06.2017, zuletzt geändert durch Art. 12 Abs. 4 G v. 22.10.2026 (BGBl. 2026 I Nr. 318) — § 5 Abs. 16; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung; Evidenz: entfällt. Zitat: »zur Untersuchung von Personen, die keine Krankheitssymptome und keinen konkreten Krankheitsverdacht aufweisen (asymptomatische Personen)« <https://www.gesetze-im-internet.de/strlschg/__5.html> (Abruf 2026-12-03)
  3. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.3.1; S. 62 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
  4. KV Brandenburg: Musterbericht „Lungenkrebs-Screening – Bericht zur Prüfung der Anspruchsberechtigung (§ 2 LuKrFrühErkV)“, ohne Standangabe im Dokument (PDF-Metadaten: erstellt 12.05.2026) — Nr. 1, Anamnese; S. 1 (PDF); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Ja/Nein-Feld zu einer bekannten Lungenkrebserkrankung. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.kvbb.de/fileadmin/user_upload/pdf/Genehmigungspflichtige_Leistungen/Lungenkrebs-Frueherkennung/Musterbericht_LDCT.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/symptomAndLungCancerCareStatus.yaml), nicht im Katalog. Stütze: nur mittelbar (Abgrenzung der Früherkennung von der kurativen Versorgung). Eine Dokumentation verlangt keine Norm. Bezug zum Katalog: screeningProgramEnrolment (followup), cancerDiagnosis, currentTumorStatus (primarycare).

#### 32 · `screeningExaminationType` — Art der Früherkennungsuntersuchung und Runde

- **Definition:** Einordnung der LDCT: Erstuntersuchung, reguläre Folgeuntersuchung, vorgezogene Kontrolle oder Kurzintervall (Lung-RADS 0), mit Rundennummer.
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** Erst-LDCT | Regel-LDCT (frühestens nach 12 Monaten) | Kontroll-LDCT (vor Ablauf von 12 Monaten nach kontrollbedürftigem Befund); Rundennummer.
- **Bezug zum Katalog:** vorhanden `screeningExaminationType` (Entwurf) · **Priorität:** B · **Sensibel:** nein
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 2 Abs. 2; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung; Evidenz: entfällt. Zitat: »ist nach einem kontrollbedürftigen Befund eine Untersuchung zur Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie vor Ablauf von zwölf Monaten zulässig« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. G-BA Tragende Gründe zum Beschluss „Einführung der Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie bei Rauchern“, Beschluss vom 18.06.2025, in Kraft seit 05.09.2025 — zu § 46 Abs. 2; S. 28 (PDF). Grad: amtliche Begründung (Tragende Gründe), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/40-268-11634/2025-06-18_KFE-RL_Einf-Lungenkrebsfrueherkennung-Niedrigdosis-CT-Raucher_TrG.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/screeningExaminationType.yaml), nicht im Katalog. Stütze: nur mittelbar (Verordnung § 2 Abs. 2, § 4 Abs. 2; EBM 01871 gegen 01872). Die Tragenden Gründe nennen „Erst- oder Folgeuntersuchung“ als Datum des künftigen Monitorings. Die Definition des Entwurfs nennt „Kurzintervall (Lung-RADS 0)“; laut Notiz im Entwurf ist das bewusst kein Wert der Liste (rechtlich zu klären).

#### 33 · `ldctAcquisitionParameters` — Aufnahme- und Rekonstruktionsparameter nach Anlage zu § 4 (mit Konformität)

- **Definition:** Protokollparameter nach Anlage (Gerät, Scan-/Rotationszeit, Kollimation, Pitch, kV/mA, Schichtdicke, Kern, Rekonstruktion, kein Kontrastmittel) mit Konformität.
- **Abschnitt:** frueherkennung · **Datentyp:** Reference
- **Werte/Einheit:** Parameter der Anlage, u. a. Scanzeit ≤ 15 s, Rotationszeit ≤ 0,5 s, Einzelschichtkollimation ≤ 0,7 mm, Pitch 0,9–1,2, Übersichtsaufnahme ≤ 0,2 × CTDIvol der Spirale, kein Kontrastmittel; Konformität ja/nein.
- **Bezug zum Katalog:** vorhanden `ldctAcquisitionParameters` (Entwurf) · **Priorität:** B · **Sensibel:** nein
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 4 Abs. 1; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »Die Anforderungen an den Computertomographen, den Befundarbeitsplatz und die Durchführung der Untersuchung sowie an die Software zur computerassistierten Detektion richten sich nach der Anlage zu dieser Verordnung.« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 7 Abs. 1 S. 2 Nr. 3; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Anforderung an das Qualitätssicherungssystem (keine Einzeldokumentation verlangt); Evidenz: entfällt. Zitat: »die physikalisch-technischen Parameter bei der Erstellung der Computertomographieaufnahme und« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  3. Strahlenschutzverordnung (StrlSchV), vom 29.11.2018, zuletzt geändert durch Art. 10 G v. 23.10.2024 (BGBl. 2024 I Nr. 324) — § 114 Abs. 1 S. 1 Nr. 2; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »die Parameter, die zur Ermittlung der Exposition der untersuchten oder behandelten Person erforderlich sind, elektronisch aufzeichnet und für die Qualitätssicherung elektronisch nutzbar macht« <https://www.gesetze-im-internet.de/strlschv_2018/__114.html> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/ldctAcquisitionParameters.yaml), nicht im Katalog. Stütze: Einhaltung ist Pflicht (Verordnung, QS-Vereinbarung § 11 Abs. 5). Eine Dokumentation der Einzelparameter je Untersuchung verlangt keine Norm; das Gerät muss die Expositionsparameter aber elektronisch aufzeichnen (StrlSchV § 114).

#### 34 · `resultCommunicationToPatient` — Übermittlung des Befundberichts (Zeitpunkt, Weg, Empfänger)

- **Definition:** Zeitpunkt, Weg und Empfänger der Übermittlung des Befundberichts; Nachweis der Soll-Frist von 14 Tagen.
- **Abschnitt:** frueherkennung · **Datentyp:** string
- **Werte/Einheit:** Zeitpunkt; Weg; Empfänger. Soll-Frist 14 Tage nach der Aufnahme.
- **Bezug zum Katalog:** vorhanden `resultCommunicationToPatient` (Entwurf) · **Priorität:** B · **Sensibel:** nein
- **Fundstellen:**
  1. Vereinbarung zur Strahlendiagnostik und -therapie nach § 135 Abs. 2 SGB V (KBV, GKV-Spitzenverband), vom 10.02.1993 in der ab 01.04.2026 geltenden Fassung — § 13e Abs. 5; S. 15 (PDF). Grad: Vertragsnorm (Bundesmantelvertrag bzw. QS-Vereinbarung), Soll-Vorschrift; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.kbv.de/documents/infothek/rechtsquellen/bundesmantelvertrag/anlage-03-qualitaetssicherung/qs-vereinbarung-strahlendiagnostik.pdf> (Abruf 2026-12-03)
  2. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — Anlage I, Abschnitt „Mögliche Ergebnisse“; S. 34 (Richtlinien-PDF). Grad: Bestandteil der Richtlinie (Anlage I, Versicherteninformation), keine Dokumentationspflicht; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  3. Strahlenschutzgesetz (StrlSchG), vom 27.06.2017, zuletzt geändert durch Art. 12 Abs. 4 G v. 22.10.2026 (BGBl. 2026 I Nr. 318) — § 85 Abs. 3 S. 3; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »Der untersuchten oder behandelten Person ist auf deren Wunsch eine Abschrift der Aufzeichnungen zu überlassen.« <https://www.gesetze-im-internet.de/strlschg/__85.html> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/resultCommunicationToPatient.yaml), nicht im Katalog. Stütze: nur mittelbar. Die Frist ist eine Soll-Vorschrift (KFE-RL § 42 Abs. 2 S. 1); den Zeitpunkt der Übermittlung zu dokumentieren verlangt keine Norm.

#### 35 · `pulmonaryNoduleFinding` — Lungenrundherd (Einzelbefund je Rundherd)

- **Definition:** Befund je Rundherd: Kennung, Typ, Lage, Baseline/neu/vorbestehend, Verlauf, benigne bzw. suspekte Merkmale, Bildreferenz.
- **Abschnitt:** frueherkennung · **Datentyp:** Reference
- **Werte/Einheit:** je Rundherd: Kennung, Typ, Lage, neu oder vorbestehend, Verlauf.
- **Bezug zum Katalog:** vorhanden `pulmonaryNoduleFinding` (Entwurf) · **Priorität:** B · **Sensibel:** ja
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — Anlage zu § 4 Abs. 1 S. 1, Zeile „Software zur computerassistierten Detektion“; BGBl. 2024 I Nr. 162, S. 5 (Fundstelle der Anlage laut amtlicher HTML-Fassung). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »Detektion und Volumetrie von Lungenrundherden« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.7.1; S. 74 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
  3. ACR Lung-RADS v2026 Assessment Categories, v2026, Release Date November 2026 (Entwürfe: v2022) — Tabelle und Notes 10–11; S. 1 (Tabelle) und S. 2 (Notes 10–11) (PDF „Lung-RADS-2026-Assessment-Categories“); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: v2026 führt neben soliden, teilsoliden und Milchglas-Rundherden eigene Befundtypen: juxtapleuraler Rundherd, Atemwegsknoten, atypische Lungenzyste. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.acr.org/Clinical-Resources/Clinical-Tools-and-Reference/Reporting-and-Data-Systems/Lung-RADS> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/pulmonaryNoduleFinding.yaml), nicht im Katalog. Stütze: nur mittelbar (Detektion ist Pflichtfunktion der CAD-Software). Einen Einzelbefund je Rundherd verlangt keine Norm. Die Typenliste des Entwurfs (solide, teilsolide, nicht solide) deckt juxtapleurale Rundherde, Atemwegsknoten und atypische Lungenzysten nicht ab. Das ist keine Neuerung von v2026: Schon v2022 führte diese Befundtypen. Der Entwurf zitiert v2022 Note 1; der Satz steht in v2026 wortgleich in Note 1. Bezug zum Katalog: ctThoraxFinding (followup).

#### 36 · `noduleSizeMeasurement` — Rundherdgröße (Volumen, mittlerer Durchmesser, solide Komponente)

- **Definition:** Rundherdvolumen (mm³, ganzzahlig) bzw. mittlerer Durchmesser (mm, eine Dezimale), bei teilsoliden Herden auch solide Komponente.
- **Abschnitt:** frueherkennung · **Datentyp:** Quantity
- **Werte/Einheit:** Volumen in mm³; mittlerer Durchmesser in mm; bei teilsoliden Herden auch die solide Komponente.
- **Bezug zum Katalog:** vorhanden `noduleSizeMeasurement` (Entwurf) · **Priorität:** B · **Sensibel:** nein
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — Anlage zu § 4 Abs. 1 S. 1, Zeile „Software zur computerassistierten Detektion“; BGBl. 2024 I Nr. 162, S. 5 (Fundstelle der Anlage laut amtlicher HTML-Fassung). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »Detektion und Volumetrie von Lungenrundherden sowie Berechnung der Volumenverdopplungszeit« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.8.1; S. 78 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
  3. ACR Lung-RADS v2026 Assessment Categories, v2026, Release Date November 2026 (Entwürfe: v2022) — Note 2 (Nodule Measurement); S. 2 (PDF „Lung-RADS-2026-Assessment-Categories“); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: v2026 rundet lange und kurze Achse und den mittleren Durchmesser auf ganze Millimeter. Eine Regel für Volumina in mm³ enthält v2026 nicht mehr. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.acr.org/Clinical-Resources/Clinical-Tools-and-Reference/Reporting-and-Data-Systems/Lung-RADS> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/noduleSizeMeasurement.yaml), nicht im Katalog. Stütze: nur mittelbar (Volumetrie als Pflichtfunktion der CAD-Software). ÄNDERUNG seit dem Entwurf: Das im Entwurf zitierte ACR-Zitat zur Volumenangabe (v2022 Note 4) steht in Lung-RADS v2026 nicht mehr; v2026 rundet auf ganze Millimeter; der Entwurf führt den Durchmesser mit einer Dezimale. Für Deutschland gilt laut Entwurf weiter die modifizierte Lung-RADS 2022 mit Volumetrie (DRG/DGP/DGT-Supplement, Tabelle S1, am 2026-12-04 gelesen: modifiziert auf Basis von Lung-RADS 2022; S3 Tab. 17 hier nicht geprüft).

#### 37 · `noduleVolumeDoublingTime` — Volumenverdopplungszeit (VDT) des Rundherds

- **Definition:** Volumenverdopplungszeit in Tagen aus zwei oder mehr Volumina, mit Vergleichsuntersuchung, Software und Methode.
- **Abschnitt:** frueherkennung · **Datentyp:** Quantity
- **Werte/Einheit:** Tage.
- **Bezug zum Katalog:** vorhanden `noduleVolumeDoublingTime` (Entwurf) · **Priorität:** B · **Sensibel:** nein
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — Anlage zu § 4 Abs. 1 S. 1, Zeile „Software zur computerassistierten Detektion“; BGBl. 2024 I Nr. 162, S. 5 (Fundstelle der Anlage laut amtlicher HTML-Fassung). Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »Berechnung der Volumenverdopplungszeit und Speicherung der Auswertung als erweiterte Bilddokumentation« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. G-BA Tragende Gründe zum Beschluss „Einführung der Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie bei Rauchern“, Beschluss vom 18.06.2025, in Kraft seit 05.09.2025 — zu § 41; S. 18 (PDF). Grad: amtliche Begründung (Tragende Gründe), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/40-268-11634/2025-06-18_KFE-RL_Einf-Lungenkrebsfrueherkennung-Niedrigdosis-CT-Raucher_TrG.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/noduleVolumeDoublingTime.yaml), nicht im Katalog. Stütze: nur mittelbar (Berechnung ist Pflichtfunktion der CAD-Software). ACR Lung-RADS v2026 definiert Wachstum über den mittleren Durchmesser (Zunahme ≥ 2 mm in 12 Monaten; v2022: > 1,5 mm), nicht über die Volumenverdopplungszeit; diese ist eine Besonderheit der deutschen Fassung.

### Gruppe: Entwurf vorhanden; Stütze nur in amtlicher Begründung, Anlage I, Umsetzungsdokument oder BfS-Bewertung

#### 38 · `lungRadsCategory` — Lung-RADS-Kategorie (V-Lung-RADS 2022) mit Version und S-Modifikator

- **Definition:** V-Lung-RADS-2022-Kategorie 0–4X je Befundung und abschließend, mit Version, Grund bei Kategorie 0 und Modifikator S.
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** 0 | 1 | 2 | 3 | 4A | 4B | 4X; Modifikator S; Version der Klassifikation.
- **Bezug zum Katalog:** vorhanden `lungRadsCategory` (Entwurf) · **Priorität:** B · **Sensibel:** ja
- **Fundstellen:**
  1. G-BA Tragende Gründe zum Beschluss „Einführung der Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie bei Rauchern“, Beschluss vom 18.06.2025, in Kraft seit 05.09.2025 — zu § 42 Abs. 2 und 3; S. 21 (PDF). Grad: amtliche Begründung (Tragende Gründe), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/40-268-11634/2025-06-18_KFE-RL_Einf-Lungenkrebsfrueherkennung-Niedrigdosis-CT-Raucher_TrG.pdf> (Abruf 2026-12-03)
  2. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 43 Abs. 2 S. 2 Nr. 4 (Fortbildungsinhalt); S. 28 (Richtlinien-PDF). Grad: Kontextstelle: regelt den Sachverhalt, verlangt dieses Datenelement nicht; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  3. Vorgaben der BÄK zu Fortbildungsmaßnahmen für Lungenkrebsfrüherkennungsuntersuchung mittels Niedrigdosis-Computertomographie gemäß § 43 KFE-RL, 1. Auflage, 12.12.2025 — Kap. 3, Anforderungen an die Fallbeispiele; S. 6 (PDF); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Befundung nach V-Lung-RADS (Lung-RADS mit Volumenverdopplungszeit) nach der S3-Leitlinie. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.bundesaerztekammer.de/fileadmin/user_upload/BAEK/Themen/Aus-Fort-Weiterbildung/Fortbildung/20251212_Vorgaben_BAEK_FB_Lungenkrebs-Screening_gem.____43_KFE-RL.pdf> (Abruf 2026-12-03)
  4. ACR Lung-RADS v2026 Assessment Categories, v2026, Release Date November 2026 (Entwürfe: v2022) — Titelzeile; S. 1 (PDF „Lung-RADS-2026-Assessment-Categories“); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Die PDF trägt das Veröffentlichungsdatum November 2026. Die ACR-Seite führt v2026 als aktuelle Fassung und v2022 im Archiv. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.acr.org/Clinical-Resources/Clinical-Tools-and-Reference/Reporting-and-Data-Systems/Lung-RADS> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/lungRadsCategory.yaml), nicht im Katalog. Stütze: Die Richtlinie nennt Lung-RADS nur als Fortbildungsinhalt; die Tragenden Gründe sagen „sollte“. Laut Entwurf S3 Empf. 5.9 (EK, soll; hier nicht geprüft). ÄNDERUNG seit dem Entwurf: ACR Lung-RADS v2026 ist erschienen. Die deutsche V-Lung-RADS 2022 ist damit nicht aufgehoben, weicht aber vom aktuellen ACR-Stand ab (u. a. 4A ohne PET/CT, geänderte Mess- und Wachstumsregeln, Rundung auf ganze Millimeter). v2026 nennt keine Volumenschwellen in mm³ mehr, benennt die Kategorien neu (0 „Inconclusive“ statt „Incomplete“) und führt eine interdisziplinäre Besprechung (Note 7) und die schrittweise Herabstufung bei 4B ein. Die deutsche Fassung beruht laut DRG/DGP/DGT-Supplement (Tabelle S1, am 2026-12-04 gelesen) auf Lung-RADS 2022; ob eine Anpassung an v2026 geplant ist, ist nicht geprüft.

#### 39 · `otherTobaccoNicotineProductUse` — Weitere Tabak- und Nikotinprodukte (nicht anrechenbar)

- **Definition:** Konsum anderer Produkte als Zigaretten (Zigarre, Pfeife, Shisha, E-Zigarette, Tabakerhitzer, rauchloser Tabak, Nikotinbeutel); nicht anrechenbar.
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** Produktart (Zigarre, Pfeife, Wasserpfeife, E-Zigarette, Tabakerhitzer, rauchloser Tabak, Nikotinbeutel).
- **Bezug zum Katalog:** vorhanden `otherTobaccoNicotineProductUse` (Entwurf) · **Priorität:** C · **Sensibel:** ja
- **Fundstellen:**
  1. G-BA Tragende Gründe zum Beschluss „Einführung der Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie bei Rauchern“, Beschluss vom 18.06.2025, in Kraft seit 05.09.2025 — zu § 39 Nr. 1 Satz 1 2. Halbsatz; S. 17 (PDF). Grad: amtliche Begründung (Tragende Gründe), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/40-268-11634/2025-06-18_KFE-RL_Einf-Lungenkrebsfrueherkennung-Niedrigdosis-CT-Raucher_TrG.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/otherTobaccoNicotineProductUse.yaml), nicht im Katalog. Stütze: Die Rechtstexte sagen nur, dass diese Produkte nicht zählen. Eine Erfassung empfiehlt laut Entwurf die S3-Leitlinie Rauchen und Tabakabhängigkeit (Gültigkeit abgelaufen; hier nicht geprüft).

#### 40 · `screeningDataUseConsent` — Einwilligung in zentrale Speicherung, Registerabgleich und Forschung

- **Definition:** Zweckbezogene Einwilligungen: zentrale Speicherung, Melde-/Krebsregisterabgleich, Forschung und künftiges G-BA-Monitoring (erteilt, verweigert, widerrufen).
- **Abschnitt:** register-uebergreifend · **Datentyp:** string
- **Werte/Einheit:** je Zweck (zentrale Speicherung, Registerabgleich, Forschung, Monitoring): erteilt | verweigert | widerrufen.
- **Bezug zum Katalog:** vorhanden `screeningDataUseConsent` (Entwurf) · **Priorität:** B · **Sensibel:** nein
- **Fundstellen:**
  1. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 46 Abs. 2; S. 30 (Richtlinien-PDF). Grad: Rechtsnorm, Ziel- bzw. Ankündigungsbestimmung; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  2. G-BA Tragende Gründe zum Beschluss „Einführung der Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie bei Rauchern“, Beschluss vom 18.06.2025, in Kraft seit 05.09.2025 — zu § 46 Abs. 2; S. 28 (PDF). Grad: amtliche Begründung (Tragende Gründe), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/40-268-11634/2025-06-18_KFE-RL_Einf-Lungenkrebsfrueherkennung-Niedrigdosis-CT-Raucher_TrG.pdf> (Abruf 2026-12-03)
  3. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.4.1.1 Nr. 5; S. 67 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/screeningDataUseConsent.yaml), nicht im Katalog. Stütze: nur Ankündigung. Bis das Monitoring geregelt ist, gibt es keinen Empfänger für die Daten. Heute werden nur Zählwerte übermittelt (Anlage I, S. 38; KFE-RL § 44).

#### 41 · `incidentalFinding` — Klinisch relevanter Nebenbefund mit Empfehlung

- **Definition:** Relevanter Nebenbefund ohne Lungenkrebsbezug (z. B. ILA, Aortenaneurysma, Schilddrüse) mit Ausprägung, neu/vorbekannt und Empfehlung.
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** Art des Nebenbefunds; neu oder vorbekannt; Empfehlung.
- **Bezug zum Katalog:** vorhanden `incidentalFinding` (Entwurf) · **Priorität:** B · **Sensibel:** ja
- **Fundstellen:**
  1. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.7.1; S. 75 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
  2. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.9.1.1; S. 81 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
  3. ACR Lung-RADS v2026 Assessment Categories, v2026, Release Date November 2026 (Entwürfe: v2022) — Note 15 (S Modifier); S. 3 (PDF „Lung-RADS-2026-Assessment-Categories“); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Der Modifikator S kennzeichnet klinisch bedeutsame Befunde ohne Bezug zu Lungenkrebs; bekannte und bereits abgeklärte Befunde brauchen ihn nicht. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.acr.org/Clinical-Resources/Clinical-Tools-and-Reference/Reporting-and-Data-Systems/Lung-RADS> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/incidentalFinding.yaml), nicht im Katalog. Stütze: Verordnung und Richtlinie regeln Nebenbefunde nicht. Nur die BfS-Bewertung verlangt die Dokumentation. Der Wortlaut der im Entwurf zitierten ACR-Note 15 hat sich in v2026 leicht geändert. Bezug zum Katalog: comorbidity (primarycare).

#### 42 · `screeningCaseConference` — Interdisziplinäre Fallkonferenz zum abklärungsbedürftigen Befund

- **Definition:** Datum und Ergebnis der thorax-onkologischen Fallkonferenz zum abklärungsbedürftigen Befund (Bildgebung, Diagnosesicherung, Kontrolle).
- **Abschnitt:** tumorboard-therapieentscheidung · **Datentyp:** string
- **Werte/Einheit:** Datum; Ergebnis (weitere Bildgebung, Diagnosesicherung, Kontrolle).
- **Bezug zum Katalog:** vorhanden `screeningCaseConference` (Entwurf) · **Priorität:** B · **Sensibel:** ja
- **Fundstellen:**
  1. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.7.1; S. 75 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
  2. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.8.1; S. 78 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
  3. G-BA Tragende Gründe zum Beschluss „Einführung der Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie bei Rauchern“, Beschluss vom 18.06.2025, in Kraft seit 05.09.2025 — zu § 42 Abs. 2 und 3; S. 21 (PDF). Grad: amtliche Begründung (Tragende Gründe), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/40-268-11634/2025-06-18_KFE-RL_Einf-Lungenkrebsfrueherkennung-Niedrigdosis-CT-Raucher_TrG.pdf> (Abruf 2026-12-03)
  4. ACR Lung-RADS v2026 Assessment Categories, v2026, Release Date November 2026 (Entwürfe: v2022) — Note 7 (Multidisciplinary Discussion); S. 2 (PDF „Lung-RADS-2026-Assessment-Categories“); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: v2026 empfiehlt die interdisziplinäre Besprechung in drei Situationen, u. a. bei PET/CT-negativen 4B-Befunden. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.acr.org/Clinical-Resources/Clinical-Tools-and-Reference/Reporting-and-Data-Systems/Lung-RADS> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/screeningCaseConference.yaml), nicht im Katalog. Stütze: Die Verordnung hat die Fallkonferenzen des BfS nicht übernommen. Die Tragenden Gründe sprechen von einer interdisziplinären Sprechstunde. Laut Entwurf S3 Empf. 5.9, 5.12, 5.13 (hier nicht geprüft). Bezug zum Katalog: tumorBoardDecision (primarycare).

#### 43 · `invasiveWorkupProcedure` — Folge- und Abklärungsmaßnahme nach Screeningbefund (inkl. Komplikation)

- **Definition:** Maßnahme nach Screeningbefund (CT, PET/CT, Bronchoskopie, Biopsie, Resektion) mit Datum, Dignität und Komplikationen.
- **Abschnitt:** diagnostik-staging · **Datentyp:** string
- **Werte/Einheit:** Maßnahme (diagnostische CT, PET/CT, Bronchoskopie, Biopsie, Resektion); Datum; Komplikation.
- **Bezug zum Katalog:** vorhanden `invasiveWorkupProcedure` (Entwurf) · **Priorität:** B · **Sensibel:** ja
- **Fundstellen:**
  1. G-BA Tragende Gründe zum Beschluss „Einführung der Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie bei Rauchern“, Beschluss vom 18.06.2025, in Kraft seit 05.09.2025 — zu § 46 Abs. 2; S. 28 (PDF). Grad: amtliche Begründung (Tragende Gründe), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/40-268-11634/2025-06-18_KFE-RL_Einf-Lungenkrebsfrueherkennung-Niedrigdosis-CT-Raucher_TrG.pdf> (Abruf 2026-12-03)
  2. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.8.1; S. 78 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/invasiveWorkupProcedure.yaml), nicht im Katalog. Stütze: nur Begründung und BfS. Die Tragenden Gründe nennen Komplikationen der Abklärung als Kennzahl des künftigen Monitorings; heute verlangt das keine Norm. Bezug zum Katalog: postTherapyComplication (followup), treatmentSideEffectOrComplication (primarycare).

#### 44 · `workupOutcome` — Ergebnis der Abklärung eines abklärungsbedürftigen Befunds

- **Definition:** Endgültiges Abklärungsergebnis mit Datum: Karzinom gesichert, benigne (mit/ohne invasive Abklärung), anderes Malignom, unklar, nicht erfolgt.
- **Abschnitt:** diagnostik-staging · **Datentyp:** CodeableConcept
- **Werte/Einheit:** Karzinom gesichert | benigne | anderes Malignom | unklar | Abklärung nicht erfolgt; Datum.
- **Bezug zum Katalog:** vorhanden `workupOutcome` (Entwurf) · **Priorität:** B · **Sensibel:** ja
- **Fundstellen:**
  1. G-BA Tragende Gründe zum Beschluss „Einführung der Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie bei Rauchern“, Beschluss vom 18.06.2025, in Kraft seit 05.09.2025 — zu § 46 Abs. 2; S. 28 (PDF). Grad: amtliche Begründung (Tragende Gründe), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/40-268-11634/2025-06-18_KFE-RL_Einf-Lungenkrebsfrueherkennung-Niedrigdosis-CT-Raucher_TrG.pdf> (Abruf 2026-12-03)
  2. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.9.1.1; S. 81 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/workupOutcome.yaml), nicht im Katalog. Stütze: nur Begründung und BfS. § 7 Abs. 2 LuKrFrühErkV und § 44 KFE-RL verlangen nur Zählwerte, kein Abklärungsergebnis. Die Rückmeldung an den Erstbefunder ist nirgends geregelt. Bezug zum Katalog: cancerDiagnosis, tnmStage, tumorHistology (primarycare).

#### 45 · `participationDecision` — Teilnahmeentscheidung der versicherten Person

- **Definition:** Entscheidung mit Datum nach Information, vor der LDCT (nach Aufklärung) und zur Fortsetzung nach dem Ergebnis; bei Ablehnung optional Grund.
- **Abschnitt:** frueherkennung · **Datentyp:** string
- **Werte/Einheit:** angenommen | abgelehnt | unentschieden; Datum.
- **Bezug zum Katalog:** vorhanden `participationDecision` (Entwurf) · **Priorität:** B · **Sensibel:** ja
- **Fundstellen:**
  1. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — Anlage I, Einleitung; S. 31 (Richtlinien-PDF). Grad: Bestandteil der Richtlinie (Anlage I, Versicherteninformation), keine Dokumentationspflicht; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  2. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.4.1.1 Nr. 3; S. 67 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
  3. KV Brandenburg: Musterbericht „Lungenkrebs-Screening – Bericht zur Prüfung der Anspruchsberechtigung (§ 2 LuKrFrühErkV)“, ohne Standangabe im Dokument (PDF-Metadaten: erstellt 12.05.2026) — Nr. 4; S. 1 (PDF); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Ankreuzfeld: Zuweisungsvoraussetzungen erfüllt und Überweisung gewünscht. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.kvbb.de/fileadmin/user_upload/pdf/Genehmigungspflichtige_Leistungen/Lungenkrebs-Frueherkennung/Musterbericht_LDCT.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/participationDecision.yaml), nicht im Katalog. Stütze: Freiwilligkeit steht in Anlage I. Dokumentationspflichtig ist nur die Einwilligung vor der LDCT (siehe ldctInformedConsent). Die BfS-Bewertung verlangt, den Teilnahmewunsch im Aufklärungsbogen festzuhalten. Bezug zum Katalog: patientGoalsAndPreferences (primarycare).

#### 46 · `decisionAidResponse` — Entscheidungshilfe der Versicherteninformation (Antworten)

- **Definition:** Antworten in der Entscheidungshilfe: bevorzugte Option mit Gründen, Entscheidungsstand 0–10 und eigene Fragen für das Gespräch.
- **Abschnitt:** frueherkennung · **Datentyp:** Reference
- **Werte/Einheit:** bevorzugte Option; Gründe dafür und dagegen; Stand der Entscheidung 0–10; eigene Fragen.
- **Bezug zum Katalog:** vorhanden `decisionAidResponse` (Entwurf) · **Priorität:** C · **Sensibel:** ja
- **Fundstellen:**
  1. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — Anlage I, Abschnitt „Unterstützung Ihrer Entscheidung“; S. 39 (Richtlinien-PDF). Grad: Bestandteil der Richtlinie (Anlage I, Versicherteninformation), keine Dokumentationspflicht; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  2. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — Anlage I, Abschnitt „Unterstützung Ihrer Entscheidung“; S. 39 (Richtlinien-PDF). Grad: Bestandteil der Richtlinie (Anlage I, Versicherteninformation), keine Dokumentationspflicht; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/decisionAidResponse.yaml), nicht im Katalog. Stütze: freiwilliges Arbeitsblatt in Anlage I. Keine Norm verlangt, die Antworten zu erfassen oder weiterzugeben.

#### 47 · `screeningEpisode` — Teilnahme-Episode und Status in der Früherkennung

- **Definition:** Klammer über alle Runden mit Status (aktiv, Kontrolle, ausgesetzt, beendet, Wiedereintritt) und bei Ende Datum und Grund.
- **Abschnitt:** frueherkennung · **Datentyp:** string
- **Werte/Einheit:** Zeitraum; Status (aktiv, in Kontrolle, ausgesetzt, beendet, Wiedereintritt); Grund bei Ende.
- **Bezug zum Katalog:** vorhanden `screeningEpisode` (Entwurf) · **Priorität:** C · **Sensibel:** nein
- **Fundstellen:**
  1. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 38 Abs. 1 S. 1; S. 26 (Richtlinien-PDF). Grad: Kontextstelle: regelt den Sachverhalt, verlangt dieses Datenelement nicht; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  2. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.8.1; S. 77 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/screeningEpisode.yaml), nicht im Katalog. Stütze: Die Rechtstexte kennen keine Episode, nur den jährlichen Anspruch und die Ausschlussgründe (KFE-RL § 38). Der Status „ausgesetzt“ lässt sich auf die BfS-Bewertung stützen. Bezug zum Katalog: screeningProgramEnrolment (followup).

### Gruppe: Entwurf vorhanden; keine Stütze in den geprüften Rechtstexten

#### 48 · `screeningInvitation` — Aufforderung, Wiedereinladung, Erinnerung (Recall)

- **Definition:** Aufforderung, Wiedereinladung oder Erinnerung mit Zeitpunkt, Kanal, auffordernder Stelle und Anlass (Erstaufforderung, Jahresrunde, Kontroll-LDCT, Neubewertung).
- **Abschnitt:** frueherkennung · **Datentyp:** string
- **Werte/Einheit:** Zeitpunkt; Kanal; auffordernde Stelle; Anlass (Erstaufforderung, Jahresrunde, Kontroll-LDCT, Neubewertung).
- **Bezug zum Katalog:** vorhanden `screeningInvitation` (Entwurf) · **Priorität:** C · **Sensibel:** nein
- **Fundstellen:**
  1. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 43 Abs. 2 S. 2 Nr. 2 (Fortbildungsinhalt); S. 28 (Richtlinien-PDF). Grad: Kontextstelle: regelt den Sachverhalt, verlangt dieses Datenelement nicht; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  2. KBV PraxisInfoSpezial „Lungenkrebs-Früherkennung mit Niedrigdosis-Computertomographie bei starken Raucherinnen und Rauchern“, Stand Oktober 2026 — Abschnitt „Erstbefundung durch Radiologen“; S. 5 (PDF); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Nach unauffälligem Befund wendet sich die versicherte Person nach zwölf Monaten selbst wieder an eine Praxis für Allgemeinmedizin oder Innere Medizin, die die Kriterien erneut prüft. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.kbv.de/documents/infothek/publikationen/praxisinfo/praxisinfospezial-lungenkrebs-frueherkennung.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/screeningInvitation.yaml), nicht im Katalog. Keine Stütze: Verordnung und Richtlinie sehen kein Einladungs- oder Erinnerungsverfahren vor. Die Früherkennung ist kein organisiertes Programm nach § 25a SGB V; die Tragenden Gründe (S. 28) kündigen die Überführung an, sobald eine europäische Leitlinie vorliegt.

#### 49 · `eligibilityProfileReviewDueDate` — Fälligkeit der erneuten Prüfung des Eignungsprofils

- **Definition:** Fälligkeit der erneuten Eignungsprüfung nach erster LDCT: bis 70 J. alle 5 Jahre, 70–75 J. mind. alle 3 Jahre, vorgezogen bei neuer Komorbidität.
- **Abschnitt:** frueherkennung · **Datentyp:** date
- **Werte/Einheit:** Datum.
- **Bezug zum Katalog:** vorhanden `eligibilityProfileReviewDueDate` (Entwurf) · **Priorität:** C · **Sensibel:** nein
- **Fundstellen:**
  1. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 38 Abs. 1 S. 1; S. 26 (Richtlinien-PDF). Grad: Kontextstelle: regelt den Sachverhalt, verlangt dieses Datenelement nicht; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  2. KBV PraxisInfoSpezial „Lungenkrebs-Früherkennung mit Niedrigdosis-Computertomographie bei starken Raucherinnen und Rauchern“, Stand Oktober 2026 — Abschnitt „Erstbefundung durch Radiologen“; S. 5 (PDF); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Nach unauffälligem Befund prüft die Praxis vor der nächsten Runde die Teilnahmekriterien erneut. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.kbv.de/documents/infothek/publikationen/praxisinfo/praxisinfospezial-lungenkrebs-frueherkennung.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/eligibilityProfileReviewDueDate.yaml), nicht im Katalog. Keine Stütze: Fristen von fünf bzw. drei Jahren für die erneute Eignungsprüfung stehen nur in der S3-Leitlinie (laut Entwurf Empf. 5.6; hier nicht geprüft). Nach der KBV-Darstellung wird nach unauffälligem Befund vor der nächsten Runde neu geprüft; EBM 01875 ist einmal im Krankheitsfall berechnungsfähig.

#### 50 · `participantExperienceFeedback` — Rückmeldung der Teilnehmenden (PREM, Belastung)

- **Definition:** Optionale Rückmeldung nach der Mitteilung zu Information, Termin, Untersuchung, Wartezeit, Angst und Verständnis; ggf. EQ-5D-5L.
- **Abschnitt:** frueherkennung · **Datentyp:** string
- **Werte/Einheit:** Antworten eines lokalen Fragebogens (Information, Termin, Untersuchung, Wartezeit, Angst, Verständnis).
- **Bezug zum Katalog:** vorhanden `participantExperienceFeedback` (Entwurf) · **Priorität:** C · **Sensibel:** ja
- **Fundstellen:**
  1. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 37 Abs. 1 S. 2; S. 26 (Richtlinien-PDF). Grad: Kontextstelle: regelt den Sachverhalt, verlangt dieses Datenelement nicht; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/participantExperienceFeedback.yaml), nicht im Katalog. Keine Stütze: Die Zielbestimmung verlangt keine Erhebung. Der Entwurf stützt sich auf ein Protokoll des englischen Programms (hier nicht geprüft). Enthält Angaben zu Angst und Belastung.

#### 51 · `noduleMalignancyProbability` — Malignitätswahrscheinlichkeit des Rundherds

- **Definition:** Malignitätswahrscheinlichkeit in % mit Modell (Brock/PanCan, Herder); Entscheidungskriterium bei Lung-RADS 4A (> 10 %).
- **Abschnitt:** frueherkennung · **Datentyp:** Quantity
- **Werte/Einheit:** Prozent; verwendetes Modell.
- **Bezug zum Katalog:** vorhanden `noduleMalignancyProbability` (Entwurf) · **Priorität:** C · **Sensibel:** ja
- **Fundstellen:**
  1. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.7.2, nach Tabelle 21; S. 76 (Bundesanzeiger-PDF). Grad: Hintergrund der BfS-Bewertung, keine Anforderung; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
  2. ACR Lung-RADS v2026 Assessment Categories, v2026, Release Date November 2026 (Entwürfe: v2022) — Note 13 (Category 4B); S. 3 (PDF „Lung-RADS-2026-Assessment-Categories“); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: v2026 ermutigt bei Kategorie 4B dazu, das Risikomodell nach McWilliams für die Empfehlung zu nutzen. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.acr.org/Clinical-Resources/Clinical-Tools-and-Reference/Reporting-and-Data-Systems/Lung-RADS> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/noduleMalignancyProbability.yaml), nicht im Katalog. Keine Stütze in den Rechtstexten; die BfS-Bewertung lässt die Eignung für die Routine offen. Der Entwurf knüpft den Wert an Lung-RADS 4A (> 10 %, PET/CT) nach S3 Tab. 17. ACR v2026 nennt das Modell nach McWilliams wie schon v2022 bei 4B (Note 13) und hat PET/CT bei 4A gestrichen.

#### 52 · `coronaryArteryCalcification` — Koronararterienverkalkung (visuell, optional Agatston)

- **Definition:** Koronarkalk visuell (keine, gering, mäßig, schwer), optional Agatston-Score, mit Empfehlung zur hausärztlichen Abklärung.
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** keine | gering | mäßig | schwer; optional Agatston-Score.
- **Bezug zum Katalog:** vorhanden `coronaryArteryCalcification` (Entwurf) · **Priorität:** C · **Sensibel:** nein
- **Fundstellen:**
  1. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.7.1; S. 75 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
  2. Vogel-Claussen J et al.: Positionspapier zur Implementierung eines nationalen organisierten Programms in Deutschland zur Früherkennung von Lungenkrebs in Risikopopulationen mittels Low-dose-CT-Screening (DRG, DGP, DGT u. a.), Zusatzmaterial, RöFo 2024; 196(2): 134–153, doi:10.1055/a-2178-2846; Supplement-PDF erstellt 14.09.2023 — Tabelle S1, Anmerkung 15; S. 7 (Supplement-PDF); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Emphysem und Koronarkalk sollen als häufige Komorbiditäten routinemäßig im Befund angegeben werden. Grad: kein Grad (Positionspapier von Fachgesellschaften); Evidenz: entfällt. <https://www.thieme-connect.de/media/roefo/202402/supmat/roefo-21782846_10-1055-a-2178-2846-s.pdf> (Abruf 2026-12-04)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/coronaryArteryCalcification.yaml), nicht im Katalog. Keine Stütze: Die geprüften Rechtstexte und die BfS-Bewertung nennen Koronarkalk nicht eigens. Der Entwurf stützt sich auf das DRG/DGP/DGT-Supplement und eine europäische Stellungnahme. Das Supplement (am 2026-12-04 gelesen) empfiehlt, Koronarkalk routinemäßig im Befund anzugeben; die europäische Stellungnahme wurde nicht erneut gelesen. Spezialfall von incidentalFinding.

#### 53 · `emphysemaSeverity` — Lungenemphysem – Ausprägung

- **Definition:** Emphysem-Ausprägung (kein, leicht < 25 %, mittel 25–50 %, schwer > 50 %); Nebenbefund und Brock-Eingang.
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** kein | leicht | mittel | schwer.
- **Bezug zum Katalog:** vorhanden `emphysemaSeverity` (Entwurf) · **Priorität:** C · **Sensibel:** nein
- **Fundstellen:**
  1. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.7.1; S. 75 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
  2. Vogel-Claussen J et al.: Positionspapier zur Implementierung eines nationalen organisierten Programms in Deutschland zur Früherkennung von Lungenkrebs in Risikopopulationen mittels Low-dose-CT-Screening (DRG, DGP, DGT u. a.), Zusatzmaterial, RöFo 2024; 196(2): 134–153, doi:10.1055/a-2178-2846; Supplement-PDF erstellt 14.09.2023 — Tabelle S1, Anmerkung 15; S. 7 (Supplement-PDF); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Emphysem und Koronarkalk sollen als häufige Komorbiditäten routinemäßig im Befund angegeben werden. Grad: kein Grad (Positionspapier von Fachgesellschaften); Evidenz: entfällt. <https://www.thieme-connect.de/media/roefo/202402/supmat/roefo-21782846_10-1055-a-2178-2846-s.pdf> (Abruf 2026-12-04)
- **Standards:** keine heute geprüft. Zuordnungen stehen im Entwurf (Stand 2026-10-15, hier nicht erneut geprüft).
- **Hinweise:** Screening-Entwurf (Branch feat/screening-episode-preparation, docs/screening/entwuerfe/emphysemaSeverity.yaml), nicht im Katalog. Keine Stütze in den Rechtstexten. Die BfS-Bewertung nennt das Emphysem nur als mögliche Größe von Risikomodellen (S. 65), nicht als Nebenbefund. Das DRG/DGP/DGT-Supplement (am 2026-12-04 gelesen) empfiehlt, das Emphysem routinemäßig im Befund anzugeben. Quellen des Entwurfs wie bei coronaryArteryCalcification. Spezialfall von incidentalFinding.

### Gruppe: ergänzt einen Entwurf oder ein Katalogelement

#### 54 · `tobaccoCessationOutcome` — Teilnahme an einer Tabakentwöhnung und ihr Ergebnis

- **Definition:** Angabe, ob die Person nach dem Angebot an einer Tabakentwöhnung teilgenommen hat und ob sie rauchfrei geworden ist, mit Datum der Feststellung.
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** teilgenommen ja/nein; Ergebnis: rauchfrei | nicht rauchfrei | unbekannt; Datum.
- **Bezug zum Katalog:** ergaenzt `tobaccoCessationCounselling` (Katalog) · **Priorität:** B · **Sensibel:** ja
- **Fundstellen:**
  1. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.9.1.1; S. 81 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft.
- **Hinweise:** Der Entwurf tobaccoCessationOfferScreening hält Angebot und Reaktion fest, nicht Teilnahme und Erfolg. Im Katalog gibt es tobaccoCessationCounselling und smokingStatus (beide followup). Verordnung und Richtlinie verlangen die Angabe nicht; die BfS-Bewertung nennt sie als Qualitätsaspekt. Der Erfolg lässt sich aus dem Raucherstatus der Folgerunde ableiten.

#### 55 · `birthDate` — Geburtsdatum (taggenau, für das Alterskriterium der Früherkennung)

- **Definition:** Vollständiges Geburtsdatum der versicherten Person. Daran hängt, ob das 50. Lebensjahr vollendet und das 76. noch nicht vollendet ist; den Stichtag legen die Rechtstexte nicht ausdrücklich fest.
- **Abschnitt:** frueherkennung · **Datentyp:** date
- **Werte/Einheit:** Datum (Tag, Monat, Jahr); Kriterium: 50. Lebensjahr vollendet, 76. noch nicht vollendet.
- **Bezug zum Katalog:** ergaenzt `birthYear` (Katalog) · **Priorität:** A · **Sensibel:** nein
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 2 Abs. 1 S. 1 Nr. 1; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Begriffsbestimmung bzw. Zulässigkeitsvoraussetzung; Evidenz: entfällt. Zitat: »die das 50., aber noch nicht das 76. Lebensjahr vollendet haben« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. G-BA Krebsfrüherkennungs-Richtlinie (KFE-RL), Fassung vom 18.06.2009, zuletzt geändert am 18.12.2025 (BAnz AT 11.03.2026 B4), in Kraft seit 12.03.2026 — § 1 Abs. 2 Buchst. c; S. 4 (Richtlinien-PDF). Grad: Rechtsnorm, Zweck- und Altersbestimmung; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/62-492-4074/KFE-RL_2025-12-18_iK-2026-03-12.pdf> (Abruf 2026-12-03)
  3. KV Baden-Württemberg: „Bericht Lungenkrebs-Screening – Unverbindliche Vorlage für den überweisenden Arzt“, Stand Juni 2026 — Allgemeine Angaben zum Versicherten; S. 1 (PDF); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Feld Geburtsdatum (TTMMJJJJ) und Ja/Nein-Frage zum Alter 50 bis 75. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.kvbawue.de/api-file-fetcher?fid=5382> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft.
- **Hinweise:** Kein Entwurf führt das Alter oder das Geburtsdatum; der Katalog kennt nur birthYear (primarycare). Mit dem Jahr allein lässt sich das Kriterium an den Rändern nicht entscheiden. Vorbefassung: ageAtEligibilityCheck in der Gegenprüfung 10/2026 verworfen (aus dem Geburtsdatum ableitbar). Vorschlag: birthYear für die Früherkennung um das volle Datum ergänzen oder die Genauigkeit als Merkmal führen. Identifizierendes Stammdatum; der Katalog führt mit birthYear bewusst die „datensparsame Variante des Geburtsdatums“. Nach der Definition in Abschnitt 3 nicht als sensibel markiert; die Datensparsamkeit ist bei der Entscheidung zu beachten. Die Normen verlangen die Prüfung des Alters, nicht die Dokumentation des Datums; das Dossier (zu ageAtEligibilityCheck) empfiehlt das volle Datum in der Screening-Phase. Der Beschluss des G-BA vom 15.10.2026 ändert § 1 Abs. 2 Buchst. a (Mammographie), nicht Buchst. c.

#### 56 · `ldctImageQualityAssessment` — Diagnostische Bildqualität der LDCT und Wiederholung wegen Qualitätsmangel

- **Definition:** Beurteilung, ob die Aufnahme diagnostisch verwertbar ist, und Angabe, ob die LDCT wegen eines Qualitätsmangels wiederholt wurde.
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** ausreichend | eingeschränkt | nicht beurteilbar; Wiederholung wegen Qualitätsmangel ja/nein.
- **Bezug zum Katalog:** ergaenzt `lungRadsCategory` (Entwurf) · **Priorität:** B · **Sensibel:** nein
- **Fundstellen:**
  1. Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV), BMUV, vom 15.05.2024 (BGBl. 2024 I Nr. 162), in Kraft seit 01.07.2024; am 2026-12-03 ohne Änderungsvermerk — § 7 Abs. 1 S. 2 Nr. 2; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Anforderung an das Qualitätssicherungssystem (keine Einzeldokumentation verlangt); Evidenz: entfällt. Zitat: »die diagnostische Bildqualität der Computertomographieaufnahme« <https://www.gesetze-im-internet.de/lukrfr_herkv/BJNR0A20A0024.html> (Abruf 2026-12-03)
  2. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.9.1.1; S. 80 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
  3. ACR Lung-RADS v2026 Assessment Categories, v2026, Release Date November 2026 (Entwürfe: v2022) — Tabelle, Kategorie 0; S. 1 (PDF „Lung-RADS-2026-Assessment-Categories“); kein wörtliches Zitat (geschütztes Dokument), sinngemäß: Kategorie 0 gilt u. a., wenn die Lunge ganz oder teilweise nicht beurteilbar ist. Grad: kein Grad (Umsetzungs- oder Informationsdokument); Evidenz: entfällt. <https://www.acr.org/Clinical-Resources/Clinical-Tools-and-Reference/Reporting-and-Data-Systems/Lung-RADS> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft.
- **Hinweise:** Bezug geändert (Gegenprüfung 2026-12-04): Der Entwurf lungRadsCategory führt den Grund bei Kategorie 0 und bildet „nicht beurteilbar“ darüber ab; deshalb hat die Gegenprüfung 10/2026 ldctImageQuality verworfen. Neu wären nur die Stufe „eingeschränkt“ und die Angabe, ob die LDCT wegen eines Qualitätsmangels wiederholt wurde; die Wiederholung könnte auch bei ldctExamination stehen. § 7 Abs. 1 S. 2 Nr. 2 LuKrFrühErkV ist eine Anforderung an das QS-System, keine Pflicht je Untersuchung. Die Wiederholungsrate, die das BfS als Qualitätsaspekt nennt, lässt sich aus lungRadsCategory allein nicht zählen.

#### 57 · `incidentalFindingsHandlingAgreement` — Vereinbarung zum Umgang mit Zufallsbefunden

- **Definition:** Vor der Teilnahme getroffene Vereinbarung, ob und wie Zufallsbefunde mitgeteilt und abgeklärt werden.
- **Abschnitt:** frueherkennung · **Datentyp:** CodeableConcept
- **Werte/Einheit:** Mitteilung und Abklärung gewünscht | informierter Selbstausschluss.
- **Bezug zum Katalog:** ergaenzt `patientGoalsAndPreferences` (Katalog) · **Priorität:** C · **Sensibel:** ja
- **Fundstellen:**
  1. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.4.1.1 Nr. 4; S. 67 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft.
- **Hinweise:** Nur BfS-Bewertung; Verordnung, Richtlinie und Versicherteninformation kennen die Vereinbarung nicht. Vorbefassung: In der Gegenprüfung 10/2026 als incidentalFindingsDisclosurePreference verworfen. Ein Verzicht auf Mitteilung steht im Spannungsverhältnis zur Pflicht, den Befund aufzuzeichnen (StrlSchG § 85 Abs. 1 S. 2 Nr. 4). Bezug geändert (Gegenprüfung 2026-12-04): Das Dossier bildet eine solche Präferenz als Freitext in patientGoalsAndPreferences (Katalog, primarycare) ab; die Entscheidung zu Zufallsbefunden (E14) ist offen.

### Gruppe: neu (von keinem Entwurf gedeckt)

#### 58 · `lungCancerRiskModelScore` — Modellbasiertes Lungenkrebsrisiko (Risikoprofil)

- **Definition:** Mit einem Risikomodell berechnetes individuelles Lungenkrebsrisiko bei der Anamnese, mit Angabe des Modells.
- **Abschnitt:** frueherkennung · **Datentyp:** Quantity
- **Werte/Einheit:** Prozent; verwendetes Modell (die BfS-Bewertung nennt als Beispiel PLCOm2012).
- **Bezug zum Katalog:** neu · **Priorität:** B · **Sensibel:** ja
- **Fundstellen:**
  1. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.3.2.3; S. 66 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft.
- **Hinweise:** Die Verordnung hat die Empfehlung nicht übernommen; der Anspruch hängt nur an Alter, Dauer und Packungsjahren. Vorbefassung: In der Gegenprüfung 10/2026 als lungCancerRiskModelScore verworfen (Entscheidung E4 des Dossiers: PLCOm2012 nur optional). Das BfS denkt an ein Modell aus Alter, Geschlecht und Rauchanamnese (S. 66). PLCOm2012 braucht laut Dossier auch Angaben zur Herkunft; das wäre eine besondere Datenkategorie.

#### 59 · `lungCancerDetectionMode` — Entdeckungsweg des Lungenkarzinoms (Früherkennung, Intervallkarzinom, außerhalb)

- **Definition:** Angabe, ob ein Lungenkarzinom in der Früherkennung entdeckt wurde, zwischen zwei Runden nach unauffälligem Befund auftrat (Intervallkarzinom) oder außerhalb der Früherkennung diagnostiziert wurde.
- **Abschnitt:** register-uebergreifend · **Datentyp:** CodeableConcept
- **Werte/Einheit:** in der Früherkennung entdeckt | Intervallkarzinom | außerhalb der Früherkennung.
- **Bezug zum Katalog:** neu · **Priorität:** B · **Sensibel:** ja
- **Fundstellen:**
  1. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.9.1.3; S. 82 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
  2. G-BA Tragende Gründe zum Beschluss „Einführung der Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie bei Rauchern“, Beschluss vom 18.06.2025, in Kraft seit 05.09.2025 — zu § 46 Abs. 2; S. 28 (PDF). Grad: amtliche Begründung (Tragende Gründe), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.g-ba.de/downloads/40-268-11634/2025-06-18_KFE-RL_Einf-Lungenkrebsfrueherkennung-Niedrigdosis-CT-Raucher_TrG.pdf> (Abruf 2026-12-03)
  3. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.9.1.2; S. 81 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft.
- **Hinweise:** Heute ohne Rechtsgrundlage: Ein Abgleich mit den Krebsregistern ist für die LDCT nicht geregelt; der G-BA will die Voraussetzungen für ein Monitoring bis Ende 2028 schaffen. Vorbefassung: In der Gegenprüfung 10/2026 als lungCancerDetectionMode verworfen (Auswertung statt Erfassung; laut Dossier aus workupOutcome, screeningEpisode und cancerDiagnosis ableitbar, Kategorien nicht disjunkt). Ohne dieses Merkmal lassen sich Stadienverteilung und Histologie „in Fällen aus der Früherkennung“ mit tnmStage und tumorHistology (Katalog, primarycare) nicht auswerten. In der XSD des oBDS v3.1.0 (Datei aus Teil 01; Aktualität hier nicht erneut geprüft) gibt es kein Feld für den Entdeckungsweg, nur den Meldeanlass.

#### 60 · `screeningImageDataTransfer` — Weitergabe der Bilddaten und Befunde der Früherkennungs-LDCT

- **Definition:** Übermittlung oder Überlassung der CT-Bilddaten und Befunde an eine weiter untersuchende Stelle, an den Erstbefunder einer späteren Runde oder an die versicherte Person, mit Datum, Empfänger und Weg.
- **Abschnitt:** frueherkennung · **Datentyp:** Reference
- **Werte/Einheit:** Datum; Empfänger (abklärende Einrichtung, anderer Erstbefunder, versicherte Person); Weg (elektronisch, Datenträger, Post).
- **Bezug zum Katalog:** neu · **Priorität:** B · **Sensibel:** nein
- **Fundstellen:**
  1. Strahlenschutzgesetz (StrlSchG), vom 27.06.2017, zuletzt geändert durch Art. 12 Abs. 4 G v. 22.10.2026 (BGBl. 2026 I Nr. 318) — § 85 Abs. 3 S. 1 Nr. 3; amtliche HTML-Fassung ohne Seitenzählung. Grad: Rechtsnorm, Muss-Vorschrift; Evidenz: entfällt. Zitat: »einem weiter untersuchenden oder behandelnden Arzt oder Zahnarzt Auskünfte über die Aufzeichnungen zu erteilen und ihm die Aufzeichnungen sowie die Röntgenbilder, die digitalen Bilddaten und die sonstigen Untersuchungsdaten vorübergehend zu überlassen« <https://www.gesetze-im-internet.de/strlschg/__85.html> (Abruf 2026-12-03)
  2. Beschluss des Erweiterten Bewertungsausschusses, 87. Sitzung, Teil A (EBM, GOP 01871–01881), vom 11.03.2026, Wirkung zum 01.04.2026 — GOP 01880, fakultativer Leistungsinhalt; S. 6 (PDF). Grad: Abrechnungsbestimmung (EBM), fakultativer Leistungsinhalt; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung_1/aerztliche_versorgung/verguetung_und_leistungen/beschluesse_ba_eba_de_eg/87_sitzung_eba/EBA_87_Lungenkrebsfrueherkennung.pdf> (Abruf 2026-12-03)
  3. BfS: Lungenkrebsfrüherkennung mittels Niedrigdosis-Computertomographie – Wissenschaftliche Bewertung gemäß § 84 Abs. 3 StrlSchG, Bekanntmachung BAnz AT 06.12.2021 B4 (Berichtsnummer im Bundesanzeiger: BfS-34/21) — Kap. 3.1; S. 58 (Bundesanzeiger-PDF). Grad: fachliche Anforderung des BfS (wissenschaftliche Bewertung), nicht normativ; Evidenz: entfällt. Zitat: [Wortlaut nicht wiedergegeben, siehe Fundstelle] <https://www.bundesanzeiger.de/pub/publication/d41HjqBlCkvEXFMzaEJ/content/211111001192M001/BAnzAT06122021B400.pdf> (Abruf 2026-12-03)
- **Standards:** keine heute geprüft.
- **Hinweise:** Von keinem Entwurf gedeckt und im Dossier nicht verworfen. secondReadingRequest deckt nur die Übermittlung an den Zweitbefunder, priorScreeningImagesAvailability nur die Empfängerseite der Folgerunde. Die Überlassung ist Pflicht (StrlSchG), ihre Dokumentation nicht. Wichtig für den Übergang in die Abklärung und beim Wechsel der Radiologie. Überschneidung: Die Übermittlung des Befundberichts an die versicherte Person führt resultCommunicationToPatient, die Überweisung zur Abklärung clarificationReferral, die Einwilligung in Datenweitergaben resultTransmissionConsentReferrer. Eigenständig ist nur die Weitergabe der Bilddaten.

## 6 Offene Punkte

- Quartalsbericht und Jahresbefundzahlen: Die Gegenprüfung hat sie als Kandidaten entfernt (Zählwerte je Einrichtung bzw. je Ärztin oder Arzt). Offen bleibt, ob solche Kennzahlen in einen eigenen Kennzahlenteil gehören oder draußen bleiben (Dossier, Entscheidung E18).
- Lung-RADS: Bleibt der Katalog bei der deutschen V-Lung-RADS 2022 (Basis ACR Lung-RADS 2022; S3 Tab. 17) oder führt er die Version als Pflichtmerkmal und bildet v2026 zusätzlich ab? Klinische Klärung mit der Radiologie nötig.
- Strukturierter Befundbericht: Es gibt keine bundesweite Feldliste. Bis eine Vorlage vorliegt, bleibt der Inhalt eine Modellentscheidung.
- Geburtsdatum: Der Katalog führt nur das Geburtsjahr (datensparsam); das Alterskriterium braucht das volle Datum.
- Zuweiserkreis: § 6 Abs. 3 LuKrFrühErkV nennt nur Innere Medizin, Allgemeinmedizin und Arbeitsmedizin; der EBM lässt seit 01.10.2026 (BA 854) auch Praktische Ärzte und Ärzte ohne Gebietsbezeichnung abrechnen. Betrifft die Selbsterklärung (jetzt bei `eligibilityReport`). Rechtlich nicht bewertet.
- Monitoring: Der G-BA will die Voraussetzungen bis Ende 2028 schaffen. Erst dann steht fest, welche personenbezogenen Daten (Karzinomdiagnose, Stadium, Komplikationen, Intervallkarzinome) gemeldet werden.
- Quellenfehler in den Entwürfen (bei Übernahme korrigieren): § 119 Abs. 3 StrlSchV (`justifyingIndication`) und § 5 Abs. 16 StrlSchG (`symptomAndLungCancerCareStatus`) stehen unter der URL von § 85 StrlSchG; ein Satz der Tragenden Gründe zur Versicherteninformation (`participationDecision`) steht unter der URL des Beschlusses; der KVBW-Satz in `eligibilityReport` steht nicht in der verlinkten PDF; drei ACR-Zitate (`ctdiVol`, `decisionAidResponse`, `tobaccoCessationOfferScreening`) stammen nicht aus Lung-RADS, ihre Quelle ist nicht geprüft.
- Nicht geprüft: Zuordnungen zu oBDS, MII KDS und mCODE; ob das Gesetz vom 30.11.2026 (BGBl. 2026 I Nr. 361) § 630f BGB berührt; die europäische Stellungnahme, auf die sich `coronaryArteryCalcification` stützt; ob DRG, DGP und DGT ihre Lung-RADS-Fassung an v2026 anpassen.
- BfS-Berichtsnummer (34/21 oder 35/21) klären, sobald DORIS wieder erreichbar ist (am 2026-12-04 weiter in Wartung).
- Audit-Eintrag für diese Extraktion und ihre Gegenprüfung fehlt noch (AGENTS.md Regel 3); dieser Schritt durfte nur die eigenen Dateien schreiben.

## 7 Änderungen der Gegenprüfung

Zweiter, unabhängiger KI-Lauf am 2026-12-04. Die Gegenprüfung hat alle Quellen selbst von den Seiten der Herausgeber abgerufen. Alle 21 zitierten Quelldateien (bei ACR das PDF) waren byteidentisch mit dem Abruf vom 2026-12-03; deshalb bleibt das Abrufdatum 2026-12-03 stehen. Neu gelesen und mit Abrufdatum 2026-12-04 verwendet: Supplement des DRG/DGP/DGT-Positionspapiers. `06-frueherkennung.json` enthält dieselben 60 Kandidaten in derselben Reihenfolge.

**Geprüft und bestätigt**

- Fassung und Datum jeder Quelle (Abschnitt 2), dazu die Beschlussliste der KFE-RL beim G-BA, der Text des Beschlusses vom 15.10.2026, das Servicedokument zum Beschluss vom 16.10.2025, BGBl. 2026 I Nr. 318 und der Beschluss BA 854.
- Alle 142 wörtlichen Zitate: maschinell im neu abgerufenen Text gefunden; Paragraf, Absatz, Satz, Nummer bzw. Kapitel und Seite jeder Fundstelle einzeln nachgesehen. Kein Zitat ist länger als 300 Zeichen.
- Alle sinngemäßen Angaben aus KVBB, KVBW, KBV, BÄK und ACR am Dokument nachgelesen.
- ACR Lung-RADS v2026 gibt es: PDF „Lung-RADS-2026-Assessment-Categories“ (3 Seiten, Release Date November 2026), auf der ACR-Seite als aktuelle Fassung geführt. Die Änderungen gegenüber v2022 in Kurzfassung und Hinweisen sind am PDF v2022 abgeglichen.
- Bezug zum Katalog: Alle 53 Entwürfe liegen auf dem Branch; jeder genannte Katalogname steht in `catalog/data-dictionary.csv`. Für die Kandidaten „neu“ und „ergaenzt“ wurden Katalog und Entwürfe nach Namen und Inhalt durchsucht.
- Der Datentyp der 53 „vorhanden“-Kandidaten entspricht dem jeweiligen Entwurf.

**Zusammengeführt (3)**

| Aufgelöst | Jetzt in | Grund |
|---|---|---|
| `reportingPhysicianSelfDeclaration` | `eligibilityReport` (Nr. 1) | Der Entwurf führt die Selbsterklärung schon als Anlage des Berichts; EBM 01875 bündelt Bericht und Selbsterklärung. Fundstellen übernommen. |
| `consensusConferenceOnDiscordantReadings` | `screeningResultCategory` (Nr. 21) | Der Entwurf führt die Konsensuskonferenz bei Dissens schon als optionalen Zusatz. Fundstellen übernommen. |
| `ctdiVolExceedanceReason` | `ctdiVol` (Nr. 16) | Der Entwurf führt Konformität und Überschreitungsgrund schon als Attribut. Fundstellen übernommen; der Grad von § 85 Abs. 1a StrlSchG ist eingeschränkt (gilt für diagnostische Referenzwerte). |

**Entfernt (2)**

| Kandidat | Grund |
|---|---|
| `screeningQuarterlyReport` | Kein Datenelement in der Körnung des Katalogs: drei Zählwerte je Einrichtung und Quartal, zählbar aus `ldctExamination` und `screeningResultCategory`. Die Fundstellen (KFE-RL § 44 S. 2, LuKrFrühErkV § 7 Abs. 2, EBM, QS-Vereinbarung § 13g) stehen jetzt bei `screeningResultCategory`. |
| `readerAnnualScreeningVolume` | Kein Datenelement in der Körnung des Katalogs: Strukturdatum je Ärztin oder Arzt und Jahr, zählbar aus `screeningReadingEvent`. Die Fundstelle QS-Vereinbarung § 18 Abs. 2 Nr. 7 steht jetzt bei `screeningReadingEvent`; LuKrFrühErkV § 6 Abs. 1 S. 2 stand dort schon. |

**Bezug zum Katalog geändert (2)**

| Kandidat | Vorher | Jetzt | Grund |
|---|---|---|---|
| `ldctImageQualityAssessment` | neu | ergaenzt lungRadsCategory (Entwurf) | Der Entwurf bildet „nicht beurteilbar“ über Kategorie 0 mit Grund ab; neu sind nur „eingeschränkt“ und die Wiederholung. |
| `incidentalFindingsHandlingAgreement` | neu | ergaenzt patientGoalsAndPreferences (Katalog) | Das Dossier bildet die Präferenz dort ab; Entscheidung E14 offen. |

**Fundstellen korrigiert**

- `packYearsCalculated`: LuKrFrühErkV § 1 Abs. 2 S. 1–2 statt S. 1–3 (das Zitat endet mit Satz 2).
- `coronaryArteryCalcification`, `emphysemaSeverity`: BfS Kap. 3.7.1 steht auf S. 75; S. 57 gehört zu Kap. 3.1.
- `ldctAcquisitionParameters`: StrlSchV § 114 Abs. 1 S. 1 Nr. 2.
- `resultCommunicationToPatient`: Anlage I, Abschnitt „Mögliche Ergebnisse“.
- `pulmonaryNoduleFinding`: Lung-RADS v2026 Tabelle S. 1 und Notes 10–11 S. 2.
- `lungRadsCategory`: Angabe zur ACR-Veröffentlichung präzisiert (Datum aus dem PDF, Archiv auf der ACR-Seite).
- `screeningInvitation`, `eligibilityProfileReviewDueDate`: sinngemäße KBV-Angabe genauer (Rückkehr nach unauffälligem Befund an Allgemeinmedizin oder Innere Medizin; erneute Prüfung vor der nächsten Runde).
- Grad: KFE-RL § 38 Abs. 3 (`symptomAndLungCancerCareStatus`) ist Abgrenzung des Anspruchs, keine Muss-Vorschrift; KFE-RL § 1 Abs. 2 Buchst. c (`birthDate`) ist Zweck- und Altersbestimmung.
- Fassung: KVBB-Vorlage mit PDF-Metadatum 12.05.2026; BGB mit Standangabe vom 2026-12-04.
- Neue Fundstelle (sinngemäß): DRG/DGP/DGT-Supplement, Tabelle S1, Anmerkung 15, bei `coronaryArteryCalcification` und `emphysemaSeverity`.

**Hinweise ergänzt oder korrigiert**

- `justifyingIndication`: Inhalt des StrlSchG-Änderungsgesetzes (nur § 88 Abs. 3 S. 2); Zitat aus § 119 StrlSchV im Entwurf unter falscher URL.
- `priorScreeningImagesAvailability`, `recommendedControlInterval`, `pulmonaryNoduleFinding`: Die im Entwurf zitierten v2022-Noten 9, 2 und 1 stehen in v2026 wortgleich als Note 4, 5 und 1.
- `pulmonaryNoduleFinding`: Juxtapleurale Rundherde, Atemwegsknoten und atypische Zysten gab es schon in v2022; die Lücke im Entwurf ist keine Folge von v2026.
- `recommendedManagement`, `lungRadsCategory`, `noduleSizeMeasurement`: weitere Änderungen in v2026 belegt; die deutsche Fassung beruht laut Supplement auf Lung-RADS 2022.
- `noduleVolumeDoublingTime`: Wachstumsschwelle v2022 (> 1,5 mm) ergänzt.
- `noduleMalignancyProbability`: Das McWilliams-Modell bei 4B nannte schon v2022; neu ist das nicht.
- `structuredScreeningReport`: Die BÄK-Vorgaben kündigen keine Vorlagen an; sie verlangen, dass die Fortbildung der zuweisenden Ärzt:innen eine Vorlage für deren Bericht bereitstellt (S. 5).
- `emphysemaSeverity`: Die BfS-Bewertung nennt das Emphysem als Größe von Risikomodellen (S. 65), nicht als Nebenbefund; die Erstfassung sagte, sie nenne es nicht.
- `ldctExamination`, `screeningReadingEvent`, `screeningResultCategory`: Zählgrundlage für Quartalsbericht und Mindestzahlen.
- `screeningExaminationType`: „Kurzintervall (Lung-RADS 0)“ steht in der Definition des Entwurfs, ist laut Entwurf aber bewusst kein Wert.
- `birthDate`: Datensparsamkeit (birthYear) und Hinweis zum Dossier; „sensibel“ bleibt nach der Definition in Abschnitt 3 „nein“.
- `lungCancerDetectionMode`: oBDS v3.1.0 hat kein Feld für den Entdeckungsweg; Gründe der Verwerfung 10/2026 ergänzt.
- `screeningImageDataTransfer`: Überschneidungen benannt; Datentyp „Reference“ (Wert der Schema-Liste).
- `eligibilityReport`: Zuweiserkreis nach BA 854 jetzt gelesen statt nur aus der KBV-Darstellung übernommen; KVBW-Satz des Entwurfs steht nicht in der PDF.

**Kopf, Kurzfassung, Quellen, Abgleich, Offene Punkte**

- Zahlen neu: 60 statt 65 Kandidaten; „ergaenzt“ 4 statt 5, „neu“ 3 statt 7; A 27 statt 30, B 23 statt 25; register-uebergreifend 2 statt 4, frueherkennung 54 statt 57.
- Rechtsstand ergänzt: Beschluss vom 16.10.2025, Inhalt von BGBl. 2026 I Nr. 318, BA 854, Standangabe BGB. Die Aussage „Was das Änderungsgesetz ändert, habe ich nicht gelesen“ und der Punkt „BA-Beschluss 854 nicht geprüft“ sind erledigt.
- Seitenzahl des EBM-Beschlusses: 14 statt 9 Seiten (9 Seiten Beschluss, 5 Seiten Gründe).
- Zitate der Entwürfe neu ausgezählt: 113 geprüft, 106 gefunden. Die Erstfassung (96 geprüft, 93 gefunden) erklärte den KVBW-Fehlfund mit dem Layout; der Satz steht aber nicht in der PDF.
- Positionspapier: Supplement gelesen, Basis Lung-RADS 2022 bestätigt; bibliographische Angabe über PubMed bestätigt.
