# First launch, v9: on the new globe and the new tiles

Order on the board: 01, 02, 03, 03b, 07, 04, 04b, 05, 05a, 05b, 06, 09, 08.
Scripts: `/home/user/v2/screens9/q_first_launch_*.py`. The two Add a place screens are in `map-tab/03` and `03b` (`q_map_tab_3.py`).
Numbers and words are v7's unless listed here.

## What changed from v7
- **All globes** are the new lit one, north up, whole on 01, 03, 03b and 05 to 05b. On 02, 04 and 07 it is closer, because one state or one small country is the news.
- **A tick, on 03, 03b and 07:** the globe turns to the country, its colour lands with a short glow, and the number at the top takes that colour. A big country is shown on the whole globe. For a small one the globe comes closer (07, Portugal). On 04 the number of states works the same way.
- **03: the sticker.** Brazil has just been ticked. Its sticker jumps out of the tile, tilted 8 degrees, with a soft shadow. Suggested: up in 0.25 s, held for half a second, then it drops back in. One at a time; a second tick replaces the first. With Reduce Motion on, only the colour changes.
- **05: the end.** Only the globe, the numbers and "Look where you've been", the answer to the question asked at the start. No bar, card or button. Brazil still glows and the light round the globe is a little stronger. The globe stands exactly where the Map keeps it, so nothing jumps.
- **05a, new.** About two seconds later, or on a tap, the bar and plus rise with the message "Your passport is ready". It was moved here so that 05 could stay empty.
- **05b** Same message as before. The word Chicago is gone, as on the Map's home.
- **04, 04b** Every country ticked on the wall keeps its colour here. Canada and Mexico step back, so that the states lead (v9: a muted coral, see below).
- **The Passport dot** is on from the moment a sticker waits until it is stuck in: 05a, 05b, 06 and 09. By 08, some days later, it is stuck in and the dot is gone.
- **06, 08, 09** New tiles: 88 high, 8 apart, no arrow. 09's card is 376 high, so the tiles below it move by exactly three tiles.
- **08** A copy, byte for byte, of `photos/01-offer.png`. Copy it again whenever that picture changes.
- **map-tab/03 and 03b** New globe behind the sheet. "Find places in my photos" is on 03b, right under the field, drawn by the photo agent's own function.

## Decisions
- The photo row is not on 03, where "Lis" is typed. The photo screens' own rule says it is there while the field is empty and makes room when you type. There is also no space for it under the four rows.
- On 03b the photo row took the place of the second suggestion, Joliet.
- On 09 the second way out is "Add date", the same words as everywhere else.
- Territories are not countries here. Aruba is off the wall and Croatia has its place; territories have their own line in Settings (`settings/02-what-counts.png`).
- 03b and 07 show no sticker: 03b's Algeria has no drawn sticker, and on 07 it would cover the search field.

## Still weak
- For its half second the sticker covers Jamaica and part of Japan. A quick ticker must be able to tap through it.
- Only 20 countries have a drawn sticker. Every country on the wall needs one, or the plain round one, or some ticks will pop and others will not.
- Turning the globe at every tick may be too much for someone ticking fast. It should wait for a short pause. Test on a phone.
- 05 shows nothing to press, on purpose. It moves on by itself after about two seconds, and the whole screen is one button, named "Continue" for screen readers: a tap anywhere goes on.
- Until 04, the United States is grey with one coral state, beside a solid Canada.
- On 05, Japan is round the back, so 18 of the 19 countries can be seen.
- On 09, "No cities yet" is still said twice.

## Question for the owner (still open from v7)
After a home outside the US, should the states step appear at all?

## Strict-audit round, 26 December
- **The place just ticked is always the brightest one:** Illinois on 02 and Colorado on 04 and 04b now have full colour plus a little light, like Portugal on 07. Colorado's soft shade falls outside its border only.
- **One gap, 8,** between names across and down (03, 03b, 07), between states (04), between lines (04b), and between two buttons. State tiles are 39 1/3 square with a step of 47 1/3. Their codes stand in the middle.
- **No white outline round the United States** while you pick, because the Map does not draw it either.
- 01: "Skip" has the size of every other word button; the quiet line has no full stops.
- 03: the sticker stands 5 higher, clear of the word Brazil. 04b: no strip of the next name above the buttons.
- 09: the card has its fine outline all round; "Add date" is a real button now, 8 under the white one; the round buttons are 36 across and 46 apart.
- The audit asked for gaps of 6 here and of 8 on the Places tiles. 8 was chosen for both.

## Last fixes, 26 December
- **05:** Brazil is the brightest thing on the globe, with its hills, like Brazil on 03. A slip in the shared drawing had turned part of it into flat, darker patches.
- **06 and 09:** the first tile stands 8 under the search field, as on 08. Everything below it moved up by 4.
- **06, 08, 09:** the USA sticker lies flat. A folded corner only ever means "this sticker has a photo", and nobody has added one yet.

## v9, 26 December: the ten polish changes
Scripts are now in `/home/user/v2/screens9/`. Every picture was made again.
- **All globes** have the new light: brighter sea, a navy glow behind the ball, coral that never goes brick. On 01 the ball is small, so its hills are calmer than on the Map's empty globe.
- **04, 04b:** Canada and Mexico step back to a muted coral, not plum and not brick, and their small islands go with them. No name lies on the map any more: the state just ticked is bright, has a thick white edge, and is named in the line under the question ("Colorado added"). Its number and its name share one colour.
- **04:** no ticks on the small tiles. The fill says it. Only home keeps its little house. (04b keeps the ticks: a wide row has room.)
- **04b:** the state just ticked is Utah, because its row is on the screen; Colorado's was not.
- **03b:** the list now melts into the navy glow; no dark band behind the question.
- **05:** the light round the ball is stronger for this one moment, with values made for the new globe.
- **05a:** the message is the new sticker message: home's own sticker on its cream backing paper, pointing at the Passport.
- **06, 09:** the new tiles: one brighter sea, slate for land not visited. On 09 the foot of the card is the same sea, not the old dark navy.
- **02:** no border line runs behind the word "Chicago". **03:** Brazil's sticker is a little smaller and flies over one row only, so "Japan" stays whole.
- **After the outside check:** 06, 08 and 09 stand on the Places ground with its quiet navy light at the top. The room after a "1" is smaller (.04 of the type size, it was .10), seen on 02, 03, 03b, 06, 08 and 09.
- **Words changed from v8:** 04 "Tap any you’ve been to, or finish" is now "Colorado added · Tap any others, or finish"; 04b the same with "Utah added". The name "Colorado" on the map is gone.
