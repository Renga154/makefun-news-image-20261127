"""Typeset the front page, then rasterize the SVG and the judging preview."""

import argparse
from collections import Counter
from functools import cache
import gzip
from html import escape
from io import BytesIO
import json
from pathlib import Path
import subprocess

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from PIL import Image

from scenes import scene
from world import LAND, contains

BUILD = Path(__file__).resolve().parent
ROOT = BUILD.parent
FONT_DIR = Path("/usr/share/fonts/truetype/noto")
PAPER = "#faf5e9"
INK = "#172c36"
MUTED = "#415660"
RULE = "#c8c6b9"
COLORS = {
    "Europe": "#356177",
    "Middle East": "#9a4d33",
    "North America": "#72536c",
    "Africa": "#815f29",
    "World": "#54613b",
    "East Asia": "#a1434a",
    "South Asia": "#756140",
    "Oceania": "#27695e",
    "South East Asia": "#386d73",
}
STATUS = {"CONFIRMED": "C", "REPORTED": "R", "CLAIM": "!"}


class Typeface:
    def __init__(self, filename):
        font = TTFont(FONT_DIR / filename)
        self.glyphs = font.getGlyphSet()
        self.cmap = font.getBestCmap()
        self.units = font["head"].unitsPerEm

    @cache
    def glyph(self, char):
        glyph = self.glyphs[self.cmap[ord(char)]]
        pen = SVGPathPen(self.glyphs)
        glyph.draw(pen)
        return pen.getCommands(), glyph.width

    def width(self, string, size):
        return sum(self.glyph(char)[1] for char in string) * size / self.units


class Page:
    def __init__(self):
        self.serif = Typeface("NotoSerifDisplay-CondensedBold.ttf")
        self.sans = Typeface("NotoSansDisplay-CondensedSemiBold.ttf")
        self.bold = Typeface("NotoSansDisplay-CondensedBold.ttf")
        self.parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1024" '
                      'height="1024" viewBox="0 0 1024 1024">']

    def rect(self, x, y, width, height, color):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="{color}"/>')

    def circle(self, x, y, radius, color):
        self.parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius}" fill="{color}"/>')

    def line(self, x1, y1, x2, y2, color, width=1):
        self.parts.append(f'<path d="M{x1:.2f} {y1:.2f}L{x2:.2f} {y2:.2f}" '
                          f'stroke="{color}" stroke-width="{width}"/>')

    def text(self, x, y, string, size, *, face=None, color=INK, width=None, align="left"):
        face = face or self.sans
        measured = face.width(string, size)
        assert size >= 12, string
        assert width is None or measured <= width, (string, measured, width)
        if align == "right":
            x -= measured
        elif align == "center":
            x -= measured / 2
        assert x >= 0 and x + measured <= 1024 and size <= y <= 1024, string

        # Outline type so the SVG rasterizer and width checks use identical fonts.
        scale = size / face.units
        self.parts.append(f'<g aria-label="{escape(string, quote=True)}" font-size="{size}" '
                          f'fill="{color}" transform="translate({x:.3f} {y}) scale({scale} {-scale})">')
        cursor = 0
        for char in string:
            path, advance = face.glyph(char)
            if path:
                self.parts.append(f'<path transform="translate({cursor} 0)" d="{path}"/>')
            cursor += advance
        self.parts.append("</g>")

    def headline(self, x, y, string):
        words = string.split()
        width = 211
        if self.serif.width(string, 26) <= width:
            self.text(x, y + 15, string, 26, face=self.serif, width=width)
            return

        splits = [(" ".join(words[:i]), " ".join(words[i:])) for i in range(1, len(words))]
        lengths = lambda pair: [self.serif.width(line, 26) for line in pair]
        lines = min(splits, key=lambda pair: max(lengths(pair)))
        for row, line in enumerate(lines):
            self.text(x, y + row * 25, line, 26, face=self.serif, width=width)


def draw_header(page, data):
    page.rect(0, 0, 1024, 1024, PAPER)
    page.rect(16, 14, 992, 4, INK)
    page.text(16, 62, data["masthead"], 51, face=page.serif)
    page.text(1008, 60, data["date"], 26, face=page.serif, align="right")
    page.rect(16, 72, 992, 22, INK)
    counts = "     /     ".join(f"{n} {label.upper()}" for label, n in data["counts"].items())
    page.text(512, 88, counts, 16, face=page.bold, align="center", color=PAPER)
    for index, region in enumerate(data["regions"]):
        name = region["name"]
        x = 16 + 110 * index
        page.rect(x, 98, 108, 18, COLORS[name])
        page.text(x + 54, 111, f'{name} {region["count"]}', 13, face=page.bold,
                  color="#ffffff", width=104, align="center")


def draw_leads(page, leads):
    for index, story in enumerate(leads):
        x = 16 + 250 * (index % 4)
        y = 124 + 193 * (index // 4)
        accent = COLORS[story["region"]]
        page.parts.append(f'<svg x="{x}" y="{y}" width="240" height="120" '
                          f'viewBox="0 0 240 120">{scene(story["number"], accent)}</svg>')
        page.rect(x, y + 123, 240, 2, accent)
        page.rect(x, y + 131, 25, 22, accent)
        page.text(x + 12.5, y + 147, str(story["number"]), 15,
                  face=page.bold, color="#ffffff", align="center")
        page.headline(x + 29, y + 145, story["headline"])
        label = story.get("display_label", story["label"])
        page.text(x, y + 186, STATUS[label], 14, face=page.bold, color=accent)
        page.text(x + 14, y + 186, story["standfirst"], 14, width=226)


def draw_map(page, leads):
    page.text(16, 723, "THE LEADS ON THE MAP", 16, face=page.bold)
    page.rect(16, 730, 274, 153, "#e8eee8")

    def project(longitude, latitude):
        return 25 + (longitude + 180) * 0.71, 739 + (83 - latitude) * 0.89

    for latitude in range(-53, 84, 4):
        for longitude in range(-178, 180, 5):
            if any(contains(polygon, longitude, latitude) for polygon in LAND):
                px, py = project(longitude, latitude)
                page.circle(px, py, 1.15, "#8a9e99")

    offsets = {
        1: (17, -18), 2: (-14, 11), 3: (19, -16), 4: (-7, -18), 5: (15, 4),
        6: (-13, 18), 9: (-22, -6), 10: (7, 21), 12: (5, 16),
    }
    pins = []
    for story in leads:
        number = story["number"]
        x, y = project(story["longitude"], story["latitude"])
        dx, dy = offsets.get(number, (0, 0))
        color = COLORS[story["region"]]
        page.line(x, y, x + dx, y + dy, color, 1.1)
        page.circle(x, y, 1.7, color)
        pins.append((x + dx, y + dy, number, color))
    for x, y, number, color in pins:
        page.circle(x, y, 9.3, PAPER)
        page.circle(x, y, 8.3, color)
        page.text(x, y + 4.3, str(number), 12, face=page.bold,
                  color="#ffffff", align="center")


def draw_briefs(page, stories):
    page.text(302, 723, "ALSO AROUND THE WORLD", 16, face=page.bold)
    rows = 10
    for index, story in enumerate(stories):
        x = 302 + 238 * (index // rows)
        y = 742 + 15.5 * (index % rows)
        accent = COLORS[story["region"]]
        page.line(x, y + 4, x + 230, y + 4, RULE)
        page.rect(x, y - 10, 3, 10, accent)
        page.text(x + 8, y, str(story["number"]), 14, face=page.bold, color=accent)
        page.text(x + 27, y, story["headline"], 14, width=186)
        page.text(x + 230, y, STATUS[story["label"]], 13, face=page.bold,
                  color=accent, align="right")


def draw_footer(page, data):
    page.rect(16, 890, 992, 2, INK)
    page.rect(16, 897, 485, 62, "#f1e8d8")
    page.text(24, 911, "DATE CHECK", 14, face=page.bold)
    for index, item in enumerate(data["excluded"]):
        x = 24 + 238 * (index // 3)
        y = 926 + 14 * (index % 3)
        label = f'{item["headline"]} · {item["date_note"]}'
        page.text(x, y, label, 14, width=233)

    page.text(512, 911, "REPORTED TIMES", 14, face=page.bold)
    times = {item["number"]: item["time"] for item in data["times"]}
    page.text(512, 925, f'1 Brent intraday {times[1]}  /  3 Ukraine Air Force {times[3]} local', 13)
    page.text(512, 939, f'6 Nigeria {times[6]}  /  12 CPTPP {times[12]}  ·  Reuters wires', 13)

    for index, note in enumerate(data["lead_notes"]):
        page.text(512, 953 + 14 * index, note, 12, width=496)

    page.text(16, 974, "   /   ".join(
        f'{STATUS[item["label"]]} {item["label"]} · {item["definition"]}'
        for item in data["legend"]), 13, face=page.bold)
    page.text(16, 991, data["methodology"], 13)
    page.text(16, 1008, "Sources  " + " · ".join(data["footer_sources"]), 13, width=992)
    page.rect(16, 1015, 992, 3, INK)


def render(image_directory=ROOT):
    with gzip.open(BUILD / "svg-data.json.gz", "rt", encoding="utf-8") as source:
        data = json.load(source)
    stories = data["leads"] + data["briefs"]
    fields = {field for story in stories for field in story["field"].split(" / ")}
    regions = Counter(story["region"] for story in stories)
    assert len(data["leads"]) == 12 and len(data["briefs"]) == 30
    assert [story["number"] for story in stories] == list(range(1, len(stories) + 1))
    assert data["counts"] == {"stories": len(stories), "regions": len(regions), "fields": len(fields)}
    assert max(regions.values()) <= 6
    assert regions == {
        region["name"]: region["count"] for region in data["regions"]
    }
    page = Page()
    draw_header(page, data)
    draw_leads(page, data["leads"])
    draw_map(page, data["leads"])
    draw_briefs(page, data["briefs"])
    draw_footer(page, data)
    svg = BUILD / "front.svg"
    svg.write_text("\n".join(page.parts + ["</svg>"]) + "\n", encoding="utf-8")
    raster = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(svg), "-frames:v", "1",
         "-threads", "1", "-f", "image2pipe", "-vcodec", "png", "pipe:1"],
        check=True, capture_output=True,
    ).stdout
    jpeg = image_directory / "entry.jpg"
    with Image.open(BytesIO(raster)) as rendered:
        assert rendered.size == (1024, 1024)
        rendered.convert("RGB").save(jpeg, quality=94, subsampling=0, optimize=True)
    with Image.open(jpeg) as image:
        image.load()
        image.resize((300, 300), Image.Resampling.LANCZOS).save(image_directory / "entry-300.png")
    assert jpeg.stat().st_size <= 1024 * 1024


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image_directory", nargs="?", type=Path, default=ROOT)
    render(parser.parse_args().image_directory)
