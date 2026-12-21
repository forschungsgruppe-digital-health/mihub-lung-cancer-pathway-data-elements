# Datenschutz, Pflege und Verbindlichkeit (Paket 10) — Vorschlag (2026-11-28)

> **Momentaufnahme (datiert, unveränderlich).** Auftrag der Maintainer:in (2026-11-28) zu diesem Paket der Nutzbarkeitsprüfung vom 2026-11-27: „Vorschlag zur Verbesserung erarbeiten“.
>
> **Stand:** Branch `feat/source-check-2026-11-25`, Commit `fda8c99`, dazu der nicht eingecheckte Arbeitsstand vom 2026-11-28. Angaben `Datei:Zeile` gelten für `fda8c99`.
>
> **KI-Unterstützung:** Claude Code (Fable 5.2) mit KI-Sub-Agenten: je Paket ein Agent für Recherche und Entwurf, ein zweiter für die Gegenprüfung aller Angaben. Keine Person hat die Inhalte bisher geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Status:** Vorschlag. Nichts davon ist umgesetzt, soweit nicht ausdrücklich vermerkt. Umsetzung nur mit Freigabe der Maintainer:in, inhaltliche Änderungen datenelementweise (AGENTS.md Regel 1). Rechtliche Einordnungen sind keine Rechtsberatung.

## Kurzfassung

**Lage.** Paket 10 der Nutzbarkeitsprüfung hat vier Befunde (2 mittel, 2 niedrig): (a) Der Katalog kennzeichnet nicht, welche Elemente datenschutzrechtlich heikel sind. (b) Neun Elemente erfassen Daten über Dritte, ohne darauf hinzuweisen. (c) `next_revision_date` ist in 112 von 112 Elementen leer. (d) `DISCLAIMER.md` ist ein Entwurf ohne Freigabe, das Repo ist aber öffentlich.

**Vorschlag in acht Schritten.** Aufwand: S = bis etwa ein halber Tag, M = ein bis drei Tage, L = mehr als drei Tage (Schätzung des Agenten).

| Nr. | Was | Datei | Aufwand | Zustimmung je Datenelement |
| --- | --- | --- | --- | --- |
| 1 | `DISCLAIMER.md` mit der Punkteliste aus 5.1 an Justiziariat und DSB geben; bis zur Freigabe Entwurfsvermerk im README-Kasten; Checkliste berichtigen | `README.md:17`, `:19`; `docs/go-public-checklist.md:3`, `:8`; nach der Freigabe `DISCLAIMER.md:1–12` | S im Repo; Dauer der Freigabe unbekannt | nein |
| 2 | Aussage berichtigen, sensible Inhalte seien in `issues` markiert (Wortlaut in 2.10) | `docs/methodology.md:139`, `:185` | S | nein |
| 3 | Einstufung aller 112 Elemente (2.7) als datierte Übersicht ablegen, noch ohne Schemafeld | neu: `docs/reviews/2026-11-28-datenschutz-einstufung.md` (Name ist ein Vorschlag) | S | nein |
| 4 | Satz zu Daten Dritter in `constraints_de` ergänzen: zuerst 4 Elemente, 5 weitere nach Klinik-Votum (Wortlaut in 3.2) | 9 × `elements/**/*.yaml`; danach `catalog/*` und `docs/phases-overview.md` neu erzeugen | S | ja |
| 5 | Prüfregel „Anlass oder 12 Monate“ festhalten; README-Abschnitt „Pflege und Laufzeit“ (Text in 4.3) | `docs/github-workflow.md`, `docs/howto-add-element.md`, `docs/methodology.md`, `README.md` | S | nein; Zusage vorher mit der Projektleitung abstimmen |
| 6 | `next_revision_date` beim Release setzen (ein Skript schlägt die Werte vor); Warnung bei überfälligen Terminen | 112 × `elements/**/*.yaml`; `scripts/validate.py` | S–M | Entscheidung der Maintainer:in: je Element oder Sammelfreigabe als Metadaten-Änderung |
| 7 | Feld `privacy` einführen (Entwurf in 2.9); 40 markierte Elemente einzeln freigeben, 72 unmarkierte als Block | `schemas/data-element.schema.json`, `schemas/TEMPLATE.element.yaml`, `docs/howto-add-element.md`, `GLOSSARY.md`, 112 × `elements/**/*.yaml` | Schema S; Freigaben M–L (Klinik, DSB) | ja |
| 8 | Sichten um `privacy` und die abgeleiteten Merkmale erweitern; Nachweis führen | `scripts/build-catalog.py`, `catalog/*`, `docs/phases-overview.md`, `docs/audit-log.md`, `CHANGELOG.md`, `README.md` | S–M | nein |

**Erster Schritt diese Woche:** Schritt 1. Die Vorlage an Justiziariat und DSB abschicken, weil die Dauer der Prüfung unbekannt ist und das Repo schon öffentlich ist. Dazu E7 entscheiden.

**Bereits umgesetzt (2026-11-28), im Arbeitsstand geprüft, nicht eingecheckt:** Aus diesem Paket nichts. Das Schema kennt kein Feld `privacy`, `next_revision_date` ist in 112/112 Elementen leer, `README.md:17`, `docs/methodology.md:139` und `docs/go-public-checklist.md` sind unverändert, `scripts/validate.py` hat keine Warnstufe. Aus Paket 7: § 8 von `DISCLAIMER.md` ist in beiden Sprachfassungen erweitert (Punkt 12 in 5.1); die Freigabe steht aus. Die CSV ist umgebaut (33 statt 25 Spalten), hat aber keine Spalte für `privacy` oder `next_revision_date`.

**Nicht bekannt oder nicht bestätigt:**

- Wie lange Justiziariat und DSB prüfen und was sie ändern. Der Agent kann die Freigabe nicht einholen.
- Ob die Einstufung der 112 Elemente fachlich trägt. Sie beruht auf dem Wortlaut der Elemente und ist weder klinisch noch datenschutzrechtlich geprüft. Die Gegenprüfung hat 90 der 112 Elemente gegen die Einstufung gelesen.
- Welche DSFA-Liste für öffentliche Stellen in Sachsen gilt; ob es Endfassungen der EDPB-Vorlage zur DSFA und der EDPB-Leitlinien 01/2025 gibt. Der Normtext von ISO 25237, Landesrecht und Gendiagnostikgesetz wurden nicht gelesen.
- Ob die zweite Fördertranche (nach 2028-03-31) bewilligt ist.
- OPS 2027 (Stichtag 2027-01-01) und die Gültigkeitsdaten der Leitlinien stammen aus dem Repo und sind extern nicht bestätigt.
- Für 58 Elemente fehlen `data_flows`, darunter 17 der 25 Elemente mit besonderem Inhalt.

**Entscheidungen der Maintainer:in** (voller Wortlaut in Abschnitt 6):

| Nr. | Frage | Optionen | Empfehlung |
| --- | --- | --- | --- |
| E1 | Feld `privacy` einführen? | (a) Schemafeld mit vier Merkmalen; (b) nur eine Liste in `docs/`; (c) Stellungnahme der oder des DSB abwarten | (a) in zwei Stufen: jetzt Schritte 2 und 3, das Schemafeld nach Sichtung der 40 markierten Elemente durch Klinik und DSB |
| E2 | Werteliste `sensitivity` | (a) sechs Werte; (b) zusätzlich „Befundmitteilung/Prognose“; (c) zusätzlich „Lebensstil/Sucht“ | (a) |
| E3 | Freigabeweg für die 112 Einstufungen | (a) alle einzeln; (b) 40 markierte einzeln, 72 unmarkierte als Block; (c) alle als Block | (b) |
| E4 | Sätze zu Daten Dritter | (a) alle neun; (b) zuerst vier, die übrigen nach Klinik-Votum; (c) erst mit dem Feld `privacy` | (b) |
| E5 | Prüffrist | 6, 12 oder 24 Monate; Termin je Release oder je Element | 12 Monate, Termin je Release, frühere Stichtage aus Issue #22 |
| E6 | Laufzeit und Zusage im README | (a) 2029-12-31 und erste Tranche bis 2028-03-31; (b) nur 2029-12-31; (c) kein Datum | (a); Zusage vorher mit der Projektleitung abstimmen |
| E7 | Release `v0.2.0-rc.1` und DISCLAIMER | (a) Release mit gekennzeichnetem Entwurf; (b) Release erst nach Freigabe | (a); Vorlage an Justiziariat und DSB sofort |
| E8 | Wer bestätigt `privacy` als `geprueft`? | Rollen benennen (Klinik je Phase; DSB welcher Einrichtung) | zusammen mit Issue #26 klären |

## 0 Überblick über die vier Befunde

Grundlage ist der Prüfbericht vom 2026-11-27, Paket 10 (4 Befunde: 2 mittel, 2 niedrig). Der Katalog hat 112 Elemente. Die Einstufungen in diesem Dokument sind eine Planungshilfe. Die rechtliche Bewertung liegt bei der oder dem Datenschutzbeauftragten (DSB) und beim Justiziariat der Stelle, die Daten verarbeitet. Ein zweiter KI-Agent hat am 2026-11-28 die Quellen erneut geöffnet und die Zählungen mit eigenem Skript wiederholt; was er geändert hat, steht in Abschnitt 8. Was bei der Aufbereitung für das Repo angepasst wurde, steht in Abschnitt 9.

| Teil | Befund | Vorschlag in einem Satz | Aufwand | Wer entscheidet |
| --- | --- | --- | --- | --- |
| (a) | Keine Datenschutz-Kennzeichnung | Optionales Feld `privacy` mit vier Merkmalen; Vorschlag für alle 112 Elemente liegt vor (40 mit Markierung, 72 ohne). | Schema und Sichten S–M; Freigabe der 112 Vorschläge M–L | Maintainer:in, Klinik, DSB |
| (b) | Daten über Dritte nicht erkennbar | 9 Elemente erhalten einen Satz in `constraints_de`; Wortlaut liegt vor. | S | Maintainer:in, je Element |
| (c) | `next_revision_date` leer (112/112) | Prüfregel „Anlass oder 12 Monate“, Termin setzt die Maintainer:in beim Release; README-Abschnitt „Pflege und Laufzeit“. | S–M | Maintainer:in |
| (d) | DISCLAIMER ist Entwurf | Liste mit 17 offenen Punkten; Vorlage an Justiziariat und DSB; Zwischenlösung im README. | S im Repo; Dauer der Freigabe unbekannt | Maintainer:in, Justiziariat, DSB |

Aufwand: S = bis etwa ein halber Tag, M = ein bis drei Tage, L = mehr als drei Tage. Die Werte sind Schätzungen des Agenten.

Drei Ergebnisse, die über den Prüfbericht hinausgehen:

1. Von den 25 Elementen mit besonderem Inhalt haben 17 keine Angabe zu Datenflüssen (`care_process.data_flows`), darunter 11 Palliativ-Elemente. Wer eine DSFA plant, erfährt aus dem Katalog also gerade bei den heikelsten Elementen nicht, in welches System die Daten gehen.
2. Das MII-Profil `PatientPseudonymisiert`, auf das `patientName` und `patientContactMasterData` verweisen, prüft die Pseudonymisierung nicht. Der Implementation Guide sagt das ausdrücklich (Quelle Q7). Der Verweis im Element darf nicht als Zusage gelesen werden.
3. `docs/go-public-checklist.md:3` nennt das Repo „derzeit privat“. Es ist öffentlich (`gh repo view`: `PUBLIC`, 2026-11-28). Der als Blocker markierte Punkt „DISCLAIMER freigegeben“ (`:8`) ist offen geblieben.

## 1 Quellen und ihr Stand

Alle Quellen wurden am 2026-11-28 abgerufen. Die Gegenprüfung hat sie am selben Tag erneut geöffnet; Q16 bis Q19 hat sie ergänzt. „Gelesen“ heißt: Der Agent hat den Text selbst geöffnet. Wörtliche Zitate sind vermieden; die Aussagen sind sinngemäß wiedergegeben.

| Nr. | Quelle | Fassung | Was gelesen wurde | Adresse |
| --- | --- | --- | --- | --- |
| Q1 | Verordnung (EU) 2016/679 (DSGVO), deutsch | ABl. L 119 vom 2016-05-04 (Ursprungsfassung; Berichtigungen nicht geprüft) | Art. 4 Nr. 1, 5, 11, 13, 15; Art. 9; Art. 13; Art. 14; Art. 35; Art. 89; Erwägungsgründe 26, 35, 51, 75, 91 | https://eur-lex.europa.eu/eli/reg/2016/679/oj (antwortete auf den automatischen Abruf mit HTTP 202 ohne Inhalt); Text gelesen über das Amt für Veröffentlichungen: http://publications.europa.eu/resource/celex/32016R0679 (liefert den deutschen Text nur mit den Kopfzeilen `Accept: application/xhtml+xml` und `Accept-Language: deu`, sonst HTTP 404) |
| Q2 | DSK, Liste der Verarbeitungstätigkeiten, für die eine DSFA durchzuführen ist („Muss-Liste“) | Version 1.1 vom 2018-10-17, ersetzt die Liste vom 2018-07-18 | alle 5 Seiten, 17 Einträge | https://www.datenschutzkonferenz-online.de/media/ah/20181017_ah_DSK_DSFA_Muss-Liste_Version_1.1_Deutsch.pdf |
| Q3 | Artikel-29-Datenschutzgruppe, Leitlinien zur DSFA, WP 248 rev.01 | angenommen 2017-04-04, zuletzt überarbeitet 2017-10-04 (englisch) | Abschnitt III.B, Kriterien 4 und 7, Zwei-Kriterien-Regel | https://ec.europa.eu/newsroom/just/document.cfm?doc_id=47711 |
| Q4 | Sächsischer Datenschutzbeauftragter, Liste nach Art. 35 Abs. 4 DSGVO | Stand 2018-06-06 | S. 1–4 | https://www.datenschutz.sachsen.de/download/Datenschutz-Folgenabschaetzung_Ergaenzung_Liste_V1_20180606.pdf |
| Q5 | TMF, Leitfaden zum Datenschutz in medizinischen Forschungsprojekten (TMF-Schriftenreihe Band 11) | 1. Auflage 2014-09 (laut Produktseite; das Impressum der PDF nennt © 2015), DOI 10.32745/9783954662951; kein Hinweis auf eine Neuauflage auf der Produktseite | Kap. 5.1 (S. 64–65), Kap. 6.7.2.2 (S. 174–175), Kap. 6.7.2.4 (S. 176) | https://www.tmf-ev.de/sites/default/files/2023-10/tmf-schriftenreihe-band-11-leitfaden-zum-datenschutz-in-medizinischen-forschungsprojekten.pdf ; Produktseite https://tmf-ev.de/unsere-arbeit/produkte/leitfaden-zum-datenschutz-medizinischen-forschungsprojekten |
| Q6 | MII, Mustertext Patienteneinwilligung (Broad Consent) | v1.6d vom 2020-04-16 (von der DSK geprüft, Einverständnis 2020-04-15); v1.7.2 vom 2021-03-16 (laut MII-Seite vom Nationalen Steuerungsgremium freigegeben, nicht mit weiteren Stellen abgestimmt) | Versionsliste der MII-Seite; Text v1.7.2, Abschnitte 1.3 und 1.4 | https://www.medizininformatik-initiative.de/de/mustertext-zur-patienteneinwilligung ; Text v1.7.2 gelesen in der Kopie https://www.netzwerk-universitaetsmedizin.de/media/20_projekte/gbn/02_Biobanking/IT/MII_AG-Consent_Einheitlicher-Mustertext_v1.7.2.pdf |
| Q7 | MII-Kerndatensatz, Modul Person, Profil `PatientPseudonymisiert` | Repo `kerndatensatzmodul-person`, Branch `master`, Commit `c0c0acbf60` (2026-01-08); letztes Release v2025.0.1 (2025-10-08) | Profil (FSH) und IG-Seite 2025.x-DE | https://github.com/medizininformatik-initiative/kerndatensatzmodul-person/blob/master/implementation-guides/ImplementationGuide-2025.x-DE/MIIIGModulPerson/TechnischeImplementierung/FHIR-Profile/PseudonymisiertePatientinPatient.page.md |
| Q8 | MII, Implementation Guide „Pseudonymization Interface“ | 2026.1.0, „Active as of 2026-07-24“; die Seite ist als CI-Build gekennzeichnet, ein förmlicher Release-Stand ist nicht bestätigt | Startseite und Seite „Funktionen“ | https://medizininformatik-initiative.github.io/mii-interface-module-pseudonymization/ |
| Q9 | HL7 FHIR R4 (4.0.1), Security Labels | R4; R5 (5.0.0) ist veröffentlicht, das Repo arbeitet mit R4 | Seite „Security Labels“; Wertemenge `InformationSensitivityPolicy`; Codesystem `v3-Confidentiality` | https://hl7.org/fhir/R4/security-labels.html ; https://hl7.org/fhir/R4/v3/InformationSensitivityPolicy/vs.html ; https://hl7.org/fhir/R4/v3/Confidentiality/cs.html |
| Q10 | HL7 FHIR R4, Ressourcen | R4 | `QuestionnaireResponse` (subject, author, source); `Observation` (subject, focus); `RelatedPerson` | https://hl7.org/fhir/R4/questionnaireresponse.html ; https://hl7.org/fhir/R4/observation.html ; https://hl7.org/fhir/R4/relatedperson.html |
| Q11 | ISO 25237 Health informatics — Pseudonymization | ISO 25237:2017; Revision läuft: DIN nennt den Entwurf „ISO/DIS 25237:2026; prEN ISO 25237:2026“, Projektbeginn 2023-08-23, Entwurf 2026-06 | nur die DIN-Projektseite; die ISO-Seiten antworteten mit HTTP 403; der Normtext wurde nicht gelesen | https://din.de/en/getting-involved/standards-committees/nagesutech/projects/wdc-proj:din21:372254092 |
| Q12 | TU Dresden, Projektseite MiHUB | letzte Änderung der Seite 2026-09-30 | Laufzeit, Förderkennzeichen | https://tu-dresden.de/med/mf/imb/forschung/forschungsprojekte/mihub |
| Q13 | Zenodo, General Policies | v1.0 (ohne Datum) | Aufbewahrung, Rücknahme, Nachfolgeregelung | https://about.zenodo.org/policies/ |
| Q14 | Verordnung (EU) 2017/745 (MDR), deutsch | ABl.-Fassung (Berichtigungen und Änderungen nicht geprüft) | Art. 2 Nr. 1 und Nr. 12 | https://eur-lex.europa.eu/eli/reg/2017/745/oj ; Text gelesen über http://publications.europa.eu/resource/celex/32017R0745 (Kopfzeilen wie bei Q1) |
| Q15 | Leitlinienprogramm Onkologie, Seiten S3-LL Lungenkarzinom und Palliativmedizin | Seitenkopf „Version 5, 2026“ bzw. „Version 3“ | Suche nach Gültigkeitsdauer oder nächstem Aktualisierungstermin: auf beiden Seiten keine Angabe (die Gültigkeit steht im Repo, siehe 4.1) | https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom ; https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin |
| Q16 | EDPB, Meldung zur DSFA-Vorlage („EDPB adopts DPIA template“) | 2026-04-14 | Vorlage mit Erläuterung angenommen; öffentliche Konsultation bis 2026-06-09; eine Endfassung nennt die Seite nicht | https://www.edpb.europa.eu/news/news/2026/enhancing-compliance-and-consistency-edpb-adopts-dpia-template_en |
| Q17 | EDPB, Konsultationsseite „Guidelines 01/2025 on Pseudonymisation“ | Fassung v1; Rückmeldefrist 2025-01-17 bis 2025-03-14 | gelistet ist nur die Konsultationsfassung | https://www.edpb.europa.eu/our-work-tools/documents/public-consultations/2025/guidelines-012025-pseudonymisation_en |
| Q18 | Europäisches Parlament, Legislative Train, „Digital Omnibus Regulation Proposal“ | Stand der Seite 2026-10-25 | Vorschlag COM(2025) 837 vom 2025-11-19; Verhandlungsmandat des Rates 2026-10-21; kein Standpunkt des Parlaments verzeichnet; nicht verabschiedet | https://www.europarl.europa.eu/legislative-train/theme-a-new-plan-for-europe-s-sustainable-prosperity-and-competitiveness/file-digital-package |
| Q19 | Plattform § 65c, Seite „XML-Schnittstelle“ des oBDS | Version 3.1.0, veröffentlicht 2026-10-14 | Die Landeskrebsregister planen die Annahme ab 2027-04-01 | https://www.basisdatensatz.de/xml |

Nicht oder nur zum Teil bestätigt (nur Suchtreffer, Seite nicht abrufbar oder Text nicht gelesen):

- **ISO 25237:** Begriffe und Kategorien der Norm (direkte und indirekte Identifikatoren) sind hier nicht zitiert, weil der Normtext nicht vorlag. Die Einteilung „direkt/indirekt“ stützt sich stattdessen auf Q1 (Art. 4 Nr. 1, Erwägungsgrund 26).
- **EDPB:** Die Gegenprüfung konnte zwei Seiten öffnen. Der EDPB hat am 2026-04-14 eine DSFA-Vorlage mit Erläuterung angenommen und bis 2026-06-09 zur Konsultation gestellt (Q16). Die Leitlinien 01/2025 zur Pseudonymisierung standen vom 2025-01-17 bis 2025-03-14 zur Konsultation (Q17). Ob es von beiden eine Endfassung gibt, ist nicht bestätigt. Die Vorlage und der Leitlinientext wurden nicht gelesen. Die Themenseite des EDPB zur DSFA antwortete mit HTTP 404.
- **„Digital Omnibus“** (Vorschlag der Kommission vom 2025-11-19, COM(2025) 837; sieht laut Q18 unter anderem DSFA-Listen des EDPB vor): nicht verabschiedet. Laut Q18 (Stand 2026-10-25) hat der Rat am 2026-10-21 sein Verhandlungsmandat beschlossen; ein Standpunkt des Parlaments ist dort nicht verzeichnet. Der Vorschlagstext wurde nicht gelesen.
- **Geltungsbereich der DSK-Liste:** Die Liste Q2 wird von Landesbehörden als Liste für den nicht-öffentlichen Bereich geführt (Suchtreffer). Im DSK-PDF selbst steht das nicht. TU Dresden und ein Universitätsklinikum sind öffentliche Stellen. Welche Liste der sächsischen Aufsichtsbehörde für sie heute gilt, ist nicht bestätigt; Q4 hat den Stand 2018-06-06. Auch eine Websuche der Gegenprüfung fand keine endgültige sächsische Liste für öffentliche Stellen.
- **US-Recht (HIPAA Safe Harbor)** als Liste von Identifikatoren: Seite nicht abrufbar, daher nicht herangezogen.
- **Landesrecht** (z. B. sächsisches Datenschutz- und Krankenhausrecht, Regeln zur Forschung mit Patientendaten) und das Gendiagnostikgesetz wurden nicht geprüft.
- **OPS 2027:** Der Stichtag 2027-01-01 stammt aus dem Repo (`docs/audit-log.md` §16.6 Nr. 6, Issue #22). Die Seite des BfArM war beim Abruf der Gegenprüfung nicht erreichbar; extern nicht bestätigt.
- **AWMF-Register:** Die Detailseiten zu 020-007OL, 128-001OL und 076-006 lieferten beim automatischen Abruf keinen Inhalt. Die Gültigkeitsdaten der Leitlinien in 4.1 stammen aus dem Repo und sind extern nicht bestätigt.

## 2 (a) Datenschutz-Kennzeichnung

### 2.1 Warum ein Ja/Nein-Feld nicht hilft

Fast alle Angaben im Katalog sind Aussagen über Patient:innen in Behandlung und damit nach Lesart des Agenten Gesundheitsdaten nach Art. 9 Abs. 1 DSGVO (Q1, Art. 4 Nr. 15 und Erwägungsgrund 35; die rechtliche Einordnung trifft die oder der DSB). Ausnahmen sind Angaben über Behandelnde (3 Elemente) und Stammdaten, die erst im Behandlungskontext auf die Gesundheit schließen lassen. Ein Feld „besondere Kategorie ja/nein“ hätte also fast überall den Wert „ja“ und würde nichts unterscheiden. Für ein Datenschutzkonzept, eine DSFA oder einen Ethikantrag sind vier andere Fragen wichtig:

1. Über wen sagt der Wert etwas aus?
2. Wie stark identifiziert der Wert?
3. Enthält der Wert etwas, das über „Gesundheitsdatum“ hinaus besonders schutzbedürftig ist?
4. Lässt sich der Inhalt durch eine Wertemenge begrenzen?

### 2.2 Vorschlag: ein Feld `privacy` mit vier Merkmalen

| Merkmal | Werte | Bedeutung | Gestützt auf | Folge für Datenschutzkonzept, DSFA, Ethikantrag |
| --- | --- | --- | --- | --- |
| `data_subject` | `patient` | Aussage über die Patient:in | Q1 Art. 4 Nr. 1 | Normalfall |
| | `angehoerige` | Aussage über An- und Zugehörige oder Bevollmächtigte | Q1 Art. 4 Nr. 1, Art. 13, Art. 14; Q5 Kap. 6.7.2.2 Nr. 3 fragt ausdrücklich, ob Angaben über Angehörige erfasst werden; Q10 kennt dafür `RelatedPerson` | eigene Information, eigene Rechtsgrundlage, eigene Betroffenenrechte; im Ethikantrag eigene Personengruppe |
| | `leistungserbringer` | namentlich benannte Behandelnde oder Einrichtungen | Q1 Art. 4 Nr. 1 | nur dienstliche Angaben; Verweis auf ein Verzeichnis; nicht in den Forschungsexport |
| `identifiability` | `direkt` | identifiziert für sich allein: Name, Anschrift, Telefon, E-Mail | Q1 Art. 4 Nr. 1 („direkt oder indirekt“); Q6 Abschnitt 1.3 (Name, Geburtsdatum, Anschrift werden durch einen Code ersetzt); Q5 Kap. 5.1 (identifizierende Daten getrennt von medizinischen Daten) | getrennt speichern, vor Sekundärnutzung ersetzen oder weglassen |
| | `indirekt` | demografisches oder soziodemografisches Merkmal, das mit Zusatzwissen zur Identifizierung beiträgt | Q1 Erwägungsgrund 26 (Aussondern); Q5 Kap. 6.7.2.2 Nr. 3 und 5 (soziodemografische Daten erhöhen das Reidentifizierungsrisiko); Q7 (Geburtsdatum auf Quartal und Jahr, Postleitzahl auf zwei Stellen vergröbern; das Geschlecht lässt Q7 dagegen ohne Einschränkung zu, siehe 2.8) | vergröbern; Kombinationen prüfen |
| | `standard` | klinisches Inhaltsdatum ohne besondere Identifizierungswirkung | – | bleibt personenbezogen; pseudonymisierte Daten bleiben personenbezogen (Q1 Erwägungsgrund 26) |
| `sensitivity` (Liste, darf leer sein) | `psychisch` | psychische Belastung, Angst, Depression, psychoonkologischer Bedarf | Q5 Kap. 6.7.2.2 Nr. 1 (psychiatrische Erkrankungen gelten als stigmatisierend); Q9 Codes `MH`, `PSY`; Q9 Vertraulichkeitsstufe `R` nennt psychische Gesundheit als Beispiel | Zugriff einschränken; in der Patienteninformation benennen |
| | `todeswunsch-suizidalitaet` | Todeswunsch, Suizidalität | `docs/methodology.md:139` und `:185` nennen den Todeswunsch selbst als sensibel; `elements/palliative/wishToDie.yaml:122` | wie oben; Zugriff des Behandlungsteams darf nicht verhindert werden (`wishToDie.yaml:128–133`) |
| | `lebensende` | Sterbephase, Vorausplanung, Patientenverfügung, Begrenzung lebenserhaltender Maßnahmen | `docs/methodology.md:185`; Issue #30; Q3 Kriterium 7 (schutzbedürftige Betroffene, Patient:innen ausdrücklich genannt) | Erhebungsregel für die Sterbephase (Issue #30); Zugriff einschränken |
| | `religion-weltanschauung` | spirituelle und religiöse Angaben | Q1 Art. 9 Abs. 1 (eigene besondere Kategorie neben Gesundheitsdaten); Q9 Code `REL` | eigenes Einverständnis (`spiritualNeedsAssessment.yaml:23`) |
| | `genetisch` | Ergebnis einer genetischen Analyse, auch am Tumor | Q1 Art. 4 Nr. 13 (ererbte oder erworbene genetische Eigenschaften), Art. 9 Abs. 1; Q2 Nr. 2 (genetische Daten, wenn mindestens ein weiteres Kriterium aus Q3 zutrifft); Q6 Abschnitt 1.4 (erhöhtes Rückverfolgungsrisiko, Rückschlüsse auf Verwandte); Q6 zählt zu den Patientendaten ausdrücklich auch erworbene genetische Veränderungen von Tumoren | Q2 Nr. 2 prüfen; in der Patienteninformation benennen |
| | `sozial-wirtschaftlich` | Wohn- und Familiensituation, Beruf, Arbeitgeber, Arbeitsunfähigkeit, Sozialleistungen | Q1 Art. 4 Nr. 1 (wirtschaftliche und soziale Identität), Erwägungsgrund 75 (wirtschaftliche Lage, Diskriminierung); Q6 Abschnitt 1.3 (identifizierende Daten gehen nicht an Versicherer oder Arbeitgeber; die Stelle meint identifizierende Daten allgemein, nicht eigens soziale Angaben); Q9 Codes `LIVARG`, `EMPL` | Zweckbindung; Weitergabe an Arbeitgeber und Versicherer ausschließen |
| `unstructured` | `freitext` | frei formulierter Text | Q5 Kap. 6.7.2.2 Nr. 5 (feingranulare Anamnesedaten); Q3 Kriterium 4 nur sinngemäß (dort sind private Dokumente, E-Mails, Tagebücher und Notizen der Betroffenen gemeint, nicht klinischer Freitext) | kann Namen und Angaben über Dritte enthalten; von der automatischen Sekundärnutzung ausnehmen oder vorher prüfen |
| | `dokument` | Verweis auf ein Dokument (Brief, Befund, Verfügung) | wie `freitext`; Annahme des Agenten: Dokumente tragen in der Regel Kopfdaten und Namen der Behandelnden (nicht aus dem Katalog belegbar) | wie `freitext` |

Die Spalte „Folge“ enthält Empfehlungen des Agenten. Sie stehen so nicht in den Quellen.

Dazu zwei Verwaltungsangaben: `status` (`vorschlag` oder `geprueft`) und `reviewed_by` (Rollen `klinik`, `datenschutz`, keine Personennamen). So bleibt sichtbar, welche Einstufung nur ein Vorschlag ist. `note_de` nimmt Begründung und Grenzfälle auf.

Abweichungen vom Vorschlag im Prüfbericht:

- `identifiability: keine` entfällt. Kein Wert im Katalog ist frei von Personenbezug. Der Wert heißt deshalb `standard`.
- `consent_note` entfällt als eigenes Feld. Ob eine Einwilligung nötig ist, hängt von Zweck und Rechtsgrundlage der Verarbeitung ab, nicht vom Datenelement. Hinweise stehen in `note_de` und `constraints_de`.
- `unstructured` kommt hinzu. Freitext und Dokumente sind für die Sekundärnutzung das größte praktische Problem.
- `data_subject` ist eine Liste. Sieben Elemente betreffen zwei Personengruppen.

### 2.3 Was sich ohne neues Feld ableiten lässt

Diese Merkmale stehen schon im Katalog. Sie gehören in die generierten Sichten, nicht in ein neues Feld.

| Merkmal | Herleitung | Anzahl | Wozu |
| --- | --- | --- | --- |
| Datum | `datatype` ist `date`, `dateTime` oder `Period` | 19 | Exakte Ereignisdaten erleichtern die Verknüpfung mit anderen Quellen. Eine EU- oder deutsche Primärquelle mit einer festen Regel für Ereignisdaten wurde nicht gefunden (Q7 regelt nur das Geburtsdatum, die gelesenen Seiten von Q8 enthalten dazu nichts). Vergröberung für die Sekundärnutzung im Einzelfall prüfen. |
| Selbstauskunft | `category: prom`, `usage_type: patient-entered` oder Wortlaut „Selbsteinschätzung“, „PROM“ | 7 | Q2 Nr. 16: Art.-9-Daten, die nicht nur einmalig „mittels der innovativen Nutzung“ von Sensoren oder mobilen Anwendungen erhoben und von einer zentralen Stelle empfangen und aufbereitet werden, stehen auf der Muss-Liste, auch ohne großen Umfang. Einsatzfeld ist die Telemedizin; das Beispiel nennt Webportal und App. Ob ein PROM-Portal darunter fällt, beurteilt die oder der DSB. |
| Lesezugriff der Patient:in über die ePA | `data_flows.system: epa` | 16 | Befunde und Prognoseangaben werden für Patient:innen sichtbar (siehe 2.4, dritter Punkt). |
| Patientenportal | `data_flows.system: patientenportal` | 1 (`qualityOfLifeScore`) | wie Selbstauskunft |
| Sekundärnutzung | `data_flows.system: forschung-dwh-diz` | 1 (`smokingStatus`) | Q1 Art. 89; Q6 |
| keine Angabe | `data_flows` fehlt | 58 (followup 21, palliative 19, surveillance 18) | Für diese Elemente lässt sich aus dem Katalog kein Verarbeitungsweg ablesen. |

Selbstauskunft laut Elementtext: `distressThermometerScore`, `dyspneaIntensityNrs`, `painIntensityNrs`, `patientReportedSymptomWeb`, `qolEortcQlqC30`, `qualityOfLifeScore`, `symptomAssessmentInstrument`. Fachlich naheliegend, aber im Element nicht ausgesagt: `anxietyHadsScore`, `phq9DepressionScore`, `standardizedAssessmentScore`, `caregiverBurdenScore`.

### 2.4 Was die Kennzeichnung nicht leistet

- **Sie ersetzt keine DSFA.** Ob eine DSFA nötig ist, hängt von der Verarbeitung ab: Umfang, Technik, Zusammenführung, Betroffene (Q1 Art. 35 Abs. 1 und 3; Q3: in den meisten Fällen bei zwei erfüllten Kriterien). Der Katalog beschreibt Datenelemente, keine Verarbeitung. Für ein Portal mit wiederholter Selbstauskunft sind Q2 Nr. 16, für genetische Daten Q2 Nr. 2, für die Weitergabe anonymisierter Art.-9-Daten an Dritte Q2 Nr. 15 zu prüfen. Q2 Nr. 2 greift nur, wenn zusätzlich mindestens ein Kriterium aus Q3 erfüllt ist, zum Beispiel schutzbedürftige Betroffene. Q3 nennt als Beispiele, bei denen eine DSFA voraussichtlich nötig ist, ein Krankenhausinformationssystem mit Gesundheits- und genetischen Daten und die Archivierung pseudonymisierter sensibler Daten aus Forschungsprojekten (Tabelle S. 11).
- **Offene Listen.** `comorbidity`, `acuteIntercurrentIllness`, `reasonForEncounter`, `riskFactorAndAlert` und der Medikationsplan können jede Diagnose enthalten, auch stigmatisierende. Das lässt sich nur am einzelnen Wert einstufen. In FHIR geschieht das über Security Labels an der Instanz (Q9: Vertraulichkeitsstufe 0..1, Sensitivitätskategorie 0..*).
- **Mitteilung schwerer Befunde.** `currentTumorStatus`, `tnmStage`, `treatmentIntent`, `tumorBoardDecision` und weitere sind über die ePA für Patient:innen lesbar (`data_flows`). `consultationModality` hält fest, dass schwerwiegende Diagnosen im persönlichen Kontakt mitgeteilt werden sollen. Q9 kennt dafür den Code `TBOO` (Information, die zuerst die behandelnde Ärzt:in mit der Patient:in bespricht, bevor sie offengelegt wird). Das ist ein Thema für den Ethikantrag, aber kein Merkmal des Datenschutzes. Es ist deshalb nicht Teil des Vorschlags (Entscheidung E2).
- **k-Anonymität.** Der Katalog kann keine Aussage über Kombinationen in einem Datenbestand treffen. Q5 Kap. 6.7.2.4 hält k-Anonymität in Forschungsverbünden in der Regel für nicht erreichbar.
- **Keine Zuordnung zu HL7-Codes im Schema.** Q9 enthält keinen passenden Code für Todeswunsch oder Lebensende; `GDIS` meint genetische Erkrankungen und passt auf Tumoralterationen nur ungefähr. Die Wertemenge weist selbst darauf hin, dass Sensitivitätscodes außerhalb eines gemeinsamen Regelwerks wenig nützen. Eine Zuordnung wäre eine eigene Aufgabe für ein FHIR-Profil.

### 2.5 Vorgehen bei der Einstufung

1. **Erstdurchlauf per Skript:** Schlüsselwortsuche über `label_de`, `definition_de`, `constraints_de`, `instruction_de` und die Anzeigetexte der Codes; dazu Regeln über `datatype`, `category` und `data_flows`.
2. **Lesung:** Der Agent hat Bezeichnung, Definition und Einschränkungen aller 112 Elemente gelesen und jeden Treffer bestätigt oder verworfen.
3. **Abgleich:** Beim Merkmal `sensitivity` stimmen Skript und Lesung in 97 von 112 Elementen überein. 15 wurden korrigiert. Typischer Fehlgriff des Skripts: Ein Wort steht nur in einer Einschränkung („in der Sterbephase nicht einsetzbar“), der Wert selbst sagt nichts dazu. Übersehen hat das Skript `caregiverBurdenScore`.
4. **Schemaprüfung:** Alle 112 Vorschläge wurden im Arbeitsspeicher gegen das um `privacy` erweiterte Schema geprüft (siehe 2.9).

Die dafür genutzten Skripte und Zwischenstände sind nicht im Repo abgelegt.

### 2.6 Ergebnis in Zahlen

| Merkmal | Wert | Elemente |
| --- | --- | --- |
| `data_subject` | `patient` | 110 |
| | `angehoerige` | 6 |
| | `leistungserbringer` | 3 |
| `identifiability` | `direkt` | 4 |
| | `indirekt` | 3 |
| | `standard` | 105 |
| `sensitivity` | `psychisch` | 9 |
| | `lebensende` | 7 |
| | `sozial-wirtschaftlich` | 5 |
| | `genetisch` | 3 |
| | `religion-weltanschauung` | 1 |
| | `todeswunsch-suizidalitaet` | 1 |
| | leer | 87 |
| `unstructured` | `dokument` | 8 |
| | `freitext` | 5 |
| | nicht gesetzt | 99 |

40 Elemente tragen mindestens eine Markierung (anderer Betroffener als nur `patient`, `direkt` oder `indirekt`, besonderer Inhalt, Freitext oder Dokument). 72 sind `patient / standard / leer / strukturiert`. 25 Elemente haben mindestens einen Wert in `sensitivity`; `socialSituation` hat zwei.

### 2.7 Vorschlag für alle 112 Elemente

Jede Zeile ist ein Vorschlag zur datenelementweisen Freigabe. Spalte „Abgeleitet“ nach 2.3: Datum, Selbstauskunft, ePA, Portal, Forschung.

**Nachsorge (followup) — 34 Elemente**

| Element | Betroffene | Identifizierbarkeit | Besondere Inhalte | Form | Abgeleitet | Begründung |
| --- | --- | --- | --- | --- | --- | --- |
| `abdominalUltrasoundFollowUp` | patient | standard | – | – | Datum | Untersuchungsdatum; exaktes Ereignisdatum. |
| `brainMetastasisRiskProfile` | patient | standard | genetisch | – | – | Grenzfall: Die Risikoklasse „molekular/Stadium“ nennt Treiberalterationen (EGFR+, ALK+, ROS1+), lässt die Alteration aber nicht eindeutig erkennen. |
| `brainMriFinding` | patient | standard | – | – | – | Kodierter Bildgebungsbefund. |
| `brainMriHighRisk` | patient | standard | – | – | Datum | Untersuchungsdatum; die molekulare Indikation steht nur in der Definition, nicht im Wert. |
| `bronchoscopyFollowUp` | patient | standard | – | – | Datum | Untersuchungsdatum. |
| `chestXRayFollowUp` | patient | standard | – | – | Datum | Untersuchungsdatum. |
| `ctAbdomenFollowUp` | patient | standard | – | – | Datum | Untersuchungsdatum. |
| `ctThoraxFinding` | patient | standard | – | – | – | Kodierter Bildgebungsbefund. |
| `ctThoraxScan` | patient | standard | – | – | Datum | Untersuchungsdatum. |
| `curativeRecurrencePotential` | patient | standard | – | – | – | Tumorboard-Einschätzung (ja/nein). |
| `curativeTreatmentModality` | patient | standard | – | – | – | Kodierte Therapiemodalität. |
| `distressThermometerScore` | patient | standard | psychisch | – | Selbstauskunft | Psychosoziale Belastung, Selbsteinschätzung (constraints_de). |
| `dlcoPercentPredicted` | patient | standard | – | – | – | Messwert. |
| `ecogPerformanceStatus` | patient | standard | – | – | – | Funktionsstatus 0–4. |
| `fev1PercentPredicted` | patient | standard | – | – | – | Messwert. |
| `firstFollowUpVisitDate` | patient | standard | – | – | Datum | Kontaktdatum. |
| `followUpHistoryFinding` | patient | standard | – | – | – | Kodierte Anamnese-Angaben (Symptome). |
| `followUpInterval` | patient | standard | – | – | – | Kodiertes Intervall. |
| `followUpVisitDate` | patient | standard | – | – | Datum | Kontaktdatum. |
| `laboratoryTestFollowUp` | patient | standard | – | – | – | Kodierte Laboruntersuchung. |
| `petCtFollowUp` | patient | standard | – | – | Datum | Untersuchungsdatum. |
| `physicalExaminationFinding` | patient | standard | – | – | – | Kodierter Untersuchungsbefund. |
| `postTherapyComplication` | patient | standard | – | – | – | Kodierte Komplikation; enthält auch neurokognitive Spätfolgen (nicht gesondert markiert). |
| `prophylacticCranialIrradiationStatus` | patient | standard | – | – | – | Kodierter Status, einschließlich „von der Patient:in abgelehnt“. |
| `psychoOncologyReferral` | patient | standard | psychisch | – | – | Zeigt psychoonkologischen Bedarf an (ja/nein). |
| `pulmonaryFunctionTest` | patient | standard | – | – | Datum | Untersuchungsdatum. |
| `recurrenceOrSecondPrimary` | patient | standard | – | – | – | Kodierte Diagnose. |
| `rehabilitationAndSocialCounselling` | patient | standard | sozial-wirtschaftlich | – | – | Beratung zu sozialrechtlichen Ansprüchen, Vermittlung an Sozialdienst. |
| `rehabilitationMeasure` | patient | standard | sozial-wirtschaftlich | – | – | Reha-Antrag mit Status beantragt/angetreten/abgelehnt (Leistungsbezug). |
| `screeningProgramEnrolment` | patient | standard | – | – | Datum | Datum des Programmeinschlusses. |
| `smokingStatus` | patient | standard | – | – | Forschung | Grenzfall Lebensstilmerkmal, nicht markiert. Einziges Element mit Datenfluss in die Forschung (forschung-dwh-diz). |
| `structuredFollowUpPlan` | patient | standard | – | – | – | Ja/Nein, ob ein Plan vorliegt. |
| `survivorshipCarePlan` | patient, leistungserbringer | standard | – | dokument | – | Dokument; enthält laut Definition „Kontaktdaten“. Wessen, sagt die Definition nicht; naheliegend sind die Behandelnden (Annahme). |
| `tobaccoCessationCounselling` | patient | standard | – | – | – | Kodierte Beratung/Therapie. |

**Surveillance — 20 Elemente**

| Element | Betroffene | Identifizierbarkeit | Besondere Inhalte | Form | Abgeleitet | Begründung |
| --- | --- | --- | --- | --- | --- | --- |
| `adverseEventCtcae` | patient | standard | – | – | – | Kodiertes Ereignis. |
| `adverseEventCtcaeGrade` | patient | standard | – | – | – | Schweregrad. |
| `brainMriUnderTherapy` | patient | standard | – | – | Datum | Untersuchungsdatum. |
| `consultationModality` | patient | standard | – | – | – | Kontaktform. |
| `earlyPalliativeReferral` | patient | standard | – | – | – | Ja/Nein zur palliativmedizinischen Mitbetreuung. |
| `ecogPerformanceStatusSurveillance` | patient | standard | – | – | – | Funktionsstatus. |
| `immuneRelatedAdverseEvent` | patient | standard | – | – | – | Kodierte Nebenwirkung. |
| `laboratoryPanelSurveillance` | patient | standard | – | – | – | Kodiertes Labor. |
| `molecularResistanceFinding` | patient | standard | genetisch | – | – | Gen und Alterationstyp des Tumors (erworbene genetische Eigenschaft). |
| `molecularRetestingCtdna` | patient | standard | genetisch | – | – | Molekulare Testung (ctDNA/Re-Biopsie) mit Interpretation. |
| `patientReportedSymptomWeb` | patient | standard | – | – | Selbstauskunft | Wöchentliche Selbstauskunft über das Web. |
| `postInductionEvaluationDate` | patient | standard | – | – | Datum | Kontaktdatum. |
| `qolEortcQlqC30` | patient | standard | – | – | Selbstauskunft | Selbstauskunft (PROM). |
| `recistResponse` | patient | standard | – | – | – | Kodiertes Ansprechen. |
| `restagingImagingDate` | patient | standard | – | – | Datum | Untersuchungsdatum. |
| `structuredSurveillancePlan` | patient | standard | – | – | – | Ja/Nein, ob ein Plan vorliegt. |
| `surveillanceVisit` | patient | standard | – | – | Datum | Kontaktdatum. |
| `systemicTherapyRegimen` | patient | standard | – | – | – | Kodierte Substanzen; eine zielgerichtete Substanz lässt auf eine Treiberalteration schließen (nicht markiert). |
| `therapyLineNumber` | patient | standard | – | – | – | Zahl. |
| `weightChangePercent` | patient | standard | – | – | – | Messwert. |

**Palliativ — 20 Elemente**

| Element | Betroffene | Identifizierbarkeit | Besondere Inhalte | Form | Abgeleitet | Begründung |
| --- | --- | --- | --- | --- | --- | --- |
| `advanceCarePlanning` | patient | standard | lebensende | – | – | Vorausplanung für das Lebensende (ja/nein). Angehörige sind beteiligt, ihr Beitrag ist nicht Teil des Werts. |
| `advanceDirectiveDocument` | patient, angehoerige | standard | lebensende | dokument | – | Dokument. Eine Vorsorgevollmacht benennt eine bevollmächtigte Person; das Element nennt Bevollmächtigte im KBV-MIO-Mapping (`:40`) und in der Leitlinienreferenz (`:70–71`). |
| `anxietyHadsScore` | patient | standard | psychisch | – | – | Angstscore. |
| `caregiverBurden` | angehoerige | standard | psychisch | – | – | Belastung und Unterstützungsbedarf der Angehörigen; voraussichtlich Gesundheitsdatum der Angehörigen (Einordnung durch die oder den DSB). |
| `caregiverBurdenScore` | angehoerige | standard | psychisch | – | – | Wie caregiverBurden: Zahlenwert über die Angehörigen. |
| `complexityLevel` | patient | standard | – | – | – | Stufe niedrig/mittel/hoch. Belastung der Angehörigen und spirituelle Probleme fließen ein, sind aber aus dem Wert nicht ablesbar. |
| `dyingPhaseDiagnosed` | patient | standard | lebensende | – | – | Feststellung der Sterbephase. |
| `dyspneaIntensityNrs` | patient | standard | – | – | Selbstauskunft | Symptomstärke, Selbsteinschätzung. |
| `functionalStatus` | patient | standard | – | – | – | Kodierter Funktionsstatus. |
| `illnessPhase` | patient | standard | lebensende | – | – | Wert „sterbend (terminal)“ möglich. |
| `opioidDailyOmme` | patient | standard | – | – | – | Grenzfall Opioid-Therapie, nicht markiert. |
| `painIntensityNrs` | patient | standard | – | – | Selbstauskunft | Symptomstärke, Selbsteinschätzung. |
| `painType` | patient | standard | – | – | – | Kodierter Schmerztyp. |
| `palliativeCareTier` | patient | standard | – | – | – | Versorgungsstufe. |
| `phq9DepressionScore` | patient | standard | psychisch | – | – | Depressionsscore. |
| `qualityOfLifeScore` | patient | standard | – | – | Selbstauskunft, Portal | Selbstauskunft; einziges Element mit Datenfluss „patientenportal“ (patient-entered). |
| `spiritualNeedsAssessment` | patient, angehoerige | standard | religion-weltanschauung | – | – | Grenzfall: Das Ja/Nein-Merkmal offenbart keine Überzeugung, die gesondert dokumentierten Inhalte schon. Die Leitlinie verlangt das Einverständnis auch für das Merkmal (constraints_de). Betrifft laut Definition ggf. auch Angehörige. |
| `symptomAssessmentInstrument` | patient | standard | – | – | Selbstauskunft | Kodiert nur das verwendete Instrument. |
| `treatmentDecisionDocumentation` | patient | standard | lebensende | dokument | – | Dokument zu Therapieziel, Begrenzung oder Beendigung auch lebenserhaltender Maßnahmen. |
| `wishToDie` | patient | standard | todeswunsch-suizidalitaet | – | – | Todeswunsch (ja/nein); bereits in issues als schutzbedürftig markiert. |

**Hausärztliche Versorgung (primarycare) — 38 Elemente**

| Element | Betroffene | Identifizierbarkeit | Besondere Inhalte | Form | Abgeleitet | Begründung |
| --- | --- | --- | --- | --- | --- | --- |
| `acuteIntercurrentIllness` | patient | standard | – | – | – | Offene Diagnoseliste. |
| `administrativeGender` | patient | indirekt | – | – | – | Demografisches Merkmal. |
| `birthYear` | patient | indirekt | – | – | Datum | Demografisches Merkmal; bereits datensparsam (nur Jahr). |
| `bodyMassIndex` | patient | standard | – | – | – | Messwert. |
| `cancerDiagnosis` | patient | standard | – | – | ePA | Kodierte Diagnose mit Diagnosedatum. |
| `cancerTreatmentHistory` | patient | standard | – | – | ePA | Kodierte Therapien mit Zeitraum. |
| `coTreatingProviderContact` | patient, leistungserbringer | direkt | – | – | ePA | Name, Telefon, E-Mail der Mitbehandelnden; sagt zugleich, wer die Patient:in behandelt. Lesezugriff der Patient:in über die ePA (data_flows). |
| `comorbidity` | patient | standard | – | – | – | Offene Diagnoseliste; kann stigmatisierende Diagnosen enthalten (z. B. psychische Erkrankungen). Einstufung erst am Einzelwert möglich. |
| `currentMedicationPlan` | patient | standard | – | dokument | ePA | Dokument (BMP/eMP); Inhalt offen, Einstufung erst am Einzelwert möglich. |
| `currentTumorStatus` | patient | standard | – | – | ePA | Kodierte Gesamtbeurteilung. |
| `diagnosticReportDocument` | patient | standard | – | dokument | ePA | Befunddokument. |
| `dischargeOrVisitReport` | patient | standard | – | dokument | ePA | Arztbrief. |
| `historyTakingPrimaryCare` | patient | standard | – | freitext | – | Freitext-Anamnese. |
| `immunizationStatus` | patient | standard | – | – | – | Kodierter Impfstatus. |
| `laboratoryResultsReport` | patient | standard | – | dokument | – | Befunddokument. |
| `lastPracticeContactDate` | patient | standard | – | – | Datum | Kontaktdatum. |
| `mentalHealthStatus` | patient | standard | psychisch | – | – | Psychische Situation. |
| `ongoingSupportiveServices` | patient | standard | – | – | – | Kodierte Versorgungsanbindungen (z. B. Pflegedienst, SAPV). |
| `patientContactMasterData` | patient | direkt | sozial-wirtschaftlich | freitext | – | Anschrift, Telefon, E-Mail direkt identifizierend; Beruf/Arbeitgeber; alles in einem String (0..1). |
| `patientGoalsAndPreferences` | patient | standard | – | freitext | – | Freitext; kann Wünsche zum Lebensende enthalten. |
| `patientName` | patient | direkt | – | – | – | Vor- und Nachname. |
| `plannedFollowUpAppointment` | patient | standard | – | – | Datum, ePA | Termin. |
| `psychoOncologyContact` | patient, angehoerige | standard | psychisch | – | – | Unterstützung „von Patient:in und Angehörigen“. |
| `reasonForEncounter` | patient | standard | – | – | – | Offene Liste von Beratungsanlässen. |
| `recommendationsForPrimaryCare` | patient | standard | – | freitext | ePA | Freitext. |
| `referralOrder` | patient | standard | – | dokument | – | Überweisungsschein/Verordnung. |
| `responsiblePrimaryCarePhysician` | patient, leistungserbringer | direkt | – | – | ePA | Benennt die Hausärzt:in bzw. Praxis der Patient:in. Lesezugriff der Patient:in über die ePA (data_flows). |
| `riskFactorAndAlert` | patient | standard | lebensende | – | – | Nur wegen des Merkmals „Vorliegen einer Patientenverfügung“; sonst offene Liste. |
| `socialSituation` | patient, angehoerige | indirekt | sozial-wirtschaftlich, lebensende | – | – | Wohnsituation, Familie, „wer kümmert sich“, berufliche Situation, Pflegebedarf; „Vorliegen einer Patientenverfügung“. |
| `standardizedAssessmentScore` | patient | standard | psychisch | – | – | Wertemenge nennt nur das Beck-Depressions-Inventar. |
| `tnmStage` | patient | standard | – | – | ePA | Kodiertes Stadium. |
| `treatmentIntent` | patient | standard | – | – | ePA | kurativ/palliativ. |
| `treatmentSideEffectOrComplication` | patient | standard | – | – | – | Kodierte Diagnose. |
| `treatmentStatus` | patient | standard | – | – | ePA | Kodierter Status. |
| `tumorBoardDecision` | patient | standard | – | freitext | ePA | Freitext (Datentyp text). |
| `tumorHistology` | patient | standard | – | – | ePA | Kodierte Morphologie. |
| `tumorLocalisation` | patient | standard | – | – | ePA | Kodierte Lokalisation. |
| `workIncapacityCertificate` | patient | standard | sozial-wirtschaftlich | – | Datum | Arbeitsunfähigkeit; berührt das Arbeitsverhältnis. |

### 2.8 Grenzfälle für die Freigabe

| Element | Frage | Vorschlag |
| --- | --- | --- |
| `brainMetastasisRiskProfile` | Die Risikoklasse nennt Treiberalterationen nur als Beispiel. Ist das schon „genetisch“? | markieren, weil die Klasse „molekular/Stadium“ meist auf einer Alteration beruht; Klinik bestätigt |
| `spiritualNeedsAssessment` | Das Ja/Nein-Merkmal offenbart keine Überzeugung. | markieren, weil das Element selbst das Einverständnis verlangt |
| `riskFactorAndAlert`, `socialSituation` | `lebensende` nur wegen „Vorliegen einer Patientenverfügung“ | markieren; entfällt, wenn das Merkmal nach `advanceDirectiveDocument` wandert (offener Punkt in `socialSituation.yaml:209–211`) |
| `smokingStatus`, `tobaccoCessationCounselling` | Lebensstil, bei Lungenkrebs möglicherweise stigmatisierend | nicht markiert; keine Primärquelle geöffnet. Q9 `ETH` meint Alkohol- und Drogenmissbrauch |
| `opioidDailyOmme` | Opioid-Therapie | nicht markiert |
| `systemicTherapyRegimen` | Eine zielgerichtete Substanz lässt auf eine Alteration schließen. | nicht markiert; Rückschluss, keine Angabe |
| `complexityLevel`, `illnessPhase` | Belastung der Angehörigen fließt ein. | `patient`; der Wert sagt nichts Eigenes über Angehörige |
| `palliativeCareTier`, `earlyPalliativeReferral`, `treatmentIntent` | Palliative Situation als solche | nicht markiert; `lebensende` bleibt eng (Sterben, Verfügung, Therapiebegrenzung) |
| `caregiverBurden`, `caregiverBurdenScore` | Sind es Gesundheitsdaten der Angehörigen? | `angehoerige` und `psychisch`; die rechtliche Einordnung trifft die oder der DSB |
| alle 8 mit `dokument` | Dokumente enthalten vermutlich Kopfdaten. | `identifiability` bleibt `standard`; die Regel „wie direkt identifizierend behandeln“ steht in der Beschreibung von `dokument` |
| `administrativeGender` (ergänzt von der Gegenprüfung) | Q7 lässt das Geschlecht im pseudonymisierten Profil ohne Einschränkung zu. Ist es dann `indirekt`? | `indirekt` beibehalten oder auf `standard` setzen; für `indirekt` spricht nur Q5 (soziodemografische Daten) |
| `caregiverBurden` (ergänzt von der Gegenprüfung) | Der Wert kodiert nur das verwendete Instrument, wie bei `symptomAssessmentInstrument`. Dort ist nichts markiert, hier `psychisch`. | einheitlich entscheiden: `psychisch` nur beim Zahlenwert (`caregiverBurdenScore`) oder bei beiden; `angehoerige` bleibt in jedem Fall |
| `coTreatingProviderContact`, `responsiblePrimaryCarePhysician` (ergänzt von der Gegenprüfung) | Zwei Betroffenengruppen, aber nur ein Wert für `identifiability`. `direkt` gilt für die Behandelnden; für die Patient:in ist die Angabe höchstens indirekt identifizierend. | in der Feldbeschreibung festhalten: Bei mehreren Betroffenen gilt die stärkste Stufe; `note_de` sagt, für wen |

### 2.9 Entwurf der Schema-Erweiterung

Einzufügen unter `properties` in `schemas/data-element.schema.json` (Draft 2020-12). Das Feld ist optional. Das Schema hat auf oberster Ebene `additionalProperties: false` (`:18`); das Feld muss also im Schema stehen, bevor ein YAML es nutzt.

```json
"privacy": {
  "type": "object",
  "description": "Datenschutz-Einordnung des Datenelements als Planungshilfe für Datenschutzkonzept, Datenschutz-Folgenabschätzung und Ethikantrag (optional). Keine Rechtsbewertung. Ohne Angabe gilt: Aussage über die Patient:in, Gesundheitsdatum nach Art. 9 Abs. 1 DSGVO, keine besondere Einstufung geprüft.",
  "additionalProperties": false,
  "required": ["data_subject", "identifiability", "status"],
  "properties": {
    "data_subject": {
      "type": "array",
      "minItems": 1,
      "uniqueItems": true,
      "items": { "type": "string", "enum": ["patient", "angehoerige", "leistungserbringer"] },
      "description": "Person(en), über die der Wert eine Aussage trifft: patient = Patient:in; angehoerige = An- und Zugehörige, Bevollmächtigte; leistungserbringer = namentlich benannte Behandelnde oder Einrichtungen."
    },
    "identifiability": {
      "type": "string",
      "enum": ["direkt", "indirekt", "standard"],
      "description": "direkt = identifiziert für sich allein (Name, Anschrift, Telefon, E-Mail); indirekt = demografisches oder soziodemografisches Merkmal, das mit Zusatzwissen zur Identifizierung beiträgt; standard = klinisches Inhaltsdatum ohne besondere Identifizierungswirkung (bleibt personenbezogen)."
    },
    "sensitivity": {
      "type": "array",
      "uniqueItems": true,
      "items": {
        "type": "string",
        "enum": ["psychisch", "todeswunsch-suizidalitaet", "lebensende", "religion-weltanschauung", "genetisch", "sozial-wirtschaftlich"]
      },
      "description": "Inhalte mit erhöhtem Schutzbedarf über das Gesundheitsdatum hinaus. Leere Liste = geprüft, keiner der Werte trifft zu."
    },
    "unstructured": {
      "type": "string",
      "enum": ["freitext", "dokument"],
      "description": "Nur setzen, wenn der Inhalt nicht durch eine Wertemenge begrenzt ist: freitext = frei formulierter Text; dokument = Verweis auf ein Dokument. Beide können identifizierende Angaben und Angaben über Dritte enthalten."
    },
    "note_de": {
      "type": "string",
      "description": "Begründung, Grenzfall oder Hinweis für Datenschutzkonzept und Ethikantrag."
    },
    "status": {
      "type": "string",
      "enum": ["vorschlag", "geprueft"],
      "description": "vorschlag = Einstufung der Autor:innen; geprueft = von den in reviewed_by genannten Rollen bestätigt."
    },
    "reviewed_by": {
      "type": "array",
      "uniqueItems": true,
      "items": { "type": "string", "enum": ["klinik", "datenschutz"] },
      "description": "Rollen, die die Einstufung bestätigt haben (keine Personennamen)."
    }
  }
}
```

Beispiele im YAML:

```yaml
# elements/palliative/wishToDie.yaml
privacy:
  data_subject: [patient]
  identifiability: standard
  sensitivity: [todeswunsch-suizidalitaet]
  note_de: Zugriff einschränken, ohne die Dokumentation für das Behandlungsteam zu verhindern (siehe issues).
  status: vorschlag

# elements/palliative/caregiverBurden.yaml
privacy:
  data_subject: [angehoerige]
  identifiability: standard
  sensitivity: [psychisch]
  note_de: Aussage über die Angehörigen; eigene Information und eigene Rechtsgrundlage nötig.
  status: vorschlag

# elements/primary-care/patientContactMasterData.yaml
privacy:
  data_subject: [patient]
  identifiability: direkt
  sensitivity: [sozial-wirtschaftlich]
  unstructured: freitext
  status: vorschlag
```

Prüfung des Entwurfs (im Arbeitsspeicher, ohne Schreibzugriff auf das Repo, 2026-11-28): Das erweiterte Schema ist ein gültiges Draft-2020-12-Schema. Alle 112 Elemente bleiben ohne `privacy` gültig. Alle 112 Elemente sind mit dem jeweiligen Vorschlag aus 2.7 gültig. Das heutige Schema lehnt `privacy` wie erwartet ab. Ein Negativtest mit drei falschen Werten liefert drei Fehler.

Die Gegenprüfung hat die Prüfung mit einem eigenen Skript wiederholt (2026-11-28, Schema-Ausschnitt direkt aus diesem Dokument): 112 Elemente, ohne `privacy` 0 Fehler, mit dem jeweiligen Vorschlag 0 Fehler; das heutige Schema lehnt `privacy` in allen 112 Fällen ab.

Eine Lücke: Der Entwurf lässt `status: geprueft` ohne `reviewed_by` zu. Wer das ausschließen will, ergänzt im Objekt `privacy` eine Bedingung. Sie ist im Arbeitsspeicher getestet; das Schema nutzt bisher kein `if`/`then`.

```json
"if": { "properties": { "status": { "const": "geprueft" } }, "required": ["status"] },
"then": { "required": ["reviewed_by"], "properties": { "reviewed_by": { "minItems": 1 } } }
```

### 2.10 Umsetzung, Dateien, Aufwand

| Schritt | Dateien | Aufwand | Freigabe |
| --- | --- | --- | --- |
| 1. Sofort, ohne Schema: Aussage in der Methodik berichtigen | `docs/methodology.md:139` und `:185` | S | Maintainer:in |
| 2. Liste aus 2.7 als datierte Übersicht ablegen | neu: `docs/reviews/2026-11-28-datenschutz-einstufung.md` (Name ist ein Vorschlag) | S | Maintainer:in |
| 3. Schema erweitern, Vorlage und Anleitung anpassen | `schemas/data-element.schema.json`, `schemas/TEMPLATE.element.yaml`, `docs/howto-add-element.md` (Schritt B4), `docs/methodology.md` (§3.1, §4.2, §6.2), `GLOSSARY.md` (Regel 5: DSFA, direkt/indirekt identifizierend, Daten Dritter, Freitext) | S | Maintainer:in |
| 4. 40 markierte Elemente einzeln freigeben, 72 unmarkierte als Block (Entscheidung E3) | 112 × `elements/**/*.yaml` | M–L (Klinik und DSB) | je Element |
| 5. Sichten erweitern: Spalten `privacy_data_subject`, `privacy_identifiability`, `privacy_sensitivity`, `privacy_unstructured` in der CSV; eine Spalte „Datenschutz“ in der Phasenübersicht; abgeleitete Merkmale aus 2.3 | `scripts/build-catalog.py`; danach neu erzeugt: `catalog/*`, `docs/phases-overview.md` | S–M | Maintainer:in |
| 6. Optional: Erhebungsmappe und FHIR Logical Model | `scripts/_elicitation.py`, `scripts/build-elicitation-workbook.py`, `scripts/import-elicitation-workbook.py`, `templates/datenelement-erhebung.xlsx`, `scripts/build-fhir-logical-models.py`, `derived/` | S–M | Maintainer:in |
| 7. Nachweis | `docs/audit-log.md` (Regel 3), `README.md` (Feldliste, Reifegrad-Kasten), `CHANGELOG.md` | S | Maintainer:in |

Zur Version der Elemente: Ein neues Hinweisfeld ist nach `docs/howto-add-element.md:213` eine nicht brechende Änderung. Die 51 bereits veröffentlichten Elemente tragen schon einen Sprung gegenüber `v0.1.0-rc.2` (35 × 0.1.1, 16 × 0.2.0). Mehrere Änderungen zwischen zwei Releases ergeben einen Sprung (`:208`). Vor dem nächsten Release ist also kein weiterer Sprung nötig, nur ein Zusatz in `provenance.history`.

Vorschlag für den berichtigten Satz in `docs/methodology.md:139`:

> **Sensible Inhalte (z. B. Todeswunsch):** Eine durchgängige Kennzeichnung gibt es noch nicht. Hinweise stehen bisher in `issues` (`wishToDie`: Zugriffsschutz; `dyingPhaseDiagnosed`: Erhebung in der Sterbephase) und in `constraints_de` (`patientName`, `patientContactMasterData`, `spiritualNeedsAssessment`). Geplant ist das Feld `privacy` (Betroffene, Identifizierbarkeit, besondere Inhalte, Freitext/Dokument). Der Zugriffsschutz wird in der Architektur gelöst (Consent / DSF / Broad Consent), nicht im Schema.

In `:185` den Zelltext „Markierung in `issues[]`“ ersetzen durch: „bisher nur bei `wishToDie` in `issues[]` als schutzbedürftig markiert; `dyingPhaseDiagnosed` trägt ein Issue zur Erhebung in der Sterbephase, `advanceCarePlanning` keines zum Schutzbedarf; Feld `privacy` geplant“.

Der Satz „Geplant ist das Feld `privacy`“ und der Zusatz „Feld `privacy` geplant“ gehören nur hinein, wenn E1 so entschieden ist. Sonst entfallen sie.

## 3 (b) Daten über Dritte

### 3.1 Welche Elemente Daten über eine andere Person erfassen

| Element | Dritte Person | Beleg im Element | Art |
| --- | --- | --- | --- |
| `caregiverBurden` | Angehörige | `elements/palliative/caregiverBurden.yaml:5` (Belastungen und Unterstützungsbedürfnisse von Angehörigen) | Der Wert handelt nur von den Angehörigen. |
| `caregiverBurdenScore` | Angehörige | `elements/palliative/caregiverBurdenScore.yaml:5` | wie oben, als Zahl |
| `spiritualNeedsAssessment` | Angehörige | `elements/palliative/spiritualNeedsAssessment.yaml:5–6` („ggf. auch der Angehörigen“) | Patient:in und Angehörige |
| `psychoOncologyContact` | Angehörige | `elements/primary-care/psychoOncologyContact.yaml:5–6` („von Patient:in und Angehörigen“) | Patient:in und Angehörige |
| `socialSituation` | Angehörige, Bezugspersonen | `elements/primary-care/socialSituation.yaml:5–7` (Familie, „wer kümmert sich“) | Patient:in und Angehörige |
| `advanceDirectiveDocument` | Bevollmächtigte | `elements/palliative/advanceDirectiveDocument.yaml:5` (Vorsorgevollmacht), `:40` (Bevollmächtigte im KBV-MIO-Mapping), `:70–71` (Benennung einer oder eines Vorsorgebevollmächtigten in der Leitlinienreferenz) | Dokument |
| `coTreatingProviderContact` | Mitbehandelnde | `elements/primary-care/coTreatingProviderContact.yaml:5` (Name, Einrichtung, Rolle, Telefon/E-Mail) | Kontaktdaten |
| `responsiblePrimaryCarePhysician` | Hausärzt:in | `elements/primary-care/responsiblePrimaryCarePhysician.yaml:5` | benennt eine Person oder Praxis |
| `survivorshipCarePlan` | Behandelnde | `elements/follow-up/survivorshipCarePlan.yaml:9` („sowie Kontaktdaten enthält“); wessen Kontaktdaten, sagt die Definition nicht (Annahme: der Behandelnden) | Dokument |

Keiner dieser neun Einträge weist bisher darauf hin, dass damit Daten einer anderen Person als der Patient:in verarbeitet werden. Sieben haben kein `constraints_de`; bei `caregiverBurdenScore` (`:24`) und `spiritualNeedsAssessment` (`:23`) betrifft der vorhandene Text nur den Wertebereich bzw. das Einverständnis der Patient:in.

Am Rand betroffen, ohne eigenen Satz:

- `dyspneaIntensityNrs` (`:7`) und `painIntensityNrs` (`:6`, `:140–141`): Bei einer Fremdeinschätzung können Angehörige oder Personal Auskunftsperson sein. `dyspneaIntensityNrs` schließt die Fremdeinschätzung als Wert dieses Elements aus (`:7–8`); bei `painIntensityNrs` ist der Erfassungsmodus ein offener Punkt in `issues`. Die Angabe, wer geantwortet hat, ist ein Datum über diese Person (in FHIR `QuestionnaireResponse.source`, Q10).
- `advanceCarePlanning` (`:5–6`), `complexityLevel`, `illnessPhase`: Angehörige sind beteiligt oder ihre Belastung fließt ein; der Wert selbst sagt nichts über sie.
- `patientContactMasterData`: Der Arbeitgeber kann eine natürliche Person sein.
- Alle Dokument- und Freitext-Elemente (13) können Namen Dritter enthalten.

### 3.2 Wortlaut der Ergänzungen

Die Sätze gehören in `constraints_de` (Einschränkungen nach ISO 13972 §6.9). Dort stehen die vorhandenen Hinweise bei `patientName` und `spiritualNeedsAssessment` schon. Die Sätze nennen Pflichten nur so weit, wie Q1 sie trägt, und überlassen die Rechtsgrundlage der einsetzenden Stelle.

**`caregiverBurden`** (neues Feld `constraints_de`) und **`caregiverBurdenScore`** (an das vorhandene `constraints_de` anhängen):

> Betroffene Person ist die oder der Angehörige, nicht die Patient:in. Die Angehörigen sind über die Verarbeitung zu informieren: bei Erhebung bei ihnen selbst zum Zeitpunkt der Erhebung (Art. 13 DSGVO), bei Einschätzung durch Dritte nach Art. 14 DSGVO. Die Rechtsgrundlage (z. B. Einwilligung der Angehörigen) klärt die einsetzende Stelle mit ihrer oder ihrem Datenschutzbeauftragten. Den Wert als Angabe über die Angehörigen kennzeichnen und so speichern, dass er getrennt von den Patientendaten beauskunftet und gelöscht werden kann.

Beleg: Q1 Art. 13 Abs. 1 (Zeitpunkt der Erhebung), Art. 14 Abs. 3 (Frist nach Erlangung der Daten, längstens ein Monat).

Zusatz für `instruction_de` oder `value_set.notes` (technischer Hinweis, optional):

> FHIR R4: als `QuestionnaireResponse` mit `subject` und `source` = `RelatedPerson` oder als `Observation` mit `subject` = Patient:in und `focus` = `RelatedPerson` (`focus` ist in R4 als Trial Use gekennzeichnet).

Beleg: Q10. `QuestionnaireResponse.subject` erlaubt jede Ressource, `source` erlaubt `RelatedPerson`; `Observation.subject` erlaubt keine `RelatedPerson`, `Observation.focus` ist für Fälle gedacht, in denen die Beobachtung nicht die Patient:in selbst betrifft.

**`spiritualNeedsAssessment`** (anhängen):

> Werden auch Bedürfnisse von Angehörigen dokumentiert, ist dafür deren eigenes Einverständnis einzuholen; das Einverständnis der Patient:in deckt Angaben über Angehörige nicht ab.

Beleg: Q1 Art. 4 Nr. 11 und Art. 9 Abs. 2 Buchst. a stellen auf die Einwilligung der betroffenen Person ab. Die im Element zitierte Empfehlung 19.8 nennt nur Patient:innen (`spiritualNeedsAssessment.yaml:23–26`). Der Satz überträgt die Regel der Leitlinie auf Angehörige. Das ist eine fachliche Setzung, keine Aussage der Leitlinie und keine Festlegung der Rechtsgrundlage; Art. 9 Abs. 2 DSGVO kennt neben der Einwilligung weitere Grundlagen.

**`psychoOncologyContact`** (neu):

> Gespräche mit Angehörigen nur als erbrachte Unterstützung dokumentieren. Angaben zu Gesundheit oder Belastung der Angehörigen gehören nicht in dieses Element (dafür `caregiverBurden`).

**`socialSituation`** (neu):

> Angaben zu Familie und Bezugspersonen sind Daten über Dritte. Nur Beziehung bzw. Rolle erfassen (z. B. Ehepartner:in, Tochter), keine Namen, keine Kontaktdaten und keine Gesundheitsangaben der Bezugsperson.

**`advanceDirectiveDocument`** (neu):

> Eine Vorsorgevollmacht benennt eine bevollmächtigte Person. Deren Name und Kontaktdaten sind Daten Dritter und nur für die Behandlung zu nutzen. Für die Sekundärnutzung nur das Vorliegen des Dokuments übernehmen, nicht das Dokument.

**`coTreatingProviderContact`** (neu):

> Personenbezogene Daten der Mitbehandelnden; sie zeigen zugleich, wer die Patient:in behandelt. Nur dienstliche Kontaktdaten erfassen. Nach Möglichkeit auf einen Verzeichniseintrag verweisen (FHIR `PractitionerRole`, `Organization`) statt Name, Telefon und E-Mail frei einzutragen. Für die Sekundärnutzung nur Fachrichtung bzw. Rolle übernehmen.

**`responsiblePrimaryCarePhysician`** (neu):

> Benennt eine Ärzt:in oder Praxis (personenbezogene Daten der Leistungserbringer:in). Als Verweis auf einen Verzeichniseintrag führen. Für die Sekundärnutzung entfällt die Angabe oder wird auf „Hausarztpraxis benannt: ja/nein“ verkürzt.

**`survivorshipCarePlan`** (neu):

> Enthält der Plan Kontaktdaten von Behandelnden, sind das Daten Dritter (siehe `coTreatingProviderContact`).

Die Sätze zu `psychoOncologyContact` und `socialSituation` legen fest, was erfasst wird. Das ist eine fachliche Entscheidung und braucht die Zustimmung der Klinik.

### 3.3 Aufwand und Dateien

Aufwand S. Betroffen: 9 YAML-Dateien (`constraints_de`, bei den 51 veröffentlichten Elementen Zusatz in `provenance.history`; kein neuer Versionssprung, siehe 2.10), danach `catalog/*` und `docs/phases-overview.md` neu erzeugen, Eintrag in `docs/audit-log.md`. Mit dem Feld `privacy` wird dieselbe Aussage zusätzlich maschinenlesbar (`data_subject`).

Nicht Teil dieses Vorschlags: `data_flows` für die beiden Angehörigen-Elemente. Der Prüfbericht regt das an. Wer den Bogen ausfüllt und wohin er geht, muss die Klinik sagen; das lässt sich nicht aus den Quellen ableiten.

## 4 (c) Pflege und Laufzeit

### 4.1 Ausgangslage

- `next_revision_date`, `expiration_date`, `publication_date` sind in 112/112 Elementen leer; `provenance.reviewers` ebenso (Auszählung 2026-11-28).
- Letzter Prüflauf je Element laut `provenance.verification`: 82 Elemente 2026-10-15, 30 Elemente 2026-11-25.
- `docs/github-workflow.md:70` verlangt `next_revision_date` nur beim Statuswechsel. Einen Statuswechsel gab es noch nicht (112 × `AuthorDraft`).
- Das README nennt Förderer und Förderkennzeichen (`README.md:306`), aber keine Laufzeit. `DISCLAIMER.md` nennt keine Daten. Die Laufzeit steht nur auf der Projektseite der TU Dresden: 2026-01-01 bis 2029-12-31, erste Tranche bis 2028-03-31 (Q12). Ob die zweite Tranche bewilligt ist, ist nicht bestätigt.
- Die Seiten des Leitlinienprogramms Onkologie nennen keine Gültigkeitsdauer und keinen Termin der nächsten Fassung (Q15). Das Repo führt die Gültigkeit aber schon: S3-LL Lungenkarzinom 5.1 „maximal bis Mai 2031“, S3-LL Palliativmedizin 3.0 bis 2031-07-20 (`docs/methodology.md:239–240`; `README.md:247` nennt nur das Datum der Palliativmedizin-Leitlinie; extern nicht bestätigt). Diese Daten liegen zu weit entfernt, um als Prüftermin zu dienen. Neue Fassungen erschienen bisher in kürzeren Abständen (Palliativmedizin: 2.3 im März 2025 laut Leitlinienarchiv in Q15, 3.0 im Juli 2026 laut Repo). Die Prüfregel in 4.2 braucht deshalb eine eigene Frist.
- Bekannte Stichtage stehen in Issue #22 und in `docs/methodology.md:84`: OPS 2027 ab 2027-01-01 (9 Elemente mit OPS-Codes; extern nicht bestätigt), oBDS 3.1.0 mit geplanter Annahme durch die Landeskrebsregister ab 2027-04-01 (18 Elemente mit oBDS-Mapping; Q19). Die Gültigkeit der S3-LL Rauchen und Tabakabhängigkeit endete laut Repo am 2025-12-31 (2 Elemente; extern nicht bestätigt).

### 4.2 Prüfregel

1. **Anlass.** Ein Element wird geprüft, wenn eine neue Fassung einer dort zitierten Quelle erscheint (`evidence.guideline_references`), wenn sich ein gebundenes Codesystem oder ein gemappter Standard ändert (`value_set.codings`, `standard_mappings`), wenn ein Issue zum Element eingeht oder wenn sich der Status ändert. Die Stichtage führt die Beobachtungsliste aus Issue #22.
2. **Frist.** Ohne Anlass wird jedes Element spätestens 12 Monate nach dem letzten Release geprüft, das es enthält.
3. **Termin.** `next_revision_date` = Release-Datum plus 12 Monate. Gibt es für das Element einen früheren bekannten Stichtag, gilt dieser. Für den heutigen Stand hieße das: 9 Elemente mit OPS-Codes 2027-01-01; 18 Elemente mit oBDS-Mapping 2027-04-01 (`curativeTreatmentModality` steht in beiden Gruppen, zusammen sind es 26 Elemente); `smokingStatus` und `tobaccoCessationCounselling` zum nächsten Prüflauf; die übrigen 84 Release-Datum plus 12 Monate.
4. **Wer setzt den Termin.** Die Maintainer:in setzt ihn beim Release. Ein Skript schlägt die Werte vor. KI-Agenten schlagen nur vor (AGENTS.md Regeln 1 und 6). Sobald es ein klinisches Review-Board gibt (Issue #26), bestätigt es den Termin beim Statuswechsel.
5. **Überfällig.** `scripts/validate.py` meldet überfällige oder fehlende Termine als Warnung, nicht als Fehler. Das Skript kennt bisher nur `OK` und `FAIL`. Die Warnung ist neu zu bauen und darf den Rückgabewert nicht ändern, sonst schlägt die CI fehl (`.github/workflows/validate.yml:27`). Der Prüflauf listet die überfälligen Elemente im Audit-Log.
6. **`expiration_date`** bleibt leer, solange ein Element nicht zurückgezogen oder ersetzt ist. Das Förderende ist kein Ablaufdatum eines Elements.

Die 12 Monate sind eine Setzung, keine belegte Norm. Dafür spricht: Die bisherigen Prüfläufe lagen im Abstand von einem bis fünf Monaten (2026-05, 2026-10, 2026-11), Codesysteme wie OPS wechseln jährlich. Alternativen: 6 oder 24 Monate (Entscheidung E5).

Zwei Folgefragen:

- **Versionssprung.** Eine reine Terminänderung ist in der Tabelle `docs/howto-add-element.md:211–215` nicht genannt. Vorschlag: einen Satz ergänzen, dass Änderungen nur an `next_revision_date` und `provenance.verification` keinen Versionssprung auslösen.
- **`publication_date`.** 51 Elemente sind seit 2026-06-30 veröffentlicht (`v0.1.0-rc.1`), das Feld ist trotzdem leer. Vorschlag: beim Release mit dem Datum des ersten Releases füllen, das das Element enthält. Das ist ein eigener Punkt und nicht Teil von Paket 10.

### 4.3 Text für das README

Neuer Abschnitt vor „Förderhinweis“. Stellen mit **[E6]** hängen von der Entscheidung der Maintainer:in ab.

```markdown
## Pflege und Laufzeit

- **Verantwortlich:** Forschungsgruppe Digital Health, TU Dresden (Kontakt siehe unten). Rückmeldungen bitte als GitHub-Issue.
- **Laufzeit:** Der Katalog entsteht im Projekt MiHUB (BMFTR, Förderkennzeichen 01ZZ2506A). Laut Projektseite der TU Dresden läuft das Projekt vom 2026-01-01 bis 2029-12-31; die erste Tranche endet am 2028-03-31. **[E6]**
- **Was wir zusagen:** Bis zum Ende der bewilligten Förderung prüfen wir jedes Element mindestens alle 12 Monate und zusätzlich, wenn eine zitierte Leitlinie, ein Codesystem oder ein gemappter Standard in neuer Fassung erscheint. Den nächsten Prüftermin nennt jedes Element in `iso13972_metadata.next_revision_date`.
- **Was wir nicht zusagen:** eine Pflege über das Förderende hinaus, feste Antwortzeiten auf Issues und eine klinische Freigabe. Alle Elemente sind derzeit Entwürfe (`AuthorDraft`).
- **Was bleibt:** Veröffentlichte Fassungen bleiben über Zenodo abrufbar und zitierbar (Concept-DOI [10.5281/zenodo.21083229](https://doi.org/10.5281/zenodo.21083229)). Endet die Pflege, steht das an dieser Stelle; die Elemente erhalten dann keinen neuen Prüftermin.
```

Zu „Was bleibt“: Zenodo sagt die Aufbewahrung für die Lebensdauer des Repositoriums zu und nennt eine Nachfolgeregelung nach bestem Bemühen (Q13). Eine eigene Zusage der TU Dresden zur Archivierung ist nicht bekannt.

Der Punkt „Was wir zusagen“ ist eine Verpflichtung der Forschungsgruppe. Ob sie so abgegeben wird, entscheidet die Maintainer:in mit der Projektleitung (E6).

### 4.4 Aufwand und Dateien

| Schritt | Dateien | Aufwand |
| --- | --- | --- |
| Regel festhalten | `docs/github-workflow.md` (§5), `docs/howto-add-element.md` (§C, ein Satz), `docs/methodology.md` (§7 Pflege-Lebenszyklus) | S |
| README-Abschnitt | `README.md` | S |
| Termine setzen (per Skript; ob eine Sammelfreigabe als Metadaten-Änderung genügt, entscheidet die Maintainer:in nach AGENTS.md Regel 1) | 112 × `elements/**/*.yaml` → `iso13972_metadata.next_revision_date` | S |
| Warnung | `scripts/validate.py` (Schätzung: etwa 20 Zeilen; bisher ohne Warnstufe), `README.md` (Befehlsübersicht) | S |
| Sichten | `derived/fhir-logical-model/*` (der Generator gibt `nextRevisionDate` schon aus, `scripts/build-fhir-logical-models.py:599–600`); optional Spalte `next_revision_date` in `scripts/build-catalog.py` und `catalog/*` | S |
| Beobachtungsliste | Issue #22 bzw. `docs/standards-watchlist.md` | S |
| Nachweis | `docs/audit-log.md`, `CHANGELOG.md` | S |

Gesamt S–M. Ein zeitgesteuerter CI-Lauf ist nicht empfohlen: GitHub hat den zeitgesteuerten `link-check.yml` wegen Inaktivität deaktiviert (`docs/audit-log.md` §16.9).

## 5 (d) DISCLAIMER.md

### 5.1 Was offen ist

**Status und Form**

1. Kommentar `DISCLAIMER.md:1–5` und Banner `:9–12` kennzeichnen die Datei als Entwurf ohne Freigabe.
2. Die Freigabe durch das Justiziariat fehlt.
3. Die Freigabe durch die oder den DSB fehlt (`docs/go-public-checklist.md:8`, nicht abgehakt).
4. Die Datei trägt keine Fassung, kein Datum und keinen Vermerk, welche Stelle freigegeben hat. Letzte Änderung laut `git log`: 2026-06-30.
5. Der Entwurf liegt unveränderlich in beiden Zenodo-Fassungen (`v0.1.0-rc.1`, `v0.1.0-rc.2`); die Datei ist nicht vom Archiv ausgenommen (`.gitattributes:16` führt sie unter den behaltenen Dateien).
6. `docs/go-public-checklist.md:3` nennt das Repo „derzeit privat“. Es ist öffentlich. Der Blocker `:8` wurde also nicht erfüllt, bevor das Repo öffentlich wurde.

**Inhalt (Punkte für die Prüfung; keine rechtliche Bewertung des Agenten)**

7. Abschnitt 2 (`:41`, `:114`): Die Codes seien nicht vollständig gegen Terminologieserver geprüft. `README.md:28` und `:256` beschreiben den Stand genauer (am MII TermServ geprüft, außer ICF, MedDRA und KDL). Wortlaut angleichen.
8. Abschnitt 3 (`:51`, `:125`): Verweis auf Art. 2 Nr. 1 MDR. Diese Nummer definiert das Medizinprodukt; die Zweckbestimmung ist in Art. 2 Nr. 12 definiert (Q14). Art. 2 Nr. 1 nennt allerdings die „spezifischen medizinischen Zwecke“; der Verweis ist also nicht falsch. Prüfen lassen, ob Nr. 12 ergänzt werden soll.
9. Abschnitt 4 (`:62`, `:137`): Die DSGVO-Beurteilung bleibt bei der einsetzenden Organisation. Kommt das Feld `privacy`, braucht es einen Satz, dass diese Einstufung eine Planungshilfe ist und keine Rechtsbewertung.
10. Abschnitt 6 (`:75`, `:150`): Verweis auf § 309 Nr. 7 BGB. Offen ist, wer mit „Autor:innen und ihre Einrichtung“ gemeint ist und welches Recht gilt.
11. Abschnitt 7 (`:80`, `:155`): keine Aussage zur Pflege. Verweis auf den neuen README-Abschnitt (4.3) ergänzen.
12. Abschnitt 8 (`:84–90`, `:160–167`): Drittinhalte. Paket 7 schlägt einen neuen Text vor (Terminologien, wörtliche Zitate, Marken). Zusammen vorlegen. Stand 2026-11-28: Der neue Text steht im Arbeitsstand bereits in beiden Sprachfassungen (nicht eingecheckt; dort `:84–112` und `:182–210`). Vorzulegen ist diese Fassung.
13. Die Datei erwähnt den KI-Einsatz nicht (Suche nach „KI“, „AI_USAGE“: kein Treffer). README und `AI_USAGE.md` legen ihn offen. Zu entscheiden: Verweis aufnehmen oder nicht.
14. Es steht nicht da, welche Sprachfassung gilt, wenn Englisch und Deutsch voneinander abweichen.

**Folgen in anderen Dateien**

15. `README.md:17` sagt „Es gelten `DISCLAIMER.md` und Abschnitt 5 der `LICENSE`“, obwohl die Datei sich selbst als nicht gültigen Rechtstext bezeichnet. Der englische Satz in `README.md:19` verweist ebenfalls ohne Entwurfsvermerk auf die Datei.
16. Sechs weitere Stellen verweisen ohne Entwurfsvermerk auf die Datei: `README.md:283`, `CONTRIBUTING.md:85`, `CITATION.cff:11`, `AGENTS.md:96`, `.github/copilot-instructions.md:48`, `docs/releases/v0.2.0-rc.1.md:5`.

**Datenschutz im Repo selbst (gehört zur Freigabe durch die oder den DSB, steht nicht im DISCLAIMER)**

17. `docs/audit-log.md` §16.6 Nr. 18 ist offen: Der Mappen-Auszug `docs/reviews/2026-10-13-erhebungen.md` nennt in fünf Zeilen den Namen einer kommentierenden Person.

### 5.2 Was vor dem nächsten Release geschehen muss

| Nr. | Schritt | Wer | Dateien |
| --- | --- | --- | --- |
| 1 | Entscheiden: Release `v0.2.0-rc.1` mit Entwurf oder erst nach Freigabe (E7) | Maintainer:in | – |
| 2 | Vorlage an Justiziariat und DSB: beide Sprachfassungen, die Punkte 7–14, der Text aus Paket 7 zu Abschnitt 8, Punkt 17 | Maintainer:in | – |
| 3 | Zwischenlösung im README, bis die Freigabe vorliegt | Maintainer:in | `README.md:17` |
| 4 | Checkliste berichtigen: Repo ist öffentlich, Freigabe steht aus; offenen Punkt als Issue führen (vgl. `docs/audit-log.md` §16.9) | Maintainer:in | `docs/go-public-checklist.md:3`, `:8` |
| 5 | Release-Notizen und Zenodo-Beschreibung nennen den Status der Datei | Maintainer:in | `docs/releases/v0.2.0-rc.1.md`, `CHANGELOG.md` |
| 6 | Nach der Freigabe: Kommentar und Banner entfernen; Zeile „Fassung, Datum, freigegeben durch (Stelle, keine Namen)“ ergänzen; Verweise aus Punkt 16 prüfen; Audit-Log | Maintainer:in | `DISCLAIMER.md:1–12`, `docs/audit-log.md` |

Vorschlag für `README.md:17`, letzter Satz des Kastens:

> Es gilt Abschnitt 5 der [`LICENSE`](LICENSE). [`DISCLAIMER.md`](DISCLAIMER.md) ergänzt ihn als Entwurf; die Freigabe durch Justiziariat und Datenschutz der TU Dresden steht aus.

Der englische Satz in `README.md:19` („See `DISCLAIMER.md`“) erhält entsprechend den Zusatz „(draft, sign-off pending)“.

Aufwand im Repo: S. Die Dauer der Prüfung durch Justiziariat und DSB ist nicht bekannt. Der Agent kann die Freigabe nicht einholen.

## 6 Entscheidungen für die Maintainer:in

| Nr. | Frage | Optionen | Empfehlung |
| --- | --- | --- | --- |
| E1 | Feld `privacy` einführen? | (a) Feld mit vier Merkmalen wie in 2.9; (b) nur eine Liste in `docs/`, kein Schemafeld; (c) abwarten, bis die oder der DSB Stellung nimmt | (a) in zwei Stufen: jetzt Schritte 1–2 aus 2.10, das Schemafeld nach Sichtung der 40 markierten Elemente durch Klinik und DSB |
| E2 | Werteliste `sensitivity` | (a) sechs Werte wie vorgeschlagen; (b) zusätzlich „Befundmitteilung/Prognose“; (c) zusätzlich „Lebensstil/Sucht“ | (a); (b) als eigenes Thema für das Portal in AP7 |
| E3 | Freigabeweg für die 112 Vorschläge | (a) alle einzeln; (b) 40 markierte einzeln, 72 unmarkierte als Block; (c) alle als Block mit `status: vorschlag` | (b); AGENTS.md Regel 1 verlangt bei inhaltlichen Änderungen die Freigabe je Element, die Blockfreigabe der 72 ist deshalb eine bewusste Entscheidung der Maintainer:in |
| E4 | Sätze zu Daten Dritter (3.2) | (a) alle neun übernehmen; (b) zuerst vier (`caregiverBurden`, `caregiverBurdenScore`, `coTreatingProviderContact`, `responsiblePrimaryCarePhysician`), die übrigen nach Klinik-Votum; (c) erst mit dem Feld `privacy` | (b) |
| E5 | Prüffrist | 6, 12 oder 24 Monate; Termin je Release oder je Element | 12 Monate, Termin je Release, frühere Stichtage aus Issue #22 |
| E6 | Welche Laufzeit und welche Zusage nennt das README? | (a) beide Daten wie auf der Projektseite (2029-12-31, erste Tranche bis 2028-03-31); (b) nur 2029-12-31; (c) kein Datum, nur „bis zum Ende der bewilligten Förderung“ | (a), mit der Zusage „bis zum Ende der bewilligten Förderung“; die Zusage vorher mit der Projektleitung abstimmen |
| E7 | Release `v0.2.0-rc.1` und DISCLAIMER | (a) Release mit Entwurf und klarer Kennzeichnung; (b) Release erst nach Freigabe | (a), weil es ein Release Candidate ist; Vorlage an Justiziariat und DSB sofort |
| E8 | Wer bestätigt `privacy` als `geprueft`? | Rollen benennen (Klinik je Phase; DSB welcher Einrichtung) | zusammen mit Issue #26 klären |

## 7 Offene Punkte und Grenzen dieses Vorschlags

- Die Einstufung in 2.7 beruht auf dem Wortlaut der Elemente. Sie ist nicht klinisch und nicht datenschutzrechtlich geprüft.
- Die Annahmen zu Dokumenten (Kopfdaten, Namen der Behandelnden) und zu den Kontaktdaten im `survivorshipCarePlan` sind nicht aus dem Katalog belegt. Die Annahme zur Vorsorgevollmacht ist belegt (`advanceDirectiveDocument.yaml:40`, `:70–71`).
- Nicht bestätigt sind die in Abschnitt 1 genannten Punkte: ISO 25237 (Normtext), Endfassungen der EDPB-Vorlage und der EDPB-Leitlinien 01/2025, Geltungsbereich und Aktualität der DSFA-Listen für öffentliche Stellen in Sachsen, OPS 2027 und die Gültigkeitsdaten im AWMF-Register (extern), Landesrecht, Gendiagnostikgesetz. Der „Digital Omnibus“ ist nicht verabschiedet (Q18).
- Ob die zweite Fördertranche bewilligt ist, steht auf der Projektseite nicht.
- Für 58 Elemente fehlen `data_flows`. Die abgeleiteten Merkmale in 2.3 sind deshalb unvollständig.
- Bei der Umsetzung gelten AGENTS.md Regel 3 (Audit-Log), Regel 4 (Zähler und Verweise in README, Methodik, Phasenübersicht) und Regel 5 (Glossar).
- Das Arbeitsverzeichnis wurde am 2026-11-28 laufend geändert. Die Gegenprüfung hat die Angaben `Datei:Zeile` am selben Tag im Arbeitsverzeichnis nachgeschlagen. Für dieses Dokument sind sie auf den Commit `fda8c99` umgerechnet (Abschnitt 9). Im Arbeitsstand liegen einige Stellen an anderer Zeile.

## 8 Änderungen der Gegenprüfung

Geprüft am 2026-11-28 durch einen zweiten KI-Agenten. Verfahren: Zählungen mit eigenem Skript über alle 112 YAMLs; Tabelle 2.7 aus diesem Dokument neu ausgezählt; Schema-Entwurf im Arbeitsspeicher getestet; Quellen erneut geöffnet (DSK-Liste, WP 248, sächsische Liste, TMF-Leitfaden und MII-Mustertext als PDF gelesen; DSGVO und MDR im deutschen Amtsblatt-Text; FHIR-R4-Seiten; MII-Modul Person über die GitHub-API). Im Repo wurde nichts geändert.

**Berichtigt**

| Stelle | Vorher | Jetzt | Grund |
| --- | --- | --- | --- |
| 3.2, Satz für `caregiverBurden` und `caregiverBurdenScore` | Information „vor der Erhebung“, auch im Fall des Art. 14 | Zeitpunkt der Erhebung (Art. 13), sonst Art. 14 | Art. 13 Abs. 1 nennt den Zeitpunkt der Erhebung, Art. 14 Abs. 3 eine Frist nach Erlangung der Daten (Q1) |
| 5.1 Nr. 15 und 16 | fünf weitere Verweise ohne Entwurfsvermerk | sechs; `AGENTS.md:96` fehlte, dazu der englische Satz in `README.md:19` | eigene Suche nach „DISCLAIMER“ im Repo |
| 4.1, Leitlinien | aus den Leitlinienseiten lasse sich kein Prüftermin ableiten | das Repo führt die Gültigkeit schon (2031); sie taugt nur nicht als Prüftermin | `docs/methodology.md:239–240`, `README.md:247` |
| 2.7, 3.1, 7: `advanceDirectiveDocument` | bevollmächtigte Person als Annahme ohne Beleg im Element | belegt | `advanceDirectiveDocument.yaml:40` und `:70–71` |
| 2.7, 3.1, 3.2, 7: `survivorshipCarePlan` | „Kontaktdaten der Behandelnden“ laut Definition | Definition sagt nur „Kontaktdaten“; wessen, ist eine Annahme | `survivorshipCarePlan.yaml:9` |
| 1, EDPB und „Digital Omnibus“ | nicht abrufbar, Stand unbekannt | zwei EDPB-Seiten und die Seite des Parlaments geöffnet; Stand eingetragen (Q16–Q18) | eigener Abruf |
| 2.1 | alle Angaben seien Gesundheitsdaten, 112-mal „ja“ | fast alle; Ausnahmen genannt | drei Elemente betreffen Behandelnde; die Einordnung ist Sache der oder des DSB |
| 2.2, 2.3, 2.4: DSK-Liste Nr. 2 und Nr. 16 | Nr. 2 ohne Bedingung; Nr. 16 ohne „innovative Nutzung“ | Bedingungen ergänzt | Wortlaut von Q2, S. 1 und S. 4 |
| 2.2, Belege für `freitext` und `sozial-wirtschaftlich` | Q3 Kriterium 4 und Q6 Abschnitt 1.3 als direkte Belege | nur sinngemäß bzw. mit Einschränkung | Q3 meint private Dokumente der Betroffenen; Q6 meint identifizierende Daten allgemein |
| 2.4, `TBOO` und HL7-Codes | ungenaue Umschreibung | an die Definition in Q9 angepasst; Hinweis der Wertemenge ergänzt | Text der Wertemenge |
| 5.1 Nr. 5 und Nr. 8 | `.gitattributes:16` „nimmt ins Archiv“; MDR-Fundstelle als möglicher Fehler | Zeile 16 ist ein Kommentar; der Verweis auf Art. 2 Nr. 1 ist nicht falsch | `.gitattributes`; Q14 |
| 2.10, Text für `docs/methodology.md` | nur `wishToDie` genannt; „geplant“ ohne Vorbehalt | `dyingPhaseDiagnosed` genannt; „geplant“ nur nach Entscheidung E1 | `dyingPhaseDiagnosed.yaml:138–152`; Regel 1 |
| 3.1, `dyspneaIntensityNrs` und `painIntensityNrs` | Auskunftsperson pauschal | Fundstellen und Ausschluss der Fremdeinschätzung genannt | `dyspneaIntensityNrs.yaml:7–8`, `painIntensityNrs.yaml:140–141` |
| 3.2, Satz für `spiritualNeedsAssessment` | Einverständnis der Angehörigen „nötig“ | „einzuholen“, als fachliche Setzung gekennzeichnet | die Leitlinie nennt nur Patient:innen; die Rechtsgrundlage legt die einsetzende Stelle fest |
| 4.1, 4.2: Stichtage | Überschneidung nicht ausgezählt; „seit 2025-12-31 abgelaufen“ | 26 Elemente mit OPS oder oBDS, 84 übrige; Gültigkeit endete am 2025-12-31 | eigene Auszählung; Wortlaut im Repo |

**Ergänzt**

- Quellen Q16 bis Q19; Hinweise zur Abrufbarkeit bei Q1, Q5, Q8, Q11, Q14, Q15.
- Zwei weitere Punkte unter „Nicht bestätigt“: OPS 2027 und AWMF-Register.
- Drei Grenzfälle in 2.8: `administrativeGender`, `caregiverBurden`, ein Wert für `identifiability` bei zwei Betroffenengruppen.
- 2.9: Ergebnis der wiederholten Schema-Prüfung; Lücke bei `status: geprueft` ohne `reviewed_by` mit getesteter Bedingung.
- 4.2 und 4.4: `scripts/validate.py` hat bisher keine Warnstufe.
- 4.3, 4.4, E3, E6: Hinweise, was die Maintainer:in selbst entscheiden muss (Zusage im README, Sammelfreigabe, Blockfreigabe).
- 7: Hinweis auf das laufend geänderte Arbeitsverzeichnis.

**Entfernt**

Nichts. Keine Aussage wurde widerlegt.

**Ohne Änderung bestätigt**

Die Zahlen aus dem Repo (112/112 leere Termine, 58 Elemente ohne `data_flows`, 82 und 30 Prüfläufe, 9 OPS, 18 oBDS, 2 Tabak-Leitlinie, 19/7/16/1/1 abgeleitete Merkmale); die Zahlen des Vorschlags (40/72, 25 mit `sensitivity`, davon 17 ohne `data_flows`, 11 palliativ; 97 von 112 im Abgleich); Schema-Zeilen, DISCLAIMER-Zeilen, Sichtbarkeit des Repos; DSK-Liste (Version, Datum, 17 Einträge); DSGVO Art. 4, 9, 13, 14, 35; WP 248 (Daten, Kriterien 4 und 7, Zwei-Kriterien-Regel); TMF-Leitfaden (Kapitel und Seiten); MII-Mustertext (Versionen, Abschnitte 1.3 und 1.4); MII-Profil `PatientPseudonymisiert`; FHIR R4 (Security Labels, `QuestionnaireResponse`, `Observation`); DIN-Projektseite zu ISO 25237; Projektseite der TU Dresden; Zenodo-Richtlinie; MDR Art. 2 Nr. 1 und 12.

**Weiter nicht bestätigt**

Normtext ISO 25237; Endfassungen der EDPB-Vorlage und der EDPB-Leitlinien 01/2025; geltende DSFA-Liste für öffentliche Stellen in Sachsen; OPS 2027 und die Gültigkeitsdaten der Leitlinien an der Primärquelle; die Angaben des Erstautors zu nicht erreichbaren Seiten (ISO HTTP 403 bestätigt, HIPAA nicht geprüft); dass der Erstautor alle 112 Elemente gelesen hat (nicht prüfbar). Die Gegenprüfung hat Bezeichnung, Anfang der Definition und Einschränkungen von 90 Elementen gegen die Einstufung gelesen: alle 78 der Phasen Hausarzt, Palliativ und Surveillance und 12 der Nachsorge. Die übrigen 22 Nachsorge-Elemente hat sie nur über Datentyp und Zählung geprüft.

## 9 Anpassungen bei der Aufbereitung für das Repo (2026-11-28)

Ein dritter KI-Agent hat den geprüften Vorschlag für die Ablage im Repo aufbereitet. Kopf und Kurzfassung sind neu. Der frühere Überblick steht jetzt in Abschnitt 0. Die Abschnitte 1 bis 8 sind inhaltlich übernommen; fachliche Aussagen sind nicht hinzugekommen. Im Repo wurde dabei nichts geändert.

**Zeilenangaben auf `fda8c99` umgerechnet**

Der geprüfte Vorschlag nannte Zeilen aus dem Arbeitsverzeichnis vom 2026-11-28. Dort hatten sich einige Dateien gegenüber dem Commit schon verschoben. Diese Angaben sind umgerechnet:

| Datei | Im geprüften Vorschlag | In `fda8c99` |
| --- | --- | --- |
| `elements/palliative/wishToDie.yaml` | 123; 129–134 | 122; 128–133 |
| `elements/primary-care/socialSituation.yaml` | 210–212 | 209–211 |
| `elements/palliative/painIntensityNrs.yaml` | 141–142 | 140–141 |
| `elements/palliative/dyingPhaseDiagnosed.yaml` | 138–151 | 138–152 (der Block `issues` endet in Zeile 152) |
| `docs/howto-add-element.md` | 210; 213–217; 215 | 208; 211–215; 213 |
| `README.md` | 251; 260; 287; 310 | 247; 256; 283; 306 |
| `AGENTS.md` | 97 | 96 |
| `scripts/build-fhir-logical-models.py` | 616–617 | 599–600 |

Alle übrigen Angaben `Datei:Zeile` stimmen in `fda8c99` mit dem genannten Inhalt überein (jede Stelle einzeln nachgeschlagen).

Eine Angabe ist dabei genauer gefasst: `README.md:247` nennt nur die Gültigkeit der S3-Leitlinie Palliativmedizin. „Maximal bis Mai 2031“ für die S3-Leitlinie Lungenkarzinom steht nur in `docs/methodology.md:239` (Abschnitt 4.1).

**Wo der Arbeitsstand vom 2026-11-28 von `fda8c99` abweicht**

- `DISCLAIMER.md`: § 8 ist in beiden Sprachfassungen erweitert (Paket 7; Arbeitsstand `:84–112` und `:182–210`). Die deutsche Fassung beginnt dadurch 22 Zeilen später. Kommentar und Banner (`:1–12`) sind unverändert; ein Verweis auf den KI-Einsatz fehlt weiter.
- `README.md`: Der Abschnitt „Lizenz“ heißt „Lizenz und Drittinhalte“ und ist länger. Das Förderkennzeichen steht im Arbeitsstand in Zeile 354 statt 306. Die Zeilen 17, 19 und 28 sind unverändert. Einen Abschnitt „Pflege und Laufzeit“ gibt es nicht.
- 112 YAML-Dateien: `iso13972_metadata.language` ist `[de]`; `provenance.history` trägt dazu einen Zusatz. Unterhalb dieser Stelle weichen die Zeilen im Arbeitsstand ab.
- `catalog/data-dictionary.csv`: 33 statt 25 Spalten. Eine Spalte für `privacy` oder `next_revision_date` gibt es nicht. `scripts/build-catalog.py --check` meldet alle generierten Sichten als aktuell.
- `scripts/validate.py` ist geändert, kennt aber weiter nur `OK` und `FAIL`. `.github/workflows/validate.yml:27` ruft es unverändert auf.
- Unverändert: `docs/methodology.md:139` und `:185`, `docs/go-public-checklist.md`, `docs/github-workflow.md:70`. Das Schema hat kein Feld `privacy` und kein `if`/`then`.

**Am Arbeitsstand nachgezählt (eigenes Skript, 2026-11-28)**

112 Elemente (followup 34, surveillance 20, palliative 20, primarycare 38); `next_revision_date`, `expiration_date`, `publication_date` und `provenance.reviewers` leer in 112/112; 112 × `AuthorDraft`; 58 Elemente ohne `data_flows` (followup 21, palliative 19, surveillance 18); ePA 16, Patientenportal 1, Forschung 1; 19 Elemente mit Datumstyp; letzter Prüflauf 82 × 2026-10-15 und 30 × 2026-11-25; Versionen 35 × 0.1.1 und 16 × 0.2.0; 7 der 9 Elemente aus 3.1 ohne `constraints_de`.

**Nicht erneut geprüft**

Die externen Quellen Q1 bis Q19, die Sichtbarkeit des Repos, die Einstufung der 112 Elemente in 2.7 und der Schema-Entwurf in 2.9. Hier gilt der Stand der Gegenprüfung (Abschnitt 8).

**Gekürzt**

Ein Satz zum Ablageort der Hilfsskripte in 2.5.
