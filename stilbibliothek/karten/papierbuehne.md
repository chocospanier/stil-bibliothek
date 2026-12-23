---
id: papierbuehne
name: Papierbühne
familie: scrapbook
kurz: "Bühne aus geschnittenen Papierlagen mit gedruckten Motiven, Faser, Schnittkante und warmen Schatten; Dinge wachsen und fallen auf Zweiern wie im Legetrick, zum Schluss breitet sich ein Papierkreis aus."
kern: ["sechs Papierlagen mit eigenem Schatten in der Farbe der Welt", "Bewegung auf Zweiern, bewegte Stücke wechseln leicht ihren Zuschnitt", "gedruckte große Motive in wenigen Farben, das untere Drittel gefüllt"]
energie: 2
format_quelle: "9:16"
laenge_s: [8, 20]
bauweg: handbau
stueck: papierbuehne        # fertiges Stück mit Quelltext: starter/stuecke/papierbuehne/
messung:        # am eigenen Beispiel gemessen, Schnitterkennung sieht die weichen Wechsel nicht
  shot_median_s: 9.6
  schnitte_pro_s: 0.0
  schnitte_verlauf: [0.0, 0.0, 0.0]
  schnitt_auf_beat: niedrig
  lufs: stumm gemessen
  helligkeit: 0.603
  kontrast: 0.174
  farbigkeit: 0.254
sollwerte:        # Ziel für den eigenen Render; messung beschreibt das Beispiel
  lufs: -14
schnittmuster_16tel: [17, 13, 11, 8, 28]
palette:
  grund: "#8FB0B8"
  text: "#3A2417"
  akzent: "#E8B44F"
  papier: "#F3E8D1"
  gruen: "#5F7D43"
  erde: "#D09261"
  reif: "#4A3350"
effekte: [papier, ausschnitt-kante, papierriss, klebeband-sticker, stop-motion, ebenen-parallaxe, vektor-kulisse, neu:papierkreis]
kamera: "Eine langsame Fahrt über alle sechs Lagen, jede verschiebt sich nach ihrer Tiefe; die Kamera läuft auf jedem Bild, die Figuren auf jedem zweiten."
ton: "Echte Papier- und Naturgeräusche: Hinlegen, Rascheln, ein satter kleiner Aufschlag; darunter höchstens ein leises akustisches Bett."
braucht: [illustrationen]
motor_aufwand: mittel
einsatz: [ganzes-kurzvideo, intro, uebergang]
zweck: [stimmung, geschichte, marke-image, kinder]
branchen_passt: [lebensmittel-feinkost, handwerk, kinder-familie, tourismus, gastro]
branchen_nie: [finanzen]
abnahme:
  shot_median_s: [5, 45]
  schnitte_pro_s: [0.0, 0.2]
  helligkeit: [0.48, 0.72]
  farbigkeit: [0.13, 0.37]
  lufs: [-15, -13]
creator: nein
creator_grund: Handarbeit über Material, Papierränder und Klebeband sind der Kern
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
  hell: papier
  licht: papier
quelle: Eigener Entwurf mit eigenem Quelltext; keine Vorlage, keine Motive, Texte oder Marken übernommen.
---

# Papierbühne

Alles sieht aus wie geschnitten, bedruckt und übereinandergelegt. Die Ruhe kommt aus den stehenden Lagen, das Leben aus wenigen Stücken, deren Kante bei jeder Pose ein bisschen anders ist.

## Kern
- Sechs Papierlagen mit eigenem Schatten in der Farbe der Welt.
- Bewegung auf Zweiern, bewegte Stücke wechseln leicht ihren Zuschnitt.
- Gedruckte große Motive in wenigen Farben, das untere Drittel gefüllt.

Wer diese drei trifft, ist zu 80 % da; alles andere sind Regler.

## Erkennung
- **Bild:** Himmel, Sonne, Hügel, Boden und Blätter im Vordergrund als eigene Lagen, sichtbare Faser, dunkle Schnittkante, Rissrand nur an Sonne und Kreis.
- **Schnitt:** keiner; der Papierkreis deckt am Ende die Bühne zu.
- **Ton:** Echte Papier- und Naturgeräusche: Hinlegen, Rascheln, ein satter kleiner Aufschlag; darunter höchstens ein leises akustisches Bett.
- **Text:** kräftige Serifenschrift auf einem Papierstreifen mit Klebeband, zwei bis vier Wörter, zum Schluss auf dem Kreis.

## Bildtypen
| Bildtyp | Anteil | Komposition | Dauer typisch |
|---|---:|---|---|
| Titelbild mit Streifen | 22 % | kurzer Zweig, Sonne, Streifen oben | 2,1 s |
| Wachsen | 22 % | Zweig und Blätter klappen im Takt auf | 2,1 s |
| Atempause und Fall | 20 % | ein Stück zittert, löst sich, fällt | 1,9 s |
| Kreis mit Schlusswort | 36 % | vier Ringe, Wort in der Mitte | 3,4 s |

## Dramaturgie
Titelbild fertig ab Bild 0, bei 0,5 s beginnt das Wachsen, eine kurze Atempause, dann fällt ein Stück beschleunigt. Der Aufschlag löst den Kreis aus, das Schlusswort steht bis zum Ende.

## Schnittmuster
Bei 120 BPM in Sechzehnteln (ein Schlag = vier Sechzehntel); das Beispiel dauert 9,6 s.

| Slot | Sechzehntel | Bildtyp | Übergang | Ton |
|---|---|---|---|---|
| 1 | 17 | Titelbild | Streifen klappt weg | Papier wird hingelegt |
| 2 | 13 | Wachsen | läuft durch | Rascheln |
| 3 | 11 | Atempause | läuft durch | fast still |
| 4 | 8 | Fall | Aufschlag | Treffer |
| 5 | 28 | Kreis | Ende | Rascheln, Bett klingt aus |

## Rezept für einen Code-Motor
Das fertige Stück liegt mit Quelltext bei: `starter/stuecke/papierbuehne/`, Anleitung in der `LIESMICH.md` dort. Ordner unter eigenem Namen kopieren, Beispiel zuerst unverändert rechnen, dann Text und Inhalt ganz ersetzen. Ein Zug des Würfels nennt den Ordner in `stil.json` unter `stueck`; die gewürfelte Palette trägst du von Hand in die Farbtabelle der Kopie ein. Gerechnet wird über das Startskript des Stücks, nicht über `npm run render`.

- **Stück Papier:** Umriss mit leichtem Zittern, Faser, Schnittkante, zwei Schatten (weit und nah) in der Farbe der Welt.
- **Takt:** 15 Posen je Sekunde bei 30 Bildern, Kamera auf jedem Bild.
- **Zuschnitt:** vier Fassungen je bewegtem Stück im Kreis; stehende Lagen bleiben ruhig.
- **Zufall:** nur aus einem benannten Generator, damit jedes Bild wiederholbar ist.

## Material
Keins außer Code; für den Ton eigene Aufnahmen von Papier. Musik: „gentle acoustic guitar and kalimba, handmade feel, 112 BPM, sparse, instrumental“.

## Regler
Motiv, Worte, Farben, Unruhe des Zuschnitts, Tiefe der Lagen, Schnitt oder Riss. Fest bleiben große Motive und drei bis fünf Farben je Stück.

## Abnahme
Zielwerte aus `abnahme`, gemessen am eigenen Beispiel (stumm). Helligkeit und Farbigkeit hängen an der Palette: Wer die Farben tauscht, urteilt mit dem Auge. Am Standbild: Bild 0 trägt als Titelbild allein, kein Text in den unteren 15 %, drei zufällige Bilder zeigen alle drei Kern-Merkmale.

## Fallen
- Flimmernder Film → Zufall oder Uhr im Code; nur der benannte Generator ist erlaubt.
- Alles zittert → nur bewegte Stücke wechseln den Zuschnitt, Himmel, Hügel und Boden nicht.
- Graue Schatten wirken wie Computergrafik → Schatten in der Farbe der Welt.
- Leeres unteres Drittel → Boden mit Furchen und große Blätter im Vordergrund.
- Gleichmäßiger Fall wirkt schwerelos → der Weg wächst mit dem Quadrat der Zeit.
- Handwerk-Prüfung meldet Ruckeln → gewollt, Bewegung liegt auf Zweiern; am Streifen ansehen.
