# 07. Build technology: confirmed at the sources

Research date: 25 December 2026. Planning only. Nothing was built, installed, cloned or run, so nothing here about speed, heat or looks has been measured.

**Evidence tags**

- **[Read]** I opened the page today. The page reader usually serves a stored copy from the last few days or weeks and often returns an extract or a summary, not the whole page. Copy dates are in the Sources table.
- **[Earlier note]** Read by an earlier session on 24 or 25 December 2026 (files 02 and 09), not by me.
- **[Third party]** Read, but not a primary source.
- **[Inference]** My reasoning from the facts cited.
- **[Memory]** General knowledge, not checked. Not a fact until someone checks it.
- **[Unread]** I wanted the page and did not get it.

---

## Short answer

1. **This design no longer needs Mapbox.** Draw the globe in the app with Apple's RealityKit, using bundled public-domain shapes and NASA imagery. Open Apple MapKit when someone wants streets. Keep Mapbox as the fallback.
2. **The deciding reason is Mapbox's terms, not its price.** They bar exporting or storing map content by default and restrict maps in images and video. The shareable poster, the Places map strips and any year-wheel video all run into that. The poster has to be drawn by the app whichever engine is used.
3. **What you give up:** one unbroken pinch from space down to a street. In the recommended version the globe zooms to a country and its city pins, and streets open as a second step. If the owner insists on the unbroken pinch, use Mapbox.
4. **Running cost: $99 a year** for Apple's developer membership. No map bill, no server.
5. **Minimum version: iOS 26.** Build with Xcode 27.
6. **The Mac must have Apple silicon** (M1 or later). Xcode 27 does not run on Intel Macs.
7. **The hard parts** are the globe (sharp country shapes, smoothness, heat) and the sticker peel. Both must be proved on a real iPhone before the rest is built.
8. **New since the design was drawn:** Apple's foldable iPhone Duo exists. Layouts must resize, and with the iOS 27.1 SDK the tab bar becomes vertical on it.

---

## Findings

### 0. Current versions

- **Xcode 27.3** is the newest on Apple's requirements page, with the iOS 27.3 SDK and Swift 6.4. It needs macOS Tahoe 26.6 or later. It can debug on, and simulate, iOS 17 and later. [Read] https://developer.apple.com/xcode/system-requirements/
- **iOS 27.3.1** was the newest iOS listed yesterday. [Earlier note]
- Uploads must be built with Xcode 26 or later and an iOS 26 SDK. The page lists no future date for requiring the iOS 27 SDK. [Read] https://developer.apple.com/support/upcoming-requirements/

### 1. Globe engine

#### Mapbox Maps SDK for iOS, rechecked

| Question | Answer | Source |
|---|---|---|
| Version | 11.37.1 in the docs; 11.37.0 released 11 December | [Read] https://docs.mapbox.com/ios/maps/guides.md and https://github.com/mapbox/mapbox-maps-ios/releases |
| Minimum | iOS 14. Docs recommend Xcode 26.4; release notes list 26.5. Neither page mentions iOS 27 or Liquid Glass | Same |
| Globe | Default in the Standard style; turns flat by itself as you zoom in. 11.37.0 still fixes globe redraw and flicker faults | [Read] https://docs.mapbox.com/ios/maps/guides/projections.md |
| Your own shapes | Yes: "static GeoJSON files hosted on the web or bundled with their app". The whole file loads at once, so simplify it | [Read] https://docs.mapbox.com/ios/maps/guides/add-your-data/style-layers.md |
| Colour by "visited" | Yes. Feature state changes a layer's colour on tap, shown on a GeoJSON source. The example uses circles; fills should work the same way [Inference] | [Read] https://docs.mapbox.com/ios/maps/examples/feature-state/ |
| Clustering | Listed in the docs index; example not opened | [Earlier note] |
| No connection | Needs a tile region and style pack downloaded beforehand. Without them the map "may appear blank or incomplete". Mapbox map data "may not be preloaded, bundled or otherwise redistributed" | [Read] https://docs.mapbox.com/ios/maps/guides/offline/concepts.md |
| Logo and credit | "You must include the Mapbox wordmark on any map" plus attribution | [Read] guides page |
| Usage tracking | The app must give each person a way to opt out of Mapbox Telemetry | [Read] guides page |

So a first launch with no signal would show no Mapbox satellite Earth. [Inference]

**Price, read 25 December 2026** https://www.mapbox.com/pricing

| Monthly active users | Per 1,000 |
|---|---|
| Up to 25,000 | Free |
| 25,001 to 125,000 | $4.00 |
| 125,001 to 250,000 | $3.20 |
| 250,001 to 1,250,000 | $2.40 |

- 50,000 users is about $100 a month; 100,000 is $300. [Calculated]
- A person counts "as soon as they view a map". Deleting and reinstalling counts again. [Read] https://docs.mapbox.com/ios/maps/guides/pricing/
- With a one-off purchase price, this bill continues for years after the sale. [Inference]

**Terms.** The Product Terms PDF dated 20 October 2026, listed yesterday as not verified, is now read by extract, twice. The reader returned selected clauses, not the full text. https://www.mapbox.com/legal/product-terms (PDF address in Sources)

| Clause | What it says | Effect here |
|---|---|---|
| 1.9 | By default you may not "export, download, cache or store Licensed Map Content" | A saved picture of the globe is an export [Inference] |
| 1.7 | No Mapbox content "in any printed or video media except expressly as set forth in this Section" | Affects the poster and any video |
| 1.7, exceptions | Incidental use in promoting the app; up to 100 digital copies in total made in Mapbox Studio; or purchased rights | None fits a poster made by every user |
| 2.8.1 | Cached content only on the device that requested it, at most 30 days. No swapping in a screenshot or static image for a live map call | Blocks saved map strips in Places made from Mapbox |
| 1.6 | No tracing or deriving data | Do not trace shapes from their map |
| 1.4 | Logo, © Mapbox, © OpenStreetMap and "Improve this map" links, easily seen | Permanent marks on the main screen |
| 2.9.1, 2.9.3 | The SDK "will periodically send location and usage data to Mapbox". You may not limit it, except through the person's own opt-out | Weakens a "nothing leaves your phone" promise |
| 2.9.2 | Must use an SDK version released in the last 12 months | Yearly upkeep |
| 3.31 | The app must add substantial value of its own | Fine |

- The terms do not mention social-media images or paid apps specifically, according to the extract. Only Mapbox can say whether user-shared posters are allowed. Ask before relying on it.
- One open-source app turns telemetry off for everyone in code. [Third party] https://github.com/walktalkmeditate/pilgrim-ios/pull/92 On the extract above, that looks contrary to 2.9.1. [Inference] Do not copy it without Mapbox's answer.
- Mapbox may cancel an account on 30 days' notice, and terms change on posting. [Read] https://www.mapbox.com/legal/tos

#### The alternatives

**Apple MapKit**

- **Cost.** An Apple engineer wrote: "there is no cost beyond your Apple Developer Program membership", with per-device limits on some services such as geocoding. The reply is from January 2020 and is the only Apple statement I found on native apps. [Read, Apple staff] https://developer.apple.com/forums/thread/127493 The 250,000 daily views figure applies to websites, not apps. [Read] https://developer.apple.com/maps/web/
- **Globe.** The satellite "hybrid" style becomes a globe. The drawn style was reported as flat at globe scale on iOS 26.5 beta 2, with no reply. [Read] https://developer.apple.com/forums/thread/823043
- **Shapes.** `MapPolygon` with a fill and an overlay level: iOS 17 and later. [Read] https://developer.apple.com/documentation/mapkit/mappolygon.md **I found nothing confirming that filled countries draw properly on the globe.**
- **Fit.** Good for streets. As the main globe it cannot lift a country or be given its own look. [Inference]

**MapLibre Native**

- iOS 7.1.0 is the normal release. Version 7.2.0 is a draft, and its notes do not mention a globe. [Read] https://github.com/maplibre/maplibre-native/pull/5303
- The November newsletter reports 3D terrain work for Native and no Native globe. [Read] https://maplibre.org/news/2026-12-03-maplibre-newsletter-november-2026/
- Globe pre-releases exist (2 November). [Earlier note] Not ready for a launch, and you would have to supply map tiles. [Inference]

**A globe the app draws: RealityKit**

| Need | Apple feature | Minimum |
|---|---|---|
| 3D view inside SwiftUI | `RealityView` [Read] | iOS 18 |
| Own Metal shaders on the globe | `CustomMaterial` [Read] | iOS 15 |
| Swap a texture when a visit is added | `TextureResource.replace` (not for every frame) [Read] | iOS 18 |
| Many pins drawn cheaply | `MeshInstancesComponent` [Read] | iOS 26 |
| Glow and similar effects | `customPostProcessing`, announced June 2025 [Read] | Probably iOS 26 [Inference] |
| Draw the globe off screen for the poster | `RealityRenderer` [Read] | iOS 18 |
| VoiceOver labels, actions and rotors on 3D objects | `AccessibilityComponent` [Read] | iOS 17 |

How it would work [Inference]:

- A sphere wearing NASA's Blue Marble picture. That set has 500 m detail and 12 monthly versions; credit "NASA Earth Observatory". [Read] https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/
- Each country and US state is a thin separate shape just above the sphere, prepared on the Mac beforehand. "Visited" changes its colour. "Lift" moves it outwards.
- Edges stay sharp when zoomed because they are shapes, not pixels.
- Taps are answered by working out latitude and longitude, then the country (section 2).
- City names and the selected pin are ordinary SwiftUI views placed over the globe.
- Everything is in the app, so it works on first launch in flight mode.

**Its honest limit is sharpness.** One 8,192-pixel-wide Earth picture gives about 4.9 km per pixel at the equator, and a 21,600-wide one about 1.9 km. [Calculated] A country such as France then looks soft behind the coloured shapes. The design helps, because visited countries are flat colour. Stop the zoom at roughly country size.

#### Verdict

| | Own globe plus MapKit | Mapbox | MapKit only | MapLibre |
|---|---|---|---|---|
| Works offline on first launch | Yes, except streets | No | No [Inference] | Only with own tiles |
| Country lifts, own look | Full control | Partial, unproven | No | Partial |
| City pins in a country | Yes | Yes | Yes | Yes |
| Streets | Second step | Same pinch | Same pinch | Same pinch |
| Poster allowed | Yes | Not by default | Unchecked | Depends on tiles |
| Third-party logo on main screen | None | Required | Apple's | Depends on tiles |
| Cost | None | Free to 25,000 a month | None | Tile hosting |
| Work | Most | Least | Little | High |

**Recommendation: own RealityKit globe, with MapKit for streets.**
**Fallback: Mapbox**, if the globe fails the first tests or the owner wants the unbroken pinch. Even then, draw the poster, strips and stickers from Natural Earth.

The change from globe to streets should be a deliberate move: tap a city or "See streets", fly in, fade to MapKit. Trying to hide the join under a free pinch is the hardest known problem here (file 02), and this design does not need it. [Inference]

**This differs from file 02,** which put Mapbox first. That was for a lit 3D night city and over 1,000 photo pins, both now gone.

### 2. Shapes and place names

#### Natural Earth

- **Terms:** all versions "are in the public domain", "No permission is needed", and credit is optional. [Read] https://www.naturalearthdata.com/about/terms-of-use/

| Scale | Countries | States and provinces | State coverage |
|---|---|---|---|
| 1:10m (most detailed) | 4.7 MB | 14.22 MB | Over 4,500 divisions worldwide |
| 1:50m | 782 KB | 890 KB | "Currently only the United States and Canada" |
| 1:110m | Exists | Exists; coverage and size not opened | – |

- Versions are mostly 5.1.1. Sizes are zipped downloads. [Read] https://www.naturalearthdata.com/downloads/10m-cultural-vectors/ and https://www.naturalearthdata.com/downloads/50m-cultural-vectors/ and https://www.naturalearthdata.com/downloads/50m-cultural-vectors/50m-admin-1-states-provinces/
- **Best fit:** 1:50m for the far globe, 1:10m countries for close zoom and stickers, and US states only. Extra states of other countries can wait. [Inference]
- **Tiny countries:** 1:50m includes a separate "tiny country points" file. Use it so Monaco or the Maldives can be seen and tapped. [Read; use is inference]
- **Disputed borders:** the policy is "to show political boundaries according to their de facto status". Contested areas are supplied separately. Since version 5 there are ready-made versions for 31 viewpoints, including the US, China, India and an ISO one. [Read] https://www.naturalearthdata.com/about/disputed-boundaries-policy/
- **Decision for the owner:** choose one country list and say so in the app. That list also sets the "countries visited" total. Changing it later changes people's counts and stickers. [Inference]

#### GeoNames

- **Licence:** Creative Commons Attribution 4.0. [Read] https://www.geonames.org/about.html
- **Credit:** "give credit to GeoNames ... with a link or another reference". "Commercial usage is allowed." [Read] http://www.geonames.org/export/ Put it on the About screen. [Inference]
- **Scale:** over 13 million features, 5.2 million populated places and 19 million alternate names. Updated daily. [Read, same two pages]
- **City files for 500, 1,000, 5,000 and 15,000 people, and `alternateNamesV2`, exist** as named downloads, according to an open-source library that uses them. [Third party] https://pkg.go.dev/github.com/mkrou/geonames
- **Not confirmed: how many places each file holds, and its size.** The download server refuses automated readers, so I did not read its file list or readme, and I did not use copies held elsewhere. Someone can open https://download.geonames.org/export/dump/ in a browser in a minute.
- **Languages:** the 19 million alternate names are read. That they carry language codes is [Memory].
- **Suggested bundle:** cities over 5,000 people plus all capitals and tourist islands, converted on the Mac into one small read-only SQLite file with an index for typing. Let people add a place by name and pin when it is missing. [Inference]

#### Working out where a pin is, on the phone

1. Check each country's bounding box, then test the point against the detailed outline. Repeat for US states.
2. If no country matches (coasts, small islands), snap to the nearest outline within a few kilometres.
3. For the nearest city, search the city file by a small latitude and longitude window, then sort by true distance.
4. Show a choice when two answers are close. The loupe should name the place before release.

- **turf-swift** provides step 1: `Polygon.contains`. ISC licence, version 4.1.0, iOS 11 and later. [Read] https://github.com/mapbox/turf-swift It is made by Mapbox but is a separate open library, and the page states no logo rule.
- Steps 2 to 4 are small pieces of ordinary code. [Inference]
- Use Natural Earth, not GeoNames, to decide the country, so the pin and the coloured shape never disagree. [Inference]

### 3. Storing the data

- **SwiftData is current.** June 2026 added sectioned lists, storage of outside types, and observers that work outside SwiftUI. The session does not mention CloudKit. [Read] https://developer.apple.com/videos/play/wwdc2026/274/ Those additions need Apple's 2027 releases, so an iOS 26 app should not rely on them. [Inference]
- **iCloud sync** works through CloudKit. It needs two capabilities: iCloud, and Background Modes with remote notifications. [Read] https://developer.apple.com/documentation/swiftdata/syncing-model-data-across-a-persons-devices.md
- **Limits when syncing** [Read, same page]:
  - No unique values enforced. The app must merge duplicate "France" records itself.
  - Every relationship must be optional, and the "deny" delete rule is unsupported.
  - Once the schema is live you can only add to it, never delete or change it.
- **So:** design the model to these limits from day one even if sync ships later, and use fixed codes such as "FR" or "US-IL" as identities. [Inference]
- **Cost:** private data sits in each person's own iCloud account. [Read] https://developer.apple.com/icloud/cloudkit/ No server bill. [Inference]
- **Privacy label.** Apple defines "collect" as sending data off the device so that "you and/or your third-party partners" can access it. Data processed only on the device need not be declared, and "You are not responsible for disclosing data collected by Apple." You must declare what third-party SDKs collect. [Read] https://developer.apple.com/app-store/app-privacy-details/
  - With no Mapbox, analytics or crash service, **"Data Not Collected" looks right**, iCloud sync included. [Inference; have it checked before submission]
  - With Mapbox, usage data and probably location would have to be declared. [Inference]
- **Export and import:** a versioned JSON file for backup, plus CSV for spreadsheets. `ShareLink` accepts any "Transferable" type, files included. [Read] On import, show what will be added before changing anything. [Inference]

### 4. Signature interactions

| Need | What Apple provides | Minimum | Watch out for |
|---|---|---|---|
| Shaders on views | `colorEffect`, `layerEffect` [Read]; `distortionEffect` from the same set | iOS 17 | UIKit-backed views may show a placeholder image, so stickers must be pure SwiftUI drawing |
| Haptics | Core Haptics with AHAP files [Read] | iOS 13 [Memory] | Needs a real phone |
| Sound in step | An AHAP file can hold an `AudioCustom` event pointing to a sound file, so tap and sound share one timeline [Read] | Same | Record your own sounds |
| Haptics that follow the finger | Apple documents changing a continuous pattern live from touch [Read] | Same | The peel needs this, not a fixed file |
| Page curl | `UIPageViewController`, curl style, spine, double-sided pages [Read] | iOS 5; no deprecation shown | UIKit, so it cannot sit under a SwiftUI shader. Glitches reported when the book moves mid-curl [Earlier note] |
| Tilt gloss | Core Motion device motion; create only one manager [Read] | iOS 4 | Stop updates when hidden; off with Reduce Motion |

WWDC 2026 explains the same three shader modifiers and shows passing a texture into them. [Read] https://developer.apple.com/videos/play/wwdc2026/322/

**The peel:** a flat shader can fake a curl, but a sticker that comes free and leaves the page may look better as a small bending mesh in Metal. Try both in the first prototype. [Inference]

**Licences**

| Project | Licence | How checked | Note |
|---|---|---|---|
| Sticker Forge | MIT | Project page read today | Web code; port the maths. It credits "the provided peel sound" with no owner, so do not use the sound |
| ShaderKit | MIT | Project page read today | iOS 17+ |
| swift-snapshot-testing | MIT | Project page read today | Test-only |
| turf-swift | ISC | Project page read today | iOS 11+ |
| XcodeBuildMCP | MIT | Project page read today | See section 7 |
| UnveilKit | MIT | [Earlier note] only | GitHub reading limit stopped my recheck |
| Vortex | MIT | [Earlier note] only | Same |
| **StickerLab** | **Still unknown** | Page not reached in two tries | Treat as "no permission": look, do not copy |

### 5. Liquid Glass and the minimum version

- `glassEffect(_:in:)` is available from **iOS 26.0**. Combine shapes in a `GlassEffectContainer`. [Read] https://developer.apple.com/documentation/swiftui/view/glasseffect(_:in:).md
- A normal tab bar becomes glass by itself. Glass is for controls, not content: use it for tabs, search and plus, not for the counts or the Passport. [Earlier note, from Apple's guidance]
- `Tab(role: .prominent)`, a tab set apart, is iOS 27 only. The round plus button needs its own version on iOS 26. [Earlier note]
- **Apple's latest figures, measured 7 June 2026:** 79% of all iPhones on iOS 26, and 86% of iPhones from the last four years. [Read] https://developer.apple.com/support/app-store/ Apple has published no iOS 27 figure there yet.
- **iPhone Duo.** Apple now has a foldable iPhone. Apps built with older SDKs sit in the centre with empty space. With the iOS 27.1 SDK they fill the display and the bars become vertical. Apple says to stop using fixed screen sizes and orientation. [Read] https://developer.apple.com/iphone-duo/prepare/ A two-page passport spread would suit the open screen. [Inference]

**Recommendation: iOS 26.** It is the first with Liquid Glass and with cheap instanced pins in RealityKit. Apple's iOS 26 guide lists iPhone 11 as its oldest model (from its menu; I could not read a formal compatibility list). Use iOS 27 features only as extras.

### 6. Poster and widgets

- `ImageRenderer` (iOS 16) turns a SwiftUI view into an image or PDF. It includes only text, images, shapes and similar. Other views, such as maps and most UIKit content, become a placeholder. [Read] https://developer.apple.com/documentation/swiftui/imagerenderer.md
- **So a live 3D globe will probably not appear in it.** [Inference] Render the globe to a picture first with `RealityRenderer`, or draw the poster from the flat Natural Earth shapes, then lay out title and counts in SwiftUI. The flat version is simpler and prints sharply.
- `ShareLink` (iOS 16) shows the share sheet with a preview. [Read] https://developer.apple.com/documentation/swiftui/sharelink.md
- **Widgets, later.** Not researched in depth. Plan on a pre-drawn picture of the map plus a count, not a live globe. [Memory] Putting the database in a shared app group from the first version avoids a later move. [Memory]

### 7. Building with Claude Code on a Mac

**What the owner needs**

| Item | Detail |
|---|---|
| Mac | Apple silicon. "Xcode 27 will only install and run on Apple silicon Macs." [Read] https://developer.apple.com/documentation/xcode-release-notes/xcode-27-release-notes.md |
| macOS | Tahoe 26.6 or later. It runs on every Apple silicon Mac I found on the list, from the 2020 M1 models up [Read] https://support.apple.com/en-us/122867 |
| Memory and disk | 16 GB or more and about 100 GB free is comfortable [Memory] |
| iPhone | One recent, plus the oldest model supported if possible |
| Membership to run on own phone | **Not needed.** A free Apple Account works, but the app stops after 7 days until rebuilt, with 3 devices and 3 apps at most [Read] https://developer.apple.com/support/compare-memberships/ |
| Membership to sell | **Needed: $99 a year.** Apple keeps 30% of digital sales, or 15% in the Small Business Program [Read] https://developer.apple.com/programs/whats-included/ |
| iCloud sync | "requires an active Apple Developer account with admin permissions" [Read, SwiftData page]. Free accounts probably cannot use it [Memory; the table did not load properly] |

**What Apple ships for coding agents**

- Xcode has its own MCP server (the standard way for an agent to use a tool). Apple gives the command for Claude Code: `claude mcp add --transport stdio xcode -- xcrun mcpbridge`. It must be allowed in Xcode's Intelligence settings, and the project must be open in Xcode. [Read] https://developer.apple.com/documentation/xcode/giving-external-agents-access-to-xcode.md
- Agents "can now boot simulators, install and launch apps, synthesize touch events, and capture screenshots". They can also run builds and tests, read the console and render previews in dark mode and other text sizes. [Read] Xcode 27 release notes. The notes speak of agents in Xcode; I did not confirm that every tool is open to an outside agent.
- A preview MCP mode runs with no Xcode window open. Apple calls it early, and warns against its "always allow" option for desk use. [Read] Same
- **Official skills:** Apple's built-in ones can be exported with `xcrun agent skills export`. [Read] https://developer.apple.com/documentation/xcode/extending-and-customizing-agents.md Their licence is not stated on that page.

**XcodeBuildMCP:** MIT, from Sentry. An MCP server and command-line tool to build, test, run and debug. Sends its own error reports to Sentry, with an opt-out. The current page installs a package called `mobilebuildmcp`, so the project seems to be changing its name: confirm the exact name on the project page before installing. [Read] https://github.com/getsentry/XcodeBuildMCP Apple's own server now covers most of this, so start with Apple's. [Inference]

**Command line without either:** `xcodebuild`, `simctl` (simulators) and `devicectl` (real devices) ship with Xcode. The last two are in the release notes [Read]; `xcodebuild` is [Memory].

**What the Simulator cannot settle**

- Apple: "You can't use Xcode to analyze the memory footprint or measure performance when running in Simulator", and "Don't use Simulator to design your ... rendering engine". It imitates a much older graphics chip. [Read] https://developer.apple.com/documentation/metal/developing-metal-apps-that-run-in-simulator.md
- So smoothness, heat, battery, tilt, haptics and how glass looks need a real iPhone. [Partly inference; Apple's page comparing Simulator with devices did not load]
- An agent can check that a screen is correct. It cannot feel a tap or judge beauty. Plan regular hands-on sessions with the owner. [Inference]

### 8. Accessibility and quality

**Apple's stated bars** [Read] https://developer.apple.com/design/human-interface-guidelines/accessibility.md

| Area | Bar |
|---|---|
| Contrast | 4.5:1 for text up to 17 pt; 3:1 for 18 pt or bold |
| Text size | Can grow by at least 200%; 17 pt default, 11 pt minimum |
| Touch size | 44×44 pt default, 28×28 pt minimum |
| Colour | Never the only signal |
| Gestures | Offer another way to do everything core |
| Sound | Pair it with haptics and something visible |
| Timed messages | Avoid controls that vanish by themselves |

**App Store labels.** The App Store can show which accessibility features an app supports. The labels are voluntary now, but Apple says that "over time, you'll be required" to share them. To claim one, people must complete all the app's common tasks with that feature. [Read] https://developer.apple.com/help/app-store-connect/manage-app-accessibility/overview-of-accessibility-nutrition-labels/

**Reduced Motion.** Apple says to change or disable parallax, spinning and depth effects. Motion that carries meaning should become a fade, highlight or colour change, not vanish. [Read] https://developer.apple.com/help/app-store-connect/manage-app-accessibility/reduced-motion-evaluation-criteria/

**Applied to this design** [Inference, using the tools read above]

| Part | Make it accessible by |
|---|---|
| Globe | A label with the totals; a VoiceOver rotor by continent and visited country; the Places list as the full equal route. Uncoloured or far-side countries reached by search |
| Continent colours | Colour plus a tick, pattern or label. Seven flat colours will not all be distinct to colour-blind people |
| Dragging the plus | The search field does the same job. Announce the place name as the pin moves |
| Sticker peel | A "Place sticker" button and VoiceOver action |
| Sticker flip | A "Show dates and cities" action; read the back as text |
| Booklet | Previous and next page buttons; fade instead of curl with Reduce Motion |
| Year wheel | An adjustable control: swipe up or down for each year, then speak the year and the new countries |
| Glass | Solid backgrounds with Reduce Transparency; test labels over ice and desert |

- `accessibilityChildren` (iOS 15) supplies invisible stand-in elements for drawn content. [Read] https://developer.apple.com/documentation/swiftui/view/accessibilitychildren(children:).md
- `Canvas` "doesn't offer interactivity or accessibility for individual elements", so drawn stickers need this. [Read] https://developer.apple.com/documentation/swiftui/canvas.md

---

## Recommended stack

| Part of the app | Use | Licence or cost | Minimum iOS | Risk |
|---|---|---|---|---|
| App and screens | SwiftUI, Swift 6.4, Xcode 27 | Free | 26 | Low |
| Globe | RealityKit with own shaders | Free | 18 (26 for instanced pins) | **High until tested** |
| Earth picture | NASA Blue Marble | Free; credit NASA Earth Observatory | – | Medium: soft when close |
| Streets | MapKit | Free with membership (Apple staff, 2020) | 17 | Low |
| Fallback engine | Mapbox 11.37 | Free to 25,000 users a month, then $4 per 1,000 | 14 | Terms, telemetry, logo |
| Country and state shapes | Natural Earth 1:50m and 1:10m | Public domain | – | Disputed borders |
| City names | GeoNames, bundled | CC BY 4.0; credit required | – | File sizes unconfirmed |
| Pin to country | turf-swift plus own nearest-city search | ISC | 11 | Low; coasts need care |
| Storage | SwiftData | Free | 17 [Memory] | Medium: sync limits |
| Sync | The person's own iCloud | Included in membership | 17 [Memory] | Medium: duplicates, fixed schema |
| Sticker peel and gloss | Own Metal shaders; ideas from Sticker Forge and ShaderKit | MIT | 17 | **High until tested** |
| Haptics and sound | Core Haptics, AHAP, own recordings | Free | 13 [Memory] | Low |
| Booklet | UIPageViewController | Free | 5 | Medium: joining it to stickers |
| Tilt | Core Motion | Free | 4 | Low |
| Controls | Liquid Glass | Free | 26 | Low |
| Poster | ImageRenderer and ShareLink, own drawing | Free | 16 | Low |
| Tests | swift-snapshot-testing, not for globe or shaders | MIT | – | Low |
| Agent tools | Apple's Xcode MCP server; XcodeBuildMCP if needed | Free; MIT | – | New and changing |

**Total:** $99 a year, plus Apple's 15% or 30% of sales.

---

## What must be tested on a real iPhone first

Pass marks are my proposals. Do tests 1 to 3 before designing further screens.

1. **Globe smoothness and heat.** All countries and states coloured, 300 pins, glass tab bar on top. Pass: no visible stutter on the oldest supported phone, and no heat warning after 10 minutes of spinning.
2. **Globe looks up close.** Zoom to France, Japan, the Maldives and Illinois. Pass: the owner accepts the sharpness. If not, add finer pictures or try Mapbox.
3. **Sticker peel.** Grab, curl, release halfway, pull free, place. Pass: it follows the finger with no lag, and the haptics feel tied to the movement.
4. **Globe to streets.** Fly in and fade to MapKit, then return. Pass: it feels deliberate and never flashes blank.
5. **Half-day MapKit check.** Draw filled countries on Apple's satellite globe. If they look right, that is a cheap second fallback with streets in the same pinch.
6. **Plus-button drag.** Does the loupe name the right place on borders, coasts and small islands?
7. **Booklet.** Curl pages carrying about 60 stickers.
8. **Flight mode on first launch.** Everything except streets should work.
9. **iCloud on two phones.** Add the same country on both while offline, then reconnect.
10. **VoiceOver end to end.** Add a country, place its sticker and read its dates without looking.

---

## Risks and unknowns

**Biggest risks**

1. **The custom globe is the most work and the least proven.** Preparing clean country shapes on a sphere is fiddly: the date line, Antarctica, holes and shared borders.
2. **Expectation of street zoom.** The owner asked about it. The two-step version must be shown early and agreed.
3. **The peel** relies on feel, which an AI agent cannot test.
4. **Border choices** can offend buyers and change totals.
5. **iCloud schema is permanent** once live.
6. **iPhone Duo** changes tab bar position and page shape. Test in Apple's simulator for it.

**Not verified**

- GeoNames file counts and sizes (server refuses automated readers).
- StickerLab's licence; today's licence recheck for UnveilKit and Vortex (GitHub reading limit).
- Whether MapKit draws filled countries on its globe in iOS 27.
- Any Apple statement on native MapKit cost newer than January 2020.
- Full text of Mapbox's Product Terms: I have clause extracts, not a lawyer's reading.
- Which features a free Apple Account lacks.
- A formal list of iPhones that run iOS 26 and iOS 27.
- Natural Earth 1:110m coverage and sizes.
- RealityKit speed with this scene. No published measurement found, and none searched for in depth.
- MapKit's rules on using its pictures in shared images. Avoid the question by never putting MapKit in the poster.
- Current WidgetKit rules.

**Instructions found in pages:** none aimed at me. A forum thread promotes an unofficial project to run Xcode 27 on Intel Macs by altering Xcode. Do not use it.

---

## Sources

All read on 25 December 2026. "Copy" is the date of the stored copy the reader served.

| Page | Address | How read | Copy |
|---|---|---|---|
| Mapbox pricing | https://www.mapbox.com/pricing | Extract | 25 Dec |
| Mapbox Terms of Service | https://www.mapbox.com/legal/tos | Extract | 25 Dec |
| Mapbox Product Terms, landing page | https://www.mapbox.com/legal/product-terms | Extract | 24 Dec |
| Mapbox Product Terms, 20 October 2026 (PDF) | https://cdn.prod.website-files.com/609ed46055e27a02ffc0749b/6ad79764a359d21b46049ea4_Mapbox%20Product%20Terms%20(October%2020%2C%202026).pdf | Extracts, three requests | 25 Dec |
| Mapbox public use (no relevant content) | https://www.mapbox.com/legal/public-use | Extract | 25 Dec |
| Mapbox iOS guide | https://docs.mapbox.com/ios/maps/guides.md | Extract | Not shown |
| Mapbox iOS pricing guide | https://docs.mapbox.com/ios/maps/guides/pricing/ | Extract | 25 Dec |
| Mapbox projections | https://docs.mapbox.com/ios/maps/guides/projections.md | Extract | 15 Dec |
| Mapbox style layers | https://docs.mapbox.com/ios/maps/guides/add-your-data/style-layers.md | Extract | 9 Nov |
| Mapbox offline concepts | https://docs.mapbox.com/ios/maps/guides/offline/concepts.md | Extract | 24 Dec |
| Mapbox feature state example | https://docs.mapbox.com/ios/maps/examples/feature-state/ | Extract | 2 Dec |
| Mapbox attribution | https://docs.mapbox.com/help/dive-deeper/attribution/ | Extract | 25 Dec |
| Mapbox iOS releases | https://github.com/mapbox/mapbox-maps-ios/releases | Extract | 12 Dec |
| pilgrim-ios pull request 92 | https://github.com/walktalkmeditate/pilgrim-ios/pull/92 | Extract | 8 Oct |
| MapLibre 7.2.0 pull request | https://github.com/maplibre/maplibre-native/pull/5303 | Extract | Not shown |
| MapLibre releases (old copy) | https://github.com/maplibre/maplibre-native/releases | Extract | 8 Oct |
| MapLibre newsletter, November | https://maplibre.org/news/2026-12-03-maplibre-newsletter-november-2026/ | Extract | 25 Dec |
| MapKit pricing thread | https://developer.apple.com/forums/thread/127493 | Extract | 26 Oct |
| Apple Maps on the web | https://developer.apple.com/maps/web/ | Extract | 27 Oct |
| MapKit globe thread | https://developer.apple.com/forums/thread/823043 | Extract | Unknown |
| MapPolygon | https://developer.apple.com/documentation/mapkit/mappolygon.md | Full | 14 Dec |
| RealityView | https://developer.apple.com/documentation/realitykit/realityview.md | Full | 14 Dec |
| CustomMaterial | https://developer.apple.com/documentation/realitykit/custommaterial.md | Full | 19 Nov |
| Materials, textures and shaders | https://developer.apple.com/documentation/realitykit/scene-content-materials-and-shaders.md | Full | 20 Nov |
| TextureResource replace | https://developer.apple.com/documentation/realitykit/textureresource/replace(using:options:).md | Full | 3 Nov |
| MeshInstancesComponent | https://developer.apple.com/documentation/realitykit/meshinstancescomponent.md | Full | 24 Dec |
| RealityRenderer | https://developer.apple.com/documentation/realitykit/realityrenderer.md | Full | 14 Dec |
| AccessibilityComponent | https://developer.apple.com/documentation/realitykit/accessibilitycomponent.md | Full | 10 Nov |
| Accessibility of RealityKit apps | https://developer.apple.com/documentation/realitykit/improving-the-accessibility-of-realitykit-apps.md | Full | 18 Oct |
| What's new in RealityKit, WWDC25 | https://developer.apple.com/videos/play/wwdc2025/287/ | Extract | 8 Dec |
| NASA Blue Marble Next Generation | https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/ | Extract | 21 Dec |
| Natural Earth terms | https://www.naturalearthdata.com/about/terms-of-use/ | Extract | 25 Dec |
| Natural Earth disputed boundaries | https://www.naturalearthdata.com/about/disputed-boundaries-policy/ | Extract | 25 Dec |
| Natural Earth 1:10m | https://www.naturalearthdata.com/downloads/10m-cultural-vectors/ | Extract | 25 Dec |
| Natural Earth 1:50m | https://www.naturalearthdata.com/downloads/50m-cultural-vectors/ | Extract | 25 Dec |
| Natural Earth 1:50m states | https://www.naturalearthdata.com/downloads/50m-cultural-vectors/50m-admin-1-states-provinces/ | Extract | 25 Dec |
| GeoNames export | http://www.geonames.org/export/ | Extract | 25 Dec |
| About GeoNames | https://www.geonames.org/about.html | Extract | 25 Dec |
| mkrou/geonames library | https://pkg.go.dev/github.com/mkrou/geonames | Extract, third party | 14 Oct |
| turf-swift | https://github.com/mapbox/turf-swift | Extract | 29 Nov |
| SwiftData sync | https://developer.apple.com/documentation/swiftdata/syncing-model-data-across-a-persons-devices.md | Full | 25 Dec |
| What's new in SwiftData, WWDC26 | https://developer.apple.com/videos/play/wwdc2026/274/ | Extract | 18 Dec |
| CloudKit overview | https://developer.apple.com/icloud/cloudkit/ | Extract | 21 Dec |
| App privacy details | https://developer.apple.com/app-store/app-privacy-details/ | Extract | 25 Dec |
| colorEffect | https://developer.apple.com/documentation/swiftui/view/coloreffect(_:isenabled:).md | Full | 6 Nov |
| layerEffect | https://developer.apple.com/documentation/swiftui/view/layereffect(_:maxsampleoffset:isenabled:).md | Full | 30 Nov |
| Advanced graphics effects, WWDC26 | https://developer.apple.com/videos/play/wwdc2026/322/ | Extract | 10 Dec |
| Core Haptics | https://developer.apple.com/documentation/corehaptics.md | Full | 20 Dec |
| AHAP files | https://developer.apple.com/documentation/corehaptics/representing-haptic-patterns-in-ahap-files.md | Full | 23 Dec |
| UIPageViewController | https://developer.apple.com/documentation/uikit/uipageviewcontroller.md | Full | 1 Dec |
| CMMotionManager | https://developer.apple.com/documentation/coremotion/cmmotionmanager.md | Full | 6 Dec |
| Sticker Forge | https://github.com/CatsJuice/sticker-forge | Extract | 28 Oct |
| ShaderKit | https://github.com/jamesrochabrun/ShaderKit | Extract | 9 Oct |
| swift-snapshot-testing | https://github.com/pointfreeco/swift-snapshot-testing | Extract | 3 Dec |
| glassEffect | https://developer.apple.com/documentation/swiftui/view/glasseffect(_:in:).md | Full | 21 Dec |
| iOS usage figures | https://developer.apple.com/support/app-store/ | Extract | 24 Dec |
| Prepare for iPhone Duo | https://developer.apple.com/iphone-duo/prepare/ | Extract | 23 Dec |
| iOS 26 iPhone guide (menu only) | https://support.apple.com/en-gb/guide/iphone/iphe3fa5df43/26/ios/26 | Partial | 15 Dec |
| ImageRenderer | https://developer.apple.com/documentation/swiftui/imagerenderer.md | Full | 25 Nov |
| ShareLink | https://developer.apple.com/documentation/swiftui/sharelink.md | Full | 8 Dec |
| Xcode system requirements | https://developer.apple.com/xcode/system-requirements/ | Extract | 25 Dec |
| Xcode 27 release notes | https://developer.apple.com/documentation/xcode-release-notes/xcode-27-release-notes.md | Agent, simulator and Intel parts | 21 Dec |
| Xcode 27 on Intel thread | https://developer.apple.com/forums/thread/829619 | Extract | Unknown |
| External agents and Xcode | https://developer.apple.com/documentation/xcode/giving-external-agents-access-to-xcode.md | Full | 20 Dec |
| Extending agents | https://developer.apple.com/documentation/xcode/extending-and-customizing-agents.md | Full | 20 Dec |
| XcodeBuildMCP | https://github.com/getsentry/XcodeBuildMCP | Extract | 22 Dec |
| Metal apps in Simulator | https://developer.apple.com/documentation/metal/developing-metal-apps-that-run-in-simulator.md | Full | 13 Nov |
| Upload requirements | https://developer.apple.com/support/upcoming-requirements/ | Extract | 25 Dec |
| Macs that run Tahoe | https://support.apple.com/en-us/122867 | Extract | 20 Dec |
| Free and paid accounts | https://developer.apple.com/support/compare-memberships/ | Extract | 25 Dec |
| Membership details | https://developer.apple.com/programs/whats-included/ | Extract | Unknown |
| Supported capabilities (table marks missing) | https://developer.apple.com/help/account/reference/supported-capabilities-ios/ | Partial | 25 Dec |
| Accessibility guidelines | https://developer.apple.com/design/human-interface-guidelines/accessibility.md | Full | 25 Dec |
| Accessibility labels | https://developer.apple.com/help/app-store-connect/manage-app-accessibility/overview-of-accessibility-nutrition-labels/ | Partial | 22 Dec |
| VoiceOver criteria | https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/ | Partial | 17 Dec |
| Reduced Motion criteria | https://developer.apple.com/help/app-store-connect/manage-app-accessibility/reduced-motion-evaluation-criteria/ | Partial | 21 Dec |
| accessibilityChildren | https://developer.apple.com/documentation/swiftui/view/accessibilitychildren(children:).md | Full | 14 Nov |
| Canvas | https://developer.apple.com/documentation/swiftui/canvas.md | Full | 27 Nov |

**Wanted but not read:** GeoNames download list and readme (site refuses automated readers); StickerLab, UnveilKit and Vortex pages (reading limit on GitHub); Apple's membership enrolment page (error); Apple's Simulator versus device page (error); iOS 27 compatible iPhones (list missing from the copy).
