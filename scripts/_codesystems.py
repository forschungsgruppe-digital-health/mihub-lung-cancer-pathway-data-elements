# SPDX-License-Identifier: Apache-2.0
"""Gemeinsame Tabelle: Codesystem-Kürzel des Katalogs → kanonische FHIR-System-URI.

Wird von `build-fhir-logical-models.py` (FSH-Ausgabe) und `verify-terminology.py` ($lookup am
Terminologieserver) gelesen, damit beide dieselben Kennungen verwenden. Maßgeblich sind die
bevorzugten URIs der Herausgeber bzw. von HL7 Terminology (THO):

  - KDL:     CodeSystem-URL des DVMD-Pakets `dvmd.kdl.r4` (die OID wechselt je KDL-Jahrgang)
  - ICD-O-3: bevorzugte URI laut THO-NamingSystem `icd-o-3`
  - MedDRA:  bevorzugte URI laut THO-NamingSystem `mdr`
  - ICD-10-GM, OPS, ATC: `http://fhir.de/CodeSystem/bfarm/…` (deutsche Basisprofile)
  - ICF:     bevorzugte URI laut THO; so auch auf tx.fhir.org geführt (2026-12-20, vorher
             `http://fhir.de/CodeSystem/bfarm/icf`, auf keinem der drei Server bekannt; Audit-Log §19.6)

Geprüft am 2026-11-28 gegen die Pakete dvmd.kdl.r4#2026.0.0 und hl7.terminology.r4#7.5.0:
KDL, ICD-O-3 und MedDRA.
"""
from __future__ import annotations

SYSTEM_URL: dict[str, str] = {
    "snomed-ct": "http://snomed.info/sct",
    "loinc": "http://loinc.org",
    "icd-10-gm": "http://fhir.de/CodeSystem/bfarm/icd-10-gm",
    "ops": "http://fhir.de/CodeSystem/bfarm/ops",
    "atc": "http://fhir.de/CodeSystem/bfarm/atc",
    "icf": "http://hl7.org/fhir/sid/icf",
    "icd-o-3": "http://terminology.hl7.org/CodeSystem/icd-o-3",
    "kdl": "http://dvmd.de/fhir/CodeSystem/kdl",
    "meddra": "https://www.meddra.org",
    "ucum": "http://unitsofmeasure.org",
    "hl7-v3": "http://terminology.hl7.org/CodeSystem/v3-ActCode",
    "dicom-dcm": "http://dicom.nema.org/resources/ontology/DCM",
    "radlex": "http://radlex.org",
    "ncit": "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl",
}

# Projekt-lokale Codes ohne Standardbindung; die System-URI hängt von der Namespace-Basis ab.
LOCAL_SYSTEMS = {"local-no-standard-binding"}
