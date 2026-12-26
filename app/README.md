# GlobeProof · stage 1

An iOS 26 travel prototype. The sample itinerary spans 20 countries, 23 US states and 165 cities. The six suggested additions and the state of the Australia sticker last until the app quits. Only the optional street map needs a connection.

## Explore

- **Orbit** — Spin with a flick, pinch to separate city pins or tap a number to fly in. Tap a city and its card to replay a trip. Double-tap to reset. The waiting sticker takes you to Passport.
- **Places** — Open a country or search for a city. Tap a city name to centre the globe or its airplane for Night Flight. The sort menu reverses the date order. Use **+** to add a sample city to an existing trip.
- **Night Flight** — Open an airplane in Places or choose Night Flight from the Map menu. Swipe between trips, choose a year or play the year's visits in chronological order. Routes are illustrative. They start in New York, the first sample stop. New York itself gets one beacon.
- **Passport** — Open and close the foil cover. Pull Australia off the paper and release over the page or tap the empty slot. The menu switches between the Metal shader and strip mesh. The other 19 stickers are individual illustrations in fixed positions.

See the [design brief](../design-study/native/BRIEF.md) and the research for [Orbit](../design-study/native/ORBIT.md), [Places](../design-study/native/PLACES.md), [Passport](../design-study/native/VINYL.md) and [Night Flight](../design-study/native/FLIGHT.md).

## Build and run

Open [GlobeProof.xcodeproj](GlobeProof.xcodeproj) in Xcode 27. Select the GlobeProof scheme and an iPhone running iOS 26 or later. For a physical phone, choose your own team in Signing & Capabilities and replace `com.example.GlobeProof` with an available identifier. Use a Release build for the heat test. The app name and identifier are temporary.

The [workflow](../.github/workflows/ios.yml) uses GitHub's standard [xcode-27 runner](https://github.com/actions/runner-images/issues/15397). It builds from the checked-in resources without downloading geography or adding app dependencies. The unsigned iPhone build verifies compilation and packaging. A physical iPhone requires a signed build. Keep signing credentials out of the repository.

## What the workflow checks

- The fixture and asset checks cover all 20 sample countries. A separate Swift executable runs the actual city focus, globe projection, pinch, route and Passport layout code on the Mac before building both releases.
- The Simulator smoke test launches each tab independently and checks the process after capturing it. It also captures the closed cover, the completed page and the Lisbon memory. Optional recordings show the same assisted placement and camera transitions as the app. Arguments for the preview actions only work on Simulator.
- Screenshots and recordings require manual review. The runner cannot assess how a real iPhone feels in the hand.

## Try on a phone

Record the commit, model, iOS version and any failure for each test.

1. **Map** — Launch offline. From the ellipsis menu choose Test 300 pins. Look for 300 pins in the counter, 50 states and the glass tab bar. Drag and pinch. Double-tap to reset. Run Spin for ten minutes on the oldest supported phone. Watch for stutter and heat warnings.
2. **Map → … → Inspect close-ups** — Try France, Japan, the Maldives and Illinois. Check coasts, islands, borders and whether the pins line up. Decide whether each looks sharp enough.
3. **Map → … → See streets in Paris** — With a connection, open the street map and return. Look for a blank frame. Decide whether a separate step works.
4. **Passport** — Try Shader and Mesh. Slowly peel Australia, pause and let go halfway. It should return to its paper. Drag it free, release anywhere on the page, then use Peel off to repeat. Check finger tracking, the light tap near the slot and the landing tap. Try Stick it for me and Reduce Motion.
5. **Motion** — Test both short and long routes, dismiss a replay in progress, then repeat with Reduce Motion enabled. Verify that map markers stay attached as you flick and pinch.

Only the owner can approve the feel and appearance. Keep both peel methods available until then. See [open questions](../OPEN_QUESTIONS.md).

## Artwork

- [Earth and boundary sources](Tools/geo/README.md) include NASA Blue Marble and Natural Earth. The region count includes territories and US subdivisions. It does not establish a country list.
- [Vinyl artwork](../mockups/v9/source/stickers9/vinyl.py) uses the repository’s drawing code and [Archivo](https://github.com/google/fonts/tree/main/ofl/archivo) lettering. Only the rendered cutouts ship.
- Orbit.jpg is the sample colouring of the same NASA and Natural Earth sources. Earth.jpg is the stress texture. Map colouring is illustrative, including whole countries when their cities are visited. The sample US count comes from city region codes.
- The [app icon](../mockups/v9/app-icon/icon-1024.png) comes from v9. The peel, mesh and haptics are implemented in [Sticker](Globe/Sticker/). No audio is bundled.
