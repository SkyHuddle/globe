# Measured match and fit, v9: places-tab, photos, settings, price, passport, stick-it-in, sticker-photo, share

Checked by `aud-fit-2`, 26 December 2026. All pictures of these eight folders (not the `00-` boards) were opened beside their v8 twins and measured with Pillow and numpy. All positions are in pt.

## Verdict
The fixed frame holds: status bar, back and share buttons, tab bar, plus, toast, sheets and share buttons stand on the same pixels as in v8, and I found no text below 4.5:1 that is meant to be read. All counts agree and I found no wrong visited country, no half-old picture and nothing of grade A. Three things need work before it is called clean: the new United Kingdom sticker is cut off flat on every Places tile, the vinyl world map hides whole countries that v8 showed, and several share pictures still lay one sticker over another's drawing although the notes say they do not.

## Findings

| Grade | Picture | Where | What is wrong | Sure |
|---|---|---|---|---|
| B1 | places-tab/01, 05, 09, 10, 13, 13b, 14; photos/04, 08 | United Kingdom sticker; on 05 its top edge at y 213, its foot at y 287 | The white cut line is sliced off flat above the spire and at the lower right foot. On 05 the top row of the rim is a straight 11 px and the foot ends on a straight line; v8's rim was round all the way. In `passport/03` the same sticker is whole, so the small copy is being cropped. No other sticker I checked on the tiles is cut. | High |
| B2 | passport/02, 07 | World map, Europe (x 170..215, y 275..325) and Central America (x 95..115, y 330..350) | The white rims cover whole unvisited countries. Ireland, Denmark and Panama are gone; Cuba is almost gone; Northern Ireland is not on the United Kingdom's piece. v8 showed them all. `passport/notes.md` says the worst case is 38% of North Macedonia. No unvisited country reads as visited. | High |
| B3 | share/picture-all-time, share/01, price/01, share/00-ground-tests | Columns 2 to 4 of the stickers | Greece hides the flag on Germany's castle; Germany covers the tip of the Eiffel Tower; Morocco covers the top windmill blade; Peru covers a wing tip of Colombia's bird; Brazil covers Canada's peak and leaf tip. `share/notes.md` says nothing lies on another sticker's drawing. | High |
| B4 | share/story-all-time | Germany (right edge), Netherlands | The United Kingdom hides Germany's flag; Colombia covers the top windmill blade. Same broken promise as B3. | High |
| B5 | share/picture-2026, share/02, price/03 | United Kingdom, Mexico | Morocco's rim covers the tip of the clock tower's spire (the notes say it is clear); the United Kingdom's rim covers Mexico's top sun ray. | High |
| B6 | share/picture-2025, story-2025 | "New" badges | The badge on Costa Rica hides the volcano's cloud and touches the frog's right eye. The one on the Bahamas now also touches the flamingo's beak; in v8 it covered only the palm. | High |
| B7 | passport/06, 07; stick-it-in/01, 02, 05a, 06 | Waiting strip, text at x 65..170, y 727..770 | The printed globes run behind the words "Australia", "sticker is waiting", "are waiting". Contrast is fine (worst 7.7:1), but the lines cut through the letters and the words look untidy. The strip on the back of a sticker (`sticker-photo/04`) keeps its globes clear of the words. | High on fact, medium on grade |
| C1 | places-tab/13 | Calendar and bin, x 272..316 and 326..370 | The gap is 10; paired controls have 8 everywhere else. Both are 44 across. | High |
| C2 | stick-it-in/06, 07 | First sticker row under the header rule | The highest sticker starts 5.3 under the rule; on every other Countries page it is 9.0 to 9.3. | High |
| C3 | stick-it-in/03 | "First in Oceania" label | Tight: about 9 to "Countries", about 11 to "20", about 4 above the rule. Nothing touches. | High |
| C4 | stick-it-in/06 | Three stickers on the strip | They overlap, so the names read "EW / AND" and "AND". The notes say each can be told apart. v8 hid them too. | High |
| C5 | sticker-photo/01, 04, 04b; passport/04 | "Open in Places" pill, y 580..628 | It now stands on the sharp, dimmed page: it cuts the foot of the United Kingdom and the tops of Colombia and the Netherlands. The label reads well (11.9:1). In v8 the page behind was blurred, so nothing looked cut. | High |
| C6 | share/story-all-time | Foot, right | The Bahamas sticker's rim ends 11 px (of 1920) above the small globe beside "Skyler". Nearly touching; the other pictures keep 23 px or more. | High |
| C7 | share/03 | Held Iceland sticker, top | Its rim touches the header rule. Same in v8. | High |
| C8 | places-tab/14 | List behind the sheet | It stands about 3 lower than in v8 and the sheet's top about 2 lower. Harmless, probably needed for the new sheet. | High |
| C9 | share/01, 02; price/01, 03 | Share sheet | It fills x 0..402 and runs off the foot, not 8..394 ending at 849/850. Same in v8; either change it or write the exception into the measures. | High |

## Fixed measures
| Measure | Result |
|---|---|
| Status bar, home bar, tab bar, plus, back, share, sheet buttons: v8 against v9 | 0 px shift on every picture where both show them (edge profiles matched) |
| Tab bar | x 16..292, y 791..853; plus x 324..386, centre (355, 822) |
| Toast (`places-tab/13b`) | y 723..779, left edge x 16 |
| City sheet (`places-tab/14`) | x 8..394, ends y 849 |
| Round globe button | 44 x 44, 12 from the card's edges |
| Swipe's calendar and bin | 44 x 44 |
| Visit pills | 44 high (y 663..707), gap 8; "Show on map" 50 high |
| Share-sheet buttons | y 797..847, gap 8 |
| Places tiles | 88 high, gap 8 |
| Pixel-identical pairs | all five pass `cmp` |

Type: I saw no reading text under 11. The only smaller letters are inside pictures of other things (small widgets and share pictures on `price/02`), as in v8.

## Contrast, lowest values found
| Ground | Text | Worst |
|---|---|---|
| All 20 tiles | White facts line, measured against the brightest pixels in the words' area | 5.5 (Italy); 6.0 or more on the other 19 |
| Opened countries | Years on an unfolded region | 5.7 |
| Opened countries | Small grey city names (02, 04) | 5.95 |
| City sheet | "Remove Edinburgh", red | 4.8 |
| Menu glass | "Remove country" / "Remove photo", red | 4.7 / 4.8 |
| Photo rows | Dates and reasons | 6.6 |
| Counts on the map (`photos/09`) | "states" | 5.7 |
| Navy ground | Page names, hints under the book | 7.7 |
| Navy glass | Tab labels, "Cover", "Open in Places" | 8.8 |
| Price page | Small grey lines | 7.3 ("Extra" tag on 01: 5.1) |
| Cream page | "ME" beside the state, `passport/05` | 4.5 |
| Cover | Gold "SKYLER" and small line | 5.2 |
| Strip over the photo (`sticker-photo/03`) | "Portugal · 2019" | 4.9 |

Below 4.5 only where it is meant to be quiet: "Cover" while a sticker is in the air (2.5), the fading last rows of the table on `settings/03`, and pages behind a veil. The two red menu lines and "ME" have almost nothing to spare. The continent pill carries no words; its key measures 5.7 or more.

## Facts
- 19 countries, 23 of 50 states, 164 cities on every picture that gives them; 20 / 6 of 7 / 165 after Australia; 32 and 22 only in the look-ahead pictures 05b, 06, 07. State regions on `passport/05` add up to 23, continents on 02 to 19.
- Countries page: Mexico, Iceland, Portugal, Peru, France, Costa Rica, United States, Morocco, Canada, Greece, Japan, Brazil, Spain, United Kingdom, Bahamas, Germany, Italy, Colombia, Netherlands. All 19 are coloured on the map of `passport/02`. Belgium, Switzerland and Austria read as not visited.
- The fold is on Portugal only; five folds on `sticker-photo/07` only.
- 2025 is coral on its picture and its story. No share picture has the continent strip.
- Price page: words, $9.99 and the four extras are the same as in v8.

## Every wording difference, v8 to v9
| Picture | v8 | v9 | Part of the ten? |
|---|---|---|---|
| photos/02 | We never copy or upload a photo | Looking copies and uploads nothing | The approved change; the only one in photos |
| settings/01; price/04, 04b | Text size follows your iPhone | (gone; a small globe stands there) | **No.** Noted in settings/notes.md only |
| stick-it-in/03 | First time in Oceania | First in Oceania | **Not named**; follows from the one-line title |
| Countries pages (passport/03, 06; stick-it-in; sticker-photo; share/03) | "19 countries", "20 countries", "22 countries", "32 countries" as a large line | "19", "20", "22", "32" beside the title | Yes, 5 |
| stick-it-in/05a | We stuck the other 18 in for you (one line) | Same words, four lines at the page's foot | Words the same |
| places-tab, opened countries | Show on map (button) | Globe picture, no words | Yes, 4 |
| places-tab/13 | Edit date / Remove | Calendar and bin, no words | Yes, 4 |
| places-tab/14 | 2016 · Edit date | Visits, and a pill "2016" | Yes, 4 |
| places-tab/14 | Add another visit | + Visit | Yes, 4 |

In the tram "photo" the route board now reads "28E GRAÇA".

## Moved since v8, on purpose
"Tap to turn back" from under the sticker to under the book, clear of it; "Open in Places" up by about 39; menus on `share/03` and `sticker-photo/06` narrower with rows of 48 (one menu style); `settings/03` sheet 4 taller; Countries rows moved up into the freed line. On `stick-it-in/03` the last row is pressed aside for that moment. I found no fixed control off its place.

## Clearly better than v8
- The Countries page: no sticker covers another, none passes the foot or the header rule.
- One even sea on the tiles; words measure higher and the dark vertical band is gone.
- The city sheet and the swipe look like controls, not like a list row with words squeezed in.
- 2026, 2025 and story-2025 show far more of each sticker than v8 did.
- Navy ground, glass and menus agree across all eight folders.

## Worse than v8
- The clipped United Kingdom sticker (B1).
- Ireland, Denmark and Panama missing from the map (B2).
- Globes behind the words on the waiting strip (B7), and a sharp page behind the "Open in Places" pill (C5).

## Limits
Contrast is the text's core colour against the pixels round the letters. The 20 tiles were measured on the newest tile pictures in `out/v9/places-tab/tiles`, and the visible ones again on the screens. Wording was compared by eye and by comparing the text in the two sets of scripts.
