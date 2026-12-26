"""Bake the neutral terrain and country lookup used by WorldSurface.metal.

Run with the same source directory and dependencies as generate.py. This
is offline asset preparation only. Never interpolate the red ID channel.
"""
from hashlib import sha256
import json

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import shapely as geo

from generate import SOURCE, OUT, regions

# One-based index shared with OrbitInk in OrbitCamera.swift. Keep continental
# groups contiguous, since the shader uses the ranges to choose its palette.
CODES = "US CA MX BS CR PE CO BR FR GB IS IT ES PT NL DE GR MA JP AU".split()
W, H, AA = 4096, 2048, 3
SIZE = W, H


def verify_inputs():
    for name, digest in [
        ("countries.geojson", "239eec57ac17f100a11e2536cffc56752c318b50ae765b0918ff7aab4ce8f255"),
        ("states.geojson", "22d0e3ad85eb3e27f17cabf8ba2d50e554fbc27a87796ff891d958185da62fb5"),
        ("BlueMarble.jpg", "f76d7b94445e8975a755c849ddaa93ed07b7e01118fb0b7e6bc5546a68c18d5c"),
    ]:
        if sha256((SOURCE / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Review the updated {name} before rebuilding")
    assert set(CODES) == {t["id"] for t in json.loads((OUT / "Trips.json").read_bytes())}


def masks():
    land, ids, outlines = [Image.new("L", (W * AA, H * AA)) for _ in range(3)]
    paint, index, edge = map(ImageDraw.Draw, (land, ids, outlines))
    parts = []
    for code, _, _, feature in regions():
        if code.startswith("US-"):
            code = "US"
        for poly in geo.get_parts(feature):
            if poly.area > .00015:
                parts.append((poly, code))
    for poly, code in sorted(parts, key=lambda row: -row[0].area):
        value = (CODES.index(code) + 1) * 8 if code in CODES else 0
        for i, ring in enumerate([poly.exterior, *poly.interiors]):
            xy = (geo.get_coordinates(ring) + [180, -90]) * [W * AA / 360, -H * AA / 180]
            points = (xy - .5).round().astype(int).ravel().tolist()
            paint.polygon(points, fill=255 if i == 0 else 0)
            index.polygon(points, fill=value if i == 0 else 0)
            if poly.area > .012:
                edge.line(points, fill=144 if code == "US" else 255,
                          width=2 if code == "US" else 3, joint="curve")
    # IDs are discrete. Average only coverage and the white hairlines.
    labels = ids.resize(SIZE, Image.Resampling.NEAREST)
    # A shoreline texel centred in water may still contain partial land
    # coverage. Preserve the local code without expanding the coverage.
    coastal = np.array(labels)
    samples = np.asarray(ids)
    for dy in range(AA):
        for dx in range(AA):
            np.copyto(coastal, samples[dy::AA, dx::AA], where=coastal == 0)
    labels = Image.fromarray(coastal)
    fill = ids.point(lambda x: 255 if x else 0).resize(SIZE, Image.Resampling.BOX)
    lines = outlines.resize(SIZE, Image.Resampling.BOX)
    assert set(np.unique(labels)) == set(range(0, (len(CODES) + 1) * 8, 8))
    Image.merge("RGB", (labels, fill, lines)).save(OUT / "OrbitIDs.png")
    return land.resize(SIZE, Image.Resampling.LANCZOS), lines


def relief(land, lines):
    def array(image):
        return np.asarray(image, dtype=np.float32)

    def blur(image, radius):
        return array(image.filter(ImageFilter.GaussianBlur(radius)))

    def mix(a, b, amount):
        return a + (b - a) * amount[..., None]

    terrain = Image.open(SOURCE / "BlueMarble.jpg").resize(SIZE, Image.Resampling.LANCZOS)
    lum = terrain.convert("L")
    hills = np.clip(array(lum) - blur(lum, 3.4), -47, 47)
    grain = np.clip(array(lum) - blur(lum, 1.2), -23, 23)
    tone = np.clip((blur(lum, 5) - 88) * .14, -12, 12)
    value = np.clip(hills * .86 + grain * .41 + tone, -45, 51)
    slate = np.array([100, 128, 151], np.float32) + value[..., None]
    shallows = np.clip((array(terrain.getchannel("B")) - 55) / 95, 0, 1)
    ocean = np.array([14, 65, 141], np.float32) + shallows[..., None] * np.array([15, 44, 51], np.float32)
    ocean += np.clip(grain * .79 + hills * .28, -16, 16)[..., None]
    ocean = mix(ocean, np.array([43, 154, 214], np.float32), np.minimum(.95, blur(land, 9) / 189))
    ocean = mix(ocean, np.array([94, 223, 244], np.float32), np.minimum(.9, blur(land, 2) / 172))
    base = mix(ocean, slate, array(land) / 255)
    base = mix(base, 255, array(lines) * (.17 / 255))
    Image.fromarray(base.clip(0, 255).astype("uint8")).save(
        OUT / "OrbitLand.jpg", quality=94, subsampling=0, optimize=True
    )


def verify_output():
    data = np.asarray(Image.open(OUT / "OrbitIDs.png"))
    assert data.shape == (H, W, 3)
    ids = data[..., 0]
    for code, lon, lat in [("JP", 139.69, 35.68), ("PT", -9.14, 38.72), ("FR", 2.35, 48.86),
                           ("US", -87.63, 41.88), ("BR", -47.93, -15.78)]:
        assert ids[int((90 - lat) * H / 180), int((180 + lon) * W / 360)] == (CODES.index(code) + 1) * 8
    assert ids[H // 2, W // 2] == 0
    print("Verified 20 country IDs, five landmark cities and open ocean")


if __name__ == "__main__":
    verify_inputs()
    relief(*masks())
    verify_output()
