# Stick it in yourself

## v9 (26 December): the polish changes
- **Ground, book, glass, cover, stickers and page layout** are the Passport's new ones. The waiting strip is the stickers' own cream backing paper with small globes; the empty place on it is warm grey.
- **2 In your hand:** the sticker hangs over the middle of the page, larger; its place at the foot is whole and lit; the stickers already in step back under a thin veil of paper. No touch ring any more, here or in 4.
- **3 Stuck:** no other sticker moves: the page is exactly the page of 1 and 4. Australia's pink outline runs outward under its neighbours' rims. The label reads "First time in Oceania", as in v8, on one line in the app's small size (12), between the title and the 20, because the large number line is gone.
- **The waiting strip:** the small globes are printed only at the left, under the sticker. Words and button stand on clean paper.
- **5a:** "We stuck the other 18 in for you" stands in the free place at the foot of the page, so the rows need not move.
- **5b:** nothing runs over the page's foot; the last row fades out inside the page.
- **6, 7:** scrolled by one row; the first row stands 9 under the header's line, as everywhere. The three waiting stickers lie side by side and whole on the paper, so every name can be read.
- **The plain sticker is new** (`q_stick_it_in_plain.py`): the country itself is the picture, a thick piece of land in its continent's colour with two raised steps, on a pale shelf of sea, with the app's marker on the capital. No globe behind it. It comes from border data alone, so it works for any country. Ireland shows Northern Ireland low and pale, so that the island keeps its shape.
- Let go anywhere on the page and the sticker goes home to its lit place.
- `q_stick_it_in_all.sh` makes these nine pictures only.
- Where the sections below speak of violet, stripes, the hand's ring or "20 countries" as a large line, this section is the newer word.

The same nine pictures and the same story as v7. Nothing was added to the flow. Scripts: `/home/user/v2/screens9/q_stick_it_in_*.py`; `q_stick_it_in_all.sh` makes everything again, including the two passport screens and store pictures 2, 3 and 5. Sample data throughout.

## What changed since v7
- **Ground and pages** are the Passport tab's new ones: navy with a glow (v9), share button top right. While a sticker is in the air, "Cover" and share stay in place at 30 per cent, so nothing jumps when you let go.
- **The sticker really bends.** The lifted corner rolls over, catches light just before it turns, and shows its paper back with the faint printed globe, the same paper as the strip on the back of a sticker (`sticker-photo/04`). The back throws a shadow on the front.
- **1 It arrives:** the waiting sticker is a little larger, stands over the top edge of its paper, and one corner is already up. That is the invitation to pull.
- **2 In your hand:** about 50 per cent larger than its place (v7: 18), with a shadow that falls further away and is softer. **Its place lights up**: fuller colour, a glow, heavier dashes. That means "let go now and it will stick".
- **3 Stuck:** caught at the instant it lands. It is about 6 per cent too large (the top of a small bounce), the page darkens tightly round it (the press), and its own outline runs outward once in pink, and fades out before the page's right edge.
- **4 Move it later:** Peru bends too. Its old place stays calm, not lit, because any spot will do.

- **5a Day one:** "We stuck the other 18 in for you" is one line under the number; the stickers stand a little lower to make room.
- **6 Three waiting:** "3 stickers are waiting", and the button says "Stick them all". On 6 and 7 the page has scrolled: the feet of the first row still show under the count and fade. No scroll mark, because the page is at rest.
- **The paper strip** stands in the middle between book and bar (12 and 12); its folded corner is smaller and clear of the button.
- Portugal's folded corner means it holds a photo. On day one there is no photo yet, so no fold.

## How it should move
- Pull: the corner rolls first, then the rest comes off. The shadow drops and softens as it rises.
- The place lights when the sticker is within about half its own width of it, with one light tap felt in the hand.
- Let go: down in about 0.18 s, 6 per cent too large, back to size in 0.2 s; one firmer tap. The outline runs out over 0.4 s and is gone.
- Reduce Motion: no roll, no bounce, no outline; it fades in where it belongs.
- "Stick it for me" plays the same landing. From the Overview it first turns to the Countries page.

## The passport while it waits (`passport/06`, `07`)
- 06 is picture 1 of this flow, pixel for pixel.
- 07: every count has moved (20 countries, 6 of 7 continents, 165 cities). What is not stuck in yet is dashed in Oceania's pink three times: Australia on the map, its piece of the band, its dot in the key. When the sticker lands, all three fill.
- On the Map tab Australia is solid at once. The dashes belong to the book only, because only the book waits for a sticker.

## Store pictures 2, 3, 5
Same layout and headlines, new passport pages inside the phones. Picture 3 also uses the new bend, so store and app show one peel. The old ones are kept in `/home/user/v2/out/v8/stick-it-in/`.

## Still weak
- In 2 the hand hides the end of "Netherlands", and the place is mostly seen above and right of the sticker. Australia's place is the page's last corner; a country in the middle would show it better.
- The bend was placed by hand for Australia and Peru. Each sticker needs its own corner chosen, so that a face or a name is never folded away.
- On the paper the bend is only about 10 points wide.
- In 6, New Zealand and Ireland are hard to tell behind Australia; the dashed places name them.
- 5b still uses a made-up 32.
- Day one still does not say that any sticker can be lifted later.

## Words changed from v8
- "20 countries" under the heading "Countries" is now only "20", at the right of the heading (the same on `passport/03`, `06` and wherever that page is seen).
- 3: "First time in Oceania" is on one line instead of two; 5a: "We stuck the other 18 in for you" stands in the page's empty last place. Same words.
