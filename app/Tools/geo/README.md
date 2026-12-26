# Offline globe artwork

The app bundles the generated files. A normal build does not fetch data or run Python.

- Relief adapted from [Blue Marble, August 2004](https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/base-topography-bathymetry/), Reto Stöckli, NASA Earth Observatory. See [NASA media guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/). NASA does not endorse this app.
- Boundaries from [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/), 1:10m countries and US administrative areas, public domain.
- The 308 meshes represent drawing units. They include territories and disputed shapes. US state and DC outlines replace the US outline. None of these choices settle visit counts or border policies. The v9 palette uses temporary inks for offshore areas. Antarctica uses slate.
- Each triangle fits a two-degree cell. The binary starts with a little-endian UInt32 region count. Each region in Regions.json order starts with a UInt32 vertex count, followed by Float32 longitude and latitude pairs in degrees, counterclockwise triples. Coordinates and counts are little-endian.
- The equirectangular texture places north at the top and Greenwich in the middle. The baked colors also cover the base sphere to hide seams. Tiny Maldives islands use exaggerated dots for visibility. The shortcut icons simplify outlines further.
- Pins use a fixed random seed and land mask. They contain no travel history.

## Rebuild from the repository root

Use a scratch directory outside the checkout. Tested with Python 3.12 and the following packages for offline generation only. The script checks source hashes before writing the resources.

```sh
work=$(mktemp -d)
python3 -m venv "$work/venv"
"$work/venv/bin/python" -m pip install shapely==2.1.2 pillow==13.0.0 numpy==2.3.5
base=https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson
curl -fL "$base/ne_10m_admin_0_countries.geojson" -o "$work/countries.geojson"
curl -fL "$base/ne_10m_admin_1_states_provinces.geojson" -o "$work/states.geojson"
curl -fL https://assets.science.nasa.gov/content/dam/science/esd/eo/images/bmng/bmng-topography-bathymetry/august/world.topo.bathy.200408.3x5400x2700.jpg -o "$work/BlueMarble.jpg"
"$work/venv/bin/python" app/Tools/geo/generate.py "$work"
"$work/venv/bin/python" app/Tools/geo/place_icons.py "$work"
```

The Places thumbnails use the same inks. Some show a close crop of the main landmass for recognition at icon size. These are decorative thumbnails. Counts come from the trip records.
