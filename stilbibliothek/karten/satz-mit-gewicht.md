---
id: satz-mit-gewicht
name: Satz mit Gewicht
familie: kinetik-typo
kurz: "Ein kurzer Satz in großer Serifenschrift, drei Einstellungen über einer dunklen Wasserfläche; Wörter sind nur dann weich, wenn sie schnell sind, eine leuchtende Form bleibt stehen und verwandelt sich am Ende."
kern: ["ein einziger kurzer Satz, groß gesetzt, höchstens drei Einstellungen", "Unschärfe nur in Laufrichtung und nur solange das Wort fliegt", "eine Form bleibt über alle Einstellungen stehen, nimmt Farbe an und verwandelt sich"]
energie: 2
format_quelle: "9:16"
laenge_s: [7, 12]
bauweg: handbau
stueck: satz-mit-gewicht        # fertiges Stück mit Quelltext: starter/stuecke/satz-mit-gewicht/
messung:        # am eigenen Beispiel gemessen, Schnitterkennung sieht die weichen Wechsel nicht
  shot_median_s: 8.1
  schnitte_pro_s: 0.0
  schnitte_verlauf: [0.0, 0.0, 0.0]
  schnitt_auf_beat: niedrig
  lufs: stumm gemessen
  helligkeit: 0.158
  kontrast: 0.176
  farbigkeit: 0.106
sollwerte:        # Ziel für den eigenen Render; messung beschreibt das Beispiel
  lufs: -14
schnittmuster_16tel: [16, 26, 39]
palette:
  grund: "#0D110A"
  text: "#FBF7EE"
  akzent: "#FFBE3C"
  licht: "#FFE9B0"
  tief: "#B5781A"
effekte: [wort-auf-beat, titelkarte, bewegungsunschaerfe, formwandel, spiegelung, glow, ein-akzent, partikel, push-in, filmkorn]
kamera: "Kamera steht, die Schrift kommt je Einstellung 3 % näher; ein Schub nach links zwischen Einstellung eins und zwei."
ton: "Leises Flächenbett, ein weicher Tropfenklang genau auf den Treffer, ein Lufthauch auf Schub und Verwandlung; ohne Stimme oder mit einer ruhigen Stimme, die den Satz spricht."
braucht: [nur-typo]
motor_aufwand: mittel
einsatz: [ganzes-kurzvideo, intro, hook]
zweck: [zitat, marke-image, stimmung]
branchen_passt: [bildung, musik-kultur, tourismus, lebensmittel-feinkost]
branchen_nie: [werkstatt-auto]
abnahme:
  shot_median_s: [5, 45]
  schnitte_pro_s: [0.0, 0.2]
  helligkeit: [0.04, 0.28]
  farbigkeit: [0.00, 0.23]
  lufs: [-15, -13]
creator: ja
spielraum:
  palette: nachbarn
  schrift: klasse
  blitzbild_bilder: [2, 2]
  stottern_wiederholungen: [2, 2]
  push_in_prozent: [2, 5]
  wackeln_faktor: [0.0, 0.0]
  korn: [0.0, 0.03]
  vignette: [0.0, 0.2]
  beat_versatz_16tel: [0, 0]
  textgroesse_prozent: [-8, 8]
  textlage: regel
  musik: bausteine
palettenrolle:
  grund: grund
  text: text
  akzent: akzent
  dunkel: grund
  hell: text
  licht: licht
quelle: Eigener Entwurf mit eigenem Quelltext; keine Vorlage, keine Motive, Texte oder Marken übernommen.
---

# Satz mit Gewicht

Der Satz ist das Bild. Er bekommt Platz, Licht und genau drei Auftritte. Dazwischen liegt eine Form, die nie verschwindet: Sie steht, wird gefärbt und wird am Ende zu dem, wovon der Satz spricht.

## Kern
- Ein einziger kurzer Satz, groß gesetzt, höchstens drei Einstellungen.
- Unschärfe nur in Laufrichtung und nur solange das Wort fliegt.
- Eine Form bleibt über alle Einstellungen stehen, nimmt Farbe an und verwandelt sich.

Wer diese drei trifft, ist zu 80 % da; alles andere sind Regler.

## Erkennung
- **Bild:** fast schwarzer, leicht grüner Grund, Wasserlinie bei rund 70 % der Höhe, darüber eine Scheibe von rund 28 % der Bildbreite mit weicher Spiegelung, feiner Staub, ein Lichtstreif von oben.
- **Schnitt:** kein harter Schnitt: ein Schub, bei dem beide Szenen im Bild sind, und eine Verwandlung der Form.
- **Ton:** Leises Flächenbett, ein weicher Tropfenklang genau auf den Treffer, ein Lufthauch auf Schub und Verwandlung; ohne Stimme oder mit einer ruhigen Stimme, die den Satz spricht.
- **Text:** Cormorant Garamond 600, das Schlüsselwort mehr als doppelt so groß wie die Zeile darüber, genau ein Wort je Einstellung in Gold.

## Bildtypen
| Bildtyp | Anteil | Komposition | Dauer typisch |
|---|---:|---|---|
| Titelbild mit großem Wort | 25 % | Wort oben, Scheibe in der Mitte, fertig ab Bild 0 | 1,6 s |
| Treffer | 30 % | Tropfen fällt durch das Wort, Wort und Scheibe werden golden | 2 s |
| Schlusszeile über der Flamme | 45 % | zwei Zeilen, kleine Zeile darunter, Form verwandelt | 3,5 bis 4 s |

## Dramaturgie
0 bis 1,6 s steht der erste Teil des Satzes als Titelbild. Schub, das zweite Wort steigt hinter der Scheibe hoch, bei 2,9 s trifft der Tropfen. Ab 4,2 s verwandelt sich die Scheibe, die Schlusszeile kommt Wort für Wort und steht mindestens 2,3 s.

## Schnittmuster
Bei 120 BPM in Sechzehnteln (ein Schlag = vier Sechzehntel); das Beispiel dauert 8,1 s.

| Slot | Sechzehntel | Bildtyp | Übergang | Ton |
|---|---|---|---|---|
| 1 | 16 | Titelbild | Schub nach links | Bett ab Bild 1 |
| 2 | 26 | Treffer | Verwandlung | Tropfen auf den Einschlag |
| 3 | 39 | Schlusszeile | Ende | Bett klingt hell aus |

## Rezept für einen Code-Motor
Das fertige Stück liegt mit Quelltext bei: `starter/stuecke/satz-mit-gewicht/`, Anleitung in der `LIESMICH.md` dort. Ordner unter eigenem Namen kopieren, Beispiel zuerst unverändert rechnen, dann Text und Inhalt ganz ersetzen. Ein Zug des Würfels nennt den Ordner in `stil.json` unter `stueck`; die gewürfelte Palette trägst du von Hand in die Farbtabelle der Kopie ein. Gerechnet wird über das Startskript des Stücks, nicht über `npm run render`.

- **Schrift:** jede Zeile ein eigener Kasten mit fester Grundlinie, Umbruch von Hand, Breite höchstens 930 von 1080 Pixeln.
- **Bewegung:** Federn ohne Überschwingen, Ort und Unschärfe aus derselben Funktion.
- **Unschärfe:** SVG-Filter mit zwei Werten, nur in Laufrichtung, unter 0,6 Pixel aus.
- **Verwandlung:** zwei geschlossene Pfade mit gleich vielen Kurven, Start oben, im Uhrzeigersinn.

## Material
Keins außer Schrift und Code. Musik: „sparse warm ambient pad, single soft water drop, 60 BPM, no drums, instrumental“. Eigene oder gemeinfreie Sätze; bei Zitaten Quelle in die kleine Zeile und nach `haus/fakten.md`.

## Regler
Satz, Zeiten, Farben, Stärke der Unschärfe (1 wie eine Kamera, 2,5 Standard, 5 deutlich Stil), Zielform der Verwandlung. Fest bleiben ein goldenes Wort je Einstellung und höchstens ein Schub in 10 Sekunden.

## Abnahme
Zielwerte aus `abnahme`, gemessen am eigenen Beispiel (stumm). Helligkeit und Farbigkeit hängen an der Palette: Wer die Farben tauscht, urteilt mit dem Auge. Am Standbild: Bild 0 trägt als Titelbild allein, kein Text in den unteren 15 %, drei zufällige Bilder zeigen alle drei Kern-Merkmale.

## Fallen
- Leerer Streifen in der Mitte des Schubs → beide Szenen gehören vom ersten bis zum letzten Bild des Übergangs ins Bild.
- Verwischtes Wort ist eckig abgeschnitten → der Filterkasten ist zu klein, in `Unschaerfe.tsx` vergrößern.
- Form überschlägt sich bei der Verwandlung → beide Pfade gleich viele Kurven, gleicher Startpunkt, gleiche Richtung.
- Heller Grund → die Unschärfe ist auf helle Schrift vor Dunkel gerechnet, auf Hell wirkt sie schmutzig.
- Gesperrte Schrift mit Leerzeichen gebaut → Wörter laufen zusammen; nur mit Buchstabenabstand sperren.
