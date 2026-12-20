# NOTICE — Hinweise zu Lizenzen und Inhalten Dritter

Lungenkrebs-Datenelemente – MiHUB (Datenelement-Katalog)\
Forschungsgruppe Digital Health (FGDH), Technische Universität Dresden (2026)

> **Stand: 2026-11-28.** Alle unten genannten Quellen wurden an diesem Tag gelesen.
> **Entwurf:** KI-gestützt zusammengestellt (siehe [`AI_USAGE.md`](AI_USAGE.md)), noch nicht
> juristisch geprüft. Diese Datei ist keine Rechtsberatung. Wo der Lizenzstatus offen ist, steht
> beim jeweiligen Rechteinhaber „in Klärung“. Dieses Repository behauptet dort keine Lizenz und
> keine Erlaubnis.

## Eigene Inhalte

- Inhalte (YAML-Datenelemente, Markdown-Dokumentation, Glossar, Catalog):
  CC BY 4.0, Text in [`LICENSE`](LICENSE).
- Skripte (`scripts/*.py`): Apache License 2.0, Text in
  [`LICENSE-APACHE-2.0.txt`](LICENSE-APACHE-2.0.txt).
- Zuordnung je Ordner und Namensnennung: Abschnitt „Lizenz und Drittinhalte“ in
  [`README.md`](README.md).

Die folgenden Inhalte Dritter stehen **nicht** unter diesen Lizenzen. Wer den Katalog
weiterverwendet, muss die Bedingungen der Rechteinhaber selbst einhalten. Aktuelle Zahlen je
Codesystem: [`catalog/statistics.md`](catalog/statistics.md).

## 1 Terminologien (Codes und Anzeigetexte)

Betroffen sind die Einträge in `value_set.codings[]` der Datenelemente, die daraus erzeugten
Sichten in `catalog/` und `docs/phases-overview.md` sowie Codes mit Bezeichnung in Hinweis-,
Mapping- und Prüftexten (`elements/`, `docs/reviews/`, `GLOSSARY.md`).

### SNOMED CT

- **Rechteinhaber:** SNOMED International (International Health Terminology Standards
  Development Organisation, IHTSDO).
- **Vermerk:** SNOMED Clinical Terms® (SNOMED CT®) ist urheberrechtlich geschütztes Material der
  IHTSDO. „SNOMED“ und „SNOMED CT“ sind eingetragene Marken der IHTSDO.
- **Im Katalog:** Identifier und englische Bezeichnungen. Stand: SNOMED CT International Edition
  2026-07-01; zusätzlich geprüft gegen die Germany Edition 2026-11-15. Die am 2026-12-20 ergänzten
  Codes 767659008 und 719509001 sind gegen die International Edition 2026-12-01 geprüft.
- **Bedingungen für die Weiterverwendung:** Die Nutzung von SNOMED CT setzt eine Lizenz voraus
  (Affiliate-Lizenz, Fassung April 2023). In Deutschland ist sie kostenfrei, wird über das
  National Release Center beim BfArM beantragt und gilt nur für die Nutzung in Deutschland. Wer
  als Lizenznehmer Produkte mit SNOMED-CT-Inhalten an Personen in Nicht-Mitgliedsländern
  verteilt, muss das vorher melden; es können Gebühren anfallen. Eigene Übersetzungen sind ohne
  schriftliche Zustimmung nicht erlaubt. Daneben veröffentlicht SNOMED International seit 2026-03-11 die
  Identifier, die Fully Specified Names und die englischen Vorzugsbezeichnungen aller Konzepte
  als Global Patient Set unter CC BY-ND 4.0, ohne Lizenzvertrag.
- **In Klärung:** Auf welche Grundlage sich die Veröffentlichung der Codes mit Bezeichnungen in
  diesem Repository stützt (Affiliate-Lizenz, Global Patient Set). Der Abgleich der Codes mit
  der Datei des Global Patient Set steht aus. Den Hinweistext, den die Affiliate-Lizenz in
  Klausel 8.3.1 für Lizenznehmer vorschreibt, setzt diese Datei deshalb noch nicht.
- **Quellen (gelesen 2026-11-28):**
  - Affiliate License Agreement, Fassung April 2023:
    https://www.snomed.org/_files/ugd/b17a0e_eb9ad064a1774ccaa7e53000b108afd5.pdf
  - Get SNOMED CT: https://www.snomed.org/get-snomed
  - Global Patient Set: https://www.snomed.org/gps
  - Meldung vom 2026-03-11:
    https://www.snomed.org/news/snomed-international-significantly-expands-the-scope-of-the-global-patient-set
  - BfArM, SNOMED-CT-Lizenz:
    https://www.bfarm.de/DE/Kodiersysteme/Terminologien/SNOMED-CT/Lizenz/_node.html

### LOINC

- **Rechteinhaber:** Regenstrief Institute, Inc. und LOINC Committee.
- **Hinweis (Wortlaut vorgeschrieben):**

  > This material contains content from LOINC (http://loinc.org). LOINC is copyright ©
  > Regenstrief Institute, Inc. and the Logical Observation Identifiers Names and Codes (LOINC)
  > Committee and is available at no cost under the license at http://loinc.org/license. LOINC®
  > is a registered United States trademark of Regenstrief Institute, Inc.

- **Im Katalog:** LOINC-Codes mit dem Long Common Name, unverändert. Stand: LOINC 2.83
  (veröffentlicht 2026-08-19).
- **Bedingungen für die Weiterverwendung:** kostenfrei nach der LOINC-Lizenz. Der Hinweis oben
  muss auf der Seite stehen, von der das Material heruntergeladen wird. Codes nur zusammen mit
  einem LOINC-Namen verwenden. Feldinhalte nicht ändern. Keine Nutzung für einen
  konkurrierenden Standard.
- **Hinweise Dritter zu einzelnen LOINC-Begriffen** (Feld `EXTERNAL_COPYRIGHT_NOTICE`):
  - 44261-6 (PHQ-9): Copyright © Pfizer Inc. All rights reserved. Developed by Drs. Robert L.
    Spitzer, Janet B.W. Williams, Kurt Kroenke and colleagues, with an educational grant from
    Pfizer Inc. No permission required to reproduce, translate, display or distribute.
  - 89209-1 (BDI-II): Copyright © 2017 NCS Pearson, Inc. Used with permission.
  - 96761-2 (Barthel Index): Barthel Index© MedChi, 1965. All Rights Reserved. The Maryland
    State Medical Society holds the copyright for the Barthel Index. Mahoney FI, Barthel D.
    "Functional evaluation: the Barthel Index." Maryland State Med Journal 1965;14:56-61. Used
    with permission. Permission is required to modify the Barthel Index or to use it for
    commercial purposes.

  Diese drei Vermerke sind wörtlich aus LOINC übernommen. „Used with permission“ ist dort die
  Aussage von Regenstrief über die eigene Erlaubnis, keine Aussage dieses Repositorys.
- **Offen:** In Hinweis- und Prüftexten stehen einzelne LOINC-Codes ohne LOINC-Namen.
- **Quellen (gelesen 2026-11-28):**
  - LOINC Copyright Notice and License: https://loinc.org/license/
  - Detailseiten der drei Begriffe: https://loinc.org/44261-6/ , https://loinc.org/89209-1/ ,
    https://loinc.org/96761-2/
  - Downloads (Version 2.83): https://loinc.org/downloads/

### ICD-10-GM und OPS

- **Rechteinhaber:** Bundesinstitut für Arzneimittel und Medizinprodukte (BfArM); ICD-10:
  Weltgesundheitsorganisation (WHO).
- **Quellenangabe (Kurzform der Angaben im Anhang der Downloadbedingungen):** ICD-10-GM und OPS,
  Version 2026. Herausgegeben vom Bundesinstitut für Arzneimittel und Medizinprodukte (BfArM) im
  Auftrag des Bundesministeriums für Gesundheit (BMG). Die ICD-10-GM beruht auf der
  Internationalen statistischen Klassifikation der Krankheiten und verwandter
  Gesundheitsprobleme, 10. Revision (© Weltgesundheitsorganisation (WHO) 1992), und auf der
  australischen ICD-10-AM, First Edition (© Commonwealth of Australia 1998).
- **Im Katalog:** Codes mit deutschen Titeln. Die Anzeigetexte wurden mit dem Terminologieserver
  der Medizininformatik-Initiative abgeglichen (siehe [`docs/reviews/`](docs/reviews/)).
- **Bedingungen für die Weiterverwendung:** amtliche Werke nach § 5 Abs. 2 UrhG. Die
  Nutzungsrechte bestehen, wenn das Änderungsverbot (§ 62 UrhG) und das Gebot der Quellenangabe
  (§ 63 UrhG) beachtet werden. ICD-10-GM: keine kommerzielle Werbung.
- **Quelle (gelesen 2026-11-28):** BfArM, Downloadbedingungen für ICD-10-GM, OPS, ICD-10-WHO,
  Alpha-ID-SE, ICD-O-3 und ICF, Stand 2025-08-01, Teil I und II mit Anhängen:
  https://www.bfarm.de/SharedDocs/Downloads/DE/Kodiersysteme/downloadbedingungen_20250801.pdf?__blob=publicationFile

### ICD-O-3 (deutsche Ausgabe)

- **Rechteinhaber:** WHO; deutsche Ausgabe: BfArM.
- **Quellenangabe (Auszug aus dem Anhang der Downloadbedingungen, „Quellenangaben für die
  ICD-O-3 Zweite Revision, Stand November 2020“):** Die englischsprachige Originalausgabe
  wurde 2019 von der Weltgesundheitsorganisation (WHO) veröffentlicht als
  International Classification of Diseases for Oncology (ICD-O) – 3rd Edition, 2nd Revision, 2019.
  © World Health Organization (WHO) 2019. ICD-O-3-Kodes, -Begriffe und -Texte © Bundesinstitut
  für Arzneimittel und Medizinprodukte (BfArM), übersetzt von der International Classification
  of Diseases for Oncology, 3rd Edition – ICD-O-3, herausgegeben durch die
  Weltgesundheitsorganisation (WHO). Herausgegeben vom Bundesinstitut für Arzneimittel und
  Medizinprodukte (BfArM) im Auftrag des Bundesministeriums für Gesundheit (BMG).
- **Im Katalog:** Codes mit deutschen Begriffen. Einen Ausgabestand nennt der Katalog nicht.
- **Bedingungen für die Weiterverwendung:** amtliches Werk nach § 5 Abs. 2 UrhG. Codes,
  Begriffe und Texte nicht ändern, Quelle angeben. Nach den Vorgaben der WHO ist die deutsche
  Ausgabe nur für den Einsatz innerhalb Deutschlands bestimmt. Keine Verwendung für Marketing
  oder Werbung.
- **In Klärung:** Dieses Repository ist weltweit abrufbar. Ob der Hinweis auf die Verwendung in
  Deutschland genügt, ist offen. Offen ist auch, ob Teil V § 1 Nr. 4 d der Downloadbedingungen
  eine eigene Genehmigung verlangt: Danach erfolgen Anwendungen akademischer Einrichtungen „mit
  Genehmigung des BfArM“.
- **Quelle (gelesen 2026-11-28):** BfArM, Downloadbedingungen, Stand 2025-08-01, Teil V mit
  Anhang (Adresse wie bei ICD-10-GM).

### ICF (deutsche Ausgabe)

- **Rechteinhaber:** WHO; deutsche Ausgabe übersetzt und herausgegeben vom BfArM.
- **Quellenangabe (Auszug aus dem Anhang der Downloadbedingungen, „Quellenangaben für die ICF,
  Stand Oktober 2005“):** Die englischsprachige Originalausgabe wurde 2001 von der
  Weltgesundheitsorganisation (WHO) veröffentlicht als
  International Classification of Functioning, Disability and Health. © World Health
  Organization (WHO) 2001. ICF-Kodes, -Begriffe und -Texte © Weltgesundheitsorganisation (WHO),
  übersetzt und herausgegeben durch das Bundesinstitut für Arzneimittel und Medizinprodukte
  (BfArM) von der International Classification of Functioning, Disability and Health – ICF,
  herausgegeben durch die Weltgesundheitsorganisation (WHO).
- **Im Katalog:** vier Codes (b280, b440, d4, d5). Einen Ausgabestand nennt der Katalog nicht;
  die Online-Fassung des BfArM ist die Version 2005.
- **Bedingungen für die Weiterverwendung:** wie ICD-O-3. Zusätzlich ist die ICF so zu nutzen,
  wie die Klassifikation es beschreibt.
- **In Klärung:** Drei der vier Anzeigetexte weichen vom amtlichen Titel ab: d4 und d5 tragen
  einen eigenen Zusatz, b440 hat einen anderen Wortlaut (amtlich: „Mobilität“,
  „Selbstversorgung“, „Atmungsfunktionen“). Die Korrektur ist vorgeschlagen und steht zur
  Entscheidung an. Offen sind außerdem die weltweite Abrufbarkeit und die Frage der Genehmigung
  nach Teil VI § 1 Nr. 4 d (beides wie bei ICD-O-3).
- **Quellen (gelesen 2026-11-28):**
  - BfArM, Downloadbedingungen, Stand 2025-08-01, Teil VI mit Anhang (Adresse wie bei
    ICD-10-GM)
  - BfArM, ICF Version 2005, Online-Fassung:
    https://klassifikationen.bfarm.de/icf/icfhtml2005/index.htm

### ATC

- **Rechteinhaber:** WHO Collaborating Centre for Drug Statistics Methodology, Oslo
  (ATC/DDD-System); amtliche deutsche Fassung: Wissenschaftliches Institut der AOK (WIdO).
- **Quellenangabe:** Anatomisch-therapeutisch-chemische Klassifikation mit Tagesdosen. Amtliche
  Fassung des ATC-Index mit DDD-Angaben für Deutschland im Jahr 2026. Erstellt vom
  GKV-Arzneimittelindex im Wissenschaftlichen Institut der AOK (WIdO), herausgegeben vom
  Bundesinstitut für Arzneimittel und Medizinprodukte (BfArM) im Auftrag des Bundesministeriums
  für Gesundheit. Grundlage: ATC/DDD-System des WHO Collaborating Centre for Drug Statistics
  Methodology, Oslo.
- **Im Katalog:** elf Codes mit Bezeichnung (zehn Wirkstoffnamen, ein Gruppenname).
- **Bedingungen für die Weiterverwendung:** WHO-Zentrum: Quelle angeben, nicht ändern, keine
  kommerzielle Verbreitung. Amtliche deutsche Fassung (Impressum 2026): urheberrechtlich
  geschützt (WIdO); jede Änderung ist untersagt; Nachdruck, öffentliche Wiedergabe,
  Vervielfältigung und Verbreitung, auch von Teilen, brauchen die ausdrückliche Genehmigung des
  AOK-Bundesverbandes.
- **In Klärung:** Ob die Genehmigungspflicht auch einzelne Codes mit Wirkstoffnamen erfasst.
  Dieses Repository beruft sich auf keine Genehmigung.
- **Quellen (gelesen 2026-11-28):**
  - BfArM, ATC: https://www.bfarm.de/DE/Kodiersysteme/Klassifikationen/ATC/_node.html
  - Amtliche Fassung 2026, Deckblatt und Impressum:
    https://www.bfarm.de/SharedDocs/Downloads/DE/Kodiersysteme/ATC/atc-ddd-amtlich-2026.pdf?__blob=publicationFile
  - WHO Collaborating Centre, Copyright Disclaimer: https://atcddd.fhi.no/copyright_disclaimer/

### KDL

- **Rechteinhaber:** DVMD e. V.
- **Vermerk:** Klinische Dokumentenklassen-Liste (KDL) © DVMD e. V.
- **Im Katalog:** KDL-Codes mit deutschen Bezeichnungen. Einen Ausgabestand nennt der Katalog
  nicht.
- **In Klärung:** Veröffentlichte Lizenz- oder Nutzungsbedingungen wurden nicht gefunden. Die
  Bedingungen sind beim DVMD zu erfragen.
- **Quelle (gelesen 2026-11-28):** KDL auf Simplifier: https://simplifier.net/kdl

### MedDRA

- **Rechteinhaber:** International Council for Harmonisation of Technical Requirements for
  Pharmaceuticals for Human Use (ICH); Verwaltung durch die MSSO.
- **Hinweis:** MedDRA® the Medical Dictionary for Regulatory Activities terminology is the
  international medical terminology developed under the auspices of the International Council
  for Harmonisation of Technical Requirements for Pharmaceuticals for Human Use (ICH). MedDRA®
  trademark is registered by ICH.
- **Im Katalog:** drei Begriffe mit Code als Beispiel in einem Element (`adverseEventCtcae`).
  Laut Element wurden sie gegen ein öffentliches ValueSet der Medizininformatik-Initiative und
  die CTCAE-Tabellen des NCI geprüft. Einen Ausgabestand nennt der Katalog nicht.
- **Bedingungen für die Weiterverwendung:** Die Nutzung von MedDRA setzt eine Subskription
  voraus. Subskribenten dürfen MedDRA nicht veröffentlichen oder an Dritte weitergeben. In
  Publikationen sind Beispiele mit weniger als 1 000 Begriffen erlaubt. Nach der MSSO-Erklärung
  vom 2026-05-20 dürfen MedDRA-Inhalte mit KI-Werkzeugen nur intern oder zwischen Subskribenten
  genutzt werden, nicht auf offenen Plattformen oder in öffentlich zugänglichen Datensätzen.
- **In Klärung:** Ob die drei Begriffe im Katalog bleiben und auf welcher Grundlage. Dieses
  Repository beruft sich auf keine Subskription. Es ist öffentlich und wird mit KI-Werkzeugen
  gepflegt (siehe [`AI_USAGE.md`](AI_USAGE.md)).
- **Quellen (gelesen 2026-11-28):**
  - MedDRA, Terms & Conditions: https://www.meddra.org/node/2773
  - MSSO, Statement on MedDRA Data Sharing, 2026-05-20:
    https://files.meddra.org/www/Website%20Files/Welcome%20Pages/001418%20Statement%20on%20MedDRA%20Data%20Sharing.pdf
  - MedDRA, Subscription Process: https://www.meddra.org/subscription/process

### UCUM

- **Rechteinhaber:** Regenstrief Institute, Inc.
- **Vermerk:** Einheiten nach The Unified Code for Units of Measure (UCUM), Copyright ©
  1999-2024 Regenstrief Institute, Inc. All rights reserved.
- **Im Katalog:** einzelne Einheiten im Feld `unit` (zum Beispiel `%`, `mg/d`, `kg/m2`,
  `{score}`), nicht das vollständige Werk.
- **Bedingungen für die Weiterverwendung:** kostenfrei nach der UCUM-Lizenz, Version 1.1 (Juni
  2024). Keine Änderung, kein abgeleitetes Werk. Die Hinweispflicht der Lizenz gilt für die
  Weitergabe des vollständigen Werks.
- **Quelle (gelesen 2026-11-28):** https://ucum.org/license

### HL7 FHIR

- **Rechteinhaber:** Health Level Seven International (HL7).
- **Vermerk:** HL7® und FHIR® sind eingetragene Marken von Health Level Seven International.
- **Im Katalog:** nur Adressen und Pfade von FHIR-Ressourcen, Profilen und ValueSets, keine
  kopierten Inhalte.
- **Bedingungen für die Weiterverwendung:** Die FHIR-Spezifikation steht unter CC0 („No Rights
  Reserved“). Die Nutzung von SNOMED CT ist davon nicht gedeckt.
- **Quelle (gelesen 2026-11-28):** https://www.hl7.org/fhir/R4/license.html

## 2 Wörtliche Zitate aus Leitlinien und anderen Quellen

Die Texte in `evidence.guideline_references[].quote` und die gleichlautenden Stellen in
`docs/reviews/` stammen überwiegend aus fremden Quellen. Dieses Repository führt sie als Zitate
nach § 51 UrhG. Ob diese Einordnung trägt, ist noch nicht juristisch geprüft. Die Zitate aus
fremden Quellen sind **nicht** von der CC-BY-4.0-Lizenz dieses Repositorys erfasst.
Quelle, Version, Abschnitt, Fundstelle und Abrufdatum stehen bei jedem Zitat. Auslassungen sind
mit „…“ gekennzeichnet. Die Rechte liegen bei den Herausgebern. Wer die Zitate weitergibt,
braucht einen eigenen Zitatzweck oder die Erlaubnis des Herausgebers. Dieses Repository beruft
sich auf keine Erlaubnis der Herausgeber; ob sie zusätzlich eingeholt wird, ist in Klärung.

| Quelle im Katalog | Herausgeber | Rechte |
| --- | --- | --- |
| S3-LL Lungenkarzinom, S3-LL Palliativmedizin, S3-LL Supportive Therapie, S3-LL Psychoonkologie | Leitlinienprogramm Onkologie (AWMF, Deutsche Krebsgesellschaft, Deutsche Krebshilfe) | urheberrechtlich geschützt; Verwertung außerhalb des Urheberrechtsgesetzes nur mit schriftlicher Zustimmung der OL-Redaktion; laut Leitlinie darf kein Teil ohne schriftliche Genehmigung der OL-Redaktion reproduziert werden (geprüft an der S3-LL Lungenkarzinom 5.1, Kap. 1.7) |
| S3-LL Tabakentwöhnung | AWMF, federführende Fachgesellschaften | Bedingungen nicht geprüft |
| Onkopedia NSCLC, SCLC, Impfungen | DGHO Deutsche Gesellschaft für Hämatologie und Medizinische Onkologie e. V. | urheberrechtlich geschützt; Kopien nur für den privaten, nicht-kommerziellen Gebrauch; Verwertung außerhalb des Urheberrechts nur mit schriftlicher Zustimmung der DGHO |
| OCP Lung (AU) | Cancer Council Victoria and Department of Health Victoria | im Dokument keine Lizenz angegeben |
| AG LONKO (Nationaler Krebsplan) | Bundesministerium für Gesundheit | Bedingungen nicht geprüft |
| G-BA Krebsfrüherkennungs-Richtlinie | Gemeinsamer Bundesausschuss | Bedingungen nicht geprüft |
| EORTC QLQ-C30 Scoring Manual | EORTC Quality of Life Group | © EORTC; Vervielfältigung nur mit Erlaubnis |
| Klein A-A et al., Die Onkologie 32(1):91–99, 2026, doi:10.1007/s00761-025-01867-1 | Autor:innen; Springer | CC BY 4.0 laut Crossref-Metadaten des Artikels; Zitate gekürzt |
| STIKO-Empfehlungen 2026, Epidemiologisches Bulletin 4/2026 | Robert Koch-Institut | CC BY 4.0; Zitat gekürzt |
| Expert:innen-Erhebung MiHUB | Beitragende der Erhebung | eigene Projektinhalte, keine fremde Quelle; Beiträge erfolgen laut `templates/README.md` unter CC BY 4.0. Ob die Zustimmung der Beitragenden dokumentiert ist, wurde nicht geprüft |

Zitierweise der S3-Leitlinie Lungenkarzinom: Leitlinienprogramm Onkologie (Deutsche
Krebsgesellschaft, Deutsche Krebshilfe, AWMF): Prävention, Diagnostik, Therapie und Nachsorge des
Lungenkarzinoms, Langversion 5.1, 2026, AWMF-Registernummer: 020-007OL,
https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom/ (Abrufdatum je Zitat im
Feld `accessed`).

Zitierweise OCP: Cancer Council Victoria and Department of Health Victoria 2021, Optimal care
pathway for people with lung cancer, 2nd edn, Cancer Council Victoria, Melbourne.

Quellen der Rechteangaben (gelesen 2026-11-28):

- S3-Leitlinie Lungenkarzinom, Langversion 5.1, Kap. 1.5 und 1.7:
  https://www.leitlinienprogramm-onkologie.de/fileadmin/user_upload/Downloads/Leitlinien/Lungenkarzinom/Version_5/S3_LL_Lungenkarzinom_Langversion_5.1.pdf
- Leitlinienprogramm Onkologie, Impressum: https://www.leitlinienprogramm-onkologie.de/impressum
- Onkopedia, Nutzungsbedingungen: https://www.onkopedia.com/de/hinweise/nutzungsbedingungen
- Optimal care pathway for people with lung cancer, 2nd edition, Impressumsseite:
  https://www.cancer.org.au/assets/pdf/lung-cancer-2nd-edition
- EORTC QLQ-C30 Scoring Manual, 3. Auflage 2001, Rechtevermerk:
  https://www.eortc.org/app/uploads/sites/2/2018/02/SCmanual.pdf
- Crossref-Metadaten zu Klein et al.: https://api.crossref.org/works/10.1007/s00761-025-01867-1
- RKI, Epidemiologisches Bulletin 4/2026, Impressum:
  https://www.rki.de/DE/Aktuelles/Publikationen/Epidemiologisches-Bulletin/2026/04_26.pdf?__blob=publicationFile
- Lizenztext CC BY 4.0: https://creativecommons.org/licenses/by/4.0/deed.de
- UrhG § 51, § 62, § 63: https://www.gesetze-im-internet.de/urhg/__51.html

## 3 Messinstrumente und Klassifikationen, die nur genannt werden

Der Katalog nennt Instrumente nur mit Namen, Wertebereich und Fundstelle. Er enthält keine
Fragebogentexte. Die Rechte an den Instrumenten liegen bei ihren Inhabern, unter anderem: EORTC
(QLQ-C30, QLQ-C15-PAL), NCCN (Distress Thermometer), Pfizer Inc. (PHQ-9), NCS Pearson, Inc.
(BDI-II), MedChi (Barthel Index). Für den Einsatz eines Instruments gelten die Bedingungen des
jeweiligen Inhabers; viele verlangen eine Erlaubnis. Nicht geprüft sind die Bedingungen für
HADS, ESAS-r, IPOS/POS, MIDOS 2, Zarit Burden Interview, CAREPAL und die Häusliche Pflegeskala.

CTCAE (Common Terminology Criteria for Adverse Events) stammt vom National Cancer Institute
(NCI). Der Katalog nennt nur den Namen und die Grade.

Quellen (gelesen 2026-11-28):

- EORTC Quality of Life, FAQ: https://qol.eortc.org/faq/
- NCCN, Permission to Cite or Use NCCN Content:
  https://www.nccn.org/guidelines/permission-to-cite-or-use-nccn-content
- PHQ Screeners, Terms: https://www.phqscreeners.com/terms
- ECOG-ACRIN, ECOG Performance Status Scale:
  https://ecog-acrin.org/resources/ecog-performance-status/
- NCI, CTCAE: https://dctd.cancer.gov/research/ctep-trials/for-sites/adverse-events
- NCI, Reuse of NCI Information: https://www.cancer.gov/policies/copyright-reuse

## 4 Weitere Übernahmen und Verweise

- [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md): angepasst aus dem Contributor Covenant,
  Version 2.1 (https://www.contributor-covenant.org/version/2/1/code_of_conduct.html). Eine
  Lizenzangabe für den Text der Vorlage wurde auf der Seite zu Version 2.1 nicht gefunden (Stand
  2026-11-28). Die Datei ist deshalb von der CC-BY-4.0-Zuordnung der Markdown-Dateien
  ausgenommen, bis das geklärt ist.
- INA Fachanwender Journey Onkologie (gematik) und CraNE Joint Action WP6: siehe Abschnitt
  „Verwandte MiHUB-Artefakte“ in [`README.md`](README.md).
- Profile und Spezifikationen (MII-Kerndatensatz, mCODE, gematik, KBV, oBDS und andere): Der
  Katalog nennt nur Adressen, Ressourcennamen, Elementpfade und Feldnummern. Für die Profile
  gelten die Bedingungen ihrer Herausgeber.
