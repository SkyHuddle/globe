# Share: the sticker sheet

Scripts: `/home/user/v2/screens9/q_share_*.py`. Everything here is sample data; the photo is a stand-in.

## The pictures (1080 x 1920, no buttons, no card, no frame)
- **picture-all-time**: 19, all 19 stickers, "23 states · 164 cities", the name.
- **picture-2026**: the six countries visited in 2026. All six had been visited before, so nobody wears a "New" tag.
- **picture-2025** (extra): four countries, two of them first-timers. This is the one that shows the "New" tag.
- **picture-first-week** (the file's name is misleading): the picture for someone with only three countries, no name set. It is not our first-week person, who already has 19 countries, ticked at first launch. The stickers grow until the picture is full.
- **picture-years**: the second design. The title stands on the first year's colour and the totals on the last one's, so there is nothing but years. A year with more countries is taller and its figures grow with it.
- **picture-one-sticker**: "Share sticker" gives one sticker with a clear background. Here it lies on a photo.

## For a story
**story-all-time, story-2026, story-2025, story-first-week, story-years**: the same five pictures for a story app, which lays its own controls over the top 250 px and the bottom 340 px. The number starts at 260 px and the last line stands on 1566 px. "Share" hands these to a story app; "Save image" keeps the fuller picture.

## Measured (26 December)
Every line starts at 72 px and ends at 1008. All years stand at one height; only the space between their figures changes. Every sticker is at least 12 px inside the picture. The "New" tags lie half on their own sticker's white rim, half beside it, and cover no part of a drawing. No sticker's drawing lies under another, not by one pixel: at most two white rims touch. Japan and USA have lost their white folds.

## The ground
`00-ground-tests.png` has near-black, passport cream and sunflower. **Sunflower wins.** Near-black gives the strongest white rims but looks like every other app's dark card. Cream is gentle, but white rims sink into it and it has no edge in a white feed. Sunflower is seen first at any size, and black type reads strongly on it.

**One rule picks the colour:** the ground is the colour of the continent with the most countries in the picture; if two tie, the one visited last. That gives sunflower for all time (9 in Europe), green for 2026 (two and two, Peru last) and coral for three countries. **A year with new countries wears their colour**, as on the year wheel: 2025 is coral, for Costa Rica and the Bahamas. So friends' pictures differ, and each colour means something. If you would rather own one colour, it should always be sunflower.

## Decided
- The sentence sits beside the number: "Still packs the night before." (all time), "The plants survived." (2026), "Sand in every pocket." (2025), "It starts with one suitcase." (three countries). It would come from a short list; tap it on the share screen to get another, or none. Never a claim about where someone ranks.
- Stickers may touch at their white rims only. No name and no drawing is covered.
- Home country: counted in all time, left out of a single year, as in the sample data.
- The small striped globe at the foot stands where the app's name will go.

## The screens
- **01, 02**: the share button opens a sheet over the passport. The sheet runs off the screen's foot, so its two buttons stand where every full-screen bottom row stands (797 to 847). "All time | 2026" sits above the picture. Close and "Save image" are the app's own dark glass buttons. Swiping sideways on "All time" shows the years design.
- From the year wheel the same sheet stops lower, so the ball stays in sight (`year-wheel/07`, `07b`).
- **03**: hold a sticker on the Countries page: "Share sticker", "Turn over" or "Add photo". Iceland is shown because it has no photo yet; for one that has, see `sticker-photo/06`. The sticker rises straight up from its own place. A plain tap still turns it over.

## In the real app
- The layouts for 19 stickers were found by a small search program and the ones for a year or for three countries by a second one that grows a few stickers as far as they go. The app needs that search to run on the phone, or a set of ready layouts by number of stickers. More than about 40 stickers is not drawn.
- Planned motion: stickers slap down one by one, newest last, under two seconds. With Reduce Motion they are simply there.

## Still weak
- The story versions leave plain colour above and below, where the story app draws its own controls. Not tried in a real story app.
- On the all-time picture the smallest names (Portugal, Greece) are hard to read at phone size; the drawings still carry them.
- Years design: someone with no dates cannot use it, so it should then not be offered.

The board is made by `q_share_boardb.py share`.

## v9 (polish round)
- **No share picture or story carries the continent strip.** Its room is the stickers', which stand right under the number.
- Every arrangement is packed again for the new sticker outlines (`q_share_pack.py`, kept in `out/v9/share/pack_v9_*.json`), so that nothing lies on another sticker's drawing. After the outside check a last pass (`refine()` in `q_share_pack.py`; layouts `pack_v9c_*.json`, regions in `refine_v9c.py`) moved and resized the stickers until this is true at the picture's full size; drawing a picture now stops with an error if one pixel of a drawing is covered.
- Every sticker keeps at least 40 px from the small globe beside the name. That is about 9 points on the phone in `year-wheel/07`.
- On 2025 the "New" tags are clear of the frog, the volcano and the flamingo. In the story, the Bahamas and Portugal have changed places, so that the two tags do not stand on each other.
- 03: the held sticker is 160 wide (was 168), so that it is clear of the header's line; `sticker-photo/06` follows.
- The sheet on 01 and 02 fills the screen's width and runs off its foot, unlike the app's other sheets (8 to 394). It was so before, and it is an exception on purpose: the picture gets the room.
- **2025 is coral** on the picture and the story.
- The sheet over the Passport (01, 02) is navy, like the page it rises over; over the year wheel it is the same navy, like the air the wheel stands in.
- 03 has the app's one menu: icon at the left, medium words.
- `00-ground-tests.png` shows the same three grounds with the new arrangement.
