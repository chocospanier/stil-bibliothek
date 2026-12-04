---
id: flakon-ruhepuls
name: Flakon-Ruhepuls
familie: werbespot
kurz: Ein einzelnes Produkt in fast völliger Dunkelheit, Bühne für Bühne, jedes Bild länger als das vorige und jedes durch genau einen Weißblitz getrennt; fast die Hälfte der Laufzeit gehört der Schlusskarte.
kern: ["nur das Produkt, keine Menschen, in tiefem Schwarz mit einem warmen Leuchten", "Puls aus Bild und einem Sechzehntel Weißblitz mit wachsender Bildlänge", "lange stille Schlusskarte"]
energie: 2
format_quelle: "16:9"
laenge_s: [15, 22]
messung:
  shot_median_s: 0.67
  schnitte_pro_s: 0.9
  schnitte_verlauf: [1.22, 1.52, 0.0]
  bpm: 91
  schnitt_auf_beat: mittel
  lufs: -14.1
  helligkeit: 0.07
  kontrast: 0.12
  farbigkeit: 0.06
sollwerte:        # Ziel für den eigenen Render; messung beschreibt die Vorlage
  lufs: -14
schnittmuster_16tel: [4, 1, 7, 1, 9, 1, 11, 1, 11, 1, 8, 1, 3, 5, 1, 5, 6, 1, 48]
palette:
  grund: "#050102"
  glut: "#372825"
  rauch: "#72625C"
  blitz: "#B2B0B2"
  bernstein: "#B5651D"
  mond: "#D8DEE6"
effekte: [harter-schnitt, blitzbild, kamera-steht, push-in, geringe-schaerfentiefe, vignette, titelkarte, atem-vor-schlag]
kamera: Fast unbewegt; langsame Push-ins und Schärfeverlagerung auf dem Produkt, die Bühne um das Produkt wechselt, das Produkt bleibt mittig.
ton: Getragener Beat um 91 BPM mit großer Dynamik (Lautheitsspanne über 10 LU), ein Schlag je Weißblitz, langer Ausklang unter der Schlusskarte.
braucht: [produkt, footage-ort, nur-typo]
motor_aufwand: klein
einsatz: [produkt, ganzes-kurzvideo, intro]
zweck: [produktwerbung, marke-image]
branchen_passt: [mode-beauty, lebensmittel-feinkost]
branchen_nie: [werkstatt-auto, handwerk, kinder-familie, bildung, sport]
abnahme:
  shot_median_s: [0.54, 0.80]
  schnitte_pro_s: [0.7, 1.1]
  helligkeit: [0.05, 0.10]
  farbigkeit: [0.04, 0.08]
  lufs: [-15, -13]
# Würfel-Felder (`werkzeuge/karten_wuerfelfelder.py`, Familien-Standard)
creator: ja
spielraum:
  palette: akzent
  schrift: klasse
  blitzbild_bilder: [2, 4]
  stottern_wiederholungen: [2, 3]
  push_in_prozent: [2, 5]
  wackeln_faktor: [0.3, 0.7]
  korn: [0.045, 0.075]
  vignette: [0.3, 0.5]
  beat_versatz_16tel: [0, 1]
  textgroesse_prozent: [-10, 10]
  textlage: regel
  musik: bausteine
palettenrolle:
  grund: grund
  text: mond
  akzent: bernstein
  dunkel: grund
  hell: mond
  licht: blitz
quelle: Eigene Analyse einer öffentlichen Vorschau; nur der Look ist beschrieben, keine Motive, Texte oder Marken übernommen.
---

# Flakon-Ruhepuls

Ein Duftspot, der wie ein ruhiger Herzschlag atmet: Bild, Blitz, längeres Bild, Blitz, noch längeres Bild. Die Energie ist gering und gewollt kostbar; sie kommt aus der Dunkelheit, aus der das Produkt leuchtet, und aus dem regelmäßigen Blitz, der jedes neue Bild ankündigt.

## Kern
- **Nur das Produkt im Schwarz:** 83 % der Fläche sind fast schwarz, das Produkt steht mittig und leuchtet warm von innen. Keine Menschen, keine Hände. Sobald eine Person auftaucht, wird es ein Modespot (dafür siehe die Karte `bernstein-laufsteg`).
- **Wachsender Puls:** Jedes Produktbild ist länger als das vorige (vier, sieben, neun, elf Sechzehntel), dazwischen genau ein Sechzehntel Weißblitz. So verlangsamt sich der Spot von selbst, bis die Marke steht.
- **Lange Schlusskarte:** Die letzten 6 bis 8 s gehören dem Namen auf Schwarz. Diese Geduld ist der Luxus.

## Erkennung
- **Bild:** Helligkeit 0,07, Farbigkeit 0,06, Grundton fast Schwarz mit einem Hauch Rot `#050102`. Wärme nur im Produkt (Bernstein `#B5651D`) und in Glutflächen `#372825`. Bühnen: Bernsteinfläche mit fallendem Tropfen, Makro des gerändelten Deckels, Armaturenbrett nachts mit Stadtbokeh, Regen hinter Glas, Mond über unscharfen Stadtlichtern, nasse Fläche mit Neonstreifen. Weißblitze als grauweißer Verlauf `#B2B0B2` mit dunklen Ecken.
- **Schnitt:** 19 Shots in 19,7 s, Median 0,67 s. Muster: Bild, ein Sechzehntel Blitz, Bild, Blitz; Bildlängen 4, 7, 9, 11, 11, 8 Sechzehntel bei 91 BPM. Danach drei kürzere Bilder, dann die Schlusskarte mit 48 Sechzehnteln (7,9 s). Im letzten Drittel kein Schnitt mehr.
- **Ton:** −14,1 LUFS, Lautheitsspanne 10,4 LU: laut auf den Schlägen, dazwischen Raum, langer Ausklang.
- **Text:** zwei Rollen: Markenname in schmaler fetter Grotesk, weiß, 5 % der Bildhöhe, mittig über dem Produkt vor dem Mond; Produktzeile in dünner, gesperrter Grotesk, 2,5 % der Bildhöhe, quer über dem Etikett. Schlusskarte: Name grau, 4 % der Bildhöhe, mittig bei 62 % der Höhe, darunter eine winzige Rechtezeile.

## Bildtypen
| Bildtyp | Anteil | Komposition | Dauer typisch |
|---|---:|---|---|
| Produkt auf nächtlicher Bühne | 35 % | Produkt mittig, 30 bis 40 % der Bildhöhe, untere Hälfte, Bokeh oder Mond dahinter, Horizont bei 70 % der Höhe | 7 bis 11 Sechzehntel |
| Makro Deckel oder Etikett | 15 % | Detail füllt 60 bis 100 % der Höhe, Streiflicht, schwarzer Grund | 4 bis 7 Sechzehntel |
| Bernsteinfläche mit Tropfen | 10 % | Flüssigkeit als warmes Vollbild, Tropfen fällt mittig | 4 Sechzehntel |
| Weißblitz | 30 % der Schnitte | grauweißer radialer Verlauf, Ecken dunkler | 1 Sechzehntel |
| Produkt mit Text | 5 % | wie Bühne, Name darüber oder Produktzeile auf dem Etikett | 5 bis 6 Sechzehntel |
| Schlusskarte | 5 % der Shots, 40 % der Zeit | Schwarz, Name mittig, Rechtezeile darunter | 6 bis 8 s |

## Dramaturgie
- **Hook (0 bis 0,7 s):** warme Bernsteinfläche, ein Tropfen fällt.
- **Puls (0,7 bis 8,4 s):** Deckel-Makro, Blitz, Produkt im Auto, Blitz, Produkt hinter Regen, Blitz, Schwarz mit Atem, Blitz, Produkt vor Mond. Jedes Bild länger.
- **Name (8,4 bis 13,6 s):** Etikett-Makro, Produkt vor Neon, Name über dem Produkt, Produktzeile, letzter Mond.
- **Schluss (13,6 bis 19,7 s):** Schlusskarte, Ton klingt aus.

## Schnittmuster
Bauplan für 18 s bei 91 BPM (108 Sechzehntel zu je 0,165 s).

| Slot | Sechzehntel | Bildtyp | Übergang | Ton |
|---|---|---|---|---|
| 1 | 0-3 | Bernsteinfläche, Tropfen fällt | Start | tiefer Ton |
| 2 | 4 | Weißblitz | Blitzbild | Schlag 1 |
| 3 | 5-11 | Makro Deckel, Streiflicht wandert | hart | |
| 4 | 12 | Weißblitz | Blitzbild | Schlag 2 |
| 5 | 13-21 | Produkt auf Bühne 1 (Nacht, Bokeh) | hart | |
| 6 | 22 | Weißblitz | Blitzbild | Schlag 3 |
| 7 | 23-33 | Produkt auf Bühne 2 (Regen hinter Glas) | hart | |
| 8 | 34 | Weißblitz | Blitzbild | Schlag 4 |
| 9 | 35-45 | Schwarz, dann Produkt taucht vor dem Mond auf | hart | Atem |
| 10 | 46 | Weißblitz | Blitzbild | Schlag 5 |
| 11 | 47-54 | Produkt vor Mond, langsamer Push-in | hart | |
| 12 | 55 | Weißblitz | Blitzbild | |
| 13 | 56-58 | Etikett-Makro | hart | |
| 14 | 59-63 | Produkt vor Neonpfütze | hart | |
| 15 | 64 | Weißblitz | Blitzbild | letzter Schlag |
| 16 | 65-69 | Produkt vor Mond, Name erscheint darüber | hart | |
| 17 | 70-75 | Etikett groß, Produktzeile | hart | Ausklang beginnt |
| 18 | 76-107 | Schlusskarte | Blende 8 Bilder | Nachhall |

## Rezept für einen Code-Motor
- **Grund:** Schwarz `#050102`.
- **Bildbehandlung:** alles außer dem Produkt um 1 bis 1,5 Blenden abdunkeln, Schwarzpunkt satt, Sättigung −30 % außer im Bernsteinbereich (+10 %). Vignette 40 %, damit die Ränder im Schwarz verschwinden. Keine Körnung. Weißblitz: radialer Verlauf `#E2E2E2` in der Mitte zu `#8C8C8C` an den Ecken.
- **Bausteine:** Produktfoto oder Produktclip je Bühne, Bühnen-Hintergründe (Bokeh, Mond, Regen, Neonpfütze), Weißblitz, Markenname, Produktzeile, Schlusskarte.
- **Typografie:** Markenname in schmaler fetter Grotesk, zum Beispiel Oswald 600, Versalien, 5 % der Bildhöhe, Weiß. Produktzeile in dünner Grotesk, zum Beispiel Inter 300, Versalien, Sperrung 10 %, 2,5 % der Bildhöhe. Schlusskarte: Name `#8A8580`, 4 % der Höhe, bei 62 % der Bildhöhe, Rechtezeile 1 % der Höhe, 50 % Deckung.
- **Bewegung:** Bildlängen wachsen: 4, 7, 9, 11, 11 Sechzehntel, dann kürzer zum Namen hin. Push-in je Bild von 100 auf 104 % über die ganze Dauer, `linear`. Schärfeverlagerung im Makro über die halbe Shotlänge. Blitz genau ein Sechzehntel.
- **Formate:** 16:9 ist das Original. In 9:16 das Produkt mittig auf 40 % der Bildhöhe, Mond und Bokeh darüber, viel Schwarz oben und unten; Text unverändert mittig. Für 9:16 eher die Hochkant-Schwester `bernstein-laufsteg` prüfen, wenn Menschen dabei sind.

## Material
- **Bilder:** `luxury product shot of [subject] standing alone on a wet dark surface at night, warm amber glow from within, full moon behind, city lights bokeh, deep black surroundings, premium commercial photography, centered`
- **Bilder (Makro):** `extreme macro of [subject]'s textured metal cap and glass edge, single raking light, pure black background, high detail`
- **Musik:** `Minimal dark luxury score, 91 BPM, one deep cinematic boom on the first beat of every second bar, ticking hi-hat, low cello drone, distant piano notes; 0-0.7 s drone only, 0.7 s first boom, booms continue at growing distances, 10 s final boom, 10-18 s long reverb tail with piano notes fading, instrumental, no vocals`
- **Geräusche:** ein heller Glasklang auf dem Tropfen, ein leiser Blitz-Klick auf jedem Weißblitz, Regen hinter Glas; 15 bis 18 dB unter der Musik.

## Regler
- Bühnenzahl: drei bis sechs.
- Wachstum der Bildlänge: linear oder in Stufen; Hauptsache, der Puls verlangsamt sich.
- Blitzfarbe: grauweiß oder warmes Creme.
- Länge der Schlusskarte: 3 bis 8 s; für soziale Netzwerke eher 3 bis 4 s.

## Abnahme
- Render mit `video_schauen.py` messen: Helligkeit unter 0,10, Werte aus `abnahme` treffen; im letzten Drittel höchstens ein Schnitt.
- Standbild an drei Stellen: Produkt einzige warme Fläche, Ränder im Schwarz verloren.
- Streifen bei 12 fps: nach jedem Produktbild genau ein Blitz, Produktbilder werden länger.

## Fallen
- Zu helles Material → wirkt wie ein Shop-Foto. Bühne abdunkeln, nur das Produkt leuchten lassen.
- Blitz länger als ein Sechzehntel → wird zur Weißblende und bremst. Genau ein Sechzehntel.
- Schlusskarte mit Animation → stört die Ruhe. Einblenden und stehen lassen.
- Produkt wechselt die Position je Bühne → der Puls zerfällt. Produkt immer mittig, Bühne wechselt.
- Bei Lebensmitteln (Öl) keine Wirkversprechen in der Produktzeile, nur Name und Sorte.
- (erlebt beim Bau, 16.10.2026) Ein Sechzehntel bei 91 BPM sind 4,95 Bilder bei 30 fps: Blitz fest auf 5 Bilder setzen, sonst wechselt er zwischen 4 und 5.
- (16.10.2026) Z-Image hält dasselbe Produkt über Bühnen nur ungefähr (Kappe wechselt) und verliert es im Makro ganz; Makro als Ausschnitt aus dem Packshot bauen, für Gleichheit ein Referenz-Editiermodell mit kommerzieller Lizenz oder Freisteller.
- (16.10.2026) Bett rund 6 dB unter den Schlägen halten, sonst gehen die Schläge im Master unter; nach −14 LUFS mit Begrenzer bleibt die Lautheitsspanne trotzdem bei rund 3 LU.
- (Prüfrunde) Bühnen nur über Licht zu unterscheiden reicht am Handy nicht: jede Bühne braucht ein eigenes Element (Bokeh, Regen mit Tropfen auf einer Glasebene, ziehender Nebel, Wasserlinie); Tropfen nie über dem Produkt, sonst lesen sie sich als Löcher.
- (Prüfrunde) Schlusskarte darf ruhig sein, aber nie stehen: Licht atmet, die Karte fährt langsam heran.
