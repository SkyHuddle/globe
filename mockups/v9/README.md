# v9: the polished set

v9 is the whole app with the ten polish changes applied, on 26 December 2026. The set before it is `v8`; the tests that led here are in `v9-polish-tests`. The code as it was when these pictures were made is in `source/`.
Every screen was drawn again by the app's own code (`/home/user/v2/screens9/`, stickers in `/home/user/v2/stickers9/`). All places, dates, names and photos are sample data.

## The ten changes
1. A lit globe in a soft navy glow, one marker for Europe (seven in all), and the year wheel's own icon.
2. One slate for land not visited, everywhere. Land that steps back takes an evening colour, never black or brown.
3. The Passport stands on navy with a glow. Glass takes the colour of its page.
4. Places: one brighter sea, a round globe button for "Show on map", a city sheet in the sea's blue, a real swipe.
5. The sticker page: title and count on one line, calm rows, no sticker on another.
6. Japan, Greece, the United Kingdom and Costa Rica redrawn; a smoother cut line on all; a new plain sticker for a country with no drawing.
7. The Overview's map as vinyl pieces, the open book as a book, foil lit from one side on the cover, one cream backing paper.
8. The sticker itself in the "is waiting" message, for a new country only. The Portugal close-up in the app's own colours.
9. The App Store row (see `app-store/notes.md`).
10. The app icon (see `app-icon/`).

Also: one menu style, one continent bar, 2025 in coral, share pictures without the continent strip.

## The values
| What | Value |
|---|---|
| Ground, Map | #0B0C0E, with the globe's navy glow round a whole ball |
| Ground, Places | #0B0C0E, with a soft navy light at the top: #132C55, gone at y 390. Flat with Increase Contrast |
| Ground, Passport, Settings, price page | navy: #09142E at the edges, #17416E behind the book, #0C2145 where one flat colour is needed |
| Sheet over the Passport | #0F1A30 |
| Veil on the Passport | #040A18 at 55%; 68% behind a turned sticker |
| Glass | body #122440 on navy, #191B21 on near-black; tint 72%, up to 86% over something bright; blur 24 |
| Globe, seen whole | sea #1656A8, shore #2B9AD6, land not visited #678094 |
| Globe, close up | sea #0F3F7B, shore #1A72B2, land #5E7588, no glow |
| Map tiles | sea #0F3C78 at the left to #13498F at the right, shore #1874B6, slate #516575 (the same land, as it reads on the globe) |
| Stepped back | coral #764163, orange #8B6480, yellow #7F7790, green #2A6A72, violet #524C98, pink #80497F, sea #143767 |
| Continents | North America #FF6A5A, South America #34D17F, Europe #FFC53D, Africa #FF9A3D, Asia #9B8CFF, Oceania #FF7AB8 |
| Page and backing paper | #F6F1E7 and #F7F5F0 |
| Red words on the sea | #FFA0A7 |

The globe's light comes from the upper left. A visited country keeps its continent's full colour on the far side too.

## After the outside check
Three checkers measured and looked at the whole set (`source/briefs/AUDIT10_*.md`). The larger changes that followed:
- **Settings** (and `price/04`, `04b`, which show it) stands on the Passport's navy, because it opens from the Passport's cover.
- **Places** has a soft navy light at the top, so the three tabs belong together. First launch 06, 08, 09 and the photo screens take it too.
- **`app-store/04`** is a new composition without a phone: the ball close up, one large pin, the wave and the message.
- **Japan's stand-in photo** (`sticker-photo/04b`) is new: a path of red shrine gates. It used to be a mountain that was plainly not in Japan. Like all photos here it is computer-made.
- Land that steps back keeps its continent's own hue (`map-tab/04`, `year-wheel/08`).
- No sticker covers another's drawing on the share pictures; `share/picture-all-time` and the year pictures are packed again.
- The United Kingdom sticker shows its whole rim on the tiles.

## Words that differ from v8
Everything else is word for word as in v8.

| Where | v8 | v9 |
|---|---|---|
| `settings/01`, `price/04`, `04b` | Text size follows your iPhone | removed |
| `photos/02` | We never copy or upload a photo | Looking copies and uploads nothing |
| `first-launch/04` | Tap any you’ve been to, or finish | Colorado added · Tap any others, or finish |
| `first-launch/04b` | Tap any you’ve been to, or finish | Utah added · Tap any others, or finish |
| `first-launch/04`, `04b`, on the map | Colorado | removed; the line above names the state |
| `passport/03`, `06`, all of `stick-it-in`, the page behind `sticker-photo` and `share/03` | Countries, and under it "19 countries" (20, 22, 32) | Countries, and at its right "19" (20, 22, 32) |
| `places-tab/13` | Edit date, Remove | two icons; VoiceOver says "Change date" and "Remove Bath" |
| `places-tab/14` | 2016 · Edit date | 2016, a pill under the new word "Visits" |
| `places-tab/14` | Add another visit | + Visit |
| `places-tab/05`, `09`, `12`, `13`, `13b` | Show on map, as a button | a round globe button (the words stay in the "…" menu and on `14`) |
| `places-tab/12`, on the map | Lisbon | removed; the row under the map says it |
| `widgets`, Lock Screen | with the continent bar | without it; same words |

"Change date" on 13 and "Edit date" elsewhere mean the same thing. Pick one when the words are settled.

## Pictures that are the same file twice
If you make the first one again, copy it over the second, wait a few seconds and check with `cmp`. All five were identical after the last run.

| First | Second |
|---|---|
| `map-tab/05-sticker-waiting.png` | `pull-a-pin/04-new-country.png` |
| `map-tab/01-home.png` | `year-wheel/06-closing.png` |
| `photos/01-offer.png` | `first-launch/08-photos-later.png` |
| `sticker-photo/04-with-photo.png` | `passport/04-turned-over.png` |
| `stick-it-in/01-it-arrives.png` | `passport/06-a-country-is-waiting.png` |

## Old looks shown on purpose
- `map-tab/00-map-tab-board.png` sets v7's home beside today's, and says so.
- `passport/ground-test.png` shows the old violet beside the navy that was chosen, and says so.
- `sticker-photo/07-wall-hint.png` is the only picture with five folded corners: it looks ahead. Elsewhere only Portugal has a photo.

After a figure that ends in 1 ("1 country", "21 places") the space is a little wider everywhere (`screens9/q_air.py`).

Each folder has a `notes.md` with a "v9" section and what is still weak.

## The last run
Every screen script ran once more from the final code, with every kept globe and map drawn again from nothing, and each new picture was compared pixel by pixel with the one before. The scripts are in `source/screens9/`, the stickers in `source/stickers9/`, the briefs and the checkers' reports in `source/briefs/`.
