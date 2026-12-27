# Glossar

Strukturierte Auflistung der medizinischen Terminologie, Akronyme, Klassifikations-Codes und projekt-spezifischen Bezeichner, die in den Datenelementen verwendet werden.

**Einheitliches 4-Spalten-Schema:**

- **Akronym** — Kurzform / projekt-internes Code-Token (`—` falls keines)
- **Bedeutung** — Vollform / Auflösung des Akronyms
- **Beschreibung** — Kontext, Wertebereich, ggf. Cut-off, klinische Relevanz
- **Quelle** — Verlinkung zur Primärquelle bzw. Standard

**Verifikations-Hinweis (siehe §18):** Alphanumerische Codes (SNOMED-IDs, LOINC-Nummern, ICD-O-3-Codes) sollten gegen Terminologie-Server validiert werden — die Codings der Datenelemente selbst sind gegen den MII TermServ geprüft (Ausnahmen und Stand in §18); Codes in diesem Glossar dienen der Erläuterung.

> **Drittinhalte:** Codes und Bezeichnungen fremder Terminologien in diesem Glossar stehen nicht unter CC BY 4.0, sondern unter den Bedingungen ihrer Rechteinhaber; alle Hinweise in [`NOTICE.md`](NOTICE.md).
>
> This material contains content from LOINC (http://loinc.org). LOINC is copyright © Regenstrief Institute, Inc. and the Logical Observation Identifiers Names and Codes (LOINC) Committee and is available at no cost under the license at http://loinc.org/license. LOINC® is a registered United States trademark of Regenstrief Institute, Inc.
>
> Enthält ausgewählte, unveränderte Einträge (Identifier und englische Vorzugsbezeichnungen) aus dem SNOMED CT Global Patient Set, © SNOMED International, lizenziert unter Creative Commons Attribution-NoDerivatives 4.0 International (CC BY-ND 4.0, https://creativecommons.org/licenses/by-nd/4.0/). Quelle: https://www.snomed.org/gps. Es gilt der Gewährleistungs- und Haftungsausschluss dieser Lizenz. SNOMED CT is © and ® SNOMED International. SNOMED CT® was originally created by the College of American Pathologists. Diese Einträge stehen nicht unter CC BY 4.0 und dürfen nicht verändert oder übersetzt weitergegeben werden. SNOMED International hat dieses Glossar weder geprüft noch empfohlen.

> **Pflege-Verantwortung:** Der `data-element-analyzer`-Sub-Agent (siehe `AGENTS.md`) prüft bei jedem Lauf, ob neue Begriffe in den YAMLs auftauchen, und schlägt Erweiterungen vor.

---

## 1 Tumor-Entitäten und Stadien

| Akronym | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| **NSCLC** | Non-Small Cell Lung Cancer | Nicht-kleinzelliges Lungenkarzinom; ca. 85 % aller Lungenkarzinome; Histologie u. a. Adeno-, Plattenepithel-, großzelliges Karzinom | S3-LL Lungenkarzinom v5.1 Kap. 6.6, Onkopedia NSCLC |
| **SCLC** | Small Cell Lung Cancer | Kleinzelliges Lungenkarzinom; ca. 12–15 % aller Lungenkarzinome; hochproliferativ, hohe initiale Chemo-/Radiosensitivität | S3-LL Lungenkarzinom v5.1 Kap. 9, Onkopedia SCLC |
| **LD-SCLC** | Limited Disease SCLC | SCLC-Stadium auf Hemithorax begrenzt (T1–4 N0–3 M0) | S3-LL Lungenkarzinom v5.1 Kap. 9.5 |
| **ED-SCLC** | Extensive Disease SCLC | SCLC-Stadium mit Fernmetastasen (M1) | S3-LL Lungenkarzinom v5.1 Kap. 9.6 |
| **VLD** | Very Limited Disease | SCLC T1–2 N0–1 M0 (kuratives Setup, ggf. inkl. Operation) | S3-LL Lungenkarzinom v5.1 Kap. 9.4 |
| **OMD** | Oligometastatic Disease | Begrenzte Anzahl Fernmetastasen, oft lokal-ablativ behandelbar | ESMO/ESTRO/EORTC Konsens 2020 (Lancet Oncol 21:e18–e28) |
| **TNM** | Tumor – Node – Metastasis | UICC-Klassifikation des Tumorstadiums; aktuell 9. Auflage 2024 | IASLC Staging Project; UICC TNM 9th ed. (2024) |
| **LV** | Lymphvaskuläre Invasion | Zusatzangabe zur TNM-Klassifikation (LVX nicht beurteilbar, LV0 keine, LV1 vorhanden); im oBDS ab XML-Schema 3.1.0 als eigenes Feld `LV` in `TNM_Typ` (neben L und V) | oBDS-XML-Schema 3.1.0 (14.10.2026) |
| **R0/R1/R2** | Residualtumor-Klassifikation | R0 = mikroskopisch tumorfrei; R1 = mikroskopisch positiv; R2 = makroskopisch positiv | UICC TNM Supplement |
| **C34.x** | ICD-10-GM Topographie Lungentumor | C34.0 Hauptbronchus, C34.1 Oberlappen, C34.2 Mittellappen, C34.3 Unterlappen, C34.8 Übergreifend, C34.9 n.n.b. | BfArM ICD-10-GM 2026 |

## 2 Performance Status & Funktion

| Akronym | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| **ECOG** | Eastern Cooperative Oncology Group Performance Status | 0 = asymptomatisch · 1 = symptomatisch, ambulant · 2 = bettlägerig <50 % · 3 = bettlägerig >50 % · 4 = bettlägerig 100 % · 5 = Tod | Oken MM et al. Am J Clin Oncol 5:649–655 (1982); LOINC 89262-0 „ECOG Performance Status [Interpretation]“ |
| **KPS** | Karnofsky Performance Status | 0–100 in 10er-Schritten; höher = besser; 100 = normal, 50 = Hilfe nötig, 10 = moribund | Karnofsky DA, Burchenal JH (1949); SNOMED 761869008, LOINC 89243-0 „Karnofsky Performance Status score“ (wie functionalStatus) |
| **AKPS** | Australian-modified Karnofsky Performance Status | Adaption an Palliativkontext (insb. häuslich); 0–100 | Abernethy AP et al. BMC Palliat Care (2005); kein LOINC-/SNOMED-CT-Code auf dem MII TermServ (2026-10) |
| **ADL** | Activities of Daily Living | Aktivitäten des täglichen Lebens (i. d. R. Barthel, ADL-Index) | Katz S et al. JAMA 185:914 (1963) |
| **Barthel-Index** | — | Selbstversorgungs-Skala 0–100 (10er-Schritte); höher = mehr Selbstständigkeit | Mahoney FI, Barthel DW. Md State Med J 14:61 (1965); SNOMED 725594005, LOINC 96761-2 „Total score Barthel Index“ (wie functionalStatus) |

## 3 PROM / Symptomerfassungs-Instrumente

| Akronym | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| **PROM** | Patient-Reported Outcome Measurement | Übergreifender Begriff für Selbsteinschätzungs-Instrumente | ISO 9001 / FDA Guidance (2009) |
| **NRS** | Numerische Rating-Skala | 0–10; verwendet für Schmerz, Atemnot, Distress u. a. | S3-LL Palliativ v3.1 Kap. 9.2 + 10.2 |
| **VAS** | Visuelle Analogskala | i. d. R. 0–100 mm | Wewers ME, Lowe NK. Res Nurs Health 13:227 (1990) |
| **EORTC QLQ-C30** | European Org. for Research and Treatment of Cancer · Quality of Life Questionnaire — Core 30 | 30 Items in 5 Funktions-Skalen + 9 Symptom-Skalen + globale QoL; 0–100 (höher = besser bei QoL/Funktion) | Aaronson NK et al. JNCI 85:365 (1993); SNOMED 273446001 (EORTC-Fragebogen, Instrument; wie qolEortcQlqC30) |
| **EORTC QLQ-LC13** | EORTC Lung Cancer Module | 13 Items, ergänzt QLQ-C30 für Lungenkarzinom | Bergman B et al. Eur J Cancer 30A:635 (1994) |
| **EORTC QLQ-C15-Pal** | Palliativ-Modul (15 Items) | Verkürzte palliative Version von QLQ-C30 | Groenvold M et al. Eur J Cancer 42:55 (2006); S3-LL Palliativ Tab. 9 |
| **MIDOS2** | Minimales Dokumentationssystem 2 | Symptomerfassung in der dt. Palliativversorgung; 7+ Items | Stiel S et al. Schmerz 24:596 (2010); S3-LL Palliativ Tab. 6 |
| **ESAS-r** | Edmonton Symptom Assessment System — Revised | 0–10 für 9 Kernsymptome (Schmerz, Müdigkeit, Atemnot, …) | Watanabe SM et al. J Pain Symptom Manage 41:456 (2011); S3-LL Palliativ Tab. 6 |
| **IPOS** | Integrated Palliative care Outcome Scale | 17 Items (Patient + Personal); mehrdimensional | Murtagh FE et al. Palliat Med 33:1045 (2019); SNOMED CT 718975008 (Patient Version, 1 week recall) |
| **POS** | Palliative care Outcome Scale | Vorgänger von IPOS; 12 Items | Hearn J, Higginson IJ. Qual Health Care 8:219 (1999) |
| **Distress-Thermometer** | NCCN Distress Thermometer + Problemliste | 0–10; Cut-off ≥ 5 = Indikation für Psychoonkologie/Sozialberatung | NCCN Guidelines for Distress Management; Mehnert A et al. (deutsche Validierung); kein LOINC-/SNOMED-CT-Code (MII TermServ, tx.fhir.de; Stand 2026-12-20) — `no-standard-found`, siehe `distressThermometerScore` |
| **PHQ-9** | Patient Health Questionnaire (9 Items) — Depression | 0–27; Cut-off ≥ 5 mild · ≥ 10 mittelschwer · ≥ 15 schwer · ≥ 20 sehr schwer | Kroenke K et al. JGIM 16:606 (2001); LOINC 44261-6 „Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]“ |
| **HADS** | Hospital Anxiety and Depression Scale | 14 Items, Subskalen Angst (HADS-A) und Depression (HADS-D), je 0–21; Cut-off je Subskala 0–7 unauffällig · 8–10 grenzwertig (fraglicher Fall) · ≥ 11 auffällig (eindeutiger Fall) | Zigmond AS, Snaith RP. Acta Psychiatr Scand 67:361 (1983); SNOMED 401319005 (HADS-A; wie anxietyHadsScore) |
| **Zarit ZBI** | Zarit Burden Interview | Langform (ZBI-22): 22 Items × 0–4 → 0–88; in der Literatur gebräuchliche Cut-offs der Langform 0–20 (gering) / 21–40 (mild-moderat) / 41–60 (moderat-schwer) / 61–88 (schwer) — nicht Teil der S3-LL Palliativmedizin; Kurzformen (z. B. ZBI-7, ZBI-1) und die deutsche Fassung G-ZBI haben eigene Wertebereiche | Zarit SH et al. Gerontologist 20:649 (1980); kein LOINC-Code in LOINC 2.83 (MII TermServ 2026-10) — Mapping offen |
| **CAREPAL** | Multidimensionaler CAREPAL-Fragebogen | Belastung Angehöriger pflegebedürftiger Krebspatient:innen, mehrdimensional | S3-LL Palliativ v3.1 Tab. 6 |
| **HPS-DEGAM** | Häusliche Pflegeskala der DEGAM | Hausärztliches Belastungs-Assessment, mehrdimensional | DEGAM Praxisempfehlung Pflege |
| **MRC-Skala** | Medical Research Council Dyspnoea Scale | 0–4 Belastungsdyspnoe (0 = Atemnot nur bei starker Belastung; 4 = Atemnot bei An- und Auskleiden) | Fletcher CM, MRC. BMJ 2:1665 (1959) |
| **RDOS** | Respiratory Distress Observation Scale | 8 Items zur Fremdeinschätzung Atemnot bei kognitiver Einschränkung; 0–16 | Campbell ML. J Palliat Med 11:44 (2008); S3-LL Palliativ v3.1 Kap. 9.2 |

## 4 Therapieansprechen & Onkologische Endpunkte

| Akronym | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| **RECIST 1.1** | Response Evaluation Criteria In Solid Tumors | Standardisierte Kriterien zur radiologischen Beurteilung des Therapieansprechens; bewertet Größenänderung von Zielläsionen | Eisenhauer EA et al. Eur J Cancer 45:228 (2009) |
| **CR** | Complete Response | Verschwinden aller Zielläsionen | RECIST 1.1; SNOMED 260415000 Not detected (Festlegung des Projekts, nicht im mCODE-ValueSet ConditionStatusTrendVS; wie recistResponse) |
| **PR** | Partial Response | ≥ 30 % Abnahme der Summe der längsten Durchmesser der Zielläsionen | RECIST 1.1; SNOMED 268910001 |
| **SD** | Stable Disease | Weder PR noch PD | RECIST 1.1; SNOMED 359746009 |
| **PD** | Progressive Disease | ≥ 20 % Zunahme der Summe der längsten Durchmesser ODER neue Läsion | RECIST 1.1; SNOMED 271299001 (Trendcode nach mCODE, wie recistResponse) |
| **NE** | Not Evaluable | Bewertung nicht möglich (z. B. Bildgebung inadäquat) | RECIST 1.1 |
| **OS** | Overall Survival | Gesamtüberleben ab definiertem Zeitpunkt (z. B. Diagnose, Therapiebeginn) | klinischer Studienstandard |
| **PFS** | Progression-Free Survival | Zeit ab Therapiebeginn bis Progression oder Tod | klinischer Studienstandard |
| **DFS** | Disease-Free Survival | Zeit ab kurativer Behandlung bis Rezidiv oder Tod | klinischer Studienstandard |
| **QoL** | Quality of Life | Lebensqualität; meist über validierte PROMs erhoben | WHO QoL definition |

## 5 Toxizität & unerwünschte Ereignisse

| Akronym | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| **AE** | Adverse Event | Unerwünschtes Ereignis, übergreifender Begriff in klinischen Studien | ICH-E2A Guidelines |
| **CTCAE** | Common Terminology Criteria for Adverse Events | Standardisierte Klassifikation und Graduierung; v5.0 (2017) und v6.0 (veröffentlicht am 22.07.2025, Errata Januar 2026; im Katalog verwendet); Grade 1 (mild) bis 5 (Tod) | NCI-CTCAE [ctep.cancer.gov](https://ctep.cancer.gov/protocoldevelopment/electronic_applications/ctc.htm) |
| **irAE** | immune-related Adverse Event | Spezifische Toxizitäten unter Checkpoint-Inhibitoren (Pneumonitis, Kolitis, Hepatitis, Endokrinopathien, Hautreaktionen) | Brahmer JR et al. JCO 36:1714 (2018); Codierung siehe Element immuneRelatedAdverseEvent |
| **MedDRA** | Medical Dictionary for Regulatory Activities | Hierarchische AE-Terminologie (SOC → HLGT → HLT → PT → LLT) | ICH-MedDRA, OID `urn:oid:2.16.840.1.113883.6.163` |
| **NCI** | National Cancer Institute (USA) | Herausgeber CTCAE | nih.gov/cancer.gov |

## 6 Versorgungsstrukturen & Versorgungsstufen (Palliativ)

| Akronym | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| **PBP** | Palliativmedizinische Basisversorgung durch Primärbehandelnde | Niedrige Komplexität (Symptome wenig ausgeprägt, stabile Situation) | S3-LL Palliativ v3.1 Kap. 5.4 |
| **APV** | Allgemeine Palliativversorgung | Mittlere Komplexität (Symptome, Plan-Anpassungen, kurzfristige Interventionen) | S3-LL Palliativ v3.1 Kap. 5.4 |
| **SPV** | Spezialisierte Palliativversorgung | Hohe Komplexität (Schwer behandelbare Symptome, dauerhaft spezialisierte Expertise) | S3-LL Palliativ v3.1 Kap. 5.4 |
| **SAPV** | Spezialisierte Ambulante Palliativversorgung | Gesetzlicher Anspruch; SAPV-Teams (Mediziner + Pflegende + ggf. Sozial-/Seelsorge) | §37b SGB V; SAPV-Richtlinie G-BA |
| **AAPV** | Allgemeine Ambulante Palliativversorgung | Hausärztliche Palliativbetreuung außerhalb SAPV | KBV-Vereinbarung BAnz 2010 |
| **ACP** | Advance Care Planning | Vorausschauende Versorgungsplanung mit Patient:in (+ ggf. Angehörigen): Therapieziele, Patientenverfügung, Vorsorgevollmacht | S3-LL Palliativ v3.1 Kap. 6.5; SNOMED 713603004 |
| **OL** | Leitlinienprogramm Onkologie | DKG / DKH / AWMF gemeinsam | leitlinienprogramm-onkologie.de |

## 7 Therapie-Modalitäten

| Akronym | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| **OP** | Operation (Resektion) | Kurative oder palliative chirurgische Entfernung | S3-LL Lungenkarzinom v5.1 Kap. 8 |
| **VATS** | Video-Assisted Thoracic Surgery | Videoassistierte Thorakoskopie; minimal-invasiv | S3-LL Lungenkarzinom v5.1 Empf. 8.15 |
| **RATS** | Robotic-Assisted Thoracic Surgery | Roboter-assistierte minimal-invasive Thoraxchirurgie | S3-LL Lungenkarzinom v5.1 Empf. 8.15 |
| **RTx / RT** | Radiotherapie / Strahlentherapie | Externe oder interne Strahlentherapie | S3-LL Lungenkarzinom v5.1 Kap. 8.5 |
| **CTx** | Chemotherapie | Systemische Zytostatika-Therapie | S3-LL Lungenkarzinom v5.1 Kap. 8.6 |
| **CRT** | Chemoradiotherapie | Kombinierte Chemo- und Strahlentherapie (sequenziell oder konkurrent) | Aupérin A et al. JCO 28:2181 (2010) |
| **SBRT / SABR** | Stereotactic Body Radiation Therapy / Ablative Radiotherapy | Hochpräzise hypofraktionierte Strahlentherapie | Chang JY et al. Lancet Oncol 16:630 (2015) |
| **PCI** | Prophylactic Cranial Irradiation | Prophylaktische Schädelbestrahlung (insb. SCLC) | S3-LL Lungenkarzinom v5.1 Kap. 9 |
| **TKI** | Tyrosine Kinase Inhibitor | Zielgerichtete orale Therapie (z. B. Osimertinib, Alectinib) | Onkopedia NSCLC Kap. 6 |
| **ICI** | Immune Checkpoint Inhibitor | Anti-PD-1, anti-PD-L1, anti-CTLA-4 (z. B. Pembrolizumab, Atezolizumab, Durvalumab) | Onkopedia NSCLC Kap. 6 |
| **NRT** | Nikotinersatztherapie | Pflaster, Kaugummi, Lutschtablette, Spray, Inhaler | S3-LL Rauchen und Tabakabhängigkeit v3.1 (AWMF 076-006, Langversion 03/2021); ATC N07BA01 |
| **DiGA** | Digitale Gesundheitsanwendung | BfArM-zugelassene Software-Medizinprodukte; verordnungsfähig nach §33a SGB V | BfArM DiGA-Verzeichnis [diga.bfarm.de](https://diga.bfarm.de/) |
| **ABC-Schema** | — | Tabakentwöhnungs-Algorithmus: **A**sk – **B**rief advice – **C**essation support | S3-LL Lungenkarzinom v5.1 Empf. 4.3 |
| **Motivational Interviewing** | Motivierende Gesprächsführung | Gesprächsmethode (Empathie zeigen, Diskrepanzen offenlegen, Zuversicht stärken, Widerstand aufnehmen); sollte Rauchenden mit geringer Änderungsbereitschaft angeboten werden | S3-LL Rauchen und Tabakabhängigkeit v3.1 Empf. 4.1.3.3 (B, S. 52) |

## 8 Genetische Marker & Molekularpathologie

| Akronym | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| **EGFR** | Epidermal Growth Factor Receptor | Aktivierende Mutationen v. a. Exon 19-Deletion (Del19) und Exon 21 L858R; Therapie: Osimertinib (1.-Linie), Afatinib | Onkopedia NSCLC Kap. 6.2; LOINC 21665-5 „EGFR gene mutations found [Identifier] in Blood or Tissue by Targeted gene mutation analysis Nominal“ (wie molecularResistanceFinding) |
| **ALK** | Anaplastic Lymphoma Kinase | EML4-ALK-Translokation; Therapie: Alectinib (1.-Linie), Brigatinib, Lorlatinib | Hendriks LE et al. Ann Oncol 34:339 (2023) |
| **ROS1** | ROS Proto-Oncogene 1 | Translokation; Therapie: Crizotinib, Entrectinib, Repotrectinib | Drilon A et al. Lancet Oncol 21:261 (2020) |
| **KRAS** | Kirsten Rat Sarcoma viral oncogene | Häufigste Mutation in Adeno-NSCLC; G12C-Mutation: Sotorasib, Adagrasib | Hong DS et al. NEJM 383:1207 (2020) |
| **BRAF** | B-Raf Proto-Oncogene | V600E-Mutation; Therapie: Dabrafenib + Trametinib | Planchard D et al. Lancet Oncol 17:984 (2016) |
| **RET** | RET Proto-Oncogene | Fusion (KIF5B-RET u. a.); Therapie: Selpercatinib, Pralsetinib | Drilon A et al. JCO 41:385 (2022) |
| **NTRK** | Neurotrophic Tyrosine Receptor Kinase | Fusion (NTRK1/2/3); Therapie: Larotrectinib, Entrectinib | Doebele RC et al. Lancet Oncol 21:271 (2020) |
| **MET** | MET Proto-Oncogene | Exon-14-Skipping-Mutation oder Amplifikation; Therapie: Capmatinib, Tepotinib | Wolf J et al. NEJM 383:944 (2020) |
| **HER2** | Human Epidermal growth factor Receptor 2 | Mutation oder Überexpression; Therapie: Trastuzumab-Deruxtecan | Li BT et al. NEJM 386:241 (2022) |
| **PD-L1** | Programmed Death-Ligand 1 | Tumor Proportion Score (TPS): % der Tumorzellen mit Membranfärbung; Eligibility für ICI | Reck M et al. NEJM 375:1823 (2016) |
| **T790M** | EGFR-Resistenzmutation Exon 20 | Häufigste Resistenz gegen 1./2.-Generations-EGFR-TKI; Indikation für Osimertinib | Mok TS et al. NEJM 376:629 (2017) |
| **C797S** | EGFR-Resistenzmutation Exon 20 | Resistenz gegen Osimertinib (3. Generation) | Thress KS et al. Nat Med 21:560 (2015) |
| **G12C** | KRAS-Mutation Codon 12 (Glycin → Cystein) | Therapie: Sotorasib (AMG 510), Adagrasib | Hong DS et al. NEJM 383:1207 (2020) |
| **ctDNA** | circulating tumor DNA | Liquid Biopsy aus Plasma; Resistenz-Monitoring, Mutations-Tracking | Onkopedia NSCLC Kap. 8.2; LOINC 107453-3 „Circulating tumor DNA [Interpretation] Narrative“ (wie molecularRetestingCtdna) |
| **HGVS** | Human Genome Variation Society Nomenclature | Standardisierte Variant-Notation (z. B. `c.2369C>T (p.Thr790Met)`) | varnomen.hgvs.org |
| **ICD-O-3** | International Classification of Diseases for Oncology, 3rd Edition | M-Codes (Histologie, 8000–9999) und T-Codes (Topographie); BfArM publiziert deutsche Edition | WHO/IARC ICD-O-3.2 (2019); BfArM; OID `urn:oid:2.16.840.1.113883.6.43.1` |
| **ICD-O-4** | International Classification of Diseases for Oncology, 4th Edition | Nachfolger der ICD-O-3; im oBDS ab XML-Schema 3.1.0 als `Morphologie_ICD_O_4` (Version 40 = ICD-O-4 2026; b6 = neue Codes der WHO-Klassifikationen, 6. Auflage) und als Topographie-Version 40 vorgesehen; Meldungen erst nach einer bundesweit abgestimmten deutschen Übersetzung (Termin offen) | oBDS-XML-Schema 3.1.0; Plattform § 65c |

## 9 Bildgebung & Funktionsdiagnostik

| Akronym | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| **CT** | Computertomographie | Schnittbildverfahren mit ionisierender Strahlung | LOINC 24627-2 „CT Chest“ (CT Thorax, wie ctThoraxScan); OPS 3-202 |
| **MRT / MRI** | Magnetresonanztomographie | Schnittbildverfahren ohne ionisierende Strahlung | LOINC 24590-2 „MR Brain“; OPS 3-820 |
| **PET-CT** | Positronen-Emissions-Tomographie + CT | Hybrid-Bildgebung mit ¹⁸F-FDG; Stoffwechselaktivität + Anatomie | Onkopedia NSCLC Kap. 5 |
| **LDCT** | Low-Dose-CT | Strahlenarmes CT; Lungenkarzinom-Screening (NLST, NELSON) | de Koning HJ et al. NEJM 382:503 (2020) |
| **NDCT** | Niedrigdosis-Computertomographie | Begriff der KFE-RL und der LuKrFrühErkV für das LDCT-Lungenkrebs-Screening | G-BA KFE-RL Abschnitt D III; LuKrFrühErkV |
| **DICOM** | Digital Imaging and Communications in Medicine | Standard für Bilddaten und Bildbefunde | dicomstandard.org |
| **DICOM SR** | DICOM Structured Report | Strukturierter Bildbefund-Container | DICOM PS3.3 Annex A.35 |
| **FEV1** | Forciertes exspiratorisches Volumen in 1 Sekunde | Spirometrie-Hauptparameter; relevant für Operabilität, COPD-Diagnose, Pneumonitis-Verlauf | LOINC 20150-9 „FEV1“; SNOMED 59328004 |
| **FVC** | Forced Vital Capacity | Forcierte Vitalkapazität (Maximalvolumen forcierte Ausatmung); SNOMED 50834005 | ATS/ERS Standardisierung 2019 |
| **DLCO / TLCO** | Diffusing Capacity for Carbon Monoxide / Transfer Factor | Lungengasaustausch; relevant bei Strahlentherapie-Folgen, Pneumonitis | LOINC 98130-8 „Diffusion capacity.carbon monoxide/Predicted“; SNOMED 36421003 (wie dlcoPercentPredicted) |

## 10 Klinische Dokumente, Pläne & Survivorship

| Akronym | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| **SCP** | Survivorship Care Plan | Behandlungszusammenfassung und Nachsorgeplan für die Weiterbetreuung (u. a. Diagnose inkl. Stadium, Therapien, Spät- und Langzeitfolgen, Kontrollintervalle, Vorgehen bei Rezidivverdacht, Kontaktdaten); deutsches Pendant beim Übergang in die hausärztliche Versorgung: onkologischer Abschlussbericht | OCP Lung (AU) Step 5.1/5.2; Klein A-A et al., Die Onkologie 32(1):91–99 (2026); AG LONKO UAG Daten Kap. 4 (Nachsorgepass) |
| **MDT** | Multidisciplinary Team | Tumorboard; interdisziplinäre Therapieentscheidung | OCP Lung 2nd ed. Principle 3 |
| **OCP** | Optimal Care Pathway | Strukturierter Versorgungspfad (AU); Cancer Council Victoria | cancer.org.au/OCP |
| **AG LONKO** | Arbeitsgruppe „Langzeitüberleben nach Krebs“ | Expert:innen-Arbeitsgruppe im Nationalen Krebsplan (2018–2021); Empfehlungspapiere der UAG „Daten“ (17.06.2021) und UAG „Versorgungsmodelle“ (18.06.2021) | bundesgesundheitsministerium.de, Nationaler Krebsplan |
| **SaxoForN** | Sächsisch-Hessisches Forschungspraxennetz Allgemeinmedizin | Hausarzt-Forschungs-Konsortium; BMBF-gefördert | Mergenthal K et al. Bundesgesundheitsbl 66:1042 (2023) |

## 11 Frequenz- und Zeitmuster (projekt-eigenes Vokabular)

> **Seit Schema 2.0 (2026-12-21):** `care_process.frequency` trennt das **Muster** (`patterns`, Werte siehe die Zeilen
> `per-…`, `once…`, `ad-hoc`, `ongoing` unten und `scheduled`) vom **Zeitplan** (`schedules`). `scheduled` = fester
> Zeitplan; je Zeitplan stehen Quelle, ggf. Entität (`applies_to`) und entweder Intervalle (`every` von `from` bis `to`)
> oder feste Zeitpunkte (`at`). Dauern werden nach **ISO 8601** angegeben: `P3M` = 3 Monate, `P6W` = 6 Wochen,
> `P2Y` = 2 Jahre, `P0M` = Anker (z. B. Therapieabschluss). `Q3M-Y1-Y2` entspricht also `{every: P3M, from: P0M, to: P2Y}`.
> Die `Q…`-Codes der Tabelle sind die **Lesart aus Schema 1.x** (Feld `frequency_pattern`); sie stehen noch in
> Prüfberichten, Entwürfen und der Excel-Vorlage und werden beim Import in die Struktur übersetzt.

Diese Codes sind als `local-no-standard-binding` markiert (kein etabliertes ValueSet); siehe `value_set.standard_binding_status` im Schema (`schemas/data-element.schema.json`) und `docs/methodology.md` (Versionshistorie, „Standardlücken explizit“).

> **Lese-Hilfe `Q…`:** Das vorangestellte `Q` ist die medizinisch-lateinische Abkürzung **`q` / *quaque* = „alle" / „jede(r/s)"** (analog zur Verordnungs-Notation `q4h` = alle 4 Stunden). Es bedeutet **nicht** „Quartal". Die nachfolgende Einheit ergibt sich aus dem Suffix: `W` = Wochen, `M` = Monate. `Q3M` ist somit nur dann „quartalsweise", wenn `n=3` zufällig genau einem Quartal entspricht — die Notation selbst ist einheiten-neutral.

**Pattern:**

- `Q<n>W` = alle `n` Wochen
- `Q<a>-<b>W` = alle `a` bis `b` Wochen
- `Q<n>M` = alle `n` Monate
- `Q<a>-<b>M` = alle `a` bis `b` Monate
- `Y<n>` = Jahr `n` nach Therapieabschluss
- `PostY<n>` = ab Jahr `n`

| Akronym | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| `Q3M-Y1-Y2` | alle 3 Monate, Jahr 1–2 | dreimonatlich (≈ quartalsweise) in den ersten beiden Jahren nach Therapieabschluss | S3-LL Lungenkarzinom v5.1 Empf. 16.7 (EK) |
| `Q6M-Y3-Y5` | halbjährlich, Jahr 3–5 | alle 6 Monate, in Jahr 3 bis 5 | S3-LL Lungenkarzinom v5.1 Empf. 16.7 |
| `Q12M-PostY5` | jährlich ab Jahr 6 | jährliches Screening (LDCT-Anschluss) | S3-LL Lungenkarzinom v5.1 Empf. 16.7 |
| `Q6-9W` | alle 6–9 Wochen | unter palliativer Systemtherapie | S3-LL Lungenkarzinom v5.1 Empf. 16.9 (EK) |
| `Q6-8W` | alle 6–8 Wochen | nach Erstlinientherapie / als Alternative zur Erhaltungstherapie; bei kurativem Rezidivpotenzial (`Q6-8W-curative-recurrence`) | Onkopedia NSCLC (April 2025) Kap. 8.1, 8.2, 6.1.6.2.2.1.2.1 |
| `Q3-6W` | alle 3–6 Wochen | Wiedervorstellung unter laufender Erhaltungstherapie | S3-LL Lungenkarzinom v5.1 Empf. 16.9 (EK) |
| `Q3M-Y1;Q6M-Y2;Q12M-Y3-Y5` | alle 3 Mo Jahr 1, alle 6 Mo Jahr 2, jährlich Jahr 3–5 | SCLC-Nachsorgeraster (Monate 3/6/9/12/18/24/36/48/60) | Onkopedia SCLC (August 2026) Tab. 9 |
| `M3;M6;M12;M18;M24;M36;M48;M60` | feste Monatszeitpunkte | NSCLC-Nachsorgeraster nach kurativer Therapie | Onkopedia NSCLC (April 2025) Tab. 12 |
| `Q6-9M-Y1-Y3` | alle 6–9 Monate, Jahr 1–3 | Schädel-MRT bei Hochrisiko (Kann-Empfehlung) | Onkopedia NSCLC (April 2025) Kap. 8.1 |
| `Q3-6M` | alle 3–6 Monate | ZNS-Bildgebung bei ALK+ auch asymptomatisch | Onkopedia NSCLC (April 2025) Kap. 6.1.6.2.1.1 |
| `per-line` / `once-per-line` | je Therapielinie | Systemtherapie-Regime, Verlaufsplan, Basisevaluation | projekt-spezifisch |
| `per-encounter` | bei jedem Patientenkontakt | übergreifend | projekt-spezifisch |
| `per-imaging-event` | nach jeder Bildgebung | Bildbefund-Erfassung | projekt-spezifisch |
| `per-procedure` | nach jeder Prozedur | Funktionsdiagnostik, Lungenfunktion | projekt-spezifisch |
| `per-cycle` | pro Therapiezyklus | Systemtherapie | projekt-spezifisch |
| `per-event` | pro Ereignis | Toxizität (AE/CTCAE), irAE-Verdachtsfall; Zusatz „Abfrage bei jedem Kontakt (per-encounter)“ möglich | projekt-spezifisch |
| `once` / `once-per-treatment-completion` / `once-per-transition` | einmalig; Zusatz „(Aktualisierung bei Änderung des Nachsorgeplans)“ möglich | Pläne, Übergaben, Festlegung des Nachsorgeintervalls (`followUpInterval`) | projekt-spezifisch |
| `once-then-ongoing` | einmalig erfassen, danach fortlaufend aktualisieren | einmaliges Angebot mit fortlaufender Aktualisierung (`earlyPalliativeReferral`) | projekt-spezifisch |
| `per-update` | bei jeder Aktualisierung der Quelle (z. B. neuer Medikationsplan) | Dokumente, Pläne | projekt-spezifisch |
| `per-encounter-if-indicated` | bei Kontakten, sofern klinisch angezeigt | bedarfsabhängige Erhebung | projekt-spezifisch |
| `weekly` | wöchentlich | Web-PROM (Denis 2017); Belastung der Angehörigen | Onkopedia NSCLC Kap. 8.2; S3-LL Palliativ v3.1 Kap. 7.4.1 (Beispiel) |
| `Q1M` | monatlich | PHQ-9 (`phq9DepressionScore`) | projekt-spezifisch |
| `Q1M in SPV` | monatlich in spezialisierter Palliativversorgung | Lebensqualität in der SPV (`qualityOfLifeScore`) | projekt-spezifisch (keine Leitlinienempfehlung, siehe offener Punkt im Element) |
| `ad-hoc` | bei Bedarf | situativ | projekt-spezifisch |
| `Re-Evaluation ≤ 72 h` | Re-Evaluation der Feststellung der Sterbephase spätestens nach 72 h im multiprofessionellen Team | Sterbephase (`dyingPhaseDiagnosed`) | S3-LL Palliativ v3.1 Kap. 21.2 (Hintergrund zu Empf. 21.2) |
| `täglich in Sterbephase` | i. d. R. tägliche Überprüfung des Betreuungsplans | Krankheitsphase „sterbend“ (`illnessPhase`) | S3-LL Palliativ v3.1 Tab. 6, Zeile d |
| `ongoing` | fortlaufend | ACP über Erkrankungsverlauf | S3-LL Palliativ v3.1 Kap. 6.5 |
| `scheduled` | fester Zeitplan | Muster für Elemente mit Nachsorge- oder Verlaufsraster; Zeitplan in `frequency.schedules` (ISO-8601-Dauern) | Schema 2.0 |

## 12 Krankheitsphasen (Palliativ)

Australian Palliative Care Phases — übernommen in S3-LL Palliativmedizin Kap. 5.3 / Tab. 6.

| Akronym | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| `stable` | stabil | Symptome durch Versorgungsplan kontrolliert; keine neuen Probleme | S3-LL Palliativ v3.1 Tab. 6 |
| `unstable` | instabil | Akute Verschlechterung; Plan-Anpassung erforderlich | S3-LL Palliativ v3.1 Tab. 6 |
| `deteriorating` | verschlechternd | Erwartbare graduelle Verschlechterung | S3-LL Palliativ v3.1 Tab. 6 |
| `dying` | sterbend (terminal) | Tod innerhalb der nächsten Tage wahrscheinlich | S3-LL Palliativ v3.1 Tab. 6 |

## 13 Standards & Implementation Guides

| Akronym | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| **oBDS** | Onkologischer Basisdatensatz | DE Krebsregister-Pflichtmeldung (Plattform §65c SGB V); Feldliste BAnz 12.07.2021; XML-Schema 3.1.0 vom 14.10.2026 (Annahme durch die Landeskrebsregister ab 01.04.2027) ergänzt ICD-O-4, TNM-9-Werte (LV) und CTCAE 6.0, bis dahin 3.0.5 | basisdatensatz.de; §65c SGB V |
| **GEKID / ADT** | GEKID = Gesellschaft der epidemiologischen Krebsregister; ADT = Arbeitsgemeinschaft Deutscher Tumorzentren | Vorgänger und Träger des oBDS | gekid.de |
| **MII** | Medizininformatik-Initiative | BMBF-gefördertes Konsortium der Universitätskliniken | medizininformatik-initiative.de |
| **MII KDS** | MII Kerndatensatz | Module Person, Diagnose, Prozedur, Labor, Medikation, Bildgebung, Onkologie u. a. | medizininformatik-initiative.de |
| **FDPG** | Forschungsdatenportal Gesundheit | Antrags-Plattform für MII-Daten | forschen-fuer-gesundheit.de |
| **DSF** | Dezentrale Systemföderation | MII Datenintegrations-Pattern (HiGHmed/MIRACUM/SMITH/DIFUTURE) | dsf.dev |
| **gematik ePA** | gematik elektronische Patientenakte (für alle) | DE gesetzliche ePA-Plattform; verpflichtend seit 01/2025 | fachportal.gematik.de |
| **eRezept** | gematik elektronisches Rezept | DE gesetzliche elektronische Verordnung | gematik.de |
| **ISiK** | Informationstechnische Systeme im Krankenhaus | gematik FHIR-IGs für KIS/AIS-Primärsysteme; Mapping-Prüfung gegen Paket `de.gematik.isik` 6.0.0 | gematik.de/isik |
| **KBV MIO** | KBV Medizinisches Informationsobjekt | DE ePA-Module (Patientenkurzakte, Impfpass, Mutterpass, ZahnBonusheft u. a.) | mio.kbv.de |
| **KDL** | Klinische Dokumentenklassen-Liste (DVMD) | DE-Standard-Klassifikation für klinische Dokumente; verbindlich seit 01.01.2024; System-URI `http://dvmd.de/fhir/CodeSystem/kdl` (die OID wechselt je Jahrgang, KDL 2026: `urn:oid:1.2.276.0.76.5.562`); auf tx.fhir.de als KDL 2026.0.0, auf dem MII TermServ als Jahrgang 2025 verfügbar (Stand 2026-12-20; am 2026-11-25 dort nicht abrufbar) | DVMD; gemspec.gematik.de/ig/fhir/terminology |
| **mCODE** | minimal Common Oncology Data Elements | HL7 FHIR Onkologie IG; aktuell STU4 (~40 Profile in 6 Bereichen) | hl7.org/fhir/us/mcode/ |
| **SNOMED CT Germany Edition** | Nationale Edition von SNOMED CT für Deutschland (Modul 11000274103) | auf dem MII TermServ als Version 20261115; enthält für einen Teil der Konzepte deutsche Bezeichnungen (nicht im Katalog verwendet; das Global Patient Set deckt deutsche Bezeichnungen nicht ab). Der Katalog referenziert die International Edition 20260701; alle Codes sind auch in der Germany Edition aktiv (Prüfung 2026-11-25) | BfArM (National Release Center); MII TermServ |
| **GPS** | SNOMED CT Global Patient Set | Identifier, Fully Specified Names und englische Vorzugsbezeichnungen aller Konzepte der SNOMED CT International Edition (seit 2026-03-11), frei unter CC BY-ND 4.0, ohne Beziehungen, Hierarchien und Übersetzungen; Grundlage für die SNOMED-CT-Einträge des Katalogs (NOTICE.md) | snomed.org/gps |
| **CC BY-ND 4.0** | Creative Commons Namensnennung – Keine Bearbeitungen 4.0 International | Lizenz, die Weitergabe mit Namensnennung erlaubt, die Weitergabe veränderter Fassungen aber nicht; Lizenz des GPS | creativecommons.org/licenses/by-nd/4.0 |
| **RadLex** | Radiology Lexicon (RSNA) | Radiologie-Terminologie der Radiological Society of North America; Lizenz Version 2.1 (2025-01-06) verlangt Hinweis und Lizenztext; seit 2026-12-25 in Elementen der Phase `screening` und in `catalog/`, außerdem in `docs/screening/` | radlex.org |
| **NCIt** | NCI Thesaurus | Referenzterminologie des National Cancer Institute (Enterprise Vocabulary Services), CC BY 4.0; seit 2026-12-25 in Elementen der Phase `screening` und in `catalog/`, außerdem in `docs/screening/` | evs.nci.nih.gov |
| **OMOP CDM** | Observational Medical Outcomes Partnership Common Data Model | OHDSI; international Versorgungsforschung; mit Onkologie-Extension | ohdsi.github.io/CommonDataModel/ |
| **CDISC SDTM** | Clinical Data Interchange Standards Consortium · Study Data Tabulation Model | Klinische Studien; Regulatorik (FDA, EMA) | cdisc.org/standards/foundational/sdtm |
| **HL7 V2** | HL7 Messaging V2 | Legacy ADT, Labor, DALE-UV | hl7.org/v2 |
| **HL7 CDA** | HL7 Clinical Document Architecture | Strukturierte Dokumente (z. B. eArztbrief) | hl7.org/cda |
| **IHE XDS** | IHE · Cross-Enterprise Document Sharing | Dokumenten-Affinity-Domains | ihe.net/uploadedFiles/Documents/ITI/IHE_ITI_TF_Vol1.pdf |
| **openEHR** | openEHR | EHR-Architektur-Framework, Archetypen-basiert | openehr.org |
| **DiGA** | Digitale Gesundheitsanwendung (BfArM) | DE-Verzeichnis seit 2020 | diga.bfarm.de |

## 14 ISO / HL7 / FHIR-Begriffe

| Akronym | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| **ISO 13606** | EHR Communication | Reference Model + Archetype Model + Archetype Interchange + Security + Interface Specification | ISO/IEC 13606-1…5 (2019) |
| **ISO 13940** | ContSys (Continuity of Care) | System of Concepts for Continuity of Care | ISO 13940:2015 |
| **ISO 13972** | Clinical Information Models | Characteristics, Structures and Requirements (CIM) | ISO 13972:2022 |
| **ISO 21090** | Healthcare Datatypes | Basis für FHIR-Datentypen | ISO 21090:2011 |
| **ISO 23903** | Interoperability and Integration Reference Architecture | Plattformneutralität; Generic Component Model | ISO 23903:2021 |
| **CIM** | Clinical Information Model | ISO-13972-Begriff (löste DCM ab) | ISO 13972 |
| **DCM** | Detailed Clinical Model | Vorgänger-Begriff zu CIM | ISO/TS 13972 (2010, abgelöst) |
| **RIM** | Reference Information Model | HL7 V3 / CDA Basis-Modell | hl7.org/implement/standards |
| **HSRA** | Health Services Reference Architecture | HL7 Cross Paradigm Specification, Edition 1 | hl7.org HSRA STU 09/2023 |
| **FHIR** | Fast Healthcare Interoperability Resources | HL7-Standard für moderne Interoperabilität | hl7.org/fhir |
| **FSH** | FHIR Shorthand | Authoring-Sprache für FHIR-Profile / -Logical-Models | hl7.org/fhir/uv/shorthand/ |
| **Logical Model** | — | FHIR `StructureDefinition.kind = logical`: Strukturdefinition jenseits konkreter Resources | hl7.org/fhir/logical.html |
| **EHDS-Pattern** | European Health Data Space — Modellierungs-Konvention | Logical Model mit `Parent: Base`, alle Felder als reguläre Sub-Elemente, ohne Extensions | xt-ehr.eu/fhir/models/; EU 2025/327 |
| **BackboneElement** | — | FHIR-Datentyp für nested Container ohne eigene Resource-Identität | hl7.org/fhir/backboneelement.html |
| **Profile** | — | FHIR-Constraint auf einer existierenden Resource | hl7.org/fhir/profiling.html |
| **Extension** | — | FHIR-Erweiterungs-Mechanismus über `extension[].valueX` | hl7.org/fhir/extensibility.html |
| **ValueSet / CodeSystem** | — | FHIR-Terminologie-Bindings | hl7.org/fhir/valueset.html |
| **EpisodeOfCare** / **QuestionnaireResponse** | FHIR-Ressourcen | Zusammenhängender Betreuungszeitraum (z. B. Teilnahme an der Früherkennung) bzw. ausgefüllter Fragebogen | HL7 FHIR R4 |

## 15 Empfehlungsgrade (Leitlinien)

| Akronym | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| **A** | Soll-Empfehlung | Starke Empfehlung (positive/negative Handlungsanweisung) | AWMF-Regelwerk Leitlinien |
| **B** | Sollte-Empfehlung | Empfehlung | AWMF-Regelwerk |
| **0** | Kann-Empfehlung | Offene Empfehlung | AWMF-Regelwerk |
| **EK** | Konsensbasierte Expertenempfehlung | Kein Evidenzlevel zugeordnet | AWMF-Regelwerk |
| **Statement** | — | Feststellung ohne Handlungs-Empfehlung | AWMF-Regelwerk |

## 16 Evidenzlevel (S3-LL-Konvention nach Oxford CEBM)

| Level | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| **1a** | Systematic Review of RCTs | Systematische Übersichtsarbeit randomisierter Studien | Oxford CEBM Levels of Evidence |
| **1b** | Individual RCT | Einzelne randomisierte Studie | Oxford CEBM |
| **2a** | Systematic Review of Cohort Studies | Systematische Übersicht von Kohortenstudien | Oxford CEBM |
| **2b** | Individual Cohort / Low-quality RCT | Einzelne Kohortenstudie / RCT geringer Qualität | Oxford CEBM |
| **3** | Case-Control Studies | Fall-Kontroll-Studien | Oxford CEBM |
| **4** | Case Series / poor cohort / case-control | Fallserien / qualitativ schwache Studien | Oxford CEBM |
| **5** | Expert Opinion | Expertenmeinung | Oxford CEBM |

**Weitere Skalen im Katalog:** Neuere S3-Leitlinien (Lungenkarzinom 5.x, Supportive Therapie 2.x) graduieren nach Oxford CEBM 2011 mit Ziffern **1–5** ohne a/b. Einzelne Quellen nutzen andere Skalen: SIGN (**1++/1+/1−** … **4**), GRADE (**⊕⊕⊕⊕** hoch … **⊕◯◯◯** sehr niedrig) und die AGIHO/ESCMID-Skala (**I, II** mit Zusätzen wie u, r, h, t; **III**). `n/a` bedeutet: Die Quelle graduiert nicht (z. B. Onkopedia, OCP, Erhebungen) oder es handelt sich um eine Konsensempfehlung (EK) ohne Evidenzlevel. Im Katalog steht immer die Angabe der Quelle.

**Skalen-IDs (seit Schema 2.0):** `evidence_level` ist ein Objekt aus `value` (Angabe der Quelle) und `scale`; die Skala
je Quelle steht in [`registry/sources.yaml`](registry/sources.yaml) (`evidence_scale`).

| Akronym | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| `oxford-2011` | Oxford CEBM Levels of Evidence 2011 | Ziffern 1–5 ohne a/b (S3-LL Lungenkarzinom 5.x, Supportive Therapie 2.x, einzelne Empfehlungen der S3-LL Palliativmedizin 3.1) | OCEBM Levels of Evidence Working Group 2011 |
| `oxford-2009` | Oxford CEBM Levels of Evidence 2009 | 1a … 5 mit a/b/c (S3-LL Tabakentwöhnung, Psychoonkologie) | Oxford CEBM 2009 |
| `sign` | SIGN-Evidenzgrade | 1++, 1+, 1−, 2++, 2+, 2−, 3, 4 (S3-LL Palliativmedizin, soweit dort nicht Oxford 2011 angegeben ist) | Scottish Intercollegiate Guidelines Network |
| `grade` | GRADE-Qualität der Evidenz | hoch, moderat, niedrig, sehr niedrig (⊕-Symbole) | GRADE Working Group |
| `agiho-escmid` | AGIHO/ESCMID-Skala | I, II mit Zusätzen (u, r, h, t), III (Onkopedia Impfungen) | AGIHO der DGHO; ESCMID |
| `none` | keine Skala | Die Quelle vergibt kein Evidenzlevel (z. B. Onkopedia, OCP, Erhebungen); dann fehlt `evidence_level` | Schema 2.0 |

Seit Schema 2.0 entfällt `n/a`: Vergibt die Quelle keinen Empfehlungsgrad oder kein Evidenzlevel, fehlt das Feld.

## 17 ePA / DSF / DiGA / Versorgungs-Akronyme (DE)

| Akronym | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| **GKV / PKV** | Gesetzliche / Private Krankenversicherung | Zwei Säulen des deutschen Krankenversicherungs-Systems | SGB V / VVG |
| **DRG** | Diagnosis Related Groups | Pauschalierungs-System der Krankenhausvergütung; G-DRG = Deutsche Variante. In Quellenangaben auch: Deutsche Röntgengesellschaft | InEK; KHEntgG |
| **OPS** | Operationen- und Prozedurenschlüssel | DE-Pendant zu CPT/HCPCS; jährliche BfArM-Update | BfArM OPS 2026 |
| **EBM** | Einheitlicher Bewertungsmaßstab | Vertragsärztliche Abrechnung GKV | KBV.de/EBM |
| **DIZ** | Datenintegrationszentrum | MII-Standortinfrastruktur an Universitätskliniken | medizininformatik-initiative.de |
| **BMG** | Bundesministerium für Gesundheit | Oberste Bundesbehörde | bundesgesundheitsministerium.de |
| **BfArM** | Bundesinstitut für Arzneimittel und Medizinprodukte | Zulassung Arzneimittel/Medizinprodukte; Klassifikations-Herausgeber (ICD, OPS, DiGA) | bfarm.de |
| **GKV-SV** | GKV-Spitzenverband | Spitzenorganisation der gesetzlichen Krankenkassen | gkv-spitzenverband.de |
| **DKG** | Deutsche Krebsgesellschaft | Wissenschaftliche Fachgesellschaft Onkologie | krebsgesellschaft.de |
| **DKG-EB** | Erhebungsbogen der DKG für Lungenkrebszentren und Mesotheliomeinheiten | Anforderungskatalog für die Zertifizierung; hier Version K1 vom 11.12.2026 (Auditjahr 2027). Das Datenblatt (Anlage EB Version K1.1, Datei vom 15.12.2026) enthält die Kennzahlen | onkozert.de/system/lunge |
| **DKH** | Deutsche Krebshilfe (Stiftung) | Förderorganisation; Co-Träger Leitlinienprogramm | krebshilfe.de |
| **AWMF** | Arbeitsgemeinschaft der Wissenschaftlichen Medizinischen Fachgesellschaften | Dachverband; Leitlinien-Register | awmf.org |
| **DGHO** | Deutsche Gesellschaft für Hämatologie und Medizinische Onkologie | Wiss. Fachgesellschaft; Träger Onkopedia | dgho.de; onkopedia.com |
| **G-BA** | Gemeinsamer Bundesausschuss | Beschlussgremium der gemeinsamen Selbstverwaltung; konkretisiert den GKV-Leistungsanspruch in Richtlinien (z. B. KFE-RL, SI-RL, SAPV-RL) | g-ba.de |
| **KFE-RL** | Krebsfrüherkennungs-Richtlinie des G-BA | regelt die GKV-Krebsfrüherkennung; Abschnitt D III (§§ 37–46, in Kraft seit 05.09.2025) die Lungenkrebsfrüherkennung mittels NDCT für 50- bis 75-Jährige mit starkem Zigarettenkonsum (GKV-Leistung seit April 2026); § 38 Abs. 3: Personen in Behandlung oder Nachbehandlung wegen Lungenkrebs werden kurativ versorgt | g-ba.de/richtlinien/17/ |
| **LuKrFrühErkV** | Lungenkrebs-Früherkennungs-Verordnung (2024) | strahlenschutzrechtliche Zulässigkeit der NDCT-Früherkennung bei rauchenden Personen (Alter, Zigarettenkonsum, medizinisches Eignungsprofil, Qualitätsanforderungen); Grundlage der KFE-RL | BGBl. 2024 I Nr. 162 |
| **STIKO** | Ständige Impfkommission am Robert Koch-Institut | gibt jährlich Impfempfehlungen heraus (2026: Epid Bull 4/2026; COVID-19 geändert durch Epid Bull 28/2026), inkl. Indikationsimpfungen bei Immundefizienz und malignen Erkrankungen | rki.de/stiko |
| **SI-RL** | Schutzimpfungs-Richtlinie des G-BA | setzt die STIKO-Empfehlungen in den GKV-Leistungsanspruch um; zuletzt geändert 03.09.2026, in Kraft 29.10.2026 | g-ba.de/richtlinien/60/ |

## 18 Verifikations-Status

| Kategorie | Verifikation | Anmerkung |
| --- | --- | --- |
| ISO-Normen-Nummern (13606/13940/13972/21090/23903) | ✓ verifiziert | Stand: aktuelle Editions im DIN-/ISO-Katalog |
| System-Kennungen (KDL: URI `http://dvmd.de/fhir/CodeSystem/kdl`, OID je Jahrgang, 2026: `1.2.276.0.76.5.562`; ICD-O-3 `2.16.840.1.113883.6.43.1`; MedDRA `2.16.840.1.113883.6.163`) | ✓ verifiziert 2026-11-28 | Pakete `dvmd.kdl.r4#2026.0.0` und `hl7.terminology.r4#7.5.0`; maßgebliche Tabelle: `scripts/_codesystems.py` |
| Score-Bereiche (PHQ-9, HADS, Zarit, NRS, EORTC, ECOG, Karnofsky) | ✓ stichprobenartig verifiziert | Zarit per Web-Lookup bestätigt; übrige aus Primärpublikation |
| RECIST 1.1 (CR/PR/SD/PD/NE) | ✓ verifiziert | Eisenhauer 2009 |
| CTCAE-Grade 1–5 | ✓ verifiziert | NCI-Standard |
| LL-Empfehlungs-Verweise (S3-LL Lung v5.1 Juli 2026, Onkopedia NSCLC April 2025 / SCLC August 2026, S3-LL Palliativ v3.1, OCP, AG LONKO, Klein 2026, S3-LL Tabak 3.1; seit 2026-11-25 auch S3-LL Supportive Therapie 2.1, G-BA KFE-RL, STIKO 2026) | ✓ verifiziert (2026-10-13; Zweitprüfung aller Elemente 2026-10-14; Aktualität aller Quellen erneut geprüft 2026-11-25 und 2026-12-25) | Leitlinien-Abgleiche in `docs/reviews/2026-10-13-leitlinien-abgleich/`; Erratum zu den Empfehlungsgraden in `audit-log.md` §13.1 |
| SNOMED-CT-IDs | ✓ verifiziert (2026-10-13; erneut 2026-10-14/15 und 2026-11-25) | alle Codings per `$lookup` gegen den MII TermServ (SNOMED CT 20260701; 2026-11-25 zusätzlich alle aktiv in der Germany Edition 20261115; 2026-12-20 Querprüfung an tx.fhir.de, einschließlich der neuen Codes) — `docs/reviews/2026-10-13-terminologie-verifikation.md`; Anzeigetexte = Server-Displays; 2026-12-25 alle 278 Codes der 175 Elemente aktiv in der International Edition 20260701 (tx.fhir.org), neue Elemente zusätzlich an MII TermServ und tx.fhir.de, `docs/audit-log.md` §35; 2026-12-26/27 alle 650 Codes der 320 Elemente am MII TermServ (International Edition 20261201) und an tx.fhir.de bestätigt, §41.5 |
| LOINC-, ICD-10-GM-, OPS-, ATC-, ICD-O-3-Codes | ✓ verifiziert (2026-10-13; erneut 2026-11-25) | MII TermServ (LOINC 2.83, ICD-10-GM/OPS/ATC 2026, ICD-O-3; ICD-10-GM 2026 gilt laut BfArM voraussichtlich bis Ende 2028); Instrumente ohne Code (Distress-Thermometer, Zarit, AKPS, Atemnot-NRS): siehe `standard_binding_status` im Element; 2026-12-25 neue Elemente an MII TermServ und tx.fhir.de, `docs/audit-log.md` §35.5; 2026-12-26/27 alle Codings der 320 Elemente am MII TermServ bestätigt, ICD-O-3 nur dort, §41.5 |
| KDL-Codes | ✓ verifiziert (2026-10-13/15; erneut 2026-12-20) | 2026-12-20 alle 58 Codings an beiden Servern: tx.fhir.de (KDL 2026.0.0) und MII TermServ (KDL 2025; am 2026-11-25 dort nicht abrufbar), `docs/audit-log.md` §19.5; 2026-12-25 alle 73 Codings am MII TermServ und an tx.fhir.de, §35.5; 2026-12-26/27 alle 87 Codings an beiden Servern, §41.5 |
| ICF-Codes | ✓ vorhanden (2026-12-20) | alle 4 Codings am MII TermServ (BfArM-ICF 2005, System `http://hl7.org/fhir/sid/icf`, ohne Anzeigetext) und an tx.fhir.org (ICF 2017a, nur englische Bezeichnungen); nicht auf tx.fhir.de; deutsche Bezeichnungen gemäß ICF-Browser |
| RadLex-, NCIt- und DICOM-Codes | ✓ verifiziert (2026-12-25) | alle 11 Codings und 42 weitere Codes aus Hinweisen und Mappings am MII TermServ; DICOM alle und RadLex bis auf RID50710 auch an tx.fhir.org, NCIt dort nicht auffindbar; `docs/audit-log.md` §35.5; 2026-12-26/27 alle 28 Codings am MII TermServ, auf tx.fhir.de nicht prüfbar, §41.5 |
| MedDRA-Codes | ⚠ nicht verifizierbar | Codesystem auf keinem der drei Server (Stand 2026-12-20); gegen das MII-ValueSet `mii-vs-onko-nebenwirkung-art` (CTCAE v4.03) geprüft |
| Genetische Marker / Drug-Indications | ✓ aus Onkopedia/NEJM-Primärquellen | Stand der aktuellen Onkologie-Leitfäden |
| Frequenz-Code-Pattern | ✓ projekt-eigene Konvention | dokumentiert in §11 |
| Standard-Mapping-Ziele (`standard_mappings`) | ✓ verifiziert (2026-10-14/15) | alle FHIR-Canonicals als StructureDefinition-`url` in den publizierten Paketen (MII KDS, ISiK, KBV, gematik, mCODE, Genomics Reporting); oBDS gegen Feldliste und XSD 3.0.5, 2026-11-25 mit XSD 3.1.0 abgeglichen — `docs/reviews/2026-10-14-zweitpruefung.md`, `docs/audit-log.md` §16 |

**Bei Aktualisierungen:** Der `data-element-validator`-Sub-Agent prüft pro Lauf, ob die hier aufgeführten LL-/Standard-Versionen noch aktuell sind, und schlägt Updates vor.

## 19 Datennutzung / Datenfluss — `care_process.data_flows[]` (projekt-eigenes Vokabular)

Erfasst je Datenelement **WO** (System), **WER** (Rolle) und **WIE** (Nutzung) — mehrere
Einträge je Element möglich (ISO 13940 ContSys / HL7 HSRA Care Coordination).

**`system` — Systemklasse (WO):**

| Code | Bedeutung |
| --- | --- |
| `pvs` | Praxisverwaltungssystem (ambulant) |
| `kis` | Krankenhausinformationssystem (KIS/AIS) |
| `tumordokumentation` | Tumordokumentationssystem (z. B. Onkostar, GTDS, CREDOS) |
| `krebsregister` | Klinisches/Epidemiologisches Krebsregister (oBDS §65c) |
| `lis-patho` | Labor-/Pathologie-Informationssystem (LIS/LIMS) |
| `ris-pacs` | Radiologie-Informationssystem / Bildarchiv (RIS/PACS) |
| `epa` | elektronische Patientenakte (ePA / gematik TI) |
| `patientenportal` | Patientenportal / PRO-App / CRPM |
| `forschung-dwh-diz` | Forschungs-Data-Warehouse / Datenintegrationszentrum / FDPG |
| `vernetzungsplattform` | sektorenübergreifende Vernetzungs-/Kooperationsplattform |
| `other` | sonstiges System (`system_label` als Klartext setzen) |

**`usage_type` — Nutzungsart (WIE):** `capture` (erfassen/eingeben) · `read` (lesen) ·
`update` (aktualisieren) · `validate` (prüfen/freigeben) · `transmit` (übermitteln/austauschen) ·
`store` (speichern/archivieren) · `derive` (ableiten/berechnen) · `secondary-use`
(Sekundärnutzung/Forschung) · `display-to-patient` (Anzeige im Patientenportal) ·
`patient-entered` (durch Patient:in selbst erfasst) · `other`.

**`sector` — Versorgungssektor:** `ambulant` · `stationaer` · `sektorenuebergreifend` · `haeuslich`.

> Beispiel `smokingStatus`: Hausärzt:in erfasst im `pvs` (capture, ambulant); Onkolog:in liest im
> `kis` (read, stationär); Forscher:in nutzt im `forschung-dwh-diz` (secondary-use).

## 20 Klinische Kategorie — `category` (projekt-eigenes Vokabular)

Optionale Sortier-/Review-Hilfe je Datenelement (Taxonomie der Nachsorge-WG, Excel-Erhebung 2026-07); ergänzt — ersetzt nicht — `iso13972_metadata.type`. In der Excel-Vorlage als Spalte »Kategorie«, im Issue-Formular als Dropdown, im Katalog als Spalte `category`.

| Code | Anzeigetext | Bedeutung |
| --- | --- | --- |
| `befund` | Befund | Ergebnis/Befund einer Untersuchung oder Anamnese |
| `bildgebung` | Bildgebung | bildgebende Untersuchung (Durchführung/Datum) |
| `assessment` | Assessment | Score, Skala, Screening-Instrument |
| `messwert` | Messwert | Mess-/Laborwert mit Einheit |
| `kontakt-visite` | Kontakt/Visite | Termin, Visite, Kontakt(datum), Kontaktform |
| `versorgungsplanung` | Versorgungsplanung | Plan, Intervall, Entscheidung, Empfehlung |
| `mitbetreuung` | Mitbetreuung | Anbindung an weitere Versorger:innen/Dienste |
| `prozedur` | Prozedur | Untersuchung/Maßnahme (nicht bildgebend) |
| `diagnose` | Diagnose | Diagnose, Zustand, Komplikation, wenn als Diagnose notiert (offen: Komplikationen und Nebenwirkungen stehen derzeit teils unter `befund` — `postTherapyComplication`, `adverseEventCtcae`, `immuneRelatedAdverseEvent` —, teils unter `diagnose` — `treatmentSideEffectOrComplication`; Abgrenzung mit der Nachsorge-WG zu klären) |
| `sozialanamnese` | Sozialanamnese | soziale Situation, Rauchstatus u. ä. |
| `dokument` | Dokument | Bericht, Brief, Plan als Dokument |
| `laborbefund` | Laborbefund | Laboruntersuchung/-befund |
| `prom` | PROM (Selbsteinschätzung) | patientenberichtetes Outcome |
| `medikation` | Medikation | Medikation, Medikationsplan, Impfung |
| `versorgungskontext` | Versorgungskontext | Versorgungsstufe, Phase, Status |
| `stammdaten` | Stammdaten | Identität, Geburtsjahr, Geschlecht, Kontakt |
| `administrativ` | Administrativ | administrative Angabe (Überweisung, AU, Kontakte) |

## 21 Lesehilfe Katalogfelder — Publikationsstatus, Bindung, Kardinalität

**`publication_status`** (Reifegrad je Element; ISO 13606-2; Statuswechsel nur im klinischen Review, nie durch KI):

| Wert | Bedeutung |
| --- | --- |
| `AuthorDraft` | Entwurf der Autor:innen, noch nicht klinisch reviewt (derzeit alle Elemente) |
| `CommitteeDraft` | in Konsultation durch klinische Reviewer:innen bzw. das Konsortium |
| `Submitted` | zur Freigabe eingereicht |
| `ApprovedForTesting` | für Pilotierung freigegeben; ab hier Version 1.0 (howto §C) |
| `ApprovedForProductionUse` | für den produktiven Einsatz freigegeben |
| `Superseded` | durch eine neuere Element-Version ersetzt (`related_elements: supersededBy`) |
| `Withdrawn` / `Rejected` | zurückgezogen bzw. abgelehnt |

**`ai_usage`** (Spalte der CSV-Sichten; dieselbe Angabe steht in der ersten Zeile jeder Elementdatei): KI-Nutzung bei der Erstellung, derzeit bei allen Elementen „KI-gestützt erstellt“. Umfang, Modelle und Prüfung: `AI_USAGE.md`.

**`binding_strength`** (wie streng die Codes gelten; FHIR-Semantik): `required` = nur diese Codes · `extensible` = diese Codes, andere nur, wenn keiner passt · `preferred` = empfohlen · `example` = nur Beispiele.

**`concept_binding_strength`** (seit Schema 2.0): Bindungsstärke für den Code, der das Element selbst bezeichnet oder einordnet (z. B. `Observation.code`, `Encounter.type`, `DocumentReference.type`); `binding_strength` gilt dann nur noch für den **Wertebereich** (Codings der Rolle `value` oder `value_set.uri`).

**`role`** eines Codings (seit Schema 2.0): `concept` = bezeichnet das Element (z. B. LOINC-Code einer Skala) · `value` = möglicher Wert · `encounter-type` = Art des Kontakts · `document-class` = Dokumentklasse (KDL, LOINC-Dokumentcodes) · `reason` = Anlass (z. B. ICD-10-GM Z08 als Behandlungsanlass).

**`standard_binding_status`**: `mapped` = Standardcodes vorhanden · `no-standard-found` = kein passender Standard, projekt-lokale Codes · `pending-mapping` = Standard vorhanden, Zuordnung offen · `n/a` = Element braucht keinen Code (z. B. Datum, Ja/Nein).

**`cardinality`**: `1..1` genau einmal · `0..1` höchstens einmal · `0..*` beliebig oft (auch keinmal) · `1..*` mindestens einmal. Angaben zu Therapielinien und Behandlungen mit `0..*` gelten je Patient:in über alle Linien und Behandlungen: je Linie oder Behandlung ein Eintrag.

**`cardinality_context`**: worauf sich die Anzahl bezieht: `per-patient` (gilt ohne Angabe) · `per-episode` je Episode, z. B. je Teilnahme an der Früherkennung · `per-encounter` je Kontakt · `per-event` je Ereignis, z. B. je Untersuchung.

**UNSICHER** in Hinweisen oder offenen Punkten: Die Angabe konnte nicht gegen eine Primärquelle bestätigt werden und ist im Review zu prüfen.

## 22 Lungenkrebs-Früherkennung (Phase `screening`)

Begriffe der Phase `screening` und des Lungenrundherds, der auch im konventionellen Einstieg (Phase `initialentry`) vorkommt (Quellen-Dossier unter [`docs/screening/`](docs/screening/)). Wortlaut der Normen: LuKrFrühErkV vom 15.05.2024 (BGBl. 2024 I Nr. 162, in Kraft 01.07.2024); KFE-RL Abschnitt D.III (§§ 37–46, Fassung 18.12.2025, in Kraft 12.03.2026).

| Akronym / Begriff | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| **LuKrFrühErkV** | Lungenkrebs-Früherkennungs-Verordnung | Verordnung des Bundesumweltministeriums (Ermächtigung § 84 Abs. 2 StrlSchG) über die Zulässigkeit der Niedrigdosis-CT zur Lungenkrebsfrüherkennung | BGBl. 2024 I Nr. 162 |
| **KFE-RL** | Krebsfrüherkennungs-Richtlinie des G-BA | Abschnitt D.III regelt die Lungenkrebs-Früherkennung als GKV-Leistung; Versicherteninformation als Anlage I | G-BA, Fassung 18.12.2025 |
| **NDCT** / LDCT | Niedrigdosis-Computertomographie des Thorax | Volumen-CT-Dosisindex (CTDIvol) ≤ 1,3 mGy, höher nur im Einzelfall wegen der Körperstatur; die Übersichtsaufnahme wird nicht angerechnet | LuKrFrühErkV § 1 Abs. 1 |
| **PJ** | Packungsjahr | Je Jahr des Zigarettenkonsums die im Jahresdurchschnitt pro Tag gerauchten Zigaretten ÷ 20; die Jahreswerte werden addiert. Konsum vor einer vollständigen Unterbrechung zählt nur, wenn die Unterbrechung weniger als zehn Jahre beträgt. Diese Regel gilt für die Früherkennung; im konventionellen Einstieg genügt die einfache Schätzung (Packungen pro Tag mal Raucherjahre) | LuKrFrühErkV § 1 Abs. 2; S3-LL Lungenkarzinom 5.1 Kap. 6.2 |
| Zulässigkeitsvoraussetzungen | — | 50. Lebensjahr vollendet, 76. noch nicht; letzte befundungsgeeignete Thorax-CT ≥ 12 Monate zurück; Bericht über Zigarettenkonsum ≥ 25 Jahre (Unterbrechungsregel) und ≥ 15 PJ sowie medizinisches Eignungsprofil; mündliche und schriftliche Information (Nutzen, falsch-positive/-negative Ergebnisse, Abklärung, Überdiagnose, Strahlenrisiko) | LuKrFrühErkV § 2 Abs. 1 |
| Bericht nach § 2 Abs. 1 Nr. 3 | Bericht der berichterstellenden Ärzt:in (Rolle `reporting-physician`) | Formfrei; bestätigt Zigarettenkonsum, Eignungsprofil und erfolgte Information; wird der versicherten Person zur Verfügung gestellt | LuKrFrühErkV § 2 Abs. 1 Nr. 3; KFE-RL §§ 39, 40 |
| Medizinisches Eignungsprofil | — | Eignung für eine kurativ intendierte Lungenkrebs-Behandlung; konsentierte Ausschlusskriterien fehlen | LuKrFrühErkV § 2 Abs. 1 Nr. 3 Buchst. b; S3-LL Lungenkarzinom 5.1 Empf. 5.5 (EK) |
| Rechtfertigende Indikation | — | Stellt die fachkundige Ärzt:in der Radiologie unter Berücksichtigung des Berichts | § 83 Abs. 3 StrlSchG; LuKrFrühErkV § 3 Nr. 2 |
| Erst- / Zweitbefunder | Rollen `first-reader`, `second-reader` | Erstbefundung ohne, dann mit CAD; bei kontroll- oder abklärungsbedürftigem Befund unabhängige Zweitbefundung und gemeinsame abschließende Beurteilung | LuKrFrühErkV § 5 |
| **CAD** | Software zur computerassistierten Detektion | Unterstützt die Befundung durch Auswertung der digitalen Bilddaten | LuKrFrühErkV § 1 Abs. 3 |
| Kontrollbedürftiger Befund | — | Befund, aufgrund dessen vor Ablauf von zwölf Monaten eine erneute Untersuchung zur Früherkennung indiziert ist, ohne konkreten Krankheitsverdacht; gemeinsame Empfehlung zum Zeitpunkt der nächsten Untersuchung | LuKrFrühErkV § 1 Abs. 4, § 5 Abs. 3 |
| Abklärungsbedürftiger Befund | — | Befund mit so hoher Wahrscheinlichkeit für ein Lungenkarzinom, dass ein konkreter Krankheitsverdacht besteht und eine zeitnahe klinische Abklärung angezeigt ist | LuKrFrühErkV § 1 Abs. 5 |
| **Lung-RADS** | Lung CT Screening Reporting and Data System (ACR) | Befundklassifikation des American College of Radiology; für Deutschland empfiehlt die S3-Leitlinie die Fassung V-Lung-RADS (siehe dort) | ACR Lung-RADS v2022 |
| **VDT** | Volumenverdopplungszeit | Wachstumsmaß eines Rundherds aus volumetrischen Messungen; geht in die Kategorisierung ein (S3 Tab. 17, Kategorie 4A: VDT < 600 Tage) | S3-LL Lungenkarzinom 5.1 Tab. 17; ESTI (Prokop et al., Eur Radiol 2026) |
| **CTDIvol** | Volumen-CT-Dosisindex | Dosisgröße in mGy; Grenzwert der NDCT 1,3 mGy | LuKrFrühErkV § 1 Abs. 1 |
| **V-Lung-RADS** | Lung-RADS 2022 mit integrierter Volumenverdopplungszeit | In Deutschland empfohlene, angepasste Fassung der Befundklassifikation: Rundherde werden nach Volumen und Volumenverdopplungszeit eingestuft | S3-LL Lungenkarzinom 5.1 Empf. 5.9 (EK), Tab. 17 |
| Lungenrundherd | pulmonaler Rundherd | Umschriebener Herd in der Lunge bis 3 cm Durchmesser. Für zufällig entdeckte Herde verlangt die S3-Leitlinie zusätzlich: ganz von Lungengewebe umgeben, ohne Atelektase, Pleuraerguss oder andere Zeichen eines fortgeschrittenen Tumors. In der Früherkennung zählen auch Herde an der Pleura und in den Atemwegen (siehe Rundherd-Typen) | S3-LL Lungenkarzinom 5.1 Kap. 6.4, Tab. 17 |
| Brock-Modell | PanCan-Modell der Brock University | Rechenmodell für die Wahrscheinlichkeit, dass ein Rundherd bösartig ist, Ergebnis in Prozent; in einer Früherkennungs-Population entwickelt, berücksichtigt auch mehrere Rundherde. Andere Modelle: Mayo-Clinic, Herder | S3-LL Lungenkarzinom 5.1 Kap. 6.4, Empf. 6.30 (0) |
| Berichterstellende Ärzt:in | Rolle `reporting-physician` | Prüft Rauchanamnese und Eignung, informiert und stellt den Bericht für die Radiologie aus | LuKrFrühErkV § 6 Abs. 3; KFE-RL §§ 39, 40 |
| Strahlenschutzverantwortliche:r | Rolle `radiation-protection-responsible` | Verantwortlich für den Strahlenschutz der Einrichtung, die die CT durchführt; hat u. a. für die Zweitbefundung und die Aufzeichnungen zu sorgen | LuKrFrühErkV § 5 Abs. 2; StrlSchG § 85 |
| Konventioneller Einstieg | Phase `initialentry` | Verdacht auf Lungenkrebs über Symptome, Notfall oder Zufallsbefund, also außerhalb der Früherkennung, bis zur Überweisung | S3-LL Lungenkarzinom 5.1 Kap. 6; BPMN-Modell Initialer Einstieg |
| Zufallsbefund | — | Hier zwei Bedeutungen: (1) auf Lungenkrebs verdächtiger Befund, zum Beispiel ein Rundherd, bei einer Bildgebung aus anderem Grund (Einstieg, `pathwayEntryRoute`); (2) Nebenbefund der Früherkennungs-CT außerhalb des Lungenkrebsverdachts (`incidentalFinding`) | S3-LL Lungenkarzinom 5.1 Kap. 6.3.1, 6.4; O’Dowd et al. 2023 |
| NELSON-Kriterien | — | ≥ 15 Zigaretten/Tag über ≥ 25 Jahre oder ≥ 10 Zigaretten/Tag über ≥ 30 Jahre (Statement zur Risikopopulation; die Verordnung verlangt ≥ 25 Jahre und ≥ 15 PJ) | S3-LL Lungenkarzinom 5.1 Statement 5.2 |
| Anrechenbare Rauchdauer | `creditableSmokingDurationYears` | Jahre mit Zigarettenkonsum nach der Zählregel der Verordnung: Jahre vor und während einer vollständigen Unterbrechung zählen nur mit, wenn die Unterbrechung weniger als zehn Jahre dauerte. Anspruch ab 25 Jahren | LuKrFrühErkV § 2 Abs. 1 S. 1 Nr. 3 Buchst. a |
| Konsumabschnitt | `cigaretteConsumptionPeriod` | Zeitraum mit annähernd gleicher Zahl gerauchter Zigaretten; Rohdaten für Rauchdauer und Packungsjahre | projekt-spezifisch |
| Gemeinsame Beurteilung | — | Abschließende Beurteilung durch Erst- und Zweitbefunder:in, wenn der Erstbefund kontroll- oder abklärungsbedürftig ist. Weichen die Befunde ab, kann eine Konsensuskonferenz folgen (GOP 01881); sie ist nicht die Fallkonferenz nach auffälligem Befund (`screeningCaseConference`) | LuKrFrühErkV § 5 Abs. 3; EBM |
| Spezialisierte Einrichtung | — | Zugelassenes Krankenhaus, das nach der Mindestmengenregelung Lungenkarzinome thoraxchirurgisch behandeln darf. Hier muss die Zweitbefunder:in tätig sein; als Ziel der Abklärung ist die Einrichtung empfohlen. Die S3-Leitlinie nennt eigene Kriterien (Tab. 15) | KFE-RL § 43 Abs. 3 und 4; Tragende Gründe zu § 42 Abs. 3; S3-LL Lungenkarzinom 5.1 Empf. 5.11 (EK), Tab. 15 |
| Überdiagnose / Übertherapie | — | Entdeckung eines Karzinoms, das ohne Früherkennung nie Beschwerden gemacht hätte, und dessen unnötige Behandlung; Teil der Information vor der Teilnahme | LuKrFrühErkV § 2 Abs. 1 S. 1 Nr. 4; Versicherteninformation (KFE-RL Anlage I) |
| Tragende Gründe | — | Begründung des G-BA zu einem Beschluss; hilft bei der Auslegung der Richtlinie, ist selbst nicht verbindlich | G-BA |
| **BMV-Ä** | Bundesmantelvertrag-Ärzte | Vertrag zwischen KBV und GKV-Spitzenverband; regelt u. a. die Überweisung zur Radiologie (§ 13 Abs. 4) und zur Zweitbefundung (§ 24 Abs. 4 Nr. 4) | Fassung 01.11.2026 |
| **GOP** | Gebührenordnungsposition | Abrechnungsziffer im EBM; für die Lungenkrebs-Früherkennung 01871, 01872, 01875, 01876 und 01878 bis 01881 | EBM |
| **StrlSchG** / **StrlSchV** | Strahlenschutzgesetz / Strahlenschutzverordnung | Rechtsrahmen für Strahlenanwendungen am Menschen: rechtfertigende Indikation (§ 83 StrlSchG, § 119 StrlSchV), Zulassung der Früherkennung durch Verordnung (§ 84 StrlSchG), Aufzeichnung (§ 85 StrlSchG), Befragung zu früheren Anwendungen (§ 119 StrlSchV), Information über das Strahlenrisiko (§ 124 StrlSchV) | StrlSchG; StrlSchV |
| Rundherd-Typen | — | Nach Dichte solide, teilsolide und nicht solide (Milchglas-Rundherd, GGN); die beiden letzten heißen zusammen „subsolide“. Dazu Sonderformen: der Pleura anliegend (juxtapleural), in den Atemwegen (endobronchial), atypische Lungenzyste | S3-LL Lungenkarzinom 5.1 Tab. 17, Kap. 6.4; ACR Lung-RADS v2022 |
| Positionspapier (DRG/DGP/DGT) mit Supplement | — | Fachempfehlung der Deutschen Röntgengesellschaft, der Gesellschaft für Pneumologie und der Gesellschaft für Thoraxchirurgie zu einem nationalen Früherkennungsprogramm; keine Rechtsnorm | RöFo 2024;196(2):134–153 |
| Krankheitsfall | Abrechnungsbegriff | Das aktuelle Quartal und die drei folgenden; keine Erkrankung | BMV-Ä § 21 Abs. 1 |
| QS-Vereinbarung | Vereinbarung zur Strahlendiagnostik und -therapie | §§ 13e bis 13g regeln für die Niedrigdosis-CT in der Früherkennung Organisation, Dokumentation und die Mindestzahlen zum Erhalt der fachlichen Befähigung | Anlage 3 BMV-Ä, Fassung ab 01.04.2026 |
| Agatston-Score | — | Messwert für die Verkalkung der Herzkranzgefäße aus der CT; im Katalog nur ergänzend zur visuellen Einschätzung (`coronaryArteryCalcification`) | O’Dowd et al. 2023 |
| **PPV1** / **PPV2** | positiver Vorhersagewert, zwei Bezugsgrößen | Anteil gesicherter Lungenkrebsfälle an allen positiven Früherkennungsbefunden (PPV1) bzw. an allen invasiv abgeklärten Befunden (PPV2) | S3-LL Lungenkarzinom 5.1 Kap. 5.1.5.3 |
| **RDSR** | Radiation Dose Structured Report | Dosisbericht des CT-Geräts im DICOM-Format; Primärquelle für den CTDIvol | DICOM PS3.16 |
| Broad Consent | breite Einwilligung der Medizininformatik-Initiative | Einwilligung in die Nutzung von Behandlungsdaten für die Forschung; nur dort anwendbar, wo der Standort sie einsetzt | MII, Modul Consent |

### Konventioneller Einstieg (Phase `initialentry`)

| Akronym / Begriff | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| Raumforderung | Herd über 3 cm | Im Katalog die Kategorie oberhalb der Rundherd-Grenze von 3 cm (`initialChestImagingFinding`) | Grenze: S3-LL Lungenkarzinom 5.1 Kap. 6.4 |
| Arbeitsanamnese | `occupationalHistory` | Berufliche Tätigkeiten in zeitlicher Folge mit Zeitraum, Art der Tätigkeit und Arbeitsstoffen | S3-LL Lungenkarzinom 5.1 Empf. 6.1 (EK), Tab. 9 |
| Berufskrankheit, **BK**-Nummer | — | Nummer der Erkrankung in Anlage 1 der Berufskrankheiten-Verordnung (**BKV**), z. B. 4104 Asbest, 4116 Passivrauch am Arbeitsplatz | BKV Anlage 1; S3-LL Lungenkarzinom 5.1 Tab. 10 |
| **LDH** | Laktatdehydrogenase | Enzym im Blut, Teil von `baselineLaboratoryPanel`; nicht in der Basisliste der S3-Leitlinie (Kap. 6.2) | Onkopedia NSCLC (April 2025) Kap. 5.2.1, Tab. 2; S3-LL Lungenkarzinom 5.1 Empf. 8.34 (EK), Statement 9.2 |
| Obere Einflussstauung | — | Behinderter Blutrückfluss aus Kopf und Armen, z. B. durch einen Tumor im Mittelfellraum (Mediastinum); Zeichen bei der körperlichen Untersuchung | S3-LL Lungenkarzinom 5.1 Kap. 6.1, 6.2 |
| Horner-Syndrom | — | Hängendes Oberlid, enge Pupille und eingesunkener Augapfel auf einer Seite, z. B. durch einen Tumor in der Lungenspitze | S3-LL Lungenkarzinom 5.1 Kap. 6.1.3, 6.2 |
| **KldB** / **ENCR** | Klassifikation der Berufe / European Network of Cancer Registries | Nur in offenen Punkten genannt: mögliche Codierung der Berufe bzw. der Entdeckungswege, beide nicht geprüft | — |

## 23 Rollen und offene Punkte (Schema 2.0)

**Rollen:** `care_process.responsible_roles[]` und `data_flows[].actor_roles[]` enthalten ids aus
[`registry/roles.yaml`](registry/roles.yaml) (dort mit deutscher Bezeichnung), z. B. `oncologist` Onkolog:in,
`gp` Hausärzt:in, `mfa` Medizinische Fachangestellte, `palliative-team` Palliativteam, `apv-physician` Ärzt:in der
allgemeinen Palliativversorgung, `tumor-board` Tumorkonferenz, `tumor-documentalist` Tumordokumentar:in, `patient`
Patient:in; für die Früherkennung `first-reader`, `second-reader`, `reporting-physician` und
`radiation-protection-responsible` (§22). Die primär verantwortliche Rolle steht zuerst; Erläuterungen in `role_notes`.

**Offene Punkte** (`issues[]`): je Punkt `id` (I1, I2 …), `type`, `status`, `text`, optional `ref` und `resolution`.

| Akronym | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| `clinical` / `terminology` / `mapping` / `modelling` | Art des Punkts | klinischer Inhalt · Codes · Standard-Mappings · Modellierung des Elements | Schema 2.0 |
| `scope` / `source` / `privacy` / `other` | Art des Punkts | Abgrenzung und Geltungsbereich · Quellenlage · Datenschutz und Zugriff · Sonstiges | Schema 2.0 |
| `open` / `decided` / `wontfix` | Status | offen · entschieden (mit `resolution`) · bewusst nicht umgesetzt (mit `resolution`) | Schema 2.0 |

Die Art wurde bei der Migration maschinell vorbelegt und ist im Review zu prüfen.

## 24 Diagnostik und Therapie (Phasen `diagnostics` und `treatment`)

Begriffe der Phasen Diagnostik und Therapie. Angaben in eigenen Worten nach der genannten Quelle; klinisch nicht geprüft.

### Diagnostik (Phase `diagnostics`)

| Akronym / Begriff | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| cTNM / pTNM | klinische / pathologische TNM-Klassifikation | cTNM beruht auf Befunden vor der Behandlung, pTNM auf Operation und Untersuchung des entfernten Gewebes. Vorangestellt bedeutet y: nach neoadjuvanter Therapie, r: Rezidiv. Elemente: `clinicalTnmClassification`, `pathologicalTnmClassification` | S3-LL Lungenkarzinom 5.1, Kap. 6.5.1, S. 148–150 |
| T1mi | minimal invasives Adenokarzinom | T-Kategorie für einen einzelnen Tumor bis 3 cm, der überwiegend entlang der Lungenbläschen wächst (lepidisch) und dessen invasiver Anteil höchstens 5 mm misst. Wert in `clinicalTnmClassification` und `pathologicalTnmClassification` | S3-LL Lungenkarzinom 5.1, Kap. 6.5.1.1.1, Tab. 21, S. 152 |
| N2a / N2b | — | Unterteilung von N2 (Befall von Lymphknoten im Mittelfell auf der Tumorseite oder unter der Luftröhrengabel): N2a eine Station, N2b mehrere Stationen. Wert in `clinicalTnmClassification` und `pathologicalTnmClassification` | S3-LL Lungenkarzinom 5.1, Kap. 6.5.1.1.2, Tab. 22, S. 154 |
| M1c1 / M1c2 | — | Unterteilung von M1c (mehrere Metastasen außerhalb des Brustkorbs): M1c1 alle in einem Organ, M1c2 in mehr als einem Organ. Wert in `clinicalTnmClassification` und `pathologicalTnmClassification` | S3-LL Lungenkarzinom 5.1, Kap. 6.5.1.1.4, Tab. 25, S. 159 |
| Stadium IIIA1 bis IIIA4 | Untergruppen des Stadiums IIIA (N2) nach Robinson | A1: Befall einer Station erst im Resektat entdeckt; A2: während der Operation entdeckt; A3: vor der Operation nachgewiesen, eine oder mehrere Stationen; A4: ausgedehnter oder fixierter Befall oder mehrere Stationen. Element `stageIIIAN2Subgroup` | S3-LL Lungenkarzinom 5.1, Kap. 6.5.1.1.2, Tab. 23, S. 155 |
| Bulky | ausgedehnter Lymphknotenbefall | Stark vergrößerte Lymphknoten im Mittelfell. Genannt wird ein kleinerer Durchmesser (kurze Achse) über 2,5 cm; eine einheitliche Volumengrenze gibt es nicht. Wichtig für die Resektabilität. Angabe in `regionalLymphNodeInvolvementPattern` | S3-LL Lungenkarzinom 5.1, Kap. 8.5.1, S. 237 und 240 |
| Pancoast-Tumor | Sulcus-superior-Tumor | Lungenkarzinom (T3 oder T4), das an der Lungenspitze entsteht und in Nachbarstrukturen einwächst, zum Beispiel Rippen, Wirbelkörper oder das Nervengeflecht des Arms. Kein eigenes Element; Anlass für eine MRT in `supplementaryStagingImaging` | S3-LL Lungenkarzinom 5.1, Kap. 6.3.2, S. 125; Kap. 6.5.1.1.1, S. 153; Kap. 8.4, S. 229 |
| **EBUS-TBNA** | Nadelprobe unter Ultraschall über die Bronchien | Bronchoskopie mit endobronchialem Ultraschall und Nadelbiopsie oder Nadelaspiration. Mit EUS-FNA Methode der ersten Wahl, um Lymphknoten im Mittelfell zu untersuchen. Wert in `tissueSamplingProcedure` | S3-LL Lungenkarzinom 5.1, Kap. 6.3.3.1, Empf. 6.18 (A), S. 129 |
| **EUS-FNA** | Nadelprobe unter Ultraschall über die Speiseröhre | Spiegelung der Speiseröhre mit Ultraschall und Nadelbiopsie oder Nadelaspiration; für Lymphknoten im Mittelfell und Lungentumoren nahe der Speiseröhre. Wert in `tissueSamplingProcedure` | S3-LL Lungenkarzinom 5.1, Kap. 6.3.3.1, Empf. 6.18 (A), S. 129 und 130 |
| Mediastinoskopie | Kürzel in der Leitlinie: MESK | Invasives Verfahren, um Lymphknoten im Mittelfell feingeweblich zu untersuchen, im Wesentlichen die Stationen 2R, 2L, 4R, 4L und 7. Vorgesehen etwa bei auffälliger Bildgebung und negativer Nadelprobe. Wert in `tissueSamplingProcedure` | S3-LL Lungenkarzinom 5.1, Kap. 6.3.3.1, Empf. 6.19 (EK), S. 129; Kap. 6.3.3.6, S. 134 |
| **VAMLA** | videoassistierte mediastinale Lymphadenektomie | Entfernung von Lymphknoten im Mittelfell mit Videotechnik; beim Staging eine Alternative oder Ergänzung zu EBUS und EUS. Angabe in `tissueSamplingProcedure` | S3-LL Lungenkarzinom 5.1, Kap. 6.6.3, Empf. 6.48 (EK), S. 164; Kap. 8.5.1, Empf. 8.29 (EK), S. 234 |
| Lymphknotenstation | Karte der IASLC | Anatomisch festgelegter Bereich für Lymphknoten im Brustkorb und über dem Schlüsselbein, nummeriert von 1 bis 14, die meisten getrennt nach links und rechts; Station 7 liegt unter der Luftröhrengabel. Angabe in `regionalLymphNodeImagingFinding`, `regionalLymphNodePathologyFinding` und `lymphNodeDissectionExtent` | S3-LL Lungenkarzinom 5.1, Kap. 6.5.1.1.3, Tab. 24, S. 155–157 |
| Zytologie / Zellblock | — | Zytologie untersucht Zellen, zum Beispiel aus einer Nadelprobe oder einem Pleuraerguss. Aus dem Zellmaterial lässt sich ein Zellblock herstellen; er wird für PD-L1 im Stadium IV gefordert, wenn nur zytologische Präparate vorliegen. Angabe in `pathologySpecimen` | S3-LL Lungenkarzinom 5.1, Kap. 6.3.3.2, Empf. 6.20 (0), S. 130; Kap. 6.3.3.4, S. 133; Kap. 6.6.10, Empf. 6.62 (EK), S. 176 |
| Immunhistochemie | — | Färbeverfahren am Gewebe, das Merkmale der Tumorzellen nachweist. Hilft, den Tumortyp zu bestimmen, und liefert PD-L1 und Ki-67. Elemente: `immunohistochemicalMarkerExpression`, `pdl1TumorProportionScore`, `proliferationIndexKi67` | S3-LL Lungenkarzinom 5.1, Kap. 6.6.5, Empf. 6.51 (EK), S. 169; Kap. 6.6.10, Empf. 6.62 (EK), S. 176 |
| **Ki-67** (MiB1) | Marker der Proliferationsfraktion | Immunhistochemisch bestimmter Anteil sich teilender Tumorzellen. Bei neuroendokrinen Lungentumoren im Befund anzugeben; die WHO-Klassifikation nutzt ihn nicht als Kriterium zur Einteilung. Element `proliferationIndexKi67` | S3-LL Lungenkarzinom 5.1, Kap. 6.6.5, Empf. 6.51 (EK), S. 169 und 170 |
| **IC-Score** | Immune Cell Score | Anteil der Tumorfläche in Prozent, den PD-L1-positive Immunzellen einnehmen. Im Stadium IV zusätzlich zum TPS anzugeben; an zytologischen und vielen EBUS-Proben nicht bestimmbar. Element `pdl1ImmuneCellScore` | S3-LL Lungenkarzinom 5.1, Kap. 6.6.10, Empf. 6.62 (EK), S. 176 und 178 |
| **NGS** | Next Generation Sequencing, Parallelsequenzierung | Verfahren, das viele einzelne DNA-Stränge nebeneinander sequenziert und so auch kleine Anteile veränderter Tumorgene findet. Methode in `molecularPathologyTesting` | S3-LL Lungenkarzinom 5.1, Kap. 6.6.10, S. 178 |
| **FISH** | Fluoreszenz-in-situ-Hybridisierung | Verfahren zum Nachweis von Genfusionen am Tumorgewebe; Alternativen sind Immunhistochemie und Sequenzierung. Methode in `molecularPathologyTesting`, das Ergebnis steht in `driverAlterationFinding` | S3-LL Lungenkarzinom 5.1, Kap. 6.6.10, Empf. 6.63 (EK), S. 176 |
| Grading | Differenzierungsgrad | G1 gut, G2 mäßig, G3 schlecht differenziert, G4 undifferenziert, GX nicht bestimmbar. Bei neuroendokrinen und sarkomatoiden Tumoren nicht gesondert angegeben, weil er sich aus dem Tumortyp ergibt. Elemente: `histologicGradeDiagnostics` (Biopsie), `histologicGrade` (Resektat) | S3-LL Lungenkarzinom 5.1, Kap. 6.5.1, S. 149; Kap. 6.6.8, Empf. 6.55 und 6.56 (EK), S. 172 |
| **STAS** | Ausbreitung von Tumorzellen über die Lufträume | In der Histologie nachgewiesene Tumorzellen in den Alveolarräumen. Bei Adenokarzinomen ist das Rückfallrisiko dann höher, wenn weniger als ein Lungenlappen entfernt wird. Element `spreadThroughAirSpaces` | S3-LL Lungenkarzinom 5.1, Kap. 8.3.2, S. 217 |
| Klonalität | — | Frage, ob mehrere Lungentumoren von einem Tumor stammen (Metastasen) oder eigenständig entstanden sind. Verglichen werden Feingewebe, Immunhistochemie und Gene, zum Beispiel KRAS, PTEN und TP53. Element `tumorClonalityAnalysis` | S3-LL Lungenkarzinom 5.1, Kap. 6.6.6, Empf. 6.53 (EK), S. 170 und 171 |
| Keimbahn | — | Hier: Erbgut, das nicht nur im Tumor vorkommt. Das Modellvorhaben Genomsequenzierung unterscheidet Proben aus Tumor-DNA und Keimbahn. Für ererbte oder bis zur Geburt erworbene Eigenschaften gilt das GenDG (`geneticTestingConsent`) | GenDV Anlage Abschn. II; GenDG § 3 Nr. 4 |
| **TMB** | Tumor Mutational Burden, Tumormutationslast | Menge der Mutationen im Tumor, angegeben in Mutationen pro Megabase; eine Studie zur Immuntherapie trennte bei 10. Nicht Teil von `driverAlterationFinding`, weil sie kein Ergebnis je Gen ist | S3-LL Lungenkarzinom 5.1, Kap. 8.6.3.1, S. 318 |
| **HGNC** / **OMIM** | HUGO Gene Nomenclature Committee / Online Mendelian Inheritance in Man | Zwei Standards, die die Genomdatenverordnung als Beispiele nennt, um eine molekulare Veränderung einheitlich zu bezeichnen. Genannt in `driverAlterationFinding` | GenDV Anlage Abschn. V |
| Paraneoplastisches Syndrom | Beispiele: **SIADH**, Lambert-Eaton-Syndrom | Störung, die der Krebs über Botenstoffe oder Antikörper auslöst, nicht durch Einwachsen; bei etwa 10 % der Erkrankten. SIADH: gestörte ADH-Produktion, Leitzeichen niedriges Natrium. Lambert-Eaton: neurologisches Syndrom. Element `paraneoplasticSyndrome` | S3-LL Lungenkarzinom 5.1, Kap. 6.2, Tab. 20, S. 115 und 116; Onkopedia SCLC (August 2026), Tab. 1, Druckfassung S. 9 |
| Onkologisches Basisscreening | — | Kurze Erfassung des Beratungs- und Behandlungsbedarfs beim ersten Kontakt und im Verlauf. Mindestens vier Bereiche: psychosoziale Belastung, körperliche Symptome, Risiko für Mangelernährung, sozialrechtliche Fragen. Element `oncologicalBaselineScreening` | DKG-EB Lunge K1, Kap. 1.2.13 |
| Nutritional Risk Screening (**NRS**) | Screening auf Mangelernährung, zum Beispiel nach Kondrup 2003 | Erfasst das Ernährungsrisiko, spätestens bei der stationären Aufnahme. Nicht verwechseln mit der Numerischen Rating-Skala (§3), die dasselbe Kürzel trägt. Instrument in `malnutritionScreening` | DKG-EB Lunge K1, Kap. 1.9.3 |
| **GAD-7** | Generalized Anxiety Disorder Scale-7 | Fragebogen zu Angst. 0–4 unauffällig, 5–9 leicht, 10–14 mittel, 15–21 schwer ausgeprägt. Eines der empfohlenen Instrumente in `psychosocialDistressScreening` | S3-LL Psychoonkologie 2.1, Kap. 7.3.1, Empf. 7.4 (A), S. 52; Tab. 8, S. 56 |
| **VES-13** | Vulnerable Elders Survey | Test für ältere Menschen; kommt als Vortest in Frage, um zu erkennen, wer kein umfassendes geriatrisches Assessment braucht. In einer Studie sagte er Nebenwirkungen der Radiochemotherapie voraus. Beispiel in `geriatricAssessment` | S3-LL Lungenkarzinom 5.1, Kap. 8.5.1, S. 245 und 246 |

### Therapie (Phase `treatment`)

| Akronym / Begriff | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| Operabilität / Resektabilität | — | Resektabilität: Lässt sich der Tumor technisch vollständig entfernen? Operabilität umfasst das und fragt zusätzlich, ob die Person den Eingriff verträgt (funktionell) und ob er die Prognose verbessert (onkologisch). Die Leitlinie trennt beides nicht durchgehend. Elemente: `operabilityAssessment`, `resectabilityClassification` | S3-LL Lungenkarzinom 5.1, Kap. 8.5.1, Empf. 8.26 (EK), S. 233 und 237 |
| **VO2max** | maximale Sauerstoffaufnahme | Messwert der Spiroergometrie zum Operationsrisiko: über 20 ml/kg/min niedrig, über 15 mittel, unter 15 hoch. Das Kapitel der Leitlinie ist zurzeit ausgesetzt. Teilangabe in `pulmonaryFunctionTestTreatment` | S3-LL Lungenkarzinom 5.1, Kap. 6.7 (ausgesetzt), S. 185 |
| **ppo**-Werte | vorhergesagte Werte nach der Operation, zum Beispiel ppoFEV1 | Lungenfunktion, die nach der Resektion zu erwarten ist. Berechnet aus dem Wert vor der Operation und dem Anteil des entfernten Bereichs an der Lungendurchblutung. Das Kapitel ist zurzeit ausgesetzt. Teilangabe in `pulmonaryFunctionTestTreatment` | S3-LL Lungenkarzinom 5.1, Kap. 6.7.2.3 (ausgesetzt), Tab. 28, S. 183 |
| **ASA**-Klasse | American Society of Anesthesiologists | Einteilung des Allgemeinzustands von 1 (gesund) bis 5 (sterbenskrank). Im oBDS nur im Modul Darm. Kein eigenes Element; in `surgicalRiskAssessment` nur in den Zuordnungshinweisen und als offene Frage genannt | oBDS-XML-Schema 3.1.0, Modul Darm, Element ASA |
| Lobektomie, Segmentresektion, Pneumonektomie, Manschettenresektion | anatomische Lungenresektionen | Entfernt werden ein Lungenlappen, ein oder mehrere Segmente oder ein ganzer Lungenflügel. Die Manschettenresektion rekonstruiert Bronchus oder Gefäß und kann eine Pneumonektomie vermeiden. Keilresektionen zählen nicht als anatomisch. Element `lungResectionProcedure` | DKG-EB Lunge K1, Kap. 5.2.2; S3-LL Lungenkarzinom 5.1, Kap. 8.3.1, S. 210 und 211; Kap. 8.5.2, S. 246 |
| Resektat | Operationspräparat | Bei der Operation entferntes Gewebe, das die Pathologie untersucht. Zu erfassen sind unter anderem Art und Größe des Präparats, Lage und Größe des Tumors und der Abstand zu den Rändern. Elemente: `resectionSpecimen`, `resectionPathologyReport` | S3-LL Lungenkarzinom 5.1, Kap. 6.6.2, Empf. 6.46 (EK), S. 162 |
| R0(un), R1(is), R1(cy+), RX | Zusätze zur Residualtumor-Klassifikation (§1) | R0(un): Lymphknoten unvollständig entfernt oder oberster befallen; R1(is): Carcinoma in situ am Bronchusrand; R1(cy+): Tumorzellen in der Spülflüssigkeit aus dem Brustfellraum; RX: nicht beurteilbar. Werte in `residualTumorClassification` | S3-LL Lungenkarzinom 5.1, Kap. 6.5.1, S. 149 und 151 |
| **pCR** / **MPR** | complete / major pathologic response | Rückbildung des Tumors nach Vorbehandlung, am Resektat bestimmt. pCR: kein lebendes Tumorgewebe mehr (Regressionsgrad III); MPR: ausgeprägte Rückbildung (Regressionsgrad IIb, unter 10 % lebender Resttumor im Primärtumor). Ableitbar aus `tumorRegressionGrade` | S3-LL Lungenkarzinom 5.1, Kap. 6.6.9, S. 173 und 174 |
| Regressionsgrad | **RG**, Einteilung nach Junker | Ausmaß der Rückbildung durch die Vorbehandlung: I keine oder nur spontane, IIa mindestens 10 % lebender Resttumor, IIb weniger als 10 %, III vollständig. Berücksichtigt Primärtumor und Lymphknoten. Element `tumorRegressionGrade` | S3-LL Lungenkarzinom 5.1, Kap. 6.6.9, Empf. 6.57 (EK), S. 173 und 174 |
| Neoadjuvant, adjuvant, perioperativ, Induktion | Stellung der Therapie zur Operation | Neoadjuvant: vor der Operation, auch Induktion genannt; adjuvant: nach vollständiger Entfernung; perioperativ: davor begonnen und danach fortgesetzt. Das Krebsregister kennt für perioperativ keinen eigenen Schlüssel. Element `systemicTherapySetting` | S3-LL Lungenkarzinom 5.1, Kap. 8.5.2, S. 260; Kap. 8.5.3, Empf. 8.54 (B), S. 264; Onkopedia NSCLC (April 2025), Kap. 6.1.3.1, Druckfassung S. 23; oBDS 2021, Feld 16.2 |
| Definitive Therapie, Konsolidierung | — | Definitiv: Radiochemotherapie ohne Operation mit dem Ziel der Heilung. Konsolidierung: anschließende Behandlung, wenn die Krankheit nicht fortgeschritten ist, zum Beispiel ein Jahr mit einem PD-L1-Antikörper im Stadium III. Element `systemicTherapySetting` | S3-LL Lungenkarzinom 5.1, Kap. 8.5.3, Empf. 8.56 (A), S. 265; Kap. 8.5.4, Empf. 8.63 (EK) und 8.68 (A), S. 272 und 274 |
| Simultan / sequenziell | Abfolge bei der Radiochemotherapie (CRT, siehe §7) | Bestrahlung und Chemotherapie gleichzeitig (simultan) oder nacheinander (sequenziell). Im Stadium III des NSCLC soll die definitive Form simultan erfolgen, sequenziell nur bei medizinischer Kontraindikation. Element `chemoradiotherapySequence` | S3-LL Lungenkarzinom 5.1, Kap. 8.5.4, Empf. 8.63 (EK), S. 272 |
| Fraktion / Gray (**Gy**) | einzelne Bestrahlung / Einheit der Strahlendosis | Die Gesamtdosis wird auf Fraktionen verteilt. Konventionell sind 1,8 bis 2 Gy am Tag. Element `radiotherapyDoseFractionation` | Onkopedia SCLC (August 2026), Kap. 8.2.1 und 8.2.2, Druckfassung S. 34; oBDS 2021, Feld 14.11 |
| Boost / **SIB** | SIB: simultan integrierter Boost | Teil der Bestrahlung, der zur Gesamtdosis zählt, nicht aber zur gemeldeten Einzeldosis. Das Register unterscheidet simultan integriert (SIB), sequenziell (SEQ) und konkomitant (KON). Teilangabe in `radiotherapyDoseFractionation` | oBDS 2021, Felder 14.9, 14.10 und 14.12 |
| Hyperfraktionierung | — | Bestrahlung mehrmals am Tag mit kleineren Einzeldosen. Beispiel beim SCLC: zweimal täglich 1,5 Gy bis 45 Gy, zugleich verkürzt (akzeleriert). Wert in `radiotherapyFractionationScheme` | Onkopedia SCLC (August 2026), Kap. 8.2.1, Druckfassung S. 34; S3-LL Lungenkarzinom 5.1, Kap. 9.5.2.3, Empf. 9.16 (B), S. 425 |
| **IMRT** / **VMAT** | intensitätsmodulierte Strahlentherapie / volumenmodulierte Rotations-IMRT | Techniken, die den Bereich hoher Dosis eng an das Zielvolumen anpassen und so Herz und Lunge schonen; IMRT mit festen Feldern, VMAT mit Rotation. Angabe in `radiotherapyTechnique` | S3-LL Lungenkarzinom 5.1, Kap. 8.5.4, S. 278 |
| **IGRT** | Image Guided Radiotherapy, bildgeführte Strahlentherapie | Bestrahlungstechnik, die zertifizierte Einrichtungen der Radioonkologie vorhalten müssen. Genannt in `radiotherapyTechnique` | DKG-EB Radioonkologie O1, Kap. 7.10 |
| **4D-CT** | atemgetriggerte Computertomographie | CT-Serie in Bestrahlungsposition, die zeigt, wie sich der Tumor beim Atmen bewegt. Nötig, um das Zielvolumen einer stereotaktischen Bestrahlung festzulegen. Genannt in `radiotherapyTechnique` | S3-LL Lungenkarzinom 5.1, Kap. 8.3.1, S. 212 |
| **ESTS** | European Society of Thoracic Surgeons | Fachgesellschaft, nach deren Kriterien Lymphknoten entfernt werden sollen: mindestens drei hiläre und interlobäre sowie drei mediastinale aus drei Stationen, immer mit Station 7. Maßstab für `lymphNodeDissectionExtent` und `examinedLymphNodeCount` | S3-LL Lungenkarzinom 5.1, Kap. 8.5.2, Empf. 8.38 (A), S. 249 |
| Best Supportive Care | **BSC** | Unterstützende Behandlung, die sich nach den Beschwerden richtet. Sie zählt bei der DKG als Behandlung eines Primärfalls (`centreCaseStatus`). Genannt auch in `goalOfCare` | Onkopedia NSCLC (April 2025), Druckfassung S. 50; DKG-FAQ Lunge (11.12.2026), zu 1.2.1.a |
| Emetogenes Risiko | Risiko für Erbrechen durch die Tumortherapie | Wahrscheinlichkeit von Erbrechen ohne Vorbeugung. Vier Stufen bei intravenöser Therapie: hoch ab 90 %, moderat über 30 bis 90 %, gering 10 bis 30 %, minimal bis 10 %. Element `emetogenicRiskLevel` | S3-LL Supportive Therapie 2.1, Kap. 5.4.1, Statement 5.2, S. 120 |
| **G-CSF** | Granulozyten-Kolonie-stimulierende Faktoren | Wachstumsfaktoren, die eine Neutropenie nach Chemotherapie seltener und kürzer machen. Bei soliden Tumoren vorbeugend empfohlen, wenn das Risiko für eine febrile Neutropenie mindestens 20 % beträgt. Gabe in `supportiveMeasure` | S3-LL Supportive Therapie 2.1, Kap. 4, S. 92; Empf. 4.6 (A), S. 99 |
| Febrile Neutropenie | **FN** | Fieber (über 38,3 °C oder mindestens eine Stunde ab 38,0 °C) bei weniger als 1.000 neutrophilen Granulozyten pro mm³. Risikoklasse 1 ab 20 %, 2 und 3 von 10 bis unter 20 % (2 mit Risikofaktoren), 4 unter 10 %. Element `febrileNeutropeniaRiskClass` | S3-LL Supportive Therapie 2.1, Kap. 4, S. 92; Kap. 4.4, Statement 4.5, S. 97 |
| **HFA-ICOS**-Score | European Heart Failure Association – International Cardio-Oncology Society | Schätzt vor einer Tumortherapie das Risiko für Herzschäden. Es zählen unter anderem Alter, Erkrankungen und Risiken von Herz und Gefäßen und die geplante Therapie. Instrument in `cardiovascularBaselineRisk` | S3-LL Supportive Therapie 2.1, Kap. 14.3.1, Empf. 14.6 (0), S. 768 und 769 |
| **LVEF** | linksventrikuläre Ejektionsfraktion | Maß für die Pumpfunktion der linken Herzkammer, mit Echokardiographie bestimmt, auch als Ausgangswert vor einer herzschädigenden Therapie. Kann sich bei einer Herzmuskelentzündung durch Immuntherapie verschlechtern. Teilangabe in `cardiovascularBaselineRisk` | S3-LL Supportive Therapie 2.1, Kap. 13.10, Tab. 132 und 133, S. 727 und 728; Kap. 14.3.1, S. 769 |
| Troponin | kardiales Troponin (cTn) I oder T | Laborwert für Herzschäden. Vor einer herzschädigenden Therapie oder bei bekanntem Risiko als Ausgangswert empfohlen; steigt oft bei Herzmuskelentzündung durch Immuntherapie. Angabe in `cardiovascularBaselineRisk` und `laboratoryPanelTreatment` | S3-LL Supportive Therapie 2.1, Kap. 14.3.1, Empf. 14.4 (EK), S. 768; Kap. 13.10, S. 727 |
| Paravasat | — | Tumormedikament, das aus dem Gefäß in das Gewebe austritt oder versehentlich dorthin gespritzt wird. Drei Typen: gewebenekrotisierend, gewebereizend, nicht gewebeschädigend. Element `extravasationEvent` | S3-LL Supportive Therapie 2.1, Kap. 12.2, Statement 12.1 (EK), S. 599 |
| Bisphosphonat, Denosumab, RANK-Ligand | knochenschützende Mittel (Osteoprotektiva) | Sollen bei Knochenbefall Komplikationen vorbeugen, indem sie auf knochenabbauende Zellen wirken. Denosumab ist ein Antikörper gegen den RANK-Ligand. Element `boneProtectiveTherapy` | S3-LL Supportive Therapie 2.1, Kap. 10.1.6, S. 395; Kap. 10.2.2, Empf. 10.9 (B), S. 396; Kap. 10.2.3.2, S. 404 |
| Kiefernekrose | Kieferosteonekrose, **ONJ** | Absterben von Kieferknochen, eine mögliche Nebenwirkung von Bisphosphonaten und Denosumab; bei Krebskranken sind 1 bis 19 % berichtet. Zur Vorbeugung sollen Zahnärzt:innen vor der ersten Gabe untersuchen und, falls nötig, sanieren. Untersuchung in `dentalExamForAntiresorptiveTherapy` | S3-LL Supportive Therapie 2.1, Kap. 10.2.2, S. 397; Kap. 10.2.4, Empf. 10.12 (A), S. 406 |
| Tonaudiometrie | Hörtest mit Tönen | Prüft das Gehör von 500 bis 8.000 Hz. Vor einer Chemotherapie mit Cisplatin und bei Hörbeschwerden empfohlen, weil Cisplatin das Gehör schädigen kann. Element `audiometryForCisplatin` | S3-LL Supportive Therapie 2.1, Kap. 9.1.1.2, Empf. 9.1 (A), S. 331 |
| Polyneuropathie / **FACT/GOG-Ntx** | durch Chemotherapie: **CIPN** / Fragebogen zur Neurotoxizität | Nervenschaden, oft mit Taubheit, Kribbeln oder Schmerz, meist zuerst an Fingern und Zehen. Der Fragebogen FACT/GOG-Ntx12 hat zwölf Fragen, die Patient:innen oder Betreuende beantworten. Element `neurotoxicityAssessment` | S3-LL Supportive Therapie 2.1, Kap. 9.2.1, S. 350; Kap. 9.2.2, Tab. 66, S. 353 |
| Vertebroplastie / Kyphoplastie | — | Eingriffe am Wirbelkörper bei drohendem oder eingetretenem Bruch durch den Tumor. Sie können Schmerzen rasch lindern, wenn andere Mittel nicht helfen und der Tumor nicht in den Wirbelkanal eingebrochen ist. Wert in `localInterventionalProcedure` | S3-LL Supportive Therapie 2.1, Kap. 10.3.2.2.2, Empf. 10.17 (0), S. 414 |
| Off-Label-Use | Einsatz außerhalb der Zulassung | Ein Arzneimittel wird für einen Zweck eingesetzt, den die Zulassung nicht abdeckt; im Einzelfall ist ein Antrag auf Kostenübernahme bei der Krankenkasse nötig. Davon zu trennen ist das Härtefallprogramm (Compassionate Use). Element `offLabelUse` | Onkopedia NSCLC (April 2025), Kap. 6.1.4.4, Druckfassung S. 30; GenDV Anlage Abschn. V |

### Zentrum, Register und Recht

| Akronym / Begriff | Bedeutung | Beschreibung | Quelle |
| --- | --- | --- | --- |
| Primärfall / Zentrumsfall | Zählbegriffe der DKG und des oBDS | Primärfall: neu diagnostizierter Lungenkrebs, im Zentrum oder dessen Tumorkonferenz vorgestellt und dort wesentlich behandelt; zählt nur in einem Zentrum, eine Zweitmeinung nicht. Der oBDS kennt auch Zentrumsfälle, die keine Primärfälle sind. Element `centreCaseStatus` | DKG-EB Lunge K1, Kap. 1.2.1.a; oBDS 2021, Feld 2.1 |
| Kennzahl (**KN**) | — | Nummerierte Messgröße im Datenblatt der DKG, meist mit Zähler, Grundgesamtheit und zum Teil einer Sollvorgabe. Beispiel: Kennzahl 1a, mindestens 200 Primärfälle im Jahr (`centreCaseStatus`) | DKG-Datenblatt Lunge K1.1, Kennzahlenbogen; DKG-EB Lunge K1, Kap. 1.2.1.a |
| Meldeanlass | — | Ereignis, das eine Meldung an das Krebsregister auslöst. In Sachsen: Diagnose und ihre Sicherung, Beginn und Ende der Systemtherapie, Ende von Operation oder Bestrahlung, wichtige Änderungen im Verlauf, jährliche Nachsorge, Tod. Angabe in `cancerRegistryNotification` | SächsKRegG § 2 Abs. 3 |
| Therapieart-Kürzel des Krebsregisters | oBDS-Feld 16.3, 13 Schlüssel | CH Chemo-, HO Hormon-, IM Immun-/Antikörpertherapie, ZS zielgerichtete Substanzen; Kombinationen CI (CH+IM), CZ (CH+ZS), CIZ (CH+IM+ZS), IZ (IM+ZS); SZ Stammzelltransplantation; abwartend: AS Active Surveillance, WS Wait and see, WW Watchful Waiting; SO Sonstiges. Teilangabe in `systemicTherapyRegimenTreatment` | oBDS 2021, Feld 16.3; oBDS-XML-Schema 3.1.0, Element Therapieart |
| **ASV** | ambulante spezialfachärztliche Versorgung | Versorgungsform nach § 116b SGB V, in der ein interdisziplinäres Team behandelt; Lungentumoren gehören zur Tumorgruppe 5. Beim ersten Kontakt ist über die Versorgungsform zu informieren und das zu dokumentieren (`patientEducationAndCounselling`) | G-BA ASV-RL § 1, § 15; Anlage 1.1, Tumorgruppe 5 |
| Zweitmeinung nach § 27b SGB V | — | Gesetzlicher Anspruch auf eine unabhängige ärztliche Zweitmeinung vor bestimmten planbaren Eingriffen, die der G-BA festlegt. In `secondOpinionInformation` ist dieser Anspruch nicht gemeint | SGB V § 27b Abs. 1 und 2 |
| Modellvorhaben Genomsequenzierung | § 64e SGB V | Modellvorhaben zu Diagnostik und Therapiefindung mit Genomsequenzierung bei seltenen und bei Krebserkrankungen; Laufzeit mindestens fünf Jahre. Welche Daten übermittelt werden, regelt die Genomdatenverordnung (GenDV). Element `genomeSequencingProjectParticipation` | SGB V § 64e Abs. 1 und 2; GenDV § 2 |
| **nNGM** | Nationales Netzwerk Genomische Medizin Lungenkrebs | Netzwerk onkologischer Zentren, das im Gesetz zum Modellvorhaben Genomsequenzierung genannt ist. Nach der DKG muss die NGS-Diagnostik über ein nNGM-Zentrum oder eine akkreditierte Molekularpathologie laufen. Genannt in `genomeSequencingProjectParticipation` | SGB V § 64e Abs. 3; DKG-EB Pathologie P1, Kap. 8.6 |
| Molekulares Tumorboard | **MTB** | Konferenz, die auf Grundlage molekularer Befunde Therapien empfiehlt, zum Beispiel bei seltenen Veränderungen oder Resistenz. Elemente: `molecularTumorBoardPresentation`, `molecularTumorBoardRecommendation` | DKG-EB Lunge K1, Kap. 1.2.12; S3-LL Lungenkarzinom 5.1, Kap. 8.6.6.2, Empf. 8.138 (EK), S. 374; Kap. 8.6.13, Empf. 8.151 (EK), S. 387 |
| **GenDG** | Gendiagnostikgesetz | Regelt genetische Untersuchungen beim Menschen. Untersuchung und Probenentnahme sind nur mit ausdrücklicher schriftlicher Einwilligung erlaubt, die jederzeit widerrufen werden kann. Element `geneticTestingConsent` | GenDG § 3 Nr. 4, § 8 |
| **UVAV** | Unfallversicherungs-Anzeigeverordnung | Regelt Inhalt und elektronischen Weg der Anzeige von Arbeitsunfällen und Berufskrankheiten an die gesetzliche Unfallversicherung; in Kraft seit 01.01.2024. Vordrucke sind noch bis 31.12.2027 erlaubt. Maßgeblich für `occupationalDiseaseSuspicionReport` | UVAV §§ 1 bis 3, § 5 und § 7 |
| **SächsKRegG** | Sächsisches Krebsregistergesetz | Grundlage des klinisch-epidemiologischen Krebsregisters in Sachsen. Ab einem Meldeanlass sind die Daten innerhalb von vier Wochen zu melden. Maßgeblich für `cancerRegistryNotification` | SächsKRegG vom 13.06.2024, § 1, § 7 Abs. 1 |
| Mindestmenge (**Mm-R**) | Mindestmengenregelungen des G-BA | Mindestzahl planbarer Leistungen im Jahr, bei denen die Qualität von der Menge abhängt. Für die thoraxchirurgische Behandlung des Lungenkarzinoms bei Erwachsenen: 75 je Krankenhausstandort. Gezählt wird aus `lungResectionProcedure` | G-BA Mm-R (Fassung 06.08.2026), § 1; Anlage Nr. 11, S. 31 |

## Pflege

Dieses Glossar wird durch den `data-element-analyzer`-Sub-Agenten gepflegt: Bei jedem Lauf werden neue Begriffe in YAML-Inhalten / Codings / Kommentaren auf Aufnahme geprüft. Manuelle Ergänzungen jederzeit möglich; Änderungen sollten im `docs/audit-log.md` als Audit-Eintrag dokumentiert werden.
