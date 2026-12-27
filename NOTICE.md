# NOTICE — Hinweise zu Lizenzen und Inhalten Dritter

Lungenkrebs-Datenelemente – MiHUB (Datenelement-Katalog)\
Forschungsgruppe Digital Health (FGDH), Technische Universität Dresden (2026)

> **Stand: 2026-12-27.** Ergänzt um die Phasen `diagnostics` und `treatment` (`docs/audit-log.md` §41), davor um
> `screening` und `initialentry` (§35);
> überarbeitet nach der Lizenzprüfung vom 2026-12-20
> ([`docs/reviews/2026-12-20-lizenzpruefung.md`](docs/reviews/2026-12-20-lizenzpruefung.md)) und
> der dritten Gesamtprüfung vom 2026-12-21 (`docs/audit-log.md` §24). Die
> Quellen wurden am 2026-11-28 gelesen und am 2026-12-20 erneut geprüft, soweit nichts anderes
> dabeisteht.
> **Entwurf:** KI-gestützt zusammengestellt (siehe [`AI_USAGE.md`](AI_USAGE.md)), noch nicht
> juristisch geprüft. Diese Datei ist keine Rechtsberatung. Wo der Lizenzstatus offen ist, steht
> beim jeweiligen Rechteinhaber „in Klärung“. Dieses Repository behauptet dort keine Lizenz und
> keine Erlaubnis.

## Eigene Inhalte

- Inhalte (YAML-Datenelemente, Markdown-Dokumentation, Glossar, Catalog, Schema, Vorlagen, Agent
  Skills unter `skills/`): CC BY 4.0, Text in [`LICENSE`](LICENSE).
- Skripte (`scripts/*.py`): Apache License 2.0, Text in
  [`LICENSE-APACHE-2.0.txt`](LICENSE-APACHE-2.0.txt). Die SNOMED-CT-Codes mit Bezeichnung in
  `scripts/_elicitation.py` (Beispielwerte der Erhebungsmappe) stehen nicht unter Apache 2.0,
  sondern unter den Bedingungen in Abschnitt 1.
- Zuordnung je Ordner und Namensnennung: Abschnitt „Lizenz und Drittinhalte“ in
  [`README.md`](README.md).

Die folgenden Inhalte Dritter stehen **nicht** unter diesen Lizenzen. Wer den Katalog
weiterverwendet, muss die Bedingungen der Rechteinhaber selbst einhalten. Aktuelle Zahlen je
Codesystem: [`catalog/statistics.md`](catalog/statistics.md).

## 1 Terminologien (Codes und Anzeigetexte)

Betroffen sind die Einträge in `value_set.codings[]` der Datenelemente, die daraus erzeugten
Sichten in `catalog/` und `docs/phases-overview.md` sowie Codes mit Bezeichnung in Hinweis-,
Mapping- und Prüftexten (`elements/`, `docs/reviews/`, `docs/screening/`, `docs/audit-log.md`,
`GLOSSARY.md`, `scripts/_elicitation.py`) und in den Excel-Mappen.

### SNOMED CT

- **Rechteinhaber:** SNOMED International (International Health Terminology Standards
  Development Organisation, IHTSDO).
- **Vermerk:** SNOMED Clinical Terms® (SNOMED CT®) ist urheberrechtlich geschütztes Material der
  IHTSDO. „SNOMED“ und „SNOMED CT“ sind eingetragene Marken der IHTSDO.
- **Im Katalog:** Identifier und englische Vorzugsbezeichnungen einzelner Konzepte der International
  Edition, unverändert. Stand: SNOMED CT International Edition 2026-07-01; zusätzlich geprüft gegen
  die Germany Edition 2026-11-15. Die am 2026-12-20 ergänzten Codes 767659008 und 719509001 sind gegen
  die International Edition 2026-12-01 geprüft, der Beispielcode 1406968007 im Glossar (irAE) gegen
  die International Edition 2026-09-01 (tx.fhir.de). Keine deutschen Bezeichnungen, keine Hierarchien,
  keine Synonyme.
- **Grundlage der Veröffentlichung:** das SNOMED CT Global Patient Set (GPS). Pflichtvermerk:

  > Enthält ausgewählte, unveränderte Einträge (Identifier und englische Vorzugsbezeichnungen) aus
  > dem SNOMED CT Global Patient Set, © SNOMED International, lizenziert unter Creative Commons
  > Attribution-NoDerivatives 4.0 International (CC BY-ND 4.0,
  > https://creativecommons.org/licenses/by-nd/4.0/). Quelle: https://www.snomed.org/gps. Es gilt der
  > Gewährleistungs- und Haftungsausschluss dieser Lizenz. SNOMED CT is © and ® SNOMED International.
  > SNOMED CT® was originally created by the College of American Pathologists. Diese Einträge stehen
  > nicht unter CC BY 4.0 und dürfen nicht verändert oder übersetzt weitergegeben werden. SNOMED
  > International hat diesen Katalog weder geprüft noch empfohlen.
- **Bedingungen für die Weiterverwendung:** Identifier, Fully Specified Names und englische
  Vorzugsbezeichnungen der International Edition stellt SNOMED International seit 2026-03-11 als
  Global Patient Set unter CC BY-ND 4.0 bereit, weltweit und ohne Lizenzvertrag. Veränderte Fassungen
  dürfen nur mit vorheriger Zustimmung von SNOMED International weitergegeben werden; Übersetzungen
  und eigene Bezeichnungen sind nicht gedeckt. Das GPS enthält keine Beziehungen, Hierarchien,
  weiteren Bezeichnungen, Referenzsets, Maps, Erweiterungen oder Übersetzungen. Für diese Inhalte,
  etwa die deutschen Bezeichnungen der Germany Edition, ist eine SNOMED-CT-Lizenz nötig
  (Affiliate-Lizenz, Fassung April 2023). In Deutschland ist sie kostenfrei, wird über das National
  Release Center beim BfArM beantragt und gilt nur für die Nutzung in Deutschland.
- **Abgleich (2026-12-26/27):** Alle 650 verschiedenen SNOMED-CT-Codes in den Codelisten der 320 Elemente sind am MII
  TermServ (International Edition 2026-12-01) und an tx.fhir.de (Germany Edition 2026-11-15) mit derselben Bezeichnung
  bestätigt. Mit dem RF2-Paket des GPS sind die 372 neuen Codes nicht verglichen.
- **Abgleich (2026-12-25, Stand 175 Elemente):** Alle 278 SNOMED-CT-Codes der 175 Elemente sind aktiv, gehören zur
  International Edition 2026-07-01 und tragen deren englische Vorzugsbezeichnung (tx.fhir.org, in
  der International Edition abgefragt; die neuen Elemente zusätzlich am MII TermServ und an
  tx.fhir.de).
  Nicht mit dem RF2-Paket des GPS verglichen sind die 103 neuen Codes; das erweiterte GPS umfasst
  laut SNOMED International alle Inhalte der International Edition (siehe nächster Punkt).
- **Deutsche Wörter vor SNOMED-CT-Codes** in Hinweistexten der Elemente (z. B. „Husten“) sind eigene
  Wertbezeichnungen des Projekts, keine SNOMED-CT-Bezeichnungen und keine Übersetzungen.
- **Abgleich (2026-12-21, Stand 112 Elemente):** Alle 175 Codes der Elemente sind aktiv und tragen die englische
  Vorzugsbezeichnung der International Edition 2026-07-01 (tx.fhir.org, tx.fhir.de); ebenso die
  Codes in `docs/screening/` und den Entwürfen unter `docs/reviews/`, außer verworfenen Kandidaten
  im Screening-Prüfprotokoll. Seit 2026-03-11 umfasst das GPS laut SNOMED International alle
  Inhalte der International Edition. Die zuletzt als RF2-Paket verteilte GPS-Fassung (Oktober
  2025, auf Basis der International Edition 2025-07-01) hatte den alten, engeren Umfang: Von den
  175 Codes der Elemente stehen 80 darin, 95 erst im erweiterten GPS. Das Paket enthält nur die
  Mitgliederliste, keine Bezeichnungen.
- **Offen:** Ob der Katalog nach CC BY-ND 4.0 eine Sammlung unveränderter Auszüge ist oder
  abgeleitetes Material, ist juristisch nicht geprüft.
- **Quellen (gelesen 2026-11-28):**
  - Affiliate License Agreement, Fassung April 2023:
    https://www.snomed.org/_files/ugd/b17a0e_eb9ad064a1774ccaa7e53000b108afd5.pdf
  - Get SNOMED CT: https://www.snomed.org/get-snomed
  - Global Patient Set: https://www.snomed.org/gps (erneut gelesen 2026-12-21)
  - SNOMED International, „SNOMED International significantly expands the scope of the Global
    Patient Set“, 2026-03-11:
    https://www.snomed.org/news/snomed-international-significantly-expands-the-scope-of-the-global-patient-set
    (gelesen 2026-12-21)
  - Lizenztext CC BY-ND 4.0: https://creativecommons.org/licenses/by-nd/4.0/legalcode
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
  (veröffentlicht 2026-08-19). Seit 2026-12-20 geben auch die erzeugten Sichten (`catalog/`,
  `docs/phases-overview.md`) und die Hinweis-, Mapping- und Prüftexte der Elemente zu jedem LOINC-Code
  den Long Common Name an; seit 2026-12-21 auch `docs/audit-log.md` und das Screening-Prüfprotokoll
  (dort bei LOINC-Parts der Part-Name).
- **Bedingungen für die Weiterverwendung:** kostenfrei nach der LOINC-Lizenz. Der Hinweis oben
  muss auf der Seite stehen, von der das Material heruntergeladen wird. Jede entnommene Angabe muss
  den LOINC-Code tragen und einen LOINC-Namen enthalten („include the corresponding LOINC display
  name“). Feldinhalte nicht ändern. Keine Nutzung für einen
  konkurrierenden Standard.
- **Hinweise Dritter zu einzelnen LOINC-Begriffen** (Feld `EXTERNAL_COPYRIGHT_NOTICE`):
  - 44261-6 „Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]“ und 44249-1
    „PHQ-9 quick depression assessment panel [Reported.PHQ]“: Copyright © Pfizer Inc. All rights
    reserved. Developed by Drs. Robert L. Spitzer, Janet B.W. Williams, Kurt Kroenke and colleagues,
    with an educational grant from Pfizer Inc. No permission required to reproduce, translate,
    display or distribute.
  - 89209-1 „Beck Depression Inventory II total score [BDI]“: Copyright © 2017 NCS Pearson, Inc.
    Used with permission.
  - 96761-2 „Total score Barthel Index“: Barthel Index© MedChi, 1965. All Rights Reserved. The
    Maryland State Medical Society holds the copyright for the Barthel Index. Mahoney FI, Barthel
    D. "Functional evaluation: the Barthel Index." Maryland State Med Journal 1965;14:56-61. Used
    with permission. Permission is required to modify the Barthel Index or to use it for
    commercial purposes.
  - 75261-8 „How intense was your average pain in the past 7 days [PROMIS]“ und 92149-4 „PROMIS
    dyspnea severity - version 1.0 T-score“: Copyright © 2010 PROMIS Health Organization or other
    individuals/entities that have contributed information and materials to Assessment Center,
    and are being used with the permission of the copyright holders. Use of PROMIS instruments
    (e.g., item banks, short forms, profile measures) are subject to the PROMIS Terms and
    Conditions available at: http://www.assessmentcenter.net/TandC.aspx
  - 98070-6 „Medical Research Council breathlessness scale grade“: Used with the permission of the
    Medical Research Council
  - 101807-6 „Malnutrition risk screen results indicator“: © Skipper A, Coltman A, Tomesko J, et
    al. Position of the Academy of Nutrition and Dietetics: Malnutrition (Undernutrition) Screening
    Tools for All Adults. J Acad Nutr Diet. Apr 2020;120(4):709-713.
    doi:10.1016/j.jand.2019.09.011. Used with Permission.
  - 70633-3 „Functional Assessment of Cancer Therapy for patients with neurotoxicity questionnaire - 12 items -
    version 4 (FACT-GOG-NTX 12) [FACIT]“ (nur im Hinweistext von `neurotoxicityAssessment`): Copyright © 2010
    FACIT.org. Used with permission. All translations, adaptations, symptom indices, computer programs, and scoring
    algorithms, and any other related documents of the Functional Assessment of Chronic Illness Therapy (FACIT)
    Measurement System, including the Functional Assessment of Cancer Therapy (FACT), are owned and copyrighted by, and
    the intellectual property of, David Cella, Ph.D.

  Diese Vermerke sind wörtlich aus LOINC übernommen (Detailseiten gelesen 2026-12-20; 70633-3 an tx.fhir.org,
  2026-12-27). Am 2026-12-27 sind alle LOINC-Codes der 320 Elemente an tx.fhir.org auf solche Vermerke abgefragt;
  weitere gibt es nicht. „Used with permission“ ist dort die
  Aussage von Regenstrief über die eigene Erlaubnis, keine Aussage dieses Repositorys.
- **Hinweise Dritter zu LOINC-Begriffen, die nur in `docs/reviews/` und `docs/screening/` vorkommen**
  (Entwürfe und Prüfberichte, nicht im Katalog):
  - 55757-9 „Patient Health Questionnaire 2 item (PHQ-2) [Reported]“, 55758-7 „Patient Health
    Questionnaire 2 item (PHQ-2) total score [Reported]“, 70274-6 „Generalized anxiety disorder 7
    item (GAD-7) total score [Reported.PHQ]“: Copyright © Pfizer Inc. All rights reserved. Developed
    by Drs. Robert L. Spitzer, Janet B.W. Williams, Kurt Kroenke and colleagues, with an educational
    grant from Pfizer Inc. No permission required to reproduce, translate, display or distribute.
  - 70726-5 „Functional Assessment of Chronic Illness Therapy-Fatigue Questionnaire - version 4
    (FACIT-F)“: Copyright © 2010 FACIT.org. Used with permission. All translations, adaptations,
    symptom indices, computer programs, and scoring algorithms, and any other related documents of
    the Functional Assessment of Chronic Illness Therapy (FACIT) Measurement System, including the
    Functional Assessment of Cancer Therapy (FACT), are owned and copyrighted by, and the
    intellectual property of, David Cella, Ph.D.
  - 52495-9 „Confusion Assessment Method (CAM)“: Copyright © 2003 Sharon K. Inouye, M.D., MPH.
    Adapted from: Inouye SK, vanDyck CH, Alessi CA, Balkin S, Siegal AP, Horwitz RI. Clarifying
    confusion: The Confusion Assessment Method. A new method for detection of delirium. Ann Intern
    Med. 1990; 113: 941-948. Confusion Assessment Method: Training Manual and Coding Guide. Used with
    permission.
  - 89204-2 „Patient Health Questionnaire-9: Modified for Teens total score [Reported.PHQ.Teen]“:
    © 2010 The Reach Institute. Used with permission. Permission granted from the GLAD-PC Steering
    Committee and the REACH Institute (www.TheReachInstitute.org)
  - 45670-7 „Emphysema or COPD [Minimum Data Set]“: InterRAI holds the copyright to Version 2.0 of
    the RAI for long term care outside of the US. Supplemental help and contextual information for
    MDS items in LOINC was derived from Version 2.0 of the RAI/MDS manual, and should not be
    reproduced outside of the United States without permission of InterRAI. Within the US, Version
    2.0 is in the public domain. Die Lizenzbedingungen von interRAI (u. a. nur nicht-kommerzielle
    Nutzung, Instrument nicht wesentlich ändern) und ein zusätzlicher SNOMED-CT-Vermerk stehen
    vollständig unter https://loinc.org/45670-7/. Der Code kommt nur im Screening-Prüfprotokoll
    vor; vor einer Übernahme nach `elements/` ist die Nutzung zu klären.

  Vor der Übernahme eines dieser Codes nach `elements/` gehören Name und Hinweis in den Abschnitt
  davor.
- **Quellen (gelesen 2026-11-28):**
  - LOINC Copyright Notice and License: https://loinc.org/license/
  - Detailseiten: https://loinc.org/44261-6/ , https://loinc.org/89209-1/ ,
    https://loinc.org/96761-2/ ; gelesen 2026-12-20: https://loinc.org/44249-1/ ,
    https://loinc.org/75261-8/ , https://loinc.org/92149-4/ , https://loinc.org/98070-6/ ,
    https://loinc.org/55757-9/ , https://loinc.org/55758-7/ , https://loinc.org/70274-6/ ,
    https://loinc.org/70726-5/ , https://loinc.org/52495-9/ , https://loinc.org/101807-6/ ,
    https://loinc.org/89204-2/ , https://loinc.org/45670-7/ ; die übrigen 254 in `docs/reviews/`
    und `docs/screening/` genannten LOINC-Codes tragen dort keinen Hinweis Dritter
  - Downloads (Version 2.83): https://loinc.org/downloads/

### ICD-10-GM und OPS

- **Rechteinhaber:** Bundesinstitut für Arzneimittel und Medizinprodukte (BfArM); ICD-10:
  Weltgesundheitsorganisation (WHO).
- **Quellenangabe (wörtlich aus dem Anhang der Downloadbedingungen, Teil I und II):**

  > ICD-10-GM Version 2026. Die vorliegende Ausgabe beruht (1) auf der vollständigen amtlichen
  > Fassung der Internationalen statistischen Klassifikation der Krankheiten und verwandter
  > Gesundheitsprobleme, 10. Revision, und (2) auf der australischen ICD-10-AM, First Edition. Die
  > englischsprachige Originalausgabe zu (1) wurde 1992 von der Weltgesundheitsorganisation (WHO)
  > veröffentlicht als International Statistical Classification of Diseases and Related Health
  > Problems, Tenth Revision, Geneva, WHO, Vol. 1, 1992; die englischsprachige Originalausgabe zu (2)
  > wurde 1998 vom australischen National Centre for Classification in Health veröffentlicht als
  > Volume 1 of The International Statistical Classification of Diseases and Related Health Problems,
  > 10th Revision, Australian Modification (ICD-10-AM), First Edition. © zu (1):
  > Weltgesundheitsorganisation (WHO) 1992. © zu (2): Commonwealth of Australia 1998. Der
  > Generaldirektor der Weltgesundheitsorganisation (WHO) hat die Übersetzungsrechte für eine
  > deutschsprachige Ausgabe an das Bundesinstitut für Arzneimittel und Medizinprodukte (BfArM)
  > vergeben, das für die Übersetzung allein verantwortlich ist. Das Commonwealth of Australia hat die
  > Übersetzungsrechte für eine deutschsprachige Ausgabe an das Bundesinstitut für Arzneimittel und
  > Medizinprodukte (BfArM) vergeben, das für die Übersetzung allein verantwortlich ist. Herausgegeben
  > vom Bundesinstitut für Arzneimittel und Medizinprodukte (BfArM) im Auftrag des
  > Bundesministeriums für Gesundheit (BMG). Die Erstellung bzw. der Druck erfolgt unter Verwendung
  > der maschinenlesbaren Fassung des Bundesinstituts für Arzneimittel und Medizinprodukte (BfArM).

  > OPS Version 2026. Herausgegeben vom Bundesinstitut für Arzneimittel und Medizinprodukte (BfArM)
  > im Auftrag des Bundesministeriums für Gesundheit (BMG). Die Erstellung bzw. der Druck erfolgt
  > unter Verwendung der maschinenlesbaren Fassung des Bundesinstituts für Arzneimittel und
  > Medizinprodukte (BfArM).

  Die Versionsangabe „Version 2026“ ist ergänzt; der Anhang nennt für Druckwerke zusätzlich ISBN und
  weitere Angaben, die hier nicht zutreffen.
- **Im Katalog:** Codes mit deutschen Titeln. Die Anzeigetexte wurden mit dem Terminologieserver
  der Medizininformatik-Initiative abgeglichen (siehe [`docs/reviews/`](docs/reviews/)).
- **Bedingungen für die Weiterverwendung:** amtliche Werke nach § 5 Abs. 2 UrhG. Die
  Nutzungsrechte bestehen, wenn das Änderungsverbot (§ 62 UrhG) und das Gebot der Quellenangabe
  (§ 63 UrhG) beachtet werden. ICD-10-GM: keine kommerzielle Werbung.
- **Quelle (gelesen 2026-11-28, Anhänge wörtlich abgeglichen 2026-12-20; eine neuere Fassung war
  auf der Download-Seite des BfArM nicht verlinkt):** BfArM, Downloadbedingungen für ICD-10-GM, OPS,
  ICD-10-WHO, Alpha-ID-SE, ICD-O-3 und ICF, Stand 2025-08-01, Teil I und II mit Anhängen:
  https://www.bfarm.de/SharedDocs/Downloads/DE/Kodiersysteme/downloadbedingungen_20250801.pdf?__blob=publicationFile

### ICD-O-3 (deutsche Ausgabe)

- **Rechteinhaber:** WHO; deutsche Ausgabe: BfArM.
- **Quellenangabe (wörtlich aus dem Anhang der Downloadbedingungen, „Quellenangaben für die ICD-O-3
  Zweite Revision, Stand November 2020“):**

  > Die englischsprachige Originalausgabe wurde 2019 von der Weltgesundheitsorganisation (WHO)
  > veröffentlicht als International Classification of Diseases for Oncology (ICD-O) – 3rd Edition,
  > 2nd Revision, 2019. © World Health Organization (WHO) 2019. Der Generaldirektor der
  > Weltgesundheitsorganisation (WHO) hat die Übersetzungs-, Veröffentlichungs- und Verwertungsrechte
  > für eine deutschsprachige Ausgabe an das Bundesinstitut für Arzneimittel und Medizinprodukte
  > (BfArM) vergeben, das für die Übersetzung allein verantwortlich ist. ICD-O-3-Kodes, -Begriffe und
  > -Texte © Bundesinstitut für Arzneimittel und Medizinprodukte (BfArM), übersetzt von der
  > International Classification of Diseases for Oncology, 3rd Edition – ICD-O-3, herausgegeben durch
  > die Weltgesundheitsorganisation (WHO). Herausgegeben vom Bundesinstitut für Arzneimittel und
  > Medizinprodukte (BfArM) im Auftrag des Bundesministeriums für Gesundheit (BMG). Die Erstellung
  > bzw. der Druck erfolgt unter Verwendung der maschinenlesbaren Fassung des Bundesinstituts für
  > Arzneimittel und Medizinprodukte (BfArM).
- **Im Katalog:** 11 Codes. Die deutschen Begriffe waren wortgleich mit der Online-Fassung des BfArM
  (geprüft 2026-12-20). Einen Ausgabestand nennt der Katalog nicht.
  **Seit 2026-12-21 ohne Anzeigetexte:** Bis zur Antwort des BfArM stehen im Repository nur die Codes, in den
  Elementen, Entwürfen, Excel-Mappen, Sichten und Berichten (Audit-Log §33; `scripts/check-license-privacy.py`
  meldet einen Anzeigetext als Fehler). Die Bezeichnungen stehen in der Online-Fassung des BfArM und am MII TermServ.
- **Bedingungen für die Weiterverwendung:** amtliches Werk nach § 5 Abs. 2 UrhG. Codes,
  Begriffe und Texte nicht ändern, Quelle angeben. Nach den Vorgaben der WHO ist die deutsche
  Ausgabe nur für den Einsatz innerhalb Deutschlands bestimmt. Keine Verwendung für Marketing
  oder Werbung.
- **In Klärung:** Dieses Repository ist weltweit abrufbar. Ob der Hinweis auf die Verwendung in
  Deutschland genügt, ist offen. Offen ist auch, ob Teil V § 1 Nr. 4 d der Downloadbedingungen
  eine eigene Genehmigung verlangt; die Bestimmung knüpft Anwendungen akademischer Einrichtungen
  an eine Genehmigung des BfArM. Bis zur Antwort stehen nur die Codes im Repository (Risikoabwägung: `docs/reviews/2026-12-20-lizenzpruefung.md` §9.7; Anfrage vorbereitet: `docs/reviews/2026-12-21-anfragen-rechteinhaber.md`).
- **Quelle (gelesen 2026-11-28):** BfArM, Downloadbedingungen, Stand 2025-08-01, Teil V mit
  Anhang (Adresse wie bei ICD-10-GM).

### ICF (deutsche Ausgabe)

- **Rechteinhaber:** WHO; deutsche Ausgabe übersetzt und herausgegeben vom BfArM.
- **Quellenangabe (wörtlich aus dem Anhang der Downloadbedingungen, „Quellenangaben für die ICF,
  Stand Oktober 2005“):**

  > Die englischsprachige Originalausgabe wurde 2001 von der Weltgesundheitsorganisation (WHO)
  > veröffentlicht als International Classification of Functioning, Disability and Health. © World
  > Health Organization (WHO) 2001. Der Generaldirektor der Weltgesundheitsorganisation (WHO) hat die
  > Übersetzungs-, Veröffentlichungs- und Verwertungsrechte für eine deutschsprachige Ausgabe an das
  > Bundesinstitut für Arzneimittel und Medizinprodukte (BfArM) vergeben, das für die Übersetzung
  > allein verantwortlich ist. ICF-Kodes, -Begriffe und -Texte © Weltgesundheitsorganisation (WHO),
  > übersetzt und herausgegeben durch das Bundesinstitut für Arzneimittel und Medizinprodukte
  > (BfArM) von der International Classification of Functioning, Disability and Health – ICF,
  > herausgegeben durch die Weltgesundheitsorganisation (WHO). Herausgegeben vom Bundesinstitut für
  > Arzneimittel und Medizinprodukte (BfArM). Die Erstellung bzw. der Druck erfolgt unter Verwendung
  > der maschinenlesbaren Fassung des Bundesinstituts für Arzneimittel und Medizinprodukte (BfArM).
- **Im Katalog:** vier Codes (b280, b440, d4, d5). Einen Ausgabestand nennt der Katalog nicht; die
  Online-Fassung des BfArM ist die Version 2005.
  **Seit 2026-12-21 ohne Anzeigetexte:** Bis zur Antwort des BfArM stehen im Repository nur die Codes, in den
  Elementen, Entwürfen, Excel-Mappen, Sichten und Berichten (Audit-Log §33; `scripts/check-license-privacy.py`
  meldet einen Anzeigetext als Fehler). Die Bezeichnungen stehen in der Online-Fassung des BfArM (Link unten).
- **Bedingungen für die Weiterverwendung:** wie ICD-O-3. Zusätzlich ist die ICF so zu nutzen,
  wie die Klassifikation es beschreibt.
- **In Klärung:** die weltweite Abrufbarkeit und die Frage der Genehmigung nach Teil VI § 1 Nr. 4 d
  (beides wie bei ICD-O-3). Drei Anzeigetexte, die vom amtlichen Titel abwichen, sind seit
  2026-12-20 berichtigt (`dyspneaIntensityNrs`, `functionalStatus`; Audit-Log §22). Bis zur Antwort stehen nur die Codes im Repository (Risikoabwägung: `docs/reviews/2026-12-20-lizenzpruefung.md` §9.7; Anfrage vorbereitet: `docs/reviews/2026-12-21-anfragen-rechteinhaber.md`).
- **Quellen (gelesen 2026-11-28):**
  - BfArM, Downloadbedingungen, Stand 2025-08-01, Teil VI mit Anhang (Adresse wie bei
    ICD-10-GM)
  - BfArM, ICF Version 2005, Online-Fassung:
    https://klassifikationen.bfarm.de/icf/icfhtml2005/index.htm

### ATC

- **Rechteinhaber:** WHO Collaborating Centre for Drug Statistics Methodology, Oslo
  (ATC/DDD-System).
- **Quellenangabe:** © WHO Collaborating Centre for Drug Statistics Methodology, Oslo, Norway.
  ATC/DDD Index, https://atcddd.fhi.no/atc_ddd_index/ (Namen abgerufen 2026-12-21, alle 44
  erneut verglichen 2026-12-27).
- **Im Katalog:** 44 Codes mit Bezeichnung (42 Wirkstoffe, zwei Gruppen), in den
  Entwürfen 39 verschiedene. Seit 2026-12-21 stehen dort die **englischen Namen des
  WHO-Zentrums**, unverändert in dessen Schreibweise (Wirkstoffe klein, Gruppen wie im Index).
  Die Namen der amtlichen deutschen Fassung (WIdO) sind entfernt.
- **Bedingungen für die Weiterverwendung:** Quelle (das WHO-Zentrum) angeben, nicht ändern,
  keine Vervielfältigung und Verbreitung zu kommerziellen Zwecken. Dieses Verbot gilt auch für
  Nutzer:innen des Katalogs; CC BY 4.0 erfasst die ATC-Inhalte nicht.
- **Amtliche deutsche Fassung:** Sie ist urheberrechtlich geschützt (WIdO); Nachdruck und
  öffentliche Wiedergabe auch von Teilen brauchen die Genehmigung des AOK-Bundesverbandes. Der
  Katalog nutzt sie nicht mehr. Eine Anfrage, ob die deutschen Namen genutzt werden dürfen, ist
  vorbereitet (`docs/reviews/2026-12-21-anfragen-rechteinhaber.md`).
- **Quellen (gelesen 2026-11-28):**
  - BfArM, ATC: https://www.bfarm.de/DE/Kodiersysteme/Klassifikationen/ATC/_node.html
  - Amtliche Fassung 2026, Deckblatt und Impressum:
    https://www.bfarm.de/SharedDocs/Downloads/DE/Kodiersysteme/ATC/atc-ddd-amtlich-2026.pdf?__blob=publicationFile
  - WHO Collaborating Centre, Copyright Disclaimer (gelesen 2026-12-21): https://atcddd.fhi.no/copyright_disclaimer/

### KDL

- **Rechteinhaber:** DVMD e. V.
- **Vermerk:** Klinische Dokumentenklassen-Liste (KDL) © DVMD e. V.
- **Im Katalog:** KDL-Codes. Die deutschen Bezeichnungen waren wortgleich mit KDL 2026.0.0 (geprüft an
  tx.fhir.de, 2026-12-20; Vermerk dort: „2026 DVMD e.V.“).
  **Seit 2026-12-21 ohne Anzeigetexte:** Bis zur Antwort des DVMD stehen im Repository nur die Codes, in den
  Elementen, Entwürfen, Excel-Mappen, Sichten und Berichten (Audit-Log §33; `scripts/check-license-privacy.py`
  meldet einen Anzeigetext als Fehler). Die Bezeichnungen stehen in der KDL des DVMD (Simplifier, Paket `dvmd.kdl.r4`) und an tx.fhir.de.
- **In Klärung:** Veröffentlichte Lizenz- oder Nutzungsbedingungen wurden nicht gefunden (erneut
  gesucht am 2026-12-20: DVMD-Seite, Simplifier, Paket `dvmd.kdl.r4`, tx.fhir.de). Die Bedingungen
  sind beim DVMD zu erfragen. Bis zur Antwort stehen nur die Codes im Repository (Risikoabwägung: `docs/reviews/2026-12-20-lizenzpruefung.md` §9.7; Anfrage vorbereitet: `docs/reviews/2026-12-21-anfragen-rechteinhaber.md`).
- **Quelle (gelesen 2026-11-28):** KDL auf Simplifier: https://simplifier.net/kdl

### MedDRA

- **Rechteinhaber:** International Council for Harmonisation of Technical Requirements for
  Pharmaceuticals for Human Use (ICH); Verwaltung durch die MSSO.
- **Hinweis:** MedDRA® the Medical Dictionary for Regulatory Activities terminology is the
  international medical terminology developed under the auspices of the International Council
  for Harmonisation of Technical Requirements for Pharmaceuticals for Human Use (ICH). MedDRA®
  trademark is registered by ICH.
- **Im Katalog:** keine MedDRA-Codes mehr. Die drei Beispiel-Codings in `adverseEventCtcae` und
  zwei weitere Codes in Hinweisen und Entwürfen sind am 2026-12-20 entfernt worden (Entscheidung der
  Maintainer:in, Audit-Log §22). Das Element nennt Ereignisse als CTCAE-Begriffe des National
  Cancer Institute und verweist für MedDRA-Codes auf das ValueSet `mii-vs-onko-nebenwirkung-art` der
  Medizininformatik-Initiative. Ältere Fassungen (Git-Historie, Releases bis `v0.1.0-rc.2`) enthalten
  die Codes noch. Die CTCAE beruhen nach Angabe des NCI auf MedDRA-Begriffen.
- **Bedingungen für die Weiterverwendung:** Subskribenten dürfen MedDRA nicht veröffentlichen oder
  an Dritte weitergeben. Akademische Einrichtungen, die kodierte Daten mit wenig oder keiner
  Hierarchie erhalten, brauchen laut MSSO keine Subskription. In
  Publikationen sind Beispiele mit weniger als 1 000 Begriffen erlaubt. Nach der MSSO-Erklärung
  vom 2026-05-20 dürfen MedDRA-Inhalte mit KI-Werkzeugen nur intern oder zwischen Subskribenten
  genutzt werden, nicht auf offenen Plattformen oder in öffentlich zugänglichen Datensätzen.
- Dieses Repository beruft sich auf keine Subskription. Es ist öffentlich und wird mit
  KI-Werkzeugen gepflegt (siehe [`AI_USAGE.md`](AI_USAGE.md)); deshalb nimmt es keine MedDRA-Codes
  auf.
- **Quellen (gelesen 2026-11-28):**
  - MedDRA, Terms & Conditions: https://www.meddra.org/node/2773
  - MSSO, Statement on MedDRA Data Sharing, 2026-05-20:
    https://files.meddra.org/www/Website%20Files/Welcome%20Pages/001418%20Statement%20on%20MedDRA%20Data%20Sharing.pdf
  - MedDRA, Subscription Process: https://www.meddra.org/subscription/process

### UCUM

- **Rechteinhaber:** Regenstrief Institute, Inc.
- **Vermerk:** Einheiten nach The Unified Code for Units of Measure (UCUM), Copyright ©
  Regenstrief Institute, Inc. All rights reserved. Licensed under the UCUM License.
- **Im Katalog:** einzelne Einheiten im Feld `units` (zum Beispiel `%`, `mg/d`, `kg/m2`,
  `{score}`), nicht das vollständige Werk.
- **Bedingungen für die Weiterverwendung:** kostenfrei nach der UCUM-Lizenz, Version 1.2 (Dezember
  2026). Keine Änderung, kein abgeleitetes Werk (Abschnitt 3(a)). Die Hinweispflicht der Lizenz gilt
  für die Weitergabe des vollständigen Werks (Abschnitt 3(b)).
- **Quelle (gelesen 2026-12-20):** https://ucum.org/license

### RadLex, NCI Thesaurus, DICOM, openEHR, RadElement und EBM

Diese Systeme kommen in Elementen der Phase `screening` (seit 2026-12-25) und seit 2026-12-27 auch in
weiteren Phasen vor: NCI Thesaurus in `diagnostics` und `treatment` (ein Code auch im Mapping von `tnmStage`, Phase `primarycare`),
DICOM in `treatment`. Sie stehen damit auch in `catalog/`, außerdem in `docs/screening/`. Die Codelisten aller Elemente enthalten
5 RadLex-, 17 NCIt- und 6 DICOM-Codes, alle am MII TermServ bestätigt. Mit Hinweisen und Mappings nennen die Elemente
58 NCIt-Codes; alle sind bei den NCI Enterprise Vocabulary Services vorhanden (2026-12-27).

Stand 2026-12-25, Phase `screening`:
In den Codelisten der Elemente stehen 5 RadLex-, 2 NCIt- und 4 DICOM-Codes; der MII TermServ kennt alle
elf mit diesem Namen (2026-12-25; für RID12357 zeigt er die deutsche Bezeichnung, der englische Name
stimmt mit tx.fhir.org überein). Zählt man Hinweise und Mappings mit, nennen die Elemente 26 RadLex-,
10 NCIt- und 17 DICOM-Codes; alle 53 sind am MII TermServ bestätigt (RadLex 4.3, NCIt 26.0.5, DICOM
2025.3; geprüft 2026-12-25; die Hinweise in den Elementen nennen den Stand der Zuordnung vom Oktober). Abgleich der Fundorte in `docs/screening/` am 2026-12-21, die Anzeigetexte stimmen: 13 RadLex-RIDs
(12 mit tx.fhir.org, RadLex 4.1.0; RID50142 „incidental imaging finding“ mit dem RadLex Term
Browser, Version 4.4, Name seit 4.0 so), 2 NCIt-Codes mit den NCI EVS und 23 DICOM-Codes mit
tx.fhir.org.

- **RadLex®:** © The Radiological Society of North America (RSNA). Genutzt nach der RadLex License,
  Version 2.1 (2025-01-06):
  https://www.rsna.org/uploadedFiles/RSNA/Content/Informatics/RadLex_License_Agreement_and_Terms_of_Use_V2_Final.pdf .
  Die Lizenz erlaubt die weltweite, kostenfreie Weitergabe, verlangt aber, Empfängern einen Hinweis
  und eine Kopie der Lizenz zu geben (Abschnitt 3(a)); Code, Name und Synonyme dürfen nicht geändert
  werden (3(e)). Dieser Katalog ist nicht RadLex und wird von der RSNA weder unterstützt noch
  empfohlen. Eine Kopie der Lizenz liegt bei: `docs/screening/RadLex-License-2.1.pdf` (geladen
  2026-12-20 von der Adresse oben). Vermerk nach dem Muster der Lizenz: Copyright 2014 – The
  Radiological Society of North America (RSNA), all rights reserved. Licensed under RadLex License
  Version 2.1. You may obtain a copy of the license at: http://www.rsna.org/radlexdownloads/
- **NCI Thesaurus™:** National Cancer Institute, Enterprise Vocabulary Services
  (https://evs.nci.nih.gov/). Lizenz: CC BY 4.0
  (https://evs.nci.nih.gov/ftp1/NCI_Thesaurus/ThesaurusTermsofUse.htm). Ausgewählte Einträge.
- **DICOM®:** Codes aus dem DICOM-Standard, PS3.16 (Content Mapping Resource). Das Urheberrecht am
  Text des Standards liegt bei der National Electrical Manufacturers Association (NEMA). Für die
  Nutzung ist laut NEMA keine Lizenzgebühr und keine Erlaubnis nötig
  (https://www.dicomstandard.org/participate). DICOM® ist eine eingetragene Marke der NEMA.

- **openEHR-Archetypen:** Elemente und Entwürfe verweisen auf Archetypen des openEHR Clinical
  Knowledge Manager (https://ckm.openehr.org) mit Archetyp-ID, Revision, Pfad und at-Code.
  Copyright openEHR Foundation; Lizenz der klinischen Modelle: Creative Commons
  Attribution-ShareAlike (https://openehr.org/governance/#licensing, gelesen 2026-12-21). Der
  Katalog enthält keine Archetypen und keine bearbeiteten Fassungen.
- **RadElement:** Element-IDs und Namen der ACR-RSNA RadElement Common Data Elements
  (https://radelement.org), unverändert, in fünf Elementen der Phase `screening` und im Dossier. Lizenz: CC BY-ND 4.0
  (https://creativecommons.org/licenses/by-nd/4.0/; https://radelement.org/about/license, gelesen
  2026-12-21). Dieser Katalog wird von ACR und RSNA weder unterstützt noch empfohlen.
- **EBM:** Gebührenordnungspositionen des Einheitlichen Bewertungsmaßstabs, Quelle:
  Kassenärztliche Bundesvereinigung, https://www.kbv.de/html/ebm.php; GOP 01871 bis 01881 nach dem Beschluss
  des Erweiterten Bewertungsausschusses, 87. Sitzung, wirksam ab 2026-04-01. Nur Nummern als
  Abrechnungsbezug. Die KBV erlaubt das Zitieren ihrer Dokumente mit Quellenangabe
  (https://www.kbv.de/impressum, gelesen 2026-12-21).

### Terminologieserver

Die Codes wurden am MII TermServ, an tx.fhir.de und an tx.fhir.org geprüft. Keiner der Server
gibt ein Recht, abgefragte Inhalte zu veröffentlichen; es gelten die Bedingungen der Rechteinhaber
oben (tx.fhir.de: https://tx.fhir.de/de/terms ; MII TermServ: https://mii-termserv.de/licenses).

### HL7 FHIR

- **Rechteinhaber:** Health Level Seven International (HL7).
- **Vermerk:** HL7® und FHIR® sind eingetragene Marken von Health Level Seven International.
- **Im Katalog:** Adressen und Pfade von FHIR-Ressourcen, Profilen und ValueSets. In den
  Elementen der Phasen `screening` und `diagnostics`, den Entwürfen und der Screening-Mappe außerdem einzelne Codes mit Anzeigetext aus HL7
  Terminology (THO), z. B. `v3-ParticipationMode`, `v3-ActReason`, `consentscope`. Vermerk der
  Codesysteme: „This material derives from the HL7 Terminology THO. THO is copyright ©1989+ Health
  Level Seven International and is made available under the CC0 designation.“
  (https://terminology.hl7.org/license.html, gelesen 2026-12-21 über tx.fhir.org).
- **MII-Consent-Codes:** Die Screening-Entwürfe nennen Codes des CodeSystems
  `urn:oid:2.16.840.1.113883.3.1937.777.24.5.3` (MII Kerndatensatz Modul Consent, MII Task Force
  Consent Umsetzung). Im FHIR-Paket 2026.0.0 ist keine Lizenz angegeben (geprüft 2026-12-21).
- **Bedingungen für die Weiterverwendung:** Die FHIR-Spezifikation steht unter CC0 („No Rights
  Reserved“). Die Nutzung von SNOMED CT ist davon nicht gedeckt.
- **Quelle (gelesen 2026-11-28):** https://www.hl7.org/fhir/R4/license.html

## 2 Zitate und Fundstellen

Seit 2026-12-21 enthält das Repository **keine wörtlichen Zitate aus fremden Quellen** mehr, auch
nicht aus Gesetzen und Richtlinien. In `elements/`, in den Entwürfen, in
`docs/screening/pruefprotokoll.json` und in den Berichten unter `docs/reviews/` und
`docs/screening/` stehen stattdessen die Fundstellen (Quelle, Version, Kapitel, Empfehlung,
Tabelle oder Paragraf, Adresse, Prüfdatum) und der Inhalt in eigenen Worten. Ersetzte Stellen in
Berichten tragen den Vermerk „[Zitat entfernt, siehe Fundstelle]“ oder „[Wortlaut nicht
wiedergegeben, siehe Fundstelle]“. Ältere Fassungen in der Git-Historie enthalten die Zitate
noch.

Geblieben sind:

- kurze Bezeichnungen, ohne die eine Fundstelle nicht auffindbar ist (Titel, Kapitel- und
  Tabellenüberschriften, Namen von Feldern, Skalen und Instrumenten);
- Codes mit den Anzeigetexten, die die Lizenzen der Terminologien vorschreiben, und die
  Pflichtvermerke der Rechteinhaber (§ 1);
- Zeitpläne aus Tabellen (z. B. Onkopedia NSCLC Tab. 12, SCLC Tab. 9) als eigene Darstellung der
  Termine, ohne Wortlaut der Tabelle;
- der Wortlaut der eigenen MiHUB-Erhebungen (`quote` bei den Quellen `mihub-erhebung-…`,
  `docs/reviews/2026-10-13-erhebungen.md`); er steht unter CC BY 4.0.

Die Regel für neue Beiträge steht in [`CONTRIBUTING.md`](CONTRIBUTING.md), Abschnitt „Zitate und
Fundstellen“; das Schema lässt `quote` nur bei der eigenen Erhebung zu. Die Rechte an den Quellen
liegen bei den Herausgebern:

| Quelle im Katalog | Herausgeber | Rechte |
| --- | --- | --- |
| S3-LL Lungenkarzinom, S3-LL Palliativmedizin, S3-LL Supportive Therapie, S3-LL Psychoonkologie | Leitlinienprogramm Onkologie (AWMF, Deutsche Krebsgesellschaft, Deutsche Krebshilfe) | urheberrechtlich geschützt; Verwertung außerhalb des Urheberrechtsgesetzes nur mit schriftlicher Zustimmung der OL-Redaktion; laut Leitlinie darf kein Teil ohne schriftliche Genehmigung der OL-Redaktion reproduziert werden (geprüft an der S3-LL Lungenkarzinom 5.1, Kap. 1.7) |
| S3-LL Tabakentwöhnung | AWMF, federführende Fachgesellschaften | Bedingungen nicht geprüft |
| Onkopedia NSCLC, SCLC, Impfungen | DGHO Deutsche Gesellschaft für Hämatologie und Medizinische Onkologie e. V. | urheberrechtlich geschützt; Kopien nur für den privaten, nicht-kommerziellen Gebrauch; Verwertung außerhalb des Urheberrechts nur mit schriftlicher Zustimmung der DGHO |
| OCP Lung (AU) | Cancer Council Victoria and Department of Health Victoria | im Dokument keine Lizenz angegeben |
| AG LONKO (Nationaler Krebsplan) | Bundesministerium für Gesundheit | Bedingungen nicht geprüft |
| G-BA Krebsfrüherkennungs-Richtlinie, Mindestmengenregelungen, ASV-Richtlinie | Gemeinsamer Bundesausschuss | Bedingungen nicht geprüft |
| EORTC QLQ-C30 Scoring Manual | EORTC Quality of Life Group | © EORTC; Vervielfältigung nur mit Erlaubnis |
| Klein A-A et al., Die Onkologie 32(1):91–99, 2026, doi:10.1007/s00761-025-01867-1 | Autor:innen; Springer | CC BY 4.0 laut Crossref-Metadaten des Artikels |
| STIKO-Empfehlungen 2026, Epidemiologisches Bulletin 4/2026 und 28/2026 | Robert Koch-Institut | CC BY 4.0 |
| DKG-Erhebungsbogen Lungenkrebszentren mit Datenblatt und FAQ, Erhebungsbögen Pathologie, Radioonkologie und ambulante Onkologie | Deutsche Krebsgesellschaft (DKG), OnkoZert | Bedingungen nicht geprüft |
| ACR Lung-RADS v2022 und Data Dictionary | American College of Radiology | Bedingungen nicht geprüft |
| DRG/DGP/DGT-Positionspapier, Whitepaper Blum et al. | Autor:innen; Georg Thieme Verlag (Pneumologie, RöFo) | Bedingungen nicht geprüft |
| KBV PraxisInfoSpezial, KV-Berichtsvorlagen (KVBW, KVBB) | Kassenärztliche Bundesvereinigung; Kassenärztliche Vereinigungen | Bedingungen nicht geprüft |
| Beschlüsse des (Erweiterten) Bewertungsausschusses, Bundesmantelvertrag-Ärzte mit Strahlendiagnostik-Vereinbarung (Anlage 3) | KBV und GKV-Spitzenverband | Bedingungen nicht geprüft |
| G-BA, Tragende Gründe zur KFE-RL | Gemeinsamer Bundesausschuss | Bedingungen nicht geprüft |
| ERS/ESTS/ESTRO/ESR/ESTI/EFOMP-Statement, ESTI-Empfehlungen 2026 | Autor:innen; European Journal of Cardio-Thoracic Surgery, European Radiology | Lizenz der Artikel nicht geprüft (Abruf über PubMed Central) |
| NHS England Lung Cancer Screening Programme | NHS England | Open Government Licence v3.0, laut Nutzungsbedingungen von NHS England (gelesen 2026-12-20). Vermerk: Contains public sector information licensed under the Open Government Licence v3.0. |
| Ratsempfehlung 2022/C 473/01 | Rat der Europäischen Union (EUR-Lex) | Weiterverwendung von EU-Dokumenten mit Quellenangabe erlaubt (Beschluss 2011/833/EU); nicht im Einzelnen geprüft |
| Vorgaben zu Fortbildungsmaßnahmen nach § 43 KFE-RL | Bundesärztekammer | Bedingungen nicht geprüft |
| BfS-35/21, wissenschaftliche Bewertung der Lungenkrebsfrüherkennung | Bundesamt für Strahlenschutz | Bedingungen nicht geprüft |
| Onkologischer Basisdatensatz: Feldbeschreibung 2021 und XML-Schema 3.1.0 | Arbeitsgemeinschaft Deutscher Tumorzentren, GEKID, basisdatensatz.de | Bedingungen nicht geprüft; der Katalog nennt Feldnummern, Feldnamen und Schlüssel |
| LuKrFrühErkV, StrlSchG, StrlSchV, BKV, SGB V, SGB VII, BKRG, BGB, GenDG, GenDV, UVAV; Sächsisches Krebsregistergesetz (`elements/`, `docs/screening/`, Quellen-Extraktion) | Bund; Freistaat Sachsen | amtliche Werke nach § 5 Abs. 1 UrhG, kein Urheberrechtsschutz |
| BPMN-Modelle und Quellenlisten des Pfad-Repositorys (`elements/`, `docs/screening/`) | Forschungsgruppe Digital Health, TU Dresden | eigenes Projekt |
| Expert:innen-Erhebung MiHUB | Beitragende der Erhebung | eigene Projektinhalte, keine fremde Quelle; Beiträge erfolgen laut `templates/README.md` unter CC BY 4.0. Ob die Zustimmung der Beitragenden dokumentiert ist, wurde nicht geprüft |

Zitierweise der S3-Leitlinie Lungenkarzinom: Leitlinienprogramm Onkologie (Deutsche
Krebsgesellschaft, Deutsche Krebshilfe, AWMF): Prävention, Diagnostik, Therapie und Nachsorge des
Lungenkarzinoms, Langversion 5.1, 2026, AWMF-Registernummer: 020-007OL,
https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom/ (Prüfdatum je Fundstelle im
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
- NHS England, Terms and conditions, Abschnitt Copyright (gelesen 2026-12-20):
  https://www.england.nhs.uk/terms-and-conditions/ ; Open Government Licence v3.0:
  https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
- UrhG § 51, § 62, § 63: https://www.gesetze-im-internet.de/urhg/__51.html

## 3 Messinstrumente und Klassifikationen, die nur genannt werden

Der Katalog nennt Instrumente nur mit Namen, Wertebereich und Fundstelle; eigene Fragebogentexte
enthält er nicht. Ausnahme sind LOINC-Namen und LOINC-Antworttexte, die teils den Wortlaut einer
Frage oder einer Stufe wiedergeben, z. B. 75261-8 (PROMIS, Hinweis in Abschnitt LOINC) und die
Antwortcodes LA9622-7 bis LA9626-8 der ECOG-Skala; sie stehen unter der LOINC-Lizenz und den dort
genannten Hinweisen Dritter. Die Rechte an den Instrumenten liegen bei ihren Inhabern, unter anderem: EORTC
(QLQ-C30, QLQ-C15-PAL), NCCN (Distress Thermometer), Pfizer Inc. (PHQ-9), NCS Pearson, Inc.
(BDI-II), MedChi (Barthel Index). Für den Einsatz eines Instruments gelten die Bedingungen des
jeweiligen Inhabers; viele verlangen eine Erlaubnis. Nicht geprüft sind die Bedingungen für
HADS, ESAS-r, IPOS/POS, MIDOS 2, Zarit Burden Interview, CAREPAL und die Häusliche Pflegeskala, seit 2026-12-27
auch GAD-7, FBK, VES-13, HFA-ICOS-Score, Nutritional Risk Screening und FACT/GOG-Ntx (Rechte: FACIT.org).

ECOG Performance Status: Laut ECOG-ACRIN ist die Skala gemeinfrei und ohne Erlaubnis nutzbar.
Für gedruckte Materialien erbittet ECOG-ACRIN den formalen Namen der Skala über der Skala, die
Originalquelle und einen Urhebervermerk darunter. Wer die Grade aus dem Katalog druckt, gibt an:

- Name: ECOG Performance Status Scale
- Quelle: Oken MM, Creech RH, Tormey DC, Horton J, Davis TE, McFadden ET, Carbone PP. Toxicity
  and response criteria of the Eastern Cooperative Oncology Group. Am J Clin Oncol.
  1982;5(6):649-655. PMID: 7165009
- Vermerk: The ECOG Performance Status Scale was developed by the Eastern Cooperative Oncology
  Group (ECOG), now the ECOG-ACRIN Cancer Research Group, and published in 1982.

CTCAE (Common Terminology Criteria for Adverse Events) stammt vom National Cancer Institute
(NCI). Der Katalog nennt nur den Namen und die Grade.

Quellen (gelesen 2026-11-28):

- EORTC Quality of Life, FAQ: https://qol.eortc.org/faq/
- NCCN, Permission to Cite or Use NCCN Content:
  https://www.nccn.org/guidelines/permission-to-cite-or-use-nccn-content
- PHQ Screeners, Terms: https://www.phqscreeners.com/terms
- ECOG-ACRIN, ECOG Performance Status Scale (gelesen 2026-12-21):
  https://ecog-acrin.org/resources/ecog-performance-status/
- NCI, CTCAE: https://dctd.cancer.gov/research/ctep-trials/for-sites/adverse-events
- NCI, Reuse of NCI Information: https://www.cancer.gov/policies/copyright-reuse

## 4 Weitere Übernahmen und Verweise

- [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md): angepasst aus dem Contributor Covenant,
  Version 2.1 (https://www.contributor-covenant.org/version/2/1/code_of_conduct.html). Eine
  Lizenzangabe für den Text der Vorlage wurde auf der Seite zu Version 2.1 nicht gefunden (Stand
  2026-11-28). Das Repository des Herausgebers (https://github.com/EthicalSource/contributor_covenant)
  steht unter der Hippocratic License 3.0 (`LICENSE.md`, gelesen 2026-12-21); ob sie den Text von
  Version 2.1 erfasst, ist offen. Die Datei ist deshalb von der CC-BY-4.0-Zuordnung der
  Markdown-Dateien ausgenommen, bis das geklärt ist.
- INA Fachanwender Journey Onkologie (gematik) und CraNE Joint Action WP6: siehe Abschnitt
  „Verwandte MiHUB-Artefakte“ in [`README.md`](README.md).
- Profile und Spezifikationen (MII-Kerndatensatz, mCODE, gematik, KBV, oBDS und andere): Der
  Katalog nennt nur Adressen, Ressourcennamen, Elementpfade und Feldnummern. Für die Profile
  gelten die Bedingungen ihrer Herausgeber.
