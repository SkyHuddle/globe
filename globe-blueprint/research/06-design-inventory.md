# Design inventory: what the current design asks an engineer to build

Read on 25 December 2026 from `/mnt/project-files/mockups/v7/` (all boards, all 70 single screens, all notes, the source documents) and `ideas-research/08-ui-ideas-by-part.md`. File names are relative to `mockups/v7/` unless stated.

**How to read this**
- **[screen]** = drawn. **[notes]** = written in the v7 notes, not drawn. **[older notes]** = only in the v5 or v6 notes; the v7 notes sometimes point back to them, but nobody restated them. **[inference]** = mine.
- 70 single screens exist, 67 of them different. The repeats are `map-tab/05` = `pull-a-pin/04`, `passport/06` = `stick-it-in/01`, `year-wheel/06` = `map-tab/01`.
- Everything is drawn at one size, 402 x 874 points, dark appearance, US English, default text size. **No motion, no other iPhone size, no iPad, no large text, no landscape has been drawn, and nothing has run on a phone.**

---

## 0. The app in one page

- **Three tabs** in a dark glass bar (Map, Places, Passport) and a separate round **plus** beside it.
- **Map** = where. **Places** = the list, and the only place to edit. **Passport** = the keepsake (cover, Overview, Countries, United States).
- **Three counts** run through everything: countries, US states, cities.
- **Colour means continent, everywhere:** North America coral, South America green, Europe yellow, Africa orange, Asia violet, Oceania pink. A place not visited is never coloured. Antarctica has no colour.
- The core loop: add a place, its country (or state) fills with colour, the counts climb; if the country is new, its sticker waits in the passport until you stick it in.

---

## 1. Screens and flows

### 1A. First launch (`first-launch/`, 12 screens)

| Screen | Shows | You can | Leads to |
|---|---|---|---|
| 01 Where's home? | Small bare globe, search field with house icon, inline completion ("Chi\|cago"), matches with region and country | Type a city, pick a match, press go, **Skip** | 02. Skip goes to the wall with nothing ticked, never to an empty map [notes] |
| 02 Home lands | Globe turned to home, pin, home **state** filled, counts 1 / 1 / 1, first rows of the country wall, "1 of 2" | Start tapping countries, go back, search, Next | 03 |
| 03 The wall | Whole globe; name tiles, "Often visited from the US" (about 30 names), ticked ones in continent colour with a tick; home has a house; count climbs | Tap to tick or untick, scroll, search, Next: US states | 04, or finish if the US is not ticked (button then says "Done" [notes]) |
| 03b Three is enough | The end of the popular tiles, then "All the rest, A to Z" as full-width rows | Same; no minimum | 04 |
| 07 Search on the wall | Field plus white Done; matches as full-width tiles (matches inside a word too: Singa**por**e) | Tick from results, Done | Back to the wall |
| 04 US states | Close-up of the US; 51 letter tiles (50 states + DC) in a rough map shape; last ticked state named on the globe; "2 of 2" | Tick states, Show as a list, Done | 05 |
| 04b As a list | Full state names; "Washington, DC: Not counted as a state" | Tick, Show as tiles, Done. Default at large text sizes [notes] | 05 |
| 05 Ready | The Map, 19 / 23 / 1, message "Your passport is ready. One sticker is yours to stick in", tail to Passport, coral dot | Tap the message | Passport, Countries page (`stick-it-in/05a`) |
| 05b Then the plus | Next time the Map opens: "Add a place. Tap the plus and type its name". Shown once | Tap | Add a place |
| 06 Places, first minute | Home country on top ("23 states · 1 city"), then "No cities yet, 18 countries", A to Z; no order button yet | Open a country, search | 09 |
| 09 A country with no cities | The Bahamas opened: "Where did you go?", white "Add a city in the Bahamas", "Or just add a year", "..." menu | Those four | Add a place looking in the Bahamas; the date sheet; Remove |
| 08 Photos, some days later | Offer card in Places: "Find the places in your photos. Photos stay on your phone", Not now / Look in my photos | Accept or refuse | **What comes after yes is not drawn** |

No account, no permission box and no tour appear anywhere in first launch.

### 1B. Map tab (`map-tab/`, 8 screens)

| Screen | Shows | You can | Leads to |
|---|---|---|---|
| 01 Home | Globe (satellite-style, relief), visited countries and US states filled, white pointed pins, three counts, clock button, tabs, plus | Turn and pinch the globe, tap a country, a count, the clock, the plus | 02, 07, Passport or Places, year wheel, 03 |
| 02 Tap a country | Country raised and centred, other visited land darkened, card: sticker, name, "10 cities · Mar 2026", x | Open in Places, Add a city, close | Places with that country open; Add a place looking in it |
| 04 Tap a count | Pressed state only | Countries and states open the passport pages, cities open Places [notes: silent shortcut, never explained] | Passport or Places |
| 05 A sticker waits | Globe on Australia, counts 20 / 23 / 165 in pink, message "Sydney added. Australia sticker is waiting", pink dot | Add date, Undo, tap to stick | Date sheet; passport Countries page |
| 06 Nothing yet | Bare globe, "Where have you been?", white "Pick your countries", hint "Add a place" | Either | The wall; Add a place |
| 07 Zoomed in | Portugal close up as a flat coloured map, city names on dark chips, neighbour in its own colour because visited, globe-back button, counts and clock stay | Tap a pin or name, go back to the globe | City sheet (`places-tab/10`) |

[notes] A tap picks the nearest country, with extra reach for small ones. A tap on Texas from far out gives the United States card, zoomed in it gives the state. **A state card is not drawn, nor is tapping a country you have not visited** ([older notes]: it lifts in grey and offers "Add a place in Norway").

### 1C. Adding by typing (`map-tab/03`, `03b`)

- **03:** sheet over the current tab, counts dimmed above it, field (caret live), results that mix places with a status each: "Visited 3 times" with an arrow (opens the city sheet; adds nothing), or a plus; "New country" is said in words. Last row: "Drop a pin on the map". Cancel.
- **03b:** the sheet **stays open**. The row becomes "Added / Undo", the count ticks up in colour, the field empties, two **nearby** places are offered ("Near Lisle"), Cancel becomes Done. On Done the globe flies to what is new with one message [notes].
- Placeholder: "City, state or country", so all three must be addable.
- Not drawn: the sheet before typing, no match, no signal, a country or state as a result.

### 1D. Adding with a pin (`pull-a-pin/`, 11 screens)

| Screen | What happens |
|---|---|
| 01 Lift-off | Drag the plus: it leaves its ring and becomes a pin; bar and clock go; "Drag onto the map" |
| 02 Over the map | Loupe joined to the pin shows the coast, the city under the tip and two neighbours; title "Sydney / Australia, your 20th country"; country outlined and tinted, not yet full colour; "Let go to add"; Cancel |
| 02b Far away | Within 40 points of an edge the globe turns: "Turn the globe. Keep holding at the edge" |
| 03 Let go | Colour spreads from the pin across the country, rings, counts, message and dot all at once |
| 04 New country | The finished state (same as `map-tab/05`) |
| 05 One more city | A city in a country you have: one ring, only the city count changes, one-line message with Add date and Undo |
| 06 Tap route | From "Drop a pin on the map": pin fixed in the middle, globe moves under it, nearby towns named, "Double-tap to get closer", Cancel / Add Sydney. This is the no-drag route |
| 07, 07b Date sheet | The one date sheet: ten year chips, "Earlier" pages back, nothing chosen, Save dead until a year is picked; then months unfold, "Just the year" lit; Not now |
| 08 On the sea | "No place there. Drop it on land"; pin springs back |
| 08b Near miss | "Nearest: Hamilton, Bermuda" with Add; pin waits. Rule: only when a place is within a thumb's width |

### 1E. Places tab (`places-tab/`, 13 screens)

| Screen | Shows and does |
|---|---|
| 01 The list | Title, totals, search, order button. One **map tile** bar for each country: sticker, name, "6 cities · Nov 2026", the country in its colour on a small sea map. Grouped by year of the **latest** visit |
| 02 Country open | The bar stays put and unfolds: cities with year and arrow, map with a pin for each city, Add a city, Show on map, "...", close. Facts become "8 cities · 2016 to 2026" |
| 11 "..." menu | Show on map, Add a city, Remove country (red) |
| 03 United States | Map of all 50 (Alaska and Hawaii at lower left, own scale), "23 of 50 states · 66 cities", then states: home state first with a house, then by latest year, each with city count |
| 08 State open | California unfolds inside the card: seven cities, Add a city, small map |
| 09 / 09b Swipe | Swipe a city: Edit date, Remove. Then "Bath removed / Undo"; counts and pins update at once |
| 10 City sheet | Edinburgh: small map, "2016 · Add month", Add another visit, Show on map, Remove Edinburgh |
| 04 Search | Your own places: countries as tiles, cities as rows with a mini map, "Not here? Add a new place" |
| 05 By continent | Same tiles under coloured continent headings with counts |
| 06 Order menu | Latest first, By continent, A to Z |
| 07 One country | Its tile is already open; dashed "Where else have you been?"; no search or order button |
| 12 No date yet | Last group in latest-first: places without a year, second line "Add a year" |

### 1F. Passport tab (`passport/`, 7 screens)

| Screen | Shows and does |
|---|---|
| 01 Cover | Cobalt booklet, gold foil, coloured globe, name, "Traveler since 2014"; tap to open; round person button = "name and settings" (**what it opens is not drawn**) |
| 02 Overview | Countries, cities, "5 of 7 continents" with a proportional colour bar and key, "23 of 50 states" with a small map. Read only |
| 03 Countries | The sticker wall, four across; tap turns one over, hold moves it |
| 04 Turned over | Card in the continent's colour: name, "Visited 2024", up to four cities then "2 more", Open in Places, tap to turn back |
| 05 United States | "23 of 50 states", "First state: Illinois · Jun 2014", states map where visited states look like coral vinyl stickers with letter codes, regions as counts (West 13, Midwest 12, South 16, Northeast 9). A tap shows the state's full name only [notes] |
| 06, 07 While one waits | Paper card with the sticker sits under the book on every page |

Page turning: swipe, or the named links either side of the dots. "Cover" button at top left. With no US places the US page is left out and the book has two pages [notes].

### 1G. Stickers (`stick-it-in/`, 9 screens)

| Screen | Shows and does |
|---|---|
| 00 Closed book | The real sticker peeks out of the top; "Australia sticker is waiting. Tap to stick it in" |
| 01 It arrives | Count is already 20; dashed, named, tinted gap in the sticker's own outline; paper card, "Stick it for me" |
| 02 In your hand | Sticker follows the finger with a lifted corner; "Let go to stick it in / Or put it back here" |
| 03 Stuck | Lands slightly crooked; dot goes; "Peel off"; vinyl label "First time in Oceania" (new continent only) |
| 04 Move it later | Hold any sticker, "Put it anywhere you like"; then "Peru moved / Put back" [notes] |
| 05a Day one | 18 stuck in for you, home's is yours: "This one is yours. Drag it to its spot" |
| 05b More than 20 | Page scrolls inside the book. 20 fill one page |
| 06 Three waiting | One paper, three stickers, "Stick them all for me", white dot when continents differ |
| 07 No drawing yet | New Zealand and Ireland with the **plain sticker**: country shape on a round sea, name in the same lettering |

### 1H. Year wheel and poster (`year-wheel/`, 10 screens)

| Screen | Shows and does |
|---|---|
| 01 Opening | Clock pressed: bar and plus go, wheel rises, opens on today; "Turn the wheel, or press play" |
| 02, 03 A year | Globe and counts as they were at that moment; new countries named; during play each country fills in turn. The board caption for 03 is a date, 13 May 2023 [notes] |
| 04 Today | "No new countries · 6 return trips", Share your years, play again |
| 05 First week | Only years that hold something; "16 countries have no year yet / Add years" |
| 05b No year | Empty ring, "Add a year to any place and it shows up here", Add years |
| 08 Add years | Opens Places at "No date yet" with the date sheet |
| 07, 07b Poster | One band a year in continent colours, small globe, counts; "Skyler's years" or "My years"; Save image, Share. Always the same shape; undated countries become "And 16 more countries" |

### 1I. States that are mentioned but not drawn

Settings and profile; photo review list; Add a place before typing, with no match, with no signal; a state card on the Map; tapping an unvisited country or a grey state ("Add Montana"); a city with several visits; a US state with no cities (what every ticked state is on day one); 20 or more cities; 80 countries; a person from outside the US all the way through; Places and Passport with nothing in them; large text; poster with very many years; the change from globe to flat map while pinching; iPad.

---

## 2. Features

| # | Feature | One line | Class |
|---|---|---|---|
| 1 | Add a place by typing | Find a city, state or country and add it with one tap; sheet stays open | Core |
| 2 | Coloured globe | Visited countries and US states filled by continent | Core |
| 3 | Three live counts | Countries, states, cities, correct everywhere at once | Core |
| 4 | Places list | Every country, its cities, search, three orders | Core |
| 5 | Fix and remove | Edit date, remove city or country, Undo | Core |
| 6 | Dates | Year, optional month, or none; several visits | Core |
| 7 | First launch: home, wall, states | Fill the map in two minutes with no typing | Core |
| 8 | US states | 50 states tracked and counted, DC colours but does not count | Core (owner's words) |
| 9 | Passport booklet | Cover, Overview, Countries, United States | Core and signature |
| 10 | Country stickers | A vinyl sticker for each country | Signature |
| 11 | Peel and stick | Drag the new sticker into the book; move it later | Signature |
| 12 | Pull a pin | The plus becomes a pin you drop on the globe, with a loupe | Signature |
| 13 | Colour floods in | The new country fills from the pin | Signature |
| 14 | Map tiles | Each country bar is a piece of map | Signature (owner's pick) |
| 15 | Year wheel | Turn time back; the globe shows what you had by then | Signature |
| 16 | Sticker turns over | Dates and cities on the back | Extra |
| 17 | US states page | Vinyl state shapes and region counts | Signature, smaller |
| 18 | Poster | Shareable picture of your years | Extra |
| 19 | Zoomed country map | Flat close-up with city names | Extra, near core |
| 20 | Fixed-pin route | Same as 12 without dragging | Core for accessibility if 12 ships |
| 21 | Nearby suggestions | Two places near the one just added | Extra |
| 22 | Photos later | Offer to find places in your photos | Extra, unfinished |
| 23 | Continents | "5 of 7", colour bar, "First time in Oceania" | Extra |
| 24 | Name and settings | Behind the person button | Needed, undrawn |
| 25 | Sound and haptics | Felt ticks, thud on landing, sticker slap | Extra, but part of the award aim |

---

## 3. Data the app must keep

### 3.1 The person's own data

| Thing | Fields the screens need |
|---|---|
| **Place visited** | Kind (country, US state, DC, city), a stable link to the reference list, date first added (inference: for order and Undo) |
| **Visit** | Belongs to a country, state or city; year or none; month or none. Zero, one or many for each place |
| **Home** | One city; its state and country follow. Can be changed later |
| **Sticker**, one for each visited country | Waiting or stuck; position; tilt; which lies on top; order of arrival; drawn or plain art. "Turned over" is momentary and need not be saved (inference) |
| **Profile** | Name (optional) |
| **Small memories** | Chosen order in Places; one-time hints seen (plus hint, "Tap a sticker to turn it over", drag hint); "Not now" on photos; which first-launch step was reached |

Nothing on any screen needs a day of the month. The one place a full date appears is the wheel's 13 May 2023 frame, which comes from richer sample data. **The app only ever asks for year and month, so play inside a year can only go by month, or by an invented order** (inference).

### 3.2 Reference data shipped with the app

- Countries: name, short name for the sticker ("USA"), article ("in **the** Bahamas"), continent, colour, shape at two or three levels of detail, framing for the map tile (20 framings exist, each set by hand).
- US: 50 states + DC, codes, shapes, region (13 / 12 / 16 / 9), tile positions, inset positions for Alaska and Hawaii.
- Cities worldwide: name, accents, region, country, position, size, for typing, for "nearest city" and for "near Lisle".
- "Often visited" list of about 30 countries **for each home country**; only a US estimate exists.

### 3.3 Rules the screens imply

**Counting**
1. A country counts when it, a state or a city in it is added. **A country with no cities counts fully** and has a sticker. No city is invented, so "19 countries, 1 city" is normal.
2. A city in the US also counts its state. **DC colours in but is not one of the 50.** DC has no place on the passport's states page (noticed: no DC chip there), and no rule says where Washington's cities list in Places.
3. Home counts as a country, a state and a city.
4. Counts change the moment a place is added; the sticker only waits. All tabs agree at every moment.
5. A city counts once however often you go (inference from "Visited 3 times" beside a city count).
6. "Of 7 continents" includes Antarctica, though no country belongs to it.
7. **What a country is has no rule yet.** Suggested: 193 UN members plus Vatican City, Palestine, Taiwan and Kosovo = 197 (`first-launch/notes.md`).

**Dates**
8. Places uses the **latest** visit, the wheel and poster the **first**.
9. A country's date comes from its cities or from its own "just a year". Show the month wherever known.
10. Time at home is not a trip, so the home state shows a house instead of a year, and the US sorts by its last trip elsewhere [older notes].
11. Undated places: in Places under "No date yet"; not on the wheel; still on today's globe; left out when the wheel is turned back.
12. "Traveler since" appears only when a dated place exists; the name only when given.
13. Future months are dimmed.

**Order in Places**
14. Before anything has a date: home, then countries with cities, then "No cities yet", A to Z in each; no order button. After the first date: year groups, then "No date yet" A to Z.
15. Only the US lists states. Every other country lists cities directly.

**Removing**
16. Removing the last city keeps the country. Remove country takes its cities and, by inference, its sticker. Undo restores.
17. Undoing an add takes back city, state, country, colour, dot and sticker, but only what that add created (inference).

**Stickers**
18. A sticker waits for ever; nothing sticks itself. The dot is on exactly while one waits, in its continent's colour, or white if several continents wait.
19. First launch sticks in all but home's.
20. "Peel off" returns a sticker to its paper; the country stays.

**Photos.** The app stores nothing about photos in any screen. If the offer is built, only place and date would be read [older notes].

---

## 4. What each part needs from the technology

| Part | Needs, in plain terms | Size (my estimate) |
|---|---|---|
| **Globe** | A 3D Earth with satellite-style picture and relief; about 197 country shapes and 51 US shapes that recolour instantly on each tap, one exact colour a continent, white borders (thicker between countries than states); raise one country and dim the rest; fly the camera; smooth at speed while tiles are tapped quickly | Biggest item |
| **Colour spreading from a pin** | A fill that grows inside a country's outline. **The design notes call this unproven.** Agreed fallback: whole country fades in while a ring runs out | Hard, optional |
| **Globe to flat country map** | Two different looks (satellite, then flat yellow with names) joined by a cross-fade during a pinch. Undrawn | Hard |
| **Pins** | Pointed markers whose tip stands on the right land, at true position; a rule for which to show from far off. The home picture shows about 35 of 164, picked by hand; no rule exists | Medium |
| **Place search** | Results as you type over cities, states and countries; accents ignored; matches inside words; region shown; already-visited status in the row. Notes want it to work with no signal, so the list ships in the app | Medium |
| **Where did the pin land** | Point to country and state, then nearest city, on the phone, at drag speed (names change as you move). Snap near coasts; "nearest" for small islands; tiny countries need a wider catch | Medium |
| **Loupe** | A second, finer map drawn live beside the finger with coast, pin and neighbouring towns; moves aside near edges. No ready-made one exists for maps [older notes] | Hard |
| **Edge turning** | Globe turns while a pin is held at the edge and a second finger may zoom | Medium |
| **Map tiles** | A small still map for any country in a list that scrolls smoothly: 370 x 78 closed, taller when open. Must be made automatically for about 197 countries; only 20 are framed. Islands, long thin and tiny countries are the risk | Medium to hard |
| **Opening a tile** | The bar unfolds in place while bars below ride down; the US has a second level inside | Medium |
| **Country stickers** | 20 illustrated ones exist (list in section 6). For the rest, a plain sticker made from border data; tried on **two** countries. | Art, not code |
| **Peel and stick** | Drag from the paper card, corner curl, shadow, drop with a small tilt, dashed gap matching the outline, free placement, stacking order, saved positions, automatic layout for "Stick it for me" and day one. Holding a sticker must not fight page swipes or scrolling | Hard. A fixed corner fold is an accepted first version [older notes] |
| **Booklet** | Cover that opens, three pages that turn, one page that scrolls inside the book | Medium |
| **States page** | 50 shapes with letters, chips and leader lines for small states | Easy to medium, fixed artwork |
| **Year wheel** | A drum you turn with snap and clicks, play and pause, globe and counts rewound to any year | Medium, on top of the globe |
| **Poster** | A drawn picture, saved or shared. Contains a small globe image, so the map source must allow sharing it | Easy, licence question |
| **Glass bar and plus** | System tab bar gives glass and VoiceOver for free, but the plus must be a draggable button beside it, the dot must take a colour, and both must fade for drag and wheel. The older notes disagree on whether the system bar can do this | Early test |
| **Haptics and sound** | About 15 moments are described in the older notes (tick for each border, thud, flood rumble, wheel click, sticker peel and slap, rising note on the wall). Sound follows the silent switch. The wheel's sound was off by default | Medium, needs recordings |
| **Saving** | On the phone, every tap saved at once. Backup or iCloud is asked for by a reviewer (`source/CRITIQUE_UX.md` point 13) and shown nowhere | Small, but decide early |
| **Accessibility** | Written plan exists: VoiceOver order, Reduce Motion fades, list instead of tiles at large text, "Move earlier / later" for stickers, no action by drag alone. Undrawn | Medium |

**Counts to plan by:** 6 continent colours, 7 type sizes, 1 date sheet, 1 message style, 3 orders, 20 drawn stickers, 2 plain ones, 20 tile framings, 51 US tiles, about 197 countries.

---

## 5. Open questions and mismatches

### 5.1 Need the owner's decision
1. **What counts as a country**, and with it Aruba, Puerto Rico and Bermuda.
2. **Disputed borders.** The map data colours most of Western Sahara as Morocco. Checked in the current pictures: the orange runs to about 21 degrees north on both the globe and the tile. Suggested rule: draw disputed land as its own shape with a dashed edge, never coloured because of a visit next door. Same question for Kashmir, Crimea, Taiwan and others (inference).
3. Home on top of the Places list in every order, or not? Drawn both ways: on top in `first-launch/06` and `08`, in date order in `places-tab/03` and `05`.
4. States step for people whose home is outside the US?
5. A switch to leave your name off the poster? App name on it? **The app has no name yet.**
6. Backup or sync, and what sits behind the person button.
7. Whether the photo offer is in the first version at all.

### 5.2 Contradictions I found between current files
- **Clock button with no dates.** It is missing on the Map in `first-launch/05`, `05b` and `map-tab/06`, yet `year-wheel/05b` shows the wheel opened by exactly that person (19 / 23 / 1). The older rule hid it until two years existed; the newer decision wants a friendly empty wheel. Pick one.
- **Bermuda.** `pull-a-pin/08b` offers "Hamilton, Bermuda". Under the suggested country rule Bermuda is part of the United Kingdom, so what would fill, and what would count?
- **States for non-US people.** Three counts are on every Map screen. The older notes hide the states count when the US is not ticked; no v7 screen or note says so.
- **Removing.** The older notes say the last city removes the country; v7 says it never does. v7 is right; do not copy the old text.
- **Several stickers.** Older: stick in five or more automatically, and after seven days. v7: never. v7 is right.
- **Notes that lag behind the pictures.** `map-tab/notes.md` says Spain keeps "a trace of yellow" and the hint is a small label; the pictures show full yellow and a full-width message. `passport/notes.md` says "Visited Apr 2024"; the picture says "Visited 2024". `00-shared-pieces.png` still says "Search your places" and "City or country"; the screens say "Search places" and "City, state or country".
- **Sample data.** Iceland, Brazil and Greece have different first years in two sample files (audit, point 15). Harmless on screen, but App Store pictures should use one file.
- The audit in `source/AUDIT_MATCH_FIT.md` was written before the last redraw. All three of its A-level points, and most B-level ones I could check by eye, are now fixed.

### 5.3 Not settled or not tried, as the notes say
- US state tiles bend geography; not tried with real people. The list view is the answer for now.
- Alaska and Hawaii sit at their own scale at lower left in Places and the passport, but in true position on the globe.
- The clock icon reads as "history" or "undo"; two reviewers want a "Years" label.
- Nothing hints that a country, a count or a sticker can be tapped, apart from one-time hints.
- Neighbours beside a raised country look brick red; the year wheel's Morocco turns brown at the fade.
- North-east corner of the states page is crowded; stickers on the wall hide the tops of those below.
- Bahamas shows little colour at bar size. California is small beside its list.
- Plain sticker untried on long names, island chains and tiny countries.
- Hills in the close-ups and loupe are partly invented; `pull-a-pin/06` is too coarse at that zoom.
- Pinch cross-fade, peel, wheel, colour flood: none tried in motion.

### 5.4 Further gaps I noticed
- **Continent membership is undefined** for Russia, Turkey, Egypt, Kazakhstan and others that span two, and for overseas parts (is Hawaii Oceania?). It decides colour, count and heading.
- **Antarctica** can be reached by a pin drop but has no colour, country or sticker.
- **Countries have no visible date editor** once dated; only cities have a sheet.
- **States** cannot be removed or dated on any drawn screen, and a state ticked with no cities has no drawn row.
- Moving house, and whether old home keeps counting, is only in the older notes.
- The only way out of a wrong home in first launch is the back arrow.
- No map credit or legal label appears on any map screen. Most map sources require one.

---

## 6. Content and assets still to be made

| Asset | Have | Still needed |
|---|---|---|
| Illustrated country stickers | **20**: Australia, Bahamas, Brazil, Canada, Colombia, Costa Rica, France, Germany, Greece, Iceland, Italy, Japan, Mexico, Morocco, Netherlands, Peru, Portugal, Spain, United Kingdom, United States | About **177** if 197 count. All 20 come from drawing scripts, so clean export files and a rights check are needed too |
| Plain stickers | 2 (New Zealand, Ireland) | One generator that works for all, checked country by country |
| US state stickers | One method: state shape, coral vinyl, two-letter code | Shapes for all 50 look done on the page; **no illustrated state stickers exist**. If the owner expects a drawn one for each state, that is 50 more |
| Map tile framings | 20 | About 177, by rule plus hand fixes |
| Earth picture and relief | Mock-up quality | A licensed source sharp enough for close zoom, fit for sharing on the poster |
| Borders | Natural Earth (public domain) | Disputed-area policy, two or three detail levels |
| City list | Sample of 164 | Worldwide list with its credit line (GeoNames was suggested, credit required) |
| Popular countries | About 30 for a US home, an estimate | One list for each home country or region |
| App icon | None | Icon in the system's layered form |
| Name | None | Name, plus check that it is free |
| Sounds | None | About 10 to 15 short recordings, several takes of the sticker slap |
| Haptic patterns | Described in words | Designed and felt on a phone |
| Fonts | Mona Sans in the drawings | Licence file; check accents and non-Latin names |
| Text | All interface words in the drawings, US English | Errors, empty states, permission texts, settings, privacy policy, support page, App Store description, translations if wanted |
| App Store pictures | Whole-app board | Real screenshots or video from the running app, with invented personal details |
| Drawn screens | 67 | The list in 1I, first of all settings and the empty Add a place sheet |

---

## 7. What left the design since the first idea

First idea: `globe-blueprint/blueprint-v1-photo-scan.md`.

| First idea | Now |
|---|---|
| Photo scan at the start that builds the globe | Gone from the start. Survives only as the offer in `first-launch/08` |
| Photos on the globe as pins | Gone. Pins are plain white markers |
| Restaurants, museums, any place smaller than a city | Gone. City is the smallest unit |
| Place pages with ratings, notes, photos | Gone. The city sheet has dates, another visit, show on map, remove |
| One continuous zoom to a night-time street | Gone. Zoom ends at a country with its cities |
| Memories, "one year ago today" | Gone |
| Recap video | Gone. The year wheel (watched in the app) and the still poster are the smaller form |
| Shared maps, Same Day Two Cameras, Before We Met | Gone at the start, the owner's choice. The share button on the poster is the only thing that leaves the phone |
| Trips, trip length, lines between cities, distances | Gone. "6 return trips" remains as a count (inference: countries revisited that year, not stored trips) |
| Bucket list, badges | Never drawn. "First time in Oceania" and "23 of 50" are the nearest |

**"Photos later" promises exactly this:** the words "Find the places in your photos", "Photos stay on your phone", "Not now" and "Look in my photos". The notes add: it is offered in Places after the third city you type yourself, never in first launch; nothing may be added by itself; the review list after yes is not drawn and is "the riskiest step for trust". The notes also want a lasting row in the empty Add a place sheet, which is not drawn. So the card promises a whole photo-reading feature that has no design behind it.

---

## 8. Watch-outs for the App Store and for a small first version

Rules are from general knowledge, not looked up here; the review research file should confirm them.

1. **Do not ship the photo card without the feature.** A button that leads nowhere is an unfinished app to a reviewer. Leaving it out also means no photo permission, except an add-only one for "Save image" (or let the share sheet do the saving).
2. **Settings is required, not optional:** the screens promise "you can change it later", and a privacy policy, support, map and city-list credits need a home in the app.
3. **Borders and the country list** can cause complaints or refusals in some countries. Needs the written rule from 5.1.
4. **Map credit** must be visible if the source asks for it, also on the poster.
5. **iPhone-only apps are still opened on iPad by reviewers.** Nothing is drawn for that or for small iPhones; `first-launch/04`, `passport/05` and the date sheet with months are the tightest.
6. **US-shaped app.** A person elsewhere meets a "states" count and a US page. Either hide them by rule or launch in the US first.
7. **The passport object** is decorative and carries no crest, so I see little risk; keep any national emblem off it.
8. **A sample name (Skyler)** is on the cover and poster. Use an invented person in store pictures.

**A smaller first version that keeps what is special** (my suggestion): first launch, coloured globe, typing, Places, dates, passport with 20 drawn stickers plus the plain one, stick-it-in with a fixed fold, fixed-pin route. Later: drag-out pin with loupe, colour flood, year wheel and poster, flat zoomed map if the cross-fade proves hard, photos.

**Hardest things to build, in order:** (1) the globe with instant recolouring, sharp close up, and its hand-over to the flat map; (2) drag-a-pin with live loupe, naming and edge turning; (3) sticker peel, free placement and automatic layout; (4) map tiles and plain stickers that look good for every country, not just 20; (5) the year wheel driving globe and counts together. Colour flooding from a point sits across 1 and 2 and may not be possible as drawn.
