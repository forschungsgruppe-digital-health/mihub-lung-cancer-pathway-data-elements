# Quellen-Extraktion 2026-12-03 — Arbeitsstand, nicht freigegeben

> **Kein Teil des Katalogs.** Die YAML-Dateien unter `entwuerfe/` sind KI-Entwürfe (Claude Code, Opus 5.5, mit KI-Gegenprüfung). Keiner ist von der Maintainer:in freigegeben und keiner ist klinisch reviewt. Bitte nicht verwenden, zitieren oder nach `elements/` kopieren.

Die Arbeit ruht seit dem 2026-12-04. Abgelegt am 2026-12-20 auf Wunsch der Maintainer:in, damit der Stand gesichert und einsehbar ist.

**Nachtrag 2026-12-27:** Die Phasen Diagnostik und Therapie sind jetzt im Katalog (`docs/audit-log.md` §41). Ihre Elemente sind neu aus den Primärquellen gezogen; die Entwürfe hier dienten nur als Hinweis und sind nicht maßgeblich.

**Zitate entfernt (2026-12-21, `docs/audit-log.md` §24):** Die Auszüge aus Leitlinien, Onkopedia, DKG-, G-BA-, BfS-, KBV- und Fachgesellschaftsdokumenten sind aus den JSON-Dateien, den Entwürfen und den Berichten entfernt. Stehen bleiben die Fundstellen (Quelle, Version, Kapitel, Empfehlung, Seite, URL). In den Berichten steht an der Stelle „[Wortlaut nicht wiedergegeben, siehe Fundstelle]“. Wörtlich bleiben nur amtliche Werke nach § 5 UrhG (Gesetze und Verordnungen) und die Einträge aus den eigenen Expert:innen-Erhebungen. Ältere Commits enthalten den Wortlaut noch.

| Inhalt | Ort |
| --- | --- |
| Übersicht aller Kandidaten | `00-uebersicht.md`, `kandidaten.json` |
| Auswertung je Quelle | `01-…` bis `08-…` (`.md` und `.json`) |
| 186 Entwürfe neuer Elemente | `entwuerfe/neu/` |
| 42 Ergänzungen bestehender Elemente (vollständige Kopien) | `entwuerfe/ergaenzungen/` |
| Berichte zu den Entwürfen und ihrer Gegenprüfung | `09-entwuerfe/` |
| Gesamtprüfung und offene Entscheidungen | `10-gesamtpruefung/`, zu entscheiden: `03-offene-punkte.md` |

**Vor einer Übernahme zu erledigen** (`docs/audit-log.md` §19.6 und §20):

- Jedes Element einzeln freigeben.
- Elf Ergänzungskopien beruhen auf dem Stand vor der Nachprüfung vom 2026-12-20; die Änderungen aus §19.2 dort nachziehen.
- DKG-Fundstellen auf den Erhebungsbogen K1 und das Datenblatt K1.1 umstellen.
- Die Entwürfe nennen `docs/audit-log.md` §18 als ihren Abschnitt; richtig ist §20.
