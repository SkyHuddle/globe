# Map tab, the new globe (v9)

Board: `00-map-tab-board.png` (v7's home beside the new one, then the rest, 1c included).
Scripts: `/home/user/v2/screens9/q_globe.py` (the globe; how to call it is at the top), `q_map_tab_1.py` to `_8.py`, `q_map_tab_board.py`.
Screens 03 and 03b (Add a place) are on the new globe too, made by `q_map_tab_3.py`.

## The look
- **Whole ball, north up.** 380 pt across, centred at latitude 35 N, longitude 51 W: both Americas, upright Europe and Morocco in one view.
- **One lamp, upper left.** Soft highlight there, a bright thin edge on that side only, a faint blue halo, the lower right falls into dark navy.
- **Water and land come from the map tiles.** Deep blue water, paler only near the shore. Unvisited land is one cool slate with soft hills. Three slates were tried; the middle one keeps the continents readable without competing.
- **Visited places** are exactly their continent's colour with white borders, shaded by the same lamp. A small shade under them lifts them off the slate.
- **Tiny countries** (here the Bahamas) are a coloured dot with a white ring until you are close enough to see their shape.
- **Markers.** Far out, places on one continent merge into numbered teardrops: seven on home (v9). Each tip stands on a real visited city, chosen so that the head hides as little of a small country as possible. Each has a soft shadow where it touches the ground. The number is caption size, 15.

## The screens
1. **Home.** At rest.
   **1b. Pinched in.** The ball grows past the edges and the numbers split into single places. Every filled state and province that has cities now gets a marker, so the west coast, British Columbia and Alberta are no longer empty. Only New Jersey is too small for one here.
2. **Mexico tapped.** The neighbours are only a tenth darker. A larger lift, three soft shadows and a lit upper edge do the work. Markers follow the same rule as on 1b. All ten Mexican cities have one, as large as the neighbours' markers; seven step aside by up to 4 points so that no two heads touch. The card has the very head of the opened country in Places; the quiet button is on the left, the white one on the right.
3. **Add a place.** "Lis" typed. **3b.** Lisle is in, and the field is ready for the next one.
4. **"23 states" tapped.** The other two counts step back, and only the 23 states stay lit on the ball. The markers fade for this moment. Then the passport's states page opens.
5. **A sticker waits.** Australia fills in pink. This is the same moment as `pull-a-pin/04`, which is a copy of this picture.
6. **Nothing yet.** The land is paler here than on home, so the empty ball still glows. The ball sits 30 pt higher to clear the button.
7. **Portugal.** Solid sunflower, as at every other distance (v9, see below). Portugal lies on top, lifted like Mexico on 2.
8. **December.** The kit's ordinary message. It says "6 countries · 23 cities", not "2 new states": the sample traveller has no new state in 2026.

## Still weak
- On 1b the markers of Vancouver and Seattle stand up to 6 points from their true places, each on its own side of the border: the cities are closer together than a marker is high.
- On 1b the Midwest is close to full. More markers there would touch.
- On 2 a corner of New York state shows at the right edge with no marker.
- The numbers count cities, and nothing on the screen says so. Tapping one zooms in and splits it.
- On 5, Japan is the only other colour in view.
- Japan is round the back at rest, so the numbers on home add up to fewer than 164.
- The hills and valleys of Portugal and Spain are traced by hand, only roughly right: the globe's height map is too coarse here.

## Added 26 December: what the numbers count
- **1c. A number tapped** (`01c-tap-a-number.png`, script `q_map_tab_1c.py`). A small label points at the marker: "26 cities · Tap to zoom in". "164 cities" lights at the top in the same capsule as on 04, so the two are seen to belong together. The resting home picture does not change, and outside the label and the capsule every pixel is home's own.
- A tap on the label, or a second tap on the marker, zooms in (1b). A tap anywhere else puts it away. Pinching works as before and skips the label.
- **Rejected:** the word "cities" under the numbers on the resting globe, or a tiny building in each teardrop. Eight markers would say the same thing all the time, at a size too small to read, and the busiest screen would get busier.
- Still weak: the label costs one extra tap before zooming. Showing it only the first few times would fix that. It also covers part of northern Canada while it is up.

## Strict-audit round, 26 December
- **Home changed, twice, both small:** the numbers in the markers are 15 instead of 14, and the blue halo now fades out before the left edge of the screen instead of being cut by it. Everything built on home was made again.
- **6 and first-launch/05b:** the message's tail leans and points exactly at the middle of the plus. The arrow in the message is gone: it said "tap me". Title and quiet line stand at the kit's heights, 97 and 120.
- **1b:** the Bahamas keep their ringed dot at this distance and the marker stands on it.
- **3 and 3b:** names, the lines under them and the rules start on one edge; the arrows stand in the column of the round plus buttons; the letters of the keyboard are centred; the caret stands right behind the last letter.
- **1c and 4:** the pressed shape has the same air above and below. **7:** city plates are 32 high; Portugal sits 6 points further right so that Sintra's plate keeps the margin; Sintra's marker stands 3.5 points west of its true place, along the coast, so that it clears Lisbon's.

## Last fixes, 26 December
- **3 and 3b:** the USA sticker lies flat. A folded corner now means one thing in the whole app: this sticker has a photo behind it. In the sample data that is Portugal alone, so its corner is folded on 3, as in the Passport.
- **1c:** "Tap" has a capital after the middle dot. Home itself did not change.

## v9: the ten polish changes, 26 December
Scripts now in `/home/user/v2/screens9/`. Every picture here was made again on the lit globe, with the navy glow, the glass in the colour of its page and the year wheel's own icon.
- **Home (1, 1b, 1c, 8).** Seven markers, Europe is one. Morocco's marker no longer touches Spain: where no visited city keeps a number off another continent, its tip moves along its own coloured land, here about 20 points down the coast. All seven are clear of each other, of the counts and of the wheel button. 1c: the tapped marker stays white under the label.
- **2 Mexico.** The neighbours take one breath of evening (a third of a full step back) instead of being darkened. The card is the sea of a Places tile; the close button is round glass, 44.
- **3 Add a place.** "New country" stands in the colour that country will light up in (Ireland: Europe's yellow).
- **4 States.** Everything but the 23 states steps back in its own colour, only quieter: Canada and Mexico a muted coral, Europe a muted warm yellow, Morocco a muted orange, South America a muted green. A continent is still known by its colour. No brick, brown, lilac or rose.
- **5 A sticker waits.** The message is the Passport's cream backing paper with the real Australia sticker on it, one corner lifting (`q_sticker_toast.py`). Same box, x 16 to 386, foot at 779, 100 high. For a new country only; a new city in a country you have keeps the dark message. The small globes on the paper fade out behind the words.
- **7 Portugal.** Portugal and Spain in solid sunflower with hills and white borders. Portugal is 1.05 times larger, 4 points up, on Mexico's three shadows. White name plates, 24 high, medium weight; pin and plate together are still a 44 point target. The sea is the Places tiles' sea (#0F3C78). At the top stands the ball's lit edge, as on 2: the land ends there instead of fading, so no brown, grey or olive band lies behind the buttons.
- Close up (1b, 2, 7) all glass is one navy, also over green Brazil and yellow Spain.
- Still weak: on 7 Lisbon's plate covers most of the estuary. On 1 the tip of Morocco's marker stands south of its six cities.
- **After the outside check:** 2: open water at the head of the Gulf of California (a brown speck stood there). 5: Tokyo's marker has the same fine edge as every other marker.
- **Words:** nothing changed from v8. "New country" on 3 only has a colour now. The message on 5 breaks "Australia sticker is waiting" over two lines.
