#!/usr/bin/env python3
"""Writes the themes from the palettes below. Fails if text has less than 4.5:1 on its ground."""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).parent

MONOKAI = dict(red="#ff6188", orange="#fc9867", yellow="#ffd866", green="#a9dc76", cyan="#78dce8", purple="#ab9df2")
MONOKAI_LIGHT = dict(red="#e14775", orange="#e16032", yellow="#cc7a0a", green="#269d69", cyan="#1c8ca8", purple="#7058be")


def to_lch(c):
    v = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in v]
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    n = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    L, A, B = (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * n, 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * n,
               0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * n)
    return L, math.hypot(A, B), math.atan2(B, A)


def from_lch(L, C, h):
    A, B = C * math.cos(h), C * math.sin(h)
    l, m, n = ((L + 0.3963377774 * A + 0.2158037573 * B) ** 3, (L - 0.1055613458 * A - 0.0638541728 * B) ** 3,
               (L - 0.0894841775 * A - 1.2914855480 * B) ** 3)
    rgb = (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * n, -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * n,
           -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * n)
    out = [12.92 * x if x <= 0.0031308 else 1.055 * max(x, 0) ** (1 / 2.4) - 0.055 for x in rgb]
    return "#" + "".join(f"{round(255 * min(1, max(0, x))):02x}" for x in out)


def koanify(c, chroma, lighter=0.0):
    """The same hue, with a little less colour."""
    L, C, h = to_lch(c)
    return from_lch(min(L + lighter, 0.97), C * chroma, h)


def readable(c, bg):
    """The same hue, as light as reads on the ground."""
    L, C, h = to_lch(c)
    while ratio(from_lch(L, C, h), bg) < 4.6:
        L -= 0.005
    return from_lch(L, C, h)


def terminal(p, bright, ends):
    six = [p[k] for k in "red green yellow orange purple cyan".split()]
    return [ends[0], *six, ends[1], ends[2], *(koanify(c, 0.85, bright) for c in six), ends[3]]


def lum(c):
    v = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    v = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in v]
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]


def ratio(a, b):
    a, b = sorted((lum(a), lum(b)), reverse=True)
    return (a + 0.05) / (b + 0.05)


DARK = dict(
    bg="#2a2a2a", chrome="#242424", surface="#353535", rule="#404040", hover="#565656", selected="#4b4b4b",
    ink="#cccccc", code="#e2e2e2", strong="#ffffff", muted="#9e9e9e", faint="#787878", accent="#7dd3a7", veil="#ffffff",
    **{k: koanify(c, 0.92) for k, c in MONOKAI.items()} | dict(green="#7dd3a7"))
DARK["ansi"] = terminal(DARK, 0.05, ("#4b4b4b", "#e2e2e2", "#9e9e9e", "#ffffff"))
LIGHT = dict(
    bg="#fafafa", chrome="#f2f2f2", surface="#ffffff", rule="#dcdcdc", hover="#c4c4c4", selected="#d4d4d4",
    ink="#333333", code="#2a2a2a", strong="#111111", muted="#666666", faint="#8a8a8a", accent="#1f7a50", veil="#000000",
    **{k: readable(c, "#f2f2f2") for k, c in MONOKAI_LIGHT.items()} | dict(green="#1f7a50"))
LIGHT["ansi"] = terminal(LIGHT, -0.08, ("#111111", "#666666", "#666666", "#333333"))
for p in (DARK, LIGHT):
    p.update(on="#1e1e1e" if p is DARK else "#ffffff", ok=p["green"], bad=p["red"], warn=p["orange"])


def zed(name, appearance, p):
    a = lambda c, alpha: c + alpha
    clear = "#00000000"
    style = {
        "background.appearance": "opaque",
        "accents": [p[c] for c in "red orange yellow green cyan purple".split()],
        "background": p["chrome"], "surface.background": p["chrome"], "elevated_surface.background": p["surface"],
        "border": p["rule"], "border.variant": p["rule"], "border.focused": p["accent"],
        "border.selected": p["accent"], "border.transparent": clear, "border.disabled": p["rule"],
        "element.background": p["surface"], "element.hover": a(p["hover"], "80"), "element.active": p["hover"],
        "element.selected": p["selected"], "element.disabled": p["surface"],
        "ghost_element.background": clear, "ghost_element.hover": a(p["hover"], "59"),
        "ghost_element.active": p["hover"], "ghost_element.selected": p["selected"], "ghost_element.disabled": clear,
        "drop_target.background": a(p["accent"], "33"),
        "text": p["ink"], "text.muted": p["muted"], "text.placeholder": p["muted"], "text.disabled": p["faint"],
        "text.accent": p["accent"], "link_text.hover": p["accent"],
        "icon": p["ink"], "icon.muted": p["muted"], "icon.placeholder": p["muted"], "icon.disabled": p["faint"],
        "icon.accent": p["accent"],
        "title_bar.background": p["chrome"], "title_bar.inactive_background": p["chrome"], "status_bar.background": p["chrome"],
        "toolbar.background": p["bg"], "tab_bar.background": p["chrome"], "tab.inactive_background": p["chrome"],
        "tab.active_background": p["bg"], "panel.background": p["chrome"], "panel.focused_border": None,
        "pane.focused_border": None,
        "search.match_background": a(p["yellow"], "40"), "search.active_match_background": a(p["yellow"], "80"),
        "scrollbar.thumb.background": a(p["veil"], "2e"), "scrollbar.thumb.hover_background": a(p["veil"], "4d"),
        "scrollbar.thumb.border": clear, "scrollbar.track.background": clear, "scrollbar.track.border": clear,
        "editor.foreground": p["code"], "editor.background": p["bg"], "editor.gutter.background": p["bg"],
        "editor.subheader.background": p["surface"], "editor.active_line.background": a(p["veil"], "0a"),
        "editor.highlighted_line.background": a(p["veil"], "12"),
        "editor.line_number": p["faint"], "editor.active_line_number": p["strong"], "editor.hover_line_number": p["ink"],
        "editor.invisible": p["hover"], "editor.wrap_guide": a(p["veil"], "12"),
        "editor.active_wrap_guide": a(p["veil"], "24"),
        "editor.document_highlight.read_background": a(p["veil"], "17"),
        "editor.document_highlight.write_background": a(p["accent"], "2e"),
        "terminal.background": p["bg"], "terminal.foreground": p["code"], "terminal.bright_foreground": p["strong"],
        "terminal.dim_foreground": p["muted"],
        "version_control.added": p["ok"], "version_control.modified": p["warn"], "version_control.deleted": p["bad"],
        "version_control.word_added": a(p["ok"], "40"), "version_control.word_deleted": a(p["bad"], "4d"),
        "version_control.conflict_marker.ours": a(p["ok"], "1a"),
        "version_control.conflict_marker.theirs": a(p["cyan"], "1a"),
    }
    for i, hue in enumerate(["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]):
        style["terminal.ansi." + hue] = p["ansi"][i]
        style["terminal.ansi.bright_" + hue] = p["ansi"][i + 8]
        style["terminal.ansi.dim_" + hue] = a(p["ansi"][i], "b3")
    for what, c in dict(conflict="warn", created="ok", deleted="bad", error="bad", hidden="faint", hint="muted",
                        ignored="faint", info="cyan", modified="warn", predictive="faint", renamed="cyan",
                        success="ok", unreachable="muted", warning="warn").items():
        style[what] = p[c]
        style[what + ".background"] = a(p[c], "1f")
        style[what + ".border"] = a(p[c], "59")
    style["players"] = [{"cursor": p["accent"], "background": p["accent"], "selection": a(p["veil"], "2e")}] + [
        {"cursor": c, "background": c, "selection": a(c, "3d")}
        for c in (p["cyan"], p["orange"], p["purple"], p["yellow"], p["red"], p["strong"], p["muted"])]

    syntax = {}
    for colour, words in {
        "red": "keyword operator tag constructor punctuation.markup",
        "green": "function label selector",
        "yellow": "string string.regex text.literal title",
        "purple": "number boolean constant preproc variant string.escape",
        "cyan": "type enum attribute selector.pseudo",
        "orange": "variable.parameter string.special string.special.symbol",
        "code": "variable property primary embedded namespace",
        "muted": "comment comment.doc hint variable.special punctuation punctuation.bracket punctuation.delimiter "
                 "punctuation.list_marker punctuation.special",
        "strong": "emphasis emphasis.strong",
        "faint": "predictive",
    }.items():
        for w in words.split():
            syntax[w] = {"color": p[colour]}
    for w in "emphasis predictive comment comment.doc attribute variable.parameter variable.special".split():
        syntax[w]["font_style"] = "italic"
    syntax["emphasis.strong"]["font_weight"] = 700
    syntax["link_text"] = syntax["link_uri"] = {"color": p["accent"]}
    syntax["diff.plus"] = {"color": p["ok"]}
    syntax["diff.minus"] = {"color": p["bad"]}
    style["syntax"] = dict(sorted(syntax.items()))
    return {"name": name, "appearance": appearance, "style": style}


def herdr(p):
    return {
        "background": p["bg"], "foreground": p["code"], "selection": p["selected"], "cursor": p["accent"],
        "ansi": p["ansi"],
        "colors": {
            "canvas": p["chrome"], "chrome": p["chrome"], "surface": p["chrome"], "popover": p["surface"], "raised": p["surface"],
            "hover": p["surface"], "selected": p["rule"], "border": p["rule"], "input": p["hover"],
            "muted": p["muted"], "dim": p["faint"], "accent": p["accent"], "accent_foreground": p["on"],
            "solid": p["accent"], "solid_foreground": p["on"],
            "working": p["yellow"], "blocked": p["bad"], "done": p["ok"], "idle": p["muted"], "unknown": p["faint"],
        },
    }


def orca_app(base, p):
    scopes = {
        "muted": ("comment", "punctuation", "variable.language"),
        "red": ("keyword", "storage", "entity.name.tag"),
        "green": ("entity.name.function", "support.function", "markup.inserted"),
        "yellow": ("string", "markup.heading"),
        "purple": ("constant", "constant.character.escape"),
        "cyan": ("entity.name.type", "entity.name.class", "support.type", "support.class", "entity.other.attribute-name"),
        "orange": ("variable.parameter", "string.regexp"),
        "code": ("variable", "variable.other", "support.type.property-name", "meta.object-literal.key"),
        "bad": ("invalid", "markup.deleted"),
    }
    italic = ("comment", "variable.parameter", "variable.language", "entity.other.attribute-name")
    colours = []
    for colour, names in scopes.items():
        for style in ("", "italic"):
            scope = [n for n in names if (n in italic) == bool(style)]
            if scope:
                colours.append({"scope": scope, "settings": {"foreground": p[colour]} | ({"fontStyle": style} if style else {})})
    return {
        "schemaVersion": 1, "base": base,
        "tokens": {
            "--background": p["bg"], "--foreground": p["ink"], "--editor-surface": p["bg"],
            "--card": p["chrome"], "--popover": p["surface"], "--popover-foreground": p["ink"],
            "--primary": p["accent"], "--primary-foreground": p["on"],
            "--secondary": p["surface"], "--secondary-foreground": p["ink"],
            "--muted": p["chrome"], "--muted-foreground": p["muted"],
            "--accent": p["rule"], "--accent-foreground": p["strong"],
            "--border": p["rule"], "--input": p["hover"], "--ring": p["accent"],
            "--sidebar": p["chrome"], "--sidebar-foreground": p["ink"], "--sidebar-border": p["rule"],
        },
        "tokenColors": colours,
    }


def orca_terminal(mode, p):
    hues = "black red green yellow blue magenta cyan white".split()
    names = hues + ["bright" + h.capitalize() for h in hues]
    return {"schemaVersion": 1, "mode": mode, "terminal": {
        "foreground": p["code"], "background": p["bg"], "cursor": p["accent"], "selectionBackground": p["selected"],
        **dict(zip(names, p["ansi"]))}}


def ghostty(p):
    return "".join(f"palette = {i}={c}\n" for i, c in enumerate(p["ansi"])) + (
        f"background = {p['bg']}\nforeground = {p['code']}\ncursor-color = {p['accent']}\n"
        f"selection-background = {p['selected']}\nselection-foreground = {p['code']}\n")


def write(path, data):
    (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
    (ROOT / path).write_text(data if isinstance(data, str) else json.dumps(data, indent=2, ensure_ascii=False) + "\n")


faint = []
for name, p in (("dark", DARK), ("light", LIGHT)):
    text = {k: p[k] for k in "ink code strong muted accent red orange yellow green cyan purple".split()}
    text |= {f"ansi {i}": c for i, c in enumerate(p["ansi"]) if i}
    faint += [f"{name} {k} {c}: {ratio(c, p['bg']):.2f}" for k, c in text.items() if ratio(c, p["bg"]) < 4.5]
if faint:
    sys.exit("under 4.5:1\n" + "\n".join(faint))

write("themes/monokoan.json", {
    "$schema": "https://zed.dev/schema/themes/v0.2.0.json", "name": "monokoan",
    "author": "radiosilence heavy industries ltd",
    "themes": [zed("monokoan dark", "dark", DARK), zed("monokoan light", "light", LIGHT)]})
write("herdr/monokoan.json", herdr(DARK))
write("herdr/monokoan-light.json", herdr(LIGHT))
for name, mode, p in (("monokoan", "dark", DARK), ("monokoan-light", "light", LIGHT)):
    write(f"orca/themes/{name}.json", orca_app(mode, p))
    write(f"orca/terminal/{name}.json", orca_terminal(mode, p))
write("ghostty/Monokoan", ghostty(DARK))
write("ghostty/Monokoan Light", ghostty(LIGHT))
