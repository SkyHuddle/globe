# Pull a pin, v9: eleven screens on the lit globe

Board: `00-pull-a-pin-board.png`, in story order (the file number is the small tag at the right). Scripts: `/home/user/v2/screens9/q_pull_a_pin_*.py`; globe pictures are kept in `/home/user/v2/out/v8/pull-a-pin/`. Same file names as v7, same words, numbers, message and date sheet.

## The screens
- **01 Lift-off.** `map-tab/01`, with the plus lifted out as a pin.
- **02b On the way.** Now the second beat of the story. The ball has turned west over the Pacific and grown by a third: North America leaves on the right, Japan and Australia come in on the left. Japan has its marker, and North America its numbered one.
- **02 Over the map.** The camera is already the one Sydney lands in. Australia is still slate; only its edge is pink, with a glow (v9). The loupe has the new water. Japan has its marker, as in 03 and 04.
- **03 Let go.** The reward. One wave of light runs out over sea and land and lies on the ball, so it is slightly oval. The pink arrives behind it, brightest at its front, and the shoreline lights up as the wave passes.
- **04 A new country.** A straight copy of `map-tab/05-sticker-waiting.png`, byte for byte. Drawn again from this flow's own parts it comes out the same, pixel for pixel.
- **05 Just one more city.** On the pinched-in map of `map-tab/01b`, because at rest one more city would only change a number. One small ring, coral count.
- **06 Without dragging.** The pin hovers, the globe moves under it. The names of Cairns, Brisbane and Melbourne all stand on the sea, white on deep blue, well above 4.5 to 1.
- **07 and 07b Add date.** The ball steps back and rises, so its top edge and Australia stay in view above the sheet.
- **08 Dropped on the sea.** The ball is back at rest and the pin flies home. **08b**: close to a small island the pin waits and the island is offered.

## What changed from v7
- Every globe is the new one; none of the old pictures is loaded.
- The pin has the exact outline of the map's markers. In your hand it is larger, lit from the upper left like the ball, and floats a little above a shadow that marks where it will land.
- "Monterrey" stands on open water beside its own pin; over Texas it could not be read. Austin, Marfa, the marker in Florida and Bogotá are left out of 05, and Bogotá, Cartagena and San José out of 08b, because the big pin, the name or the message would cover them.
- 07b no longer cuts the ball off at the top.
- No Places tile or passport page appears in this flow, so nothing there had to change.

## Still weak
- 03 is one moment of a movement. Speed, sound and the tap in the hand need a prototype.
- 02b is mostly open ocean. It is the true way there, but the quietest screen.
- 06 (v9): the same close-up as `map-tab/02` and `07`. The ball's lit edge stands under the title, the sea runs to the foot, and Cancel is navy glass; no black bands. This close the hills are soft; the real app needs map tiles.
- 02 shows Antarctica at the foot of the ball; in 03 and 04 the message hides it.
- 07b: Tokyo's marker covers much of Japan.
- 05 and 08b crop the ball, because a single city needs that distance.
- 08 and 08b still treat a miss in two ways. The rule stays: the pin waits only when a place is within a thumb's width.
- The pale circle in 02 and 02b stands for the finger and is not part of the app.

## Strict-audit round, 26 December
- Titles and quiet lines (02, 02b, 06) stand at 97 and 120, the quiet line in caption size, as on every screen.
- 01 and 08: a pin over empty space throws no shadow. 01: the glow round the empty ring stays on the screen.
- 02: the loupe keeps the 16 margin; the circle for the finger is clear of Tasmania. 05: the ring is a little smaller and clear of Mexico City's marker. 06: the pin is 44 high instead of 50, clear of Brisbane.
- 05 and 08b: the Bahamas marker stands on its ringed dot. 05: "Add date" and "Undo" are 8 apart. 06, 07, 07b: 8 between the two buttons.

## Last fixes, 26 December
- **05:** the name "Monterrey" moved up to the foot of its own pin. It used to hang over Cancún's marker and read as that marker's name.

## v9: the ten polish changes, 26 December
Scripts now in `/home/user/v2/screens9/`. Every picture was made again on the lit globe.
- **02 and 06: you see an outline until you let go.** Australia keeps the slate of land not visited; a bright pink edge and a glow say "this one". The loupe shows the same: slate land, pink coast, white names (at least 4.7 to 1). The line follows a slightly smoothed coast and leaves out the smallest islands. The rest of the ball steps back toward navy, not black.
- **03 Let go.** The colour stays in Australia. The wave passes over New Zealand and New Caledonia as plain light; they stay slate.
- **03 and 04.** The message shows the Australia sticker on backing paper (`q_sticker_toast.py`). 04 is still a byte-for-byte copy of `map-tab/05`.
- **05** keeps the plain dark message, because Mexico is already yours. "Monterrey" stands 2 points further left, clear of Florida.
- **01, 08:** seven markers, Morocco's clear of Spain. The pin's dark edge is a little thinner, as on all markers.
- Still weak: the water inside the wave on 03 turns violet for that moment (pink light on blue).
- **After the outside check:** Tokyo's marker (02, 02b, 03, 04, 07, 07b) has the same fine edge as every other marker.
