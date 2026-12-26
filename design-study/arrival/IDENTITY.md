# Tokyo on paper

Choose **Paper ticket** for confirming a visit. Let Orbit show where the city is after saving. Carry the same Japan illustration through to Passport, where the dated ink appears on placement.

## What the pictures show

The [original concepts](../native/CONCEPTS.jpg) gave Orbit a luminous blue globe, Field Notes a cream atlas and Night Flight a dark city portrait. In the earlier Simulator montage `Orbit-screens.jpg`, the globe and Lisbon memory retain their distinct lighting. Cream works particularly well behind the collection. The Australia cutout is easy to match between the Map card and the Passport liner. One ambiguity remains visible in that build. The page says **Countries 20** while Australia is still waiting alongside 19 placed stickers. **Stickers** with the placed count makes the effect of contact legible. Map can count a saved country immediately.

The [Tokyo studies](studies.html) compare the same city, day and supplied artwork in 360 × 776 CSS pixel frames. They are composed studies. The measurements below describe the layouts in the study and Swift source, independent of device rendering.

| Direction | What a traveller sees | Decision and check |
| --- | --- | --- |
| Map first | A 264 px glowing silhouette, two Tokyo labels and a 54 px souvenir beside the action. The silhouette gives Japan geographic context. Its bright outline competes with the pin and looks draggable. | Keep the interactive map for arrival, following [Apple’s guidance on map interaction](https://developer.apple.com/design/human-interface-guidelines/maps). Test whether someone can spot Tokyo when the camera stops and reopen it from Places after skipping the animation. |
| Paper ticket | The Japan cutout grows to 147 px, almost three times as wide. The white edge, mountain and lettering read together. The city is set in serif above the country name. The same date appears in the tear-off strip and again below. | Keep the object and the full country name. Use one editable **Visit date** under the perforation. A printed date can look inert. Ask someone to change the day without prompting them where to tap. |
| Stamped page | The cutout grows again to 204 px. The circular seal crosses the final letters of JAPAN and repeats the date in the caption. | The [native page](../../app/Globe/Sticker/PassportPage.swift) places a rectangular postmark below the caption on a tall single page. This protects the name and landmark. At higher counts the latest placement has a compact header stamp. Check whether a reader can identify whose date it is. |

## Type, colour and timing

Use SF for controls, country names and dates. The system serif gives printed titles a family resemblance across the [ticket](../../app/Globe/AddPlace.swift) and book. The native ticket uses a 142 pt cutout and a scalable large title. Keep the country as live text even when the artwork spells it out. [Apple Wallet](https://developer.apple.com/design/human-interface-guidelines/wallet) separates essential fields from graphic assets. [Flighty’s team](https://developer.apple.com/news/?id=970ncww4) uses the economy of an airport display to decide what deserves space. Here the useful fields are city, country and day. A gate, route or boarding code would imply a journey the person never entered.

The solid ticket colours give navy `#112B50` on cream `#FFF8E9` a calculated sRGB contrast of 13.37∶1. Rust `#9E3D2E` gives 6.28∶1. On the page, `#A34633` against `#F6F0E3` gives 5.31∶1. These figures use relative luminance of the opaque colours. Check the actual picker, engraved marks, spine shadow and translucent controls separately. The app requests dark appearance, so a date control on paper needs a local light appearance.

[Gentler Streak](https://developer.apple.com/news/?id=3m0ht22s) explains a number in personal terms. Start with **Add your first city** and explain what a first visit earns. On returning to Japan, distinguish a sticker still waiting from one already placed. [Duolingo’s milestone study](https://blog.duolingo.com/streak-milestone-design-animation/) emphasizes timing and [puffies.](https://developer.apple.com/news/?id=5t9gew40) describes tuning the moment a sticker settles. Here the visible payoff is the change from an outline to a placed sticker, a date and an updated count. Check that these cues survive Reduce Motion and a silent phone.

## Checks for the integrated build

- **First use and recovery** — During a cold launch, distinguish **Preparing the globe…** from an empty journal. Simulate a missing renderer and a denied save. The first should leave Places and Passport reachable. The second should explain recovery without showing a successful arrival. A blank search result should explain that saved cities are hidden.
- **Short screens and larger type** — At 375 × 667 pt and the largest accessibility size, try Salt Lake City, United States. Check that the date and Save visit remain reachable by scrolling. The printed caption limits scale and length. Compare it with Places and listen for the full name and date with VoiceOver. Check Increase Contrast on both the blue and cream surfaces.
- **One and twenty** — Interrupt Tokyo before placement, add another Japanese city and return. Look for one waiting sticker. Place it and verify the name and date. Then inspect the full sample page, including the last sticker, the compact postmark and the sample label on the export preview. A person should find the saved city in Places and the souvenir in Passport without depending on a pink dot.
