# Methodenteil für Dokumentation und Publikation — Vorschlag (2026-11-28)

> **Momentaufnahme (datiert, unveränderlich).** Auftrag der Maintainer:in (2026-11-28) zu diesem Paket der Nutzbarkeitsprüfung vom 2026-11-27: „einfachen Vorschlag erarbeiten (ggf. nach Publikationen zum Thema suchen)“.
>
> **Stand:** Branch `feat/source-check-2026-11-25`, Commit `fda8c99`, dazu der nicht eingecheckte Arbeitsstand vom 2026-11-28. Angaben `Datei:Zeile` gelten für `fda8c99`.
>
> **KI-Unterstützung:** Claude Code (Fable 5.2) mit KI-Sub-Agenten: je Paket ein Agent für Recherche und Entwurf, ein zweiter für die Gegenprüfung aller Angaben. Keine Person hat die Inhalte bisher geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Status:** Vorschlag. Nichts davon ist umgesetzt, soweit nicht ausdrücklich vermerkt. Umsetzung nur mit Freigabe der Maintainer:in, inhaltliche Änderungen datenelementweise (AGENTS.md Regel 1). Rechtliche Einordnungen sind keine Rechtsberatung.

## Kurzfassung

**Lage.** Die Bausteine für einen Methodenteil stehen im Repo, aber verteilt (Audit-Log §13–§16, `AI_USAGE.md`, `docs/reviews/`). `docs/methodology.md` §2 nennt nur vier Schritte und erwähnt KI nicht. Zehn Aussagen in README, Methodik, Release-Notes und `CITATION.cff` gehen über den Bestand hinaus.

**Vorschlag in sechs Schritten.** Aufwand: S = etwa ½ Tag, M = etwa 1 Tag; zusammen etwa 4 Personentage (Schätzung, ohne klinisches Review). Kein Schritt ändert die 112 YAML-Dateien.

| Nr. | Was | Datei | Aufwand | Zustimmung je Datenelement |
| --- | --- | --- | --- | --- |
| 1 | Zehn überzogene Aussagen mit je einer Zeile korrigieren (Abschnitt 7) | `docs/methodology.md`, `README.md`, `docs/releases/v0.2.0-rc.1.md`; `CITATION.cff` zum Release | S | nein; eine gesammelte Freigabe |
| 2 | §2 der Methodik durch acht Unterabschnitte ersetzen; die Textentwürfe liegen vor (Abschnitt 5) | `docs/methodology.md` | M | nein; Freigabe der Doku-Änderung |
| 3 | Projektteam beantwortet 15 Fragen (direkt unter dieser Kurzfassung); Platzhalter in den Entwürfen füllen | `docs/methodology.md` | S plus Rücklauf | nein |
| 4 | GAMER-Tabelle (9 Punkte zum KI-Einsatz) ablegen; EU-Leitlinien und DFG-Stellungnahme als Referenzen aufnehmen | `AI_USAGE.md` §8 oder Anhang der Methodik | S | nein; neue Referenzen nach Regel 2, Curator-Lauf |
| 5 | Eine Person liest eine dokumentierte Zufallsstichprobe gegen die Quelle, z. B. 60 der 597 Änderungen und 12 der 61 neuen Elemente | Auswahlliste und Ergebnis in `docs/audit-log.md` | M (knapp) | nein; Entscheidung E2 |
| 6 | Arbeitsdaten der Zweitprüfung ablegen, falls noch vorhanden; sonst als Limitation benennen | Ablageort offen | S | nein; Entscheidung E5 |

**Erster Schritt diese Woche:** die 15 Fragen an das Projektteam geben, weil der Rücklauf Zeit braucht, und Schritt 1 gesammelt freigeben.

**Bereits umgesetzt (2026-11-28), im Arbeitsstand geprüft, nicht eingecheckt:** Korrektur Nr. 3 (REDCap) ist in `README.md` und `docs/methodology.md` ersetzt, mit anderem Wortlaut als vorgeschlagen; nur gegenlesen. Die neue generierte Datei `catalog/statistics.md` zählt Quellenangaben je Quelle (339) und Herkunft der Elemente (51/50/11); die Werte stimmen mit den Tabellen in 5.2 und 5.4 überein. Die übrigen neun Korrekturen sind offen.

**Nicht bekannt oder nicht bestätigt:**

- Was eine Person geprüft hat: vor v0.1.0-rc.1 (2026-05) und bei den Läufen vom 2026-10-13 bis -15. Das Audit-Log nennt dafür keine Freigabe und keinen Umfang (Fragen 10, 11).
- Expert:innen-Erhebung: Zahl und Rollen der Beteiligten, Auswahl, Zeitraum, Ablauf, Entscheidungsregel (Fragen 1–8). Ein formales Konsensverfahren ist im Repo nicht belegt.
- Ob die „zwei unabhängigen Prüfer“ der Versionseinstufung KI-Agenten oder Personen waren, und ob die Arbeitsdaten der Zweitprüfung noch vorliegen (Fragen 12, 13).
- Extern nicht bestätigt: COPE-Position zu KI (HTTP 403), Herkunft der Statuswerte im Schema und fehlende ISO-13972-Klauseln (Normtext nicht verfügbar), Status der Tabak-Leitlinie im AWMF-Register, Leitlinien der Kommission zu Art. 50.
- Bei den Zeitschriftenartikeln wurde nur der Abstract gelesen, nicht der Volltext.

**Entscheidungen der Maintainer:in** (voller Wortlaut in Abschnitt 10):

| Nr. | Frage | Optionen | Empfehlung |
| --- | --- | --- | --- |
| E1 | Wie heißt die Expert:innen-Erhebung im Paper? | (a) Befragung mit Vorlage ohne formales Konsensverfahren, als Limitation; (b) Konsensverfahren vorher nachholen | (a) |
| E2 | Prüfung der KI-Änderungen durch Menschen nachholen? | (a) nein, Limitation; (b) dokumentierte Zufallsstichprobe; (c) vollständiges klinisches Review vor Einreichung | (b), etwa 1 Tag |
| E3 | Wo steht die Methodenbeschreibung? | (a) §2 in `docs/methodology.md` neu fassen; (b) eigene Datei | (a) |
| E4 | Welche Berichtshilfen als Referenz? | (a) GAMER und ICMJE Abschnitt V; (b) zusätzlich EU-Leitlinien und DFG-Stellungnahme; (c) keine | (b) |
| E5 | Arbeitsdaten der Zweitprüfung? | (a) ablegen; (b) als Limitation benennen | (a), falls vorhanden; sonst (b) |
| E6 | Begriff „Skeptiker“ in den 112 YAML? | (a) jetzt per Skript ersetzen; (b) in Methodik und Glossar erklären, YAML später; (c) belassen | (b) |
| E7 | ESMO, ASCO, NCCN? | (a) aus der Methodik streichen; (b) als Quellen auswerten (Zustimmung je Element) | (a) |
| E8 | Datenschutz-Aussage in `AI_USAGE.md` §6 und §7? | (a) auf „keine Patientendaten“ eingrenzen, Kontaktdaten benennen; (b) belassen | (a), nach Antwort auf Frage 14 |

## Fragen an das Projektteam (zum Ausfüllen)

Bitte ohne Namen beantworten; Rollen und Zahlen genügen. Die Nummern stehen als Platzhalter in den Textentwürfen (Abschnitt 5).

| Nr. | Frage | Antwort |
| --- | --- | --- |
| 1 | Nachsorge-Arbeitsgruppe: Wie viele Personen haben mitgewirkt? Welche Rollen oder Fachrichtungen? | |
| 2 | Allgemeinmedizin: Wie viele Personen? Welche Rollen? Welcher Bezug zu LoTeCaS-GP? | |
| 3 | Wie wurden die Beteiligten ausgewählt und angesprochen? | |
| 4 | Zeitraum je Mappe (von, bis). Gab es Treffen oder Workshops (Datum, Format, Zahl der Teilnehmenden)? | |
| 5 | Wie entstand eine Mappe: eine Person stellvertretend, gemeinsam in einer Sitzung oder im Umlauf? Gab es ein Abstimmungs- oder Konsensverfahren? Wurden abweichende Meinungen festgehalten? | |
| 6 | Wer hat beim Abgleich entschieden (entspricht Bestand, zusammengeführt, neu)? Wer entscheidet, wenn ein Wunsch der Arbeitsgruppe von einer Leitlinie abweicht? | |
| 7 | Hat die Nachsorge-Arbeitsgruppe die 51 Bestandselemente einzeln durchgesehen oder nur ergänzt? Wer hat die Mappe vorbefüllt? | |
| 8 | Haben die Beteiligten das Ergebnis (61 neue Elemente, Zuordnung ihrer Zeilen) gesehen und bestätigt? Wann? | |
| 9 | War ein Ethikvotum oder eine Einwilligung der Beteiligten nötig? Dürfen Gruppen in der Danksagung genannt werden? | |
| 10 | Erstbefüllung 2026-05: Was hat eine Person vor der Veröffentlichung von v0.1.0-rc.1 geprüft (alle Elemente, Stichprobe n von 51, nur Form)? Mit welchem fachlichen Hintergrund? | |
| 11 | Läufe vom 2026-10-13 bis -15: Was hat eine Person geprüft, bevor die Änderungen in den Pull Request gingen (Diff gesichtet, Stichprobe n von N, nichts)? | |
| 12 | Wer hat die Regeln der Prüfläufe festgelegt, zum Beispiel „verwerfen, sobald ein Prüfagent widerlegt“? Waren die „zwei unabhängigen Prüfer“ der Versionseinstufung (Audit-Log §14.7) KI-Agenten oder Personen? Liefen alle Sub-Agenten der Zweitprüfung mit demselben Modell? | |
| 13 | Liegen die Arbeitsdaten der Zweitprüfung noch vor (Vorschläge, Urteile, verworfene Vorschläge, Anweisungen an die Agenten, Textfassungen der Quellen)? Wo? | |
| 14 | Enthielten die Mappen, die die KI-Sitzung gelesen hat, Namen oder Kontaktdaten? Über welchen Vertrag wird das KI-Werkzeug genutzt? | |
| 15 | Gab es vorab Aufnahme- oder Ausschlusskriterien und eine Regel zur Granularität? Wenn nein: Trifft die Beschreibung in Entwurf 5.2, letzter Absatz, zu? Gilt die Rangfolge „national vor international, Leitlinie vor Sekundärliteratur“ als Regel? | |

---

Ab hier folgen die Einzelheiten: Fundstellen, Literatur, Textentwürfe, Korrekturen, Aufwand, Aktualität der Standards, Entscheidungen im Wortlaut, Quellen und die Änderungen der Gegenprüfung.

## 1 Kernaussagen und Zählweise

- Die Bausteine für einen Methodenteil sind im Repo vorhanden, aber verteilt: Audit-Log §13–§16, `AI_USAGE.md`, Prüfberichte unter `docs/reviews/`. `docs/methodology.md` §2 nennt davon nur vier Schritte und erwähnt KI nicht (0 Treffer für „KI“, „Claude“, „Sprachmodell“; im Arbeitsstand vom 2026-11-28 unverändert).
- Vorschlag: §2 von `docs/methodology.md` durch eine Beschreibung in **acht Schritten** ersetzen. Für alle acht liegt ein Textentwurf vor (Abschnitt 5). Ganz aus dem Repo schreibbar sind 2.1, 2.5 und 2.7. Bei 2.2, 2.3, 2.6 und 2.8 fehlen einzelne Angaben des Projektteams, bei 2.4 (Expert:innen-Erhebung) die Kernangaben. Dafür gibt es die Liste mit 15 Fragen direkt nach der Kurzfassung.
- Zehn überzogene Aussagen lassen sich mit je einer Zeile korrigieren (Abschnitt 7).
- Als Berichtsschema reichen zwei Hilfen: **GAMER** (9 Punkte, KI-Einsatz) und **ACCORD** (als Merkliste für die Angaben zur Expert:innen-Erhebung). Ein formales Konsensverfahren ist im Repo nicht belegt. Es sollte deshalb nicht behauptet, sondern als Limitation benannt werden.
- Aufwand: etwa 4 Personentage (Summe der Schritte A–F in Abschnitt 8; Schätzung), ohne klinisches Review.

**Bezug.** Nutzbarkeitsprüfung vom 2026-11-27, Paket 3 (10 Befunde).

**Zählweise.** Am 2026-11-28 haben andere Pakete den Arbeitsstand geändert (unter anderem `README.md`, `docs/methodology.md`, alle 112 YAML-Dateien, `catalog/`, Schema; nicht eingecheckt). Alle Zahlen und Zeilenangaben hier sind deshalb gegen den Commit `fda8c99` ausgezählt (`git show`, `git archive`), nicht gegen den Arbeitsstand. Wo eine Korrektur dort schon umgesetzt ist, steht es dabei.

**Literatur.** Die Literaturangaben wurden am 2026-11-28 über Crossref, PubMed oder die Seite des Herausgebers geöffnet, in der Gegenprüfung ein zweites Mal.

**Nach einer Freigabe.** Jede Umsetzung braucht die Zustimmung der Maintainer:in (AGENTS.md Regel 1), danach einen Audit-Eintrag (Regel 3), die Prüfung der Doku-Konsistenz (Regel 4) und die Glossar-Prüfung (Regel 5).

## 2 Was ist schon wo dokumentiert?

| Thema | Fundstelle im Repo | Lücke für ein Paper |
| --- | --- | --- |
| Vorgehen in vier Stufen | `docs/methodology.md:14–23` | Expert:innen-Erhebung und KI-Prüfung fehlen als Schritte |
| KI-Werkzeuge, Modelle, Zeiträume | `AI_USAGE.md:73–82` (§3) | steht nicht im Methodendokument |
| Aufgaben der KI je Artefakt | `AI_USAGE.md:43–55` (§2) | „Stichprobenartige“ Prüfung ohne Umfang (`AI_USAGE.md:45`) |
| Menschliche Aufsicht | `AI_USAGE.md:106–129` (§4); `AGENTS.md` Regeln 1–6 | §4 sagt „mindestens eine Person hat inhaltlich geprüft“ (`AI_USAGE.md:106–107`), §2 sagt „stichprobenartig“. Für die Läufe vom Oktober nennt das Audit-Log keine Freigabe (Z. 395–603: nur „Maintainer-Auftrag“ als Auslöser und „Erstfreigabe“ in der Versionsregel) |
| Erstbefüllung 2026-05 | `docs/audit-log.md` §1–§8 | Umfang der menschlichen Prüfung vor v0.1.0-rc.1 nicht genannt |
| Expert:innen-Erhebung | `docs/audit-log.md:429–436` (§13.4); `:701–726` (§16.7); `docs/reviews/2026-10-13-erhebungen.md`; `templates/README.md` | Zahl und Rollen der Beteiligten, Zeitraum, Ablauf, Entscheidungsregel fehlen |
| Zweitprüfung mit KI-Agenten | `docs/reviews/2026-10-14-zweitpruefung.md:23–30` (Ablauf), `:32–47` (Zahlen) | Arbeitsdaten und Anweisungen der Agenten nicht im Repo (`docs/audit-log.md:569`) |
| Terminologie-, Mapping-, Zitatprüfung | `docs/audit-log.md` §13.3, §14.3, §14.5, §14.8, §16.4 | gut belegt; fehlt in §2 der Methodik |
| Versionsregeln | `docs/howto-add-element.md:204–225` (§C); `docs/audit-log.md:575–588` (§14.7) | gut belegt; fehlt in §2 der Methodik |
| Limitationen | `docs/audit-log.md:604–614` (§15); Zweitprüfung §6 („Grenzen“) | nicht in der Methodik; kein Punkt zu fehlendem Konsensverfahren |
| Herkunft je Element | `provenance.origin`, `.history`, `.verification` in allen 112 YAML | `provenance.reviewers` leer in 112 von 112 |

## 3 Literatur und Berichtshilfen

Alle zwölf Einträge wurden am 2026-11-28 geöffnet (Metadaten über Crossref und PubMed; bei 1, 3 und 4 das Dokument des Herausgebers). Bei den Zeitschriftenartikeln wurde der Abstract gelesen, nicht der Volltext. Die Gegenprüfung hat am selben Tag alle Angaben erneut abgeglichen: DOI, PMID, Band, Heft und Seiten stimmen bei allen Artikeln in 3.1 bis 3.4.

### 3.1 KI-Einsatz berichten

| Nr. | Quelle | Anwendung auf dieses Projekt |
| --- | --- | --- |
| 1 | ICMJE. *Recommendations for the Conduct, Reporting, Editing, and Publication of Scholarly Work in Medical Journals.* Fassung Januar 2026, neuer Abschnitt V „Use of Artificial Intelligence in Publishing“. https://www.icmje.org/recommendations/ | Abschnitt V (Einleitung): offenlegen, welches Werkzeug zu welchem Zweck genutzt wurde. Abschnitt V.A: im Anschreiben und im Manuskript an passender Stelle beschreiben, wie die KI genutzt wurde. Abschnitt II.A: Schreibhilfe gehört in die Danksagung; Datenerhebung, Analyse und Abbildungen gehören in den Methodenteil. KI ist kein:e Autor:in. Autor:innen prüfen KI-Inhalte und haften dafür. |
| 2 | Luo X, Tham YC, Giuffrè M, et al. Reporting guideline for the use of Generative Artificial intelligence tools in MEdical Research: the GAMER Statement. *BMJ Evid Based Med.* 2025;30(6):390–400. doi:10.1136/bmjebm-2025-113825. PMID 40360239 | Checkliste mit 9 Punkten. Passt am besten, weil sie den KI-Einsatz in allen Forschungsphasen abdeckt. Vorschlag: als Tabelle ausfüllen (Abschnitt 4). |
| 3 | European Commission, DG Research and Innovation. *Living guidelines on the responsible use of generative AI in research.* ERA Forum Stakeholders’ document. Vierte Fassung, Oktober 2026. https://research-and-innovation.ec.europa.eu/document/download/2b6cf7e5-36ac-41cb-aab5-0d32050143dc_en | Nennt ausdrücklich KI-Agenten (gedruckte S. 5): Kontrollpunkte festlegen, menschliche Aufsicht in allen Phasen, Prüfstrategie beschreiben, über das Aufbewahren von Prompts, Protokollen und Modellversionen entscheiden. Deckt sich mit dem Befund „Arbeitsdaten nicht archiviert“. S. 6: personenbezogene Daten Dritter nicht ohne Rechtsgrundlage in externe KI-Systeme geben (relevant für Frage 14). Die Leitlinien sind nicht bindend. |
| 4 | Deutsche Forschungsgemeinschaft. *Stellungnahme des Präsidiums zum Einfluss generativer Modelle für die Text- und Bilderstellung auf die Wissenschaften und das Förderhandeln der DFG.* September 2023 (Hinweis im Dokument: Positionierung im Dezember 2025 überarbeitet). https://www.dfg.de/resource/blob/289674/ff57cf46c5ca109cb18533b21fba49bd/230921-stellungnahme-praesidium-ki-ai-data.pdf | Für ein deutsches Hochschulprojekt die naheliegende nationale Referenz: Forschende sollten offenlegen, ob, welche Modelle, zu welchem Zweck und in welchem Umfang sie eingesetzt haben. Verantwortung bleibt bei den Forschenden. Laut https://www.dfg.de/KI gilt die Stellungnahme seit Dezember 2025 nur für den Teil „KI in der Begutachtung“ nicht mehr (Seite über eine Zusammenfassung gelesen; Wortlaut vor dem Zitieren prüfen). |
| 5 | Gebru T, Morgenstern J, Vecchione B, et al. Datasheets for datasets. *Commun ACM.* 2021;64(12):86–92. doi:10.1145/3458723 | Fragenkatalog zur Dokumentation eines Datensatzes (u. a. Motivation, Zusammensetzung, Erhebungsprozess, empfohlene Nutzung). Der Katalog ist ein Datensatz (`CITATION.cff:15`, `type: dataset`). Nützlich als Gliederungshilfe für „Wie ist der Datensatz entstanden?“. Keine medizinische Leitlinie. |

### 3.2 Expert:innen-Erhebung und Konsens berichten

| Nr. | Quelle | Anwendung auf dieses Projekt |
| --- | --- | --- |
| 6 | Gattrell WT, Logullo P, van Zuuren EJ, et al. ACCORD (ACcurate COnsensus Reporting Document): A reporting guideline for consensus methods in biomedicine developed via a modified Delphi. *PLoS Med.* 2024;21(1):e1004326. doi:10.1371/journal.pmed.1004326. PMID 38261576 | 35 Punkte, davon 21 zur Methode. Gilt für alle Konsensmethoden, auch für einfache Konsenstreffen. Hier als Merkliste nutzen: Auswahl und Zahl der Beteiligten, Rollen, Ablauf, Entscheidungsregel. Nicht als „ACCORD-konform“ bezeichnen, solange kein Konsensverfahren stattfand. |
| 7 | Jünger S, Payne SA, Brine J, et al. Guidance on Conducting and REporting DElphi Studies (CREDES) in palliative care: Recommendations based on a methodological systematic review. *Palliat Med.* 2017;31(8):684–706. doi:10.1177/0269216317690685. PMID 28190381 | Für ein späteres Delphi-Verfahren, besonders für die 20 Palliativ-Elemente. Für die jetzige Erhebung nicht direkt anwendbar. |
| 8 | Niederberger M, Schifano J, Deckert S, et al. Delphi studies in social and health sciences — Recommendations for an interdisciplinary standardized reporting (DELPHISTAR). Results of a Delphi study. *PLoS One.* 2024;19(8):e0304651. doi:10.1371/journal.pone.0304651. PMID 39186713 | 38 Punkte für das Berichten von Delphi-Studien. Vorlage, falls das klinische Review (Schritt `AuthorDraft` → `CommitteeDraft`) als Delphi geplant wird. |

### 3.3 Methodenpapiere zu Datensätzen und Datenelement-Katalogen

| Nr. | Quelle | Anwendung auf dieses Projekt |
| --- | --- | --- |
| 9 | Sass J, Bartschke A, Lehne M, et al. The German Corona Consensus Dataset (GECCO): a standardized dataset for COVID-19 research in university medicine and beyond. *BMC Med Inform Decis Mak.* 2020;20(1):341. doi:10.1186/s12911-020-01374-w. PMID 33349259 | Nächstes Vorbild aus der deutschen Medizininformatik. Gleiche Schritte: Elemente aus Vorarbeiten und mit Expert:innen sammeln, priorisieren, konsolidieren, auf Terminologien abbilden, in FHIR ausdrücken. Ergebnis als Zählung (81 Elemente, 281 Antwortoptionen). Aufbau des Methodenteils übernehmen. |
| 10 | Osterman TJ, Terry M, Miller RS. Improving Cancer Data Interoperability: The Promise of the Minimal Common Oncology Data Elements (mCODE) Initiative. *JCO Clin Cancer Inform.* 2020;4:993–1001. doi:10.1200/CCI.20.00059. PMID 33136433 | Zeigt, wie ein onkologischer Minimaldatensatz Arbeitsgruppe, öffentliche Kommentierung und Abstimmung (HL7-Ballot) berichtet. Der Katalog bildet 5 Elemente auf mCODE ab. Macht deutlich, was hier noch fehlt: öffentliche Kommentierung und Abstimmung. |
| 11 | Abaza H, Shutsko A, Klopfenstein SAI, et al. Toward a Domain-Overarching Metadata Schema for Making Health Research Studies FAIR (Findable, Accessible, Interoperable, and Reusable): Development of the NFDI4Health Metadata Schema. *JMIR Med Inform.* 2025;13:e63906. doi:10.2196/63906. PMID 40397930 | Vorbild für das Berichten von Schema-Entwicklung: Ausgangsmodelle, Module, Pflicht-, Kann- und bedingte Angaben, Mappings zu anderen Schemata, Versionen und Pflegewerkzeug. Passt zu den Abschnitten „Strukturvorlage“ und „Versionierung“. |
| 12 | Mak KS, van Bommel AC, Stowell C, et al. Defining a standard set of patient-centred outcomes for lung cancer. *Eur Respir J.* 2016;48(3):852–860. doi:10.1183/13993003.02049-2015. PMID 27390281 | Lungenkrebs (NSCLC und SCLC), internationale Arbeitsgruppe, modifiziertes Delphi. Fachlicher Vergleichsmaßstab für PRO- und Verlaufselemente und Beispiel für die Beschreibung einer multidisziplinären Gruppe. |

### 3.4 Ebenfalls geprüft, nur bei Bedarf

| Quelle | Einschätzung |
| --- | --- |
| Ammon D, Kurscheidt M, Buckow K, et al. Arbeitsgruppe Interoperabilität: Kerndatensatz und Informationssysteme für Integration und Austausch von Daten in der Medizininformatik-Initiative. *Bundesgesundheitsbl.* 2024;67(6):656–667. doi:10.1007/s00103-024-03888-4. PMID 38753022 | Zitierbare Quelle für den MII-Kerndatensatz. Als Referenz für `fhir-mii-kds` in der Methodik verwenden. |
| Svensson-Ranallo PA, Adam TJ, Sainfort F. A framework and standardized methodology for developing minimum clinical datasets. *AMIA Jt Summits Transl Sci Proc.* 2011;2011:54–58. PMID 22211180 | Rahmenwerk für Minimaldatensätze. Hilft, wenn Gutachter:innen nach einer zitierten Entwicklungsmethode fragen. Kein DOI in PubMed. |
| Goossen W, Goossen-Baremans A, van der Zel M. Detailed clinical models: a review. *Healthc Inform Res.* 2010;16(4):201–214. doi:10.4258/hir.2010.16.4.201. PMID 21818440 | Hintergrund zu detaillierten klinischen Modellen, dem Gegenstand von ISO 13972. |
| Gallifant J, Afshar M, Ameen S, et al. The TRIPOD-LLM reporting guideline for studies using large language models. *Nat Med.* 2025;31(1):60–69. doi:10.1038/s41591-024-03425-5. PMID 39779929 | Für Studien, die ein Sprachmodell entwickeln oder bewerten. Hier ist das Modell Werkzeug, nicht Studiengegenstand. Nicht empfohlen. |
| Kirkham JJ, Gorst S, Altman DG, et al. Core Outcome Set–STAndards for Reporting: The COS-STAR Statement. *PLoS Med.* 2016;13(10):e1002148. doi:10.1371/journal.pmed.1002148. PMID 27755541 | Nur für Core Outcome Sets. Der Katalog ist kein Core Outcome Set. Nicht empfohlen. |
| Huo B, Collins GS, Cacciamani GE, Guyatt G. Reporting guidelines for studies involving generative artificial intelligence applications: what do I use, and when? *NPJ Digit Med.* 2025;8(1):646. doi:10.1038/s41746-025-02113-z. PMID 41203886 | In der Gegenprüfung ergänzt. Kurzer Überblick über vorhandene und geplante Berichtsleitlinien zu generativer KI. Hilft zu begründen, warum GAMER gewählt wurde. Nur Abstract gelesen. |

**Nicht bestätigt:** Die COPE-Position „Authorship and AI tools“ (https://publicationethics.org/guidance/cope-position/authorship-and-ai-tools) war am 2026-11-28 nicht abrufbar (HTTP 403, auch in der Gegenprüfung). Datum (2023-02-13) und Kernaussage (Offenlegung im Methodenteil) stammen nur aus Suchtreffern. Im Paper erst zitieren, wenn eine Person die Seite geöffnet hat. `AI_USAGE.md:6` nennt „2024“.

## 4 GAMER-Checkliste: Stand im Repo

Die neun Punkte stehen so im Abstract von Quelle 2. Die rechte Spalte zeigt, was fehlt.

| GAMER-Punkt | Stand im Repo | Zu tun |
| --- | --- | --- |
| 1 Allgemeine Erklärung | README-Badge, `AI_USAGE.md` | Satz in Methodik §2 (Entwurf 5.6) |
| 2 Angaben zum Werkzeug | `AI_USAGE.md` §3: Modell, Version, Zeitraum | aus Methodik darauf verweisen, nicht kopieren |
| 3 Prompt-Technik | 4 Skills in `skills/*/SKILL.md`. Die Anweisungen der Prüfläufe vom Oktober liegen nicht im Repo | ablegen oder als Limitation nennen (Frage 13) |
| 4 Rolle des Werkzeugs | `AI_USAGE.md` §2 | Entwurf 5.6 |
| 5 Neu entwickelte KI-Modelle | keine | „entfällt“ |
| 6 KI-gestützte Abschnitte des Manuskripts | — | beim Schreiben des Papers angeben |
| 7 Prüfung der Inhalte | Prüfläufe belegt. Umfang der Prüfung durch Menschen nicht belegt | Fragen 10–12; Entscheidung E2 |
| 8 Datenschutz | `AI_USAGE.md:200` und `:216`: keine personenbezogenen Daten eingegeben. Die Erhebungsvorlage hat aber eine Kontaktspalte (`scripts/_elicitation.py:217`; der Auszug ist „ohne Kontaktspalte“, `docs/audit-log.md:602`), und die Mappe der Nachsorge-Arbeitsgruppe nennt in 5 Zeilen den Namen der kommentierenden Person (`docs/audit-log.md:673`). Die KI-Sitzung hat die Mappen gelesen (`docs/audit-log.md:703`) | Frage 14; Aussage auf „keine Patientendaten“ eingrenzen, falls zutreffend |
| 9 Einfluss auf die Schlussfolgerungen | Audit-Log §15 | Entwurf 5.8 |

## 5 Vorgeschlagene Gliederung und Textentwürfe

Vorschlag: `docs/methodology.md` §2 erhält acht Unterabschnitte. §3 bis §9 bleiben, mit den Korrekturen aus Abschnitt 7. Die Modelltabelle bleibt allein in `AI_USAGE.md` §3.

| Nr. | Abschnitt | Text | Quelle der Angaben |
| --- | --- | --- | --- |
| 2.1 | Gegenstand und Strukturvorlage | Entwurf unten | Methodik §1, §3; Schema |
| 2.2 | Quellenauswahl | Entwurf unten; zwei Sätze vom Team zu bestätigen | YAML, Audit-Log §13–§16, `AI_USAGE.md:214` |
| 2.3 | Erstbefüllung aus Leitlinien (2026-05) | Entwurf unten; eine Angabe vom Team | `AI_USAGE.md` §3, Audit-Log §13.3 |
| 2.4 | Expert:innen-Erhebung (2026-07 bis 2026-10) | Gerüst unten; Kernangaben vom Team | Audit-Log §13.4, §16.7; `scripts/_elicitation.py` |
| 2.5 | Prüfläufe | Entwurf unten | Audit-Log §13.3, §14, §16; Zweitprüfung §1–§2 |
| 2.6 | KI-Einsatz und menschliche Aufsicht | Entwurf unten; zwei Angaben vom Team | `AI_USAGE.md`, `AGENTS.md`, Audit-Log |
| 2.7 | Versionierung und Veröffentlichung | Entwurf unten | howto §C, Audit-Log §14.7, `CITATION.cff` |
| 2.8 | Limitationen | Entwurf unten | Audit-Log §15, Zweitprüfung §6 |

Platzhalter in eckigen Klammern verweisen auf die Fragen an das Projektteam (direkt nach der Kurzfassung).

### 5.1 Entwurf „2.1 Gegenstand und Strukturvorlage“

> Ein Datenelement beschreibt eine einzelne dokumentierte Angabe im Versorgungsverlauf, zum Beispiel einen Befund, einen Messwert oder einen Plan. Der Katalog umfasst im Stand 0.2.0-rc.1 (in Vorbereitung) 112 Elemente in vier Bereichen: Nachsorge (34), Surveillance (20), Palliativversorgung (20) und hausärztliche Versorgung (38). Jedes Element ist eine YAML-Datei und wird gegen ein JSON-Schema geprüft. Die Felder des Schemas sind an ISO 13972:2022 (Angaben je Datenelement, Metadaten) und ISO 13606-2:2019 (Identifikation, Status, Herkunft) angelehnt. Das Schema bildet eine Teilmenge dieser Normen ab. Die Tabelle in §3.1 zeigt je Klausel, ob sie übernommen, angepasst oder nicht abgebildet ist. Tabellen (CSV), Phasenübersicht und FHIR-Logical-Model werden aus den YAML-Dateien erzeugt.

### 5.2 Entwurf „2.2 Quellenauswahl“

> Grundlage sind die deutschen Leitlinien zum Lungenkarzinom und zur Palliativversorgung: die S3-Leitlinie Lungenkarzinom (Langversion 5.1, Juli 2026, AWMF 020-007OL), die S3-Leitlinie Palliativmedizin (Langversion 3.0, Juli 2026, AWMF 128-001OL) und die Onkopedia-Leitlinien NSCLC (Stand April 2025) und SCLC (Stand August 2026). Ergänzend wurden genutzt: der Optimal Care Pathway for People with Lung Cancer (Cancer Council Victoria, 2. Auflage 2021, Update 07/2025), die S3-Leitlinie Rauchen und Tabakabhängigkeit (Version 3.1; Gültigkeit am 2025-12-31 abgelaufen, Aktualisierung angemeldet), die Empfehlungspapiere der AG LONKO (2021), Klein et al. 2026 und für einzelne Elemente sechs weitere Quellen (S3-Leitlinien Psychoonkologie 2.1 und Supportive Therapie 2.1, G-BA Krebsfrüherkennungs-Richtlinie, STIKO-Empfehlungen 2026, Onkopedia „Impfungen“, EORTC QLQ-C30 Scoring Manual). Nationale Quellen haben Vorrang vor internationalen, Leitlinien vor Sekundärliteratur. [Vom Team bestätigen: Diese Rangfolge steht bisher nur in `AI_USAGE.md` §7.] Leitlinien von ESMO, ASCO und NCCN wurden nicht als Quelle ausgewertet. Eine systematische Literaturrecherche fand nicht statt.
>
> Gepinnt werden nur finale Fassungen, keine Konsultationsfassungen. Jede der 339 Quellenangaben nennt Fassung, Fundstelle, Empfehlungsgrad und Evidenzlevel (soweit die Quelle sie ausweist), ein wörtliches Kurzzitat und das Prüfdatum. Die Aktualität aller Fassungen wurde zuletzt am 2026-11-25 geprüft. Neue Quellen werden nur mit Zustimmung der Maintainer:in aufgenommen.
>
> Ein Element wurde aufgenommen, wenn eine der genannten Quellen die Angabe für den jeweiligen Versorgungsabschnitt nennt oder wenn eine Zeile der Expert:innen-Erhebung sie benennt (Abschnitt 2.4). Ein- und Ausschlusskriterien und eine Regel zur Granularität waren vorab nicht schriftlich festgelegt. [Frage 15: bestätigen oder korrigieren.]

Tabelle dazu (aus den YAML-Dateien ausgezählt, Stand `fda8c99`):

| Quelle (`source`) | Quellenangaben | Elemente mit dieser Quelle |
| --- | --- | --- |
| S3-LL Lungenkarzinom 5.1 | 108 | 76 |
| Expert:innen-Erhebung MiHUB | 56 | 50 |
| S3-LL Palliativmedizin 3.0 | 48 | 29 |
| OCP Lung (AU) | 34 | 34 |
| Onkopedia NSCLC | 33 | 33 |
| andere (Klein 2026: 15; Supportive Therapie: 9; Psychoonkologie, KFE-RL, STIKO, Onkopedia Impfungen, EORTC-Manual: je 1) | 29 | 23 |
| Onkopedia SCLC | 25 | 25 |
| AG LONKO / Survivorship | 4 | 4 |
| S3-LL Tabakentwöhnung (Rauchen und Tabakabhängigkeit 3.1) | 2 | 2 |
| **Summe** | **339** | 112 (Mehrfachnennung) |

Im Arbeitsstand vom 2026-11-28 erzeugt `scripts/build-catalog.py` dieselbe Zählung in `catalog/statistics.md` (neu, nicht eingecheckt; dort ist die Sammelquelle „andere“ nach Kurztitel aufgeteilt). Die Werte stimmen überein.

Sechs Elemente haben nur die Expert:innen-Erhebung als Quelle (`acuteIntercurrentIllness`, `administrativeGender`, `birthYear`, `historyTakingPrimaryCare`, `lastPracticeContactDate`, `patientName`).

Stichprobe der Gegenprüfung am 2026-11-28: Die Seiten des Leitlinienprogramms Onkologie führen Lungenkarzinom 5.1 und Palliativmedizin 3.0 als aktuelle Langversionen, Onkopedia zeigt NSCLC „Stand April 2025“ und SCLC „Stand August 2026“ als gültige Fassung. Monat und AWMF-Nummer stehen nicht auf den Übersichtsseiten; sie stammen aus dem Repo. Der Status der Tabak-Leitlinie stammt aus dem Repo (YAML, Audit-Log §16.1); die Seite des AWMF-Registers ließ sich nicht maschinell lesen (nicht bestätigt).

### 5.3 Entwurf „2.3 Erstbefüllung aus Leitlinien (2026-05)“

> Die ersten 51 Elemente (Nachsorge 18, Surveillance 15, Palliativversorgung 18) hat ein Sprachmodell im April und Mai 2026 aus den bereitgestellten Leitlinientexten erzeugt (Modellstände: AI_USAGE.md §3). Die Maintainer:in hat die Aufgaben gestellt und die Ergebnisse übernommen. [Frage 10: Was hat eine Person vor der Veröffentlichung geprüft?] Die 51 Elemente wurden mit v0.1.0-rc.1 und v0.1.0-rc.2 veröffentlicht (getaggte Commits vom 2026-06-30 und 2026-07-01).
>
> Die Terminologieprüfung vom 2026-10-13 fand in den 141 Codes dieser 51 Elemente 38 nicht auffindbare und 2 inaktive Codes. 13 Codes wurden als semantisch falsch eingestuft (vorhandener Code mit anderer Bedeutung). Diese Fehler sind im Stand 0.2.0-rc.1 korrigiert (Abschnitt 2.5). Die Fassungen v0.1.0-rc.1 und -rc.2 sind damit überholt.

Hinweis zur Zahl 13: Das Audit-Log (§13.3) schreibt „Davon 13“, `docs/methodology.md:220` schreibt „≥ 13“. Ob die 13 zu den 94 gefundenen Codes zählen oder sich mit den 38 überschneiden, sagt das Repo nicht eindeutig. Die Einstufung „semantisch falsch“ ist ein Urteil der KI-Sitzung anhand der Anzeigetexte, kein Ergebnis von `$lookup`.

### 5.4 Gerüst „2.4 Expert:innen-Erhebung“

Aus dem Repo schreibbar:

> **Instrument.** Eine Excel-Vorlage, die aus dem Schema erzeugt wird (`templates/datenelement-erhebung.xlsx`; Blätter Anleitung, Datenelemente, Datennutzung, Codes, Codelisten). Je Zeile ein Datenelement. Pflichtspalten sind lokale ID, Bezeichnung, Definition, Versorgungsphase, Datentyp, Häufigkeit, Auslöser, verantwortliche Rolle, Leitlinienquelle und Fundstelle. Optional sind unter anderem Kategorie, Tumorentität, Einheit, Erhebungsfrequenz, Empfehlungsgrad, Evidenzlevel, Anmerkungen und eine Kontaktangabe. Codes und Standard-Mappings durften leer bleiben. Beide zurückgegebenen Mappen wichen von der Vorlage ab (eingefügte Spalte „Kategorie“, fehlende Definitionsspalte, leere Definitionen); der Import ordnet die Spalten deshalb über die Kopfzeile zu.
>
> **Rücklauf.** Zwei Mappen: die Nachsorge-Arbeitsgruppe eines Lungenkrebszentrums (Stand 2026-07-30, 78 Zeilen) und die Allgemeinmedizin (Stand 2026-10-13, 38 Zeilen). Die Mappe der Nachsorge-Arbeitsgruppe enthielt die 51 Bestandselemente und 27 weitere Zeilen. Dazu kam eine kommentierte Word-Fassung der Phasenübersicht v0.1 mit fünf Kommentaren vom 2026-06-12. [Fragen 1–8: Beteiligte, Rollen, Auswahl, Zeitraum, Ablauf.]
>
> **Abgleich (2026-10-13).** Jede Zeile wurde einem Bestandselement zugeordnet, mit einem Element zusammengeführt oder als neues Element angelegt. Ein Sprachmodell hat die Zuordnung vorgeschlagen; ein Skript prüfte auf Dubletten. [Frage 6: Wer hat entschieden?] Abgelehnte Zeilen sind nicht dokumentiert. „Bestand bestätigt“ bedeutet: Die Zeile entspricht einem vorhandenen Element. Es bedeutet nicht, dass die Arbeitsgruppe jedes Element fachlich freigegeben hat. Die fünf Kommentare der Arbeitsgruppe (vier zu Bestandselementen, einer zur Palliativphase) wurden beim Abgleich nicht gezielt ausgewertet. Die Auswertung am 2026-11-25 ergab: einer war inhaltlich berücksichtigt, einer schon als offener Punkt geführt, drei waren nicht oder nur teilweise berücksichtigt. Diese drei sind seither offene Punkte an vier Elementen. Wünsche, die von den Leitlinien abweichen, wurden nicht übernommen, sondern als offene Punkte am Element geführt.
>
> **Verfahren.** Ein formales Konsensverfahren (zum Beispiel Delphi oder nominale Gruppentechnik) fand nicht statt. [Frage 5: bestätigen.] Der Wortlaut aller 116 Zeilen steht im Repo (`docs/reviews/2026-10-13-erhebungen.md`).

Ergebnistabellen (aus `docs/audit-log.md` §13.4, `provenance.origin` und den Quellenangaben der YAML):

| Mappe | Zeilen | entspricht Bestand | zusammengeführt | neu angelegt |
| --- | --- | --- | --- | --- |
| Nachsorge-Arbeitsgruppe | 78 | 51 | 5 | 22 Zeilen → 22 Elemente |
| Allgemeinmedizin | 38 | — | 5 Zeilen flossen nur in Elemente ein, die aus der Nachsorge-Mappe angelegt wurden; eine weitere Zeile (DE-035) floss in ein solches Element und in ein eigenes | 33 Zeilen → 28 Elemente |

| Herkunft (`provenance.origin.type`) | Elemente | Nachsorge | Surveillance | Palliativ | Hausärztlich |
| --- | --- | --- | --- | --- | --- |
| Erstbefüllung aus Leitlinien (2026-05) | 51 | 18 | 15 | 18 | — |
| Expert:innen-Erhebung | 50 | 9 | 1 | 2 | 38 |
| Leitlinien-Abgleich (2026-10) | 11 | 7 | 4 | — | — |
| **Summe** | **112** | 34 | 20 | 20 | 38 |

Im Arbeitsstand vom 2026-11-28 nennt `catalog/statistics.md` dieselben Summen je Herkunft (51, 50, 11), ohne die Aufteilung nach Phase.

Eine fertige Tabelle „Zeile → Element“ gibt es nicht. Sie lässt sich aus `provenance.origin.description` erzeugen (dort stehen die Zeilen-IDs je Element). Die 38 hausärztlichen Elemente bestehen aus 28 Elementen der Allgemeinmedizin-Mappe und 10 der Nachsorge-Mappe (6 davon mit einer zusätzlichen Zeile der Allgemeinmedizin). `README.md:255` und `docs/audit-log.md:434` nennen dagegen „38 Elemente“ aus der Allgemeinmedizin-Mappe (Korrektur in Abschnitt 7).

### 5.5 Entwurf „2.5 Prüfläufe“

> Der Bestand wurde in sieben Läufen geprüft. Drei Verfahren arbeiten ohne KI: die Schema-Validierung, die Abfrage jedes Codes am Terminologieserver der Medizininformatik-Initiative (`$lookup`) und der Vergleich jedes Kurzzitats mit dem Quelltext. Die inhaltliche Prüfung gegen die Primärquellen und die Prüfung der Standard-Mappings haben KI-Agenten ausgeführt. Auch die Auswahl der Ersatzcodes und der Kurzzitate stammt von der KI.
>
> **Zweitprüfung (2026-10-14).** Für alle 112 Elemente verglich ein KI-Agent („Verifizierer“, 22 Gruppen mit je 4 bis 6 Elementen) jede Quellenangabe, jeden Code und die Definition mit der Primärquelle und schlug Änderungen mit wörtlichem Beleg vor. Jeden Vorschlag prüften zwei weitere KI-Agenten mit unterschiedlichem Auftrag: einer die Lesart der Quelle, einer Terminologie, Semantik und Modell. Ein Vorschlag wurde nur übernommen, wenn keiner der beiden ihn widerlegte. Von 687 Vorschlägen wurden 88 von mindestens einem Prüfagenten widerlegt und verworfen, 3 weitere beim Zusammenführen. 597 Änderungen wurden angewendet (596 Vorschläge und 1 Folgeänderung). Die Prüfagenten sind KI-Agenten desselben Anbieters (laut AI_USAGE.md §3 lief die Zweitprüfung mit Claude Opus 5.5) und keine unabhängigen Fachleute.

| Datum | Prüflauf | Umfang | Verfahren | Ergebnis | Beleg |
| --- | --- | --- | --- | --- | --- |
| 2026-10-13 | Terminologie | 141 Codes vor, 408 nach der Korrektur | `$lookup` am MII TermServ, ohne KI; Ersatzcodes von der KI-Sitzung über `$expand` gesucht | vorher 94 gefunden, 38 nicht auffindbar, 2 inaktiv, 7 nicht prüfbar; 13 semantisch falsch. 85 Code-Änderungen. Nachher 369 gefunden, 32 lokal, 7 nicht prüfbar | Audit-Log §13.3 |
| 2026-10-14 | Zweitprüfung gegen Primärquellen | 112 Elemente | KI: Verifizierer und zwei Prüfagenten je Vorschlag | 687 Vorschläge, 88 widerlegt, 3 beim Zusammenführen verworfen, 597 Änderungen angewendet | Zweitprüfung §1–§2 |
| 2026-10-15 | Mapping-Audit | 115 Mapping-Einträge | KI-Agent mit Gegenprüfung; Profil-URLs per Skript gegen die Pakete geprüft | 151 Operationen formuliert, 145 angewendet in 57 Elementen; 153 Einträge | Audit-Log §14.3 |
| 2026-10-15 | Terminologie, Nachprüfung | 430 Codes | `$lookup`, ohne KI | 392 gefunden, 31 lokal, 7 nicht prüfbar | Audit-Log §14.5 |
| 2026-10-15 | Zitatprüfung | 328 Quellenangaben | `scripts/verify-quotes.py`, ohne KI; Zitate von der KI ausgewählt | 328 von 328 im Quelltext gefunden | Audit-Log §14.8 |
| 2026-10-15 | Einstufung der Versionen | 51 veröffentlichte Elemente | feste Regel; bei geänderter Definition „zwei unabhängige Prüfer“ (so das Audit-Log; nach dem Kontext KI-Agenten, Frage 12) | 16 brechend, 35 nicht brechend | Audit-Log §14.7 |
| 2026-11-25 | Aktualität der Quellen | alle Quellen, oBDS-Schema 3.1.0, drei neue Quellen | KI-Recherche; Freigabe je Element für die neuen Quellen | 28 Elemente geändert; 11 neue Quellenangaben, 11 von 11 Zitaten gefunden; 434 Codes: 338 gefunden, 31 lokal, 65 nicht prüfbar (KDL 58, ICF 4, MedDRA 3) | Audit-Log §16 |

### 5.6 Entwurf „2.6 KI-Einsatz und menschliche Aufsicht“

> **Werkzeug.** Eingesetzt wurde nur das Sprachmodell Claude (Anthropic), zunächst über die Desktop-Anwendung, seit 2026-06 über Claude Code. Modell, Version und Zeitraum je Arbeitsschritt stehen in AI_USAGE.md §3. Andere KI-Werkzeuge wurden nicht verwendet. Ein eigenes Modell wurde nicht entwickelt.
>
> **Aufgaben der KI.** (1) Erzeugen der ersten 51 Elemente aus Leitlinientexten. (2) Abgleich der Leitlinien mit dem Bestand und Entwurf von 61 neuen Elementen aus den Zeilen der Expert:innen-Erhebung und aus Leitlinienlücken. (3) Prüfung aller Elemente gegen Primärquellen und Standard-Pakete mit mehreren KI-Agenten. (4) Prüfung der Quellen auf Aktualität. (5) Entwurf von Schema, Skripten und Dokumentation.
>
> **Ohne KI zur Laufzeit.** Schema-Validierung, Terminologie-Abfragen, Zitatprüfung und die erzeugten Sichten sind Skripte mit reproduzierbarem Ergebnis. Die Skripte selbst wurden KI-gestützt entwickelt.
>
> **Regeln für KI-Agenten.** Agenten ändern den Datenbestand nicht eigenständig. Inhaltliche Änderungen brauchen die Zustimmung der Maintainer:in je Element. Jede Aktion steht im Audit-Log. Agenten führen Pull Requests nicht selbst zusammen. `git`-Operationen durch Agenten sind nach den Regeln ausgeschlossen; Ausnahmen auf ausdrückliche Anweisung der Maintainer:in sind im Audit-Log vermerkt (§16.8).
>
> **Menschliche Aufsicht, belegter Stand.** Alle Läufe hat die Maintainer:in beauftragt. Für die Änderungen vom 2026-11-25 bis 2026-11-27 ist die Freigabe für die meisten Schritte im Audit-Log vermerkt (§16.2, §16.5, §16.7 bis §16.10). Für die Umstellung der oBDS-Mappings in 18 Elementen (§16.3) und die ergänzten Codes (§16.4) steht kein eigener Vermerk. Für die Läufe vom 2026-10-13 bis 2026-10-15 (61 neue Elemente, 597 inhaltliche Änderungen, 145 Mapping-Operationen) nennt das Audit-Log keine Freigabe und keinen Umfang einer Prüfung durch Menschen. [Frage 11.] Kein Element hat eine eingetragene Reviewer:in. Alle 112 Elemente haben den Status `AuthorDraft`. Ein klinisches Review steht aus.
>
> **Aussagekraft.** Der Katalog ist ein KI-erzeugter und KI-geprüfter Entwurf mit Quellenbeleg je Aussage. Belegt ist: Jedes Kurzzitat steht in der genannten Quelle, und jeder prüfbare Code existiert auf dem Terminologieserver. Nicht belegt ist, dass Definition, Wertebereich und Prozessangaben klinisch richtig und vollständig sind.
>
> **Datenschutz.** In die KI-Werkzeuge wurden keine Patientendaten eingegeben. [Frage 14: Angaben zu den Kontaktdaten in den Erhebungsmappen ergänzen.]

### 5.7 Entwurf „2.7 Versionierung und Veröffentlichung“

> Jedes Element trägt eine eigene Version nach Semantic Versioning. Die Element-ID endet auf `v<Major>.<Minor>`. Bezugspunkt für einen Versionssprung ist die zuletzt veröffentlichte Fassung des Elements. Im Entwurfsstadium (0.x) gilt: Eine nicht brechende Änderung erhöht die Patch-Stelle, die ID bleibt. Eine brechende Änderung erhöht die Minor-Stelle und ändert die ID; die frühere ID steht in `provenance.history`. Brechend sind: anderer Datentyp oder andere Einheit, engere Kardinalität, strengere Bindung, entfernte oder ersetzte Codes bei Bindung `required` und eine Definition, die bereits erfasste Werte umdeuten würde. Mit der Erstfreigabe nach klinischem Review beginnt Version 1.0.0.
>
> Im Stand 0.2.0-rc.1 haben 61 Elemente die Version 0.1.0 (neu), 35 die Version 0.1.1 und 16 die Version 0.2.0. Bei 8 der 16 folgt die Einstufung aus der festen Regel, bei 8 aus dem Urteil zweier Prüfer über die geänderte Definition. [Frage 12: KI-Agenten oder Personen?] Das Skript `validate.py` prüft, dass ID, Version und Versionshistorie zusammenpassen.
>
> Der Katalog wird als Git-Tag veröffentlicht und bei Zenodo archiviert (Concept-DOI 10.5281/zenodo.21083229). Veröffentlicht sind v0.1.0-rc.1 und v0.1.0-rc.2 mit je 51 Elementen. Der Stand mit 112 Elementen liegt in offenen Pull Requests und ist noch nicht veröffentlicht. Jede Änderung steht mit Datum, Auslöser und Quelle im Audit-Log. Herkunft, Versionen und Prüfläufe stehen zusätzlich in jedem Element (`provenance.origin`, `.history`, `.verification`).

### 5.8 Entwurf „2.8 Limitationen“

Audit-Log §15 nach hier übernehmen (verlinken, nicht doppelt pflegen) und um diese Punkte ergänzen:

> - Erzeugung und Prüfung stammen von Modellen desselben Anbieters. Die KI-Prüfagenten ersetzen kein Review durch Fachleute.
> - Ein klinisches Review hat nicht stattgefunden. Kein Element ist über `AuthorDraft` hinaus.
> - Die Expert:innen-Erhebung war eine Befragung mit Vorlage ohne formales Konsensverfahren. [Fragen 1–8: Zahl und Zusammensetzung der Beteiligten.]
> - Aufnahmekriterien und Granularität waren vorab nicht festgelegt. Der Katalog erhebt keinen Anspruch auf Vollständigkeit.
> - Die Arbeitsdaten der Zweitprüfung (687 Vorschläge mit Urteil je Prüfagent, davon 88 widerlegt) und die Anweisungen an die Agenten liegen nicht im Repo. [Frage 13.]
> - Die Quelltexte liegen aus urheberrechtlichen Gründen nicht im Repo; Prüfsummen der geprüften Fassungen sind nicht festgehalten. Die 328 Zitate vom Oktober wurden am 2026-11-26 nicht erneut geprüft, weil die Textfassungen lokal nicht vorlagen (Audit-Log §16.8).
> - 65 von 434 Codes sind am Terminologieserver nicht prüfbar (KDL 58, ICF 4, MedDRA 3).
> - 55 von 112 Elementen haben kein Mapping auf ein Profil des MII-Kerndatensatzes.
> - Die S3-Leitlinie Rauchen und Tabakabhängigkeit (2 Quellenangaben) ist seit 2025-12-31 nicht mehr gültig; eine Nachfolgefassung liegt nicht vor.

## 6 Fragen an das Projektteam

Die 15 Fragen stehen direkt nach der Kurzfassung. Verweise „Frage n“ in diesem Dokument meinen diese Liste.

## 7 Überzogene Aussagen und Korrektur in einer Zeile

Die ersten fünf Zeilen waren im Auftrag zu diesem Paket ausdrücklich genannt.

| Nr. | Aussage | Fundstelle | Was der Katalog enthält | Korrektur |
| --- | --- | --- | --- | --- |
| 1 | Standard-Mappings auf openEHR | `README.md:120`, `CITATION.cff:9`, `docs/methodology.md:70` | 0 von 153 Mapping-Einträgen haben `openehr-archetype`. Genutzt: `fhir-mii-kds` 72, `fhir-r4-base` 38, `obds` 18, `kbv-mio` 7, `mcode` 5, `gematik-epa-fhir` 4, `ihe-xds` 2, `hl7-cda` 2, `fhir-genomics` 2, `fhir-isik` 1, `omop-cdm` 1, `other` 1. Von den 18 Werten des Schemas sind 6 ohne Eintrag: `openehr-archetype`, `gekid-adt`, `gematik-erezept-fhir`, `cdisc-sdtm`, `hl7-v2`, `dicom-sr` | In README und CITATION „openEHR“ streichen. In Methodik §3.6 einen Satz ergänzen: „Im Stand 0.2.0-rc.1 genutzt sind …; die übrigen sechs Ziele sind vorgesehen, aber ohne Eintrag.“ Zenodo-Beschreibung mit dem nächsten Release korrigieren |
| 2 | Internationale Leitlinien ESMO, ASCO, NCCN ausgewertet | `docs/methodology.md:17` | 0 von 339 Quellenangaben. NCCN erscheint nur als Name des Distress-Thermometers (2 Elemente). Das Schema führt `ESMO` und `ASCO` als mögliche Quellen, beide ungenutzt | „(ESMO, ASCO, NCCN, OCP)“ ersetzen durch „(Optimal Care Pathway, Cancer Council Victoria)“. Satz ergänzen: „Leitlinien von ESMO, ASCO und NCCN wurden nicht ausgewertet.“ |
| 3 | CSV ist REDCap-kompatibel | `README.md:134`, `docs/methodology.md:119` | Semikolon-getrennte Tabelle mit eigenen Spalten (25 im Commit, 33 im Arbeitsstand vom 2026-11-28). Ein REDCap-Datenwörterbuch verlangt die Spalten Variable / Field Name, Form Name, Field Type und Field Label (bei Auswahl- und Rechenfeldern zusätzlich die Spalte mit den Auswahlwerten) und wird als kommagetrennte CSV hochgeladen | „Excel-/REDCap-/MII-DataDict-kompatibel“ ersetzen durch „mit Tabellenprogrammen lesbar (Semikolon-getrennt)“. **Bereits umgesetzt (2026-11-28)** im Arbeitsstand an beiden Stellen, mit anderem Wortlaut (Methodik: „kein REDCap-Data-Dictionary“; README: Hinweis zum Öffnen in Excel; nicht eingecheckt); nur gegenlesen |
| 4 | Vorlage übernimmt ISO 13972 „1:1“ | `docs/methodology.md:29` | Das Schema nennt sich selbst „mandatory subset“ (`schemas/data-element.schema.json:322`). Laut Nutzbarkeitsprüfung vom 2026-11-27 fehlen Felder für die Klauseln 6.3, 6.4, 6.6.10, 6.7, 6.8 und 6.15 (am Normtext nicht nachgeprüft, nicht bestätigt) | „übernimmt diese Strukturen 1:1“ ersetzen durch „bildet eine Teilmenge dieser Strukturen ab“. Die Tabelle in §3.1 um die Spalte „übernommen / angepasst / nicht abgebildet“ erweitern |
| 5 | Alle Elemente sind FDPG/MII-anbindungsfähig | `docs/methodology.md:233` | 57 von 112 Elementen haben ein Mapping auf ein MII-KDS-Profil, 55 keines (Palliativ 16, Hausärztlich 16, Nachsorge 12, Surveillance 11). Ob die Profile über das FDPG abfragbar sind, wurde nicht geprüft | Ersetzen durch: „57 von 112 Elementen sind auf ein Profil des MII-Kerndatensatzes abgebildet. Die Abfragbarkeit über das FDPG ist nicht geprüft.“ |
| 6 | Pflege ist „konsens-basiert“ | `README.md:15` | KI-Skills mit Rückfrage an eine Person | Ersetzen durch „mit Rückfrage an die Maintainer:in je Datenelement“ |
| 7 | „je zwei unabhängige Skeptiker“ | `docs/methodology.md:221`, `docs/releases/v0.2.0-rc.1.md:13` | zwei KI-Agenten je Gruppe (laut `AI_USAGE.md` §3 lief der Lauf mit Claude Opus 5.5) | Ersetzen durch „je zwei KI-Prüfagenten mit unterschiedlichem Prüfauftrag“. Begriff im Glossar erklären |
| 8 | Statuswerte nach ISO 13606-2 („Test → In development → …“) | `docs/methodology.md:59` | Schema nutzt `AuthorDraft`, `CommitteeDraft`, `Submitted`, `ApprovedForTesting`, `ApprovedForProductionUse`, `Withdrawn`, `Superseded`, `Rejected` und nennt dazu „ISO 13972 metadata #17“ (`schemas/data-element.schema.json:362–363`) | Die tatsächlichen Werte nennen. Aus welcher Norm die Werteliste stammt, am Normtext prüfen (nicht bestätigt) |
| 9 | Branch-Schutz und CODEOWNERS bilden die Governance ab | `docs/methodology.md:130` | `main` ist nicht geschützt, Regelsätze sind leer (GitHub-API, 2026-11-28). CODEOWNERS nennt nur Platzhalter-Teams einer Organisation, die es auf GitHub nicht gibt | Ersetzen durch „sind vorgesehen (Stand 2026-11-28 noch nicht wirksam)“ |
| 10 | MII-KDS Onkologie deckt Verlauf nicht ab | `docs/methodology.md:188` | Der Implementierungsleitfaden v2026 führt Profilgruppen für Verlauf, Nebenwirkung, Allgemeinen Leistungszustand, Systemische Therapie, Tumorkonferenz und Tod. Der Katalog selbst hat 22 Mapping-Einträge in 15 Elementen auf Profile des Moduls Onkologie, davon 3 auf `mii-pr-onko-verlauf` | Ersetzen durch: „Das Modul Onkologie enthält Profile für Verlauf, Nebenwirkung, Leistungszustand und Systemtherapie. Für Palliativ-Assessments und Symptomskalen nennt die Navigation des Leitfadens keine eigenen Profilgruppen.“ (Einzelne Profile wurden nicht geprüft.) |

Stand im Arbeitsstand vom 2026-11-28 (geprüft): Nr. 3 ist ersetzt. Die Aussagen Nr. 1, 2 und 4 bis 10 stehen dort unverändert.

Zusätzlich aus der Nutzbarkeitsprüfung, ohne neue Recherche: `README.md:255` „38 hausärztliche Elemente“ → „38 Zeilen, daraus 28 Elemente“; `docs/audit-log.md:434` entsprechend. `AI_USAGE.md` (Art. 50 Abs. 4 statt Abs. 2, Code of Practice seit 2026-06-10 veröffentlicht, COPE-Jahr) im nächsten Curator-Lauf.

## 8 Umsetzung in wenigen Tagen

Die Aufwände sind Schätzungen. Die Nummer in Klammern ist der Schritt in der Kurzfassung.

| Schritt | Inhalt | Aufwand | Zustimmung nötig für |
| --- | --- | --- | --- |
| A (1) | Zehn Korrekturen aus Abschnitt 7 in `docs/methodology.md`, `README.md`, Release-Notes; `CITATION.cff` zum Release | 0,5 Tage | Doku-Änderungen (einmal, gesammelt) |
| B (2) | §2 der Methodik durch die Entwürfe 5.1–5.8 ersetzen; zwei Tabellen (Quellen, Herkunft) einfügen. Optional: Tabelle „Zeile → Element“ aus `provenance.origin` erzeugen | 1 Tag | Doku-Änderung |
| C (3) | Team beantwortet die 15 Fragen; Platzhalter füllen | 0,5 Tage plus Rücklauf | — |
| D (4) | GAMER-Tabelle (Abschnitt 4) in `AI_USAGE.md` oder als Anhang der Methodik; EU-Leitlinien und DFG-Stellungnahme in `AI_USAGE.md` §8 aufnehmen | 0,5 Tage | neue Referenzen (Regel 2), Curator-Lauf |
| E (5) | Dokumentierte Stichprobe durch eine Person: zum Beispiel 60 der 597 Änderungen und 12 der 61 neuen Elemente gegen die Quelle lesen; Auswahl zufällig und je Phase, Auswahlliste und Ergebnis ins Audit-Log | 1 Tag (knapp bemessen) | Entscheidung E2 |
| F (6) | Arbeitsdaten der Zweitprüfung ablegen, falls vorhanden; sonst Limitation (steht schon in Entwurf 5.8) | 0,5 Tage | Entscheidung E5 |

Nicht Teil dieses Vorschlags: klinisches Review, formales Konsensverfahren, englische Fassung (Paket 8 der Nutzbarkeitsprüfung), Zahlen aus generierten Dateien (Paket 2), FDPG-Abgleich (Paket 6). Änderungen an den 112 YAML-Dateien sind nicht nötig.

Glossar (Regel 5): bei Umsetzung die Begriffe „KI-Prüfagent (bisher: Skeptiker)“, „Verifizierer“, „GAMER“ und „ACCORD“ zur Aufnahme vorschlagen. `GLOSSARY.md` enthält sie im Arbeitsstand vom 2026-11-28 nicht. Nach der Umsetzung README, Methodik, Phasenübersicht und Audit-Log auf Stimmigkeit prüfen (Regel 4).

## 9 Aktualität der zitierten Standards (Abruf 2026-11-28)

| Standard oder Regelwerk | Im Repo | Stand heute | Folge |
| --- | --- | --- | --- |
| ISO 13972:2022 | zitiert | 1. Ausgabe, veröffentlicht 2022-02-28, Stufe 60.60 (veröffentlicht); keine Überprüfung oder Revision eingetragen. Quelle: Normseite auf committee.iso.org (www.iso.org lieferte HTTP 403) | keine |
| ISO 13606-2:2019 | zitiert | 2. Ausgabe, veröffentlicht 2019-06-07; Stufe 90.93 (bestätigt) vom 2024-12-11. Quelle: Normseite auf committee.iso.org | keine |
| HL7 mCODE | STU4 | 4.0.0 vom 2025-02-16 ist die aktuelle veröffentlichte Fassung | keine |
| MII-KDS Modul Onkologie | Mappings gegen Pakete „bis 2027-Ballot“ | 2026.0.3 vom 2026-03-29 ist „latest“; 2027.0.0-ballot.1 vom 2026-09-15 | Korrektur Nr. 10; Versionen je Mapping in Paket 6 |
| ICMJE Recommendations | `AI_USAGE.md` §8 nennt „2026“ | Fassung Januar 2026 mit neuem Abschnitt V zu KI | in `AI_USAGE.md` den Abschnitt nennen |
| EU Living guidelines (generative KI in der Forschung) | nicht zitiert | vierte Fassung, Oktober 2026 | Aufnahme vorschlagen (Entscheidung E4) |
| DFG-Stellungnahme zu generativen Modellen | nicht zitiert | September 2023; Positionierung im Dezember 2025 überarbeitet (Hinweis im Dokument) | Aufnahme vorschlagen (Entscheidung E4); aktuelle Positionierung unter https://www.dfg.de/KI gegenlesen |
| EU Code of Practice zu KI-generierten Inhalten | `AI_USAGE.md` nennt „Draft 2026“ | veröffentlicht am 2026-06-10; Art. 50 gilt seit 2026-08-02. Für Systeme, die vorher in Verkehr waren, nennt die FAQ der Kommission eine Frist bis 2026-12-02. Ob die Leitlinien der Kommission zu Art. 50 erschienen sind, sagt die FAQ nicht (nicht bestätigt) | Curator-Lauf |
| EU AI Act Art. 50 | Ausnahme „menschliche Überprüfung“ bei Abs. 2 | Die Ausnahme steht in Abs. 4 Unterabs. 2 (Betreiber) und gilt nur für KI-erzeugte Texte, die die Öffentlichkeit über Angelegenheiten von öffentlichem Interesse informieren; Abs. 2 betrifft Anbieter | Curator-Lauf; Anwendbarkeit auf einen Datenkatalog rechtlich klären |
| COPE-Position zu KI | „2024“ | Seite nicht abrufbar (HTTP 403). **Nicht bestätigt** | von einer Person prüfen lassen |

## 10 Entscheidungen für die Maintainer:in

| Nr. | Frage | Optionen | Empfehlung |
| --- | --- | --- | --- |
| E1 | Wie wird die Expert:innen-Erhebung im Paper bezeichnet? | (a) als Befragung mit Vorlage ohne formales Konsensverfahren, Limitation benennen; (b) vor dem Paper ein Konsensverfahren nachholen | (a) jetzt. Ein Konsensverfahren für den Schritt zu `CommitteeDraft` planen und dann nach ACCORD oder DELPHISTAR berichten |
| E2 | Prüfung der KI-Änderungen durch Menschen nachholen? | (a) nein, als Limitation; (b) dokumentierte Zufallsstichprobe durch eine Person; (c) vollständiges klinisches Review vor Einreichung | (b), etwa 1 Tag. (c) bleibt Projektaufgabe |
| E3 | Wo steht die Methodenbeschreibung? | (a) §2 in `docs/methodology.md` neu fassen; (b) eigene Datei für das Paper | (a). Eine Quelle, Modelltabelle bleibt in `AI_USAGE.md` §3 |
| E4 | Welche Berichtshilfen werden als Referenz aufgenommen? | (a) GAMER und ICMJE Abschnitt V; (b) zusätzlich EU-Leitlinien (4. Fassung) und DFG-Stellungnahme; (c) keine | (b). Aufnahme in `AI_USAGE.md` §8 über den Curator |
| E5 | Arbeitsdaten der Zweitprüfung | (a) ablegen (CSV ohne Quelltexte, Anweisungen an die Agenten); (b) als Limitation benennen | (a), falls die Daten noch vorliegen; sonst (b) |
| E6 | Begriff „Skeptiker“ in `provenance.verification.method` der 112 YAML | (a) jetzt per Skript ersetzen; (b) in Methodik und Glossar erklären, YAML beim nächsten ohnehin fälligen Durchgang anpassen; (c) belassen | (b). Vermeidet eine Massenänderung an allen Elementen |
| E7 | ESMO, ASCO, NCCN | (a) aus der Methodik streichen; (b) tatsächlich als Quellen auswerten | (a). (b) wäre ein eigener Analyzer-Lauf mit Zustimmung je Element |
| E8 | Aussage zum Datenschutz in `AI_USAGE.md` §6 und §7 | (a) auf „keine Patientendaten“ eingrenzen und Kontaktdaten der Beteiligten benennen; (b) belassen | (a), nach Antwort auf Frage 14 |

## 11 Quellen (Abruf jeweils 2026-11-28)

- ICMJE Recommendations, Fassung Januar 2026: https://www.icmje.org/recommendations/ ; Abschnitt V: https://www.icmje.org/recommendations/browse/artificial-intelligence/ ; „Use of AI by Authors“: https://www.icmje.org/recommendations/browse/artificial-intelligence/ai-use-by-authors.html ; Abschnitt II.A (Danksagung, Methodenteil): https://www.icmje.org/recommendations/browse/roles-and-responsibilities/defining-the-role-of-authors-and-contributors.html ; Änderungshinweis: https://icmje.acponline.org/news-and-editorials/updated_recommendations_jan2026.html
- EU Living guidelines, vierte Fassung Oktober 2026 (PDF gelesen, gedruckte S. 1–9): https://research-and-innovation.ec.europa.eu/document/download/2b6cf7e5-36ac-41cb-aab5-0d32050143dc_en
- DFG-Stellungnahme September 2023 (PDF gelesen, 3 Seiten): https://www.dfg.de/resource/blob/289674/ff57cf46c5ca109cb18533b21fba49bd/230921-stellungnahme-praesidium-ki-ai-data.pdf ; Übersicht der DFG zu KI: https://www.dfg.de/KI
- Datasheets for Datasets, Abstract: https://arxiv.org/abs/1803.09010
- Zeitschriftenartikel: Metadaten über `https://api.crossref.org/works/<DOI>` und https://eutils.ncbi.nlm.nih.gov/ (PubMed, PMID wie angegeben); DOI-Links: https://doi.org/10.1136/bmjebm-2025-113825 · https://doi.org/10.1145/3458723 · https://doi.org/10.1371/journal.pmed.1004326 · https://doi.org/10.1177/0269216317690685 · https://doi.org/10.1371/journal.pone.0304651 · https://doi.org/10.1186/s12911-020-01374-w · https://doi.org/10.1200/CCI.20.00059 · https://doi.org/10.2196/63906 · https://doi.org/10.1183/13993003.02049-2015 · https://doi.org/10.1007/s00103-024-03888-4 · https://doi.org/10.4258/hir.2010.16.4.201 · https://doi.org/10.1038/s41591-024-03425-5 · https://doi.org/10.1371/journal.pmed.1002148 · https://doi.org/10.1038/s41746-025-02113-z
- ACCORD, Volltext (Geltungsbereich): https://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.1004326 ; ACCORD im EQUATOR-Netzwerk (in der Gegenprüfung nicht geöffnet): https://www.equator-network.org/reporting-guidelines/accord/
- mCODE-Versionen: https://hl7.org/fhir/us/mcode/package-list.json
- MII-KDS Onkologie, Paketversionen: https://simplifier.net/packages/de.medizininformatikinitiative.kerndatensatz.onkologie ; Paketregister (Kennzeichen „latest“): https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.onkologie ; Profil Verlauf und Profilgruppen (IG v2026): https://www.medizininformatik-initiative.de/Kerndatensatz/KDS_Onkologie/MIIIGModulOnkologie-TechnischeImplementierung-FHIR-Profile-Verlauf-Verlauf-Observation.html
- REDCap-Datenwörterbuch, Anleitung einer Hochschule (kein Dokument des REDCap-Konsortiums; S. 1–3 gelesen): https://utsouthwestern.edu/about-us/administrative-offices/information-resources/ras/assets/redcap-database-creating-dictionary.pdf
- EU AI Act Art. 50: https://artificialintelligenceact.eu/article/50/ ; Code of Practice (FAQ der Kommission): https://digital-strategy.ec.europa.eu/en/faqs/code-practice-transparency-ai-generated-content
- ISO 13972:2022: https://committee.iso.org/standard/79498.html ; ISO 13606-2:2019: https://committee.iso.org/standard/62305.html (die Seiten https://www.iso.org/standard/79498.html und https://www.iso.org/standard/62305.html lieferten HTTP 403)
- Leitlinien-Stichprobe: https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom ; https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin ; https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-nicht-kleinzellig-nsclc/@@guideline/html/index.html ; https://www.onkopedia.com/de/onkopedia/guidelines/lungenkarzinom-kleinzellig-sclc/@@guideline/html/index.html
- Zenodo: https://doi.org/10.5281/zenodo.21083229 (löst auf den Eintrag zu v0.1.0-rc.2 auf)
- Branch-Schutz: GitHub-API `repos/<Organisation>/<Repo>/branches/main`, Feld `protected` = `false`; `repos/<Organisation>/<Repo>/rulesets` leer

## Änderungen der Gegenprüfung

Die Gegenprüfung (zweiter KI-Agent, 2026-11-28) hat alle Repo-Zahlen mit eigenem Skript gegen den Commit `fda8c99` neu ausgezählt und alle externen Quellen erneut geöffnet. Die Zahlen des Entwurfs stimmen. Kein Punkt wurde widerlegt und gestrichen. Geändert wurde (Stellenangaben nach den Abschnittsnummern dieses Dokuments; „1“ meint Abschnitt 1 und die Kurzfassung):

| Nr. | Stelle | Vorher | Jetzt | Beleg |
| --- | --- | --- | --- | --- |
| 1 | 5.4 Instrument | Tumorentität als Pflicht, Auslöser und Leitlinienquelle als optional beschrieben | Pflicht- und Kann-Spalten nach der Vorlage; Abweichungen der zurückgegebenen Mappen ergänzt | `scripts/_elicitation.py:196–217`; `docs/audit-log.md:436` |
| 2 | 5.4 Abgleich | „Fünf Kommentare … nicht als offene Punkte geführt“ | einer berücksichtigt, einer schon offener Punkt, drei nicht oder teilweise; Word-Fassung genannt | `docs/audit-log.md:703–726` |
| 3 | 5.4 Tabelle Allgemeinmedizin | „6 Zeilen flossen in 6 Elemente ein“; „28 Elemente“ | 33 Zeilen → 28 Elemente; 5 Zeilen nur in Elemente der Nachsorge-Mappe; DE-035 in beide | YAML, `evidence.guideline_references[].section` und `provenance.origin.description` |
| 4 | 5.5 Zweitprüfung | „88 verworfen und 597 angewendet“ | 88 widerlegt, 3 beim Zusammenführen verworfen, 597 Änderungen einschließlich 1 Folgeänderung | `docs/reviews/2026-10-14-zweitpruefung.md:38–40` |
| 5 | 5.5, 7 Nr. 7 | „Instanzen desselben Sprachmodells“ | „desselben Anbieters; laut AI_USAGE §3 Claude Opus 5.5“. Das Modell je Sub-Agent ist im Repo nicht belegt (Frage 12) | `AI_USAGE.md:80` |
| 6 | 5.5 Tabelle, 5.7 | „zwei KI-Prüfagenten“ bei der Versionseinstufung | Das Audit-Log schreibt „zwei unabhängige Prüfer“; KI-Agenten sind nach dem Kontext wahrscheinlich, aber nicht ausdrücklich belegt (Frage 12) | `docs/audit-log.md:584` |
| 7 | 5.5 Tabelle, 5.3 | Terminologieprüfung „ohne KI“ | Abfrage ohne KI; Ersatzcodes und die Einstufung „semantisch falsch“ stammen von der KI-Sitzung; Hinweis zur Zahl 13 | `docs/audit-log.md:423–425`; `docs/reviews/2026-10-13-terminologie-verifikation.md:3` |
| 8 | 5.6 Regeln | „`git`-Befehle … nur auf ausdrückliche Anweisung“ | Regel lautet „keine `git`-Operationen“; Ausnahme im Audit-Log vermerkt | `AGENTS.md` Regel 6; `docs/audit-log.md:730` |
| 9 | 5.6 Aufsicht | Freigabe „je Element oder je Schritt“ für alle Änderungen ab 2026-11-25 | für die meisten Schritte; §16.3 und §16.4 ohne eigenen Vermerk | `docs/audit-log.md:624–640` |
| 10 | 5.2, 5.8 | Tabak-Leitlinie ohne Status; Rangfolge der Quellen als Tatsache | Gültigkeit abgelaufen (aus dem Repo); Rangfolge als vom Team zu bestätigen markiert | YAML `version`; `AI_USAGE.md:214` |
| 11 | 5.8 | — | Zitate vom Oktober am 2026-11-26 nicht erneut prüfbar | `docs/audit-log.md:735` |
| 12 | 7 Nr. 3 | Arbeitsstand „schon so geändert“ | bereits ersetzt, aber mit anderem Wortlaut | `git diff HEAD -- README.md docs/methodology.md` (2026-11-28) |
| 13 | 7 Nr. 1, 2, 5, 9, 10 | — | Belege ergänzt: 6 ungenutzte Schema-Werte, ungenutzte Quellenwerte, Verteilung der 55 Elemente, leere Regelsätze, 22 Onkologie-Mappings im Katalog | Schema, YAML, GitHub-API |
| 14 | 9, 11 ISO | „nicht direkt bestätigt“ | bestätigt über die Normseiten auf committee.iso.org | siehe Abschnitt 11 |
| 15 | 3.1 Nr. 1 | ICMJE: „Pflichtangabe: welches Werkzeug, für welchen Zweck“ ohne Fundstelle | Fundstellen getrennt (Abschnitt V Einleitung, V.A, II.A); Ort der Angabe ergänzt | ICMJE-Seiten, Abschnitt 11 |
| 16 | 3.1 Nr. 3, 4; 9 | — | Seitenangabe und Datenschutz-Empfehlung der EU-Leitlinien; DFG „sollten“ und Hinweis zur Geltung; Übergangsfrist und Reichweite der Ausnahme in Art. 50 | EU-PDF S. 5–6; DFG-PDF S. 1–2; FAQ der Kommission |
| 17 | 3.3 Nr. 11; 3.4 | Titel gekürzt; — | voller Titel; Überblicksartikel Huo et al. 2025 ergänzt | Crossref, PubMed |
| 18 | 1, 8 | „3 bis 4 Personentage“ | 4 Personentage (Summe A–F); Aufwände als Schätzung gekennzeichnet; Stichprobe als Zufallsauswahl | Abschnitt 8 |

Weiter nicht bestätigt: die COPE-Position (HTTP 403), die Herkunft der Statuswerte im Schema und die fehlenden ISO-13972-Klauseln (Normtext nicht verfügbar), der Status der Tabak-Leitlinie im AWMF-Register, das Erscheinen der Kommissions-Leitlinien zu Art. 50.

## Ergänzungen bei der Aufbereitung für das Repo (2026-11-28)

Bei der Aufbereitung wurde der Inhalt nicht erweitert. Neu sind nur diese Punkte:

- Kurzfassung mit sechs nummerierten Schritten, erstem Schritt, offenen Punkten und Entscheidungstabelle; die Fragen an das Projektteam stehen direkt danach.
- Abgleich mit dem Arbeitsstand vom 2026-11-28 (nur gelesen): Korrektur Nr. 3 ist an beiden Stellen ersetzt; Nr. 1, 2 und 4 bis 10 stehen unverändert; die CSV hat 33 Spalten; `catalog/statistics.md` nennt 339 Quellenangaben und die Herkunft 51/50/11; `GLOSSARY.md` enthält die vier vorgeschlagenen Begriffe nicht; `docs/methodology.md` hat weiter 0 Treffer für „KI“, „Claude“, „Sprachmodell“.
- Die Angabe „Zustimmung je Datenelement: nein“ in der Kurzfassung folgt daraus, dass kein Schritt eine YAML-Datei ändert. Eine Freigabe der Maintainer:in braucht trotzdem jeder Schritt (AGENTS.md Regel 1).
