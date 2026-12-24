# Die Schriften dieser Website

Beide stehen unter der **SIL Open Font License, Version 1.1**. Die
Lizenz verlangt, dass jede Kopie der Schriftdateien den
Urheberrechtsvermerk und den Lizenztext mitführt – deshalb liegen die
beiden Textdateien hier neben den `.woff2`-Dateien und werden mit
ausgeliefert.

| Schrift | Urheber | Lizenztext |
|---|---|---|
| Atkinson Hyperlegible | Braille Institute of America, Inc., 2020 | [OFL-Atkinson-Hyperlegible.txt](OFL-Atkinson-Hyperlegible.txt) |
| IBM Plex Mono | IBM Corp., 2017 (Reserved Font Name „Plex") | [OFL-IBM-Plex-Mono.txt](OFL-IBM-Plex-Mono.txt) |

Die Angaben sind nicht abgeschrieben, sondern aus den Schriftdateien
selbst gelesen (Namenstabelle, Eintrag 0 und 14) – siehe die
Lizenz-URL `scripts.sil.org/OFL` in jeder Datei.

## Was die Lizenz sonst verlangt

- **Kein Verkauf für sich allein.** Als Teil einer Website ist das
  ohnehin nicht der Fall.
- **Reservierter Name.** „Plex" ist ein Reserved Font Name: Eine
  veränderte Fassung darf nicht mehr so heißen. Hier wird nichts
  verändert, die Dateien sind unangetastete Teilmengen.
- **Keine Werbung mit dem Urheber.** Weder Braille Institute noch IBM
  werden zur Bewerbung dieser Website genannt; im Impressum stehen sie
  als Nachweis, nicht als Empfehlung.

## Warum Teilmengen

Je Schnitt liegen zwei Dateien: `-latin` und `-latin-ext`. Das
Stylesheet gibt zu jeder einen `unicode-range` an, der Browser lädt
also nur, was die Seite wirklich braucht. Für deutschen Text reicht
fast immer `-latin`; `-latin-ext` kommt bei Zeichen wie „ș" oder „ő"
dazu.
