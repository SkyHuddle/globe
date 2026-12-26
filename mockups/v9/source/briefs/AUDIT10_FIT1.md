# Outside check of v9, part FIT 1: measured match and fit

Checked by `aud-fit-1`, 26 December 2026. Folders: `map-tab`, `first-launch`, `pull-a-pin`, `year-wheel`, `widgets`,
`large-text`, `app-store`, `app-icon`. Every picture except the boards was opened; positions, gaps and contrast were
read from the pixels (px / 3 = pt, good to about 0.33 pt). All values in pt unless marked.

## Verdict
Nothing here is broken: 0 A, 5 B, 10 C. Every fixed control stands exactly where it stood in v8, all counts add up,
all measured text on the new grounds passes 4.5:1, and the five identical pairs are identical. What is left is small:
one line of text touched by the lifted states map, two Morocco markers still standing on Spain, one marker drawn with a
heavier outline, and one sticker almost on the small ball in the share picture.

## Findings
| # | Grade | Picture | Where | What is wrong | Sure? |
|---|---|---|---|---|---|
| 1 | B | `app-store/05-all-50-states` | Line "First state: Illinois · Jun 2014", px x 646 to 653, y 1169 to 1170 | The white edge of the lifted map (tip of Minnesota) touches the foot of the "2" of 2014 and covers its last two pixel rows. The rest of the line has only a few px of air. The folder's notes say "No row or number is covered". v8 had the line clear | High |
| 2 | B | `large-text/01-map-large` | Marker "6", head at about (302, 397) | Morocco's larger marker covers the south coast of Spain. Home was fixed for exactly this (its head is clear of Spain); the large-text version was not | High |
| 3 | B | `year-wheel/03-a-year-filling`, and the same ball in `app-store/06-watch-your-years` | Marker "5", head at (293, 261) | Morocco's "5" stands on Spain and hides about half of it, so it reads as Spain's number. Europe's own 31 cities have no number here, which makes the misreading likely. Same as v8; the v9 rule (no number on another continent) was not applied | High |
| 4 | B | `map-tab/05` = `pull-a-pin/04`, `pull-a-pin/02`, `02b`, `03`, `07`, `07b`, `app-store/04` | Tokyo's marker, for example at (213, 215) | Its dark outline is 1.0 thick; every other single marker has 0.3 to 0.7 (`map-tab/01b`, `02`, `07`, `first-launch/03`, `05b`). It looks bolder and smaller than the rest. The notes say the edge is thinner "on all markers"; here it is not. Same as v8 | High |
| 5 | B | `year-wheel/07-share-this-year` | Foot of the Mexico sticker over the small ball before "Skyler", about (263, 739) | About 2 between the sticker's white edge and the ball, 0.7 counting its shadow. v8 had 5.7 on the same measure. The sticker looks as if it stands on the ball. If `share/picture-2026` uses the same layout it needs the same look (not measured) | High on the gap |
| 6 | C | `first-launch/06`, `08`, `09` ("1 city"), `02`, `03`, `03b` ("1 of 2"), `year-wheel/08`, `08b` ("1 of 16"), `large-text/01` ("11 cities") | After a figure ending in 1 | The space is the same everywhere, 6.3, but it is now looser than the other spaces: 4.3 after other figures, 3.3 to 3.7 after "of". v8 had 4.7 to 5.0. At large size 8.7 (v8 6.7). "1 city" now reads slightly pulled apart. Done on purpose, but it overshoots by about 1.5 | High on the numbers, medium on taste |
| 7 | C | `map-tab/07-zoom-country` | Fade under the counts, x 125 to 402, y 140 to 175 | The yellow passes through grey-brown: (75, 68, 70), (105, 95, 90), (138, 121, 105). The notes call it mauve; most eyes will call it taupe. Better than v8's olive | High on colour |
| 8 | C | `map-tab/02-country` | Head of the Gulf of California, about (37, 370) | A small dark brown smear on the water, inside the white coast: Mexico's lifted shadow mixed with coral. Same as v8, but brown is on the list of leftovers | High |
| 9 | C | `map-tab/05`, `pull-a-pin/03`, `04` | "Add date" and "Undo" in the sticker message | Drawn 36 high, 8 apart (689 to 725, 733 to 769). They reach 44 only if each takes half the gap. Same as v8 | High on size |
| 10 | C | `first-launch/09` | The two round buttons on the Bahamas card, (308, 377) and (354, 377) | Drawn 36 across, 46 between centres. The close button on `map-tab/02` was raised from 36 to 44 in v9, so two sizes now stand on two very similar cards | High |
| 11 | C | `app-store/01-everywhere-youve-been` | Mexico sticker beside the plus | 2.7 (app pt) between the sticker and the plus circle. It looks like a near miss | High |
| 12 | C | `first-launch/03-the-wall` | Brazil sticker, about (310, 655) | It covers the "J" of Japan ("apan") and nearly all of Jamaica. Known, half a second long, same as v8; in a still it looks like a mistake | High |
| 13 | C | `pull-a-pin/02b-turn-the-globe` | Marker at (373, 303) | "51" on the western United States is the number Europe has on home. It may be right for this view, but the two will be confused. Same as v8 | Low that it is an error |
| 14 | C | `first-launch/02`, `04`, `04b`, `07` | Foot of the globe | The globe fades into a flat near-black band, while on `03` and `03b` it melts into the navy glow. Two kinds of ending within one flow | Medium |
| 15 | C | `year-wheel/notes.md` | Screen 6 | Still calls it a copy of `v8/map-tab/01-home.png`. The picture is right (it equals v9's home); the note is old | High |

## Checked and right
**Fixed measures.** v9 against v8 by matching edges, all phone screens in these folders:
- Status bar, counts row, wheel or close button, tab bar, plus and home indicator: 0 shift where both sets show them.
- Counts row centred at 201 (labels at 85, 201, 317; at large size 77, 201, 325). Tab labels centred at 64.8, 154.2, 243.7, so three equal tabs. Plus centred at (355.0, 822.0).
- Sticker message x 16.0 to 386.0, y 679 to 779, also on `first-launch/05a`. Dark message 707 to 779 and 723 to 779.
- Button rows, date sheets, share sheet, photo card, tiles and the opened card: the same edges as v8 within 0.3. Paired buttons 8 apart, also in the large-text message.
- The only control that changed on purpose is the close button on `map-tab/02`, 44 now.
- Marker figures 10.7 to 11.0 high (size 15); 12.7 to 13.0 at large text.

**Contrast, on the real pixels behind the words**
| Text | Worst found |
|---|---|
| Tab labels: home / over green Brazil / Portugal | 10.0 / 8.7 / 8.6 |
| Count labels, white-grey, over the glow | 12.5 or more |
| Count labels stepped back on first launch, and coral ones | 5.6 and 5.4 |
| Stepped-back counts on `map-tab/04` | 7.1 |
| Dark message words on cream / quiet line | 16.3 / 8.7 |
| Black "Sydney" on pink | 6.5 |
| White names in the loupe on slate (`pull-a-pin/02`) | 4.7 |
| "Melbourne", "Brisbane", "Cairns" on the sea | 5.2 |
| Words on the soft wedge (`year-wheel/05`, `05b`) | 5.7 |
| Lock Screen widgets, on the dark wallpaper | 4.8 |
| Widgets on the sheet, dark and light, captions too (against the middle tone of the ground) | 5.6 |
| White words on the Places sea | 8.7 |

"Chicago" on `first-launch/02` has a median of 13, but drops to 3.9 where a thin white state border runs behind a letter
(v8 4.0). Its shadow carries it; no finding. The grey "Save" on the date sheets is switched off and was not judged.

**Facts**
- 19 / 23 / 164 on every resting screen, on the widgets and in `app-store/01`; 20 / 23 / 165 after Sydney; 19 / 23 / 165 after Monterrey and after Lisle.
- Home's seven markers: 26 + 35 + 26 + 10 + 6 + 51 + 6 = 160. The other 4 are Japan's, round the back, so 164 is right. "51" equals the sample's nine European countries. Large text has 27 for 26, so 161 + 4 = 165.
- First launch: 9 ticked countries and "9"; 3 and "3"; 12 lit states and "12"; 3 + 1 + 2 cities and "6 cities"; 19 - 3 = 16 without cities.
- Wheel: every wedge has the colour the rule gives (2014, 2015, 2025 coral; 2016 to 2019, 2023 yellow; 2020, 2022, 2026 green; 2021 orange; 2024 violet). 2026 is coral on `05`, because Mexico is new there: right by the same rule. 2022 stops at 116 in mid-year and ends at 126 on the clip: both right.
- Widgets: the bar shows 5, 3, 9, 1, 1. The Bahamas is the newest country.
- `app-store/03` to `06` show the v9 screens. `04`, `05` and `06` match them at 936 px wide, centred, 177 px each side. `01` is the Map without its own globe, as its notes say. No "TEXAS" sticker; Texas is lit; 23 states are filled.
- Icon: 1024 x 1024, RGB, no transparency, colour right into all four corners.

**Pairs** (`cmp`): all five identical: map-tab/05 = pull-a-pin/04; map-tab/01 = year-wheel/06; photos/01 = first-launch/08; sticker-photo/04 = passport/04; stick-it-in/01 = passport/06. No picture in these folders is still the v8 file.

## Clearly better than v8
- The wheel's own icon, and glass that takes the colour of its page (Portugal, Mexico, 1b).
- One marker for Europe; Morocco's marker on home is clear of Spain.
- `map-tab/07`: Portugal and Spain are true yellow; v8's pale olive is gone. Names on white plates read at once.
- The sticker message: real sticker, clear of the words by about 9, small globes faded behind the text.
- `pull-a-pin/05`: "Monterrey" now has air on both sides; in v8 it nearly touched Florida.
- `year-wheel/07`: no sticker hides another's name any more.
- `app-store/05`: all 23 states, no loose Texas or California.

## Worse than v8
- Finding 1 (text touched by the map), finding 5 (sticker close to the small ball), finding 6 (space after 1).

## Not checked
The `00-*` boards, motion, real devices, and whether each marker stands on its true city. Type sizes were judged from
letter heights and scripts, not measured on every word. Small words inside pictures of pictures (share sheet, store
phones) are below 11 by nature and were not counted.
