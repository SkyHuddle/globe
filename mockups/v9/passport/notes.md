# The passport

## v9 (26 December): the polish changes
- **Ground: navy with a soft glow** behind the book, in place of violet, on every screen. The tab bar, the plus and the buttons take the page's colour. `ground-test.png` is made again: near-black, the old violet, the navy you chose.
- **01:** gold lit from one side, fine cloth on the cobalt (`cover()` in `q_kit_cover.py`).
- **02, 07:** the open book is a book (fold, page edges, a lifted corner). The world map is vinyl: every visited country is a small cut piece in its continent's colour. All 19 are there; Belgium, Switzerland and Austria show as not visited. The continents are the app's one white-rimmed bar. On 07 Australia is dashed on the map, in the bar and in the key.
- **03, 06:** title and count on one line, calmer rows, no sticker on another. Japan, Greece, United Kingdom and Costa Rica (a tree frog) are the new drawings. The page corner lies flat here, because a sticker may lie on it.
- **05** keeps its large "23 of 50 states"; only ground and book changed.
- **No country is lost under a rim.** The white is cut back wherever it would hide much of a small neighbour, and the narrowest ones (Ireland, Denmark, Panama, Cuba and others) are drawn a hair fuller and lie over the pieces' shadows. Northern Ireland is a small yellow piece of the United Kingdom beside tan Ireland. What still lies under white: about a third of Slovenia, a fifth of Czechia and Albania, a sixth of North Macedonia. No colour lies on a neighbour's land. Only the tiniest places (Andorra, San Marino, Malta) are too small to see. Unvisited land is a little darker than before.
- On 06 and 07 the waiting strip's globes stand only under the sticker.
- Where the sections below speak of violet, of a band from edge to edge or of the flat map, this section is the newer word.

Scripts: `/home/user/v2/screens9/q_passport_*.py`. Sample data throughout.

## What changed since v7
- **02 Overview, redrawn.** "19" stands at more than twice the size of any other number. Under it a flat world in the continent colours; land not visited yet is one quiet paper tone. The continents band runs from edge to edge of the page with its key. "164 cities" and "23 of 50 states" are two calm lines. The US map is gone from here; page three is that map.
- **04 Turned over: your one photo.** The back of the Portugal sticker holds one photo from Portugal, cut to the sticker's own outline, with a strip of backing paper: "Portugal · 2019" and its cities. It is the same picture as `sticker-photo/04-with-photo.png`; the whole feature is in the `sticker-photo` folder.
- **A folded corner means "this one has a photo", and nothing else.** Japan and USA had a white fold as decoration; it is gone everywhere. In the sample data only Portugal has a photo, so only Portugal has the fold, on every picture of the wall in the app (not on day one, `stick-it-in/05a`, when no photo exists yet).
- **Share button**, top right on every open page, level with "Cover". It opens the share screen (see the share folder). The cover has none: that spot is the person button's.
- **New ground**, on all seven screens. 01, 03 and 05 are otherwise v7's. The cover has no stickers.

- **06 A country is waiting, 07 Overview while it waits:** on the new ground, 07 with the new Overview. Australia is dashed on the map, in the band and in the key (`q_passport_6.py`, `q_passport_7.py`).

## The ground
Navy with a soft glow (`GROUND8` and the ground in `q_kit_book.py`). `ground-test.png` shows near-black, the violet of v8 (#1B1444) and the navy, which the owner chose. Settings, the share sheet and the price page stand on it too.

## After the strict audit (26 December)
- The world map stands in the middle of the text column (52 to 353); unvisited land is a little darker; the big number starts exactly on the margin.
- The book is 10 from both edges of the screen; the header has 10 above and 10 below.
- Under the book there is one line of text at one height on every screen. "2 of 3" is gone: the dots and the page names say it (VoiceOver still reads the number).
- 05: state codes are 14 where they fit and 12 elsewhere. NY and ME stand in the water beside their states, as LA and FL do, and MS below the coast on a short line, because no room inside kept them 2 clear of a border; darker leader lines; the space under the last row matches the Overview.
- The stickers come from `q_stickers_cache.py`. `passport/04` and `06` are copies of `sticker-photo/04` and `stick-it-in/01`: the project folder gives every newly written picture its own hidden origin mark, so copy them again (plain `cp`, a few seconds later) after making the originals anew.

## Decided
- **Map shape: Robinson.** Equal Earth was tried first; at this size it pressed Iceland and Greenland flat.
- **Antarctica is left off the map** so the rest is larger; it stays in the key.
- The Bahamas is a dot with a ring, because its real size would be invisible.
- The world map counts countries, so the United States is one coral shape although the globe on the Map tab colours single states. Alaska and Hawaii are left unlit, because neither is among the 23 states.
- French Guiana and the Dutch Caribbean are not coloured by a visit to France or the Netherlands.

## Still weak
- Western Europe is small on the world map: nine countries share a thumbnail. The key carries the number.
- The key's last row has an empty right half.
- The fold on Portugal is small at this size. That keeps the wall calm, but nobody has tested whether people notice it.

The board is made by `q_passport_board2.py`.
