# A city, a year and a private photograph

## Two treatments

The preceding Simulator capture in Orbit-screens.jpg already gave Lisbon, the tram and the luminous route a readable hierarchy. The control strip worked with four dates. It left little room for a fifth year or the day of a personal visit. The [concept sheet](../native/CONCEPTS.jpg) uses the same space for three lifetime totals. Those totals would look like visit statistics in a replay.

| Decision | Competing design and reason for choosing this one | Risk and check |
| --- | --- | --- |
| A timeline separate from the route | The [v9 wheel](../../mockups/v9/year-wheel/notes.md) puts more emphasis on spinning through years. The list exposes individual dates, supports two cities in the same country and gives each year a Play button. [Apple’s Flighty interview](https://developer.apple.com/news/?id=970ncww4) describes how the team learned from concise airport board rows. Here each row describes a dated visit. | Opening an older year can require scrolling. Check a long history at maximum text size, including VoiceOver heading navigation, then open the older of two Japanese cities. |
| A single closing frame | Repeating statistics over the moving map competes with the plane and labels. Tap the year heading or choose Skip to recap to see the same ending immediately. Country illustrations appear in first-visit order and stay available as buttons. [Apple’s motion guidance](https://developer.apple.com/design/human-interface-guidelines/motion) supports brief, interruptible feedback. | Check Stop, Skip, backgrounding and manual selection during takeoff. Reduce Motion should show the whole route and final collection without travel, impact or stagger. Only the earliest city anchors illustrations. No flight record or mileage is inferred. |
| A photo on a dated visit | The [v9 sticker-back crop](../../mockups/v9/sticker-photo/notes.md) is memorable but cuts away narrow image areas and associates a photo with a whole country. Here a small thumbnail opens the full aspect ratio. Choose, replace and remove are visible actions in that sheet. The photo stays out of the passport export. | Attach different images to Tokyo and Kyoto. Reopen both after restarting. Verify the correct image and date, then remove one copy and inspect the other. Demo memories and ephemeral Simulator fixtures have no photo access. |

## Photo handling

[PhotosPicker](https://developer.apple.com/documentation/photosui/photospicker) supplies just the selected asset. An iCloud-only item may require a download by Photos. The journal can still replay saved copies offline. [FileRepresentation](https://developer.apple.com/documentation/coretransferable/filerepresentation) lets Image I/O work from the temporary file during transfer. [Thumbnail creation](https://developer.apple.com/documentation/imageio/cgimagesourcecreatethumbnailatindex(_:_:_:)) applies orientation and caps the long edge at 1,440 pixels. A [new JPEG](https://developer.apple.com/documentation/imageio/cgimagedestinationaddimage(_:_:_:)) receives those pixels and a compression setting without carrying forward GPS, EXIF or IPTC dictionaries. A still image loses animation and Live Photo motion. Visible information inside the photo remains visible.

The app stores a single reduced JPEG under Application Support using an encoded visit ID. The folder requests [backup exclusion](https://developer.apple.com/documentation/foundation/urlresourcevalues/isexcludedfrombackup). iOS writes use atomic replacement and [complete file protection](https://developer.apple.com/documentation/foundation/nsdata/writingoptions/completefileprotection). Removal affects this copy alone. Test cancellation and a cloud-only selection in Airplane Mode, then check that the previous image survives. Verify an oriented, geotagged test JPEG on device and inspect the saved copy for size and metadata. Test the locked-device failure path. No background scanning or upload is used.

## Evidence and walkthrough

An independent fixture check confirmed all 165 initial visit keys are distinct. The sample recap totals below come from Trips.json. The demo has one dated entry per country, so one memory may represent multiple cities. Personal records have separate dates per city. Count a country once in each year it appears.

| Year | Countries | Cities | First and last memory |
| --- | ---: | ---: | --- |
| 2023 | 9 | 80 | New York to Amsterdam |
| 2024 | 8 | 60 | London to Reykjavík |
| 2025 | 2 | 24 | Tokyo to Lisbon |
| 2026 | 1 | 1 | Sydney |

Open Places, choose Timeline, then play 2025. Tap the year heading for direct access to totals. A single visit has one beacon and no previous or next controls. An empty journal has no trip to present. The personal map uses neutral land with lights for actual visits so the demo’s twenty painted countries cannot leak into the new journal. Simulator launch flags `-previewTimeline YES` and `-previewRecap YES` select those screens when opening Night Flight. Fixture counts and projected route checks do not establish hardware performance or a successful photo import. The phone checks above remain open.
