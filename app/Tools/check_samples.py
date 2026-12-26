"""Check the initial travel fixtures and the resources they reference."""
from pathlib import Path
import json

app = Path(__file__).resolve().parents[1] / "Globe"
trips = json.loads((app / "Resources" / "Trips.json").read_text())
regions = {r["code"] for r in json.loads((app / "Resources" / "Regions.json").read_text())}
assert len(trips) == len({trip["id"] for trip in trips}) == 20
dates = [(trip["year"], trip["month"]) for trip in trips]
assert dates == sorted(dates, reverse=True)
states = set()
count = 0
for trip in trips:
    code = trip["id"]
    assert code == "US" or code in regions, code
    assert 1 <= trip["month"] <= 12
    cities = trip["cities"]
    assert cities and len(cities) == len({city["name"] for city in cities})
    for city in cities:
        assert -90 <= city["latitude"] <= 90 and -180 <= city["longitude"] <= 180
        if code == "US":
            assert city["region"] in regions and city["region"].startswith("US-")
            states.add(city["region"])
        count += 1
    folder = app / "Assets.xcassets" / f"Vinyl-{code}.imageset"
    entries = json.loads((folder / "Contents.json").read_text())["images"]
    assert any((folder / image["filename"]).is_file() for image in entries if "filename" in image)
assert len(states) == 23 and count == 165
print(f"Verified {len(trips)} trips and sticker assets, {len(states)} states and {count} cities")
