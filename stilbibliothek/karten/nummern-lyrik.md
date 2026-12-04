---
id: nummern-lyrik
name: Nummern-Lyrik
familie: kinetik-typo
kurz: Liedzeilen als riesige 3D- und Grotesk-Typo über Fotos, nummerierte Kapitel auf satten Farbfeldern, Schallplatten, Chatblasen und Kalender-Widgets, alles in schnellen Schwenks und Drehungen auf einem sehr lauten Rap-Beat.
kern: [jedes gesungene Wort wird Bild als große Typo neben einem Fotoausschnitt, nummerierte Kapitel je mit eigener satter Farbfläche, Dreh- und Wischbewegungen mit starker Unschärfe zwischen den Zeilen]
energie: 5
format_quelle: "16:9"
laenge_s: [12, 20]
messung:
  shot_median_s: 0.42
  schnitte_pro_s: 2.3
  schnitte_verlauf: [3.0, 2.8, 1.0]
  bpm: 102
  schnitt_auf_beat: mittel
  lufs: -7.0
  helligkeit: 0.29
  kontrast: 0.19
  farbigkeit: 0.11
sollwerte:        # Ziel für den eigenen Render; messung beschreibt die Vorlage
  lufs: -14
schnittmuster_16tel: [9, 5, 3, 1, 2, 2, 3, 5, 1, 5, 5, 6, 2, 1, 2, 1, 3, 1, 1, 2, 1, 3, 1, 5, 1, 10, 5, 7, 3, 3, 1, 21]
palette:
  grund_schwarz: "#070607"
  papierweiss: "#ECE3DF"
  pflaume: "#5D103F"
  nachtblau: "#374C7C"
  senf: "#B57016"
  oliv: "#8B905A"
  rost: "#A34735"
  rosa_foto: "#C890A0"
effekte: [harter-schnitt, wischer, zoom-durchflug, masken-wechsel, bild-im-bild, freisteller, bewegungsunschaerfe, wort-auf-beat, zahl-walze, kritzel, ebenen-parallaxe, beat-getrieben, sprechstimme, ui-attrappe, 3d-schrift]
kamera: Virtuelle Kamera fliegt durch flache Ebenen mit Drehungen um die Bildmitte, schnellen Schwenks mit Unschärfe und Durchflug in 3D-Buchstaben; Fotos selbst stehen.
ton: Rap-Song mit Stimme, extrem laut gemastert (−7 LUFS, 1,3 LU), 81 % der Energie unter 80 Hz, harter Abbruch bei 16,5 s. Eigenes Master bei −14 LUFS; laut wirkt der Stil durch Dichte und kurzen Abstand der Schläge, die Lautheit der Vorlage steht unter messung.
braucht: [fotos-figur, nur-typo, illustrationen]
motor_aufwand: mittel
einsatz: [musikvideo, trailer, hook]
zweck: [musik-lyric]
branchen_passt: [musik-kultur]
branchen_nie: [werkstatt-auto, handwerk, lebensmittel-feinkost, gastro, gesundheit, immobilien, finanzen]
abnahme:
  shot_median_s: [0.34, 0.50]
  schnitte_pro_s: [1.8, 2.8]
  helligkeit: [0.30, 0.48]
  farbigkeit: [0.09, 0.18]
  lufs: [-15, -13]
# Würfel-Felder (`werkzeuge/karten_wuerfelfelder.py`, Familien-Standard)
creator: eingeschraenkt
creator_ohne: [bild-im-bild, freisteller, ui-attrappe]
spielraum:
  palette: nachbarn
  schrift: klasse
  blitzbild_bilder: [2, 3]
  stottern_wiederholungen: [2, 2]
  push_in_prozent: [3, 8]
  wackeln_faktor: [0.4, 1.0]
  korn: [0.045, 0.075]
  vignette: [0.3, 0.5]
  beat_versatz_16tel: [0, 1]
  textgroesse_prozent: [-5, 5]
  textlage: regel
  musik: bausteine
palettenrolle:
  grund: grund_schwarz
  text: papierweiss
  akzent: pflaume
  dunkel: grund_schwarz
  hell: papierweiss
  licht: papierweiss
quelle: Eigene Analyse einer öffentlichen Vorschau; nur der Look ist beschrieben, keine Motive, Texte oder Marken übernommen.
---

# Nummern-Lyrik

Ein Lyric-Video, das wie ein durchgedrehtes Magazin-Layout aussieht: Jede Zeile des Songs wird eine riesige Schrift, daneben ein Fotoausschnitt, und die Kamera dreht, wischt und fliegt durch die Ebenen. Die Energie kommt aus der Synchronität von Wort und Bild und aus den ruckartigen Drehbewegungen, verstärkt durch einen extrem lauten Beat.

## Kern
- **Wort wird Bild:** Die gesungenen Wörter erscheinen groß (30 bis 60 % der Bildhöhe), als extrudierte 3D-Buchstaben, schmale Versalien, runde Grotesk mit Kontur oder handschriftlicher Zeile in einem Etikett. Ohne diese Wort-Synchronität bleibt eine Fotomontage.
- **Nummerierte Kapitel auf Farbe:** Riesige Ziffern 01, 02, 03, 04 auf je eigener satter Fläche (Nachtblau, Senf, Oliv, Rost, Pflaume), schräg durchs Bild geteilt, Fotos daneben. Das gibt dem schnellen Stück eine Ordnung.
- **Drehung und Wisch mit Unschärfe:** Übergänge sind Rotationen um die Bildmitte, schnelle Schwenks und Flüge durch Buchstaben, je mit kräftiger Bewegungsunschärfe über 2 bis 4 Bilder. Harte Schnitte allein wirken wie eine Diashow.

## Erkennung
- **Bild:** Fotos von jungen Personen in Pastellkleidung, Handyfoto-Look mit Blitz, oft freigestellt oder in schräge Felder gesetzt. Grafikelemente: Schallplatte mit Klangwelle und Wort im Bogen, Drehscheibe mit Ziffern 1 bis 3, Foto-Kacheln an einer schwarzen Linie, Barcode, Farbfelder, Chatblase in Blau, Kalender-Widget in Dunkelgrau, Papierflieger mit gestrichelter Flugbahn, ein Gegenstand im Durchflug. Viel Schwarz am Anfang (1,3 s) und Ende (ab 14 s), dazwischen hell. Gemessen: Helligkeit 0,29, Kontrast 0,19, Farbigkeit 0,11; ohne die schwarzen Ränder liegt die Helligkeit bei etwa 0,41 (aus der Sekundenkurve), die Farbigkeit vermutlich um 0,15. Die Vorschau ist sichtbar unscharf und in einem Bild ist eine Bildschirm-Taskleiste zu sehen: eine schlampige Bildschirmaufnahme, nicht der Stil.
- **Schnitt:** 32 Shots in 18 s, 29 kürzer als eine Sekunde, Median 0,42 s, entspricht drei Sechzehnteln bei 102 BPM. Die Mitte (7 bis 10 s) ist am dichtesten mit Einzel-Sechzehnteln. Übergänge: Drehung, Wischer, Durchflug durch 3D-Typo, Maske durch Buchstaben, harter Schnitt. Schnitt auf Beat mittel (37 % gegen 27 % Zufall).
- **Ton:** Rap mit Stimme (Whisper erkennt einzelne Zeilen), extrem laut (−7 LUFS, True Peak über 0 dBFS), fast nur Bass. Harter Stopp bei 16,5 s, danach Stille.
- **Text:** Hauptrolle. Liedzeilen ein bis drei Wörter je Bild; Ziffern als Kapitel; kleine Namenszeile wie ein Wasserzeichen; Wörter in Chatblase und Widget als Bildwitz; eine Schlusszeile in gesperrter Grotesk auf Schwarz, Wort für Wort.

## Bildtypen
| Bildtyp | Anteil | Komposition | Dauer typisch |
|---|---:|---|---|
| Zeile in 3D-Typo mit Foto | 20 % | extrudierte Buchstaben 50 bis 70 % hoch im Anschnitt links, Foto der Person rechts 80 % hoch, Zeile in schmaler Grotesk daneben | 2 bis 4 Sechzehntel |
| Zeile auf Farbband | 15 % | schräges Farbband (Pflaume) über 40 % der Höhe, Wort weiß in runder Grotesk 25 % hoch, Foto oben links | 2 bis 3 Sechzehntel |
| Kapitelziffer | 20 % | Ziffer 60 bis 90 % hoch weiß, Fläche in Kapitelfarbe, Foto oder Freisteller daneben, Zeile in Konturetikett unten | 1 bis 3 Sechzehntel |
| Foto-Kacheln an Linie | 7 % | vier bis sechs schräge Fotos an einer schwarzen Zickzacklinie, Drehscheibe mit Ziffern links, Barcode und Wort rechts unten | 3 bis 5 Sechzehntel |
| Schallplatte mit Wort | 5 % | Platte unten mittig 60 % der Breite, Wort im Bogen darüber, drei Fotos im Fächer dahinter | 5 Sechzehntel |
| Chatblase und Foto | 5 % | blaue Blase links 15 % hoch mit zwei Wörtern, Foto im Rahmen rechts, graue Antwort-Blase darunter | 5 Sechzehntel |
| 3D-Würfel mit Wörtern | 5 % | Würfel 80 % hoch, Wörter auf den Seiten, Kritzel-Striche, Wort-Muster im Hintergrund | 5 Sechzehntel |
| Plakatwort | 5 % | schmale Versalien 40 % hoch, ein Buchstabe als schräger Balken, Fläche Pflaume über Rost | 5 Sechzehntel |
| Durchflug | 8 % | Gegenstände, Buchstaben oder Fotos fliegen mit Unschärfe auf die Kamera zu | 1 bis 2 Sechzehntel |
| Widget und Schlusswort auf Schwarz | 10 % | Kalender-Widget mittig 15 % hoch, dann ein bis zwei Wörter in gesperrter Grotesk 4 % hoch | 6 bis 8 Sechzehntel |

## Dramaturgie
- **Hook (0 bis 2 s):** 1,3 s Schwarz (für eigene Stücke kürzen auf 0,3 s), dann ein Wort in einem dünnen Rahmen auf Weiß, Durchflug in die 3D-Typo.
- **Aufbau (2 bis 7 s):** 3D-Zeilen mit Fotos, Drehscheibe, Foto-Kacheln, Chatblase, Würfel, Schallplatte.
- **Verdichtung (7 bis 10,7 s):** Farbband, dann die Kapitel 01 bis 04 im Sechzehntel, jedes mit eigener Fläche.
- **Schlag (10,7 bis 12,3 s):** Plakatwort, dann eine Kritzelzeile mit Papierflieger über einer Collage.
- **Ausklang (12,3 bis 16,5 s):** Durchflug eines Gegenstands, Widget auf Schwarz, Schlusswörter einzeln, harter Stopp.

## Schnittmuster
Bauplan für 16 s bei 102 BPM (Sechzehntel 0,147 s, 109 Sechzehntel). Wortwechsel folgen dem Gesang; die Tabelle gibt das Raster, die Zeilen passen sich an die Silben an.

| Slot | Sechzehntel | Bildtyp | Übergang | Ton |
|---|---|---|---|---|
| 1 | 0-1 | Schwarz | keiner | Einzähler |
| 2 | 2-7 | Wort im dünnen Rahmen auf Weiß | hart | erste Zeile |
| 3 | 8-12 | Durchflug in 3D-Typo, Foto rechts | Zoom-Durchflug | Zeile |
| 4 | 13-15 | 3D-Typo mit Foto, Kamera kippt | Drehung | Zeile |
| 5 | 16-20 | Foto-Kacheln an Linie, Drehscheibe zählt | Wischer | Zeile |
| 6 | 21-25 | Chatblase und Foto | hart | Zeile |
| 7 | 26-31 | Würfel mit Wörtern | Drehung | Zeile |
| 8 | 32-37 | Schallplatte mit Wort | hart | Zeile |
| 9 | 38-42 | Zeile auf Farbband | Wischer | Zeile |
| 10 | 43-45 | Kapitel 01 auf Nachtblau | Drehung | Ziffer gesungen |
| 11 | 46-48 | Kapitel 02 auf Senf | hart | Zeile |
| 12 | 49-51 | Kapitel 03 auf Oliv | hart | Zeile |
| 13 | 52-54 | Kapitel 04 auf Rost | hart | Zeile |
| 14 | 55-61 | Plakatwort auf Pflaume | Drehung | Zeile |
| 15 | 62-72 | Kritzelzeile mit Papierflieger über Collage | hart | Zeile |
| 16 | 73-78 | Durchflug Gegenstand | Zoom-Durchflug | Zeile |
| 17 | 79-86 | Widget auf Schwarz | hart | Zeile |
| 18 | 87-108 | Schlusswörter einzeln auf Schwarz | hart | letzte Zeile, Stopp auf 108 |

## Rezept für einen Code-Motor
- **Grund:** Schwarz oder die Kapitelfarbe als Fläche; schräge Teilungen als Polygone (10 bis 20° geneigt).
- **Bildbehandlung:** Fotos hell mit Blitzlook, Sättigung +10 %, leicht weichgezeichnet; Freisteller ohne Rand. Kein Korn. Bewegungsunschärfe bei jeder Kamerabewegung (Remotion: mehrere Unterbilder mitteln oder WebGL-Richtungsunschärfe, Länge 3 bis 6 % der Breite).
- **Bausteine:** 3D-Typo als extrudierte Schrift (Three.js TextGeometry, Tiefe 15 % der Schrifthöhe, Seiten dunkelgrau, Front hellgrau), Drehscheibe (Ring mit drei Ziffernfeldern, dreht je Sechzehntel um 120°), Foto-Kacheln (schräge Rechtecke, weiße Rahmen 0,5 %, verbunden durch 0,3-%-Linie), Schallplatte (schwarzer Kreis mit Rillenverlauf, rotes Etikett, weiße Klangwelle), Chatblase (abgerundetes Rechteck #2F7BF6, weiße Schrift), Kalender-Widget (dunkelgraues Quadrat mit roter Wochentagszeile und großer Ziffer), Würfel mit Wörtern (CSS-3D), Papierflieger mit gestrichelter Bahn.
- **Typografie:** Drei Familien, frei lizenziert: schmale fette Versalien (Anton oder Oswald 700) für Plakatwörter, runde Grotesk (Nunito 800 oder Varela Round) für Bandwörter und Ziffern, kräftige Grotesk (Archivo Black) für 3D. Zeilen in Konturetikett: abgerundetes Rechteck mit 0,4 % Kontur in Kapitelfarbe, Text 6 % hoch. Schlusswörter Montserrat 600, Laufweite 0,15 em, 4 % hoch.
- **Bewegung:** Jede neue Zeile auf die Silbe des Gesangs, mindestens 1 Sechzehntel. Drehung: Kamera rollt 15 bis 30° um die Mitte in 3 Bildern, Ease-out. Wischer: Versatz 50 % der Breite in 3 Bildern. Durchflug: Skala 1 → 6 in 4 Bildern auf einen Buchstaben, dahinter das nächste Bild.
- **Formate:** Quelle 16:9. In 9:16 Wörter zweizeilig übereinander, Fotos oben, Typo unten, Kapitelziffern 50 % der Breite; Teilungen werden waagerecht schräg; Widget und Chatblase bleiben mittig.

## Material
- **Bilder:** `candid direct-flash snapshot of [subject] in pastel streetwear, plain background, early 2000s digital camera look, playful pose, sharp, isolated subject`
- **Musik:** `Hard-hitting pop-rap instrumental, 102 BPM, booming distorted 808 bass, crisp trap hi-hats, sparse plucked synth, 1.3-second intro of filtered noise, full beat from 1.3 seconds, extra-dense hi-hat rolls from 7 to 10.7 seconds, beat cut to bass only from 12.3 seconds, hard stop at 16.5 seconds, instrumental, no vocals`
- **Geräusche:** Whoosh bei jeder Drehung und jedem Wischer, Vinyl-Scratch bei der Schallplatte, Nachrichtenton bei der Chatblase, Papierrascheln beim Flieger; 10 bis 14 dB unter der Musik. Für eigene Lyric-Videos kommt der Gesang aus dem eigenen Song.

## Regler
- Anzahl der Kapitel: zwei bis sechs.
- Typo-Familien: zwei bis drei; mehr wirkt beliebig.
- Kapitelfarben: gedeckte, satte Töne; Neonfarben verschieben den Stil Richtung Glitch.
- Ohne Gesang: Statt Liedzeilen tragen Schlagwörter eines Themas die Typo (Nachrichten, Fakten), Kapitel werden Punkte einer Liste.

## Abnahme
- Render mit `video_schauen.py` messen, Zielwerte aus `abnahme`: Lautheit im Band −15 bis −13 LUFS, True Peak höchstens −1 dBTP (Mastern siehe Fallen).
- Standbild: ein Wort groß lesbar, ein Foto, höchstens eine Kapitelfarbe.
- 12-fps-Streifen: Wörter wechseln auf Silben, jede Drehung hat Unschärfe, Kapitelfolge in der richtigen Reihenfolge.

## Fallen
- Große Zahlen im Bild (Zähler, Countdown, Schlagzahl) nie auf 88, 18 oder 28 enden oder stehen lassen: in Deutschland bekannte Codes der rechten Szene. Endwert vorher festlegen und im Standbild prüfen.
- Bildschirmaufnahme statt Render → Unschärfe und sichtbare Taskleisten wie in der Vorlage. Immer direkt aus dem Motor rendern.
- Wörter zu früh oder zu spät → Lyric-Videos leben von der Silbe. Wortzeiten aus Whisper oder dem eigenen Song-Skript übernehmen.
- Spitzen wie die Vorlage über 0 dBFS gemastert → Verzerrung auf Handys. Master auf −14 LUFS, True Peak höchstens −1 dBTP; laut wirkt der Beat durch Dichte, nicht durch Pegel.
- Zu lange schwarze Strecken am Anfang und Ende → verlorene Zuschauer. Vorspann höchstens 0,3 s.
- Fremde Liedtexte → Urheberrecht. Nur eigene Songs oder lizenzierte Texte.
- Motor NummernLyrik: Ein Schatten als zweite graue Figur hinter der Person liest sich als Doppelgänger. Fotos ohne Schattenfigur.
- Collage-Kacheln stark gekippt legen die Figuren waagerecht (Lesart Liegen); höchstens 12 Grad. Schlusszeilen ohne Abschieds-Lesart (kein ENDE), lieber ein Alltagsanker.
- Archivo Black ist breit: mit rund 0,8 Schriftbreite je Zeichen rechnen, sonst fehlen Randbuchstaben.
- Drehübergang um die Bildmitte: die Ebene um 60 % überskalieren, sonst entstehen schwarze Ecken.
- Dichte Folge aus Kapitel, Durchflug, Rahmen und Collage bricht die Blitzregel, wenn helle und dunkle Gründe wechseln. Durchflug- und Collagegründe mittelhell.
- Wortmuster als Kachel mit einer Zeile setzt die Buchstabenstämme am linken Rand genau übereinander; die Creator-Vorprüfung meldet das als Randstreifen. Zeilen je Kachel versetzen.
- Durchflug durch eine Liedzeile, bevor sie gelesen ist → die Zeile erst stehen lassen, dann hindurchfliegen; nur Kapitelnummern dürfen schon im Anflug sein.
