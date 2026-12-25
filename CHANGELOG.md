# Changelog

All notable changes to this repository are documented here. Versions follow SemVer; this is a
**prerelease (release candidate)**. Detailed per-element provenance lives in
[`docs/audit-log.md`](docs/audit-log.md).

## [0.3.0-rc.1](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/compare/v0.2.0-rc.1...v0.3.0-rc.1) (2026-12-25)


### Data elements & schema

* add lung cancer screening and conventional entry (63 elements, schema 2.1) ([22d4bf4](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/22d4bf481b4b96282e919f29c59451e3d4fff049))
* **elements:** add 51 screening and 12 initial-entry elements ([c014b13](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/c014b13bba29991372623d54acd6c83c1bb3d25a))
* **schema:** schema 2.1 with phase initialentry, screening roles and 25 sources ([02d26fc](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/02d26fcd5b07e294b7d4923987d35a088e9fa04e))


### Documentation & governance

* document screening and initial entry, licences, glossary and v0.3.0-rc.1 notes ([f0d3ba8](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/f0d3ba8d1f8c9ef833e18eda5bfc9daf4bd72135))
* **release:** record v0.2.0-rc.1 and the withdrawn v0.1 versions ([189145f](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/189145ffe2e7c2fbf4ddd1cc81f44cf62038c209))
* **release:** record v0.2.0-rc.1, withdrawn v0.1 versions and new DOI ([d2fc623](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/d2fc6230d34d71342481c399b857364fff9fca91))


### Tooling & maintenance

* release 0.3.0-rc.1 ([#49](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/49)) ([871c83d](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/871c83dfe7cce40c5b2fbd43faf2524477b57bf8))

## [0.2.0-rc.1](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/compare/v0.1.0-rc.2...v0.2.0-rc.1) (2026-12-21)


### ⚠ BREAKING CHANGES

* **schema:** element YAML follows schema 2.0 (schema_version "2.0").
* **schema:** related_elements[].target must be a full element ID; bare names fail validation.

### Data elements & schema

* **catalog:** deep check of all elements, low findings and issue fixes ([aae1cb7](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/aae1cb7898bbec47366266de5d817d489eb4a271))
* **catalog:** Nachprüfung der Nachsorge, Nutzbarkeit, zweiter Terminologieserver ([dbe4172](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/dbe4172261965fdfb1b6611188ef2400ea333b88))
* **catalog:** usability fixes, follow-up re-check and second terminology server ([ec004de](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/ec004debaa4e26daf63d95e9b3a886586744bad7))
* **check:** detect quoted passages in YAML/JSON texts ([ebd0a39](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/ebd0a39bdd1f4f55543c137fe79c8f1b6d82c066))
* **elements:** add 61 elements from clinician elicitations and guideline coverage gaps ([a58e241](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/a58e24146f917df734d61c2f82fbda24daa0abd3))
* **elements:** align 30 elements with the 2026-11-25 source check ([caeabc8](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/caeabc8d71d1979bec2929446b2ea28e5021f2be))
* **elements:** apply element versioning and make the provenance of every element verifiable ([167edc7](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/167edc72cbb45b681823dfcf1333e8835815b0bd))
* **licences:** ATC with WHO names, rights-holder requests, license-privacy-check skill ([33e64e2](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/33e64e2a9981e3f7da3913aad820b1a2dc390710))
* Nachsorge release 0.2.0-rc.1 — guideline resync, second verification against primary sources, corrected mappings, phase primarycare (51 → 112 elements) ([8aa6012](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/8aa60128c426234837073a7d1116b8e114cc9e31))
* **schema:** add phase primarycare, optional category and header-based Excel import ([efae89b](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/efae89bca1e13903c44c77e484c94159e01a033f))
* **schema:** add phase screening and the legal sources of lung-cancer screening ([85abbcd](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/85abbcd80db22ca10e37d2d2e4af2252aaad856e))
* **schema:** related_elements targets are full element IDs; validator checks catalog consistency ([cc10ded](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/cc10dedb5090d914264dc180bf54a378a027b4b4))
* **schema:** Schema 2.0 with registries, migrate all 112 elements ([b0b69da](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/b0b69dac2c33070f74c5bcf9e249dc396b08954a))
* **schema:** versioning rule, provenance fields and quote verification ([d18e23d](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/d18e23d35f30926025754575fa1243ea339de7d4))
* **screening:** prepare the screening episode for data-element elicitation (sources dossier, pre-filled workbook, phase screening) ([aed1424](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/aed1424b6c9295f950868a28d944f6cb7473305c))
* **scripts:** verify-terminology prüft DICOM DCM, RadLex, NCIt und volle System-URLs ([a2874db](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/a2874db4c87a701fa45752ca9ec8b67f524b05c1))
* source check 2026-11-25 — oBDS 3.1.0, three new sources, WG comments, repo cleanup (stacked on [#15](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/15)) ([3bc542d](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/3bc542d54a3e95873e740681c83ed5a6653d8695))


### Corrections

* apply corrections from the pre-push check ([1f72d42](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/1f72d4245fad39333cbc76baca174e6744047ca3))
* **ci:** one duplicate-check comment per issue; drop RUNNERS.md ([fda8c99](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/fda8c99a8c664fcfafe23fb648401bcc3dc6307c))
* **elements:** add LOINC answer texts in four elements ([b3bfb88](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/b3bfb883122673830b4b0bf4f97f162498100f9d))
* **elements:** correct standard-mapping targets against the published packages ([e63a80d](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/e63a80d829b14608014c437043b2b8099074dbf0))
* **elements:** re-verify codings against MII TermServ and re-pin guidelines (S3 5.1, Onkopedia 04/2025 + 08/2026) ([89f7292](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/89f72920610233cdbbabc0e866ab0c96bb56ed9e))
* **elements:** second verification of all 112 elements against the primary sources ([767b21a](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/767b21a66633e939a70e933858ebf23696d85b49))
* **scripts:** verify-quotes erkennt Bindestrich-Komposita über den Zeilenumbruch ([0b18f6f](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/0b18f6f1625f6c1213101b36008d416f5b2b163f))
* **tooling:** repair issue forms, element template, CI drift check and script texts ([b2eca00](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/b2eca008b9bebecc84ab3ceb1d5cc7ee59e4c513))


### Documentation & governance

* add .mailmap, schema review and v0.2.0-rc.1 release texts ([be0641b](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/be0641b0f0f27360e4c8ec3f364976c22e0d4950))
* audit-log §13 (guideline resync erratum, terminology verification, elicitations, primarycare) and review snapshots ([c4fb886](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/c4fb886f882a080a3f048128a41bf509be0c44d4))
* audit-log §14.7–14.8 (versioning, provenance), release notes, README and methodology ([3e49d40](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/3e49d406a4a057c32ea4d0f9ad86f033a3989bf2))
* audit-log §16, source-currency report, WG comment proposal and glossary ([10ec5a6](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/10ec5a64d18083acf517b1f5f615259dc9a91668))
* **audit-log:** §15 preparation of the screening phase; AI-usage row for docs/screening ([f28d909](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/f28d909a8c726551d748f063d3a99883df9b6715))
* **audit-log:** Codes, Profile und Herkunft der Screening-Kandidaten (§15.3) ([aa73e6b](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/aa73e6b4213483e93111a3a4e60cda585befa8e1))
* **audit-log:** correct the number of replaced quotes ([5245853](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/5245853becfcb5b8759b6da63326a4b6649b2003))
* **audit-log:** renumber licence sections 21-25 to 22-26 ahead of merging dev ([bf8ce07](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/bf8ce07ecc2bc2829981c93f0b9598dc80a3ad43))
* **audit:** record the issue updates for review PR [#33](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/33) ([a631611](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/a631611e90c3232b529dc8fbcb25d122b0ab71fb))
* **citation:** record the Zenodo concept DOI and the release-candidate DOIs ([aeee820](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/aeee820e06f8fdf1f0ee6cf5d522146ed0d80c16))
* **element:** replace oBDS quote in prophylacticCranialIrradiationStatus ([3394a60](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/3394a6084fac83c0322bc8f51af7f0d0d5235f69))
* fix counts, commands and cross-references after the repo review ([a9191c2](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/a9191c25889c4cc6c02a9582d985f00ab376460f))
* **glossary:** correct invalid SNOMED CT and LOINC codes ([b59e228](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/b59e228dd03848979c144ac4dfdd4557393fe195))
* **licences:** add LOINC names in reviews and screening material ([2017b70](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/2017b701e7da27b4a818467b65e369b1a2671cfa))
* **licences:** close gaps from the re-audit, prepare Zenodo, update AI usage ([6e98763](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/6e987630e77cc2d0b2747476e71b7edfd05661bc))
* **licences:** fix findings of the license-privacy-check run ([0c1f946](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/0c1f946cf8afbe18102916f71c94360140202fb7))
* **licences:** fix findings of the license-privacy-check run ([4dc2276](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/4dc227601359af77e14d19eecfe35d7e686716f4))
* **licences:** GPS RF2 comparison, openEHR/RadElement/EBM notices, retire old releases ([a11d94d](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/a11d94d541ffba3adcb02d97d258f83ee74040a7))
* **licences:** Lizenzprüfung der Terminologien und Korrekturen ([c1605da](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/c1605dace16b2c01609c39473c93c5f264f94f6b))
* **licences:** remove third-party quotes and personal data, add quote rule ([eac5761](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/eac576186dffe0cf86a71a34a9ef1f8051ecfd7a))
* **licences:** replace third-party quotes outside the catalogue with references ([feace53](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/feace534b79920ed5456939be8e35cb66afcf7b7))
* **licences:** risk issue template, SNOMED CT term check, risk issues [#38](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/38)-[#43](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/43) ([8516640](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/8516640d04cc95c9c95724bef9fbb3b5d8b15324))
* **licences:** terminology licence check and fixes ([cc8d305](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/cc8d3050d2e1eb64e02e117d8fecacb33cdb58be))
* **licences:** third full licence check, quotes removed from the source extraction ([2226af7](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/2226af7b4c5415ee0026405de34498477da3caab))
* **licences:** withhold KDL, ICD-O-3 and ICF display names, check Zenodo metadata ([be91a81](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/be91a81b3108733b341c1dc4791222665c887769))
* re-pin clinical sources and update glossary and AI-usage disclosure ([2b0cf7b](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/2b0cf7bf782bb7bafb2bc3ecb0f19cbac0af21c4))
* **reviews:** add the working state of the source extraction (not approved) ([fe55d5e](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/fe55d5ed89011334d056733305b45dd931bc2504))
* **screening:** 53 YAML-Entwürfe mit TermServ-geprüften Codes, Profilen aller Standards und Herkunft ([6dda30e](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/6dda30ecdffb250e095517047a1112ced8f67697))
* **screening:** note in the dossier which existing-element corrections PR [#15](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/15) already made ([b06bdd4](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/b06bdd41e9334e6c55526e29370327325bca3afd))
* **screening:** replace quotes from openEHR archetypes and Lung-RADS with references ([ec83e65](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/ec83e655397a9b7184ba504efc6fe82c485471d5))
* **screening:** source dossier and pre-filled elicitation workbook for the screening episode ([5e39343](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/5e3934396bc4a7d0dbf6480dd9e4028cd92c5294))
* second-verification report, audit-log §14 and release notes for 0.2.0-rc.1 ([81a04ef](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/81a04efa5b978f3378b914b20d3004da438ff071))


### Tooling & maintenance

* release 0.2.0-rc.1 ([#45](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues/45)) ([4cb8fa9](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/4cb8fa9edc5d748d96293f99aeb138213d736eaf))

## [0.1.0-rc.2](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/compare/v0.1.0-rc.1...v0.1.0-rc.2) (2026-07-01)


### Documentation & governance

* **citation:** add co-authors Gräfe, Voigt, Klein (ORCIDs) ([e34c23c](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/e34c23cda999965d08eca33f0f19efb6d0cbc0d2))
* **citation:** add co-authors Gräfe, Voigt, Klein (with ORCIDs) ([651f8c9](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/651f8c91f66b6971af0447f983784dc15d72701e))


### Tooling & maintenance

* release 0.1.0-rc.2 ([d10813a](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/commit/d10813a2238ff8b71d9121301ddc7cdbef4a73e4))

## [0.1.0-rc.1] - 2026-06-30

First **release candidate** of the lung-cancer data-element catalog — a content-side supplement to
the BPMN pathway repo `mihub-lung-cancer-pathway` (AP3). **Author Draft — not clinically validated;
[`DISCLAIMER.md`](DISCLAIMER.md) is pending TU Dresden legal/DPO sign-off.** Published for citation
and review, not for clinical use.

### Data elements & schema
- 51 data elements across **follow-up (18), surveillance (15), palliative (18)**.
- ISO 13972:2022 / ISO 13606-2 JSON schema, incl. `care_process.data_flows[]` (system · role · usage).
- Generated data dictionary (`catalog/data-dictionary.csv` + `.md`, 24 columns) and phase overview.

### Tooling (reproduce extraction & use)
- `scripts/validate.py`, `scripts/build-catalog.py`, `scripts/build-fhir-logical-models.py`.
- Excel elicitation workbook + importer (`scripts/build-/import-elicitation-workbook.py`,
  `templates/datenelement-erhebung.xlsx`) with terminology dropdowns + ignored example row.
- Duplicate/similarity checker (`scripts/check-duplicates.py`).

### Documentation & governance
- README, methodology, how-to, glossary; CONTRIBUTING (three contribution paths).
- LICENSE (CC BY 4.0, content) + Apache-2.0 (scripts); DISCLAIMER (DRAFT); CITATION; CODE_OF_CONDUCT;
  AI_USAGE (EU AI Act Art. 50 transparency).
- Vendor-neutral Agent Skills (`skills/`); CI (schema/catalog/skill-lint/citation/link-check).

[0.1.0-rc.1]: https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/releases/tag/v0.1.0-rc.1
