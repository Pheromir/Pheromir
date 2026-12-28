#!/usr/bin/env python3
"""Writes the graphics of the README, each once for GitHub's dark and once for its light theme: python assets/build.py"""

import math
from pathlib import Path

THEMES = {
    "dark": dict(bg="#151b23", deep="#0d1117", line="#2f3742", text="#f0f6fc", soft="#9aa4b0", dim="#3d4753", hot="#ff8a3d", on="#1a0f06"),
    "light": dict(bg="#f6f8fa", deep="#ffffff", line="#d1d9e0", text="#1f2328", soft="#59636e", dim="#c3ccd5", hot="#c2500a", on="#ffffff"),
}
FONT = "ui-sans-serif, -apple-system, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
STILL = "@media (prefers-reduced-motion: reduce) { * { animation: none !important } }"

# the name in one stroke width, on a grid 100 high: the width of each letter and its strokes
LETTERS = {
    "P": (62, "M0 100V0H34A28 28 0 0 1 34 56H0"),
    "H": (66, "M0 0V100M66 0V100M0 50H66"),
    "E": (54, "M54 0H0V100H54M0 50H46"),
    "R": (62, "M0 100V0H34A28 28 0 0 1 34 56H0M34 56L62 100"),
    "O": (80, "M40 0A40 40 0 0 1 80 40V60A40 40 0 0 1 0 60V40A40 40 0 0 1 40 0Z"),
    "M": (84, "M0 100V0L42 58L84 0V100"),
    "I": (0, "M0 0V100"),
}


def svg(width, height, label, style, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="{label}">'
        f"<style>text{{font-family:{FONT}}}{style}{STILL}</style>{body}</svg>\n"
    )


def name(x, y, c):
    out = []
    for letter in "PHEROMIR":
        width, path = LETTERS[letter]
        out.append(f'<path transform="translate({x} {y})" d="{path}"/>')
        x += width + 34
    return f'<g fill="none" stroke="{c["text"]}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round">{"".join(out)}</g>'


def reel(x, y, tape, c):
    """A reel with its tape; only the hub turns."""
    teeth = "".join(f'<rect x="-3.5" y="-20" width="7" height="9" rx="2" transform="rotate({a})"/>' for a in range(0, 360, 60))
    return (
        f'<g transform="translate({x} {y})"><circle r="{tape}" fill="{c["dim"]}"/><circle r="25" fill="{c["deep"]}"/>'
        f'<g class="turn" fill="{c["hot"]}"><circle r="25" fill="none"/>{teeth}</g></g>'
    )


def cassette(x, y, c):
    return (
        f'<g transform="translate({x} {y})">'
        f'<rect width="290" height="184" rx="18" fill="{c["deep"]}" stroke="{c["line"]}" stroke-width="2"/>'
        f'<rect x="20" y="18" width="250" height="112" rx="10" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="2"/>'
        f'<rect x="20" y="30" width="250" height="5" fill="{c["hot"]}"/>'
        f'<rect x="44" y="50" width="202" height="68" rx="34" fill="{c["deep"]}"/>'
        f'<clipPath id="w"><rect x="44" y="50" width="202" height="68" rx="34"/></clipPath>'
        f'<g clip-path="url(#w)">{reel(84, 84, 52, c)}{reel(206, 84, 34, c)}</g>'
        f'<path d="M62 184L74 148H216L228 184" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="2"/>'
        f'<circle cx="104" cy="167" r="5" fill="{c["line"]}"/><circle cx="186" cy="167" r="5" fill="{c["line"]}"/></g>'
    )


def hero(c):
    left, right, middle = 64, 1136, 338
    bars = []
    count = 134
    for i in range(count):
        t = i / count
        loud = 0.35 + 0.65 * abs(math.sin(t * 9.4 + 0.6) * math.sin(t * 23 + 1.1))
        height = 8 + 48 * loud * (0.55 + 0.45 * abs(math.sin(i * 1.93)))
        bars.append(f'<rect x="{left + i * 8:g}" y="{middle - height / 2:.1f}" width="4" height="{height:.1f}" rx="2"/>')
    bars = "".join(bars)
    width = right - left
    style = (
        ".turn{animation:turn 6s linear infinite}@keyframes turn{to{transform:rotate(-360deg)}}"
        f".play{{transform:translateX({width * 0.62:.0f}px);animation:play 24s linear -11s infinite}}"
        f"@keyframes play{{from{{transform:translateX(0)}}to{{transform:translateX({width}px)}}}}"
    )
    body = (
        f'<rect x="1" y="1" width="1198" height="396" rx="24" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="2"/>'
        + name(left + 9, 66, c)
        + f'<text x="{left}" y="236" font-size="32" fill="{c["text"]}">Tools for live streams and MKV files</text>'
        + cassette(846, 62, c)
        + f'<g fill="{c["dim"]}">{bars}</g>'
        + f'<clipPath id="p"><rect class="play" x="{left - width}" y="290" width="{width}" height="96"/></clipPath>'
        + f'<g fill="{c["hot"]}" clip-path="url(#p)">{bars}</g>'
        + f'<g class="play"><rect x="{left - 1.5}" y="296" width="3" height="84" rx="1.5" fill="{c["text"]}"/>'
        + f'<circle cx="{left}" cy="296" r="7" fill="{c["text"]}"/></g>'
    )
    return svg(1200, 398, "Pheromir: tools for live streams and MKV files", style, body)


def card(c, title, lines, language, picture, style):
    text = "".join(f'<text x="28" y="{262 + i * 27}" font-size="20" fill="{c["soft"]}">{line}</text>' for i, line in enumerate(lines))
    body = (
        f'<rect x="1" y="1" width="398" height="348" rx="20" fill="{c["bg"]}"/>'
        f'<path d="M1 184V21A20 20 0 0 1 21 1H379A20 20 0 0 1 399 21V184Z" fill="{c["deep"]}"/>'
        f'<path d="M1 184H399" stroke="{c["line"]}" stroke-width="2"/>'
        f'<rect x="1" y="1" width="398" height="348" rx="20" fill="none" stroke="{c["line"]}" stroke-width="2"/>{picture}'
        f'<text x="28" y="228" font-size="26" font-weight="600" fill="{c["text"]}">{title}</text>{text}'
        f'<text x="28" y="326" font-size="18" fill="{c["soft"]}">{language}</text>'
    )
    return svg(400, 350, f"{title}: {' '.join(lines)}", style, body)


def plugins(c):
    """Segments of a stream that come in one after the other."""
    pieces = "".join(
        f'<rect x="{-28 + i * 60}" y="72" width="52" height="58" rx="7" fill="{c["hot"] if i % 5 == 3 else c["dim"]}"/>' for i in range(14)
    )
    holes = "".join(f'<rect x="{-20 + i * 30}" y="{y}" width="14" height="8" rx="2" fill="{c["line"]}"/>' for i in range(27) for y in (54, 140))
    picture = (
        f'<clipPath id="f"><rect x="28" y="44" width="344" height="116" rx="12"/></clipPath>'
        f'<rect x="28" y="44" width="344" height="116" rx="12" fill="{c["bg"]}"/>'
        f'<g clip-path="url(#f)"><g class="run">{pieces}{holes}</g></g>'
        f'<circle class="live" cx="36" cy="25" r="7" fill="{c["hot"]}"/><text x="52" y="32" font-size="18" fill="{c["soft"]}">recording</text>'
    )
    style = (
        ".run{animation:run 40s linear infinite}@keyframes run{from{transform:translateX(0)}to{transform:translateX(-300px)}}"
        ".live{animation:live 2s ease-in-out infinite}@keyframes live{50%{opacity:.35}}"
    )
    return card(c, "Tapedeck-Plugins", ["More services for Tapedeck,", "the stream recorder"], "Rust", picture, style)


def tags(c):
    """The tracks of a file, ticked one after the other."""
    rows = []
    for i, (kind, value) in enumerate([("video", 150), ("audio", 106), ("subtitles", 128)]):
        y = 26 + i * 48
        rows.append(
            f'<rect x="28" y="{y}" width="344" height="38" rx="9" fill="{c["bg"]}"/>'
            f'<rect x="38" y="{y + 9}" width="20" height="20" rx="5" fill="{c["hot"]}"/>'
            f'<path class="tick t{i}" d="M43 {y + 19}l4 4l7 -8" pathLength="1" fill="none" stroke="{c["on"]}" stroke-width="3" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="72" y="{y + 25.5}" font-size="18" fill="{c["text"]}">{kind}</text>'
            f'<rect x="{362 - value}" y="{y + 15}" width="{value}" height="8" rx="4" fill="{c["dim"]}"/>'
        )
    style = ".tick{stroke-dasharray:1;animation:tick 6s ease-out infinite}@keyframes tick{0%,8%{stroke-dashoffset:1;opacity:0}9%{opacity:1}16%,92%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}"
    style += ".t0{animation-delay:-1.5s}.t1{animation-delay:-1s}.t2{animation-delay:-.5s}"
    return card(c, "pyBatchMKVPropEdit", ["Edits the properties of many", "MKV files at once"], "Python", "".join(rows), style)


def tv(c):
    """A television that plays."""
    picture = (
        f'<rect x="92" y="22" width="216" height="126" rx="12" fill="{c["bg"]}" stroke="{c["dim"]}" stroke-width="5"/>'
        f'<path d="M166 166H234M200 148V166" stroke="{c["dim"]}" stroke-width="6" stroke-linecap="round"/>'
        f'<circle cx="200" cy="74" r="27" fill="{c["hot"]}"/><path d="M192.500 61.500V86.500L213 74Z" fill="{c["on"]}" stroke="{c["on"]}" stroke-width="3" stroke-linejoin="round"/>'
        f'<rect x="112" y="124" width="176" height="7" rx="3.500" fill="{c["dim"]}"/>'
        f'<rect class="bar" x="112" y="124" width="176" height="7" rx="3.500" fill="{c["hot"]}"/>'
    )
    style = (
        ".bar{transform-origin:112px 0;transform:scaleX(.55);animation:bar 14s linear -6s infinite}"
        "@keyframes bar{from{transform:scaleX(.03)}to{transform:scaleX(1)}}"
    )
    return card(c, "Kodeck", ["Watch Tapedeck’s recordings", "on the TV with Kodi"], "Python", picture, style)


def grid(c):
    """Ten streams in rows of 3, 4 and 3, one of them picked at a time."""
    tiles = []
    for row, columns in enumerate([3, 4, 3]):
        width = (344 - (columns - 1) * 8) / columns
        for column in range(columns):
            i = len(tiles)
            x, y = 28 + column * (width + 8), 24 + row * 48
            tiles.append(
                f'<rect x="{x:.1f}" y="{y}" width="{width:.1f}" height="40" rx="7" fill="{c["dim"]}"/>'
                f'<rect class="on" style="animation-delay:{(i * 7 % 10) * 1.2 - 12:.1f}s" x="{x:.1f}" y="{y}" width="{width:.1f}" height="40" rx="7" '
                f'fill="{c["hot"]}" opacity="{int(i == 4)}"/>'
            )
    style = ".on{animation:on 12s linear infinite}@keyframes on{0%{opacity:0}2%,9%{opacity:1}12%,100%{opacity:0}}"
    return card(c, "ChaturGrid", ["Up to 10 Chaturbate streams", "side by side, as a userscript"], "JavaScript", "".join(tiles), style)


def mux(c):
    """Separate files that become one."""
    files = []
    for i, kind in enumerate(["video", "audio", "subtitles"]):
        y = 45 + i * 48
        files.append(
            f'<path id="r{i}" d="M150 {y}C200 {y} 200 93 254 93" fill="none" stroke="{c["dim"]}" stroke-width="4"/>'
            f'<path class="flow" style="animation-delay:{-i * 0.8}s" d="M150 {y}C200 {y} 200 93 254 93" pathLength="100" fill="none" '
            f'stroke="{c["hot"]}" stroke-width="4" stroke-linecap="round"/>'
            f'<rect x="28" y="{y - 19}" width="122" height="38" rx="9" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="2"/>'
            f'<text x="44" y="{y + 6.5}" font-size="18" fill="{c["text"]}">{kind}</text>'
        )
    picture = "".join(files) + (
        f'<rect x="254" y="51" width="118" height="84" rx="14" fill="{c["hot"]}"/>'
        f'<text x="313" y="102" font-size="26" font-weight="600" text-anchor="middle" fill="{c["on"]}">MKV</text>'
    )
    style = ".flow{stroke-dasharray:14 200;stroke-dashoffset:-40;animation:flow 2.4s linear infinite}@keyframes flow{from{stroke-dashoffset:14}to{stroke-dashoffset:-100}}"
    return card(c, "mkv-muxing-batch-gui", ["Muxes many MKV files at once,", "my fork with fixes and extras"], "Python", picture, style)


here = Path(__file__).parent
for theme, colors in THEMES.items():
    for file, draw in {"hero": hero, "plugins": plugins, "tv": tv, "grid": grid, "tags": tags, "mux": mux}.items():
        (here / f"{file}-{theme}.svg").write_text(draw(colors), encoding="utf-8", newline="\n")
