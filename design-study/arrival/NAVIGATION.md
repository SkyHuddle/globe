# Finding a visit again

Review of revision `c7058ba`. The [Orbit concept](../native/CONCEPTS.jpg) and earlier Simulator capture `Orbit-screens.jpg` both put 20 countries, 23 US states and 165 cities above the globe. Neither identifies whose totals they are. The findings below come from tracing the new code. The checks are proposed traveller tests.

Keep the empty personal globe, “Add your first city” and separate plus. Both actions lead to the same catalogue. Compared with the [v9 sequence of country choices](../../mockups/v9/first-launch/notes.md), the traveller gets to select Tokyo and verify a date immediately. Check that someone can find a different country despite Tokyo’s prominent illustration.

## Three priorities

1. **Identify the sample on Map.** The app remembers the active journal across launches. The globe hides the return path inside More (`Trips.swift` lines 179 and 244–247, `World/GlobeView.swift` lines 315–333). Use a visible “Sample trips” menu with “My journal”, including when a city is selected. This costs a little space but preserves context, a principle in [Apple’s Flighty interview](https://developer.apple.com/news/?id=970ncww4). Relaunch in the sample, switch back and verify a private visit and its pending sticker survive.

2. **Keep the destination clear during interruptions.** The pin label fades when the sticker lifts. Keep Tokyo and the visit date under Japan and offer “Open Passport” during travel. The tab dot alone gives no destination name. [Apple’s Maps guidance](https://developer.apple.com/design/human-interface-guidelines/maps) recommends clearly identifying a selection. Check the header at large type. Interrupt Tokyo, then add Kyoto. The ticket should say “Your Japan sticker is still waiting in Passport” when Japan is pending (`AddPlace.swift` lines 208–209). Expect two dated cities, one sticker and a dot that clears on placement.

3. **Give the photo a route from Places.** The city menu offers only removal. Finding a photo requires guessing the airplane opens a memory (`Places.swift` lines 299–321, `Memories/NightFlightView.swift` lines 171–174). Add “Visit photo” above removal in the personal city menu. Reuse the [existing private photo sheet](MEMORIES.md) to avoid another permanent icon. Check Tokyo and Kyoto with distinct images, reopen the older visit from search, remove one copy and confirm the other remains. Check that neither appears in the sample or share preview.
