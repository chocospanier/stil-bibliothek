# Lizenzen Dritter

Diese Datei sammelt alle Pflichthinweise für Bestandteile, die nicht vom Anbieter stammen. Alles, was hier nicht steht, ist eigene
Arbeit des Anbieters: die Stil-Karten und ihre Texte, die Anleitungen, der Remotion-Starter mit Bausteinen, Helfern und Beispielen,
die Prüfer-Rolle, die Messwerkzeuge (bis auf den unten genannten Teil von `kamera.py`), `REGIE_VORSTUFE.md`, `KONTINUITAET.md`,
`PRUEFBLATT.md` und die Skill-Hüllen der Motoren. Für sie gelten die Nutzungsbedingungen in `LIZENZ.md` (freie Hälfte, CC BY 4.0)
und `LIZENZ_WERKZEUGKASTEN.md` (Werkzeugkasten). Kein Teil des Pakets stammt aus einem gekauften Paket.

## 1. Im Paket enthalten

| Bestandteil | Lizenz | Urheber | Volltext |
|---|---|---|---|
| Katalog-Standbilder und -Clips der Karten mit Motor `zeichnen` (`stilbibliothek/katalog/`) | MIT | Copyright (c) 2026 cloveric | `lizenzen_dritter/claude-drawing-skill/LICENSE` |
| Katalog-Standbilder und -Clips der Karten mit Motor `huashu` | MIT | Copyright (c) 2026 alchaincyf | `lizenzen_dritter/huashu-art-motion/LICENSE` |
| Katalog-Standbilder und -Clips der Karten mit Motor `anidoodle` | Apache 2.0 | Copyright 2026 Alex Greenshpun | `lizenzen_dritter/anidoodle/LICENSE` und `NOTICE` |
| `starter/werkzeuge/animskills/motoren/anidoodle_dateien/drafting_schluss.ts` (geänderter Schluss von `drafting.ts` des Motors, Änderungen im Dateikopf) | Apache 2.0 | Copyright 2026 Alex Greenshpun | `lizenzen_dritter/anidoodle/LICENSE` und `NOTICE` |
| Funktion `shot_details` in `werkzeuge/kamera.py` (übersetzt und gekürzt) | MIT | Copyright (c) 2026 ReelMimic contributors | `werkzeuge/LIZENZ_HINWEISE.md` |
| Regeln in `.claude/skills/motion-design/` | MIT | Copyright (c) 2025 LottieFiles | `.claude/skills/motion-design/LICENSE` |
| `.claude/skills/bang-motion/SKILL.md`, `starter/werkzeuge/bang/bang.mjs` (Ablauf und Regeln des Motors Bang Motion) | MIT | Copyright (c) 2026 Bang Tutorial | `.claude/skills/bang-motion/LICENSE`, `starter/werkzeuge/bang/LICENSE` |
| `starter/werkzeuge/vox/vox.py` (Ablauf und Stilregeln des Vox-Erklärers) | MIT | Copyright (c) 2026 Kingsley | `starter/werkzeuge/vox/LICENSE` |
| Handschrift Caveat (Glyphen-Umrisse in `starter/src/beispiele/whiteboard/handschrift.json`) | SIL OFL 1.1 | Copyright 2014 The Caveat Project Authors | `starter/src/beispiele/whiteboard/OFL.txt` |
| Schrift Cormorant Garamond (`starter/stuecke/satz-mit-gewicht/schrift/`) | SIL OFL 1.1 | je Schrift in der Datei | `OFL.txt` im selben Ordner |
| Schrift Outfit (`starter/stuecke/zeig-die-sache/schrift/`, `starter/stuecke/studio-3d/schrift/`) | SIL OFL 1.1 | je Schrift in der Datei | `OFL.txt` im selben Ordner |
| Schriften Instrument Sans und Literata (`starter/stuecke/formel-und-ablauf/schrift/`) | SIL OFL 1.1 | je Schrift in der Datei | `InstrumentSans-OFL.txt` und `Literata-OFL.txt` im selben Ordner |
| Idee und Startwerte der gerichteten Unschärfe in `starter/stuecke/satz-mit-gewicht/` | MIT | Copyright (c) 2026 Bang Tutorial | `starter/werkzeuge/bang/LICENSE` |
| Schriften des 3D-Kino-Motors (Montserrat, Playfair Display, Anton) | SIL OFL 1.1 | je Schrift in der Datei | `starter/werkzeuge/animskills/motoren/kino3d_dateien/werkstatt/public/fonts/OFL.txt` |

Wer einen dieser Bestandteile weitergibt, gibt den Volltext mit. Die Beschränkungen der Nutzungsbedingungen gelten für diese Teile
nicht; für sie gilt ihre eigene Lizenz. Die Hände `hand_echt.png` und `hand_cartoon.png` sind mit Z-Image (Apache 2.0) erzeugt und mit
BiRefNet (MIT) freigestellt; sie sind Teil des Pakets und in eigenen Videos frei verwendbar.

## 2. Beim Einrichten geholt, nicht im Paket

`starter/werkzeuge/animskills/einrichten.py` und `bang.mjs einrichten` holen diese Projekte auf einem festen Stand von ihrer Quelle
auf den eigenen Rechner. Für ihren Code gilt ihre eigene Lizenz. Videos, die damit entstehen, tragen keine Pflicht, solange sie keine
der ausgeschlossenen Figuren zeigen.

| Motor | Quelle | Lizenz | Pflichten und Ausschlüsse |
|---|---|---|---|
| `anidoodle` | github.com/alexgreensh/anidoodle | Apache 2.0 | LICENSE und NOTICE bei Weitergabe des Motor-Codes mitgeben. Schriften Instrument Sans, Lora, Poppins: SIL OFL 1.1. Das optionale Klangpaket des Motors wird nicht geladen. Die ergänzten Glyphen (Umlaute, ß, °, ×, €) in `starter/werkzeuge/animskills/motoren/anidoodle_dateien/federschrift.ts` sind Teil des Pakets. |
| `huashu` | github.com/alchaincyf/huashu-art-motion | MIT | Schriften im Projekt: SIL OFL 1.1, einige mit reserviertem Namen (geänderte Fassungen umbenennen, Schriftdateien nicht einzeln verkaufen). Strichdaten `strokes.js`: Arphic Public License, vom Motor nicht genutzt. three.js: MIT. **Ausgeschlossen:** die Figur des Motor-Autors (Rig, Heldenbilder, Figurenordner), das Maskottchen Clawd von Anthropic und die Musterszenen der Stil-Rezepte mit Mädchen und Katze (Figurenidee eines fremden Kurzfilms); Rezepte mit Bezug zu Studios oder Serien nur als Stilsprache, nie mit deren Figuren. |
| `zeichnen` | github.com/cloveric/claude-drawing-skill | MIT | Text im Bild über Systemschriften; für Videos zur Weitergabe eine OFL-Schrift setzen (`INKPAINT_FONT_<STIL>`). |
| `manim` | github.com/adithya-s-k/manim_skill, Manim Community | MIT | LaTeX (TinyTeX, TeX Live) unter GPL-2 und LPPL je Paket; nur Werkzeug, nichts davon im Paket. |
| `pinsel` | github.com/JohnHeibel/ClaudeAnimationBase | MIT | p5.js (LGPL 2.1, unverändert eingebunden), p5.brush (MIT), puppeteer-core (Apache 2.0). **Ausgeschlossen:** die Figur Clawd (Maskottchen von Anthropic); der Motor bricht ab, wenn eine Szene sie aufruft. Die Startfigur Klecks ist Teil des Pakets. |
| `jsanim` | github.com/iart-ai/javascript-animation-skills | MIT | keine Schriften, keine Bilder. |
| `handzeichnung` | github.com/ToBeWin/HandDraw-Skill | MIT | Die Komposition `WhiteboardHand` im Starter ist eine eigene Umsetzung; Handschrift und Hände siehe Abschnitt 1. |
| `bilddienst` | github.com/LunaAI519/motion-skill | MIT | Nur das Rezept (Prompts). Bild- und Videodienste nach deren eigenen Bedingungen und Kosten; kein Dienst wird ohne Ja des Menschen gerufen. |
| `bang` | github.com/bangtutorial/bang-motion | MIT | GSAP 3.15 unter der Standard „No Charge“ License von Webflow (frei auch kommerziell, keine Namensnennung; nicht erlaubt sind Werkzeuge zum Bauen von Animationen ohne Code, die mit Webflow konkurrieren; GSAP ist nicht Teil des Pakets), three.js MIT, puppeteer-core Apache 2.0, Schriften über @fontsource unter SIL OFL 1.1. Der After-Effects-Weg des Projekts nutzt einen fremden Dienst und gehört nicht zum Paket. |
| Stück `papierbuehne` | github.com/cth9191/animate | MIT | Holt `starter/stuecke/papierbuehne/rechne.py einrichten`, dazu playwright-core (Apache 2.0). Der Lizenztext liegt als `LIZENZ_animate_MIT.txt` beim Stück und bleibt dabei. |
| Stück `studio-3d` | npm (three 0.187.0, playwright-core 1.65.1) | MIT und Apache 2.0 | Die Bibliotheken bringen ihre Lizenz in `node_modules` mit. |
| `kino3d` | eigener Code des Pakets | Nutzungsbedingungen des Werkzeugkastens | Bibliotheken, die `npm install` holt: three.js MIT, React Three Fiber MIT, postprocessing Zlib, Remotion wie in Abschnitt 3. |

Die Kennungen im Feld `animskill.stil` der Karten sind die Namen der Stil-Rezepte im jeweiligen Motor; über sie findet der Motor
sein Rezept. Musik und Geräusche, die ein Motor aus Code erzeugt (Synthese ohne Aufnahmen), dürfen in eigenen Videos frei verwendet
werden.

## 3. Was `npm install` holt

Remotion und seine Pakete stehen unter der Lizenz von Remotion. Kostenlos, auch gewerblich, ist Remotion für Einzelpersonen, für
Firmen mit bis zu drei Mitarbeitern und für gemeinnützige Organisationen. Ab vier Personen ist eine Firmenlizenz nötig: 25 US-Dollar
je Platz und Monat für alle, die Videos von Hand bauen (auch mit KI-Helfern). Wer Videos automatisch rendern lässt, zahlt 0,01 US-Dollar
je Render, mindestens 100 US-Dollar im Monat. Stand 23.12.2026, abgerufen unter remotion.dev/docs/license/pricing; es gilt, was dort
heute steht. Diese Pflicht liegt beim Käufer. Schriften lädt der Starter über Google Fonts (SIL Open Font License).
Die übrigen Bibliotheken bringen ihre Lizenz in `starter/node_modules/<paket>/` mit.
