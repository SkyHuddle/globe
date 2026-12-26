# 02. Globe, map zoom and Liquid Glass: technology findings

Research date: 24 December 2026. Planning only; nothing was built or run.

**How to read the evidence tags**

- **[Read]** I opened the page. Most pages came through a fetch tool that serves a recent stored copy and often returns an extract, not the whole page. The copy's date is in the Sources table where the tool gave one.
- **[Read, forum]** A post on Apple's developer forum. Replies by Apple staff are marked. Posts by outside developers are reports, not specification.
- **[Press]** A news or analytics site, not a primary source.
- **[Inference]** My own reasoning from the facts cited.
- **[Memory]** From general knowledge, not checked today. Do not treat as fact.
- **[Unread]** I wanted the page but did not get it.

**Gap to know about first:** the shared web-fetch budget ran out before I finished. Pages lost to that are listed under "Risks and unknowns". No device testing was possible, so nothing here about frame rate or appearance has been measured.

---

## Findings

### 0. Platform baseline

- **Shipping OS:** iOS 27 is current. Apple's update page lists iOS 27.3.1 as the newest version. [Read] https://support.apple.com/en-us/149076
- **SDK:** the iOS 27 SDK ships with Xcode 27. [Read] https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27-release-notes.md
- **Store rule:** since 28 April 2026, uploads must be built with Xcode 26 and an iOS 26 SDK or later. [Read] https://developer.apple.com/support/upcoming-requirements/ No date for a compulsory iOS 27 SDK had been announced when an Apple engineer answered on the forum. [Read, forum, Apple staff] https://developer.apple.com/forums/thread/832543
- **WWDC 2025, MapKit:** new geocoding requests, address objects and cycling directions. Nothing about the globe or styling. [Read] https://developer.apple.com/documentation/updates/mapkit.md
- **WWDC 2026, MapKit:** Apple's "MapKit updates" page has no June 2026 entry, and the iOS 27 release notes have no MapKit section (I searched the full text). So I found no new MapKit styling or globe API in iOS 27. [Read; the conclusion is an inference from absence]
- **WWDC 2026, Apple's own Maps app:** AI-enhanced Flyover for "select cities". The article does not say developers get it. [Press] https://9to5mac.com/2026/06/09/heres-everything-new-for-apple-maps-in-ios-27/

### 1. Apple MapKit

**Globe**

- MapKit has no switch called "globe". It depends on the map style plus "realistic" elevation. [Read] https://developer.apple.com/documentation/mapkit/mapstyle.md
- **Satellite styles (`.hybrid`, probably also `.imagery`) with realistic elevation do become a globe. The drawn `.standard` style reportedly does not.** A developer on iOS 26.5 beta 2 reports that `.standard(elevation: .realistic)` always falls back to a flat map at globe scale while `.hybrid` stays 3D. [Read, forum] https://developer.apple.com/forums/thread/823043 An older post reports the same on iOS 17. [Read, forum] https://developer.apple.com/forums/thread/760542
- An Apple engineer later pointed to that first thread as a known zoom-level issue. [Read, forum, Apple staff] https://developer.apple.com/forums/thread/835549
- I found no evidence that this was fixed in iOS 27, and none that it was not. **Must be tested on a device.**
- Another developer reported a flat map on an iPhone in mainland China where the simulator showed a globe. [Read, forum] https://developer.apple.com/forums/thread/756976
- Apple says the interactive globe needs an A12 chip or later. [Read] https://www.apple.com/maps/ Realistic elevation in MapKit has the same floor. [Read] https://developer.apple.com/videos/play/wwdc2022/10035/

**Look and styling**

- The whole public styling surface is: three styles (standard, imagery, hybrid), elevation (flat or realistic), emphasis (default or muted), point-of-interest filter, and traffic on or off. [Read] https://developer.apple.com/documentation/mapkit/mapstyle.md and https://developer.apple.com/documentation/mapkit/mkstandardmapconfiguration.md
- The map can also follow dark mode. Apple's page mentions dark-mode city maps. [Read] https://www.apple.com/maps/
- There is no documented way to recolour roads, water or buildings, to light windows, or to change stars, atmosphere, clouds or night lights. So the mockups' custom look **cannot** be reproduced; you get Apple's dark look or nothing. [Inference from the API list]
- Partial lever: overlays can use blend modes to tint the map beneath. [Read] https://developer.apple.com/videos/play/wwdc2022/10035/

**3D cities**

- Apple's iOS 27 availability page lists 40 entries for the "Detailed City Experience": Amsterdam, Atlanta, Barcelona, Berlin, Boston, **Chicago**, Copenhagen, Dallas, Detroit, Hamburg, Houston, Kansas City (KS), Kansas City (MO), Las Vegas, Lisbon, London, Los Angeles, Madrid, Melbourne, Miami, Milan, Monaco, Montréal, Munich, Naples, New Orleans, New York, Paris, Philadelphia, Rome, San Diego, San Francisco Bay Area, Seattle, Singapore, Stockholm, Sydney, Toronto, Vancouver, Washington DC, Windsor. [Read] https://www.apple.com/ios/feature-availability/
- No city in Asia except Singapore, and none in Africa, South America or the Middle East. A travel app would show its best view in only some of a user's cities. [Inference]
- Where the city experience is missing, the map falls back to a flat presentation. [Read] https://developer.apple.com/videos/play/wwdc2022/10035/

**Camera**

- SwiftUI's `MapCamera` sets centre, distance, heading and pitch, and the map position can be bound and animated. [Read] https://developer.apple.com/videos/play/wwdc2023/10043/
- `mapCameraKeyframeAnimator(trigger:keyframes:)` exists for scripted camera moves. [Search result title only; page unread] https://developer.apple.com/documentation/swiftui/view/mapcamerakeyframeanimator(trigger:keyframes:)

**Photo pins at scale**

- SwiftUI `Map` has no clustering. The answer on Apple's forum is to use `MKMapView` (UIKit), which has it, or to write your own clustering per zoom level. [Read, forum; the reply reads as Apple staff but the extract did not label it] https://developer.apple.com/forums/thread/787802
- One developer saw heavy CPU use and dropped frames in SwiftUI `Map` when one selected pin changed, because all 30 to 100 annotations reloaded. October 2023, no fix posted. [Read, forum] https://developer.apple.com/forums/thread/740509
- I found no published Apple limit on annotation count. [Unverified]

**Highlighting visited countries and states**

- `MapPolygon`/`MKPolygon` overlays are supported. [Read] https://developer.apple.com/videos/play/wwdc2023/10043/
- **Trap:** overlays added at the default level force a realistic map flat. In May 2026 an Apple engineer confirmed the fix: add them at the `.aboveRoads` level, and MapKit drapes them over 3D terrain. The developer confirmed that it worked for polylines. [Read, forum, Apple staff] https://developer.apple.com/forums/thread/825523 This softens the 2022 WWDC statement that ordinary overlays always flatten the map.
- Whether filled country polygons survive on the *globe* is untested. An older thread title reports polygons replicated at the poles in flyover mode on iOS 16. [Search result title only] https://developer.apple.com/forums/thread/722753

**Heat and speed**

- A developer reports lag and rapid heating on an iPhone 17 Pro Max with realistic elevation in dense 3D areas. Apple's engineer replied that the engine must stream and render thousands of building polygons. That was a driving case, not a browsing one. [Read, forum, Apple staff] https://developer.apple.com/forums/thread/835549

**Offline**

- I did not verify any MapKit API for downloading areas for offline use, and I know of none. [Memory] The licence bars pre-fetching and storing map data (below), so plan for "no offline map".

**Cost**

- I did not find a published price for native MapKit. It is generally understood to be free with developer membership. [Memory; the two forum threads that discuss it are unread] Apple reserves the right to limit the number of transactions or revoke access at any time. [Read] Licence, Attachment 6.

**Terms that matter** (Apple Developer Program License Agreement, Attachment 6) [Read in full text] https://developer.apple.com/support/terms/apple-developer-program-license-agreement/

- Map Data "may not be cached, pre-fetched, or stored" except on a temporary and limited basis.
- It may not be used "as part of any secondary or derived database".
- Map Data shown on a map must be shown on an Apple map, and results may not be surfaced without the matching Apple map.
- You may not charge "solely for access to or use of" Apple Maps, or hide or alter the Apple logo and legal link.
- **Consequence:** if the app uses Mapbox, it cannot place Apple search results on that map. Even with MapKit, permanently saving place names fetched from Apple is legally doubtful, and that is the core of this app. Apple does offer a persistent place identifier (June 2024) for tracking a place over time. [Read] https://developer.apple.com/documentation/updates/mapkit.md Whether saving names is allowed needs a lawyer's or Apple's answer. [Inference]

### 2. Mapbox Maps SDK for iOS

**Status**

- Current version 11.37 (docs say 11.37.1; the release list showed 11.37.0 dated 11 December). Minimum iOS 14. [Read] https://docs.mapbox.com/ios/maps/guides.md and https://github.com/mapbox/mapbox-maps-ios/releases
- The release notes I saw do not mention Liquid Glass or iOS 27, and list Xcode 26.5 as the compatible version. [Read] Check before building with Xcode 27.

**Globe**

- The globe is the default projection in the Standard style. As you zoom in, it turns into the flat (Mercator) map by itself. [Read] https://docs.mapbox.com/ios/maps/guides/projections.md
- The change happens around zoom 6. Version 11.37.0 fixed symbol, circle and heatmap layers flickering at that point. [Read] https://github.com/mapbox/mapbox-maps-ios/releases So **Mapbox does the globe-to-city handoff inside one engine**, with rough edges still being fixed this month.

**Atmosphere and stars**

- Documented and settable on iOS: atmosphere colour, upper-atmosphere colour, horizon blend, space colour and star intensity (default 0.35, fading to 0 by zoom 6). [Read] https://docs.mapbox.com/style-spec/reference/fog/
- I found no built-in night side, city lights or clouds. [Inference from the docs read]

**City view**

- The Standard style has light presets dawn, day, dusk and night, plus 3D buildings, landmarks, facades and trees, each switchable. [Read] https://docs.mapbox.com/map-styles/standard/guides
- Colours can be overridden for land, water, green space, roads, buildings and labels. A custom lookup-table theme recolours everything. [Read] https://docs.mapbox.com/map-styles/standard/api/
- Since 11.37 there are colour controls for landmark roofs, walls and **windows**. They apply to landmark models; I found no "lit windows" control for ordinary buildings. [Read]
- "Standard Satellite" uses imagery as the base with the same lighting and 3D features. [Read] https://docs.mapbox.com/map-styles/standard/guides

**Your own graphics inside the map**

- Custom Metal layers are supported. Mapbox's example includes globe shaders and an arc of points from Berlin to Tokyo. [Read] https://docs.mapbox.com/ios/maps/examples/custom-layer.md This is a route to clouds and a day/night line. [Inference]
- Custom raster sources are listed among the iOS examples. [Listed in docs index; example page unread] https://docs.mapbox.com/ios/maps/llms.txt This is a route to a NASA night-lights skin at far zoom. [Inference]

**Photo pins**

- View annotations (real SwiftUI views) work well "generally below 100", with poor performance above 250 when overlap is allowed. They have no built-in clustering. [Read] https://docs.mapbox.com/ios/maps/guides/add-your-data/view-annotations.md
- Clustering exists for annotation and symbol layers, with SwiftUI and UIKit examples. [Listed in docs index; example pages unread]
- So: draw the 1,284 pins as clustered image symbols, and use a real SwiftUI view only for the selected pin and a few others. [Inference]

**Animation and SwiftUI**

- Fly-to, custom camera animators and a rotating-globe example exist. [Listed in docs index; rotating-globe page read]
- SwiftUI is supported but not complete. Custom camera animations are marked in progress, and `MapReader` gives access to the underlying map. [Read] https://docs.mapbox.com/ios/maps/guides/swift-ui.md

**Offline**

- Supported, with at most 750 unique tile packs in total. Map data may not be bundled in the app. [Read] https://docs.mapbox.com/ios/maps/guides/offline/concepts.md

**Pricing** (page copy dated 24 December 2026) [Read] https://www.mapbox.com/pricing

| Monthly active users (mobile) | Price per 1,000 |
|---|---|
| Up to 25,000 | Free |
| 25,001 to 125,000 | $4.00 |
| 125,001 to 250,000 | $3.20 |
| 250,001 to 1,250,000 | $2.40 |
| Above | Contact sales |

- A user counts once they view a map. Deleting and reinstalling counts again. Vector and raster tile use inside the app is included. [Read] https://docs.mapbox.com/ios/maps/guides/pricing/
- **Separate trap, place names:** results you intend to keep need Permanent Geocoding, at $5.00 per 1,000 with no free tier. [Read] pricing page. For the mockup user with 1,284 places, one lookup each costs about **$6.42 per user**. For 147 cities only, about $0.74. [Calculated] Find countries and states on the device from bundled border data, and do not geocode every photo.

**Terms**

- The Mapbox wordmark and attribution must stay visible and legible. They can be moved. If you hide the attribution button, you must provide your own telemetry opt-out. [Read] https://docs.mapbox.com/ios/maps/guides.md
- So Mapbox collects telemetry unless a user opts out. That needs disclosure in an app built on private photo locations. [Inference]
- The general terms page did not cover storage or tracing rules in the extract I got; the product terms are unread. https://www.mapbox.com/legal/tos

### 3. Other candidates

**Google**

- *Maps 3D SDK for iOS* reached general availability as 1.0.0 on 14 October 2026, with SwiftUI view markers. [Read] https://developers.google.com/maps/documentation/maps-3d/ios-sdk/release-notes
- Its modes are roadmap, satellite (photorealistic) and hybrid. Roadmap was still marked experimental in the copy I read. [Read] https://developers.google.com/maps/documentation/maps-3d/ios-sdk/map-modes?hl=en
- Price: "Immersive Maps – Per User" is free to 5,000 a month, then $7.00 per 1,000 up to 100,000. A per-map-load version also exists, and I did not confirm which applies when. [Read] https://developers.google.com/maps/billing-and-pricing/pricing and https://developers.google.com/maps/billing-and-pricing/sku-details/maps
- Fit: real daytime photography of cities, not a stylised night city. I found no night lighting option. Wrong look for these mockups. [Inference]
- The ordinary Maps SDK for iOS has an unlimited free allowance. [Read] pricing page. I did not verify a globe view in it.

**MapLibre Native** (open source, no licence fee)

- **Globe on iOS is pre-release only.** A pre-release with globe rendering is dated 19 October 2026. [Read] https://github.com/maplibre/maplibre-gl-native-distribution/releases/tag/2026.10.19-globe
- The change is about 30,000 lines, and the project said that it "will probably take a while until it lands". [Read] https://maplibre.org/news/2026-09-02-maplibre-newsletter-august-2026/
- Stable MapLibre iOS 7.1.0 was announced in the November newsletter, which has no globe news for Native. [Read] https://maplibre.org/news/2026-12-03-maplibre-newsletter-november-2026/
- Tiles must be hosted. MapTiler and Stadia prices are **unverified** (both pricing pages unread).
- Fit: the best escape route from Mapbox pricing later. Too early for launch. [Inference]

**ImmersiveMap** (Swift and Metal map engine, MIT licence)

- Globe, flat map, 3D buildings and SwiftUI pins in one engine, iOS 18 and later. Version 0.13.0, 1 December 2026, one maintainer, still making breaking changes. [Read] https://swiftpackageregistry.com/artembobkin/ImmersiveMap
- Useful as a study reference. Too risky as a foundation. [Inference]

**Cesium, ArcGIS:** not pursued. Nothing in the search suggested a better consumer iPhone fit.

### 4. A globe the app renders itself

**Which Apple framework**

- **SceneKit is soft-deprecated.** Existing apps keep working, but Apple says that new features and general bug fixes are unlikely, and recommends RealityKit for long-term projects. [Read] https://developer.apple.com/documentation/realitykit/bringing-your-scenekit-projects-to-realitykit.md
- RealityKit is the default recommendation. Metal gives full control over clouds, atmosphere glow and the day/night line, at higher effort. [Inference]

**Imagery**

| Need | Source | Detail | Terms |
|---|---|---|---|
| Daytime Earth | NASA Blue Marble Next Generation | 500 m per pixel, 12 monthly versions, clouds removed | Credit "NASA Earth Observatory" [Read] https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/ |
| Night lights | NASA Earth at Night (2012, 2016) | 3600×1800 up to 86400×43200, JPEG and GeoTIFF | No terms on the page itself [Read] https://science.nasa.gov/earth/earth-observatory/earth-at-night/maps |
| Clouds | Not confirmed | Blue Marble Next Generation is cloud-free | **Open item.** A painted or generated cloud layer avoids the question [Inference] |
| Borders | Natural Earth | Countries and states | Public domain, commercial use allowed, no credit needed [Read] https://www.naturalearthdata.com/about/terms-of-use/ |

- NASA's general policy: content is generally not under US copyright, NASA should be acknowledged, commercial use must not imply endorsement, and third-party material is excluded. It permits commercial use with conditions; it is not a formal licence. [Read] https://www.nasa.gov/nasa-brand-center/images-and-media/ Check the credit line of each file used.
- At 500 m per pixel the imagery holds for the whole globe and a country, then turns soft at state and city level. That is where a map engine must take over. [Inference]

**Handing off from a custom globe to a map SDK**

- I found **no published engineering account** of a shipping app doing this without a visible seam. Treat claims that it is routine with caution. [Search result; absence is not proof]
- What makes it hard: two cameras must match exactly in position, field of view and tilt; the flat map's shape differs from the sphere's until fairly high zoom; pins must exist in both; tiles must be loaded before the swap; and a user can pinch back and forth across the boundary. [Inference]
- Realistic version: a **scripted** flight hides the swap behind cloud, motion or a cross-fade. A **free pinch** through the boundary with no seam is much harder. [Inference]
- Better alternative: draw the custom look *inside* the map engine with Mapbox raster and Metal layers. The camera, pins and gestures are then shared, and there is no handoff. [Inference, and the main thing to prove]

### 5. Liquid Glass

**APIs**

- `glassEffect(_:in:)` with `.regular` or `.clear`, `.tint()` and `.interactive()`; `GlassEffectContainer`; `glassEffectID` for morphing; `glassEffectUnion`. [Read] https://developer.apple.com/documentation/swiftui/applying-liquid-glass-to-custom-views.md
- Buttons: `.glass` and `.glassProminent` styles, with clear variants in UIKit. [Read] https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass.md
- Tab bar: floats as glass automatically; `tabBarMinimizeBehavior(.onScrollDown)` shrinks it; `Tab(role: .search)` separates one tab at the trailing end. [Read, same page] Minimising follows scrolling, so it may not trigger from panning a map. [Inference]
- `tabViewBottomAccessory` exists for a bar above the tab bar. [Search result title only; page unread]
- **New in iOS 27:** `Tab(role: .prominent)` sets one tab apart at the bottom trailing edge, which is close to the mockup's separate round button. [Read] https://developer.apple.com/videos/play/wwdc2026/269/ The mockup's plus is an action rather than a tab, and iOS 26 needs a custom version. [Inference]

**Versions**

- These APIs arrived with iOS 26. [Consistent with Apple's WWDC 2025 pages, though I did not capture an availability table]
- Apps built with the iOS 27 SDK can no longer opt out of the new design. [Read, forum, Apple staff] https://developer.apple.com/forums/thread/832543
- iOS 27 refined the material and added a system slider for its look, so users can change how your glass appears. [Read] https://support.apple.com/en-us/149076

**Apple's design guidance** [Read] https://developer.apple.com/design/human-interface-guidelines/materials.md and https://developer.apple.com/videos/play/wwdc2025/219/

- Glass is for the controls and navigation layer. "Don't use Liquid Glass in the content layer." Use it sparingly, and never glass on glass.
- *Regular* adapts and works over anything. *Clear* is for visually rich backgrounds with bold content above, and needs dimming of about 35% over bright content. Do not mix the two.
- Tint only primary actions.
- **Applied to the mockups:** tab bar, search, filter and plus are right for glass, with orange tint on the plus only. The "1 year ago today" card, stats row, place card and photo pins are *content*: use standard materials or solid surfaces. [Inference]

**Over a moving map**

- Too many glass effects or containers degrade performance; group them and limit how many are on screen. [Read] custom views page
- I found no measurements of glass over a live map. The glass must be recomputed as the map moves, on top of a 3D scene already using the GPU, so expect this to be the tightest performance point. [Inference; must be measured]
- A dark night map suits glass better than a bright one: small bars flip light or dark with what is beneath, and flicker is less likely when the background stays dark. [Inference]

**Who can run it**

| Measure | iOS 26 or later | Source |
|---|---|---|
| Apple, 7 June 2026, all iPhones | 79% on iOS 26 | [Read] https://developer.apple.com/support/app-store/ |
| Apple, 7 June 2026, iPhones from the last four years | 86% on iOS 26 | Same |
| TelemetryDeck, end November 2026 | about 93% (iOS 27 60.67%, iOS 26 32.18%, iOS 18 5.43%) | [Press] https://telemetrydeck.com/survey/apple/iOS/majorSystemVersions/ |

- Apple has not published an iOS 27 figure on that page yet. TelemetryDeck's sample includes iPads and leans to American, European and small-developer apps, and its data may not be republished without permission, so keep it internal.
- **Minimum version recommendation: iOS 26.** It is the first with Liquid Glass and covers most users. Treat iOS 27 features as extras. [Inference]

---

## Options compared

Effort figures are my rough estimates for one or two experienced iOS engineers, map experience only, to launch quality. Costs cover map display only, not place lookup.

| | A. MapKit only | B. Mapbox only, custom-skinned | C. Custom globe plus map SDK |
|---|---|---|---|
| **"My world" globe** | Partial. Real satellite globe; look is Apple's. No control of clouds, glow, stars or lights. Whether its night side shows city lights is unverified | Good. Glow, stars and border colour are built in. Night lights and clouds must be added | Best possible. Everything as drawn |
| **State borders and visited highlights** | Possible; polygons on the globe untested | Strong. Boundaries are styled layers | Full control, all self-built |
| **"Chicago" night city** | Partial. Handsome dark 3D city in 40 listed places; cannot be restyled | Closest. Night preset, own colours, 3D buildings. Lit windows on ordinary buildings not confirmed | Same as whichever SDK sits underneath |
| **Continuous zoom** | One engine, but the drawn style reportedly goes flat at globe scale, so a satellite-to-drawn switch is needed | One engine, automatic change near zoom 6 | A handoff. Main risk |
| **1,284 photo pins** | UIKit clustering works; SwiftUI has none | Clustered symbol layers; real views under 100 | Built twice |
| **Offline** | Not available as far as I know | Yes, 750 tile-pack limit | Globe yes; map as per SDK |
| **Effort** | 4 to 8 weeks | 8 to 14 weeks | 16 to 28 weeks |
| **Cost at 10,000 MAU** | $0 | $0 | $0 with either SDK |
| **Cost at 100,000 MAU** | $0 | **$300 a month** | $0 with MapKit, $300 with Mapbox |
| **Main risk** | Looks like Apple Maps; no control if Apple changes it | Vendor pricing and lock-in; attribution; telemetry; skinning unproven | Visible seam; time; upkeep of graphics code |

Mapbox at 100,000: (100,000 − 25,000) ÷ 1,000 × $4.00 = $300. For comparison, Google's per-user 3D price gives $35 at 10,000 and $665 at 100,000.

**Honest verdict against the mockups**

- No off-the-shelf option gives the "My world" screen as drawn.
- The city screen is a stylised illustration. Mapbox can get near the mood; no SDK I checked will match it exactly, and quality will vary by city.
- At these user numbers, map display cost is small. **Place lookup is the cost to watch.**

---

## Recommendation for the globe prototype

**Prototype option B first: Mapbox, with a custom Earth skin drawn inside its engine.** It is the only option with a dark night city, a real globe and no handoff.

Build a small MapKit version beside it (a few days) as the yardstick. If MapKit already feels good enough, it is free. Go to option C only if B's globe fails on looks, and then hide the change with a scripted flight.

**What to build**

1. The globe with stars, glow, a night-lights image layer that fades out as you zoom in, and state borders.
2. Clouds and a day/night line as a Metal layer.
3. One continuous flight and one free pinch from the whole Earth to Chicago, using the night preset and brand colours.
4. 1,300 test photo pins, clustered, with the selected pin as a live view.
5. The glass tab bar, two round glass buttons and the plus button on top.

**What it must prove** (proposed pass marks, for the owner to agree)

| Question | Pass mark |
|---|---|
| Does the far view reach the mockup's quality? | Owner approves it side by side with the mockup |
| Is the zoom seamless? | No visible jump, flash or pin flicker from Earth to street, both ways, by free pinch |
| Is it smooth with pins and glass together? | Steady 60 fps on the oldest supported iPhone; near 120 on a current Pro |
| Does it stay cool? | 10 minutes of browsing with no heat warning or forced slowdown |
| Do lesser cities look acceptable? | Test Chicago, a mid-size US city, Tokyo, Cape Town and a small town |
| Is the glass readable? | Labels legible over the brightest city and over snow, also with Reduce Transparency on |
| Does it survive a bad connection? | The globe always draws from bundled images |

**Design now for a later change of engine:** keep pins, camera moves and highlights behind the app's own interface, so MapLibre or another engine can replace Mapbox.

---

## Risks and unknowns

**Biggest risks**

1. **The custom Earth skin inside Mapbox is unproven.** The building blocks are documented, but I found no example of the full effect.
2. **Performance of 3D map, photo pins and glass together** has not been measured by anyone I found.
3. **Place names.** Apple's terms restrict storing map data, and Mapbox charges about $5 per 1,000 for results you keep. The place-matching plan has to settle this before the map engine is final.
4. **City quality varies**, and users will visit places with plain or missing 3D data.
5. **Privacy.** Mapbox telemetry sits awkwardly with a private-photos promise unless disclosed and easy to switch off.
6. **Vendor dependence.** Prices and terms can change. MapLibre's globe is not stable yet.

**Not verified**

- Whether MapKit's standard style becomes a globe on iOS 27, and whether its satellite globe shows night lights.
- Native MapKit's price and request limits from an Apple statement (forum pages unread).
- Availability details for `tabViewBottomAccessory` and `mapCameraKeyframeAnimator` (pages unread).
- MapTiler and Stadia Maps prices (pages unread).
- Mapbox product terms on storage and mixing data; lit windows on ordinary buildings.
- A cloud image with confirmed commercial terms.
- An Apple forum thread titled "SpriteKit/RealityKit + SwiftUI Performance Regression on iOS 26" (unread), relevant if option C is chosen: https://developer.apple.com/forums/thread/804973
- Apple's SwiftUI updates page did not load as text.

**Process notes**

- The shared web-fetch budget ran out (400 an hour across all workers). I stopped fetching at that point.
- The fetch tool sometimes added its own advice beyond the page. I left that out.
- The full Apple licence text came from a direct read of the same public Apple page, because the fetch tool cuts long pages short. An older dated PDF of it is no longer at its address (404).
- No page tried to give me instructions.

---

## Sources

All read or searched on 24 December 2026. "Copy" is the date of the stored page the tool served; "n/k" means not stated.

| Address | Page | How | Copy |
|---|---|---|---|
| https://support.apple.com/en-us/149076 | About iOS 27 Updates | Read | 24 Dec 2026 |
| https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27-release-notes.md | iOS & iPadOS 27 Release Notes | Read, full text searched | 21 Dec 2026 |
| https://developer.apple.com/support/upcoming-requirements/ | Upcoming Requirements | Read | 23 Dec 2026 |
| https://developer.apple.com/support/app-store/ | App Store support (iOS usage) | Read | 24 Dec 2026 |
| https://developer.apple.com/documentation/updates/mapkit.md | MapKit updates | Read | 23 Dec 2026 |
| https://developer.apple.com/documentation/mapkit.md | MapKit | Read | 22 Nov 2026 |
| https://developer.apple.com/documentation/mapkit/mapstyle.md | MapStyle | Read | 15 Dec 2026 |
| https://developer.apple.com/documentation/mapkit/mkmapconfiguration.md | MKMapConfiguration | Read | n/k |
| https://developer.apple.com/documentation/mapkit/mkstandardmapconfiguration.md | MKStandardMapConfiguration | Read | 25 Nov 2026 |
| https://developer.apple.com/videos/play/wwdc2022/10035/ | What's new in MapKit, WWDC22 | Read (transcript extract) | 6 Dec 2026 |
| https://developer.apple.com/videos/play/wwdc2023/10043/ | Meet MapKit for SwiftUI, WWDC23 | Read (transcript extract) | 6 Dec 2026 |
| https://developer.apple.com/forums/thread/823043 | Standard style falls back to 2D in globe mode | Read | n/k |
| https://developer.apple.com/forums/thread/835549 | MapKit MapStyle (lag and heat) | Read | n/k |
| https://developer.apple.com/forums/thread/825523 | Realistic elevation and overlays | Read | 2 Oct 2026 |
| https://developer.apple.com/forums/thread/760542 | Standard style and globe view | Read | n/k |
| https://developer.apple.com/forums/thread/756976 | Globe on simulator, flat on iPhone | Read | n/k |
| https://developer.apple.com/forums/thread/719516 | Globe view in iOS 16 | Read | 25 Oct 2026 |
| https://developer.apple.com/forums/thread/787802 | Clustering on MapKit for SwiftUI | Read | n/k |
| https://developer.apple.com/forums/thread/740509 | Performance issues, MapKit for SwiftUI | Read | 29 Sep 2026 |
| https://developer.apple.com/forums/thread/722753 | Polygons replicated at poles | Search title only | |
| https://developer.apple.com/documentation/swiftui/view/mapcamerakeyframeanimator(trigger:keyframes:) | mapCameraKeyframeAnimator | Search title only | |
| https://www.apple.com/ios/feature-availability/ | iOS and iPadOS 27 Feature Availability | Read (first 100,000 characters) | 23 Dec 2026 |
| https://www.apple.com/maps/ | Apple Maps | Read | 18 Dec 2026 |
| https://developer.apple.com/support/terms/apple-developer-program-license-agreement/ | Developer Program License Agreement | Read directly, maps clauses | Live |
| https://9to5mac.com/2026/06/09/heres-everything-new-for-apple-maps-in-ios-27/ | Apple Maps in iOS 27 | Read, press | n/k |
| https://telemetrydeck.com/survey/apple/iOS/majorSystemVersions/ | iOS version survey | Read, third party | 23 Dec 2026 |
| https://www.mapbox.com/pricing | Mapbox pricing | Read | 24 Dec 2026 |
| https://docs.mapbox.com/ios/maps/guides/pricing/ | Maps SDK for iOS pricing | Read | 24 Dec 2026 |
| https://docs.mapbox.com/ios/maps/guides.md | Maps SDK for iOS guides | Read | 23 Dec 2026 |
| https://docs.mapbox.com/ios/maps/llms.txt | Mapbox iOS docs index | Read | 23 Dec 2026 |
| https://docs.mapbox.com/ios/maps/guides/projections.md | Projections | Read | n/k |
| https://docs.mapbox.com/style-spec/reference/fog/ | Fog | Read | n/k |
| https://docs.mapbox.com/map-styles/standard/guides | Standard Styles guide | Read | n/k |
| https://docs.mapbox.com/map-styles/standard/api/ | Standard API reference | Read | n/k |
| https://docs.mapbox.com/ios/maps/guides/add-your-data/view-annotations.md | View annotations | Read | 9 Dec 2026 |
| https://docs.mapbox.com/ios/maps/guides/swift-ui.md | SwiftUI | Read | 20 Dec 2026 |
| https://docs.mapbox.com/ios/maps/guides/offline/concepts.md | Offline concepts | Read | 24 Dec 2026 |
| https://docs.mapbox.com/ios/maps/examples/custom-layer.md | Custom rendered layer | Read | n/k |
| https://docs.mapbox.com/ios/maps/examples/rotating-globe.md | Rotating globe | Read | 15 Oct 2026 |
| https://docs.mapbox.com/ios/maps/examples/3D-lights.md | 3D Lights | Read | n/k |
| https://github.com/mapbox/mapbox-maps-ios/releases | Mapbox iOS releases | Read | 12 Dec 2026 |
| https://www.mapbox.com/legal/tos | Mapbox Terms of Service | Read (extract, storage rules not found) | 24 Dec 2026 |
| https://developers.google.com/maps/documentation/maps-3d/ios-sdk/release-notes | Maps 3D SDK for iOS release notes | Read | 20 Dec 2026 |
| https://developers.google.com/maps/documentation/maps-3d/ios-sdk/map-modes?hl=en | Maps 3D SDK map modes | Read | 27 Oct 2026 |
| https://developers.google.com/maps/billing-and-pricing/pricing | Google Maps Platform pricing list | Read | 23 Dec 2026 |
| https://developers.google.com/maps/billing-and-pricing/sku-details/maps | Maps SKU details | Read | 24 Dec 2026 |
| https://maplibre.org/roadmap/maplibre-native/globe-view | MapLibre Native globe roadmap | Read | n/k |
| https://github.com/maplibre/maplibre-native/issues/3161 | Globe discussion | Read | 27 Sep 2026 |
| https://github.com/maplibre/maplibre-gl-native-distribution/releases/tag/2026.10.19-globe | Globe pre-release | Read | 23 Oct 2026 |
| https://maplibre.org/news/2026-09-02-maplibre-newsletter-august-2026/ | Newsletter, August 2026 | Read | 23 Dec 2026 |
| https://maplibre.org/news/2026-11-03-maplibre-newsletter-october-2026/ | Newsletter, October 2026 | Read | n/k |
| https://maplibre.org/news/2026-12-03-maplibre-newsletter-november-2026/ | Newsletter, November 2026 | Read | 24 Dec 2026 |
| https://swiftpackageregistry.com/artembobkin/ImmersiveMap | ImmersiveMap package | Read | n/k |
| https://developer.apple.com/documentation/realitykit/bringing-your-scenekit-projects-to-realitykit.md | SceneKit to RealityKit | Read | 17 Dec 2026 |
| https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/ | Blue Marble Next Generation | Read | 21 Dec 2026 |
| https://science.nasa.gov/earth/earth-observatory/earth-at-night/maps | Earth at Night maps | Read | 21 Dec 2026 |
| https://www.nasa.gov/nasa-brand-center/images-and-media/ | NASA images and media guidelines | Read | 23 Dec 2026 |
| https://www.naturalearthdata.com/about/terms-of-use/ | Natural Earth terms of use | Read | 24 Dec 2026 |
| https://developer.apple.com/documentation/swiftui/applying-liquid-glass-to-custom-views.md | Applying Liquid Glass to custom views | Read | 20 Dec 2026 |
| https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass.md | Adopting Liquid Glass | Read | 22 Dec 2026 |
| https://developer.apple.com/design/human-interface-guidelines/materials.md | HIG: Materials | Read | 23 Dec 2026 |
| https://developer.apple.com/videos/play/wwdc2025/219/ | Meet Liquid Glass, WWDC25 | Read (transcript extract) | 24 Dec 2026 |
| https://developer.apple.com/videos/play/wwdc2026/269/ | What's new in SwiftUI, WWDC26 | Read (transcript extract) | 20 Dec 2026 |
| https://developer.apple.com/forums/thread/832543 | Removal of UIDesignRequiresCompatibility | Read | 27 Oct 2026 |
| https://developer.apple.com/forums/thread/832710 | UIDesignRequiresCompatibility and iOS 27 | Read | n/k |
| https://developer.apple.com/documentation/swiftui/view/tabviewbottomaccessory(content:) | tabViewBottomAccessory | Search title only | |
| https://developer.apple.com/forums/thread/127493 | MapKit pricing and requests limit | Unread | |
| https://developer.apple.com/forums/thread/654501 | MapKit API usage in native apps | Unread | |
| https://developer.apple.com/forums/thread/804973 | RealityKit + SwiftUI regression, iOS 26 | Unread | |
| https://stadiamaps.com/pricing/ | Stadia Maps pricing | Unread | |
| https://www.maptiler.com/cloud/pricing/ | MapTiler pricing | Unread | |
