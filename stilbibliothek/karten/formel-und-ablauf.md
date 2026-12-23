---
id: formel-und-ablauf
name: Formel und Ablauf
familie: erklaerstimme
kurz: "Eine Formel entsteht aus dem Bild: Der Pfeil wird zum Formelzeichen, der Würfel zur Dichte, der Tropfen zum Volumen; heller Papiergrund, saubere Schrift, die Szene darunter läuft weiter."
kern: ["kein Formelteil erscheint ohne Herkunft aus dem gezeigten Ding", "gleiche Farbe für dieselbe Größe in Bild und Formel", "die Szene unter der Formel steht nie still"]
energie: 2
format_quelle: "9:16"
laenge_s: [10, 40]
bauweg: handbau
stueck: formel-und-ablauf        # fertiges Stück mit Quelltext: starter/stuecke/formel-und-ablauf/
messung:        # am eigenen Beispiel gemessen, Schnitterkennung sieht die weichen Wechsel nicht
  shot_median_s: 11.67
  schnitte_pro_s: 0.0
  schnitte_verlauf: [0.0, 0.0, 0.0]
  schnitt_auf_beat: niedrig
  lufs: stumm gemessen
  helligkeit: 0.54
  kontrast: 0.253
  farbigkeit: 0.275
sollwerte:        # Ziel für den eigenen Render; messung beschreibt das Beispiel
  lufs: -14
schnittmuster_16tel: [15, 18, 4, 15, 23, 19]
palette:
  grund: "#F3ECDD"
  text: "#1F2A2B"
  akzent: "#C2471F"
  wasser: "#2F6C79"
  oel: "#DBA52B"
  tief: "#173F4B"
effekte: [schaubild, formwandel, titelkarte, partikel, kamera-steht, neu:formel-aus-ding, neu:kraftpfeil]
kamera: "Steht. Bewegung kommt aus der Szene und aus Teilen, die vom Ding in die Formel wandern."
ton: "Erzählstimme mit einem Satz je Schritt, leises Bett; ein kleiner Klang, wenn ein Formelteil ankommt."
braucht: [nur-typo]
motor_aufwand: mittel
einsatz: [ganzes-kurzvideo]
zweck: [erklaeren, wissen]
branchen_passt: [bildung, technik]
branchen_nie: [mode-beauty, gastro]
abnahme:
  shot_median_s: [5, 45]
  schnitte_pro_s: [0.0, 0.2]
  helligkeit: [0.42, 0.66]
  farbigkeit: [0.16, 0.40]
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
  dunkel: tief
  hell: grund
  licht: grund
quelle: Eigener Entwurf mit eigenem Quelltext; keine Vorlage, keine Motive, Texte oder Marken übernommen.
---

# Formel und Ablauf

Die Formel ist hier das Ergebnis, nicht der Anfang. Man sieht zuerst das Ding, dann löst sich daraus Zeichen für Zeichen die Gleichung. Wer die Zeichen nicht kennt, versteht trotzdem, wofür sie stehen.

## Kern
- Kein Formelteil erscheint ohne Herkunft aus dem gezeigten Ding.
- Gleiche Farbe für dieselbe Größe in Bild und Formel.
- Die Szene unter der Formel steht nie still.

Wer diese drei trifft, ist zu 80 % da; alles andere sind Regler.

## Erkennung
- **Bild:** oben Papiergrund für Text und Formel, unten die Szene in zwei bis drei klaren Farben mit leisen Lichtbändern; Pfeile im echten Verhältnis.
- **Schnitt:** keiner, alles wächst oder wandert.
- **Ton:** Erzählstimme mit einem Satz je Schritt, leises Bett; ein kleiner Klang, wenn ein Formelteil ankommt.
- **Text:** Instrument Sans für Sätze, Literata kursiv für Formelzeichen, Indizes in der Farbe des Stoffs.

## Bildtypen
| Bildtyp | Anteil | Komposition | Dauer typisch |
|---|---:|---|---|
| Frage über der Szene | 16 % | zwei Zeilen Text, Ding groß in der Mitte | 1,9 s |
| Vergleich in Mengen | 24 % | zwei gleich große Würfel, abzählbare Punkte | 2,8 s |
| Formel entsteht | 40 % | Teile wandern aus der Szene in die Zeile | 4 bis 5 s |
| Antwort | 20 % | gekürzte Zeile und ein Satz | 2 bis 2,5 s |

## Dramaturgie
Frage als Titelbild, dann der Vergleich, den man abzählen kann. Pfeil und Würfel wandern in die erste Zeile, die zweite folgt, beide stehen zusammen. Was gleich ist, geht weg, übrig bleibt die Antwort.

## Schnittmuster
Bei 120 BPM in Sechzehnteln (ein Schlag = vier Sechzehntel); das Beispiel dauert 11,7 s.

| Slot | Sechzehntel | Bildtyp | Übergang | Ton |
|---|---|---|---|---|
| 1 | 15 | Frage | Würfel lösen sich | Bett ab Bild 1 |
| 2 | 18 | Vergleich | läuft durch | zwei Klicks |
| 3 | 4 | Pfeil wächst | läuft durch | Wisch |
| 4 | 15 | erste Zeile | Teile wandern | ein Klang je Teil |
| 5 | 23 | zweite Zeile | steht 2 s | ruhig |
| 6 | 19 | Antwort | Ende | heller Schluss |

## Rezept für einen Code-Motor
Das fertige Stück liegt mit Quelltext bei: `starter/stuecke/formel-und-ablauf/`, Anleitung in der `LIESMICH.md` dort. Ordner unter eigenem Namen kopieren, Beispiel zuerst unverändert rechnen, dann Text und Inhalt ganz ersetzen. Ein Zug des Würfels nennt den Ordner in `stil.json` unter `stueck`; die gewürfelte Palette trägst du von Hand in die Farbtabelle der Kopie ein. Gerechnet wird über das Startskript des Stücks, nicht über `npm run render`.

- **Formelsatz:** Schrift aus der Datei, nie die Standardschrift des Programms.
- **Verwandeln:** nur gleichartige Formen ineinander; wird ein Ding zum Zeichen, wandert eine Kopie hin und geht im Zeichen auf.
- **Takt:** ein Bildzähler für alle Bewegungen, damit an Abschnittsgrenzen kein Bild verloren geht.
- **Mengen:** Punkte und Pfeile im echten Verhältnis zeichnen.

## Material
Keins außer Code und zwei freien Schriften. Jede Zahl mit Quelle. Musik: „curious minimal piano and soft pulse, 100 BPM, clean, instrumental“.

## Regler
Thema, Formel, Zahl der Schritte, Farben je Größe. Fest bleiben die Herkunft jedes Zeichens und die Standzeit der fertigen Zeilen.

## Abnahme
Zielwerte aus `abnahme`, gemessen am eigenen Beispiel (stumm). Helligkeit und Farbigkeit hängen an der Palette: Wer die Farben tauscht, urteilt mit dem Auge. Am Standbild: Bild 0 trägt als Titelbild allein, kein Text in den unteren 15 %, drei zufällige Bilder zeigen alle drei Kern-Merkmale.

## Fallen
- Ding verwandelt sich über seinen Umriss in einen Buchstaben → zerfällt in Brocken; wandern lassen und aufgehen.
- Kopien fahren durch eine andere Zeile → unterwegs stehen Buchstaben doppelt; am eigenen Platz von links nach rechts erscheinen lassen.
- Vergleich ist zu kurz → zwei Zeilen stehen fertig mindestens 2 s nebeneinander.
- Leerzeichen im Pfad → der Formelsatz bricht ab; das Startskript weicht aus, sonst `STUECK_ARBEIT` setzen.
- Hochzahl fehlt im Bild → die Schrift hat kein ³, als hochgestellte 3 setzen.
