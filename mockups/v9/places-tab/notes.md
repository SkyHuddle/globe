# Places tab, version 9

Fifteen screens and a board. They replace the v7 places-tab folder. All names, dates and numbers are sample data.

## What changed
- **No arrow on a closed tile.** The whole tile opens. The country grew into the freed space and is drawn whole. The Bahamas and Canada no longer run out of the tile.
- **Tiles are 88 high** (they were 78) and 8 apart, so stickers and land are both larger. The first tile under a scrolled header also stands 8 clear of it. Six countries still show on the list.
- **The one arrow** is on an opened country, beside "…". It closes the country. Both are 36 wide, 46 apart from centre to centre, 12 from the card's edge; the rows' arrows stand in the same column.
- **The land never jumps.** Each country has one place and size in its tile, whatever its facts line says. Removing a city does not move the opened map either.
- **Words in an opened card** start at 32, the kit's inner margin, as in Settings and the sheets.
- **Canada and Australia open like the United States.** Map on top, the count that lives only there, then the regions.
- **Regions fill themselves** from the cities already added. There is nothing to tick.
- **One pattern for all three**: "5 of 13 provinces and territories", "1 of 8 states and territories", "23 of 50 states", always under the map.
- **Land you have not been to**, inside a country you have, is a dark tint of that country's colour. The United States used to be grey-green there.
- **One teardrop.** Every map tile, opened country and city sheet draws the globe's own marker: hairline edge, sharp tip, soft shadow.
- **Its size** is its whole height in points. 18 on any map of a country, as on the globe (16 on the United Kingdom's). 13 on a search row's small map. 24 or more only where one place is the subject: 24 for one city in a card, 34 on the city sheet, 36 for home in Settings.
- **One Canada.** Tiles, cards and small maps all use the atlas projection.
- **Finer coasts** on opened countries. Inlets too narrow to show are filled, so Scotland's west coast is not a knot of white lines.
- The Map's three counts and the Passport's pages are untouched.

## Screens
1 list, 2 Canada, 3 Australia, 4 a province unfolded, 5 a country without regions, 6 United States, 7 search, 8 by continent, 9 "…" menu, 10 order menu, 11 first week, 12 one country and one city, 13 and 13b remove and undo, 14 city sheet.

## Decisions
- **Latest first, one rule everywhere:** groups by year, newest first; countries without a date come last, under "No date yet". So Australia, just added and still without a date, is the last group on 3 (the list has scrolled there), as on 11.
- "Show on map" is a button only where the map stands at the side of the rows (5, 12). Where the map fills the card's top (2, 3, 4, 6) it is in the "…" menu.
- Quebec is the province, Québec City its city.
- Every sheet has a handle; every sheet without a "Not now" has a round x.
- No Canadian cities had to be invented. The eight in the sample data give five provinces.
- With few cities, a province shows their names. The United States shows "7 cities" instead, because names would not fit.
- A country with one region opens with that region already unfolded (Australia).
- By continent, home comes first in its group, as in first launch. The rest are latest first.
- A place without a date says "Add date". A date that exists says "Edit date", also on the city sheet ("2016 · Edit date"), because that row opens the whole date sheet, not only the month.
- Alaska and Hawaii are unlit wherever the United States is drawn, because the sample traveller has not been there.
- Canada uses an atlas projection. On the old one the far north was about three times too wide.
- Jervis Bay is not counted for Australia: six states and two territories make eight.
- Tapping a dark province should offer "Add a city in Manitoba". Not drawn.

## Still weak
- A closed tile lights the whole country, also when only some regions were visited. The honest map is one tap away.
- The Bahamas still show little colour.
- On the opened United Kingdom the shared marker for London and Brighton is larger than the single ones, because a number needs the room.

## Last fixes, 26 December
- **Close markers share one.** Two markers that would leave less than 6 points between them become one with their number, as on the globe. So London and Brighton are one marker with a 2 on 5, 9, 13, 13b and 14.
- **6 and 8:** the USA sticker lies flat. A folded corner on a sticker means "this one has a photo" and nothing else. (Portugal on 12 belongs to a new traveller without photos, so it is flat too.)
- **8:** the list melts away at the same height as on the other screens; the last tile shows only its head, not half a name.
- **13b:** the list ends with the opened card. No strip of the next tile looks out above the message.
- **2:** from the count line to the list it is 12, as on 3 and 6.

## v9, 26 December (this part wins over the lines above where they differ)
- **Land you have not been to** is the globe's cool slate with its hills, everywhere: neighbours on a tile, states and provinces in an opened country. No dark tint of the country's colour any more.
- **One sea.** #0F3C78 at the left, changing slowly to #13498F at the right. No dark veil and no vertical band; the neighbours' land melts away before the words. White words measure 8.5 to 1 or more on all twenty tiles.
- **"Show on map"** is a small round glass globe on every opened country, 44 across. It stands in the map's lower right corner, 12 from the edges: beside the rows on 5, 9, 12, 13, 13b, on the sea beside Florida on 6, and above the list on 2, 3. On 4 the map has scrolled away, so it stands in the card's own corner. The words are still in the "…" menu.
- **City sheet (14):** the country's sea behind the whole sheet, the visits as pills, one white button, a quiet red line for Remove.
- **Swipe (13):** the row slides left and uncovers a calendar and a bin, 44 each. The name stays at the margin.
- **Behind a menu or a swipe** (9, 10, 13) the screen steps back by a quarter, evenly. Only the pressed button is lit. Behind a sheet (14) it still steps back by 60%.
- **Search (7):** each small map comes close, to the state, the province or the coast round the pin. Six results, six different pictures.
- **One country (12):** the map stands on top, as in Canada, with the rows under it. Use this layout for a country with one or two cities.
- **"1 country", "1 city", "1 of 8"** have a little more room after the 1.
- Smallest contrast measured on the new sea: 5.0 to 1 (the red line on 14), 5.7 (years in an unfolded region), 6.6 or more elsewhere.
- Controls without words have their VoiceOver labels in `screens9/q_places_kit.py`.
- Not taken over from the test: the taller first tile.

### After the outside check
- **A quiet navy light behind the title and the search field** on every Places screen, from #132C55 to the old near-black, gone at y 390. Beside the Map's sky and the Passport's glow the flat black top looked like another app; now the three tabs sit together, and the search field and the order button are one material. The tiles below stand on the ground they had. (`places_ground()` in `q_places_common.py`; first launch and the photo screens take it too.)
- **12, one country, drawn again.** The map is taller, so Spain shows its own north and south coast. Close maps now carry the globe's hills on into smaller ones, so Portugal and Spain have relief like a tile. Those small hills are invented; the large ones are real. Under the card stands one place for the next country: a dashed tile with an empty sticker outline and a plus. All of it opens Add a place.
- **13:** the row leaves its own strip of dark sea, so the two buttons lie on the row and not on Scotland. They are 8 apart, as every pair.
- **6:** the globe button stands on the map's sea, beside Florida, not between the map and the list.
- The extra room after a "1" is .04 of the type size (it was .10).
- The United Kingdom sticker shows its whole white rim again on 1, 5, 9, 10, 13, 13b and 14. The new drawing is taller than wide and was cut off at the top and the foot.
- **Words changed from v8:** 13: "Edit date" and "Remove" on the swiped row are now two icons (VoiceOver: "Change date", "Remove Bath"). 14: "2016 · Edit date" is the pill "2016" under the new word "Visits"; "Add another visit" is the pill "+ Visit". 5, 12, 13: the button "Show on map" is the round globe. 12: the name plate "Lisbon" on the map is gone; the row says it.
