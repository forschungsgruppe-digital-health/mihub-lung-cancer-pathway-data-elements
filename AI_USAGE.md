# AI Usage Disclosure

> **Vorlage gemäß:**
> - EU AI Act, Art. 50 (Verordnung (EU) 2024/1689)
> - EU Code of Practice on Transparency of AI-Generated Content (final, 2026-06-10)
> - COPE: Authorship and AI Tools (2024)
> - ICMJE Recommendations
> - Linux Kernel AI Policy (2025)
> - Red Hat OSS AI Policy (2025)
>
> Pflichtfelder gemäß Art. 50 EU AI Act sind mit `[EU AI Act §]` markiert.
> COPE-relevante Felder (für zugehörige Publikationen) mit `[COPE]`.
> Empfohlene Felder (Community Standard) mit `[CS]`.

> ℹ️ **Pflege-Hinweis:** Diese Datei ist die zentrale, repository-weite KI-Nutzungs-Disklosure
> und verweist auf das fortlaufende [`docs/audit-log.md`](docs/audit-log.md) als operative
> Evidenz menschlicher Aufsicht (siehe §4 + §10). Aktualisierung erfolgt durch den
> [`ai-usage-curator`](.claude/agents/ai-usage-curator.md)-Sub-Agenten bei werkzeug-/governance-bezogenen
> Trigger-Ereignissen — siehe [`AGENTS.md`](AGENTS.md). Bei wesentlichen Änderungen ist die
> Datei zeitnah zu aktualisieren (siehe Changelog §9).

## 1. Überblick

> **Zweck dieser Datei:** Sie dokumentiert Art, Umfang und Verantwortlichkeit der KI-Nutzung
> in diesem Repository. Sie richtet sich an Beitragende, Reviewer und Dritte, die die
> Entstehung von Artefakten nachvollziehen möchten. Die Struktur folgt den Transparenzpflichten
> des EU AI Act (Art. 50, Verordnung (EU) 2024/1689) sowie einschlägigen Community-Standards.
> Die Datei ist bei wesentlichen Änderungen im KI-Einsatz zu aktualisieren.

**Verantwortliche Person (Human Oversight):** Marcel Susky, Forschungsgruppe Digital Health (FGDH), Technische Universität Dresden — `marcel.susky@tu-dresden.de`
**Letzte Aktualisierung:** 2026-12-27
**Geltungsbereich:** Repository `data-elements/` — Erhebung, Strukturierung und Pflege der klinischen Datenelemente entlang der Lungenkrebs-Patient Journey im Rahmen von MiHUB (AP6/AP7/AP8 in Bezug auf AP3); umfasst auch die Erhebungs-/Import-Werkzeuge (Excel), die Dubletten-Prüfung und die werkzeug-unabhängigen Agent Skills. Alle Branches.

---

## 2. Nutzungsübersicht [EU AI Act §50 Abs. 2 | CS]

> **Normative Grundlage:** Art. 50 Abs. 2 EU AI Act verlangt, dass KI-generierte Outputs
> maschinenlesbar markiert und als künstlich erzeugt erkennbar sind. Diese Tabelle dient
> der strukturierten, menschenlesbaren Entsprechung. Die maschinenlesbare Markierung
> erfolgt zusätzlich via Commit-Trailer (Abschnitt 5) und/oder Datei-Metadaten.

| Artefakttyp | KI-Einsatz | Werkzeug / Modell | Scope | Menschliche Überprüfung |
|---|---|---|---|---|
| **YAML-Datenelemente** (`elements/<phase>/*.yaml`) | Generated | Anthropic Claude (Sonnet 4.5 / Sonnet 4.6 / Opus 4.7 / Fable 5.1 / Fable 5.2 / Opus 5.5 / Opus 5.6) | Vollständige initiale Erstellung (51 Elemente, 2026-05) auf Basis bereitgestellter klinischer Leitlinien, Onkopedia-Stände und Fachpublikationen; 2026-10: Resync auf S3-LL 5.1 / Onkopedia, Terminologie-Korrekturen nach Verifikation gegen den MII TermServ, 61 neue Elemente aus zwei Excel-Erhebungen klinischer Expert:innen und dem Leitlinien-Abgleich (Fable 5.1); 2026-10-14: Zweitprüfung aller 112 Elemente gegen die Primärquellen (S3-LL Palliativmedizin 3.0 final, S3-LL Lungenkarzinom 5.1, Onkopedia, OCP, Klein 2026, AG LONKO, S3-LL Tabak 3.1) mit Multi-Agenten-Workflow (Verifizierer + je zwei unabhängige Skeptiker, Zusammenführung) und Korrektur der Standard-Mappings gegen die publizierten Pakete (Opus 5.5); 2026-11/12: Abgleich mit der Quellen-Aktualität, Nachsorge-Nachprüfung (2026-12-20) und Lizenz-Korrekturen (LOINC-Namen, ICF-Anzeigetexte, MedDRA-Codes entfernt; 2026-12-20) | Stichprobenartige Quellen-Verifikation gegen Primärbelege (siehe `docs/audit-log.md`); **klinisches Review durch Domänenexpert:innen ausstehend** (publication_status: AuthorDraft) |
| **Datenelemente Früherkennung und konventioneller Einstieg** (`elements/screening/`, `elements/initial-entry/`) | Generated | Anthropic Claude (Entwürfe: Opus 5.5 und Fable 5.2; Aufnahme: Opus 5.6) | 63 Elemente (2026-12-25): Abgleich mit Verordnung, G-BA-Richtlinie und S3-Leitlinie, Überarbeitung durch KI-Sub-Agenten, unabhängige KI-Gegenprüfung am Wortlaut, Codes an den Terminologieservern geprüft (Audit-Log §35) | Aufnahme je Element durch die Maintainer:in freigegeben; **klinisches Review ausstehend** |
| **Datenelemente Diagnostik und Therapie** (`elements/diagnostics/`, `elements/treatment/`, 3 in `elements/palliative/`) | Generated | Anthropic Claude (Opus 5.6) | 145 Elemente (2026-12-27): Auszug aus Primärquellen entlang der Pfadmodelle, Entwürfe und unabhängige Gegenprüfung durch KI-Agenten, Belegstellen maschinell am Volltext und Codes an zwei Terminologieservern geprüft; 70 vorhandene Elemente angepasst (Audit-Log §41) | Aufnahme durch die Maintainer:in anhand einer Liste je Element freigegeben; **klinisches Review ausstehend** |
| **JSON-Schema** (`schemas/data-element.schema.json`) | Assisted | Anthropic Claude (Sonnet 4.5; Version 2.1 mit Opus 5.6) | Schema-Design auf Basis ISO 13972/13606-Mustern; iterative Verfeinerung | Vollständig durch Repository-Maintainer geprüft; CI-validiert |
| **Markdown-Dokumentation** (README, AGENTS, CONTRIBUTING, methodology, howto, GLOSSARY, `docs/reviews/` u. a.) | Assisted | Anthropic Claude (Sonnet 4.5 / 4.6 / Opus 4.7 / Opus 4.8 / Fable 5.1 / Fable 5.2 / Opus 5.5 / Opus 5.6) | Strukturierung, Formulierung, Synthese aus Antrag/Leitlinien/Standards | Inhaltlich durch Repository-Maintainer geprüft und freigegeben |
| **Agent Skills / Sub-Agenten** (`skills/*/SKILL.md` als einzige Quelle; `.claude/agents` + `.claude/skills` + `.codex/skills` Symlinks; `AGENTS.md`, `.github/copilot-instructions.md`) | Assisted | Anthropic Claude (Sonnet 4.5 / Opus 4.7 / Opus 4.8) | Entwurf der System-Prompts; Workflow-Regeln; Separation-of-Concerns; vendor-neutrale Refaktorierung + neues Skill `check-duplicate-data-element` | Durch Repository-Maintainer entworfen und auf Konsultations-Pflicht zugeschnitten; `skill-lint` CI-validiert |
| **Python-Skripte** (`scripts/*.py`) | Assisted | Anthropic Claude (Sonnet 4.5 / 4.6 / Opus 4.8 / Fable 5.1 / Fable 5.2 / Opus 5.5 / Opus 5.6) | Validierung, Aggregation, FHIR-Logical-Model-Generierung, Terminologie-Verifikation (`verify-terminology.py`), kopfzeilenbasierter Excel-Import; katalogweite Konsistenzprüfungen in `validate.py` (ID/Phase/Ordner, Eindeutigkeit, Verweisziele); `build-catalog.py` (flache Sicht, Langformat-Sichten, `--check`, Lizenz-Begleittext), `build-elicitation-workbook.py` (Hinweis auf Drittinhalte) | Manuell ausgeführt und ergebnis-geprüft |
| **Erhebungs-Werkzeuge** (`scripts/_elicitation.py`, `build-/import-elicitation-workbook.py`, `templates/`) | Assisted | Anthropic Claude (Opus 4.8) | Schema-getriebene Excel-Vorlage + Importer für die Klinik-Spur (Weg 2) | Manuell ausgeführt, Round-trip getestet |
| **Screening-Vorbereitung** (`docs/screening/`: Dossier, vorbefüllte Erhebungsmappe, `quellen.json`) | Generated | Anthropic Claude (Opus 5.5) | Quellenrecherche in sechs Perspektiven, Konsolidierung, Gegenprüfung je Kandidat durch zwei Skeptiker (Quelle; Dublette/Scope), Synthese; Mappe aus den Kandidatendaten erzeugt (2026-10-14/15); Codezuordnung am MII TermServ und Profilzuordnung über alle Standards je mit Gegenprüfung, 53 YAML-Entwürfe mit Herkunft (2026-10-15) | Rechtsquellen im Wortlaut geprüft; **klinisches Review und die meisten Entscheidungen E1–E24 ausstehend** (entschieden 2026-12-25: E21, E23, zum Teil E20 und E24); Codes am MII TermServ, Canonicals und Zitate maschinell geprüft |
| **Quellen-Extraktion (Arbeitsstand)** (`docs/reviews/2026-12-03-quellen-extraktion/`) | Generated | Anthropic Claude (Fable 5.2 für die Teile 01–06, Opus 5.5 ab 2026-12-04) | 451 Kandidaten aus acht Teilen, 186 Entwürfe neuer Elemente und 42 Ergänzungen, je mit KI-Gegenprüfung; als Arbeitsstand abgelegt (2026-12-20), kein Element unter `elements/` geändert | 9 Entwürfe am 2026-12-25 freigegeben und übernommen (Audit-Log §35), der Rest ist **nicht freigegeben** und diente für Diagnostik und Therapie nur als Hinweis (§41); Fragen D1–D86 und F1–F5 offen (Audit-Log §20); klinisches Review ausstehend |
| **Lizenzprüfung der Terminologien** (`docs/reviews/2026-12-20-lizenzpruefung.md`, `NOTICE.md`, README-Abschnitt „Lizenz und Drittinhalte“, `DISCLAIMER.md` § 8, `.zenodo.json`) | Assisted | Anthropic Claude (Opus 5.5) mit KI-Sub-Agenten | Recherche der Lizenzbedingungen, unabhängige Nachprüfung, Zenodo-Recherche, Umsetzung der freigegebenen Korrekturen; Gegenprüfung der tragenden Klauseln an den Primärquellen (Audit-Log §22) | **Keine Rechtsberatung**; Einordnungen nicht juristisch geprüft; Änderungen je Element bzw. Gruppe durch die Maintainer:in freigegeben |
| **Dubletten-Prüfung** (`scripts/check-duplicates.py`, Skill `check-duplicate-data-element`) | Assisted | Anthropic Claude (Opus 4.8) | Heuristik + Skill für Dubletten/Ähnlichkeit neuer Kandidaten | Getestet (bekannte Dublette + Negativfall); Letztentscheidung Mensch |
| **Glossar** (`GLOSSARY.md`) | Assisted | Anthropic Claude (Opus 4.7 / Opus 5.5 / Opus 5.6) | Sammlung, Strukturierung, Quellen-Verifikation | Web-stichprobenartige Quellen-Validierung (Primärpublikationen, Score-Cut-offs); §18 markiert Verifikations-Status explizit |
| **Generierte Sichten** (`catalog/data-dictionary.csv`, `.md`, `codings.csv`, `mappings.csv`, `references.csv`, `statistics.md`, `README.md`; `derived/fhir-logical-model/*.fsh`; `docs/phases-overview.md`) | Generated (deterministisch) | Eigene Python-Skripte (kein direkter KI-Aufruf zur Laufzeit) | Vollständig autogeneriert aus den YAML-Quellen; jeder Lauf ist reproduzierbar | Schema-Validierung vor Generierung; Diff-Review durch Maintainer |
| **Issue- und PR-Templates** (`.github/`) | Assisted | Anthropic Claude (Sonnet 4.5) | Strukturentwurf | Durch Maintainer angepasst |
| **Testdaten / Beispieldaten** | None | — | Keine separaten Testdaten vorhanden — die YAML-Datenelemente selbst sind das Datenmaterial | n/a |

**Legende Scope:**
- `Generated` — Inhalt vollständig oder überwiegend durch KI erzeugt
- `Assisted` — KI unterstützt, Mensch entwirft und prüft substanziell
- `Reviewed` — KI zur Überprüfung/Qualitätssicherung menschlicher Inhalte genutzt
- `None` — Kein KI-Einsatz

---

## 3. Eingesetzte Werkzeuge [COPE]

> **Normative Grundlage:** COPE und ICMJE verlangen die vollständige Angabe der genutzten
> Werkzeuge inklusive Version/Modell, da sich Outputs je Modellversion unterscheiden können.
> Die Versionsangabe ist zugleich Voraussetzung für Reproduzierbarkeit in Forschungskontexten
> und erleichtert die nachträgliche Bewertung von Qualität und Zuverlässigkeit der erzeugten
> Inhalte.

| Werkzeug | Anbieter | Modell / Version | Einsatzzeitraum | Zweck |
|---|---|---|---|---|
| **Claude (via Cowork mode, Claude Desktop)** | Anthropic | `claude-sonnet-4-5` (`claude-sonnet-4-5-20251001`) | 2026-04 – 2026-05 (Erstbefüllung, Sub-Agenten, Skripte, Initial-Doku) | Recherche, Strukturierung, YAML-Erstellung, Skript-Entwicklung |
| **Claude (via Cowork mode, Claude Desktop)** | Anthropic | `claude-sonnet-4-6` | 2026-05 (Patches, README-Neufassung) | Doku-Anpassung, Antrags-Auswertung |
| **Claude (via Cowork mode, Claude Desktop)** | Anthropic | `claude-opus-4-7` | 2026-05 (Glossar-Verifikation, AI_USAGE-Befüllung, Curator-Sub-Agent) | Quellen-Verifikation, Compliance-Dokumentation, Sub-Agent-Architektur |
| **Claude Code (Opus 4.8, 1M-Kontext)** | Anthropic | `claude-opus-4-8` | 2026-06 (Schema-`data_flows`, Excel-Erhebungs-Tooling, Dubletten-Checker, vendor-neutrale Skills-Refaktor, Go-public-Artefakte) | Schema-Erweiterung, Skript-/Skill-Entwicklung, Doku-Überarbeitung |
| **Claude Code (Fable 5.1)** | Anthropic | `claude-fable-5-1` | 2026-10 (Leitlinien-Resync S3-LL 5.1 / Onkopedia NSCLC 04-2025 + SCLC 08-2026 mit drei Read-only-Recherche-Agenten; Terminologie-Verifikation aller Codings gegen den MII TermServ; Abgleich zweier Excel-Erhebungen; Phase `primarycare`; 61 neue Elemente; Doku/Audit-Log) | Recherche, Code-Verifikation, YAML-Generierung, Skript-/Doku-Entwicklung |
| **Claude Code (Fable 5.2)** | Anthropic | `claude-fable-5-2` | 2026-11-27 – 2026-12-03 (Umsetzung der Nutzbarkeitsprüfung: generierte Sichten, Skripte und CI, Schema, Lizenz- und Mapping-Prüfung; Quellen-Extraktion Teile 01–06 mit KI-Sub-Agenten und Gegenprüfung; Audit-Log §17, §20) | Recherche, adversariale Gegenprüfung, Skript-/Doku-Entwicklung, Entwürfe von Kandidaten (nicht freigegeben) |
| **Claude Code (Opus 5.5)** | Anthropic | `claude-opus-5-5` | 2026-10-14 (Zweitprüfung der Nachsorge-, Surveillance-, Palliativ- und Hausarzt-Elemente gegen lokal beschaffte Primärquellen mit Multi-Agenten-Workflows: Quellenbeschaffung, 22 Verifizierer-Gruppen, je zwei Skeptiker mit unterschiedlicher Linse, Zusammenführung von Teilkorrekturen; Mapping-Audit gegen MII-KDS-/ISiK-/KBV-/gematik-/mCODE-Pakete; Quellenrecherche Screening-Episode; Release-Vorbereitung 0.2.0-rc.1); 2026-11-25 (Aktualitätsprüfung der Primärquellen und Standards, oBDS-3.1.0-Abgleich, drei neue Quellen mit maschineller Zitatprüfung, Doku-Konsistenzprüfung mit zwei Read-only-Prüfagenten); 2026-12-04 (Quellen-Extraktion ab Teil 07, Gesamtprüfung); 2026-12-20 (Nachprüfung der Nachsorge-Elemente, Merge der PRs #15/#16/#33/#34 in `dev`, Lizenzprüfung der Terminologien mit Gegenprüfung an den Primärquellen und Umsetzung in 46 Elementen, `NOTICE.md`, README, DISCLAIMER, Generatoren, Glossar, `.zenodo.json`; LOINC-Namen in `docs/reviews/` und `docs/screening/`; Korrektur von 12 Codes im Glossar; Audit-Log §19, §22) | Recherche, adversariale Verifikation, YAML-Korrekturen, Skript-/Doku-Entwicklung |
| **Claude Code (Opus 5.6)** | Anthropic | `claude-opus-5-6` | 2026-12-25 (Auswertung der Lungenkrebs-Früherkennungs-Verordnung und der G-BA-Richtlinie, Aufnahme der Phasen `screening` und `initialentry` mit Multi-Agenten-Workflows, Schema 2.1, Release-Vorbereitung 0.3.0-rc.1; Nachprüfung der Quellen und Standard-Mappings; Vorschlag für das Abnahmeverfahren mit Excel-Mappe; Zuordnung der Pfadschritte; Audit-Log §35, §37–§39); 2026-12-26 (Kennzeichnung der Elementdateien und Sichten; Audit-Log §40); 2026-12-26/27 (Diagnostik und Therapie: Auszug, Entwürfe, Gegenprüfung und Aufnahme von 145 Elementen mit Multi-Agenten-Workflows; Audit-Log §41) | Recherche, adversariale Gegenprüfung, YAML-Generierung, Skript-/Doku-Entwicklung |
| **MII TermServ (Ontoserver) + AskMIIAnything MCP-Server v0.9.0** | Medizininformatik-Initiative (kein KI-Modell) | FHIR-Terminologie-API (`$lookup`, `$expand`, mTLS); MCP-Werkzeuge `lookup_code` / `validate_code` / `expand_valueset` | 2026-10, 2026-11, 2026-12 | deterministische Verifikation von SNOMED-CT-/LOINC-/ICD-10-GM-/OPS-/ATC-/ICD-O-3-Codes; KDL 2026-10 und 2026-12 (am 2026-11-25 nicht abrufbar, seit 2026-12-20 wieder als Jahrgang 2025); ICF seit dem URI-Wechsel auf `http://hl7.org/fhir/sid/icf` (2026-12-20) als BfArM-ICF 2005 ohne Anzeigetexte; MedDRA nicht vorhanden. Seit 2026-12-20 Querprüfung an tx.fhir.de (HL7 Deutschland; KDL 2026.0.0, ohne ICF und MedDRA) und Code-Suche an tx.fhir.org (HL7 International; ICF 2017a) (Ergebnisse in `docs/reviews/2026-10-13-terminologie-verifikation.md`) |
| **tx.fhir.de (HL7 Deutschland) und tx.fhir.org (HL7 International)** | HL7 Deutschland bzw. HL7 International (kein KI-Modell) | FHIR-Terminologie-API (`$lookup`, `$validate-code`, `$expand`), öffentlich ohne Zertifikat; tx.fhir.org für die Code-Suche und seit 2026-12-25 für Codes, die tx.fhir.de nicht führt, sowie den Status der SNOMED-CT-Codes | 2026-12 (Querprüfung seit Audit-Log §19; Lizenzprüfung §22: LOINC-Namen, Glossar-Codes) | deterministische Querprüfung von Codes und Anzeigetexten zusätzlich zum MII TermServ; übermittelt werden nur Codes und Suchbegriffe |
| **Integrierter Browser von Claude Code; allgemeine KI-Sub-Agenten** | Anthropic | Modell der Hauptsitzung (Opus 5.5 am 2026-12-20, Opus 5.6 ab 2026-12-25); das Modell der allgemeinen Sub-Agenten ist nicht einzeln erfasst | 2026-12-20 (Lizenzprüfung, Nachprüfung, Zenodo-Recherche); 2026-12-25 (Recherche, Überarbeitung und Gegenprüfung der 63 neuen Elemente); 2026-12-26/27 (Auszug, Entwurf und Gegenprüfung der 145 Elemente) | Lesen von Primärquellen (Lizenztexte, Downloadbedingungen, Detailseiten von LOINC), Recherche und Berichtsentwurf; Ergebnisse von der Hauptsitzung gegengeprüft |
| **Repo-eigene Sub-Agenten** (`.claude/agents/`) | basierend auf Claude | `data-element-analyzer`, `data-element-validator`, `check-duplicate-data-element`, `ai-usage-curator`, `license-privacy-check` (seit 2026-12-21) — siehe [`AGENTS.md`](AGENTS.md); Modell laut Definition `sonnet` (Lauf vom 2026-12-20: Sonnet 5.5, `claude-sonnet-5-5`) | 2026-05 – laufend | Datenelementweise Analyse + Validation + KI-Nutzungs-Pflege |

> **Hinweis zur Modellversionierung:** Die hier aufgeführten Modellkennungen entsprechen
> den zum Nutzungszeitpunkt verfügbaren Cowork-Mode-Modellen. Da Modelle ohne Versionsangabe
> vom Anbieter aktualisiert werden können, wird die jeweils im jeweiligen Lauf eingesetzte
> Version dokumentiert.

> **Nicht eingesetzt (bewusst dokumentiert):** GitHub Copilot, OpenAI ChatGPT, Google
> Gemini sowie andere KI-Codierhilfen wurden im bisherigen Projektverlauf **nicht**
> verwendet.

---

## 4. Menschliche Aufsicht und redaktionelle Verantwortung [EU AI Act §50 Abs. 4 | COPE]

> **Normative Grundlage:** Art. 50 Abs. 4 Unterabs. 2 EU AI Act sieht für KI-erzeugte Texte,
> die zur Information der Öffentlichkeit veröffentlicht werden, eine Ausnahme von der
> Offenlegungspflicht vor, wenn die Inhalte einen menschlichen Überprüfungsprozess durchlaufen
> haben und eine natürliche oder juristische Person die redaktionelle Verantwortung trägt
> (Abs. 2 nimmt nur Hilfsfunktionen für die übliche Bearbeitung aus). Dieser Abschnitt dokumentiert diesen Prozess explizit und
> begründet damit den Anspruch auf die Ausnahmeregelung. Der EU Code of Practice (final, 2026-06-10)
> konkretisiert, dass hierfür ein nachweisbarer dokumentierter Redaktionsworkflow mit
> identifizierbaren Verantwortlichen erforderlich ist — eine bloße Behauptung der Überprüfung
> reicht nicht aus.

Alle in diesem Repository enthaltenen KI-assistierten Artefakte wurden vor Aufnahme
in den Haupt-Branch durch mindestens eine menschliche Person inhaltlich geprüft.
Die redaktionelle Verantwortung liegt bei:

- **Primär verantwortlich:** Marcel Susky (Repository-Maintainer, Forschungsgruppe Digital Health, TU Dresden) — `marcel.susky@tu-dresden.de`
- **Sekundär verantwortlich (Institution):** Forschungsgruppe Digital Health (FGDH), TU Dresden — `digital-health@tu-dresden.de`
- **Klinisches Review (ausstehend, vor produktiver Nutzung):** Klinische Reviewer:innen werden über die in `.github/CODEOWNERS` hinterlegten Rollen pro Phase markiert (siehe `CONTRIBUTING.md` und `docs/howto-add-element.md` §A3).

### Prüfprozess

Der Prüfprozess ist mehrschichtig im Repository operationalisiert:

1. **KI-generierter Entwurf** wird in einer Sitzung mit dem Claude-Modell der jeweils eingesetzten Umgebung (Cowork-Mode oder Claude Code) erstellt und in der Arbeitskopie abgelegt.
2. **Sub-Agent-Disziplin** (siehe [`AGENTS.md`](AGENTS.md)): Eigenständige Änderungen am Datenbestand sind ausgeschlossen — vor jeder Änderung an Schema, YAML, CodeSystems/ValueSets oder Dokumentation ist die explizite Zustimmung der Nutzer:in einzuholen, **datenelementweise** bei inhaltlichen Änderungen.
3. **Schema-Validierung**: `python scripts/validate.py` muss grün laufen, bevor YAML-Änderungen aufgenommen werden (CI-erzwungen).
4. **Audit-Eintrag**: Jede ausgeführte Aktion wird in [`docs/audit-log.md`](docs/audit-log.md) dokumentiert (Element-ID, Änderungstyp, Quelle, Begründung, Datum). Diese Datei ist die operative Evidenz menschlicher Aufsicht (siehe §10).
5. **Iterations-Log**: [`docs/methodology.md`](docs/methodology.md) §7 protokolliert die übergeordneten Entwicklungs-Iterationen.
6. **Glossar-Pflege**: Neu auftretende Akronyme/Skalen/Codes werden in [`GLOSSARY.md`](GLOSSARY.md) aufgenommen (siehe Analyzer-Agent-Workflow Schritt 8).
7. **Doku-Konsistenz**: Vor Beendigung jeder Aufgabe prüfen die Sub-Agenten, ob `README.md`, `docs/methodology.md`, `docs/phases-overview.md` und `docs/audit-log.md` mit dem Ergebnis konsistent sind.
8. **Pull-Request-Template** ([`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md): klinisch/methodische Begründung, LL-Referenz, klinische:r Reviewer:in. Abschnitt „KI-Nutzung“ zur KI-Nutzungs-Disklosure auf PR-Ebene (umgesetzt, siehe §11 Nr. 1).
9. **Drei Beitrags-Spuren** (siehe [`CONTRIBUTING.md`](CONTRIBUTING.md)):
   - **Klinik-Spur** (niederschwellig): Web-Formular auf GitHub Issues — die KI unterstützt das MI-Team bei der Konvertierung in YAML, die klinische Person reviewt den fertigen PR-Diff.
   - **Excel-Spur**: Erhebungs-Mappe (`templates/`); das MI-Team importiert sie per Skript zu YAML-Entwürfen und prüft auf Dubletten.
   - **MI-Spur** (vollständig): YAML + Git + PR; Maintainer prüft KI-assistierte Änderungen vor Merge.
10. **Rechts- und Lizenzfragen:** KI-erstellte Lizenzprüfungen (z. B. `docs/reviews/2026-12-20-lizenzpruefung.md`) sind als solche gekennzeichnet, ersetzen keine Rechtsberatung und werden vor der Umsetzung an den Primärquellen (Lizenztexte, Downloadbedingungen der Rechteinhaber) gegengeprüft; umgesetzt wird nur nach Freigabe der Maintainer:in je Änderung (Audit-Log §22). Offene Rechtsfragen gehen an das Justiziariat.

---

## 5. Maschinenlesbare Kennzeichnung [EU AI Act §50 Abs. 2]

> **Normative Grundlage:** Art. 50 Abs. 2 EU AI Act verlangt, dass KI-generierte Inhalte
> in einem maschinenlesbaren Format markiert und als künstlich erzeugt detektierbar sind.
> Der EU Code of Practice (final, 2026-06-10) empfiehlt eine Multi-Layer-Strategie bestehend aus
> digital signierten Metadaten, unsichtbarem Wasserzeichen und optionalem Fingerprinting.
> Für Quellcode-Repositories ist die Commit-Trailer-Konvention (Linux Kernel, Red Hat, 2025)
> derzeit die etablierteste maschinenlesbare Methode. Der Code of Practice erarbeitet noch
> spezifische Guidance für Software-Code; diese Datei dient als ergänzende menschenlesbare
> Dokumentationsschicht.

### 5.1 Commit-Trailer-Konvention

> **Aktueller Stand (2026-12-20):** Commits mit KI-Anteil tragen den Trailer
> `Co-Authored-By: Claude <Modell> <noreply@anthropic.com>` (Claude Code); das ist seit der
> Entscheidung der Maintainer:in vom 2026-12-20 der Standard (siehe `CONTRIBUTING.md`). Ältere
> Commits tragen `Assisted-by: Claude (Anthropic, <Modell>) <https://claude.ai>` oder keinen
> Trailer. Rückwirkende Annotation per `git notes` bleibt offen (§11).

Beispiel:

```
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
```

KI-Agenten setzen kein `Signed-off-by:`; das zeichnet nur die verantwortliche Person.

**Filterung:** KI-assistierte Commits können gefunden werden mit:

```bash
git log -i --grep="Co-Authored-By: Claude" --grep="Assisted-by:"
```

**`.mailmap` (seit 2026-12-21, Wunsch der Maintainer:in):** ordnet die Co-Autor-Adresse
`noreply@anthropic.com` in `git shortlog` und `git log --use-mailmap` der verantwortlichen
Maintainer:in zu, damit Statistiken nur Personen zählen. Der Trailer in der Commit-Nachricht bleibt
unverändert, die Filterung oben funktioniert weiter. GitHub wertet `.mailmap` nicht aus und zeigt
den Co-Autor weiterhin an.

### 5.2 Dateiebene

Für Nicht-Code-Artefakte (z. B. Markdown, XML, JSON, SVG) wird KI-Nutzung
im Datei-Header dokumentiert, sofern das Dateiformat es erlaubt:

```markdown
<!-- AI-Assisted: Claude (Anthropic), claude-sonnet-4-6, 2026-05-06 -->
```

> **Aktueller Stand (2026-12-26):** Die Kennzeichnung steht dort, wo die Inhalte gelesen oder weitergegeben werden:
>
> - **Elementdateien** (`elements/<phase>/*.yaml`): Die erste Zeile nennt Status und KI-Nutzung, zum Beispiel
>   `# Status: AuthorDraft – ENTWURF, klinisch nicht geprüft · KI-gestützt erstellt · siehe AI_USAGE.md und DISCLAIMER.md`.
>   Sie folgt aus `iso13972_metadata.publication_status`; `scripts/_marking.py` setzt sie, `scripts/validate.py` prüft sie
>   in der CI.
> - **Erzeugte Übersichten** (`docs/phases-overview.md`, `catalog/*.md`): Hinweis am Anfang.
> - **CSV-Dateien** (`catalog/*.csv`): Spalten `publication_status` und `ai_usage` in jeder Zeile.
> - **FHIR Logical Model** (auf Abruf erzeugt): Hinweis in der README und im Logical Model, Kopfzeile in jeder Instanz.
> - **Metadaten** (`CITATION.cff`, `.zenodo.json`) und `DISCLAIMER.md`: Hinweis im Text.
>
> Für die übrigen Markdown-Dateien gilt §2; eine einheitliche Kopfzeile dafür ist in §11 als Verbesserungspunkt aufgeführt.

### 5.3 Repository-Topic

> **Empfohlener Stand:** Das Repository soll das GitHub-Topic `ai-assisted` zur Auffindbarkeit
> und Signalisierung auf Repository-Ebene verwenden. Die Setzung des Topics ist Teil der
> Veröffentlichungs-Checkliste auf der Forschungsgruppe-GitHub-Organisation.

---

## 6. Nicht-Nutzung / Ausschlüsse [CS]

> **Hinweis:** Dieser Abschnitt dient der positiven Abgrenzung: Er dokumentiert explizit,
> welche Artefakte oder Inhaltsbereiche bewusst ohne KI-Werkzeuge erstellt wurden. Dies
> stärkt die Glaubwürdigkeit der Gesamtdokumentation und ist insbesondere für
> qualitätskritische oder haftungsrelevante Inhalte relevant.

Folgende Bereiche unterliegen **bewusst nicht** dem KI-Workflow (entspricht Scope `None`):

- **Klinische Endfreigabe vor produktiver Nutzung** — Übergang von `AuthorDraft` zu `CommitteeDraft` und schließlich `ApprovedForProductionUse` erfolgt ausschließlich durch klinische und medizininformatische Reviewer:innen. KI darf den Status nicht autonom heben.
- **Rechtsverbindliche Konformitätsprüfungen** — die Beurteilung, ob ein Element die Anforderungen von §65c SGB V (oBDS-Krebsregistermeldung), KDL-Pflicht (seit 01.01.2024), MDR/IVDR oder GDPR/DSGVO erfüllt, liegt außerhalb der KI-Verantwortung. Gleiches gilt für Lizenz- und Urheberrechtsfragen der Terminologien und Zitate (SNOMED CT, LOINC, ICD-O-3, ATC, KDL, Leitlinien u. a.): KI-Prüfungen sind Vorarbeit; Entscheidung und Anfragen an Rechteinhaber liegen bei der Maintainer:in bzw. beim Justiziariat (Audit-Log §22.5).
- **Klinische Eignung der Codes** — Existenz und Anzeigetext der Codings sind gegen den MII TermServ und tx.fhir.de geprüft (Ausnahmen: MedDRA führt keiner der Server; ICF am MII TermServ nur als BfArM-ICF 2005 ohne Anzeigetexte, an tx.fhir.de nicht vorhanden, ergänzend an tx.fhir.org als ICF 2017a; die KDL war am 2026-11-25 am MII TermServ nicht abrufbar und liegt dort seit 2026-12-20 wieder als Jahrgang 2025 vor, an tx.fhir.de als KDL 2026.0.0; siehe `GLOSSARY.md` §18). Ob ein Code die klinische Bedeutung des Elements trifft, bleibt dem klinischen Review überlassen.
- **Festlegung des Repository-Förderkennzeichens und der Konsortial-Verantwortlichkeiten** — diese folgen dem MiHUB-Antrag und werden vom Konsortium freigegeben, nicht von der KI.
- **Personenbezogene oder vertrauliche Daten** — keinerlei Eingabe in KI-Werkzeuge.

---

## 7. Einschränkungen und Hinweise [COPE | CS]

> **Normative Grundlage:** COPE verlangt, dass Autoren vollständige Verantwortung für alle
> publizierten Inhalte übernehmen — einschließlich KI-generierter Anteile. KI-Werkzeuge
> können weder Verantwortung tragen noch als Autoren gelistet werden (COPE, ICMJE, WAME,
> übereinstimmend). Dieser Abschnitt macht die Risikowahrnehmung und die ergriffenen
> Gegenmaßnahmen explizit und dient damit der Dokumentation angemessener Sorgfalt.

- KI-Werkzeuge können **halluzinieren** — alle fachlichen Aussagen (klinische Definitionen, Empfehlungsgrade, Score-Cut-offs, Code-Bindings) wurden gegen die in `evidence.guideline_references[]` zitierten Primärquellen gegengelesen. Die Quellenangaben trugen bis 2026-12-21 wörtliche Kurzzitate, die maschinell gegen die Quelltexte geprüft wurden (`docs/audit-log.md` §14.8, §16); seitdem stehen dort nur noch die Fundstellen (`docs/audit-log.md` §25); die klinische Bewertung der Inhalte ist Teil des klinischen Reviews.
- KI-Werkzeuge können **veraltete Informationen** enthalten — inhaltliche Referenzen wurden gegen die jeweils zum Stichtag aktuelle Leitlinien-/Onkopedia-Fassung geprüft (Versionspin in `registry/sources.yaml`, verwiesen über `evidence.guideline_references[].source`).
- KI-Werkzeuge können **Bias** aufweisen — die Quellen-Reihenfolge (national vor international, Leitlinie vor Sekundärliteratur) und die Konsultations-Pflicht der Sub-Agenten reduzieren das Risiko unbeobachteter Schief-Gewichtung.
- Die KI-generierten Inhalte ersetzen **keine** klinische Expertise und **keine** rechtsverbindliche Konformitätsprüfung. Gesetzliche Pflichten (z. B. oBDS-Krebsregistermeldung gem. §65c SGB V, KDL-Pflicht seit 01.01.2024) bleiben in der Verantwortung der einsetzenden Organisation.
- Die Nutzung kommerzieller KI-Dienste (Anthropic Claude über Cowork-Mode und Claude Code, einschließlich integriertem Browser und KI-Sub-Agenten) unterliegt den Nutzungsbedingungen von Anthropic. Keine vertraulichen oder personenbezogenen Daten wurden eingegeben. An die Terminologieserver (MII TermServ, tx.fhir.de, tx.fhir.org) werden nur Codes und Suchbegriffe übermittelt, keine Patientendaten.
- Diese Datei gibt den Stand zum Zeitpunkt der letzten Aktualisierung wieder. Bei wesentlichen Änderungen im KI-Einsatz wird sie aktualisiert.

---

## 8. Rechtliche Grundlagen und Standards [EU AI Act]

> **Hinweis:** Dieser Abschnitt verzeichnet die normativen Quellen, auf die sich diese
> Datei stützt. Er ermöglicht es Dritten, die Ableitung der Dokumentationspflichten
> nachzuvollziehen, und erleichtert die Anpassung der Vorlage bei Änderungen der
> Rechtslage — insbesondere im Hinblick auf den finalen Code of Practice (2026-06-10) und die
> Guidelines der EU-Kommission zu Art. 50 (Stand der Gegenprüfung dieser Datei: §11 Nr. 7).

| Quelle | Relevanz |
|---|---|
| [EU AI Act, Art. 50 (Verordnung (EU) 2024/1689)](https://artificialintelligenceact.eu/article/50/) | Transparenzpflichten für KI-generierte Inhalte (bindend ab 02.08.2026) |
| [EU Code of Practice on Transparency of AI-Generated Content (final, 2026-06-10)](https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content) | Freiwilliges Instrument zu Art. 50 Abs. 2 und 4 |
| [Guidelines der EU-Kommission zu den Transparenzpflichten (Art. 50)](https://digital-strategy.ec.europa.eu/en/policies/guidelines-transparency-ai-generated-content) | Auslegung von Art. 50; Seite zuletzt aktualisiert 2026-12-01 (gelesen 2026-12-20) |
| [COPE: Authorship and AI Tools (2024)](https://publicationethics.org/guidance/cope-position/authorship-and-ai-tools) | Offenlegungspflichten in Forschungspublikationen |
| [ICMJE Recommendations (2026)](https://www.icmje.org/recommendations/) | Autorschaft und Beitragsdokumentation (Fassung Januar 2026 mit Abschnitt zu KI) |
| [Linux Kernel AI Policy (2025)](https://docs.kernel.org/process/coding-assistants.html) | Regeln für KI-Codierhilfen, u. a. kein `Signed-off-by:` durch KI |
| [Red Hat OSS AI Policy (2025)](https://www.redhat.com/en/blog/ai-assisted-development-and-open-source-navigating-legal-issues) | Disclosure-Empfehlungen für Open Source |

---

## 9. Changelog [CS]

> **Hinweis:** Die Versionierung dieser Datei ist selbst Teil der Transparenzpflicht.
> Wesentliche Änderungen im KI-Einsatz — neue Werkzeuge, geänderter Scope, neue
> Verantwortlichkeiten — sollen zeitnah eingetragen werden, um die Nachvollziehbarkeit
> über den Projektverlauf sicherzustellen.

| Datum | Änderung | Bearbeitet von |
|---|---|---|
| 2026-05-06 | Erstmalige inhaltliche Befüllung der Vorlage; vollständige Subsumierung des bisherigen `DISCLAIMER.md` (Datei entfernt); README-Badge auf `AI_USAGE.md` umgelinkt; `ai-usage-curator`-Sub-Agent etabliert | Marcel Susky (Repository-Maintainer) |
| 2026-06-30 | Modell `claude-opus-4-8` ergänzt (§3); Schema-Erweiterung `care_process.data_flows[]`; Excel-Erhebungs-Werkzeuge + Importer; Dubletten-Prüfung + neues Skill `check-duplicate-data-element`; vendor-neutrale Skills-Refaktorierung (`skills/` als SSoT, `.claude`/`.codex`-Symlinks, Copilot-Brücke, `skill-lint`); Go-public-Artefakte (LICENSE/Apache, DISCLAIMER, CITATION, CoC); `dev`/`main`-Branching. Hinweis: eigenständige `DISCLAIMER.md` (Zweckbestimmung/MDR/Haftung) neu angelegt — ergänzt, ersetzt **nicht** diese KI-Disklosure. | Marcel Susky (Repository-Maintainer), KI-assistiert (Opus 4.8) |
| 2026-10-13 | Modell `claude-fable-5-1` ergänzt (§3); MII TermServ + AskMIIAnything-MCP als deterministische Verifikationswerkzeuge aufgenommen (§3); Scope-Erweiterung: Leitlinien-Resync (S3-LL 5.1, Onkopedia), Terminologie-Korrekturen, Excel-Erhebungen (Nachsorge-WG, Allgemeinmedizin), Phase `primarycare`, 61 neue Elemente, `scripts/verify-terminology.py`, `docs/reviews/` (§2). Erratum zum Analyzer-Lauf 2026-05-05 dokumentiert in `docs/audit-log.md` §13.1. | Marcel Susky (Repository-Maintainer), KI-assistiert (Fable 5.1) |
| 2026-10-14 | Modell `claude-opus-5-5` ergänzt (§3); Scope-Erweiterung (§2): Zweitprüfung aller 112 Elemente gegen die Primärquellen mit adversarialer Gegenprüfung (ein Vorschlag wird nur übernommen, wenn ihn keiner von zwei unabhängigen Skeptikern widerlegt; jede Code-Änderung live am MII TermServ geprüft), Korrektur der Standard-Mappings gegen die publizierten Pakete, Konsistenzprüfungen in `validate.py`. Bericht: `docs/reviews/2026-10-14-zweitpruefung.md`, Audit-Log §14. 2026-10-15: Element-Versionierung (zwei unabhängige KI-Prüfer je geänderter Definition), Herkunftsfelder und Zitate je Quellenangabe (KI-extrahiert, maschinell gegen die Quelltexte geprüft), Audit-Log §14.7–14.8. | Marcel Susky (Repository-Maintainer), KI-assistiert (Opus 5.5) |
| 2026-11-25 | Scope-Erweiterung (§3, Opus 5.5): Aktualitätsprüfung der Primärquellen und Standards, Abgleich mit oBDS 3.1.0 und drei neuen Quellen (S3-LL Supportive Therapie 2.1, G-BA KFE-RL, STIKO 2026; Zitate maschinell gegen die Quelltexte geprüft), Doku-Konsistenzprüfung mit zwei Read-only-Prüfagenten; jede inhaltliche Element-Änderung datenelementweise freigegeben. Faktenkorrekturen in dieser Datei (Beitrags-Spuren, Sub-Agenten, Terminologie-Status, PR-Template). Audit-Log §16. | Marcel Susky (Repository-Maintainer), KI-assistiert (Opus 5.5) |
| 2026-12-20 | Nachtrag (Curator-Lauf) für 2026-11-27 bis 2026-12-20: Modell `claude-fable-5-2` (Nutzbarkeitsprüfung, Quellen-Extraktion Teile 01–06) und erweiterter Einsatz von Opus 5.5 (Quellen-Extraktion, Nachsorge-Nachprüfung, Lizenzprüfung, Glossar-Codes; Audit-Log §17, §19, §20, §22) in §3; tx.fhir.de/tx.fhir.org, integrierter Browser und allgemeine Sub-Agenten als Werkzeuge in §3; §2: Quellen-Extraktion und Lizenzprüfung als Artefakte, Liste der generierten Sichten angeglichen; §4: Ausnahme Art. 50 Abs. 4 statt Abs. 2 berichtigt, Prüfpunkt Rechts- und Lizenzfragen; §5.1: Trailer `Co-Authored-By: Claude …` als Standard; §6/§7: Terminologieserver, Lizenz-Abgrenzung; §8: finaler Code of Practice, Guidelines, ICMJE 2026. Audit-Log §23. | Marcel Susky (Repository-Maintainer), KI-assistiert (Opus 5.5; Curator-Vorschläge: Sonnet 5.5) |
| 2026-12-25 | Modell `claude-opus-5-6` ergänzt (§3); §2: 63 Datenelemente der Phasen `screening` und `initialentry` als Artefakt. Faktennachtrag im Rahmen der Doku-Konsistenz, ohne eigenen Curator-Lauf. Audit-Log §35. | Marcel Susky (Repository-Maintainer), KI-assistiert (Opus 5.6) |
| 2026-12-26 | §5.2: Kennzeichnung auf Dateiebene umgesetzt (Kopfzeile je Elementdatei, Hinweis in den erzeugten Übersichten, Spalten `publication_status` und `ai_usage` in den CSV-Dateien, FHIR Logical Model, Zitier- und Zenodo-Metadaten); §3: Einsatz von Opus 5.6 am 2026-12-25 vervollständigt (Audit-Log §37–§39) und um den 2026-12-26 ergänzt; §11 Nr. 4 angepasst. Auf Weisung der Maintainer:in, Audit-Log §40. | Marcel Susky (Repository-Maintainer), KI-assistiert (Opus 5.6) |
| 2026-12-27 | §2: 145 Datenelemente der Phasen `diagnostics`, `treatment` und `palliative` als Artefakt; §3: Einsatz von Opus 5.6 ergänzt. Faktennachtrag im Rahmen der Doku-Konsistenz, ohne eigenen Curator-Lauf. Audit-Log §41. | Marcel Susky (Repository-Maintainer), KI-assistiert (Opus 5.6) |

---

## 10. Verhältnis zu `docs/audit-log.md`

`docs/audit-log.md` dokumentiert **inhaltliche Quellen-Verifikation pro Datenelement** sowie das **Iterations-Protokoll der ausgeführten Pflege-Aktionen** (Belegtext-Zitate, Korrektur-Iterationen, Validator-/Analyzer-/Curator-Lauf-Ergebnisse). Es erfüllt damit eine **andere Funktion** als die hier vorliegende KI-Nutzungs-Disklosure und bleibt parallel geführt:

| Aspekt | `AI_USAGE.md` | `docs/audit-log.md` |
|---|---|---|
| Ebene | Repository-weit, Werkzeug- und Verantwortungs-Doku | Element-/Iterations-spezifisch, Inhalts- und Prozess-Audit |
| Adressat | Beitragende, Reviewer, Aufsichtsbehörden, Öffentlichkeit | Reviewer:innen, Maintainer:innen — operative Arbeitsebene |
| Aktualisierungsanlass | Werkzeug-/Scope-/Verantwortungs-Änderung | Jede inhaltliche Änderung an einem Datenelement / jeder Sub-Agenten-Lauf |
| Zuständiger Sub-Agent | `ai-usage-curator` | `data-element-analyzer`, `data-element-validator`, `ai-usage-curator` (jeweils für ihre Lauf-Spuren) |
| EU-AI-Act-Bezug | direkt (Art. 50) | indirekt (operativer Nachweis menschlicher Aufsicht gemäß §4) |

---

## 11. Offene Punkte (Verbesserungs- / Umsetzungs-Backlog)

Die folgenden Punkte sind **noch nicht umgesetzt** und werden im Laufe der weiteren Repository-Pflege adressiert:

| # | Maßnahme | Begründung | Priorität |
|---|---|---|---|
| 1 | ~~`.github/PULL_REQUEST_TEMPLATE.md` um KI-Disclosure-Feld erweitern~~ — **erledigt** (Abschnitt „KI-Nutzung“ im PR-Template) | Macht KI-Anteil pro PR sichtbar; harmonisiert mit Commit-Trailer | hoch |
| 2 | ~~Commit-Trailer-Konvention in CONTRIBUTING.md aufnehmen~~ — **erledigt 2026-12-20** (`Co-Authored-By: Claude …`, siehe §5.1) | Maschinenlesbare Markierung | hoch |
| 3 | GitHub-Repository-Topic `ai-assisted` setzen (Veröffentlichungs-Checkliste FGDH) | Erkennbarkeit auf Repo-Ebene | mittel |
| 4 | Datei-Header-Konvention `<!-- AI-Assisted: ... -->` für die übrigen Markdown-Dateien definieren (Elementdateien und erzeugte Sichten: **erledigt 2026-12-26**, §5.2) | Einheitliche Datei-Ebene-Markierung | niedrig |
| 5 | Rückwirkende `git notes`-Annotation für bisherige Commits prüfen | Vollständige historische Disclosure | niedrig |
| 6 | Klinisches Review-Board konstituieren und in CODEOWNERS pflegen | Voraussetzung für Statuswechsel `AuthorDraft → CommitteeDraft → ApprovedForProductionUse` | hoch (außerhalb KI-Disclosure, hier nur erwähnt, da §6 darauf verweist) |
| 7 | Finaler Code of Practice (2026-06-10) und Guidelines der Kommission zu Art. 50 liegen vor: Datei im Ganzen dagegen prüfen (u. a. Mehrschicht-Markierung für Quellcode); die Zuordnung der Ausnahme zu Abs. 4 ist am 2026-12-20 berichtigt | Compliance-Fortschreibung | hoch |
| 8 | Modell der allgemeinen Sub-Agenten künftig je Lauf im Audit-Log festhalten | Vollständige Werkzeugangabe nach COPE | niedrig |

---

*Diese Datei ist Teil der Community-Health-Dokumentation dieses Repositories.*
*Für Fragen zur KI-Nutzung: `marcel.susky@tu-dresden.de` oder `digital-health@tu-dresden.de`*
