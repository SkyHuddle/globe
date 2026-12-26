"""Render the Places index from the same Natural Earth source as the globe."""
from hashlib import sha256
import json

import shapely as geo
from shapely.geometry import shape

from generate import COLORS, OUT, SOURCE, thumbnail

source = (SOURCE / "countries.geojson").read_bytes()
assert sha256(source).hexdigest() == "239eec57ac17f100a11e2536cffc56752c318b50ae765b0918ff7aab4ce8f255"
needed = {row["id"] for row in json.loads((OUT / "Trips.json").read_text())}
# Crop out distant island groups in these small decorative previews.
bounds = {
    "US": (-126, 24, -66, 50), "AU": (112, -45, 154, -10),
    "ES": (-10, 35, 5, 44), "PT": (-10, 36, -6, 43),
    "NL": (3, 50, 8, 55), "GB": (-9, 49, 3, 61),
}
for row in json.loads(source)["features"]:
    meta = row["properties"]
    code = meta["ISO_A2_EH"]
    if code not in needed:
        continue
    pieces = geo.get_parts(shape(row["geometry"]))
    if code in bounds:
        pieces = pieces[geo.within(geo.centroid(pieces), geo.box(*bounds[code]))]
    name = f"Coast-{code}"
    folder = OUT.parent / "Assets.xcassets" / (name + ".imageset")
    folder.mkdir(exist_ok=True)
    thumbnail(code, name, COLORS[meta["CONTINENT"]], pieces)
    catalog = {"info": {"author": "xcode", "version": 1},
               "images": [{"idiom": "universal", "filename": name + ".png"}]}
    (folder / "Contents.json").write_text(json.dumps(catalog, indent=2) + "\n")
    needed.remove(code)
assert not needed, needed
