---
id: zeig-die-sache
name: Zeig die Sache
familie: erklaerstimme
kurz: "Erklärfilm, der das Ding selbst zeigt: eine Maschine öffnet sich, dreht sich in den Querschnitt, Stoffe trennen sich vor den Augen; flache Papierfarben, Überschrift und Quelle oben, keine Textkarten."
kern: ["das Ding selbst im Schnitt und in Bewegung statt Textkarten und Balken", "jede Szene zeigt einen Vorgang mit Ursache und nennt ihre Quelle im Bild", "Stoffe behalten im ganzen Film ihre Farbe"]
energie: 2
format_quelle: "9:16"
laenge_s: [12, 40]
bauweg: handbau
stueck: zeig-die-sache        # fertiges Stück mit Quelltext: starter/stuecke/zeig-die-sache/
messung:        # am eigenen Beispiel gemessen, Schnitterkennung sieht die weichen Wechsel nicht
  shot_median_s: 15.0
  schnitte_pro_s: 0.0
  schnitte_verlauf: [0.0, 0.0, 0.0]
  schnitt_auf_beat: niedrig
  lufs: stumm gemessen
  helligkeit: 0.697
  kontrast: 0.216
  farbigkeit: 0.16
sollwerte:        # Ziel für den eigenen Render; messung beschreibt das Beispiel
  lufs: -14
schnittmuster_16tel: [22, 34, 19, 18, 27]
palette:
  grund: "#E9DFC9"
  text: "#2A2620"
  akzent: "#D9A81E"
  stahl: "#AEB9BC"
  wasser: "#86B9CC"
  dunkel: "#3B464A"
  licht: "#FBF5E7"
effekte: [schaubild, titelkarte, partikel, papier, push-in, masken-wechsel, neu:laengsschnitt, neu:hinweislinie]
kamera: "Fährt dem Vorgang nach: ganze Maschine, Nahfahrt an die Stelle, von der die Rede ist, am Ende wieder das Ganze. Wechsel in den Querschnitt durch Drehen der Maschine, nie durch Schnitt."
ton: "Eine ruhige Erzählstimme, ein Satz je Szene, darunter ein leises Bett; Geräusche nur vom gezeigten Ding (Surren, Rauschen, Tropfen)."
braucht: [illustrationen]
motor_aufwand: mittel
einsatz: [ganzes-kurzvideo]
zweck: [erklaeren, wissen]
branchen_passt: [bildung, technik, handwerk, lebensmittel-feinkost]
branchen_nie: [mode-beauty]
abnahme:
  shot_median_s: [5, 45]
  schnitte_pro_s: [0.0, 0.2]
  helligkeit: [0.58, 0.82]
  farbigkeit: [0.04, 0.28]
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
  dunkel: dunkel
  hell: licht
  licht: licht
quelle: Eigener Entwurf mit eigenem Quelltext; keine Vorlage, keine Motive, Texte oder Marken übernommen.
---

# Zeig die Sache

Die Regel dahinter: Vor jeder Aussage steht die Frage, was sich hier bewegt. Gibt es keine Antwort, fliegt die Aussage raus. So bleibt ein Film, den man auch ohne Ton versteht.

## Kern
- Das Ding selbst im Schnitt und in Bewegung statt Textkarten und Balken.
- Jede Szene zeigt einen Vorgang mit Ursache und nennt ihre Quelle im Bild.
- Stoffe behalten im ganzen Film ihre Farbe.

Wer diese drei trifft, ist zu 80 % da; alles andere sind Regler.

## Erkennung
- **Bild:** heller Wandgrund mit Fugen, flache Formen mit feiner Schattenkante, die Maschine füllt 60 bis 100 % der Breite, Behälter zeigen das Ergebnis.
- **Schnitt:** kein harter Schnitt, die Maschine dreht sich um ihre Achse oder die Kamera läuft durch.
- **Ton:** Eine ruhige Erzählstimme, ein Satz je Szene, darunter ein leises Bett; Geräusche nur vom gezeigten Ding (Surren, Rauschen, Tropfen).
- **Text:** Outfit 800 für die Überschrift (höchstens zwei Zeilen), direkt darunter klein Hinweis und Quelle; Namen mit Führungslinien erst, wenn der Vorgang gelaufen ist.

## Bildtypen
| Bildtyp | Anteil | Komposition | Dauer typisch |
|---|---:|---|---|
| Ganzes Ding, öffnet sich | 20 % | Maschine über drei Behältern, Gehäuse gleitet auf | 2,8 s |
| Querschnitt mit Trennung | 28 % | Kreis über die volle Breite, Teilchen wandern | 4,2 s |
| Nahfahrt im Längsschnitt | 30 % | eine Stelle groß, Fluss sichtbar | 2 bis 2,5 s |
| Ergebnis | 22 % | ganze Maschine, Behälter beschriftet | 3,4 s |

## Dramaturgie
Frage als Titelbild, das Gehäuse öffnet sich sofort. Danach der eine Vorgang, um den es geht, dann seine zwei Folgen, zum Schluss das Ergebnis in drei beschrifteten Behältern.

## Schnittmuster
Bei 120 BPM in Sechzehnteln (ein Schlag = vier Sechzehntel); das Beispiel dauert 15,0 s.

| Slot | Sechzehntel | Bildtyp | Übergang | Ton |
|---|---|---|---|---|
| 1 | 22 | Ganzes Ding | Drehung in den Querschnitt | Surren ab Bild 1 |
| 2 | 34 | Querschnitt | Drehung zurück | Rauschen |
| 3 | 19 | Nahfahrt links | Kamera läuft durch | Schieben |
| 4 | 18 | Nahfahrt rechts | Kamera läuft durch | Fließen |
| 5 | 27 | Ergebnis | Ende | Tropfen, heller Schluss |

## Rezept für einen Code-Motor
Das fertige Stück liegt mit Quelltext bei: `starter/stuecke/zeig-die-sache/`, Anleitung in der `LIESMICH.md` dort. Ordner unter eigenem Namen kopieren, Beispiel zuerst unverändert rechnen, dann Text und Inhalt ganz ersetzen. Ein Zug des Würfels nennt den Ordner in `stil.json` unter `stueck`; die gewürfelte Palette trägst du von Hand in die Farbtabelle der Kopie ein. Gerechnet wird über das Startskript des Stücks, nicht über `npm run render`.

- **Szenen aus Daten:** Text, Dauer, Kamera, Stoffe und Quellen stehen in einer JSON-Datei, die vor dem Rechnen geprüft wird.
- **Zeit:** Was fließt oder dreht, hängt an der Filmzeit; was einmal passiert, an der Szenenzeit.
- **Schichten:** nach Dichte geordnet; widersprechen sich Zahl und Reihenfolge, bricht der Lauf ab.
- **Quelle:** unter der Überschrift, 28 Pixel, oben bis Bildpunkt 380 frei halten.

## Material
Keins außer Code. Je Aussage eine Quelle mit wörtlichem Satz und Abrufdatum. Musik: „calm curious documentary bed, soft mallets, light pulse, 96 BPM, instrumental“.

## Regler
Ding, Stoffe, Zahl der Szenen, Kamera, Farben. Fest bleiben Vorgang, Ursache und Quelle je Szene.

## Abnahme
Zielwerte aus `abnahme`, gemessen am eigenen Beispiel (stumm). Helligkeit und Farbigkeit hängen an der Palette: Wer die Farben tauscht, urteilt mit dem Auge. Am Standbild: Bild 0 trägt als Titelbild allein, kein Text in den unteren 15 %, drei zufällige Bilder zeigen alle drei Kern-Merkmale.

## Fallen
- Hinweis und Quelle unten verdecken bei Nahfahrten den Vorgang → fester Platz unter der Überschrift.
- Bewegung springt beim Szenenwechsel → fließende Dinge an die Filmzeit hängen.
- Zeitlupe ohne Hinweis → Verlangsamung und fehlender Maßstab stehen im Bild.
- Schnecke wandert in die falsche Richtung → am Streifen prüfen, nicht am Standbild.
- Zahl ohne Beleg → steht sie in keiner Quelle, steht sie auch nicht im Bild.
