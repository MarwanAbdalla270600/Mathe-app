# ADR-0015: Datenschutz, Minderjährige und Hosting in der EU

- **Status:** Angenommen (teilweise abgelöst durch [ADR-0021](0021-fokus-zentralmatura.md))
- **Datum:** 2026-12-08

## Kontext

Die Zielgruppe ist großteils minderjährig. Es gelten die DSGVO und das österreichische DSG. Nach § 4 Abs. 4 DSG können Kinder **ab 14 Jahren** selbst in die Verarbeitung ihrer Daten durch Dienste der Informationsgesellschaft einwilligen.

## Entscheidung

- **Hosting und alle Auftragsverarbeiter in der EU** (bevorzugt Österreich oder Deutschland). Für Datenbank, E-Mail-Versand und Backups gibt es keine Drittlandübermittlung. Ein optionaler KI-Anbieter wird nur mit EU-Datenverarbeitung und Auftragsverarbeitungsvertrag (AVV) angebunden und ist standardmäßig deaktiviert.
- **Datensparsamkeit:** Statt des Geburtsdatums speichern wir nur das Geburtsjahr (für die 14-Jahres-Grenze). Ein Name ist optional (Anzeigename), und es gibt keine Adressdaten.
- **Unter 14:** Das Konto bleibt im eingeschränkten Modus, bis ein:e Erziehungsberechtigte:r per E-Mail-Link zustimmt. Die Zustimmung wird protokolliert (`identity.consents`, `granted_by = guardian`).
- **Einwilligungen** werden mit Zweck, Version des Textes und Zeitpunkt protokolliert und sind jederzeit widerrufbar.
- **Kein Tracking ohne Einwilligung**, keine Werbung und keine Drittanbieter-Skripte (auch keine Fonts von CDNs). Produktanalyse ist nur mit Einwilligung und selbst gehostet erlaubt.
- **Betroffenenrechte per Klick:** Datenexport als JSON/ZIP (Art. 15/20) und Kontolöschung (Art. 17, Ablauf siehe Context Map).
- **Lehrkräfte** sehen standardmäßig nur aggregierte Werte mit Mindestgruppengröße.
- Logs enthalten keine personenbezogenen Daten. Die Aufbewahrungsfristen werden in Schritt 10 dokumentiert.

## Konsequenzen

Einige Komfortfunktionen (z. B. US-Analyse-Tools) entfallen. Es gibt einen zusätzlichen Ablauf für die Elternzustimmung. Das schafft Vertrauen bei Schulen, Eltern und Datenschutzbeauftragten.
