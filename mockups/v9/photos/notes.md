# Photos: what happens after "Look in my photos"

Everything is sample data. The photos are the computer-made stand-ins from `assets/photos2`, cropped and slightly brightened; none is a real photo. Scripts in `/home/user/v2/screens9/`: 01 `q_photos_1b.py` (on `q_photos_1.py`), 02 and 06 `q_photos_2b.py` (on `q_photos_2.py`), 03 and 07 `q_photos_3.py`, 04 and 05 `q_photos_4.py`, 08 `q_photos_8b.py`, 09a and 09 `q_photos_9.py`, board `q_photos_board.py`. Shared: `q_photos_common.py`, `q_photos_art.py`.

## Sample numbers (the same on every screen)
| | Countries | States | Cities |
|---|---|---|---|
| Before (01, 02, 06, 08) | 19 | 23 | 6 |
| Found in photos (04) | 38 places in 13 countries, all ticked | | |
| Doubtful (05) | 4, not ticked, not in the 38 | | |
| After (07) | 19 | 23 | 44 |

The 38: Peru 3, Morocco 3, United Kingdom 4, Brazil 3, Mexico 3, Iceland 3, Portugal 4, United States 4, Costa Rica 2, Bahamas 1, Germany 2, Japan 3, Canada 3.
Screen 03 stops at 21 on the way there. Screens 09 and 09a are another story: a brand-new person, home only, then 12 more countries from photos = 13.

## The screens
- **01 The offer.** "Find places in my photos" is the heading, "Look in my photos" the button. Small photos float over our own flat map; one has already half become a yellow marker standing on Portugal, two others have landed as a green and a violet marker. The next group's heading, "No cities yet", looks out above the tab bar.
- **02 Before the system asks.** The photo is grey; only its place and its date are lit. Three short lines. "Continue" leads to the system's own question. "Pick a few photos instead", the quiet button under it, opens the system's photo picker, which needs no permission.
- **03 Looking.** "Found 21 places", and under it "So far, from your newest photos". Finds land on the globe as numbered markers. "Keep using the app" leaves it running; "Stop" ends it. It says "Nothing is added yet".
- **04 Found.** Each country has exactly the head of an opened country in the Places tab (sticker 74, name from x 120, same baselines, a 36 wide tick where the arrow stands), then its map with its cities marked. Each city has one photo, its month and year, and a tick on the photo's corner. The tick at the top right, where Places has its arrow, answers for the whole country. The button's number follows the ticks.
- **05 Were you here?** The end of the same list. Canada's map is drawn as Places opens it: British Columbia and Alberta lit, because the photos were taken there, the other provinces in slate. It is set larger than in Places, so the east runs off the card. Vancouver and Victoria are too close to tell apart and share one marker with a 2, as Marrakech and Essaouira do on 04. The doubtful places have the same rows as the sure ones: photo in full colour, place, country and year, and why we doubt it in five words. At the right a small map shows where it would go. What is missing says it is not ticked: the ring is empty and the marker is hollow. Germany and Portugal are lit (already visited); Ireland and Switzerland are slate with a lit yellow edge, so ticking them would add a country. Ticking one would make the button say "Add 39 places".
- **06 Nothing found.** Drawn for "you picked 12 photos and none has its place saved". It never asks for more photos. Other wording for the same sheet: full look, nothing found: "None of your photos has its place saved."; the person said no: no sheet at all, back to Places, and the offer is gone.
- **07 Added.** The Map with "38 places added" and Undo, which takes all 38 back at once.
- **08 Add a place.** One row right under the field, always there while the field is empty. The two actions in the list are 17 bold, places are 20 medium; all rows are 71 high. It goes away as soon as you type.
- **09a and 09 A CHOICE FOR THE OWNER.** See below.

## The choice: where should photos come in?
- **A, screens 01 to 07:** later, after the third city typed by hand. It fills in cities. First launch stays photo-free.
- **B, screens 09a and 09:** one quiet line on the first-launch wall. It ticks countries and fills in years at once, and our year wheel is empty without years. It can be ignored.
- My suggestion: do both. B for countries and years at the start, A for cities later.
- 09a and 09 are now exactly the wall of `first-launch/03` (same ball, turned a little so that North America and Europe both show, same order and rows of names, same search button and foot) plus one line under the question. The line cannot stand under the search button, which is at the bottom of the screen, so it stands above the names it will tick.
- Price of B: the names start 42 points lower, so one row fewer is in view. A name ticked by photos shows its year underneath; no tile changes its size or place.
- If the owner says no to B, 09a and 09 are dropped and `first-launch/03` stays as it is.
- On B, doubtful countries simply stay unticked. They could say "Were you here?" at the end of the wall; that is not drawn.

## Decisions
- "Small map tile above the rows" became "the whole card is the map", because that is how the Places tab opens a country and it looks far better.
- Ticks sit on the photo, not in a column at the right, so the map stays free.
- The doubtful card has the same blue ground as the others. Grey looked switched off. The empty ring, the hollow marker and the heading keep it apart.
- The two sheets (02, 06) end at y 849 like the date, place and Settings sheets. Both have a handle and a round x.
- Every marker is the globe's teardrop with its hairline edge; on 01 and 02 in a continent's colour.
- The offer card on 01 is 255 high, 8 under the field and 8 above the first tile, so that Peru's marker stands on land clear of the map's soft edge. The picture needs it. "Not now" removes it for good, because 08 is the lasting way in.
- 08 also shows Paris and London as suggestions for ticked countries with no cities. That is my addition; without it the sheet is half empty.

## Still weak
- 04 shows two countries at a time, so 38 places is a long scroll. The whole-country tick helps. A folded version for very large finds (over about 100) is not drawn.
- On 05, Canada is cut off in the east, so the country is not seen whole.
- An unticked place in a sure country is not drawn: photo dimmed, empty ring, its marker leaves the map.
- A brand-new country found in photos (Dublin, Geneva) would also bring a sticker. That message is not drawn.
- The system's permission question is not drawn.
- To test on a real phone: that a picked photo still carries its place without permission, and speed with a very large library.

## Fits with the other folders
- **01** is the source of `first-launch/08-photos-later.png`, which is copied from it.
- **08** has the design of `map-tab/03b-add-stays-open.png`; the photo row is the same pixel for pixel. The two are not the same picture: 08 is the sheet just opened by someone with 6 cities ("Cancel", Paris and London), 03b is after Lisle was added ("Done", 165 cities).
- Dates under city names use plain zeros, like every other year in the app.
- **09 and 09a** take their wall, gaps (8 and 8) and foot from `first-launch/03`, and follow it when it changes.

## Last fixes, 26 December
- **03 and 07** stand on the globe itself, drawn by the same function as the Map's home, so the blue light ends before the edge of the screen.
- **02:** the second way on has the shape of a button; the sheet is 20 higher for it.
- **05:** no full stops after the two short lines; the first card starts at 110, like an opened country in Places, and the quiet line stands 23 under its heading.
- **09 and 09a:** no white outline round the United States, and the wall ends on a whole row of names with nothing dark over it.
- **01, 06:** the USA sticker lies flat. A folded corner means that a sticker has a photo.

## v9 (polish round)
- Every picture is made again on the new base: the lit globe, the brighter sea, slate for all land not visited, glass in the page's colour, the new stickers.
- **Ten new stand-in scenes** (`q_photos_scenes.py`, drawn by the small path tracer in `assets/photo_src`; none is a real photo): a white peak over a lake, a reed boat, a red tower with palms, a green lake with firs, a city on the water, a lighthouse, a plane's wing, a lake fountain, a beach from above, a wall of tiles. No scene stands twice on 04, 05 or 06, and Vancouver is a city by the sea, not a black tree.
- **05:** a country you have not been to (Ireland, Switzerland) has a lit edge and a soft glow in its continent's colour, as a country under the pin has. Germany and Portugal are filled, because they already count.
- **07:** the payoff. The cities count is coral, as on `large-text/01`, and the message holds three of the found photos in a fan.
- **02:** "We never copy or upload a photo" became "Looking copies and uploads nothing", because the app does keep a copy of the one photo you put behind a sticker. No other words changed.
- Still weak: the stand-ins are clean and toy-like when large. At the size of a row they read well.
- **After the outside check: every city has its own scene.** Essaouira is a port with blue boats under sand-coloured walls; Coimbra is white houses climbing to a clock tower. Both used to show the same castle at dusk. That makes twelve scenes in `q_photos_scenes.py`.
- 01, 02, 04, 05 and 06 stand on the Places ground with its quiet navy light, and the offer card on 01 is navy, not charcoal.
- **01** is made again with the first-launch tiles; `first-launch/08` is its copy. **08:** the United Kingdom sticker shows its whole rim.
- **Words changed from v8:** only the second promise on 02, as said above. The app does keep one photo if you put it behind a sticker, so "never" was no longer true.
