# One photo behind each sticker

## v9 (26 December): the polish changes
- **The page behind a turned sticker (01, 02, 04, 04b, 05) is out of focus and dark navy**, so the sticker and its photo are the only sharp things. No violet veil any more. A held sticker (06, as in `share/03`) keeps the page sharp under a plain veil, because its place on the page still matters there.
- **"Tap to turn back" stands under the book**, on the line where the Passport's other hints stand; the page links step away while a sticker is up. "Open in Places" stays close under the sticker.
- **03** stands on the navy ground; the part of the photo that will be cut away fades into it.
- **06** uses the app's one menu: icon at the left, medium words. Portugal's own place on the page is empty while it is up.
- **The page behind** is the new one: title and count on one line, no sticker on another. The backing paper has the same cream as the waiting strip.
- **The tram "photo" is lit again.** It is the same stand-in street, drawn by the same code: softer sun with no hard shadow across the tram, a lamp with glass in place of a white disc, a route board (28E), a duller yellow, less grain, the houses slightly out of focus. It is still computer-made, and not a real photo. The old one is untouched in `assets/photos2`; the new one is `/home/user/v2/out/v9/sticker-photo/lisbon-tram.png`, its code beside it in `tram_src/`.
- **07** is the only picture with five folds; it looks ahead. Everywhere else only Portugal has one.
- 01's line "Stays on your phone and in iCloud" is unchanged.
- **Japan (04b) has a new stand-in photo:** a path under a row of red shrine gates, as in the hills of Kyoto, drawn by the same code as the tram street (`/home/user/v2/out/v9/sticker-photo/japan-gates.png`, source in `torii_src/`). It is computer-made too.
- Where the sections below speak of a hint directly under the sticker, this section is the newer word.

Turn a sticker over and find your one photo from that country, cut to the sticker's own outline.
Scripts: `/home/user/v2/screens9/q_sticker_photo_*.py` (shared drawing in `q_sticker_photo_common.py`, board in `q_sticker_photo_board.py`). Everything is sample data.
The photos are computer-made stand-ins from `assets/photos2`. None is a real photo.

## The screens
- **01 No photo yet.** The back is backing paper. A dashed line shows where the photo will go. One button, "Add your photo", and one line: "Stays on your phone and in iCloud". That line shows only until the first photo is added anywhere.
- **02 Pick.** The phone's own picker, drawn as a plain sheet. One tap picks. The app never sees the rest of the library.
- **03 Place it.** What is dimmed gets cut away. The strip is see-through, so you know what it will cover. The photo melts into the ground at its top and foot. The sticker hangs in exactly the same place as on 01 and 04.
- **04 With your photo. The hero.** White vinyl rim, two streaks of gloss like the fronts have, and a torn strip of backing paper with the country, the first year and the cities, as much paper above the words as under them. One corner curls over and shows the front.
- **04b The same for Japan.** Red shrine gates behind it. See "Portugal first" below.
- **05 The turn.** It comes over like a page: front on the left, photo on the part that has come over.
- **06 Hold a sticker.** Same size, light and gap to the menu as `share/03`; the sticker rises straight up from its own place. "Remove photo" is red, last and apart. A sticker without a photo shows "Add photo" there and no Remove (`share/03`).
- **07 The wall, later on.** Portugal, Peru, France, Greece and Germany hold a photo: their lower right corner is folded over, with a sliver of the photo on it, taken from a strongly coloured part so that it does not read as plain white vinyl. No letter of a name is hidden.
- **08b.** The same for a story app: nothing to read under its controls. The strip says only "Portugal · 2019" there, because the cities would be under 11 pt.
- **08 Share both sides.** 1080 x 1920, in the style of the year pictures. "Share sticker" would offer it as a second choice once there is a photo.

`passport/04-turned-over.png` is byte for byte the same file as **04-with-photo.png**. `q_passport_4.py` makes both (then copy 04 once more, see passport/notes.md); the old all-paper back is in `q_passport_4.py.bak-round3`.

## Decided
- **Portugal first, Japan beside it.** Portugal has a drawn yellow tram on the front and a "photo" of a yellow tram behind it, which is the whole idea in one look. Japan (04b) shows that it works with another outline and another scene.
- **The page behind goes out of focus.** Before, half-covered country names stood around the turned sticker.
- **"Tap to turn back" stands under the sticker**, so the strip stays quiet and the photo gets the room.
- **Cities that do not fit** on one line become "and 3 more".
- **On the wall, a fold means a photo.** The plain white folds that Japan and USA had as decoration are gone from the whole app. Everywhere else the sample data has one photo, Portugal's; 07 looks ahead to five.
- One photo per country. Never on the globe, never in Places.

## Still weak
- The sliver on the folded corner is a sign, not strict geometry: on the real back that corner is the paper strip.
- On the wall the fold is small and easy to miss. That was the wish (the wall stays clean), but nobody has tested whether people notice it.
- `share/03` dims the page without blurring it, 01 and 04 blur it. 06 follows `share/03`.
- "Change photo" is only in the hold menu. Someone looking at the photo may not think of holding it.
- 02 repeats a few scenes in different crops.
- "Portugal · 2019" is the first year; some of the cities came later.
- The narrow outlines (France, Italy, Netherlands) cut a photo hard at the top. Only Portugal and Japan have been drawn large.
- The feature has no words for screen readers yet: "Your photo from Portugal. Double tap to turn back."

## What building it needs
- One outline mask for each sticker, mirrored for the back, plus a second one a little smaller for the photo. Both can be made from the sticker pictures by the same small program.
- The system photo picker, which needs no permission.
- One stored picture per country (about 1400 pixels wide is enough), with its position and zoom, kept on the phone and in the person's own iCloud. Removing a photo removes that copy, never the original.
- A page-curl effect for the turn, about half a second. With Reduce Motion: a simple cross-fade.
- The fold on the wall drawn once when a photo is added, then kept as a picture, so that the wall scrolls smoothly.
