# Design delta: from yesterday's inventory (v7) to the screens as they stand (v8)

Read on 26 December 2026 from `mockups/v8/` (all boards, all `notes.md`, single screens where needed, the source documents), against `research/06-design-inventory.md` and `blueprint.md`. File names are relative to `mockups/v8/`.

**Marks:** [screen] = drawn. [notes] = only written. [inference] = mine. [observation] = my own judgement of a problem.

**Size of the set.** 132 pictures on the whole-app board, 127 of them different (five are deliberate copies: `passport/04` = `sticker-photo/04`, `passport/06` = `stick-it-in/01`, `pull-a-pin/04` = `map-tab/05`, `year-wheel/06` = `map-tab/01`, `first-launch/08` = `photos/01`; checked, byte for byte). About 111 are phone screens; the rest are share pictures, store pictures, a widget sheet and a clip strip. Still nothing has moved, and nothing has run on a phone.

**What did not change:** three tabs, plus button, three counts, six continent colours, typing and pin routes, the date sheet, peel-and-stick, day one with 18 stuck in for you, "removing the last city keeps the country".

**What the owner has actually said:** they like the photo behind each sticker ("really do like"); a price screen is "potentially"; the set "feels pretty good". Everything else new is the designers' proposal, drawn because the owner asked for the study's gaps to be mocked up. No name and no price is chosen.

---

## 1. New parts of the app

### 1.1 Photos: after "Look in my photos" (`photos/`, 10 screens)
1. **Offer (01).** Card in Places, "Find places in my photos. Photos stay on your phone", Not now / Look in my photos. Comes after the third city typed by hand [notes]. "Not now" removes the card for good.
2. **Before the system asks (02).** Sheet "Just the place and date": "That is all we read from a photo", "We never copy or upload a photo", "Nothing is added until you say so". **Continue** leads to Apple's permission question (not drawn). **Pick a few photos instead** opens the system picker, no permission needed [notes].
3. **Looking (03).** "Found 21 places. So far, from your newest photos", numbered markers land on the globe, progress bar, "Nothing is added yet. We'll tell you when it's done." **Stop** / **Keep using the app** (so the search goes on behind other screens).
4. **Found (04).** "38 places in your photos. In 13 countries. Untick any that are wrong." One card a country, like an opened country in Places: each city with one photo, month and year, and a tick. One big tick answers for the whole country. Button counts along: "Add 38 places".
5. **Were you here? (05).** Doubtful finds, **unticked, with a reason**: "One photo, at the airport", "Right on the French border", "Two photos, one hour apart", "Only one photo from here". "Chicago is home, so it is left out."
6. **Nothing found (06).** "No places in these photos", why, and "Add by name". Other wordings in notes: whole library without places; permission refused = no sheet, the offer goes.
7. **Added (07).** Map, 6 cities become 44, "38 places added / **Undo**" (all 38 at once). Countries and states do not move, because all were already ticked.
8. **Lasting ways in:** a row in the empty Add a place sheet (08), a row in Settings, a button on the empty year wheel.
9. **Choice B for the owner (09a, 09).** One quiet line on the first-launch wall. It **ticks countries at once** and writes the year under each ("12 countries found in your photos / Undo"). It adds countries only: states and cities stay at 1. The designer suggests both A (cities later) and B.

Not drawn: Apple's question; limited access; a new country found this way and its sticker; how "we'll tell you" arrives; more than about 100 finds; an unticked city in a ticked country.

### 1.2 One photo behind each sticker (`sticker-photo/`, 10)
- **Turn over, no photo (01):** backing paper, dashed outline, "Add your photo", "Stays on your phone and in iCloud" (line shown only until the first photo).
- **Pick (02):** the system picker; one tap; no library permission.
- **Place (03):** "Move and pinch to fit"; what is dimmed is cut away; Cancel / Done.
- **With photo (04, 04b):** the photo cut to the sticker's own outline, white rim, a paper strip "Portugal · 2019 / Lisbon, Sintra, Porto and 3 more", Tap to turn back, Open in Places. **This replaces yesterday's coloured card with dates and a city list** (`passport/04`).
- **Turn (05):** comes over like a page.
- **Hold a sticker (06, and `share/03`):** Share sticker, Turn over, Change photo, Remove photo (red). Without a photo: Add photo, no Remove.
- **Wall (07):** a **folded corner means "this one has a photo", and nothing else.**
- **Share both sides (08, 08b):** front and photo together, full and story versions.
- One photo a country. Never on the globe, never in Places. Removing deletes the app's copy, not the original [notes].

### 1.3 Price page (`price/`, 5): a proposal, nothing decided
- **Free for good:** "Countries, states, regions, cities / Your passport and every sticker / iCloud sync and Save a copy"; also the all-time share picture.
- **Paid once, "The full passport":** widgets; year pictures; sticker photos; two cover colours (wine, forest).
- **Where it appears:** only on tapping an extra marked with the small word "Extra", or the Settings row ("See extras", later "Unlocked"). Never in first launch.
- **Page:** what is free first, four tiles, "Not now" beside "Unlock for $9.99", "Restore purchase". Afterwards "Thank you. All four extras are yours to keep".
- **Placeholders:** $9.99, the four extras, the name of the purchase, the photo.
- **Everything else in v8 is drawn as if unlocked.** The notes list `share/02`, `year-wheel/04`, `07`, `map-tab/08` and the widgets. They **miss** the photo screens themselves: "Add your photo" (`sticker-photo/01`) and "Add photo" (`share/03`) carry no "Extra" [observation].
- **No screen anywhere lets you choose a cover colour** [observation].

### 1.4 Widgets (`widgets/`, 3)
| Kind | Shows |
|---|---|
| Home Screen small | "19 countries" over the continent colour band |
| Home Screen small | Newest sticker on its continent's colour |
| Home Screen medium | Small coloured globe, 19 countries, band, "23 states · 164 cities" |
| Lock Screen round | 19 countries |
| Lock Screen rectangle | 19 countries, band in white, states and cities |

Dark and light looks for each. No large size. Undrawn: tinted and clear icons, iPad, an empty app, the state before buying (if widgets become an extra), whether a waiting sticker counts as "newest".

### 1.5 Share pictures (`share/`, 15 files)
- **Kinds:** all time (every sticker, one big number, continent band, states and cities, name); one year (that year's stickers, "New" tag on first-timers); the years design (a coloured band a year, reached by swiping on "All time"); one sticker with a clear background; both sides of a sticker (1.2).
- **Formats:** 1080 x 1920, each in a fuller version ("Save image") and a **story version** that keeps clear of the story app's controls ("Share").
- **Ground colour by rule:** the continent with most countries in the picture; a tie goes to the last visited.
- A short friendly sentence beside the number, from a list; tap for another or none [notes].
- A small striped globe stands where the app's name will go.
- Reached from the share button on every open passport page, the year wheel, and by holding a sticker. **It replaces yesterday's table-of-years poster.**

### 1.6 Settings (`settings/`, 3), behind the person button on the cover
| Row | Implies |
|---|---|
| Home: Chicago, "Change" | Home can be changed; the change screen is not drawn |
| "Saved to iCloud · Just now. No account and no sign-in" | **Automatic private iCloud sync**, with a status. Failure and "iCloud off" not drawn |
| "Save a copy. A plain file any spreadsheet opens" | Exports `My places.csv` (City, State, Country, Year) to Files. **Bringing it back in is not drawn** |
| "Find places in my photos" | Photo flow, any time |
| "What is a country? 197" | A page with the written rule (section 2) |
| (Proposal) "The full passport" | See or restore extras |
| "About" | Not drawn; presumably credits, privacy, support [inference] |
| "Text size follows your iPhone" | No in-app setting |

**There is no row for the name** that is printed on the cover and every share picture, and none for cover colours [observation].

### 1.7 Regions for Canada and Australia (`places-tab/02` to `04`)
- They open like the US: big map, "5 of 13 provinces and territories", "1 of 8 states and territories", then a list of visited regions with their cities and latest year; a region unfolds to its cities and a close map.
- **Regions fill by themselves from cities.** Nothing to tick, nothing at first launch.
- Unvisited regions are a dark tint of the country's colour.
- **Only in Places.** On the globe Canada fills whole from one city, while the US fills state by state; the closed tile and passport map also light the whole country. No passport page, no fourth count.
- Every other country lists its cities directly, as before. Tapping an unvisited province is not drawn.

### 1.8 Large text and contrast (`large-text/`, 3)
Map and Places at about 135% (taller tiles, facts on two lines, buttons under the message) and Places with Increase Contrast (white text, clear outlines, no glass). Undrawn: opened country, sheets, Settings, Passport, price page, and the largest accessibility sizes, where "the counts must stack" [notes].

### 1.9 App Store pictures (`app-store/`, 6)
1290 x 2796, one continent colour each: Everywhere you've been / Every country is a sticker / Stick it in yourself / Drop a pin. Fill a country. / All 50 states, too. / Watch your years fill in. No name, all sample data. The order now leads with the globe. "All 50 states, too" is for the US store only [notes].

### 1.10 Year wheel additions (`year-wheel/`, 12)
- The whole globe stands on the wheel; each wedge wears the colours of that year's **new** countries.
- **Share this year** from any resting year ("Share 2014", "Share 2026").
- **Skip / Stop (08b)** when adding years one country after another ("1 of 16"). Skip leaves that country without a year and brings the next; Stop ends the run; saved years stay.
- "No years at all" (05b) offers Add years and Look in my photos.
- **Clip (09):** seven seconds, silent, ends on the big number. Marked "LATER, not for the first version".

### 1.11 Map changes (`map-tab/`, 11)
- **Home (01):** the whole ball, north up, lit from one side, slate for unvisited land. **Eight numbered teardrops** instead of about 30 pins; the numbers count cities.
- **Touched (01b):** the ball grows past the edges and the numbers split into single pins.
- **Tap a number (01c):** label "26 cities · Tap to zoom in", and "164 cities" lights at the top. A second tap zooms.
- **Tap a count (04):** the 23 states stay lit, all else dims, then the passport page opens.
- **Tiny countries** are a coloured dot with a white ring until close.
- **Zoomed country (07):** pale fill with a strong border; the visited neighbour a shade darker.
- **Your year (08):** in December, "Your 2026 is ready. 6 countries · 23 cities".

### 1.12 Smaller changes
First launch: a ticked country's sticker jumps out of its tile; a quiet ending "Look where you've been" (05), then the passport message (05a). Passport: deep violet ground, world map on the Overview in place of the US map, share button. Places: tiles 88 high without arrows; near pins share one number. Two light tests: Map by day (dark judged better), Places on paper (paper judged better, "the one to try for real").

---

## 2. Changed rules and data

| Subject | Yesterday | Now |
|---|---|---|
| Country list | "No rule yet", 197 suggested | **Written into the app** as 197 (193 UN + Vatican City, Palestine, Taiwan, Kosovo), with the promise "This list will not change under you". The owner has not confirmed it |
| Territories | Unclear | "Territories have their own line": "19 countries · 2 territories". **That line exists only on the explanation page**; no Map, Places or Passport screen shows it, nor a territory's tile or sticker. `pull-a-pin/08b` still offers Hamilton, Bermuda |
| Aruba | On the wall | Off it; Croatia took its place |
| DC | Coloured, not counted | Same, now in Settings |
| Regions | US only | US, Canada (13), Australia (8), derived from cities |
| Alaska, Hawaii | n/a | Unlit unless visited. French Guiana and the Dutch Caribbean are not coloured by France or the Netherlands |
| Sticker state | Waiting, stuck, place, tilt | Plus "has a photo" = folded corner. The old decorative folds are gone |
| Sticker back | Card with year and four cities | Photo or "add photo", **first** year, three cities "and 3 more" |
| Year shown | First on wheel and poster, latest in Places | Same, but a **year picture counts every country visited that year**, so visits after the first now matter. Home is left out of a single year, counted in all time |
| Date wording | Several | "Add date", "Edit date"; "Add years" only on the wheel; never "trips" |
| Home order | Drawn both ways | By continent: home first in its group. Latest first: by date. Before dates: home first |
| "States" for people with none | Hide it (plan's rule) | `year-wheel/07b` shows **"0 states"** for someone without the US. Conflicts with the plan's rule |

**New data the app must keep**
- One stored picture a country (about 1400 pixels wide [notes]) with position and zoom, on the phone and in iCloud. What happens to it on Remove country, Undo or Peel off is not said.
- The region of every city in Canada and Australia. No separate region record: it must be derived.
- Photo finds under review, with ticks and doubt reasons; which additions came from one import, for one Undo; that "Not now" was pressed. Whether refused finds are remembered next time is not said.
- Purchase state, if any; cover colour, if any; chosen share sentence (inference).
- A small shared record for widgets: counts, continents, newest sticker, a globe picture.
- iCloud sync status and time.
- Hints: first photo line, "your year is ready" shown.

**The saved file is not a backup** [observation]. The notes say all three counts can be rebuilt from it. The drawn columns have no month, no home, no second visits, no sticker places and no photos. Countries or states ticked without a city need a row with an empty City, which is not shown. Our sample person starts with 18 such countries.

---

## 3. What each new part needs from the technology

Difficulty is my estimate. Whether Apple's tools do each thing as assumed needs the build-tech file or a test.

| Part | Needs, in plain terms | Difficulty |
|---|---|---|
| Photo search | Permission to the library; read place and date of thousands of photos without opening the pictures; group them by city on the phone; go on while the app is used; stop; progress | **Hard** |
| Doubt rules | Written rules for lone photos, short stops, nearness to a border, and **an airport list**, which the app does not have yet | Medium, needs tuning on real libraries |
| "Pick a few photos" | The system picker, and **a test that picked photos still carry their place** without permission. The notes call this unproven | Easy if true, blocking if not |
| Thumbnails in the list | Showing the found pictures, some of them perhaps only in iCloud | Medium |
| Photo behind a sticker | Picker, move and pinch, cut to a **mirrored outline of every sticker** (plain ones too), white rim, stored copy, sync of pictures | Medium |
| Page-like turn | Curl effect, half a second; a fade with Reduce Motion | Medium, shares work with the peel |
| Fold on the wall | Drawn once a photo is added, then kept as a picture | Easy |
| Paid extras | One permanent purchase, unlock state, restore, failed and waiting purchases, Family Sharing if wanted | Medium, and paperwork |
| Widgets | A separate small part of the app that reads shared counts and shows a **ready-made globe picture**, since the live globe is not drawn there; refreshed after each add; one-colour Lock Screen look | Medium |
| Share pictures | Pack 1 to 40 or more stickers without covering names. The mock-ups used a search program for 19 and **hand placement for small sets**; the notes ask for that search on the phone or ready layouts by number. Two versions each, a clear-background sticker, colour rule | **Medium to hard** |
| Save image | Permission only to add a picture | Easy |
| Clip | Draw the globe for seven seconds into a video file | Hard, marked later |
| iCloud | Automatic private sync incl. pictures, status line, first sync on a new phone, rules for two phones | **Hard to get right**, and shown in the design from day one |
| Save and restore a copy | Writing a table is easy; restoring is undrawn | Easy / undefined |
| Canada and Australia | 13 + 8 shapes; which region each city is in; an atlas-style projection for Canada, or its north looks about three times too wide [notes] | Medium |
| Numbered markers | A rule that merges and splits markers, always points at a real visited city and hides little land; label; zoom to split | Medium. This **answers** yesterday's missing rule for which pins to show |
| Lit globe | One light, bright rim, halo, hills, shaded colours | Part of the globe work; **softness up close matters less at rest**, since the ball is now shown whole |
| World map in the passport | Flat map (Robinson) coloured by country, dashed while a sticker waits | Easy |
| Map tiles | Closed tiles are now **framed by a formula** (whole outline, as large as fits) with hand limits for 8 countries and a separate drawing for Canada (seen in the drawing script) | Easier than yesterday; still tried on 20 |
| Large text, contrast | Second layouts for every screen | Medium, mostly undrawn |

---

## 4. Artwork and content now

| Item | Yesterday | Now | Still missing |
|---|---|---|---|
| Drawn country stickers | 20 | **20, the same** | 177 of 197 |
| Plain stickers | 2 | 2 (New Zealand, Ireland) | A method for all; how one looks turned over with a photo |
| Sticker backs | n/a | Portugal, Japan drawn large | An outline for each sticker; France, Italy and the Netherlands cut a photo hard [notes] |
| Peel corner | n/a | Placed by hand for Australia and Peru | A corner chosen for each sticker |
| Country tiles | 20 framings | 20, now by formula | Check for 177 |
| Region shapes | 51 US | 51 US + 13 Canada + 8 Australia | Finer source and its licence to be recorded: these shapes come from a different map file than the base map |
| Territory shapes | 0 | 3 (Puerto Rico, Greenland, Hong Kong) | The list, tiles, stickers |
| Countries in each continent | Undefined | 54 / 46 / 44 / 23 / 14 / 12 + 4 rings, "my own split for the drawing" [notes] | A fixed list, also for the four rings |
| Cover colours | 1 | 3 (cobalt, wine, forest) as small drawings only | Full covers |
| Share sentences | 0 | 5 seen | A list, translated |
| App Store pictures | None | **6 designed** | Real captures from the app, name, folding-iPhone set, versions outside the US |
| Widgets | None | 5 designs, dark and light | Empty and locked states |
| Sounds | 10 to 15 described | No new ones described or recorded | All |
| Touch feedback | Words | A little more detail (peel, landing, wheel) | All |
| Icon, name | None | None | Both. The striped globe holds the place |
| Text | Partly | Settings, photo permission sheet, price page | Apple's own permission sentence, errors, About, privacy policy, support page, store text |

---

## 5. Yesterday's plan, line by line

### Scope table
| Plan line | Status |
|---|---|
| First launch in first version | Still true; new ending; optional photo line |
| Globe, three counts, city pins | Still true; pins are now numbered markers at rest |
| Typing, fixed pin | Still true. The empty Add sheet is now drawn (`photos/08`) |
| Places with tiles, dates, edit, undo | Still true; add regions for Canada and Australia |
| Passport, stickers, peel, states map | Still true; add world map, violet ground, sticker photo |
| See streets from a city | **Still not drawn at all.** Nothing in v8 mentions it. The city sheet offers only "Show on map" |
| Settings, credits, backup file | Settings **now drawn**; credits not; "backup" is an export only |
| Year wheel and poster in first update | **Contradicted by the drawings:** clock button on Map screens, "Look in my photos" on the wheel, store picture 6. The poster is replaced by share pictures, which hang on the **passport**, so they no longer depend on the wheel |
| Dragging the pin, spreading colour later | **Store picture 4 shows the spreading colour.** Plan or picture must change |
| iCloud sync and widgets in an update | **Contradicted:** Settings says "Saved to iCloud · Just now", the sticker photo says "in iCloud", and the price page promises "iCloud sync" free. Widgets are drawn as a paid extra |
| Photos after the first update; only the card is designed | **Out of date:** the flow is drawn. Whether and when to build it is open |
| Social later | Still true. Sharing a picture is not social |
| Recap video dropped | Partly back as the "later" clip |
| (missing) | **Photo behind each sticker, share pictures, regions, price page, large text, "your year"** need a line |

### "Settled for now"
| Line | Status |
|---|---|
| iPhone only, iOS 26, resizes for the folding iPhone | Unaffected; nothing new drawn for other sizes |
| Dark, six colours, no light version | **Partly changed:** violet passport, light widgets, a paper test for Places |
| Backup file first, iCloud later | **Contradicted** (above) |
| Home first until you add dates | Still true; also first in its continent |
| No clock button until the wheel ships | **Contradicted** by most Map screens. The old mismatch remains: no clock on `first-launch/05a`, `05b` and `map-tab/06`, yet the wheel can open with no years (`year-wheel/05b`) |

### "Decided by you"
All still true: simple tracker, own passport and vinyl stickers, states sticker map, map tiles, pointed pins, no "Map" title, tabs at the bottom, no social. **Add:** likes the photo behind each sticker; open to a price page; asked for an exact audit, which was run and fixed.

### Rules "ours, unless you object"
- "People without the US see no states count": contradicted by "0 states".
- Antarctica "still needs a colour and a sticker": still true; left off the new world map.
- Separate territories "not yet designed": half designed.
- Dashed disputed borders: **not drawn, and Western Sahara is still coloured as Morocco** on the globe and the tile (checked in `map-tab/01`, `places-tab/01`). "What is a country?" says nothing about disputed land.

### Decisions for you
| No. | Status |
|---|---|
| 1 Mac and iPhone | Still open |
| 2 Streets as a second step | Still open and undrawn |
| 3 Individual or company | Still open; paid extras and photos make it matter more [inference] |
| 4 First version | **Must be asked again** with the new parts |
| 5 197, territories, dashed borders | Still open; the first two are now drawn as if yes |
| 6 Stickers | Still open, same numbers. Every sticker now also needs a back and a peel corner |
| 7 Free or paid | "Free, no purchases" is **challenged** by a drawn proposal at $9.99 |
| 8, 9 Countries, legal review | Still open |
| 10 Name | Still open. The owner is looking |

### Elsewhere in the plan
- "Our pictures lead with the passport and the peel": the store row leads with the globe; they come second and third.
- "177 tile views, fixed by hand": lighter, mostly by formula.
- "Icon, name, store pictures: none": six store pictures are designed.
- Stage 2 needs Canadian and Australian regions; stage 5 the photo back; stage 6 sync and widgets, if kept.
- "Losing data until sync ships": goes away if iCloud is in the first version.
- "Data Not Collected" needs another look with photos, private iCloud and a purchase in play [observation].

### Yesterday's undrawn screens
| | Status |
|---|---|
| Settings | Drawn (main, country rule, export). Missing: About, change home, name, restore a file |
| Streets | **Missing** |
| Territories | Explanation only |
| Errors | "Nothing found" and sea drops drawn. Missing: no search match, iCloud failure, purchase failure, photo refusal |
| Empty states | Add sheet and wheel drawn; Places with one country. Missing: Places and Passport with nothing |
| Photo review list | Drawn |
| Large text | Two screens |
| Still missing from yesterday | State card on the Map, tapping an unvisited country, adding or removing a state later, a state with no cities, a city with several visits, 80 countries, a full run for someone outside the US, landscape, iPad, small iPhones, the pinch from globe to flat map |

---

## 6. Open design questions

### The owner's to decide
1. **Is anything paid?** If yes: which extras, the price, the name of the purchase, Family Sharing.
2. **Should the photo behind each sticker be paid at all?** It is the addition they like most. The notes suggest free, or the first one free.
3. **Where photos come in:** later in Places (A), on the first-launch wall (B), both, or not in the first version.
4. The 197 rule, territories, disputed land.
5. Canada and Australia in the first version? It is "the largest piece of new work" in the study's own words.
6. States step for people whose home is outside the US.
7. Name and icon. "The full passport" beside "Your passport is free" may confuse [observation].

### The designer's own calls, not yet confirmed
Eight numbered markers instead of many pins; violet Passport ground; world map on the passport's first page; whole-country fill for Canada on the globe; ground colour of share pictures by rule rather than one fixed colour; friendly sentences; Portugal shown rather than Japan; Places on paper; the December message; dark tint for unvisited regions.

### Weak or undrawn, from the notes
- Price: Apple's payment sheet, a failed purchase or one waiting for a parent, nothing to restore, large text, "Extra" tags elsewhere.
- Nobody has tested whether people notice the fold. "Change photo" sits only in the hold menu.
- Most motion: peel, turn, wave, wheel, pinch.
- Sticker popping from a tile when ticking fast; only 20 countries have one.
- More than about 40 stickers on a share picture; more than about 13 years on the wheel.
- "All 50 states, too" outside the US.
- Audit leftovers: two were fine-detail points accepted as they are (West Virginia's line crosses two states; stickers cover a phone's share button in the store pictures). I re-measured two that a check had listed as open, and both are fixed: the globe's halo at the left edge, and the share buttons at 797 to 847.

### Gaps nobody has listed [observation]
- Holding a sticker now opens a **menu**, while the board caption of `stick-it-in/04` says "Hold any sticker to lift it again". Hold-and-drag against hold-and-wait must be settled.
- With paid year pictures, "Your 2026 is ready" on the Map leads to a price page. That sits badly with "it never asks".
- "Add years" counts 16 countries. With 19 countries and three dated, home is one of the 16. Will the app ask "When were you in the United States?" of someone who lives there?
- Nowhere to enter or remove the name.

---

## 7. Possible App Store and privacy problems

**From the design notes**
- Picked photos keeping their place without permission is unproven.
- Stand-in photos and sample data are not for release. Store pictures must be made again when a screen changes.
- Price page: no trial, countdown, subscription or crossed-out price; restore is offered; the purchase is not drawn failing.
- A plain word "Extra" rather than a lock.
- In store pictures 2 and 5 loose stickers cover the status icons and the share button on purpose.

**My observations**
1. **The photo promise and the photo feature contradict each other.** `photos/02` says "We never copy or upload a photo" and `photos/01` says "Photos stay on your phone". The photo behind a sticker is **a copy kept in the app and in iCloud** ("Stays on your phone and in iCloud"). Each is true of its own feature, but together they read as a broken promise. Limit the first to "when we look for places", or reword.
2. "That is all we read from a photo" also sits beside review screens that show the pictures themselves.
3. **"Nothing is added until you say so"** is not what option B does: it ticks countries at once, with Undo. Settings says "You check each one before it's added", yet 38 arrive ticked and one button adds them.
4. **No paid extra depends on photo permission** as drawn: the sticker photo uses the system picker. The photo search is not on the paid list. Keep it so.
5. **Store pictures and first version must match.** Pictures 4 and 6 show the spreading colour and the year wheel, which the plan puts in later updates. `research/08-app-store-path.md` records that pictures must match the app and that paid extras shown must be labelled. None of the six leads with a paid extra.
6. "Every country is a sticker" is true only if plain stickers cover the other 177.
7. Two lasting promises are printed in the app: "Your passport is free. It always will be" and "This list will not change under you". Both should be deliberate.
8. Western Sahara, Taiwan, Kosovo and Palestine are now named or coloured on screen, with no word on disputed borders.
9. No map credit appears on any screen, and About is undrawn.
10. If iCloud is not in the first version, three screens make a false claim.

---

## 8. Where a note and a screen disagree

| Note | Screen |
|---|---|
| Year wheel: a run through countries uses Skip and Stop (08b); 08 is for a single place, and its board caption says "One place" | `08` also reads "Add years · 1 of 16" but has "Not now" and no Stop. `08` is out of date for a run |
| Price: the list of screens still drawn as unlocked | Leaves out `sticker-photo/01` and `share/03` |
| Settings: "No account, price or social row" | `price/04`, `04b` add a price row (a proposal) |
| Settings: all three counts can be rebuilt from the file | The columns shown cannot carry month, home or repeat visits, and show no row without a city |
| Photos and Settings: each is checked before it is added | All ticked by default; option B ticks at once |
| Map: "Tapping one zooms in and splits it" (first section) | `01c` shows a label first; a later note is right |
| Stick it in, board caption: "Hold any sticker to lift it again" | `share/03` and `sticker-photo/06`: holding opens a menu |
| Study brief (BEST.md): "no paywall screen" | Superseded by the owner's later words |

## 9. Hardest new things to build (my order)
1. The photo search: real libraries, city matching, doubt rules, speed, running on while the app is used.
2. iCloud sync with pictures, shown as working from day one.
3. Share pictures that look hand-packed for any number and mix of stickers.
4. Cutting, turning and folding any of 197 stickers, plain ones included, with a photo behind.
5. Merging and splitting markers, and the lit globe, on top of yesterday's hardest item.
6. The clip, if it is ever wanted.

**Not checked:** the tap-through itself, motion, how the pictures look on a phone, any Apple rule (nothing was looked up), and the licence of the region shapes. The `AUDIT9` and `VERIFY9` files were skimmed for open points, not re-tested item by item.
