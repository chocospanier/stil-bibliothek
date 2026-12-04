#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
karten_wuerfelfelder.py  -  fuellt die Wuerfel-Felder der Stil-Karten. 0 Credits.

Schreibt in den Kopfblock jeder Karte unter stilbibliothek/karten/ drei Felder, abgeleitet aus Familie, Energie, Effekten,
Kern und Palette (Familien-Standard; Hand-Ausnahmen stehen unten in AUSNAHMEN):
  creator        ja | eingeschraenkt | nein   (darf der Wuerfel die Karte im TikTok-Creator-Modus ziehen?)
  creator_ohne   Kennungen, die im Creator-Modus wegfallen (nur bei eingeschraenkt), creator_grund bei nein
  spielraum      Fenster je Wuerfel-Achse, innerhalb derer ein Zug die Abnahme der Karte nicht gefaehrdet
  palettenrolle  welcher Paletten-Schluessel welche Rolle hat (grund, text, akzent, dunkel, hell, licht)
Die Klassen der Kennungen (rahmen, sticker, abzeichen, raster) liest es aus EFFEKT_VOKABULAR.md, Abschnitt
"Klassen fuer den Creator-Modus"; fehlt der Abschnitt, schreibt --vokabular ihn hinein.

Dazu: FAMILIEN.md bekommt je Familie eine Zeile Creator-Modus und Standard-Spielraum, stilbibliothek/CREATOR_SPERRLISTE.md
listet alle gesperrten und eingeschraenkten Karten, und die abgenommenen Hausstile (--stile <ordner>) bekommen einen
Abschnitt "Spielraum". Alles idempotent: ein zweiter Lauf ersetzt, was der erste geschrieben hat. Der Kopfblock wird als
Text ergaenzt (Block vor der Zeile quelle:), nie neu gedumpt; Messwerte und Abnahme bleiben Byte fuer Byte stehen.

Aufruf:
  python -I karten_wuerfelfelder.py [--bib <stilbibliothek>] [--stile <stile-ordner>] [--probe] [--vokabular]
  --probe   rechnet alles, schreibt nichts, gibt die Zaehlung aus (wie viele ja / eingeschraenkt / nein)
Regel fuer nein: Familie scrapbook oder kopierer; Kern nennt Sticker, Freisteller, Klebeband oder Klone und mindestens eine
Kennung aus rahmen oder sticker steht in den Effekten; ab vier Kennungen aus rahmen und sticker; oder Hand-Ausnahme.
Alles mit mindestens einer Klassen-Kennung ist eingeschraenkt (creator_ohne), der Rest frei.
Danach: python -I bibliothek_index.py --leck <begriffe.txt>   (Index neu, Pflichtfelder pruefen)
"""
import argparse, colorsys, re, sys
from collections import Counter
from pathlib import Path

import yaml

# Klassen der Kennungen fuer den Creator-Modus: was TikTok als "zugeschnittene Rahmen, Logos, Symbole" lesen kann.
# Stehen auch als Tabelle in EFFEKT_VOKABULAR.md (dort die eine Quelle; dieses Dict schreibt den Abschnitt beim ersten Lauf).
KLASSEN_STANDARD = {
    "rahmen": ["bild-im-bild", "kreisfenster", "split-screen", "raster-collage", "foto-stapel", "comic-panel", "kinobalken",
               "rahmen-rund", "querband", "fenster-tanz", "magazin-layout", "filmstreifen", "ornament-rahmen", "farbfenster",
               "druckstueck", "akten-karte", "rahmen-ausbruch", "zeitungsdruck", "farbmusterkarte"],
    "sticker": ["freisteller", "ausschnitt-kante", "klebeband-sticker", "text-hinter-figur", "klone", "papierriss",
                "erpresserbrief"],
    "abzeichen": ["hud", "tracking-etiketten", "tracking-linien", "sucher-ecken", "kapitel-zaehler", "bauchbinde", "stempel",
                  "zensurbalken", "pixelschrift", "passermarken", "testbild", "ui-attrappe", "comic-etikett", "schaubild",
                  "scan-band", "wireframe-scan"],
    "raster": ["halbton", "dither", "zeilenraster", "perspektivraster", "pixelgrafik", "typo-raster"],
}
KLASSEN_WARUM = {
    "rahmen": "Fenster, Kasten, Balken oder Kachel: TikTok nennt „zugeschnittene Rahmen“ wörtlich",
    "sticker": "ausgeschnittene Figur mit Kante oder Saum, Collage-Teile: der Sticker-Look des disqualifizierten Videos",
    "abzeichen": "Etiketten, Mess-Grafik, Stempel, Ecken: über viele Videos gleich, liest sich als Logo oder Symbol",
    "raster": "Punkt- oder Linienraster als Dauerfläche: Schablonen-Signal, wenn es den Grund trägt",
}
# Woerter im Kern, die den Stil an Rahmen oder Sticker binden (dann ist er ohne sie nicht mehr der Stil)
KERN_RAHMEN = ["fenster", "rahmen", "kachel", "collage", "polaroid", "bild im bild", "kasten", "balken", "bon", "titelseite",
               "titelblatt", "karteikarte", "panel", "split"]
KERN_STICKER = ["freisteller", "sticker", "weißem rand", "weissem rand", "ausgeschnitten", "klebeband", "papierrand", "klone"]
# Familien, deren Kern aus Sticker oder Raster besteht: ganz gesperrt
NEIN_FAMILIEN = {"scrapbook": "Handarbeit über Material: Papierränder, Sticker, Klebeband, Collage sind der Kern",
                 "kopierer": "Zweiton mit Raster und Stempel über die ganze Fläche: Dauer-Raster und Abzeichen"}
# Hand-Ausnahmen (Karte -> creator, Grund). Gehen vor der Regel.
AUSNAHMEN = {
    "comic-freisteller": ("nein", "Freisteller mit Kontur und Panels tragen den Stil"),
    "laternen-klone": ("nein", "die Klone der Figur sind ausgeschnittene Kopien, ohne sie bleibt nur ein Nachtporträt"),
    "titelblatt-noir": ("nein", "Titelseiten-Layouts, rote Rahmen und Collage-Kacheln sind zwei der drei Kern-Merkmale"),
    "kassenbon-wechsel": ("nein", "der Kassenbon ist die Bühne, Figur im Bon ist Bild im Bild"),
    "kampagnen-grossschrift": ("nein", "Freisteller mit weißem Stickerrand ist Kern-Merkmal"),
    "auswahl-lookbook": ("nein", "Sticker-Klone neben der Figur und Orte, die durch die Silhouette wechseln, sind Kern-Merkmale"),
    "indizien-vermessung": ("eingeschraenkt", None),
    "sieger-mantra": ("eingeschraenkt", None),
}

# Spielraum: Familien-Standard, dann Anpassung nach Energie. Zahlen aus dem Würfel-Standard des Pakets.
SPIELRAUM_STANDARD = {
    "palette": "nachbarn",            # nachbarn: eine der drei Hauspaletten | akzent: grund und text fest, nur Akzent wechselt | fest
    "schrift": "klasse",              # klasse: Paar innerhalb der verlangten Klasse (titel, satz, mono) | fest
    "blitzbild_bilder": [2, 4],
    "stottern_wiederholungen": [2, 3],
    "push_in_prozent": [3, 8],
    "wackeln_faktor": [0.4, 1.0],     # Anteil der Amplitude, die die Karte nennt
    "korn": [0.045, 0.075],
    "vignette": [0.3, 0.5],
    "beat_versatz_16tel": [0, 1],
    "textgroesse_prozent": [-10, 10],
    "textlage": "regel",              # Platz nach der Textlage-Regel (STILSTANDBILD.md), Reihenfolge gewürfelt
    "musik": "bausteine",             # Instrument und Stimmung aus dem Bausteinsatz, Tempo-Fenster aus der Karte
}
SPIELRAUM_FAMILIE = {
    "noir": {"palette": "akzent", "korn": [0.05, 0.08]},
    "kopierer": {"palette": "akzent", "schrift": "fest", "korn": [0.0, 0.0], "vignette": [0.0, 0.0]},
    "werbespot": {"palette": "akzent", "push_in_prozent": [2, 5]},
    "filmlook": {"korn": [0.05, 0.09], "vignette": [0.35, 0.6]},
    "malerei": {"korn": [0.03, 0.06], "push_in_prozent": [2, 5]},
    "kinetik-typo": {"textgroesse_prozent": [-5, 5]},
    "erklaerstimme": {"beat_versatz_16tel": [0, 0], "blitzbild_bilder": [2, 3], "push_in_prozent": [2, 5]},
    "oberflaeche": {"korn": [0.0, 0.03], "vignette": [0.0, 0.2]},
    "3d-objekt": {"korn": [0.0, 0.04]},
    "zeichentrick": {"korn": [0.0, 0.04], "vignette": [0.0, 0.3]},
    # Zeichen-Motoren (bauweg animskill, 06.11.2026): der Motor malt im Stil, nur Akzent und Licht wechseln (Erklär-Grammatiken
    # nehmen die Hauspalette); Korn und Vignette sind Vorgaben an den Motor, keine Remotion-Bühne
    "strichzeichnung": {"palette": "akzent", "korn": [0.0, 0.04], "vignette": [0.0, 0.3], "push_in_prozent": [2, 5]},
    "malstil": {"palette": "akzent", "korn": [0.03, 0.06], "push_in_prozent": [2, 5]},
    "selbstzeichnend": {"palette": "akzent", "korn": [0.0, 0.04], "vignette": [0.0, 0.3], "push_in_prozent": [2, 5]},
    "erklaergrammatik": {"beat_versatz_16tel": [0, 0], "blitzbild_bilder": [2, 3], "push_in_prozent": [2, 5],
                         "korn": [0.0, 0.03], "vignette": [0.0, 0.2]},
}

ROLLE_MUSTER = {
    "grund": r"^(grund|papier|nacht|schwarz|weiss|studio|buehne|hintergrund|himmel|beton|asphalt|wand|tiefe|creme|sand)",
    "text": r"^(text|schrift|tinte|tusche|kreide|wort|zeile|typo)",
    "akzent": r"^(akzent|signal|rot|neon|glut|magenta|pink|gold|cyan|tuerkis|orange|kobalt|gelb|gruen|violett|blitz|ruecklicht|wort_rot|rosa|weinrot|pflaume|flieder|lack|bernstein|abendrot|eis)",
    "licht": r"^(licht|glow|schein|sonne|laterne|blitz|leucht|silber)",
}


def hex_hsl(h):
    h = str(h).strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    try:
        r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    except ValueError:
        return None
    hh, ll, ss = colorsys.rgb_to_hls(r, g, b)
    return hh, ss, ll


def kontrast(a, b):
    """WCAG-Kontrast zweier Hex-Farben"""
    def lum(h):
        h = str(h).lstrip("#")
        c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    la, lb = lum(a), lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def palettenrolle(palette):
    """Rollen aus Namen und Werten der Palette, nach der Regel aus STILSTANDBILD.md (Palette)"""
    keys = [str(k) for k in palette]
    werte = {k: str(palette[k]) for k in palette if hex_hsl(palette[k])}
    if not werte:
        return {}
    keys = [k for k in keys if k in werte]
    def finde(rolle, ausser=()):
        for k in keys:
            if k not in ausser and re.match(ROLLE_MUSTER[rolle], k.lower()):
                return k
        return None
    grund = finde("grund") or keys[0]
    hsl = {k: hex_hsl(werte[k]) for k in keys}
    text = finde("text", (grund,))
    if text is None or kontrast(werte[text], werte[grund]) < 3:
        kandidaten = [k for k in keys if k != grund and kontrast(werte[k], werte[grund]) >= 3]
        text = max(kandidaten, key=lambda k: kontrast(werte[k], werte[grund])) if kandidaten else None
    bunt = [k for k in keys if k not in (grund, text) and hsl[k][1] > 0.25 and 0.12 < hsl[k][2] < 0.9]
    akzent = finde("akzent", (grund, text))
    if akzent is None or akzent not in bunt and bunt:
        akzent = max(bunt, key=lambda k: hsl[k][1]) if bunt else None
    dunkel = min(keys, key=lambda k: hsl[k][2])
    hell = max(keys, key=lambda k: hsl[k][2])
    licht = finde("licht", (grund,)) or hell
    aus = {"grund": grund, "text": text, "akzent": akzent, "dunkel": dunkel, "hell": hell, "licht": licht}
    return {k: v for k, v in aus.items() if v}


def klassen_lesen(vok_text):
    """Klassen-Tabelle aus EFFEKT_VOKABULAR.md; None, wenn der Abschnitt fehlt"""
    m = re.search(r"^## Klassen für den Creator-Modus\s*$(.*?)(?=^## |\Z)", vok_text, re.M | re.S)
    if not m:
        return None
    kl = {}
    for z in m.group(1).splitlines():
        t = re.match(r"^\|\s*([a-z]+)\s*\|\s*(.*?)\s*\|", z)
        if t and t.group(1) not in ("klasse",):
            kl[t.group(1)] = re.findall(r"`([^`]+)`", t.group(2))
    return kl or None


def klassen_schreiben(vok_pfad):
    t = vok_pfad.read_text(encoding="utf-8")
    block = ["## Klassen für den Creator-Modus", "",
             "Diese Kennungen können auf TikTok als „zugeschnittene Rahmen, Logos, Symbole“ gelesen werden (Begründung einer "
             "Disqualifikation im Creator-Programm, 31.10.2026). Der Würfel liest die Klassen hier und sperrt oder beschränkt "
             "Karten im Creator-Modus (`creator` im Kopfblock, Liste in `CREATOR_SPERRLISTE.md`). Kennungen ohne Klasse sind frei. "
             "Eine Kennung gehört zu höchstens einer Klasse.", "",
             "| Klasse | Kennungen | Warum |", "|---|---|---|"]
    for kl, ks in KLASSEN_STANDARD.items():
        block.append(f"| {kl} | {', '.join(f'`{k}`' for k in ks)} | {KLASSEN_WARUM[kl]} |")
    neu = "\n".join(block) + "\n"
    if "## Klassen für den Creator-Modus" in t:
        t = re.sub(r"^## Klassen für den Creator-Modus\s*$.*?(?=^## |\Z)", lambda m: neu + "\n", t, flags=re.M | re.S)
    else:
        t = t.rstrip("\n") + "\n\n" + neu
    vok_pfad.write_text(t, encoding="utf-8")


def kopf_text(p):
    t = p.read_text(encoding="utf-8")
    m = re.match(r"^(---\s*\n)(.*?)(\n---\s*\n)(.*)$", t, re.S)
    if not m:
        return None
    return m.group(1), m.group(2), m.group(3), m.group(4)


def kern_woerter(kern):
    return " ".join(str(x).lower() if not isinstance(x, dict) else " ".join(f"{k} {v}".lower() for k, v in x.items()) for x in kern or [])


def creator_urteil(kopf, klassen):
    """(creator, creator_ohne, grund)"""
    kid, fam = kopf["id"], str(kopf.get("familie"))
    eff = [str(e).replace("neu:", "") for e in kopf.get("effekte") or []]
    treffer = {kl: [e for e in eff if e in ks] for kl, ks in klassen.items()}
    alle = [e for ks in treffer.values() for e in ks]
    kern = kern_woerter(kopf.get("kern"))
    kern_r = [w for w in KERN_RAHMEN if re.search(r"(?<![\wäöü])" + re.escape(w), kern)]
    kern_s = [w for w in KERN_STICKER if re.search(r"(?<![\wäöü])" + re.escape(w), kern)]
    if kid in AUSNAHMEN:
        c, g = AUSNAHMEN[kid]
        if c == "nein":
            return "nein", [], g
        return "eingeschraenkt", alle, None
    if fam in NEIN_FAMILIEN:
        return "nein", [], f"Familie {fam}: {NEIN_FAMILIEN[fam]}"
    hart = len(treffer.get("rahmen", [])) + len(treffer.get("sticker", []))
    if kern_s and hart >= 1:
        return "nein", [], f"Kern nennt {', '.join(kern_s)}; dazu {', '.join(treffer['rahmen'] + treffer['sticker'])}"
    if hart >= 4:
        return "nein", [], f"{hart} Kennungen aus rahmen und sticker: {', '.join(treffer['rahmen'] + treffer['sticker'])}"
    if kern_r and hart >= 2:
        # Rahmen im Kern, aber ohne Sticker: der Stil geht ohne Fenster meist noch, darum nur eingeschraenkt
        pass
    if alle:
        return "eingeschraenkt", alle, None
    return "ja", [], None


def spielraum(kopf):
    s = dict(SPIELRAUM_STANDARD)
    s.update(SPIELRAUM_FAMILIE.get(str(kopf.get("familie")), {}))
    e = kopf.get("energie") or 3
    if e >= 5:
        s["blitzbild_bilder"] = [2, 3]
        s["stottern_wiederholungen"] = [2, 2]
    if e <= 2:
        s["push_in_prozent"] = [min(2, s["push_in_prozent"][0]), min(5, s["push_in_prozent"][1])]
        s["wackeln_faktor"] = [0.3, 0.7]
    # Karten ohne Korn im Rezept: Korn-Fenster bleibt, der Baustein setzt es nur, wenn die Karte Korn nennt
    return s


def yaml_block(creator, ohne, grund, sp, rollen):
    z = ["# Würfel-Felder 31.10.2026; karten_wuerfelfelder.py, Familien-Standard)",
         f"creator: {creator}"]
    if creator == "nein":
        grund_yaml = yaml.safe_dump(grund, allow_unicode=True, default_style='"').strip()  # außerhalb des f-Strings: Python 3.11
        z.append(f"creator_grund: {grund_yaml}")
    if ohne:
        z.append(f"creator_ohne: [{', '.join(ohne)}]")
    z.append("spielraum:")
    for k, v in sp.items():
        z.append(f"  {k}: {('[' + ', '.join(str(x) for x in v) + ']') if isinstance(v, list) else v}")
    z.append("palettenrolle:")
    for k, v in rollen.items():
        z.append(f"  {k}: {v}")
    return "\n".join(z)


def karte_schreiben(p, block, probe):
    teile = kopf_text(p)
    if not teile:
        return False
    a, kopf, b, rest = teile
    # alten Block entfernen (von der Kommentarzeile oder creator: bis vor quelle:)
    kopf = re.sub(r"\n# Würfel-Felder.*?(?=\nquelle:)", "", kopf, flags=re.S)
    kopf = re.sub(r"\ncreator:.*?(?=\nquelle:)", "", kopf, flags=re.S)
    if "\nquelle:" not in "\n" + kopf:
        kopf = kopf + "\n" + block
    else:
        kopf = re.sub(r"\nquelle:", "\n" + block.replace("\\", "\\\\") + "\nquelle:", "\n" + kopf, count=1)[1:]
    if not probe:
        p.write_text(a + kopf + b + rest, encoding="utf-8")
    return True


def familien_schreiben(bib, karten, probe):
    p = bib / "FAMILIEN.md"
    t = p.read_text(encoding="utf-8")
    je_fam = {}
    for k in karten:
        je_fam.setdefault(str(k["familie"]), []).append(k)
    for fam, ks in je_fam.items():
        n = Counter(k["creator"] for k in ks)
        sp = dict(SPIELRAUM_STANDARD)
        sp.update(SPIELRAUM_FAMILIE.get(fam, {}))
        if fam in NEIN_FAMILIEN:
            cm = f"gesperrt ({NEIN_FAMILIEN[fam]})"
        elif n["nein"] == 0 and n["eingeschraenkt"] == 0:
            cm = "frei, alle Karten würfelbar"
        else:
            teile = []
            if n["ja"]:
                teile.append(f"{n['ja']} frei")
            if n["eingeschraenkt"]:
                teile.append(f"{n['eingeschraenkt']} eingeschränkt (ohne die Kennungen aus `creator_ohne`)")
            if n["nein"]:
                teile.append(f"{n['nein']} gesperrt: " + ", ".join(k["id"] for k in ks if k["creator"] == "nein"))
            cm = ", ".join(teile)
        pal = {"nachbarn": "eine der drei Hauspaletten", "akzent": "Grund und Text fest, nur der Akzent wechselt", "fest": "fest"}[sp["palette"]]
        zeile = (f"**Creator-Modus:** {cm}. **Spielraum (Standard der Familie):** Palette {pal}; Schrift "
                 f"{'Paar innerhalb der Klasse' if sp['schrift'] == 'klasse' else 'fest'}; Blitzbild {sp['blitzbild_bilder'][0]} bis {sp['blitzbild_bilder'][1]} Bilder; "
                 f"Push-in {sp['push_in_prozent'][0]} bis {sp['push_in_prozent'][1]} %; Korn {sp['korn'][0]} bis {sp['korn'][1]}; "
                 f"Vignette {sp['vignette'][0]} bis {sp['vignette'][1]}; Beat-Versatz {sp['beat_versatz_16tel'][0]} bis {sp['beat_versatz_16tel'][1]} Sechzehntel; "
                 f"Textgröße {sp['textgroesse_prozent'][0]:+d} bis {sp['textgroesse_prozent'][1]:+d} %. Einzelwerte je Karte im Kopfblock `spielraum`.")
        m = re.search(rf"^## {re.escape(fam)}\s*$\n(.*?)(?=^## |\Z)", t, re.M | re.S)
        if not m:
            print(f"- FAMILIEN.md: Abschnitt ## {fam} fehlt")
            continue
        abschnitt = m.group(1)
        if "**Creator-Modus:**" in abschnitt:
            abschnitt_neu = re.sub(r"^\*\*Creator-Modus:\*\*.*$", zeile, abschnitt, count=1, flags=re.M)
        else:
            zeilen = abschnitt.split("\n")
            # nach dem ersten Textabsatz (Beschreibung mit Regler und Einsatz) einfuegen
            i = next((i for i, z in enumerate(zeilen) if z.strip() and not z.startswith("[")), 0)
            zeilen.insert(i + 1, zeile)
            abschnitt_neu = "\n".join(zeilen)
        t = t[:m.start(1)] + abschnitt_neu + t[m.end(1):]
    if not probe:
        p.write_text(t, encoding="utf-8")


def sperrliste_schreiben(bib, karten, klassen, probe):
    nein = sorted((k for k in karten if k["creator"] == "nein"), key=lambda k: (k["familie"], k["id"]))
    ein = sorted((k for k in karten if k["creator"] == "eingeschraenkt"), key=lambda k: (k["familie"], k["id"]))
    ja = [k for k in karten if k["creator"] == "ja"]
    z = ["# Creator-Modus: gesperrte und eingeschränkte Karten", "",
         f"Stand aus `karten_wuerfelfelder.py` über {len(karten)} Karten: **{len(nein)} gesperrt**, {len(ein)} eingeschränkt, {len(ja)} frei. "
         "Grundlage: TikTok disqualifizierte am 31.10.2026 ein Video mit der Begründung „Wasserzeichen, Logos, Symbole oder zugeschnittene Rahmen“ und "
         "„KI-generierte Inhalte“. Gesperrt ist, was ohne Rahmen, Sticker-Kanten oder Dauer-Raster nicht mehr der Stil wäre. "
         "Eingeschränkt heißt: würfelbar, aber die Kennungen in `creator_ohne` fallen weg. Klassen der Kennungen: `EFFEKT_VOKABULAR.md`, "
         "Abschnitt „Klassen für den Creator-Modus“. Regel: Familie scrapbook und kopierer ganz gesperrt; sonst gesperrt, wenn der Kern Rahmen "
         "oder Sticker nennt und mindestens eine Kennung aus rahmen oder sticker dazukommt, oder ab drei solcher Kennungen; Hand-Ausnahmen im Skript.", "",
         "Für alle anderen Kanäle (ohne Creator-Modus) bleiben alle Karten erlaubt.", "",
         f"## Gesperrt ({len(nein)})", "", "| Karte | Familie | Grund |", "|---|---|---|"]
    for k in nein:
        z.append(f"| [{k['name']}](karten/{k['id']}.md) | {k['familie']} | {k['creator_grund']} |")
    z += ["", f"## Eingeschränkt ({len(ein)})", "", "| Karte | Familie | fällt im Creator-Modus weg |", "|---|---|---|"]
    for k in ein:
        z.append(f"| [{k['name']}](karten/{k['id']}.md) | {k['familie']} | {', '.join(f'`{e}`' for e in k['creator_ohne'])} |")
    z += ["", f"## Frei ({len(ja)})", "", ", ".join(f"[{k['id']}](karten/{k['id']}.md)" for k in sorted(ja, key=lambda k: k["id"])), "",
          "## Klassen", "", "| Klasse | Karten mit mindestens einer Kennung |", "|---|---:|"]
    for kl, ks in klassen.items():
        z.append(f"| {kl} | {sum(1 for k in karten if any(e in ks for e in k['effekte']))} |")
    z.append("")
    if not probe:
        (bib / "CREATOR_SPERRLISTE.md").write_text("\n".join(z), encoding="utf-8")
    return len(nein), len(ein), len(ja)


def stile_schreiben(stile, karten, probe):
    """Abschnitt Spielraum in jeden abgenommenen Hausstil, der eine Karte hat"""
    je_id = {k["id"]: k for k in karten}
    getan, ohne_karte, nicht_abgenommen = [], [], []
    for p in sorted(stile.glob("*.md")):
        t = p.read_text(encoding="utf-8")
        kopfteil = t.split("\n---", 1)[0] if t.startswith("---") else t[:600]
        if "abgenommen" not in kopfteil:
            nicht_abgenommen.append(p.stem)
            continue
        k = je_id.get(p.stem)
        if not k:
            ohne_karte.append(p.stem)
            continue
        sp = k["spielraum"]
        block = ["## Spielraum (Würfel, 31.10.2026)",
                 f"Die Abnahme gilt für die Werte der Karte [{k['id']}](../stilbibliothek/karten/{k['id']}.md). Der Würfel zieht nur innerhalb von `spielraum` "
                 f"im Kopfblock der Karte: Palette {sp['palette']}, Schrift {sp['schrift']}, Blitzbild {sp['blitzbild_bilder'][0]} bis {sp['blitzbild_bilder'][1]} Bilder, "
                 f"Push-in {sp['push_in_prozent'][0]} bis {sp['push_in_prozent'][1]} %, Korn {sp['korn'][0]} bis {sp['korn'][1]}, Vignette {sp['vignette'][0]} bis {sp['vignette'][1]}, "
                 f"Beat-Versatz bis {sp['beat_versatz_16tel'][1]} Sechzehntel, Textgröße {sp['textgroesse_prozent'][0]:+d} bis {sp['textgroesse_prozent'][1]:+d} %. "
                 f"Fest bleiben Schnittdichte, Bildtypen, Dramaturgie, Bildrate, LUFS und der Avatar-Kanon. Creator-Modus: **{k['creator']}**"
                 + (f" ({k['creator_grund']})" if k["creator"] == "nein" else (f", ohne {', '.join(k['creator_ohne'])}" if k["creator_ohne"] else "")) + "."]
        neu = "\n".join(block) + "\n"
        if "## Spielraum (Würfel" in t:
            t = re.sub(r"^## Spielraum \(Würfel.*?(?=^## |\Z)", neu + "\n", t, flags=re.M | re.S)
        else:
            t = t.rstrip("\n") + "\n\n" + neu
        if not probe:
            p.write_text(t, encoding="utf-8")
        getan.append(p.stem)
    return getan, ohne_karte, nicht_abgenommen


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bib", default=str(Path(__file__).resolve().parent.parent / "stilbibliothek"))
    ap.add_argument("--stile", help="Ordner der Hausstile (eigene Hausstile, optional), bekommen einen Abschnitt Spielraum")
    ap.add_argument("--probe", action="store_true", help="nur rechnen und zaehlen, nichts schreiben")
    ap.add_argument("--vokabular", action="store_true", help="Klassen-Abschnitt in EFFEKT_VOKABULAR.md (neu) schreiben")
    a = ap.parse_args()
    bib = Path(a.bib)
    vok = bib / "EFFEKT_VOKABULAR.md"
    klassen = klassen_lesen(vok.read_text(encoding="utf-8"))
    if a.vokabular or klassen is None:
        if not a.probe:
            klassen_schreiben(vok)
        klassen = KLASSEN_STANDARD
    doppelt = [e for e, n in Counter(e for ks in klassen.values() for e in ks).items() if n > 1]
    if doppelt:
        sys.exit(f"Kennung in zwei Klassen: {doppelt}")
    bekannt = set(re.findall(r"^\|\s*`([^`]+)`", vok.read_text(encoding="utf-8"), re.M))
    fremd = [e for ks in klassen.values() for e in ks if e not in bekannt]
    if fremd:
        print(f"- Klassen nennen Kennungen, die das Vokabular nicht kennt (nur Hinweis): {fremd}")
    karten = []
    for p in sorted((bib / "karten").glob("*.md")):
        teile = kopf_text(p)
        if not teile:
            print(f"- {p.name}: kein Kopfblock")
            continue
        kopf = yaml.safe_load(teile[1]) or {}
        c, ohne, grund = creator_urteil(kopf, klassen)
        sp = spielraum(kopf)
        rollen = palettenrolle(kopf.get("palette") or {})
        if not rollen.get("text"):
            print(f"- {kopf['id']}: keine Textfarbe mit Kontrast 3:1 zum Grund gefunden; Palette: {kopf.get('palette')}")
        karte_schreiben(p, yaml_block(c, ohne, grund, sp, rollen), a.probe)
        karten.append({"id": kopf["id"], "name": kopf.get("name"), "familie": str(kopf.get("familie")), "creator": c, "creator_ohne": ohne,
                       "creator_grund": grund, "spielraum": sp, "effekte": [str(e).replace("neu:", "") for e in kopf.get("effekte") or []]})
    nein, ein, ja = sperrliste_schreiben(bib, karten, klassen, a.probe)
    familien_schreiben(bib, karten, a.probe)
    print(f"{len(karten)} Karten: {ja} frei, {ein} eingeschränkt, {nein} gesperrt" + (" (Probe, nichts geschrieben)" if a.probe else ""))
    for k in karten:
        if k["creator"] == "nein":
            print(f"  gesperrt  {k['id']:<28} {k['familie']:<14} {k['creator_grund']}")
    if a.stile:
        getan, ohne_karte, nicht = stile_schreiben(Path(a.stile), karten, a.probe)
        print(f"Hausstile: {len(getan)} mit Spielraum-Abschnitt; ohne Karte (abgenommen, aber kein Kartenname): {ohne_karte}; nicht abgenommen: {nicht}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
