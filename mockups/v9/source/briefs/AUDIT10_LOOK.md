# Outside check of v9: the look (26 December 2026)

**Verdict.** v9 is clearly better than v8, and all ten changes landed; I found no picture left in the old look and no A.
The navy Passport, the page-coloured glass and the slate land do make it one app, except Settings and the top of Places, which still stand on flat black.
What holds it back is a handful of second-rank screens: land that steps back has lost its continent's colour, the turned sticker lies on a busier page than before, and a few pictures (one country, the Japan photo, the pin route) are well below the best ones.

**How.** I scanned every picture in all 15 folders and `app-icon/` on contact sheets, then opened about 100 v9 pictures at full size, 24 of them beside v8. The rest I saw only on contact sheets. I left out the `00-` boards, except the store row. The five same-file pairs are identical.

**Counts: 0 A, 10 B, 14 C.** "Old" = already so in v8. "Worse" = worse than v8.

## Findings

| # | Grade | Picture | Where | What is wrong | Sure |
|---|---|---|---|---|---|
| 1 | B, worse | `map-tab/04`; `year-wheel/08`, `08b` | Europe and Morocco, map-tab/04 about (305, 385) and (315, 455) | Stepped-back Europe is pale lilac and Morocco dusty rose. v8 kept them ochre and orange. The continent's colour is gone, and lilac is close to Asia's violet. In `08b` France is #7F778C, lighter than the unvisited land beside it (#384D67), so it does not step back. The approved sheet showed only coral stepping back, never yellow or orange. | High |
| 2 | B, worse | `sticker-photo/04`, `04b`, `05` (and `passport/04`) | Whole page behind the sticker | v8 blurred the page. v9 leaves about 15 sharp stickers under a grey veil, so names and heads poke out round the photo ("MEXI", "ERU"). The cream paper turns dull grey. "Open in Places" (about y 614) lies on top of the bottom rows of stickers. | High |
| 3 | B, worse | `places-tab/12` | Dashed shapes, y 595 to 705; Spain, x 260 to 386 | Three grey blobs replace v8's one clear dashed row with a plus. They look like unloaded pictures and nothing says "tap". Spain is a blurred grey smear with soft top and bottom edges: the only land in the app with no coast or border. | High |
| 4 | B, worse | `year-wheel/02` to `05b`, `app-store/06` | The pointer, about (201, 588) | The pointer was clean white. It now takes a mint or pink tint and has a hard-edged grey patch right of the stem. It looks like a drawing fault on the most important mark of the wheel. | High |
| 5 | B | `stick-it-in/03` against `01` and `04` | Bottom row, y 595 to 695 | Italy, Colombia and the Netherlands stand 8.3 pt further left than in the pictures before and after (measured, 25 px). Brazil and Germany also sit higher. The page seems to jump when the sticker lands. | High on the shift; it may be meant |
| 6 | B, worse | `stick-it-in/06` | Waiting strip, x 70 to 110, y 755 to 770 | The fanned New Zealand and Ireland stickers show cut names: "W", "AND", "AND". It reads as broken text. v8's round stickers had no names here. | High |
| 7 | B, old | `photos/04`, `photos/05` | Small photos of Essaouira and Coimbra | The same castle-at-dusk scene stands for a Moroccan port and a Portuguese town. It weakens the one feature that must look trustworthy. | High |
| 8 | B, old | `sticker-photo/04b` | The photo | The mountain looks computer-made: crumpled texture, a knife-straight ridge, no scale. It says nothing of Tokyo, Kyoto, Kanazawa or Hiroshima. Beside the good Portugal tram it looks fake. | High |
| 9 | B | `pull-a-pin/06` | y 65 to 85 and y 290 to 320 on the globe band | The map is a blue band melting into black above and below, with no rim, curve or glow. Every other globe screen now has a lit ball, so this looks like the previous app. | Medium |
| 10 | B | `settings/01`, `02`, `03` | Whole ground | Flat black with neutral charcoal cards. It opens from the navy Passport cover, so the jump is seen every time. Only the Chicago card belongs to v9. | Medium: the written rule names only screens that stood on violet |
| 11 | C, worse | `map-tab/01` and its family | Marker "6", about (306, 440) | The marker hides most of Morocco, so Africa's one orange country is hard to see. | High |
| 12 | C | `map-tab/07` | Spain, y 125 to 175 | Yellow fades to black through a dusty brown-mauve band behind the wheel button. | High |
| 13 | C | `map-tab/04`, `year-wheel/08`, `first-launch/04` | Canada, Mexico | Stepped-back coral is plum. It is what the approved sheet shows, but it sits close to the "aubergine" on the leftovers list. | High |
| 14 | C | `places-tab/13` | Calendar button, about (294, 403) | It covers Edinburgh's pin and sits on the yellow land, not on the row it belongs to. | High |
| 15 | C | `places-tab/06` | Globe button, about (352, 400) | It floats between the map and the first row and belongs to neither. In `05` and `13b` it sits on the map and looks right. | Medium |
| 16 | C | `places-tab/01`, `10` | Search field beside the sort button, y 140 to 184 | Neutral grey field beside blue-black glass: two materials in one row. | Medium |
| 17 | C | `passport/02`, `07` | Europe, about x 172 to 215, y 285 to 318 | Nine yellow pieces with dark and white edges at this size turn to mush; Greece is a hook. The Americas are lovely. | High |
| 18 | C, old | `passport/02`, `07` | Alaska | Tan while the USA piece is coral, with no explanation. | High |
| 19 | C | `price/02` | Whole sheet | Its navy (about #14355D) is much brighter than the other Passport sheets (#0F1A30). | Medium |
| 20 | C | `widgets/01` | Small "19" widget; the icons | The widget is flat black while the wide one glows navy. The app now has an icon, but the home screen shows only blank squares. | High |
| 21 | C | `share/picture-2025` | The "New" tag | It lies on the volcano and part of a neighbour. | Medium |
| 22 | C | `app-icon/icon-1024` | Ball's edge, x 380 to 440 and 580 to 645, y 146 to 165 | A dashed reddish hairline where the curved lines meet the edge. Seen only when enlarged. | High |
| 23 | C | `app-store/05` | New England and New Jersey | Massachusetts and New Jersey are coral without a code; several small states have none either. | High |
| 24 | C | `app-store/04` | Whole picture | The plainest of the six: upright phone, dark globe, one large pin. | Medium |

## 1. The ten changes
| Change | Landed? | Shows it best | Missing, weaker or overdone |
|---|---|---|---|
| 1 Lit globe | Yes, as good as the test | `map-tab/01`, `year-wheel/03`, `first-launch/05` | `pull-a-pin/06` has no rim or glow (9); marker on Morocco (11) |
| 2 One slate | Yes, everywhere | `places-tab/03`, `06`, `settings/01` | Stepped-back yellow and orange (1); Spain on `places-tab/12` (3) |
| 3 Navy Passport and glass | Yes, everywhere | `passport/01`, `03`, `share/01` | Dull grey paper under the veil (2); brighter price sheet (19) |
| 4 Places | Yes | `places-tab/01`, `04`, `13b`, `14` | `12` (3); button places on `06` and `13` |
| 5 Sticker page | Yes, better than the test | `passport/03` | `stick-it-in/03` row shift (5) |
| 6 Redrawn stickers | Yes, all four, wherever stickers appear | `passport/03`, `app-store/02` | None |
| 7 Overview, open book, cover | Yes; Belgium, Switzerland and Austria no longer look visited | `passport/02`, `05`, `01` | Europe too small for the effect (17) |
| 8 Sticker in the message; Portugal | Yes, new country only | `map-tab/05`, `07` | Fade on `07` (12); fan on `stick-it-in/06` (6) |
| 9 Store row | Yes; both test flaws fixed | `app-store/02`, `03` | `04` (24), codes on `05` (23) |
| 10 Icon A | Yes | `icon-preview` | Hairline (22) |
| Also | Menus, continent bar, 2025 in coral, share pictures: all done | `places-tab/09`, `sticker-photo/06`, `share/picture-2025` | None |

## 2. Leftovers
I hunted for each item on the list and found none: no violet ground, veil or blur, no charcoal glass on navy, no old Japan or Costa Rica, no clock icon, no striped strip, no flat continent strip, no bold menu with the icon at the right, no yellow 2025. The nearest thing is the plum of stepped-back coral (13), which was approved. `passport/ground-test` shows the old violet on purpose.

## 3. One app?
**Yes.** Side by side, the lit globe, the blue tiles and the navy book share one family of blues, one glass, one type and one set of continent colours. Tab bar, plus, menus, messages and sheets match across folders. The Passport no longer looks like a guest.

Where it still slips:
- **Places** is the darkest tab. Its tiles are v9, but the head of the page is flat black between two tabs that glow.
- **Settings** is the one place that looks like another app (10).
- **The pin route**, `pull-a-pin/06`, still has the old black bands (9).

## 4. Regressions and the five weakest pictures
Worse than v8: findings 1, 2, 3, 4, 6 and 11. I found no text on the new grounds that was hard to read, and no sticker that lost charm: the frog, Japan and Greece are better than what they replaced.

1. **`places-tab/12`.** Give Spain its coast and border as other tiles do, and put back one dashed row with a plus, or three shapes with a plus in the first.
2. **`sticker-photo/04b`.** A new photo stand-in at the level of the Portugal tram: a street, a gate or a train in Japan. Blur the page behind.
3. **`map-tab/04`** (with `year-wheel/08`, `08b`). Mix stepped-back yellow and orange so that they stay a dim gold and a dim amber, and no brighter than stepped-back coral.
4. **`pull-a-pin/06`.** Let the ball's curve, rim and glow show at the top, as on `map-tab/02`, and drop the lower black fade.
5. **`settings/01`.** Stand it on the Passport's navy with sheet-coloured cards, since that is where it opens from.

## 5. Icon and App Store row
**Icon: holds up.** It is bold, plainly the cover's ball, and still clear at 60 px on dark and light. It is the simplest thing in the set, which is right. Clean the hairline. The dark, clear and tinted versions are not drawn.

**Row: holds up, and is the biggest step from v8.** Pictures 2 and 3 are award level; 1 sells the globe at once; 5 and 6 each have one strong object. 4 is the weak one. Four of the six still use the same upright phone in the same place.

## Clearly better than v8
- Home: the ball looks lit, Europe is one marker, and the wheel icon says what it opens.
- `map-tab/07`: Portugal is now a picture worth keeping.
- `passport/03`: the best screen in the app; calm rows and no sticker covering another.
- The open book: fold, page edges and lifted corner, without fuss.
- Unvisited land on Places: no more green-grey.
- `stick-it-in/07`: the plain stickers for New Zealand and Ireland fit the hand-drawn ones.
- The city sheet and swipe on Places look designed, not standard.
