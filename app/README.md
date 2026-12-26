# GlobeProof · stage 1

The iOS 26 prototype starts with an empty journal. The offline catalogue covers 171 cities in 20 illustrated countries. Each city can be recorded once. The sample has 165 cities across those countries and 23 US states. Its six extra suggestions and sticker changes last for the session. The app remembers which journal you were browsing.

## Start in Tokyo

1. Tap **Add your first city** or **+**. Choose Tokyo and change the visit date on the paper ticket. Save it. The globe turns, colour spreads over Japan and the new sticker comes out of the map. **Open Passport** skips the sequence. Reduce Motion takes you straight to placement.
2. Let the book open. Drag Japan from the liner onto the page, tap its outline or choose **Stick it for me**. The dated stamp and sticker count appear on placement. An interrupted arrival stays in the queue, marked by a pink dot on Passport. Later cities in Japan add pins without awarding another sticker.
3. Rub the illustration to catch the light, or tap to revisit it. Use the ellipsis to compare matte, glossy, metallic and holographic finishes. Switch between Shader and Mesh, toggle sticker haptics or peel off the last sticker. The share button previews the printed page with dates and placed stickers. A separate action opens the system share sheet.
4. In **Places**, expand Japan. Tap the city to see the map or the airplane for a memory. The city menu lets you choose a photo, view the memory or remove the city. Removing the last city in a country also removes the sticker. Use **Timeline** to replay a year or tap its heading to jump to the recap.
5. Use Map’s ellipsis or the journal menu in Places to try **Explore sample trips**. Look for the Sample label. Return to **My journal** to see the original visits and placements. Spin, flick, pinch and tap a pin or group to explore. Double-tap to return to world scale facing the most recent personal visit.

## What is stored

The date is a calendar day, so crossing time zones leaves the stamp unchanged. A country’s earliest dated visit supplies the printed souvenir. Night Flight illustrates routes from the first saved stop in date order. It does not infer a ticket, distance travelled or an actual flight. In the sample, New York is the origin and each country has one month. In a personal journal, each city has its own day.

Visits, placed stickers and the waiting queue live in an atomically replaced, protected JSON file in Application Support. The app has no account or sync service. A photo is optional. PhotosPicker supplies the selected file. The app stores one reduced JPEG per visit with a new attachment identifier, strips source metadata and requests backup exclusion for that folder. The printed page excludes photos. Removing a journal photo leaves the original in Photos. Removing the app can lose this local journal. Optional Paris streets and downloading an iCloud-only selection may require a connection.

Read the [implementation prompt](../design-study/arrival/PROMPT.md), [Tokyo studies](../design-study/arrival/STUDIES.jpg), [identity review](../design-study/arrival/IDENTITY.md), [map](../design-study/arrival/ORBIT.md), [paper](../design-study/arrival/PASSPORT.md), [motion](../design-study/arrival/MOTION.md), [navigation](../design-study/arrival/NAVIGATION.md), [memories](../design-study/arrival/MEMORIES.md) and [device test plan](../design-study/arrival/ACCESS.md).

## Build and run

Open [GlobeProof.xcodeproj](GlobeProof.xcodeproj) in Xcode 27. Select the GlobeProof scheme and an iPhone running iOS 26 or later. For a physical phone, choose your own team in Signing & Capabilities and replace `com.example.GlobeProof` with an available identifier. Use a Release build for the heat test. The app name and identifier are temporary.

The [workflow](../.github/workflows/ios.yml) uses GitHub's standard [xcode-27 runner](https://github.com/actions/runner-images/issues/15397). It builds from the checked-in resources without downloading geography or adding app dependencies. The unsigned iPhone build verifies compilation and packaging. A physical iPhone requires a signed build. Keep signing credentials out of the repository.

## What the workflow checks

- Asset checks cover all 20 sample countries. A Swift executable runs the production journal file round trip, invalid date and unknown city checks, fresh photo identity, arrival cancellation, skip, Reduce Motion, globe projection, pinch, route endpoints and page layout.
- The Simulator smoke test opens the sample map, Places, Passport and Lisbon replay. It also opens the ticket, timeline and recap. The Tokyo recording starts with a temporary empty journal, calls the regular save flow and supplies an assisted placement. Preview flags work on Simulator only. They do not exercise a real finger or Photos authorization.
- The script checks that each launch stays alive. Review images and recordings visually. A separate [compatibility workflow](../.github/workflows/ios26.yml) uses Xcode 26.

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
- OrbitLand.jpg and OrbitIDs.png are the neutral atlas and country lookup. Orbit.jpg is the sample colouring from the same NASA and Natural Earth sources. Earth.jpg is the stress texture. Map colouring is illustrative, including whole countries when their cities are visited. The sample US count comes from city region codes.
- The [app icon](../mockups/v9/app-icon/icon-1024.png) comes from v9. The peel, mesh and haptics are implemented in [Sticker](Globe/Sticker/). No audio is bundled.
