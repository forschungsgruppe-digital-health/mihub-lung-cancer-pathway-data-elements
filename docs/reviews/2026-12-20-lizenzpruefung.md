# Lizenzprüfung der Terminologien im Datenelement-Katalog (2026-12-20)

> **Momentaufnahme (datiert, unveränderlich).** Auftrag der Maintainer:in (2026-12-20): Lizenzbedingungen der genutzten Terminologien prüfen, Verstöße feststellen und Behebung vorschlagen; Forschungs- und nicht-kommerzieller Kontext; Umsetzung in eigenem Branch und PR.
>
> **KI-Unterstützung:** Claude Code (Opus 5.5) mit einem KI-Sub-Agenten für Recherche und Bericht (Abschnitte 1–8) und einer Gegenprüfung der tragenden Klauseln an den Primärquellen (Abschnitt 9). Keine Person hat die rechtlichen Einordnungen geprüft. Offenlegung: `AI_USAGE.md`. **Keine Rechtsberatung.**
>
> **Umsetzung:** Abschnitt 9 und `docs/audit-log.md` §21. MedDRA-Codes sind in diesem Bericht entfernt (Entscheidung der Maintainer:in).

Stand: 2026-12-20. Geprüft: Branch `dev`, Commit `dbe4172`; dazu `main` und die Tags `v0.1.0-rc.1` und `v0.1.0-rc.2`.
Alle Webquellen wurden am 2026-12-20 gelesen, sofern nichts anderes dabeisteht.

Diese Prüfung ist KI-gestützt erstellt und keine Rechtsberatung. Sie trennt belegte Tatsachen von offenen Rechtsfragen. „Nicht bestätigt“ heißt: Es gab keine lesbare Primärquelle. Am Repository wurde nichts geändert, niemand wurde angeschrieben, keine Lizenz wurde angenommen.

Nicht Teil der Prüfung: Leitlinienzitate und Fragebogeninhalte.

---

## 1 Übersicht

**Bedeutung der Einstufung**

- **VERSTOSS:** Der Wortlaut einer Bedingung ist nachweislich nicht eingehalten.
- **RISIKO:** Es hängt an einer fehlenden Tatsache oder einer offenen Rechtsfrage. Sie ist genannt.
- **KONFORM:** Die gelesenen Bedingungen sind eingehalten.

### Aktueller Stand (`dev`)

| Terminologie | Status | Grund in einem Satz | Empfohlene Behebung |
| --- | --- | --- | --- |
| LOINC | **VERSTOSS** (leicht behebbar) | Der Pflichthinweis ist da, aber in drei erzeugten Dateien und vielen Hinweistexten stehen LOINC-Codes ohne den vorgeschriebenen LOINC-Namen, und vier Dritthinweise fehlen. | `scripts/build-catalog.py` gibt Code **und** Namen aus; Namen in Hinweistexten ergänzen; `NOTICE.md` erweitern. |
| ICF | **VERSTOSS** (leicht behebbar) | Drei von vier Titeln weichen vom amtlichen Titel ab; Änderungen sind verboten. | Drei `display`-Werte auf den amtlichen Titel setzen. |
| RadLex (nur `docs/screening`) | **VERSTOSS** (nur Hinweis fehlt) | Die Lizenz erlaubt die Weitergabe, verlangt aber Hinweis und Lizenztext; beides fehlt. | Abschnitt in `NOTICE.md` mit Link zur Lizenz. |
| SNOMED CT | **RISIKO** (klein), dazu ein sicherer Formmangel | Inhaltlich sind alle 175 Codes und Namen vom frei lizenzierten Global Patient Set gedeckt; der dafür nötige Lizenzhinweis fehlt. | Auf das Global Patient Set (CC BY-ND 4.0) stützen, Datei abgleichen, Hinweis einfügen, einen deutschen Begriff streichen. |
| MedDRA | **RISIKO** | Ein Vertragsverstoß liegt nur vor, wenn die TU Dresden oder das Projekt MedDRA abonniert hat; das ist nicht bekannt. | Codes entfernen, CTCAE-Begriffe mit NCI als Quelle nennen, auf das MII-ValueSet verweisen. |
| ATC | **RISIKO** | Das deutsche Impressum verlangt für jede öffentliche Wiedergabe eine Genehmigung, das Werk heißt aber zugleich „amtliche Fassung“. | Genehmigung beim AOK-Bundesverband anfragen; bis dahin behalten und klar ausnehmen. |
| KDL | **RISIKO** (klein) | Der DVMD beansprucht das Urheberrecht, veröffentlichte Nutzungsbedingungen wurden nicht gefunden. | Beim DVMD schriftlich nachfragen; bis dahin behalten. |
| ICD-O-3 (deutsch) | **RISIKO** (klein) | Alle 11 Titel sind unverändert; offen sind die weltweite Abrufbarkeit und ein Genehmigungsvorbehalt. | Beim BfArM nachfragen; Quellenangabe vervollständigen. |
| NCI Thesaurus (nur `docs/screening`) | **RISIKO** (klein) | CC BY 4.0 erlaubt die Nutzung, die Namensnennung fehlt. | Abschnitt in `NOTICE.md`. |
| DICOM (nur `docs/screening`) | **RISIKO** (klein) | Die Nutzung ist frei, für Textauszüge nennt NEMA ein Anfrageformular; ob das für 23 Code-Einträge gilt, ist offen. | Quellenhinweis in `NOTICE.md`. |
| ICD-10-GM, OPS | **KONFORM**, Quellenangabe unvollständig | Alle Titel sind unverändert; `NOTICE.md` enthält nur eine Kurzform der geforderten Angaben. | Vollständigen Text des Anhangs übernehmen. |
| UCUM | **KONFORM**, Angaben veraltet | Nur vier Einheiten, unverändert; es gilt inzwischen Lizenzversion 1.2. | Version und Vermerk aktualisieren. |
| HL7 FHIR | **KONFORM** | Nur Adressen und Pfade. | Keine. |

### Bereits veröffentlichter Stand (`main`, `v0.1.0-rc.1`, `v0.1.0-rc.2`, Zenodo)

| Punkt | Status | Grund |
| --- | --- | --- |
| LOINC | **VERSTOSS** | Pflichthinweis fehlt ganz, mehrere Namen sind verändert. |
| ICF, ICD-O-3 | **VERSTOSS** | Amtliche Titel verändert, Quellenangabe fehlt. |
| SNOMED CT | **RISIKO, deutlich größer als in `dev`** | Nur 15 von 60 Einträgen tragen einen offiziellen Namen; kein Hinweis, keine Ausnahme von CC BY 4.0. |
| ICD-10-GM, OPS | **VERSTOSS** (Quellenangabe) | Die geforderte Quellenangabe fehlt. |
| ATC, MedDRA, KDL | **RISIKO** | Wie oben, zusätzlich ohne jede Ausnahme von CC BY 4.0. |

**Wichtigster Schritt dort:** den korrigierten Stand bald als neues Release veröffentlichen und die Zenodo-Beschreibungen der beiden alten Versionen ergänzen (Abschnitt 5).

### Hilft „Forschung, nicht kommerziell“?

Nur begrenzt.

- **Es hilft** bei ATC (das WHO-Zentrum verbietet nur die *kommerzielle* Verbreitung) und bei den Gebühren für MedDRA und SNOMED CT.
- **Es hilft nicht** bei LOINC, ICF, ICD-O-3 und RadLex. Deren Pflichten gelten für alle.
- **Die Forschungsschranken des Urheberrechtsgesetzes tragen eine weltweite, dauerhafte Veröffentlichung nicht:** § 60c UrhG erlaubt bis zu 15 % eines Werkes nur für einen abgegrenzten Personenkreis oder zur Qualitätsprüfung. § 60d betrifft Text und Data Mining. § 87c Abs. 1 erlaubt für die Forschung nur die *Vervielfältigung* wesentlicher Datenbankteile.
- **Das Repository selbst ist nicht auf nicht-kommerzielle Nutzung beschränkt.** CC BY 4.0 erlaubt auch kommerzielle Nutzung und Änderung. Deshalb muss klar bleiben, dass CC BY 4.0 nicht für die Terminologien gilt.

---

## 2 Wie gezählt wurde

- **Datenelemente:** alle `value_set.codings[]` in `elements/*/*.yaml` mit einem YAML-Parser gelesen (112 Elemente). Jeder Eintrag hat einen Anzeigetext.
- **Entwürfe:** dieselbe Auswertung für alle YAML-Dateien unter `docs/`.
- **Freitext:** Suche nach Codemustern in allen versionierten Textdateien, bei SNOMED CT und LOINC mit Prüfziffer. Diese Zahlen sind Kandidaten und können einzelne Fehltreffer enthalten.
- **Vergleich der Texte:** SNOMED CT gegen tx.fhir.org und tx.fhir.de (International Edition 2026-07-01); LOINC gegen LOINC 2.83; ICD-10-GM, OPS, ATC und KDL gegen tx.fhir.de; ATC zusätzlich gegen das amtliche PDF 2026; ICD-O-3 und ICF gegen die Online-Fassungen des BfArM.

| System | Codings in `elements/` | verschiedene Codes | Codings in Entwürfen unter `docs/` | Anzeigetext |
| --- | ---: | ---: | ---: | --- |
| SNOMED CT | 211 | 175 | 1 023 | 175 von 175 und alle Entwürfe gleich der englischen Vorzugsbezeichnung |
| LOINC | 62 | 55 | 167 | alle gleich dem offiziellen Namen |
| KDL | 58 | 33 | 35 | `elements/` unverändert; Entwürfe nicht verglichen |
| ICD-10-GM | 28 | 22 | 42 | `elements/` unverändert; Entwürfe nicht verglichen |
| OPS | 18 | 14 | 64 | `elements/` unverändert; Entwürfe nicht verglichen |
| ATC | 11 | 11 | 50 | alle unverändert |
| ICD-O-3 | 11 | 11 | 5 | `elements/` unverändert, Entwürfe wortgleich damit |
| ICF | 4 | 4 | 2 | **3 von 4 verändert**; im Entwurf 1 von 2 |
| MedDRA | 3 | 3 | 5 | englische Begriffe; amtlicher Wortlaut nicht prüfbar |
| DICOM | 0 | 0 | 23 | nicht verglichen |
| RadLex | 0 | 0 | 14 | nicht verglichen |
| NCI Thesaurus | 0 | 0 | 2 | nicht verglichen |

Im Freitext kommen deutlich mehr Codes vor, zum Beispiel rund 1 530 verschiedene SNOMED-CT-Kandidaten und 271 fünfstellige LOINC-Codes, überwiegend in `docs/reviews/2026-12-03-quellen-extraktion/` und `docs/screening/`.

**Kein Massenbestand gefunden:** keine ValueSet-Expansionen, keine kopierten Hierarchien, keine kopierten Definitionen.

Außerdem enthält `docs/screening/datenelement-erhebung-screening.xlsx` (Blatt „Codes“) rund 160 SNOMED-CT-, 22 LOINC-, 19 KDL- und 14 RadLex-Einträge. Die Mappe trägt keinen Hinweis auf Rechte Dritter.

---

## 3 Einzelprüfung

### 3.1 SNOMED CT

**Rechteinhaber:** SNOMED International (IHTSDO).

**Zwei mögliche Grundlagen**

1. **Global Patient Set (GPS), CC BY-ND 4.0.** Seit 2026 umfasst es alle Konzepte der International Edition: Codes, Fully Specified Names und englische Vorzugsbezeichnungen.
   - Umfang: „[Zitat entfernt, siehe Fundstelle]“ (https://ihtsdo.freshdesk.com/support/solutions/articles/4000146248-what-is-the-scope-of-the-gps-)
   - Lizenz: gilt für „[Zitat entfernt, siehe Fundstelle]“ (https://ihtsdo.freshdesk.com/support/solutions/articles/4000146025-how-is-the-gps-licensed-)
   - Nicht enthalten: Beziehungen, Hierarchien, weitere Bezeichnungen, Erweiterungen, Übersetzungen. Übersetzen geht nur mit Zustimmung (https://ihtsdo.freshdesk.com/support/solutions/articles/4000227329-what-does-the-gps-not-include-).
   - Weltweit und ohne Lizenzvertrag nutzbar, auch kommerziell.
2. **Affiliate-Lizenz** (Fassung April 2023, https://www.snomed.org/_files/ugd/b17a0e_eb9ad064a1774ccaa7e53000b108afd5.pdf). Sie ist in Deutschland kostenfrei, gilt laut BfArM aber nur für die Nutzung in Deutschland und verlangt eine jährliche Meldung (https://www.bfarm.de/DE/Kodiersysteme/Terminologien/SNOMED-CT/Lizenz/_node.html). Klausel 2.4 verbietet Übersetzungen ohne Zustimmung, 8.3.1 schreibt einen Hinweistext vor, 8.3.2 die Angabe von Version und Datum. Für ein weltweit abrufbares Repository passt sie schlecht.

**Was CC BY-ND 4.0 verlangt** (https://creativecommons.org/licenses/by-nd/4.0/legalcode.en)

- Weitergabe „in whole or in part“ ist erlaubt (Abschnitt 2(a)(1)), veränderte Fassungen nicht.
- Pflichtangaben (Abschnitt 3(a)(1)): Urheber, Copyright-Vermerk, Lizenz mit Link, Hinweis auf den Haftungsausschluss, Link zum Material, Hinweis auf Änderungen.
- Die Lizenz ist nicht unterlizenzierbar. Das Repository darf diese Teile also nicht unter CC BY 4.0 stellen.
- Wer einen „substantial portion“ einer Datenbank in die eigene Datenbank übernimmt, erzeugt nach Abschnitt 4 abgeleitetes Material.

**Befund**

- Alle 175 Codes in `elements/` sind aktive Konzepte der International Edition. Alle Namen sind exakt die Vorzugsbezeichnung.
- Alle 1 023 Codings der Entwürfe erfüllen dasselbe.
- **Sicherer Formmangel:** `NOTICE.md:31-60` und `README.md:313` nennen keine Lizenz, auf die sich das Repository stützt. Damit fehlt der Pflichthinweis für *beide* möglichen Grundlagen.
- **Nicht vom GPS gedeckt:** ein deutscher Begriff aus der Germany Edition („Palliative Versorgung“ zu 103735009) an drei Stellen: `GLOSSARY.md:240`, `elements/palliative/palliativeCareTier.yaml:25`, `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/ergaenzungen/palliative/palliativeCareTier.yaml:25`.
- **Nicht in der International Edition gefunden:** vier Codes in `GLOSSARY.md`: 271879005 (Zeile 74), 1217138004 (Zeile 87), 713600000 (Zeile 100), 252464004 (Zeile 157). Das ist vor allem ein inhaltlicher Fehler.
- Der Code 470611000124106 aus der US-Erweiterung steht noch als Text in `docs/reviews/2026-10-13-erhebungen.md:103` und `docs/reviews/2026-10-13-terminologie-verifikation.md:62`. Dort ist er als ersetzt dokumentiert. Handlungsbedarf ist gering.

**Einstufung: RISIKO (klein).** Offen sind eine Tatsache und eine Rechtsfrage:

- *Tatsache:* Der Abgleich mit der GPS-Datei selbst steht aus, weil der Download ein Formular mit Kontaktdaten und Nutzungsbestätigung verlangt. Der Abgleich mit der International Edition ist ein starker Ersatz, denn das GPS umfasst laut Anbieter genau diese.
- *Rechtsfrage:* Ist der Katalog eine Sammlung mit unveränderten Auszügen (erlaubt) oder abgeleitetes Material (nicht erlaubt)? Für eine Sammlung sprechen der kleine Anteil und die unveränderten Einträge. Die FAQ von Creative Commons stützt das für unveränderte Auszüge in größeren Werken.

**Bedeutung von „ND“ in einem CC-BY-Repository:** Die Einträge dürfen neben eigenen Inhalten stehen. Sie behalten aber ihre eigene Lizenz. Niemand darf sie auf Basis dieses Repositorys übersetzen oder umformulieren. Eigene deutsche Labels (`label_de`) sind unproblematisch, solange sie das Datenelement benennen und nicht als deutsche SNOMED-CT-Bezeichnung erscheinen.

**Behebung, von leicht zu stark**

1. **Empfohlen:** GPS-Datei über https://www.snomed.org/gps beziehen (muss eine Person tun), `conceptId` und Vorzugsbezeichnung der 175 Codes vergleichen, danach den Hinweis aus Abschnitt 4.1 einfügen und den deutschen Begriff streichen.
2. Affiliate-Lizenz beantragen oder eine vorhandene nachweisen und die Anzeigepflicht für Nicht-Mitgliedsländer klären.
3. Namen entfernen und nur Codes behalten. Das macht den Katalog schwer lesbar und ist nach heutigem Stand nicht nötig.

### 3.2 LOINC

**Rechteinhaber:** Regenstrief Institute, Inc. und LOINC Committee. Lizenz: https://loinc.org/kb/license (nur im Browser lesbar).

**Bedingungen**

- Kostenfreie Nutzung, auch kommerziell. Auszüge in Datenkatalogen sind ausdrücklich vorgesehen.
- Pflichthinweis mit festem Wortlaut. Bei Verbreitung im Internet muss er „[Zitat entfernt, siehe Fundstelle]“ sein.
- Urheberrechtshinweise Dritter (Feld `EXTERNAL_COPYRIGHT_NOTICE`) sind mitzugeben.
- Jede entnommene Information muss den Code tragen und „include the corresponding LOINC display name“.
- Feldinhalte dürfen nicht geändert werden. Übersetzungen brauchen vorherigen Kontakt.

**Befund**

- Der Pflichthinweis steht im richtigen Wortlaut in `README.md:325` und `NOTICE.md:67-70`. **Konform.**
- Alle Anzeigetexte in `elements/` und in den Entwürfen sind offizielle Namen. **Konform.**
- **Verstoß 1, Codes ohne Namen in erzeugten Dateien:** `catalog/data-dictionary.csv`, `catalog/data-dictionary.md` und `docs/phases-overview.md` geben nur `loinc:<Code>` aus. Ursache sind `scripts/build-catalog.py:205` und `:334`. Betroffen sind alle LOINC-Codes der Elemente. Die Namen stehen nur in `catalog/codings.csv`. `NOTICE.md:91` und die Prüfung vom 2026-11-28 haben das nicht erwähnt.
- **Verstoß 2, Codes ohne Namen in Hinweistexten:** 44 von 54 fünfstelligen LOINC-Codes in `catalog/mappings.csv`, 22 Dateien unter `elements/` und viele Dateien unter `docs/`. Beispiele: `elements/follow-up/ecogPerformanceStatus.yaml` (6 Codes), `elements/palliative/dyspneaIntensityNrs.yaml` (3), `elements/surveillance/molecularResistanceFinding.yaml` (3). Auch `GLOSSARY.md` (4 Codes) und `NOTICE.md:79-83` nennen statt des LOINC-Namens nur das Instrument.
- **Verstoß 3, fehlende Dritthinweise:** `NOTICE.md:78-90` nennt drei. In gepflegten Dateien stehen vier weitere betroffene Codes: 44249-1 „PHQ-9 quick depression assessment panel [Reported.PHQ]“ (`elements/palliative/phq9DepressionScore.yaml:28`), 75261-8 „How intense was your average pain in the past 7 days [PROMIS]“ (`elements/palliative/painIntensityNrs.yaml:50`), 92149-4 „PROMIS dyspnea severity - version 1.0 T-score“ und 98070-6 „Medical Research Council breathlessness scale grade“ (`elements/palliative/dyspneaIntensityNrs.yaml:30`). In Entwürfen und Prüfberichten kommen 55757-9 „Patient Health Questionnaire 2 item (PHQ-2) [Reported]“, 55758-7 „Patient Health Questionnaire 2 item (PHQ-2) total score [Reported]“, 70274-6 „Generalized anxiety disorder 7 item (GAD-7) total score [Reported.PHQ]“, 70726-5 „Functional Assessment of Chronic Illness Therapy-Fatigue Questionnaire - version 4 (FACIT-F)“, 52495-9 „Confusion Assessment Method (CAM)“, 101807-6 „Malnutrition risk screen results indicator“, 45670-7 „Emphysema or COPD [Minimum Data Set]“ und 89204-2 „Patient Health Questionnaire-9: Modified for Teens total score [Reported.PHQ.Teen]“ dazu.

**Einstufung: VERSTOSS** gegen die Lizenzbedingungen, gering und vollständig heilbar. Ob die Namenspflicht auch für einen Code gilt, der nur als verworfene Alternative genannt wird, sagt die Lizenz nicht. Der Wortlaut („any information“) spricht dafür.

**Behebung**

1. **Empfohlen:** Generator ändern (Abschnitt 4.2), Namen in Hinweistexten ergänzen, Dritthinweise aufnehmen (Abschnitt 4.1).
2. Alternativ LOINC-Codes aus Hinweistexten streichen, wenn sie dort nicht gebraucht werden.
3. Nur den Namen weglassen ist keine Option, denn der Name ist Pflicht.

### 3.3 ICD-10-GM und OPS

**Herausgeber:** BfArM. Bedingungen: Downloadbedingungen, Stand 2025-08-01, Teil I und II (https://www.bfarm.de/SharedDocs/Downloads/DE/Kodiersysteme/downloadbedingungen_20250801.pdf?__blob=publicationFile). Diese Fassung ist am 2026-12-20 weiterhin die verlinkte.

- Beide sind „anderes amtliches Werk“ nach § 5 Abs. 2 UrhG (Teil I § 1 Nr. 1, Teil II § 1 Nr. 1).
- Pflichten: keine Änderung (§ 62 UrhG) und Quellenangabe (§ 63 UrhG).
- Bei der Weitergabe sind die Angaben aus dem Anhang „aufzunehmen“ (Teil I § 1 Nr. 4 b, Teil II § 1 Nr. 4).
- Weltweite und kommerzielle Nutzung ist nicht eingeschränkt. Bei der ICD-10-GM ist kommerzielle Werbung im Werk ausgeschlossen.

**Befund:** Alle 22 ICD-10-GM- und 14 OPS-Texte sind wortgleich mit den Fassungen 2026. `NOTICE.md:102-107` enthält aber nur eine Kurzform.

**Einstufung: KONFORM**, die Quellenangabe sollte vollständig werden. **Behebung:** Wortlaut aus Abschnitt 4.1.

### 3.4 ICD-O-3 (deutsche Ausgabe)

**Bedingungen:** dieselben Downloadbedingungen, Teil V. Codes, Begriffe und Texte dürfen nicht geändert werden (§ 1 Nr. 2). Nach WHO-Vorgabe ist die Ausgabe für den Einsatz „innerhalb der Landesgrenzen“ bestimmt (§ 1 Nr. 3, als Bitte formuliert). Kein Marketing (Nr. 5). Quellenangabe aus dem Anhang (Nr. 6 b).

**Genehmigung:** Nach § 1 Nr. 4 d erfolgen Anwendungen durch akademische Institutionen „mit Genehmigung des BfArM“. Der Satz lässt sich auf zwei Arten lesen: als Pflicht, eine Genehmigung einzuholen, oder als allgemein erteilte Genehmigung. Nr. 4 c nennt elektronische Werkzeuge für Forschungszwecke ohne diesen Zusatz.

**Befund:** Alle 11 Titel sind wortgleich mit der Online-Fassung des BfArM. Bei 8046/3 führt der amtliche Titel zusätzlich den Verweis „(C34.-)“.

**Einstufung: RISIKO (klein).** Offen sind zwei Fragen an das BfArM: Reicht der Hinweis auf die Nutzung in Deutschland bei weltweiter Abrufbarkeit? Braucht ein Forschungskatalog eine Genehmigung?

**Behebung**

1. **Empfohlen:** Quellenangabe vervollständigen und beim BfArM (Kontaktweg laut BfArM-Website) nachfragen.
2. Falls das BfArM ablehnt: deutsche Titel entfernen und nur die Codes behalten. Das Schema erlaubt das, denn `display` ist kein Pflichtfeld.

### 3.5 ICF (deutsche Ausgabe)

**Bedingungen:** Teil VI der Downloadbedingungen, im Kern wie ICD-O-3. Die Rechte liegen bei der WHO. Zusätzlich ist für Aktivitäten und Partizipation „Option 4“ vorgegeben.

**Befund**

| Datei | Heute | Amtlich |
| --- | --- | --- |
| `elements/palliative/dyspneaIntensityNrs.yaml:26` (b440) | Funktionen der Atmung | Atmungsfunktionen |
| `elements/palliative/functionalStatus.yaml:38` (d4) | Mobilität (Aktivität & Partizipation) | Mobilität |
| `elements/palliative/functionalStatus.yaml:41` (d5) | Selbstversorgung (Aktivität & Partizipation) | Selbstversorgung |

b280 „Schmerz“ ist richtig. Die falschen Texte stehen auch in `catalog/codings.csv:161`, `:167`, `:168` (erzeugt), im Text von `elements/palliative/dyspneaIntensityNrs.yaml:154` und im Entwurf `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/ergaenzungen/palliative/dyspneaIntensityNrs.yaml:26`.

**Einstufung: VERSTOSS** gegen das Änderungsverbot. Der Fehler ist seit 2026-11-28 bekannt (`NOTICE.md:156-158`), aber nicht behoben.

**Behebung:** die drei `display`-Werte korrigieren. Das braucht nach den Repo-Regeln die Zustimmung je Element. Danach `catalog/` neu erzeugen. Die offenen Fragen an das BfArM sind dieselben wie bei ICD-O-3.

### 3.6 ATC

**Zwei Rechteinhaber**

- **WHO Collaborating Centre, Oslo** (https://atcddd.fhi.no/copyright_disclaimer/): Quelle nennen. „[Zitat entfernt, siehe Fundstelle]“
- **Amtliche deutsche Fassung 2026** (https://www.bfarm.de/SharedDocs/Downloads/DE/Kodiersysteme/ATC/atc-ddd-amtlich-2026.pdf?__blob=publicationFile): Urheber ist das WIdO. Nachdruck und öffentliche Wiedergabe, „[Zitat entfernt, siehe Fundstelle]“.

**Befund:** Alle 11 Einträge (und alle 39 verschiedenen der Entwürfe) sind wortgleich mit der deutschen Fassung. Neun der elf Namen in `elements/` sind internationale Freinamen. Eigene Schreibweisen der deutschen Fassung sind „Etoposid“ und „OPIOIDE“ (N02A). In den Entwürfen kommen deutsche Gruppennamen dazu, zum Beispiel „Osmotisch wirkende Laxanzien“.

**Einstufung: RISIKO.** Drei Fragen sind offen:

- Ist das Werk trotz des Impressums als „amtliche Fassung“ nach § 5 Abs. 2 UrhG frei?
- Sind 11 von vielen tausend Einträgen überhaupt ein geschützter Teil? Einzelne Wirkstoffnamen sind als solche kaum schutzfähig. Das ist eine Einschätzung, keine geprüfte Rechtsauskunft.
- Gilt die Genehmigungspflicht für jemanden, der keinen Vertrag geschlossen hat?

**Behebung**

1. **Empfohlen:** Genehmigung für einen nicht-kommerziellen Forschungskatalog anfragen (AOK-Bundesverband/WIdO, Kontakt laut Impressum). Bis zur Antwort behalten und deutlich von CC BY 4.0 ausnehmen.
2. Code mit dem englischen Namen des WHO-Zentrums verwenden. Damit entfällt die deutsche Fassung als Quelle. Das Verbot der kommerziellen Verbreitung bleibt.
3. Nur Codes ohne Namen.

### 3.7 KDL

**Rechteinhaber:** DVMD e. V. Der Vermerk auf tx.fhir.de lautet „2026 DVMD e.V.“ (Version 2026.0.0).

**Befund:** Keine Nutzungsbedingungen gefunden. Geprüft wurden die DVMD-Seite (https://dvmd.de/aktivitaeten/kdl/), Simplifier (https://simplifier.net/kdl), die Paket-Metadaten von `dvmd.kdl.r4` (kein Lizenzfeld) und tx.fhir.de. Die KDL-Lizenzseite des nationalen Terminologieservers war nicht erreichbar (404), daher **nicht bestätigt**. Das Impressum des DVMD verbietet das Kopieren seiner *Website*; das betrifft nicht erkennbar die KDL. Alle 33 Texte in `elements/` sind wortgleich mit KDL 2026.0.0.

**Einstufung: RISIKO (klein).** Ohne Lizenz gibt es keine ausdrückliche Erlaubnis. Die KDL wird zur breiten Nutzung öffentlich angeboten, deshalb ist Widerspruch wenig wahrscheinlich. Das ist eine Einschätzung.

**Behebung:** beim DVMD schriftlich nachfragen (Kontakt laut KDL-Seite https://dvmd.de/aktivitaeten/kdl/). Bis dahin behalten.

### 3.8 MedDRA

**Rechteinhaber:** ICH, verwaltet durch die MSSO.

**Bedingungen**

- Nutzungsbedingungen Nr. 2 (https://www.meddra.org/node/2773): „[Zitat entfernt, siehe Fundstelle]“ Das bindet Abonnenten.
- Erklärung der MSSO vom 2026-05-20 (https://files.meddra.org/www/Website%20Files/Welcome%20Pages/001418%20Statement%20on%20MedDRA%20Data%20Sharing.pdf): Textbegriffe dürfen in Publikationen als Beispiele stehen, weniger als 1 000. Akademische Einrichtungen, die kodierte Daten mit wenig oder keiner Hierarchie erhalten, brauchen kein Abonnement. MedDRA in KI-Werkzeugen ist nur intern oder unter Abonnenten erlaubt; öffentlich zugängliche Datensätze gelten als Verstoß.
- Eigene Seiten zu Sonderlizenzen und FAQ ließen sich nicht lesen: **nicht bestätigt**.

**Befund:** Im Element stehen 3 Codes mit Begriff (`elements/surveillance/adverseEventCtcae.yaml:17-25`), im Hinweis ein vierter ([MedDRA-Code entfernt] „Pneumonia“, Zeile 28-33), in einem Entwurf ein fünfter ([MedDRA-Code entfernt] „Peripheral sensory neuropathy“, `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/treatment/adverseEventCtcaeTreatment.yaml:23`). Es sind also **fünf** verschiedene Begriffe mit Code, nicht drei. Weitere Fundstellen: `catalog/codings.csv:367-369`, `catalog/data-dictionary.csv:94`, `catalog/data-dictionary.md:103`, `catalog/mappings.csv:189`, `docs/phases-overview.md:85`, `docs/reviews/2026-10-13-erhebungen.md:82`, `docs/reviews/2026-10-14-zweitpruefung.md:149`, `docs/reviews/2026-11-28-nutzbarkeit-umsetzung/06b-mappings-surveillance.md:181` und `:187`, `docs/reviews/2026-12-03-quellen-extraktion/09-entwuerfe/ng1.md:90`, `:138`, `:187` sowie der Entwurf `entwuerfe/ergaenzungen/surveillance/adverseEventCtcae.yaml`.

**CTCAE als Alternative:** Das National Cancer Institute gibt seine Texte frei, „unless otherwise indicated“, und bittet um Nennung (https://www.cancer.gov/policies/copyright-reuse). Die CTCAE sagen aber selbst: „[Zitat entfernt, siehe Fundstelle]“ Jeder CTCAE-v6.0-Begriff ist ein MedDRA-Begriff. Die veröffentlichten PDF-Fassungen v5.0 und v6.0 enthalten die Begriffe, aber keine MedDRA-Codes. Ob die Freigabe des NCI die MedDRA-Anteile umfasst, steht dort nicht.

**Einstufung: RISIKO**

- *Mit* Abonnement der TU Dresden oder eines Partners: Verstoß gegen Nr. 2 wahrscheinlich, weil die Ausnahme für Publikationen nur Textbegriffe nennt.
- *Ohne* Abonnement: kein Vertrag, also kein Vertragsverstoß. Ein Urheber- oder Datenbankrecht an fünf Einzelbegriffen ist zweifelhaft.

**Behebung**

1. **Empfohlen:** Codes überall entfernen, CTCAE-Begriffe als Text mit Quelle NCI behalten, auf das MII-ValueSet `mii-vs-onko-nebenwirkung-art` verweisen. Der fachliche Verlust ist klein, weil die drei Codes nur Beispiele waren.
2. SNOMED-CT-Codes ergänzen. Ab MII KDS Onkologie 2027.0.0-ballot.1 ist dafür ein eigener Slice vorgesehen.
3. Schriftliche Erlaubnis der MSSO einholen.

### 3.9 UCUM

Lizenz: https://ucum.org/license, jetzt **Version 1.2, Dezember 2026**. Keine Änderungen, kein abgeleitetes Werk (3(a)). Die Hinweispflicht gilt nur für vollständige Kopien (3(b)). Der Copyright-Vermerk nennt keine Jahreszahlen mehr. Die Lizenz ist als widerruflich bezeichnet.

**Befund:** Genutzt werden nur `{score}`, `%`, `mg/d` und `kg/m2`. **KONFORM.** Veraltet sind `README.md:320` und `NOTICE.md:229-234`.

### 3.10 RadLex, NCI Thesaurus, DICOM (nur `docs/screening`)

`NOTICE.md` und `README.md` erwähnen diese drei nicht.

- **RadLex** (License Version 2.1 vom 2025-01-06, https://www.rsna.org/uploadedFiles/RSNA/Content/Informatics/RadLex_License_Agreement_and_Terms_of_Use_V2_Final.pdf): weltweite, kostenfreie Weitergabe, auch verändert. Bedingung 3(a): Empfängern einen Hinweis und „a copy of this Agreement“ geben. Code, Name und Synonyme dürfen nicht geändert werden (3(e)). Wer RadLex nutzt, gilt als gebunden. Im Repository: 14 Codings, 39 verschiedene Codes. **VERSTOSS**, weil der Hinweis fehlt. Ein Link zur Lizenz dürfte genügen; der Wortlaut verlangt eine Kopie, deshalb ist das PDF als Datei die sichere Variante.
- **NCI Thesaurus** (https://evs.nci.nih.gov/ftp1/NCI_Thesaurus/ThesaurusTermsofUse.htm): CC BY 4.0, Name ist Marke. 2 Codings, 24 verschiedene Codes. **RISIKO (klein)**, weil die Namensnennung mit Lizenzangabe fehlt.
- **DICOM** (https://www.dicomstandard.org/participate): Für die Nutzung gilt „no license fee or permission required“. Für Auszüge aus dem Text verweist NEMA auf ein Anfrageformular und nennt „Fair Use“. 23 Codings. **RISIKO (klein)**.

Nicht geprüft: die im Screening-Dossier genannten Systeme EBM (KBV), RadElement (RSNA/ACR) und openEHR-Archetypen. Vor einer Übernahme in `elements/` nachholen.

### 3.11 Terminologieserver

- **tx.fhir.de** (https://tx.fhir.de/de/terms): Validierung und nicht-kommerzielle Forschung erlaubt, keine Massenabfragen. Die Inhalte stehen unter den Bedingungen ihrer Rechteinhaber.
- **MII TermServ** (https://mii-termserv.de/licenses, Version 1.0.0-rc1 von 2024-08-30): Die Seite gibt keine eigene Erlaubnis, sondern verweist je Terminologie auf den Rechteinhaber. Sie hebt für das BfArM das Änderungsverbot hervor und nennt für SNOMED CT die Affiliate-Lizenz. Der Zugang ist vertraglich geregelt; der Vertrag liegt hier nicht vor.
- **tx.fhir.org:** keine Nutzungsbedingungen gefunden, **nicht bestätigt**.

Die Prüfung einzelner Codes ist damit vereinbar. Aus keinem der Server folgt ein Recht, die Inhalte zu veröffentlichen.

### 3.12 Lizenzangaben des Repositorys

- **`iso13972_metadata.license: CC-BY-4.0`** steht in allen 112 Elementen ohne Einschränkung. Wer ein einzelnes YAML weiterverwendet, sieht die Ausnahme für Drittinhalte nicht.
- **README-Badge** (`README.md:6`) sagt „Lizenz Inhalte: CC BY 4.0“.
- **`CITATION.cff:39-42`** erklärt die Ausnahme in einem Kommentar. Der Kommentar erreicht Zenodo nicht.
- **Excel-Mappen** (`templates/datenelement-erhebung.xlsx`, `docs/screening/datenelement-erhebung-screening.xlsx`, Blatt „Anleitung“) sagen „Beiträge erfolgen unter CC BY 4.0“. Beitragende können fremde Codes nicht unter CC BY 4.0 stellen.

README und DISCLAIMER nehmen Drittinhalte ausdrücklich aus. Deshalb ist das **kein Verstoß, aber missverständlich**. Korrekturen in Abschnitt 4.

---

## 4 Konkrete Korrekturen

Änderungen an Elementen brauchen nach `AGENTS.md` die Zustimmung je Element und einen Eintrag in `docs/audit-log.md`.

### 4.1 `NOTICE.md`

| Stelle | Heute | Neu |
| --- | --- | --- |
| Zeile 6 | „Stand: 2026-11-28“ | Datum der Überarbeitung |
| Zeile 37-39 | „Identifier und englische Bezeichnungen“ | „Identifier und englische Vorzugsbezeichnungen einzelner Konzepte der International Edition, unverändert“ |
| Zeile 40-41 | „Die Nutzung von SNOMED CT setzt eine Lizenz voraus (Affiliate-Lizenz …)“ | Zu streng. „Codes und englische Vorzugsbezeichnungen sind über das Global Patient Set nach CC BY-ND 4.0 nutzbar. Für alles Weitere (Hierarchien, Synonyme, nationale Editionen, Übersetzungen) ist eine Affiliate-Lizenz nötig.“ |
| Zeile 48-51 | „In Klärung: …“ | Text 4.1 a, sobald der Dateiabgleich gemacht ist |
| Zeile 78-90 | drei Dritthinweise | sieben Dritthinweise (4.1 b), jeweils mit LOINC-Namen |
| Zeile 91 | „In Hinweis- und Prüftexten stehen einzelne LOINC-Codes ohne LOINC-Namen.“ | Nach der Korrektur löschen. Bis dahin: „In `catalog/data-dictionary.*`, `docs/phases-overview.md`, `catalog/mappings.csv` sowie in Hinweis- und Prüftexten stehen LOINC-Codes ohne LOINC-Namen. Namen: `catalog/codings.csv`.“ |
| Zeile 102-107 | Kurzform | vollständiger Text (4.1 c) |
| Zeile 120-128, 144-151 | Auszug | um die fehlenden Sätze ergänzen (4.1 d) |
| Zeile 156-158 | drei abweichende ICF-Titel | nach der Korrektur löschen |
| Zeile 195-196 | „Einen Ausgabestand nennt der Katalog nicht.“ | „Geprüft gegen KDL 2026.0.0.“ |
| Zeile 209-211 | „drei Begriffe mit Code“ | Bis zur Entfernung: „drei Begriffe mit Code in `adverseEventCtcae`, zwei weitere in Hinweistexten und Entwürfen“ |
| Zeile 212-213 | „Die Nutzung von MedDRA setzt eine Subskription voraus.“ | Zu pauschal. „Subskribenten dürfen MedDRA nicht veröffentlichen oder an Dritte weitergeben. Akademische Einrichtungen, die kodierte Daten mit wenig oder keiner Hierarchie erhalten, brauchen laut MSSO keine Subskription.“ |
| Zeile 229-230 | „Copyright © 1999-2024 Regenstrief Institute, Inc.“ | „Copyright © Regenstrief Institute, Inc. All rights reserved.“ |
| Zeile 233-234 | „Version 1.1 (Juni 2024)“ | „Version 1.2 (Dezember 2026)“ |
| nach Zeile 246 | fehlt | Abschnitte RadLex, NCI Thesaurus, DICOM (4.1 e) |

**a) SNOMED CT** (erst nach dem Abgleich mit der GPS-Datei einsetzen)

> Enthält ausgewählte, unveränderte Einträge (Identifier und englische Vorzugsbezeichnungen) aus dem SNOMED CT Global Patient Set, © SNOMED International (IHTSDO), lizenziert unter Creative Commons Attribution-NoDerivatives 4.0 International (https://creativecommons.org/licenses/by-nd/4.0/). Quelle: https://www.snomed.org/gps. Abgeglichen mit der GPS-Datei vom [Datum] am [Datum]. Es gilt der Haftungsausschluss der Lizenz. SNOMED CT® was originally created by the College of American Pathologists. „SNOMED“ und „SNOMED CT“ sind eingetragene Marken von SNOMED International. Diese Einträge stehen nicht unter CC BY 4.0 und dürfen nicht verändert oder übersetzt weitergegeben werden. SNOMED International hat diesen Katalog nicht geprüft oder empfohlen.

**b) Zusätzliche LOINC-Dritthinweise** (Wortlaut aus LOINC)

> - 44249-1 „PHQ-9 quick depression assessment panel [Reported.PHQ]“: gleicher Hinweis wie 44261-6 „Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]“ (Pfizer Inc.).
> - 75261-8 „How intense was your average pain in the past 7 days [PROMIS]“ und 92149-4 „PROMIS dyspnea severity - version 1.0 T-score“: Copyright © 2010 PROMIS Health Organization or other individuals/entities that have contributed information and materials to Assessment Center, and are being used with the permission of the copyright holders. Use of PROMIS instruments (e.g., item banks, short forms, profile measures) are subject to the PROMIS Terms and Conditions available at: http://www.assessmentcenter.net/TandC.aspx
> - 98070-6 „Medical Research Council breathlessness scale grade“: Used with the permission of the Medical Research Council

Bei den vorhandenen drei den LOINC-Namen ergänzen: 44261-6 „Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]“, 89209-1 „Beck Depression Inventory II total score [BDI]“, 96761-2 „Total score Barthel Index“.

Für die Entwürfe genügt vorerst ein Satz: „Entwürfe unter `docs/` nennen weitere LOINC-Codes mit Hinweisen Dritter (55757-9 „Patient Health Questionnaire 2 item (PHQ-2) [Reported]“, 55758-7 „Patient Health Questionnaire 2 item (PHQ-2) total score [Reported]“, 70274-6 „Generalized anxiety disorder 7 item (GAD-7) total score [Reported.PHQ]“, 70726-5 „Functional Assessment of Chronic Illness Therapy-Fatigue Questionnaire - version 4 (FACIT-F)“, 52495-9 „Confusion Assessment Method (CAM)“, 101807-6 „Malnutrition risk screen results indicator“, 45670-7 „Emphysema or COPD [Minimum Data Set]“, 89204-2 „Patient Health Questionnaire-9: Modified for Teens total score [Reported.PHQ.Teen]“). Die Hinweise stehen auf der jeweiligen Seite `https://loinc.org/<Code>/`.“ Strenger gelesen müssen auch diese Hinweise im Wortlaut aufgenommen werden, spätestens bei Übernahme nach `elements/`.

**c) ICD-10-GM und OPS** (Anhang der Downloadbedingungen)

> ICD-10-GM Version 2026: Die vorliegende Ausgabe beruht (1) auf der vollständigen amtlichen Fassung der Internationalen statistischen Klassifikation der Krankheiten und verwandter Gesundheitsprobleme, 10. Revision, und (2) auf der australischen ICD-10-AM, First Edition. Die englischsprachige Originalausgabe zu (1) wurde 1992 von der Weltgesundheitsorganisation (WHO) veröffentlicht als International Statistical Classification of Diseases and Related Health Problems, Tenth Revision, Geneva, WHO, Vol. 1, 1992; die englischsprachige Originalausgabe zu (2) wurde 1998 vom australischen National Centre for Classification in Health veröffentlicht als Volume 1 of The International Statistical Classification of Diseases and Related Health Problems, 10th Revision, Australian Modification (ICD-10-AM), First Edition. © zu (1): Weltgesundheitsorganisation (WHO) 1992. © zu (2): Commonwealth of Australia 1998. Der Generaldirektor der Weltgesundheitsorganisation (WHO) hat die Übersetzungsrechte für eine deutschsprachige Ausgabe an das Bundesinstitut für Arzneimittel und Medizinprodukte (BfArM) vergeben, das für die Übersetzung allein verantwortlich ist. Das Commonwealth of Australia hat die Übersetzungsrechte für eine deutschsprachige Ausgabe an das Bundesinstitut für Arzneimittel und Medizinprodukte (BfArM) vergeben, das für die Übersetzung allein verantwortlich ist.
>
> ICD-10-GM und OPS, Version 2026: Herausgegeben vom Bundesinstitut für Arzneimittel und Medizinprodukte (BfArM) im Auftrag des Bundesministeriums für Gesundheit (BMG). Die Erstellung erfolgt unter Verwendung der maschinenlesbaren Fassung des Bundesinstituts für Arzneimittel und Medizinprodukte (BfArM).

**d) ICD-O-3 und ICF, fehlende Sätze** (bei beiden einfügen)

> Der Generaldirektor der Weltgesundheitsorganisation (WHO) hat die Übersetzungs-, Veröffentlichungs- und Verwertungsrechte für eine deutschsprachige Ausgabe an das Bundesinstitut für Arzneimittel und Medizinprodukte (BfArM) vergeben, das für die Übersetzung allein verantwortlich ist. […] Die Erstellung erfolgt unter Verwendung der maschinenlesbaren Fassung des Bundesinstituts für Arzneimittel und Medizinprodukte (BfArM).

Bei der ICF fehlt zusätzlich: „Herausgegeben vom Bundesinstitut für Arzneimittel und Medizinprodukte (BfArM)“.

**e) Neue Abschnitte**

> **RadLex** (nur `docs/screening/`): RadLex® © The Radiological Society of North America (RSNA). Genutzt nach der RadLex License Version 2.1 (6. Januar 2025): [Link oder beigelegte Kopie]. Codes und Namen unverändert. Dieser Katalog ist nicht RadLex und wird von der RSNA weder unterstützt noch empfohlen.
>
> **NCI Thesaurus™** (nur `docs/screening/`): National Cancer Institute, Enterprise Vocabulary Services. Lizenz: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Quelle: https://evs.nci.nih.gov/. Ausgewählte Einträge.
>
> **DICOM** (nur `docs/screening/`): Codes aus dem DICOM®-Standard, PS3.16. Das Urheberrecht am Text des Standards liegt bei der National Electrical Manufacturers Association (NEMA).

Vor dem Einsetzen prüfen, ob die RadLex-Namen unverändert sind. Das wurde hier nicht verglichen.

### 4.2 Weitere Dateien

| Stelle | Heute | Neu |
| --- | --- | --- |
| `scripts/build-catalog.py:205` | `f"{c.get('system', '')}:{c.get('code', '')}"` | `f"{c.get('system', '')}:{c.get('code', '')} ({c.get('display', '')})"`; die Klammer nur, wenn `display` gefüllt ist |
| `scripts/build-catalog.py:334` | wie oben | wie oben; danach Katalog neu erzeugen. Im Repository liest kein anderes Skript diese Spalte. |
| Kopf der erzeugten Markdown-Dateien | kein Hinweis | „Codes und Anzeigetexte fremder Terminologien stehen nicht unter CC BY 4.0, siehe `NOTICE.md`.“ |
| `elements/palliative/dyspneaIntensityNrs.yaml:26` | `Funktionen der Atmung` | `Atmungsfunktionen` (ebenso Zeile 154 und der Entwurf) |
| `elements/palliative/functionalStatus.yaml:38`, `:41` | mit Zusatz „(Aktivität & Partizipation)“ | `Mobilität`, `Selbstversorgung`; Zusatz bei Bedarf in `notes` |
| `elements/palliative/palliativeCareTier.yaml:25` und Entwurf | „Bezeichnung in der SNOMED CT Germany Edition 20261115: ‚Palliative Versorgung‘“ | streichen oder: „In der Germany Edition gibt es eine deutsche Bezeichnung.“ |
| `GLOSSARY.md:240` | „(z. B. 103735009 ‚Palliative Versorgung‘)“ | Beispiel streichen |
| `GLOSSARY.md:74`, `:87`, `:100`, `:157` | nicht gefundene SNOMED-CT-Codes | fachlich prüfen und ersetzen oder streichen |
| `GLOSSARY.md`, LOINC-Angaben | nur Code | LOINC-Namen ergänzen |
| `elements/surveillance/adverseEventCtcae.yaml:14-33` | drei MedDRA-Codings, Codes im Hinweis | `codings` entfernen, `standard_binding_status: pending-mapping`, Hinweistext unten; ebenso die übrigen Fundstellen aus 3.8 |
| `README.md:6` | „Lizenz Inhalte: CC BY 4.0“ | „Lizenz eigene Inhalte: CC BY 4.0“ |
| `README.md:313` | „Nutzung nur mit SNOMED-CT-Lizenz …“ | „Identifier und englische Vorzugsbezeichnungen: Global Patient Set, CC BY-ND 4.0, nicht ändern oder übersetzen. Für weitere Inhalte ist eine Affiliate-Lizenz nötig.“ |
| `README.md:319` | „Nutzung nur mit MedDRA-Subskription … drei Begriffe“ | Zeile nach dem Entfernen löschen oder: „Der Katalog enthält keine MedDRA-Codes.“ |
| `README.md:320` | „UCUM-Lizenz 1.1“ | „UCUM-Lizenz 1.2“ |
| `README.md:329` | „Für KDL, ICD-O-3, ICF und MedDRA nennt der Katalog keinen Ausgabestand.“ | „KDL 2026.0.0. Für ICD-O-3 und ICF nennt der Katalog keinen Ausgabestand.“ |
| `README.md:331` | In-Klärung-Absatz | kürzen auf ATC, KDL, ICD-O-3, ICF |
| `DISCLAIMER.md:93-94`, `:192-193` | Liste der Terminologien | um RadLex, NCI Thesaurus, DICOM ergänzen |
| `DISCLAIMER.md:101-103`, `:200-202` | Beispiel „SNOMED-CT-Lizenz … oder MedDRA-Subskription“ | „Wer mehr als die enthaltenen Codes und Namen nutzt, braucht gegebenenfalls eigene Lizenzen, zum Beispiel die SNOMED-CT-Affiliate-Lizenz.“ |
| `DISCLAIMER.md:106-109`, `:206-209` | SNOMED CT, MedDRA, ATC, KDL, ICD-O-3, ICF in Klärung | nach Umsetzung nur ATC, KDL, ICD-O-3, ICF |
| `schemas/data-element.schema.json:374` | `license` ohne Beschreibung | `description`: „Lizenz der eigenen Inhalte. Codes und Anzeigetexte fremder Terminologien sowie fremde Zitate sind ausgenommen (NOTICE.md).“ Die 112 Einzelwerte können bleiben. |
| Excel-Mappen, Blatt „Anleitung“ | „Beiträge erfolgen unter CC BY 4.0.“ | Zusatz: „Das gilt nicht für Codes und Bezeichnungen fremder Terminologien (siehe NOTICE.md).“ In der Screening-Mappe zusätzlich den LOINC-Hinweis aufnehmen. |
| `docs/reviews/2026-11-28-nutzbarkeit-umsetzung/07-lizenzen.md` | – | nicht umschreiben, sondern oben auf diese Prüfung verweisen |

Vorschlag für den Hinweis in `adverseEventCtcae`:

> Art des Ereignisses als Begriff der CTCAE (National Cancer Institute), zum Beispiel „Pneumonitis“. Der Katalog enthält keine MedDRA-Codes, weil die Weitergabe von MedDRA beschränkt ist. Einrichtungen mit MedDRA-Zugang finden die Codes im ValueSet mii-vs-onko-nebenwirkung-art (MII KDS Onkologie).

Nach dem Entfernen ändern sich die Zähler (437 auf 434 Codings) in README, `docs/releases/v0.2.0-rc.1.md` und `catalog/statistics.md`.

### 4.3 Was an der Prüfung vom 2026-11-28 nicht stimmt oder fehlt

1. LOINC-Codes ohne Namen in den erzeugten Dateien wurden übersehen.
2. Vier LOINC-Dritthinweise in gepflegten Dateien fehlen.
3. MedDRA: fünf statt drei Begriffe, dazu viele Fundstellen außerhalb des Elements.
4. RadLex, NCI Thesaurus und DICOM fehlen ganz.
5. UCUM ist überholt (Version 1.2 statt 1.1).
6. SNOMED CT: Der offene Abgleich ist inhaltlich erledigt (175 von 175 in der International Edition mit exakter Vorzugsbezeichnung). Offen ist nur noch der Vergleich mit der Datei selbst.
7. Der deutsche Begriff aus der Germany Edition wurde nicht bemerkt.
8. Die Quellenangaben des BfArM sind nur gekürzt übernommen.

---

## 5 Bereits veröffentlichte Stände

`main`, `v0.1.0-rc.1` und `v0.1.0-rc.2` haben denselben Katalog: 51 Elemente, 60 SNOMED-CT-, 28 LOINC-, 20 KDL-, 11 ATC-, 6 ICD-10-GM-, 5 ICD-O-3-, 4 ICF-, 4 OPS- und 3 MedDRA-Codings.

**Was dort fehlt oder falsch ist**

- Es gibt keine `NOTICE.md`, keinen LOINC-Hinweis, keine Quellenangabe des BfArM und keine Ausnahme der Terminologien von CC BY 4.0.
- SNOMED CT: Von 60 Einträgen tragen 9 die Vorzugsbezeichnung und 6 eine andere offizielle Bezeichnung. 28 haben einen abweichenden Text. 17 Codes sind nicht in der International Edition.
- LOINC: mehrere veränderte Namen, zum Beispiel 44261-6 „Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]“ „PHQ-9 total score“.
- ICD-O-3 und ICF: veränderte Titel, zum Beispiel „Adenokarzinom (M-Code)“.
- MedDRA: drei Codes, die nicht zu den Begriffen passen.
- Zenodo: https://doi.org/10.5281/zenodo.21083230 und https://doi.org/10.5281/zenodo.21106995 nennen CC BY 4.0 ohne Hinweis auf Drittinhalte. Kopien liegen auch bei Software Heritage.

**Was realistisch möglich ist**

1. **Empfohlen:** Korrekturen nach `dev`, dann ein neues Release nach `main`. Damit ist die Standardansicht auf GitHub berichtigt.
2. **Empfohlen:** Bei beiden Zenodo-Einträgen die Beschreibung ergänzen. Metadaten sind jederzeit änderbar (https://help.zenodo.org/docs/deposit/manage-records/). Vorschlag:
   > Third-party terminology content (SNOMED CT, LOINC, ICD-10-GM, OPS, ICD-O-3, ICF, ATC, KDL, MedDRA) is not covered by the CC BY 4.0 licence and remains subject to the terms of its owners. Some display names in this version differ from the official names. Please use the latest version. This material contains content from LOINC (http://loinc.org). LOINC is copyright © Regenstrief Institute, Inc. and the Logical Observation Identifiers Names and Codes (LOINC) Committee and is available at no cost under the license at http://loinc.org/license. LOINC® is a registered United States trademark of Regenstrief Institute, Inc.
3. **Empfohlen:** denselben Text in die GitHub-Release-Notizen beider Tags und in die Beschreibung jedes neuen Releases. Der LOINC-Hinweis muss auf der Download-Seite stehen.
4. **Nur bei Bedarf:** Zugriff auf die Dateien bei Zenodo einschränken. Löschen ist nach 30 Tagen nur in begründeten Fällen möglich, zum Beispiel bei Urheberrechtsverletzungen.
5. **Nicht empfohlen:** Git-Historie oder Tags umschreiben. Kopien blieben bestehen, und Verweise gingen kaputt.

---

## 6 Was nur die Maintainer:in klären kann

1. Hat die TU Dresden oder das Projekt eine SNOMED-CT-Affiliate-Lizenz?
2. Hat die TU Dresden, das Universitätsklinikum oder ein Partner ein MedDRA-Abonnement, und gilt es für das Projekt?
3. Wer lädt die GPS-Datei herunter? Das Formular verlangt persönliche Angaben.
4. Was steht im Nutzungsvertrag mit dem MII TermServ über die Veröffentlichung abgefragter Inhalte?
5. Sollen die MedDRA-Codes entfallen?
6. Zustimmung zu den Änderungen an den einzelnen Elementen.
7. Wer hat Schreibrechte für die Zenodo-Einträge?

## 7 Was nur Justiziariat oder Rechteinhaber klären können

| Frage | An wen |
| --- | --- |
| Ist der Katalog mit GPS-Auszügen eine Sammlung oder abgeleitetes Material nach CC BY-ND 4.0? | Justiziariat, SNOMED International (Kontaktweg laut SNOMED-Website) |
| Brauchen ICD-O-3- und ICF-Titel in einem Forschungskatalog eine Genehmigung, und genügt der Deutschland-Hinweis bei weltweitem Abruf? | BfArM |
| Dürfen 11 ATC-Codes (später bis zu etwa 40) mit Namen veröffentlicht werden? | AOK-Bundesverband/WIdO, WHO-Zentrum Oslo |
| Ist die amtliche ATC-Fassung nach § 5 Abs. 2 UrhG frei? | Justiziariat |
| Unter welchen Bedingungen darf die KDL auszugsweise veröffentlicht werden? | DVMD |
| Dürfen einzelne MedDRA-Codes als Beispiele stehen, auch in einem mit KI gepflegten Repository? Nur nötig, falls sie bleiben sollen. | MSSO |
| Besteht für ausländische Rechteinhaber überhaupt ein Datenbankschutz in Deutschland (§ 127a UrhG)? | Justiziariat |

## 8 Was nicht geprüft oder nicht bestätigt ist

- Vergleich mit der GPS-Datei selbst (Formular).
- KDL-Bedingungen auf dem nationalen Terminologieserver (404).
- MedDRA-Seiten zu Sonderlizenzen und FAQ (kein Inhalt lesbar).
- Nutzungsbedingungen von tx.fhir.org.
- Anzeigetexte der Entwürfe bei KDL, ICD-10-GM, OPS, RadLex, NCI Thesaurus und DICOM.
- EBM, RadElement und openEHR-Archetypen in `docs/screening`.
- KI-Klauseln: gefunden nur bei MedDRA. In der SNOMED-CT-Affiliate-Lizenz fand eine Textsuche keine. In der LOINC-Lizenz wurde keine gesehen.
- Die Zählungen im Freitext sind Mustertreffer und keine Einzelprüfung.

---

## 9 Gegenprüfung und Umsetzung (2026-12-20)

### 9.1 Gegenprüfung an den Primärquellen

| Aussage des Berichts | Ergebnis |
| --- | --- |
| LOINC: Jede entnommene Angabe muss den LOINC-Code tragen und einen LOINC-Namen enthalten | bestätigt im Lizenztext (https://loinc.org/kb/license, Abschnitt zu den Bedingungen der Weitergabe) |
| LOINC: Dritthinweise zu 44249-1 „PHQ-9 quick depression assessment panel [Reported.PHQ]“, 75261-8 „How intense was your average pain in the past 7 days [PROMIS]“, 92149-4 „PROMIS dyspnea severity - version 1.0 T-score“, 98070-6 „Medical Research Council breathlessness scale grade“ | bestätigt auf den Detailseiten `https://loinc.org/<Code>/`; Wortlaut in `NOTICE.md` übernommen |
| SNOMED CT GPS: CC BY-ND 4.0, Identifier, FSN und englische Vorzugsbezeichnungen, ohne Beziehungen und Übersetzungen | bestätigt (https://www.snomed.org/gps, Meldung vom 2026-03-11). Die Seiten sagen nicht wörtlich „alle aktiven Konzepte“; der Abgleich mit der GPS-Datei bleibt offen |
| CC BY-ND 4.0: Weitergabe „in whole or in part“, keine Weitergabe von Adapted Material | bestätigt (Legal Code, Abschnitte 1, 2(a)(1), 3(a), 4) |
| UCUM-Lizenz Version 1.2, Dezember 2026; Hinweispflicht nur für das vollständige Werk | bestätigt (https://ucum.org/license, 3(b)(i)) |
| BfArM: Quellenangaben ICD-10-GM, OPS, ICD-O-3, ICF | aus dem PDF der Downloadbedingungen (Stand 2025-08-01) wörtlich abgeglichen. **Abweichung vom Bericht:** Der Anhang lautet „[Zitat entfernt, siehe Fundstelle]“, und bei ICD-O-3 und ICF steht der Satz zum Generaldirektor der WHO vor dem Satz zu den Kodes. `NOTICE.md` folgt dem PDF |
| BfArM: akademische Institutionen „mit Genehmigung des BfArM“; Einsatz „innerhalb der Landesgrenzen“ | bestätigt im PDF (Teil V und VI, § 1) |

Nicht selbst gegengeprüft: ATC-Impressum, KDL, MedDRA-Erklärung der MSSO, RadLex-, NCIt- und DICOM-Bedingungen; dort gilt der Bericht.

### 9.2 Entscheidungen der Maintainer:in (2026-12-20)

- SNOMED CT: Grundlage ist das Global Patient Set; Vermerk in `NOTICE.md` und `README.md`; der Abgleich mit der GPS-Datei wird als offen geführt.
- MedDRA: Codes entfernen (Element, Hinweise, Entwürfe, Berichte); CTCAE-Begriffe mit Quelle NCI bleiben.
- Freigegeben je Element: `dyspneaIntensityNrs` und `functionalStatus` (ICF-Titel), `palliativeCareTier` (deutscher SNOMED-Begriff), LOINC-Namen in den Hinweistexten.
- Glossar: GPS, CC BY-ND 4.0, RadLex, NCIt.

### 9.3 Inhaltliche Befunde nebenbei (nicht lizenzbezogen; im Glossar korrigiert am 2026-12-20, `docs/audit-log.md` §21.7)

- `GLOSSARY.md` nennt SNOMED-CT-Codes, die nicht in der International Edition stehen (271879005, 1217138004, 713600000, 252464004; Bericht 3.1).
- `GLOSSARY.md` nennt sieben LOINC-Codes mit ungültiger Prüfziffer (65488-5, 62106-6, 21678-9, 81238-6, 84141-0, 30688-4, 17129-7) und zwei gültige Codes, die etwas anderes bezeichnen: 73831-0 beim EORTC QLQ-C30 („Adolescent depression screening assessment“) und 89200-0 beim IPOS („Phenotypic lab test method used to determine resistance [Identifier] in Isolate“).

### 9.4 Nachtrag: LOINC-Namen in Berichten und Screening-Unterlagen

Am 2026-12-20 wurden in `docs/reviews/` und `docs/screening/` an 764 Stellen die LOINC-Namen ergänzt, die Screening-Erhebungsmappe bekam den Hinweis auf Drittinhalte, und `NOTICE.md` nennt die Hinweise Dritter für 8 weitere Codes. Einzelheiten: `docs/audit-log.md` §21.6.

### 9.5 Nachtrag: unabhängige Nachprüfung und Zenodo

Am 2026-12-20 hat ein zweiter KI-Sub-Agent den ganzen Baum unabhängig nachgeprüft, ein dritter die Veröffentlichung bei Zenodo recherchiert. Befunde, Umsetzung (u. a. `.zenodo.json`, `catalog/README.md`, RadLex-Lizenz, Zitatquellen in NOTICE §2) und verbleibende Punkte: `docs/audit-log.md` §21.8.


### 9.6 Nachtrag: dritte Gesamtprüfung (2026-12-21)

Am 2026-12-21 hat ein weiterer KI-Sub-Agent alle 545 eingecheckten Dateien nur lesend geprüft. Stärkster Befund war die Zitatsammlung in der Quellen-Extraktion: rund 13 000 Wörter aus der S3-LL Lungenkarzinom und Onkopedia. Diese Zitate sind entfernt; dort stehen jetzt nur noch Fundstellen. Weitere Befunde betrafen unvollständige oder falsche Angaben in `NOTICE.md` und `README.md`, fehlende Pflichtvermerke in den Markdown-Sichten, den Excel-Mappen und im Glossar, den Hinweis im Code of Conduct, die Lizenz von `skills/`, einzelne LOINC-Namen und SNOMED-Bezeichnungen. Alles umgesetzt nach Freigabe der Maintainer:in; Einzelheiten und offene Punkte in `docs/audit-log.md` §23.

### 9.7 Nachtrag: Einträge, deren Lizenz die Veröffentlichung einschränkt (2026-12-21)

**Betroffen** (Stand `elements/`, 112 Elemente). Ein ausdrückliches Verbot gibt es bei keiner
Terminologie, die heute im Katalog steht; MedDRA ist entfernt. Es gibt aber Genehmigungsvorbehalte
und fehlende Bedingungen:

| Terminologie | Einträge (Elemente) | Hindernis | Schwere |
| --- | --- | --- | --- |
| ATC, deutsche amtliche Fassung (WIdO) | 11 (2), in den Entwürfen 39 | Öffentliche Wiedergabe auch von Teilen nur mit Genehmigung des AOK-Bundesverbands; WHO-Zentrum: keine kommerzielle Verbreitung | höchste |
| ICD-O-3, deutsche Ausgabe (BfArM) | 11 (2) | Einsatz in Deutschland vorgesehen, bei weltweitem Abruf offen; Genehmigungsvorbehalt für akademische Anwendungen (zwei Lesarten) | klein |
| ICF, deutsche Ausgabe (WHO/BfArM) | 4 (3) | wie ICD-O-3 | klein |
| KDL (DVMD) | 58 (43) | keine veröffentlichten Nutzungsbedingungen | klein |
| LOINC-Codes mit Hinweisen Dritter (PHQ, PROMIS, FACIT, MRC) | einzelne | LOINC erlaubt die Codes und Namen; die Instrumente selbst brauchen eigene Erlaubnisse | gering für den Katalog |

Bereits veröffentlicht sind dieselben Terminologien in `main`, `v0.1.0-rc.1`, `v0.1.0-rc.2` und
den beiden Zenodo-Versionen (Abschnitt 5).

**Optionen**

| | Option | Wirkung | Aufwand | Nachteil |
| --- | --- | --- | --- | --- |
| A | Nur Codes ohne Anzeigetext für die betroffenen Systeme (Schema erlaubt `display` als optional); Anzeigetexte zur Laufzeit vom Terminologieserver holen | Entfernt die geschützten Texte; einzelne Codes sind kaum schutzfähig (Einschätzung, keine Rechtsauskunft) | gering (Skript, Katalog neu) | Katalog schlechter lesbar; Prüfskripte brauchen einen Server |
| B | ATC mit den englischen Namen des WHO-Zentrums statt der deutschen Fassung | Genehmigungsvorbehalt des WIdO entfällt | gering | Verbot kommerzieller Verbreitung bleibt (für Terminologien ohnehin von CC BY 4.0 ausgenommen) |
| C | Genehmigung bzw. Bedingungen schriftlich anfragen: AOK-Bundesverband/WIdO (ATC), BfArM (ICD-O-3, ICF), DVMD (KDL) | Rechtssicherheit, wenn die Antwort positiv ist | mittel, Antwortzeit offen | bis zur Antwort keine Änderung der Lage |
| D | Eingeschränkte Einträge in eine eigene Datei auslagern, die nicht im öffentlichen Repository und nicht im Zenodo-Archiv liegt (oder bei Zenodo mit eingeschränktem Zugriff) | Öffentlicher Katalog ohne diese Inhalte | hoch (Build, Schema, zwei Ablagen) | Das GitHub-Repository bleibt öffentlich; nur ein getrenntes, nicht öffentliches Repository hilft wirklich |
| E | Durch frei lizenzierte Codes ersetzen oder ergänzen: SNOMED CT (Global Patient Set) für Wirkstoffe, Morphologien und Dokumenttypen, wo es passt | Beseitigt die Abhängigkeit dauerhaft | hoch, je Element mit Zustimmung | Nicht für jeden Code gibt es eine gleichwertige Entsprechung; ICD-O-3 und KDL sind in der deutschen Versorgung gefordert |
| F | Behalten, mit Hinweisen in `NOTICE.md` (heutiger Stand) und dokumentierter Risikoabwägung | keine Änderung | keiner | Restrisiko bleibt, vor allem bei ATC |

**Empfehlung:** C für alle vier Systeme sofort; bis zur Antwort B für ATC (bzw. A, falls auch die
englischen Namen nicht gewünscht sind) und F für ICD-O-3, ICF und KDL. E nur dort, wo eine
gleichwertige SNOMED-CT-Entsprechung ohnehin fachlich sinnvoll ist. Für die bereits
veröffentlichten Stände gilt Abschnitt 5 unverändert: neues Release, Hinweise in den
Zenodo-Beschreibungen, keine Umschreibung der Git-Historie.

**Entscheidung und Umsetzung (2026-12-21):** Die Maintainer:in hat die Empfehlung freigegeben.

- **C:** Anfragen an AOK-Bundesverband/WIdO, BfArM und DVMD als Entwürfe in
  `docs/reviews/2026-12-21-anfragen-rechteinhaber.md`; Versand durch die Maintainer:in.
- **B:** ATC-Anzeigetexte in 2 Elementen (11 Codes) und 8 Entwürfen (insgesamt 39 Codes) auf die
  englischen Namen des WHO-Zentrums umgestellt, ebenso in Entwurfsberichten. Abweichung im
  Umfang: A04AD12 heißt beim WHO-Zentrum nur „aprepitant“; die deutsche Fassung führte
  Fosaprepitant im Namen mit.
- **F:** ICD-O-3, ICF und KDL bleiben mit den Hinweisen in `NOTICE.md`; dort ist die
  Risikoabwägung je System vermerkt. Restrisiko: gering, weil die Titel unverändert und mit
  Quellenangabe stehen und die Inhalte zur breiten Nutzung angeboten werden (Einschätzung, keine
  Rechtsauskunft). Neu bewerten, sobald eine Antwort vorliegt.
- Audit-Log §25.
