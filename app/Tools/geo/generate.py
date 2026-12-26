"""Rebuild the offline Stage 1 art and geometry. See README.md for inputs."""
from hashlib import sha256
import json
from pathlib import Path
import random
import struct
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import shapely as geo
from shapely.geometry import shape

SOURCE = Path(sys.argv[1])
OUT = Path(__file__).resolve().parents[2] / "Globe" / "Resources"
WIDTH, HEIGHT = 8192, 4096
COLORS = {
    "North America": "#FF6A5A", "South America": "#34D17F", "Europe": "#FFC53D",
    "Africa": "#FF9A3D", "Asia": "#9B8CFF", "Oceania": "#FF7AB8",
}
# Neutral slate for Antarctica and offshore shapes without a palette assignment.
SLATE = "#678094"
# Temporary ink choices where Natural Earth labels the continent as open ocean.
ISLAND_INK = {"TF": "Africa", "SC": "Africa", "HM": "Oceania", "SH": "Africa",
              "MU": "Africa", "IO": "Asia", "MV": "Asia", "GS": "South America",
              "NE-CLP": "North America"}


def regions():
    for row in json.loads((SOURCE / "countries.geojson").read_bytes())["features"]:
        meta = row["properties"]
        if meta["ADM0_A3"] == "USA":
            continue  # draw the constituent state meshes instead
        code = meta["ISO_A2"]
        if code == "-99":
            code = meta["ISO_A2_EH"]
            if meta["ADM0_A3"] not in {"FRA", "NOR", "KOS"}:
                code = "NE-" + meta["ADM0_A3"]
        continent = ISLAND_INK.get(code, meta["CONTINENT"])
        yield code, meta["NAME_EN"], COLORS.get(continent, SLATE), shape(row["geometry"])
    for row in json.loads((SOURCE / "states.geojson").read_bytes())["features"]:
        meta = row["properties"]
        if meta["adm0_a3"] == "USA":
            yield meta["iso_3166_2"], meta["name"], COLORS["North America"], shape(row["geometry"])


def triangulate(pieces):
    # Clip to 2-degree cells so triangles lie entirely above the unit sphere
    # when projected to radius 1.002. Preserve holes, islands and the dateline.
    cells = []
    for polygon in pieces:
        west, south, east, north = polygon.bounds
        if max(east - west, north - south) <= 2:
            cells.append(polygon)
            continue
        x, y = np.meshgrid(np.arange(2 * np.floor(west / 2), east, 2),
                           np.arange(2 * np.floor(south / 2), north, 2))
        boxes = geo.box(x.ravel(), y.ravel(), x.ravel() + 2, y.ravel() + 2)
        clipped = geo.intersection(boxes[geo.intersects(boxes, polygon)], polygon)
        cells.extend(clipped[geo.area(clipped) > 0])
    tris = geo.get_parts(geo.constrained_delaunay_triangles(cells))
    vertices = geo.get_coordinates(tris).astype("<f4").reshape(-1, 4, 2)[:, :3]
    u = vertices[:, 1] - vertices[:, 0]
    v = vertices[:, 2] - vertices[:, 0]
    area = u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0]
    vertices[area < 0] = vertices[area < 0, ::-1]
    vertices = vertices[area != 0]
    assert len(vertices) and np.isfinite(vertices).all()
    assert np.max(np.ptp(vertices, axis=1)) < 2.001
    assert np.isclose(np.abs(area).sum() / 2, geo.area(pieces).sum(), rtol=.01)
    return vertices


def bake_texture(land, lines):
    # Preserve Blue Marble's local topographic detail under the flat v9 inks.
    size = WIDTH, HEIGHT
    relief = Image.open(SOURCE / "BlueMarble.jpg").convert("L").resize(size)
    ink = land.resize(size, Image.Resampling.LANCZOS)
    mask = ink.getchannel("A")
    sea = Image.composite(Image.new("RGB", size, "#2B9AD6"),
                          Image.new("RGB", size, "#1656A8"),
                          mask.filter(ImageFilter.GaussianBlur(14)).point(lambda v: min(255, v * 2)))
    sea.paste(ink, mask=mask)
    detail = np.asarray(relief, dtype=np.int16) - np.asarray(relief.filter(ImageFilter.GaussianBlur(12)))
    pixels = np.asarray(sea).astype(np.int16)
    pixels += np.clip(detail * 0.35, -28, 28).astype(np.int16)[:, :, None]
    result = Image.fromarray(np.clip(pixels, 0, 255).astype("uint8"))
    result.paste("white", (0, 0, *size), lines.resize(size, Image.Resampling.LANCZOS))
    result.save(OUT / "Earth.jpg", quality=94, subsampling=0)
    return mask


def sample_pins(mask):
    rng = random.Random(420)
    pins = []
    while len(pins) < 300:
        x = rng.randrange(WIDTH)
        y = rng.randrange(HEIGHT // 8, HEIGHT * 5 // 6)
        if mask.getpixel((x, y)) < 240:
            continue
        pins.append(dict(latitude=round(90 - (y + .5) * 180 / HEIGHT, 5),
                         longitude=round((x + .5) * 360 / WIDTH - 180, 5)))
    (OUT / "Pins.json").write_text(json.dumps(pins, indent=2) + "\n")


def thumbnail(code, name, tint, pieces):
    # Keep the four reference sites readable on small zoom shortcuts.
    boxes = {"FR": (-6, 41, 10, 52), "JP": (128, 30, 146, 46)}
    if code in boxes:
        pieces = pieces[geo.within(geo.centroid(pieces), geo.box(*boxes[code]))]
    west, south, east, north = geo.total_bounds(pieces)
    aspect = np.cos(np.deg2rad(.5 * (north + south)))
    if code == "MV":
        aspect = 2.8  # spread the chain slightly at icon scale
    scale = 660 / max(aspect * (east - west), north - south)
    ink = Image.new("RGBA", (800, 800))
    brush = ImageDraw.Draw(ink)
    for poly in pieces:
        coords = geo.get_coordinates(poly.exterior)
        xy = (coords - [west, north]) * [aspect * scale, -scale] + 70
        if code == "MV":
            brush.circle(tuple(xy.mean(axis=0)), 32, fill=tint)
        elif poly.area > .007:
            brush.polygon(xy.round().astype(int).ravel().tolist(), fill=tint)
    border = ink.getchannel("A").filter(ImageFilter.MaxFilter(31))
    thumb = Image.new("RGBA", ink.size, "white")
    thumb.putalpha(border)
    thumb.alpha_composite(ink)
    thumb = thumb.crop(thumb.getbbox())
    thumb.thumbnail((256, 256), Image.Resampling.LANCZOS)
    thumb.save(OUT.parent / "Assets.xcassets" / (name + ".imageset") / (name + ".png"))


def main():
    for name, digest in [
        ("countries.geojson", "239eec57ac17f100a11e2536cffc56752c318b50ae765b0918ff7aab4ce8f255"),
        ("states.geojson", "22d0e3ad85eb3e27f17cabf8ba2d50e554fbc27a87796ff891d958185da62fb5"),
        ("BlueMarble.jpg", "f76d7b94445e8975a755c849ddaa93ed07b7e01118fb0b7e6bc5546a68c18d5c"),
    ]:
        if sha256((SOURCE / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"{name} changed. Review new data before rebaking.")
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for code, name, tint, geometry in regions():
        geometry = geo.make_valid(geometry)
        parts = geo.get_parts(geo.get_parts(geometry))
        parts = parts[geo.area(parts) > 0]
        # Retain even tiny shapes when the entire unit is small.
        parts = parts[geo.area(parts) >= min(.0002, geo.area(parts).max() * .00001)]
        rows.append((code, name, tint, geo.simplify(parts, .017)))
    assert len({r[0] for r in rows}) == len(rows) == 308
    assert len([r for r in rows if r[0].startswith("US-")]) == 51
    for code, name, tint, parts in rows:
        if code in {"FR", "JP", "MV", "US-IL"}:
            thumbnail(code, name, tint, parts)
    with (OUT / "Regions.bin").open("wb") as stream:
        stream.write(struct.pack("<I", len(rows)))
        for code, name, tint, parts in rows:
            vertices = triangulate(parts)
            stream.write(struct.pack("<I", len(vertices) * 3))
            stream.write(vertices.tobytes())
        print("Geometry bytes", stream.tell(), flush=True)
    index = [dict(code=code, name=name) for code, name, _, _ in rows]
    (OUT / "Regions.json").write_text(json.dumps(index, indent=2) + "\n")

    # Largest polygons first, then enclaves and islands. Separate outline pass.
    land = Image.new("RGBA", (WIDTH * 2, HEIGHT * 2))
    lines = Image.new("L", land.size)
    paint, stroke = ImageDraw.Draw(land), ImageDraw.Draw(lines)
    shapes = [(poly, tint) for _, _, tint, parts in rows for poly in parts]
    for poly, tint in sorted(shapes, key=lambda p: -p[0].area):
        for i, ring in enumerate([poly.exterior, *poly.interiors]):
            vertices = (geo.get_coordinates(ring) + [180, -90]) * [WIDTH / 180, -HEIGHT / 90]
            points = vertices.round().astype(int).ravel().tolist()
            paint.polygon(points, fill=tint if i == 0 else (0, 0, 0, 0))
            if poly.area > .015:
                stroke.line(points, fill=210, width=3)
    # Make tiny ocean islands legible at the atlas resolution, like v9.
    for code, name, tint, parts in rows:
        if code == "MV":
            for center in geo.get_coordinates(geo.centroid(parts)):
                point = tuple((center + [180, -90]) * [WIDTH / 180, -HEIGHT / 90])
                paint.circle(point, 4, fill=tint, outline="white", width=1)
    sample_pins(bake_texture(land, lines))


if __name__ == "__main__":
    main()
