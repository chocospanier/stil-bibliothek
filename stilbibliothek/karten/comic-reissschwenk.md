---
id: comic-reissschwenk
name: Comic-Reißschwenk
familie: zeichentrick
kurz: Ein Ensemble aus Pop-Manga-Figuren in Gelb, Orange und Schwarz mit Rasterpunkten und Strahlenkränzen, verbunden durch verwischte Reißschwenks und Durchflüge statt Schnitte.
kern: ["Gelb und Schwarz als Grundklang mit Rasterpunkten und Strahlenkranz", "Übergänge als Reißschwenk oder Zoom-Durchflug mit starker Bewegungsunschärfe", "Standbild-Illustrationen, die ständig langsam driften"]
energie: 3
format_quelle: "5:4"
laenge_s: [20, 40]
messung:
  shot_median_s: 1.47
  schnitte_pro_s: 0.4
  schnitte_verlauf: [0.3, 0.5, 0.4]
  bpm: 179
  schnitt_auf_beat: mittel
  lufs: -10.1
  helligkeit: 0.51
  kontrast: 0.31
  farbigkeit: 0.38
sollwerte:        # Ziel für den eigenen Render; messung beschreibt die Vorlage
  lufs: -14
schnittmuster_16tel: [14, 43, 80, 24, 43, 3, 16, 2, 57, 44, 44, 18, 17, 7, 14]
palette:
  gelb: "#EAD41C"
  tusche: "#100B07"
  creme: "#F4EBC0"
  orange: "#E18229"
  pink: "#F92665"
  haut: "#FAE3B6"
effekte: [wischer, zoom-durchflug, masken-wechsel, harter-schnitt, split-screen, pull-out, push-in, ebenen-parallaxe, bewegungsunschaerfe, halbton, strahlenkranz, comic-panel, anime-zeichnung, vignette, wort-auf-beat, handschrift, titelkarte, sprechstimme, stop-motion]
kamera: Jedes Standbild driftet langsam (meist Zug heraus, 3 bis 6 % je Sekunde); zwischen den Bildern reißt die Kamera mit voller Bewegungsunschärfe zur Seite oder fliegt durch eine Form ins nächste Bild.
ton: "Stark komprimierter Song (−10,1 LUFS, Lautheitsspanne nur 1,3 LU), gemessen 179 BPM, gefühlt eher halb so schnell; die eingeblendeten Wörter wirken wie Liedzeilen (Vermutung: Gesang)."
braucht: [illustrationen, nur-typo]
motor_aufwand: mittel
einsatz: [musikvideo, intro, ganzes-kurzvideo, trailer]
zweck: [musik-lyric, kinder, event-teaser]
branchen_passt: [kinder-familie, musik-kultur]
branchen_nie: [werkstatt-auto, handwerk, lebensmittel-feinkost, gesundheit, immobilien, finanzen]
abnahme:
  shot_median_s: [1.2, 1.8]
  schnitte_pro_s: [0.3, 0.5]
  helligkeit: [0.43, 0.58]
  farbigkeit: [0.30, 0.45]
  lufs: [-15, -13]   # Hausnorm −14 LUFS; den Wert der Vorlage nennt messung
# Würfel-Felder (`werkzeuge/karten_wuerfelfelder.py`, Familien-Standard)
creator: eingeschraenkt
creator_ohne: [split-screen, comic-panel, halbton]
spielraum:
  palette: nachbarn
  schrift: klasse
  blitzbild_bilder: [2, 4]
  stottern_wiederholungen: [2, 3]
  push_in_prozent: [3, 8]
  wackeln_faktor: [0.4, 1.0]
  korn: [0.0, 0.04]
  vignette: [0.0, 0.3]
  beat_versatz_16tel: [0, 1]
  textgroesse_prozent: [-10, 10]
  textlage: regel
  musik: bausteine
palettenrolle:
  grund: creme
  text: tusche
  akzent: gelb
  dunkel: tusche
  hell: creme
  licht: creme
quelle: Eigene Analyse einer öffentlichen Vorschau; nur der Look ist beschrieben, keine Motive, Texte oder Marken übernommen.
---

# Comic-Reißschwenk

Ein Musikvideo aus Comic-Standbildern, das sich wie eine Kamerafahrt durch ein Heft anfühlt. Jedes Bild driftet, dann reißt die Kamera verwischt zum nächsten. Die Energie kommt aus den Wischern und der lauten Gelb-Schwarz-Grafik, nicht aus dem Schnitttempo.

## Kern
- **Gelb und Schwarz mit Rasterpunkten:** Kräftiges Gelb, schwarze Tusche, Creme und Orange, dazu Rasterpunkte, Strahlenkränze und Farbspritzer. Pink und Flieder nur als kleine Akzente in Haaren und Make-up.
- **Wischer statt Schnitt:** Die meisten Bildwechsel sind Reißschwenks mit voller Bewegungsunschärfe oder Durchflüge durch eine Linsen- oder Kreisform. Gemessen werden darum nur 14 Schnitte in 35 Sekunden, obwohl etwa jede Sekunde ein neues Bild erscheint.
- **Driftende Standbilder:** Die Illustrationen stehen nie still; sie ziehen langsam heraus oder hinein, Figuren gehen seitlich vor einer Streifenwand. Das trägt das Bild zwischen den Wischern.

## Erkennung
- **Bild:** Pop-Manga-Illustrationen mit dicker schwarzer Kontur und flachen Farben: Gelb `#EAD41C`, Tusche `#100B07`, Creme `#F4EBC0`, Orange `#E18229`, Pink `#F92665`, Haut `#FAE3B6`. Hintergründe sind Muster: Strahlenkranz mit Rasterpunkten, Bildschirmwand aus gelben Kacheln, Farbspritzer mit Kreisornamenten, waagerechte Streifen in Gelb, Orange, Grün und Rot. Ein Bild ist ein reines gelbes Vollbild. Gemessen: Helligkeit 0,51, Kontrast 0,31, Farbigkeit 0,38 (hoch), 23 % fast schwarz. Bildrate 15 fps, wie bei Trickfilm auf Zweien.
- **Schnitt:** 14 erkannte Schnitte, Median 1,5 s, längste Einstellung 6,7 s, weil Wischer innerhalb eines Shots als Kamerabewegung zählen. Gefühlt wechselt das Bild alle 0,8 bis 2 Sekunden. Übergänge: Reißschwenk, Zoom-Durchflug durch Linsenform, Kreismaske, gelbes Vollbild als Pause, wenige harte Schnitte. Drei schräge Panels nebeneinander einmal als Bildaufteilung.
- **Ton:** −10,1 LUFS, Lautheitsspanne 1,3 LU, True Peak −2,0 dBFS: gleichmäßig laut, stark komprimiert. Tempo-Schätzung 179 BPM, wahrscheinlich Doppeltempo eines Stücks um 90.
- **Text:** Text als Comic-Lettering: Titel schräg in weißen Versalien mit kursivem Unterwort; große 3D-Wörter mit Gold- oder Orangeverlauf und Extrusion über den Figuren; ein riesiges angerautes Wort in Weiß über einem Sepia-Bild; pinke Pinsel-Handschrift quer über ein Gesicht; schwarze Sprechblase mit gelber Comic-Schrift.

## Bildtypen
| Bildtyp | Anteil | Komposition | Dauer typisch |
|---|---:|---|---|
| Titel auf Strahlenkranz | 8 % | Titel mittig, 40 % der Bildhöhe, leicht gedreht, gelb-schwarzer Strahlenkranz mit Rasterpunkten, Sterne in den Ecken | 1 bis 2 s |
| Figur halbnah vor Muster | 35 % | eine bis zwei Figuren, Kopf oben im Bild, 70 bis 100 % der Bildhöhe, Muster dahinter, oft leicht schräg | 1 bis 2 s |
| Gruppenbild | 15 % | drei bis fünf Figuren, von oben im Kreis liegend oder nebeneinander, Figuren je 30 bis 50 % der Bildhöhe | 1,5 bis 2 s |
| Gesicht nah | 10 % | Gesicht 60 bis 90 % der Bildhöhe, von unten oder in Kreisrahmen | 1 s |
| Wort-Bild | 15 % | 3D-Wort unten oder mittig, 25 bis 40 % der Bildhöhe, über Figuren | 0,5 bis 1,5 s |
| Seitlicher Gang vor Streifenwand | 10 % | zwei Figuren ganz, 85 % der Bildhöhe, gehen nach links, Streifen ziehen nach rechts | 1,5 bis 3 s |
| Gelbes Vollbild oder Überleitung | 7 % | reines Gelb, einmal mit kleiner drehender Scheibe in der Mitte, die heranfliegt | 0,5 bis 1 s |

## Dramaturgie
- **Hook (0 bis 3 s):** Titel weiß auf Schwarz, dann derselbe Titel auf gelbem Strahlenkranz, Reißschwenk hinaus.
- **Vorstellung (3 bis 10 s):** Figuren vor Bildschirmwand, drei schräge Panels mit je einer Figur, Durchflug durch eine Linsenform, Figur in Pose vor Pink, Paar vor Fernseher-Stapeln, Gesicht von unten.
- **Atem (11 bis 13 s):** gelbes Vollbild, Gruppe von oben im Kreis mit Liedzeile, gelbes Bild mit heranfliegender Scheibe.
- **Refrain (14 bis 23 s):** Gruppenbild, Reißschwenk in ein großes 3D-Wort, Figuren mit Spritzer und Wort, Gesichter in Kreisrahmen, Handschrift über Gesicht, Kuss-Paar mit Punkten.
- **Schlag (23 s):** riesiges angerautes Wort über Sepia.
- **Ausklang (24 bis 35 s):** Figur mit Fingerpistolen, Nahaufnahme, Gitarren- und Schrei-Bild mit Blitz, Figur mit Sprechblase, dann zwei Paare gehen vor der Streifenwand vorbei, Wischer, Schwarz.

## Schnittmuster
Bauplan für 19 s in Sekunden (die Karte verlangt 20 bis 40 s: für ein fertiges Stück um mindestens einen Takt verlängern; der Stil schneidet nicht auf Sechzehntel, sondern wechselt ungefähr jede Sekunde mit einem Wischer). Wechsel auf die Taktanfänge eines Stücks um 90 BPM legen (ein Takt 2,67 s, ein halber 1,33 s).

| Slot | Sekunden | Bildtyp | Übergang | Ton |
|---|---|---|---|---|
| 1 | 0,0-1,0 | Titel weiß auf Schwarz, schräg | hart | Intro-Hit |
| 2 | 1,0-2,7 | Titel auf gelbem Strahlenkranz, Sterne drehen | hart | Beat setzt ein |
| 3 | 2,7-4,0 | Figuren vor Bildschirmwand | Reißschwenk | Whoosh |
| 4 | 4,0-5,3 | drei schräge Panels mit je einer Figur | Reißschwenk | Beat |
| 5 | 5,3-5,8 | Durchflug durch Linsenform | Zoom-Durchflug | Riser |
| 6 | 5,8-7,5 | Figur in Pose vor Pink und Rasterpunkten | hart | Gesang |
| 7 | 7,5-8,5 | Paar vor Gerätestapel, Zug heraus | Reißschwenk | Beat |
| 8 | 8,5-9,0 | gelbes Vollbild | hart | Akzent |
| 9 | 9,0-10,8 | Gruppe von oben im Kreis, Liedzeile quer | hart | Refrain-Zeile |
| 10 | 10,8-11,5 | Gelb mit drehender Scheibe, die heranfliegt | Zoom-Durchflug | Scratch |
| 11 | 11,5-12,5 | großes 3D-Wort über Tanzpaar | Reißschwenk | Wort |
| 12 | 12,5-13,8 | Figuren mit Spritzer, Wort halb hinter ihnen | hart | Beat |
| 13 | 13,8-15,0 | Gesicht im Kreisrahmen, Handschrift quer | Kreismaske | Gesang |
| 14 | 15,0-16,0 | riesiges angerautes Wort über Sepia | hart | Ruf |
| 15 | 16,0-17,0 | Figur mit Sprechblase | Reißschwenk | Beat |
| 16 | 17,0-18,5 | zwei Figuren gehen vor Streifenwand, Reißschwenk hinaus | Reißschwenk | Outro |
| 17 | 18,5-19,0 | Schwarz | Blende | Stopp |

## Rezept für einen Code-Motor
- **Grund:** Musterflächen aus Code: Strahlenkranz (16 bis 24 Keile aus der Mitte, abwechselnd `#EAD41C` und `#100B07`, dunkle Keile mit Rasterpunkten in Gelb, Punktabstand 1,2 % der Bildhöhe, langsame Drehung 6° je Sekunde); Rasterpunkt-Flächen in Pink oder Orange; Streifenwand (waagerechte Bänder 1 bis 6 % der Bildhöhe in Gelb, Orange, Grün, Rot, Creme, mit Schlagschatten der Figuren); Farbspritzer als Maske aus Rauschen.
- **Bildbehandlung:** Illustrationen mit dicker schwarzer Kontur (2 bis 3 px bei 1080 px Höhe). Schattenflächen mit Halbton überziehen: Punktraster mit 0,8 % der Bildhöhe Abstand, `multiply`, 40 % Deckung. Ausgabe mit 15 fps (bei 30 fps jedes Bild doppeln), damit es nach Trickfilm aussieht.
- **Bausteine:** Reißschwenk (altes Bild schiebt sich in fünf Frames um 120 % der Breite hinaus, neues kommt aus derselben Richtung; Richtungsunschärfe 8 bis 15 % der Bildbreite, Ease-in-out); Zoom-Durchflug (Skala 1 → 3 in sechs Frames mit radialer Unschärfe, in der Mitte öffnet sich eine Linsenform mit abgerundeten Ecken, in der das nächste Bild schon läuft, weiße Lichtstreifen an den Kanten); Kreisrahmen (Kreis 90 % der Bildhöhe mit 1,5 % breitem schwarzem Ring); Panel-Teilung (drei Felder, Trennlinien 8° schräg, 1 % weiß, außen 0,5 % schwarz); Sprechblase (Ellipse, schwarz, 0,6 % heller Rand, gelbe Schrift); gelbes Vollbild als Atem.
- **Typografie:** 3D-Comic-Wort in fetter Comic-Schrift (frei lizenziert zum Beispiel Bangers oder Luckiest Guy), 25 bis 40 % der Bildhöhe, Verlauf Gelb nach Orange, Extrusion aus acht versetzten Kopien nach unten, schwarze Kontur 1 %. Riesiges Ruf-Wort in schmaler fetter Grotesk (zum Beispiel Bebas Neue), 45 % der Bildhöhe, weiß mit Kratz-Maske. Handschrift in Pink (zum Beispiel Caveat Brush), 15 % der Bildhöhe. Titel kursiv und schräg, zweizeilig.
- **Bewegung:** Jedes Standbild driftet (Zug heraus 3 bis 6 % je Sekunde, linear). Wechsel alle 0,8 bis 2 s, auf Takt- oder Halbtakt-Anfänge. Gang vor der Streifenwand als Parallaxe: Figuren 2 % der Breite je Sekunde nach links, Streifen 8 % nach rechts.
- **Formate:** Quelle fast quadratisch (5:4). In 9:16 Figuren auf 70 % der Bildhöhe, Muster füllt oben und unten; Reißschwenks senkrecht statt waagerecht; Panels als drei Streifen übereinander. In 16:9 Strahlenkranz und Streifenwand füllen die Seiten, Gruppenbilder werden breiter.
- **Neue Kennungen:** `neu:bildrate-15`: Ausgabe mit 15 Bildern je Sekunde, wie Trickfilm auf Zweien.

## Material
- **Bilder (Figur):** `[subject] as a retro pop manga illustration, bold black ink outlines, flat yellow orange and cream colors, halftone dot shading, sunburst background with paint splatter and circle ornaments, playful confident pose, 1970s funk album art`
- **Bilder (Gruppe):** `group of [subject] lying in a circle seen from directly above, retro pop manga style, thick outlines, flat colors, yellow wood floor, halftone shadows`
- **Musik:** `Upbeat retro funk rock, 90 BPM with double-time hi-hats, slap bass, brass stabs, wah guitar, catchy group shouts, heavily compressed, bright intro hit at zero seconds, groove from one second, breakdown at eight point five seconds, chorus lift at eleven seconds, big shout at fifteen seconds, outro from seventeen seconds, ending at nineteen seconds`
- **Geräusche:** Whoosh zu jedem Reißschwenk, Plattenkratzer beim Durchflug, kurzer Comic-Pop beim Wort; 10 bis 14 dB unter der Musik.

## Regler
- Wechseltakt: 0,7 bis 2,5 s je Bild.
- Grundfarbe: Gelb ist der Kern; Pink oder Türkis als Grundklang geht, solange Tusche und Rasterpunkte bleiben.
- Anteil Wort-Bilder: 10 bis 20 %.
- Harte Schnitte statt Wischer an zwei, drei Stellen setzen Akzente.
- 15 fps oder 12 fps; 24 fps nimmt dem Stil den Trickfilm-Charakter.

## Abnahme
- Render mit `video_schauen.py` messen: Werte aus `abnahme` treffen; erwartet sind wenige erkannte Schnitte, weil Wischer als Bewegung zählen.
- Standbild-Prüfung: Gelb dominiert in mindestens jedem zweiten Bild; Rasterpunkte sichtbar; Konturen schwarz und kräftig.
- Streifen bei 12 fps: jeder Wischer zeigt mindestens zwei Frames reine Unschärfe; kein Standbild steht ohne Drift.

## Fallen
- Wischer ohne echte Richtungsunschärfe wirken wie Schieben in einer Präsentation → Unschärfe mindestens 8 % der Bildbreite.
- Zu viele Farben pro Bild machen den Gelb-Schwarz-Klang kaputt → höchstens zwei Zusatzfarben je Bild.
- Glatte 3D-Optik mischt sich nicht mit den Zeichnungen → alles als Illustration mit Kontur.
- Wörter mit Gesang abgleichen, sonst wirken sie zufällig → nur auf betonte Silben.
- Drift und Wischer in dieselbe Richtung ohne Pause → Seekrankheit; Richtungen abwechseln, gelbe Vollbilder als Ruhepunkt.
- Erlebt beim Bau (16.10.2026): Papierkorn multipliziert auf Gelb macht das Gelb oliv → Korn auf fast reinem Weiß, Deckung 35 %, Vignette höchstens 12 %.
- Ein Reißschwenk ist fünf deutlich verschiedene Bilder bei 15 fps; `video_schauen.py` zählt jedes davon als Schnitt (75 statt 19 Wechsel, Median 0,07 s) → Shotlänge und Schnittdichte aus dem Bauplan angeben, gemessen nur die harten Schnitte (Sprünge über Stärke 30) vergleichen.
- Linse des Durchflugs, die klein aufgeht, sitzt auf dem Mund der alten Figur und liest sich wie ein offener Mund → Linse mit 55 % Bildbreite beginnen, Mitte auf das nächste Hauptmotiv.
- 3D-Wörter mit Tiefe ragen bei Mitte y 1440 in die unteren 15 % → Mitte bei 1340 bis 1370, Breite höchstens 770 px (Knopfspalte rechts).
- Musik-Prompt mit Breakdown und Schlussakkord bei bestimmten Sekunden wird nicht befolgt (durchgehender Groove, Schlussschlag auf einem Taktanfang) → Stopp, Stille und Wiedereinsatz selbst schneiden; den Take während der Stille stumm weiterlaufen lassen, dann sitzt der Wiedereinsatz von selbst auf dem Takt.
- LTX 2.5 macht aus einer hellen Comic-Werkstatt eine dunkle, weich ausgeleuchtete Nachtszene (3D-Licht) → für diesen Stil nur Clips nehmen, die den flachen Strich halten (Bildschirmwand mit Flackern ging), sonst das Standbild mit Drift.
- Erlebt in der Prüfrunde: CSS `clipPath: circle()` für die Kreismaske zeichnete in Remotion zwei Doppelbilder lang einen Ring auf dem Gesicht, dann einen eckigen Kasten und eine graue Fläche über die volle Breite → Maske als `mask-image: radial-gradient(...)`, Kreis erst ab 300 px Radius, Strich wächst mit (höchstens 29 px), jedes Bild des Übergangs einzeln ansehen.
- Schlagbild als Standbild (Finger liegt schon auf dem Knopf) trägt nicht → Hand und Schalter getrennt aus dem Bildmodell (Hand auf Weiß per Flutfüllung freigestellt), Hand fährt in vier Bildern an, drückt auf dem Klick-Bild, zieht zurück, damit der umgeklappte Hebel zu sehen ist; Etikett, Hebel und Klick-Ton auf dasselbe Bild.
- Erlebt beim Motorbau (31.10.2026): Bei doppelten Bildern (30 fps) misst die Schnitterkennung (scdet, Wert = kleiner von Bilddifferenz und Sprung der Bilddifferenz) jedes Wischerbild als Schnitt, weil davor immer ein Nullbild steht → Ausgabe echt mit 15 fps; Reißschwenk mit vier Vorbildern und langsam steigender Unschärfe (Sinus hoch 2 bis zur Mitte), dann zählt er meist nicht.
- Die Abnahme schwankt um einzelne Schwellenwerte 10 bis 11: ein Wort, das genau auf dem Landebild eines Durchflugs aufschlägt, macht einen Schnitt mehr → den Bildplan mit kurzen harten Paaren (Gelb, Liedzeile, Scheibe) bauen, damit der Median nicht an nur einem Wischer hängt.
- Ein Haus mit dunklem Grund und goldener Schrift kehrt die Karte um (Creme wird Schwarz, Tusche wird Gold), die Probe sagt Helligkeit 0,70 voraus und fällt zurück → für diese Karte nur Häuser mit hellem Grund und dunkler Schriftfarbe.
- Neues Bild in der Linse kleiner als 1 skaliert zeigt im Durchflug ein Rechteck mit geraden Kanten → das neue Bild in der Linse von 1,12 auf 1,0 ziehen, nie darunter.
- Kachelwand mit Rand auf ganzen Kacheln hinterlässt am Bildrand eine schwarze Fuge (Vorprüfung rand_streifen rot) → Raster um eine halbe Kachel versetzen und über den Rand laufen lassen.
- Ein Strahlenkranz hinter dem Wort dreht weiter, während man liest → der Kranz dreht langsam (6° je Sekunde) und pulst nie, das Wort davor steht still.
