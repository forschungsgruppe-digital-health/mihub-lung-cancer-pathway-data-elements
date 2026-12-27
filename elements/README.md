# elements/ — die Datenelemente (einzige Quelle des Katalogs)

> ⚠️ **Entwurf – mit KI-Unterstützung erstellt.** Alle Datenelemente haben den Status `AuthorDraft`: Sie sind klinisch noch
> nicht geprüft und können Fehler enthalten. Definitionen, Codes, Zuordnungen und Quellenangaben sind mit Unterstützung von
> KI-Sprachmodellen (Anthropic Claude) entstanden; Umfang, Modelle und Prüfung stehen in [`AI_USAGE.md`](../AI_USAGE.md).
> Nicht für die Versorgung von Patient:innen und nicht für klinische Entscheidungen verwenden
> ([`DISCLAIMER.md`](../DISCLAIMER.md)).

- **Aufbau:** ein YAML je Datenelement, ein Ordner je Versorgungsphase. Lesefreundliche Übersicht:
  [`docs/phases-overview.md`](../docs/phases-overview.md).
- **Kennzeichnung:** Die erste Zeile jeder Datei nennt Status und KI-Nutzung. Sie folgt aus
  `iso13972_metadata.publication_status`; `python scripts/_marking.py` setzt sie, `python scripts/validate.py` prüft sie.
- **Status ändern:** nur je Element und nur im klinischen Review, nie durch KI
  ([`GLOSSARY.md`](../GLOSSARY.md) §21).
