---
id: studio-3d
name: Studio 3D
familie: oberflaeche
kurz: "Ein Telefon steht in einem warmen Studio auf spiegelndem Boden, die Kamera fährt heran, jede Zeile auf dem Bildschirm bleibt scharf; große dunkle Schrift steht hinter dem Gerät im Raum."
kern: ["echter Bildschirm auf einem gerechneten Gerät, kleine Schrift bleibt lesbar", "Unschärfe und weiche Schatten aus vielen gemittelten Einzelbildern statt aus einem Filter", "wenige große Wörter stehen im Raum, nicht auf dem Bild"]
energie: 2
format_quelle: "9:16"
laenge_s: [6, 15]
bauweg: handbau
stueck: studio-3d        # fertiges Stück mit Quelltext: starter/stuecke/studio-3d/
messung:        # am eigenen Beispiel gemessen, Schnitterkennung sieht die weichen Wechsel nicht
  shot_median_s: 9.0
  schnitte_pro_s: 0.0
  schnitte_verlauf: [0.0, 0.0, 0.0]
  schnitt_auf_beat: niedrig
  lufs: stumm gemessen
  helligkeit: 0.54
  kontrast: 0.184
  farbigkeit: 0.088
sollwerte:        # Ziel für den eigenen Render; messung beschreibt das Beispiel
  lufs: -14
schnittmuster_16tel: [19, 16, 15, 5, 17]
palette:
  grund: "#A39A8C"
  text: "#1B1815"
  akzent: "#E8B27A"
  rahmen: "#B9B2A8"
  hell: "#F2EEE6"
effekte: [3d-render, raum-typo, push-in, orbit, spiegelung, geringe-schaerfentiefe, bewegungsunschaerfe, ui-attrappe]
kamera: "Eine durchgehende Fahrt: weit, nah an den Bildschirm, wieder weit; das Gerät dreht sich dabei langsam mit, die Kamera kippt höchstens um 1 Grad."
ton: "Warmes, sauberes Bett, ein weicher Anschlag auf jeden Textwechsel, leises Wischen, wenn der Bildschirm rollt."
braucht: [3d]
motor_aufwand: mittel
einsatz: [ganzes-kurzvideo, produkt, intro]
zweck: [produktwerbung, marke-image, event-teaser]
branchen_passt: [technik, bildung, finanzen, handwerk]
branchen_nie: [gastro]
abnahme:
  shot_median_s: [5, 45]
  schnitte_pro_s: [0.0, 0.2]
  helligkeit: [0.42, 0.66]
  farbigkeit: [0.00, 0.21]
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
  dunkel: text
  hell: hell
  licht: hell
quelle: Eigener Entwurf mit eigenem Quelltext; keine Vorlage, keine Motive, Texte oder Marken übernommen.
---

# Studio 3D

So sieht ein App-Film aus, wenn er nicht nach Vorlage aussehen soll: ein ruhiger Raum, ein Gerät, gutes Licht. Der eigene Bildschirm ist der Held, alles andere nimmt sich zurück.

## Kern
- Echter Bildschirm auf einem gerechneten Gerät, kleine Schrift bleibt lesbar.
- Unschärfe und weiche Schatten aus vielen gemittelten Einzelbildern statt aus einem Filter.
- Wenige große Wörter stehen im Raum, nicht auf dem Bild.

Wer diese drei trifft, ist zu 80 % da; alles andere sind Regler.

## Erkennung
- **Bild:** Hohlkehle in Sandtönen, Lichtstreif am Horizont, langer weicher Schatten, Spiegelung nach unten auslaufend; das Gerät füllt 40 bis 70 % der Höhe.
- **Schnitt:** keiner, eine Fahrt.
- **Ton:** Warmes, sauberes Bett, ein weicher Anschlag auf jeden Textwechsel, leises Wischen, wenn der Bildschirm rollt.
- **Text:** Outfit 700, zwei Zeilen, fast schwarz auf Sand, im Raum über dem Gerät.

## Bildtypen
| Bildtyp | Anteil | Komposition | Dauer typisch |
|---|---:|---|---|
| Gerät im Raum | 27 % | Gerät unten, Text darüber, fertig ab Bild 0 | 2,1 bis 2,4 s |
| Nahfahrt | 38 % | Bildschirm groß, Inhalt rollt | 3 bis 3,5 s |
| Rückfahrt mit Schlusswort | 35 % | Gerät dreht sich, Text steht | 2,6 bis 3 s |

## Dramaturgie
Titelbild mit dem Versprechen, dann heran, bis man lesen kann, was die App tut. Zum Schluss zurück in den Raum, das Schlusswort steht mindestens 2,3 s.

## Schnittmuster
Bei 120 BPM in Sechzehnteln (ein Schlag = vier Sechzehntel); das Beispiel dauert 9,0 s.

| Slot | Sechzehntel | Bildtyp | Übergang | Ton |
|---|---|---|---|---|
| 1 | 19 | Gerät im Raum | Fahrt | Bett ab Bild 1 |
| 2 | 16 | Heranfahren | Fahrt | Anschlag auf den Text |
| 3 | 15 | Nahfahrt | Fahrt | Wischen |
| 4 | 5 | Rückfahrt | Fahrt | ruhig |
| 5 | 17 | Schlusswort | Ende | heller Anschlag |

## Rezept für einen Code-Motor
Das fertige Stück liegt mit Quelltext bei: `starter/stuecke/studio-3d/`, Anleitung in der `LIESMICH.md` dort. Ordner unter eigenem Namen kopieren, Beispiel zuerst unverändert rechnen, dann Text und Inhalt ganz ersetzen. Ein Zug des Würfels nennt den Ordner in `stil.json` unter `stueck`; die gewürfelte Palette trägst du von Hand in die Farbtabelle der Kopie ein. Gerechnet wird über das Startskript des Stücks, nicht über `npm run render`.

- **Mitteln:** 16 vollständige Bilder je Filmbild in linearem Licht, dazwischen wandern Zeit, Linse, Lampen und Bildpunkt ein kleines Stück.
- **Tonwertkurve:** einmal am Ende, nie je Einzelbild.
- **Bildschirm:** Foto mit mindestens 1000 Pixeln Breite, Texturstufe an die Zahl der Einzelbilder gekoppelt.
- **Wiederholbar:** gleiche Bildnummer, gleiches Bild; keine Uhr, kein Zufall.

## Material
Ein scharfes Bildschirmfoto der eigenen App oder Webseite, ohne Namen und Daten anderer Leute. Musik: „warm minimal electronic, soft plucks, 105 BPM, polished, instrumental“.

## Regler
Bildschirmfoto, Texte, Fahrt, Drehung, Farbe von Boden und Rahmen, Zahl der Einzelbilder. Fest bleiben ein Gerät und eine Fahrt.

## Abnahme
Zielwerte aus `abnahme`, gemessen am eigenen Beispiel (stumm). Helligkeit und Farbigkeit hängen an der Palette: Wer die Farben tauscht, urteilt mit dem Auge. Am Standbild: Bild 0 trägt als Titelbild allein, kein Text in den unteren 15 %, drei zufällige Bilder zeigen alle drei Kern-Merkmale.

## Fallen
- Doppelkanten in der Unschärfe → zu schneller Schwenk oder zu weite Blende für 16 Einzelbilder; ruhiger fahren oder 64 nehmen.
- Graue Lichter → die Tonwertkurve lief je Einzelbild statt am Ende.
- Kleine Schrift matschig → Foto unter 1000 Pixeln Breite.
- Chrome findet keine Grafikkarte → direkt am Rechner starten, nicht als Dienst oder über SSH.
- Echtes Produkt mit Etikett nachbauen → falsches Werkzeug; dafür das echte Foto und die Karte `produkt-buehne`.
