# A price screen, for you to consider (26 December)

This is a proposal. Nothing here is decided. Scripts: `/home/user/v2/screens9/q_price_*.py`. Board: `00-price-board.png`. All names, dates and photos are sample data.

## Placeholders, not decisions
- **The price:** $9.99, paid once.
- **What is extra:** widgets, one-year pictures, a photo behind each sticker, and two more passport cover colors (wine, forest).
- **The name of the purchase:** "The full passport". The app itself has no name yet.
- **The tram photo** is a stand-in picture, not a real photograph.

## The rule behind it
- Free for good: countries, states, regions, cities, the passport and every sticker, iCloud sync, and "Save a copy".
- Anything paid is paid once. No subscription, trial, countdown or crossed-out price.
- The price never shows in first launch. It shows only when someone taps an extra, or opens the row in Settings.

## The screens
1. **Reaching for an extra.** The share sheet from `share/01`. "All time" stays free. "2026" carries the small word "Extra". It is shown pressed, the moment before the price page opens.
2. **The price page.** What is free comes first and largest, on the passport's own paper. Then the four extras, each shown with a picture from our own screens. One white button, "Not now" beside it, "Restore purchase" under it.
3. **Unlocked.** The share sheet opens on 2026, the thing they reached for. "Thank you" shows this once; then the picture grows back to its usual size (`share/02`).
4. **In Settings.** Drawn by the Settings page's own code, so it follows every change there. One added row: "The full passport · Unlocked". It opens the same list of four, without a price.
   **4b.** The same row before buying: "See extras".

## What I decided
- "Extra" is a plain word, not a lock, because nothing is broken or withheld.
- "Not now" is as easy to reach as the price. There is no second x.
- The page is navy, like the Passport tab (v9; it was violet while the Passport was).
- "Four extras, one payment" stands on the page before the button, so the price never needs small print.
- Cobalt, the cover everyone has, stands in the middle of the cover picture. Only the other two are extra.

## Decisions for you
1. Is anything paid at all? Without a price, screens 1 to 4 and the "Extra" tags simply go away.
2. Which extras? The photo behind each sticker is the one you said you love. It may be worth giving free, or giving the first one free.
3. The price.
4. The name of the purchase.
5. Family Sharing: if you want it, the page should say so.

## Still weak
- `share/02`, `year-wheel/04`, `year-wheel/07`, `map-tab/08` and the widgets are drawn as if everything were open. If year pictures become extra, "Share 2026" on the wheel needs the same small tag.
- The small widgets in the first tile are a picture; their lettering is not meant to be read there.
- "Home · Lock Screen" is a squeeze; "Home and Lock Screen" does not fit the tile.
- The cover colors exist only as these small drawings.
- The sticker with a photo is drawn by `sticker-photo`'s own code and kept as a picture (`out/v9/price/back_portugal_v9.png`). If that screen changes, give `BACK` in `q_price_common.py` a new file name and run `q_price_2.py`.
- Not drawn: Apple's own payment sheet, a purchase that fails or waits for a parent, "Nothing to restore", and large text (the page would then scroll).

## v9 (polish round)
- **The price page followed the Passport to navy**: the same ground with the same glow, a little darker so that the cream card and the four pictures lead. Beside `passport/02` a violet page no longer looked like the Passport's page. The four tiles are a lighter navy.
- Price, extras, name and every word are unchanged. They are still placeholders for you to set.
- The small pictures are new: the widget with the one continent bar, the share pictures without the strip and with 2025 in coral, and the covers with cloth grain and gold lit from one side.
- 01 and 03 stand on the new share sheet, which is navy over the Passport. 04 and 04b follow the new Settings page.
- After the outside check: 02 is darker (it was much brighter than the Passport's other sheets), and 04 and 04b stand on Settings' new navy.
- 01, 02 and 03 are made again over the last share sheet (the stickers in the pictures are packed anew, none covers another) and with the navy count widget.
- **Words:** none of the page's own words changed. On 04 and 04b "Text size follows your iPhone" is gone, as in Settings.
