# Year wheel, on the new globe (v9)

Board: `00-year-wheel-board.png`. Scripts: `/home/user/v2/screens9/q_year_wheel_*.py` (`q_year_wheel_common.py` holds the wheel).
Globe pictures are kept in `/home/user/v2/out/v9/year-wheel/`. All names, dates and numbers are sample data.

## The idea: one instrument
- **The ball stands on the wheel.** It is the home screen's own ball, same size, north up. It only rises 72 points and the wheel comes up under it.
- **One white foot joins them.** It cradles the ball and its point marks the chosen year, so the old floating arrow is gone.
- **Turning the wheel turns the planet** to that year's new places. The whole ball always shows.
- **One lamp lights both.** The wheel is the ball's deep blue with the same bright edge at the upper left. The chosen year throws a thin crescent of its colour on the underside of the ball.
- The words moved up under the counts, so nothing stands between ball and wheel. Every screen has the same two lines there: a quiet one, and a bold one under it on one fixed baseline (173).
- **A wedge wears the colours of the countries that were new that year.** A year with no new country (2026) is not empty: it wears the colour of its share picture, by the share picture's own rule. So 2026 is green.

## The screens
1. **Opening.** On today. "Your years", and under it "Turn the wheel, or press play".
2. **2014.** The ball has spun to North America and nearly emptied: 2, 6, 12.
3. **2022 filling in.** Brazil fills from Rio while its wedge fills. It is the one lit wave of `pull-a-pin/03`, in green: the ring runs out over sea and land, the colour arrives behind it.
4. **Today.** "In 2026: 6 countries · 23 cities", the same words as `map-tab/08` and the share picture. Play is the white key, as on 1; "Share 2026" is dark glass under it (v9).
5. **The first week.** Three dated years, and one soft wedge for the 16 without a year.
5b. **No years at all.** The ball is full, and the wedge holds 19 beads in continent colours. "Add a year to see it here." Two buttons, 8 apart: "Add years", white, and "Look in my photos", quiet.
6. **Closed.** A byte-identical copy of `v9/map-tab/01-home.png`. Run `q_year_wheel_6.py` again if home changes.
7. **Share 2026.** The share flow's own screen (its function is called, not copied) over the finished picture 04, dimmed. The sheet stops 69 points lower than from the passport, so the counts, the year's line and the top of the ball stay in sight; the picture on it is a little smaller for that. Run `q_year_wheel_4.py` before `q_year_wheel_7.py`.
7b. **The same for someone with only three countries.** The file is called "first week", but the first-week person on screen 5 already has 19 countries; this is somebody else. All three counts show, "0 states" too.
8. **Add years.** The date sheet comes straight up for the first country, and the ball shows which one is meant.
9. **LATER, not for the first version.** The wheel as a short silent clip: the ground takes each year's colour, and it ends on the big number.

## What changed from v7
- New lit globe, numbered markers per year, home's exact ball. A number never hangs over the ball's edge.
- Screen 3 is Brazil in 2022, not Germany in 2023. With the whole ball in view Germany is only a thumbnail; Brazil is large, and it matches the store picture. The numbers are therefore 13, 23, 116.
- The table-of-years poster is gone; the share picture replaces it. "Share your years" is now "Share" and the year.
- Any year can be shared once the wheel rests on it. While it plays there is only pause.
- The replay arrow on Today is gone: play does the same.
- "16 countries have no year yet" at the foot is gone: the soft wedge says it.
- "Add years" no longer goes to a list in Places. Save brings the next country; Not now goes back to the wheel. The list in Places still has its "No date yet" group.
- Places on the wheel without a year are drawn very faintly, so the dial never looks half missing.
- The wedges' corners are now even; the old drawing was slightly lopsided.

## Still weak
- The order of the questions (nearest to home first, so Canada) is only a proposal.
- On 5 the words on the soft wedge run at a slant.
- On 3 Europe's numbers are left off because the countries lie too near the edge of the ball; they come back as it turns.
- Japan is round the back on every still.
- A year other than 2025 or 2026 has no share picture drawn yet, though the button is there.
- Not drawn: more than about 13 years, a whole ball with Oceania in front, and the wheel at large text sizes.

## Motion, in words
Opening takes about half a second. The wheel clicks softly at each year (haptic). Play takes about 7 seconds for 13 years. With Reduce Motion the ball does not spin: it changes from one year to the next with a short fade.

The board is made by `q_year_wheel_boardb.py`.

## Added 26 December: skipping a country
- **8b. Add years, with Skip** (`08b-skip.png`, script `q_year_wheel_8b.py`). It replaces 8 whenever the app asks about one country after another. It is the way to say "I don't remember".
- **"Skip"** stands where "Not now" was. It leaves this country without a year and brings the next: "2 of 16". The country stays in the soft wedge, so it can be asked about again later.
- **"Not now" becomes "Stop"** and moves to the sheet's top right corner, where things are closed. It ends the run and goes back to the wheel. Years already saved stay.
- "Save" saves this year and brings the next country, as before. On the last country, Skip and Save both go back to the wheel.
- When the sheet is opened for a single place, it keeps "Not now" and has no "Stop".
- The shared sheet's file was not changed. To build this for real, `date_sheet` should get this as an option.

## Strict-audit round, 26 December
- **Play and pause are one place and one size** (62, centre y 751), white or glass, so the finger that pressed play can press pause.
- **The x stands at the top right** (364, 152), exactly where the button was that opened the wheel, and in the same column as the share sheet's x.
- 5 and 5b: one wording for the soft wedge, the number large and "no year yet" under it. 5b says it once: "No years yet" is gone.
- 8 and 8b: Canada's edge is fine, so the Arctic islands stay coral; it has the three soft shadows of map-tab/02; its lakes are as dim as the water around them.
- 9: every year in the clip has one size and one baseline, so nothing under it jumps.
- 7 and 7b: "Save image" and "Share" are 8 apart, as in the share flow. The small words inside the picture on the sheet are below 11 because it is a picture shown at 0.69 of its size; the saved picture is full size.

## Last fixes, 26 December
- **7 and 7b:** the two buttons stand at 797 to 847, like every other bottom row.
- **8b:** "Stop" is set in 17, like "Skip" and "Done".

## v9, 26 December: the ten polish changes
Scripts are now in `/home/user/v2/screens9/`. Every picture was made again on the new globe.
- **The lamp lights the foot too.** It is clean white, a breath cooler toward its far end and its tip. It takes no tint from the year and has no patch of shade.
- **1 and 4 are one wheel.** Play is the white key on both, because turning the wheel is what one does here; "Share 2026" is dark glass on both. Only the two lines above the ball differ. White moves to "Add years" on 5 and 5b, where years are missing.
- **8, 8b:** behind the lifted country the ball steps back exactly as on `map-tab/04`: every continent in its own colour, only quieter (`QG.step_back`).
- **2025 is coral** wherever it is named, by the wheel's rule: a year wears the colour of the countries that were new that year. Its share picture now follows the same rule.
- **7, 7b:** the share pictures have no continent strip. The sheet and the shade behind it are navy, like the air the wheel stands in. Run `q_year_wheel_7.py` again if the pictures in `share` change.
- **9:** no continent strip in the clip either; the ball is as wide as the text above it.
- **6** is the new home, with the wheel's own small coloured icon on its button.
- **3:** Morocco's marker stands clear of Spain, by the same rule as on home (`q_globe._aside`).
- **Still weak:** on 8 and 8b the shadows of the lifted Canada add up inside Hudson Bay, so the bay reads almost black.
