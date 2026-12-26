# Repositories and skills: the verified shortlist

I opened about 95 pages on 25 December 2026. Nothing was installed, cloned or run. "Licence read" means I opened the project's own licence file today. The page reader often serves stored copies from September to December 2026 and gives extracts, so stars, versions and "months ago" are as of those copies. GitHub rarely showed commit dates; "date not seen" means exactly that.

**The short version:** Mapbox is workable and free at small scale, but it gives away country shapes only. US states need a paid licence, or your own public-domain shapes, which is the better route. A die-cut sticker peel, with sound, already exists under MIT, but for the web, so it needs porting to Metal.

## Use these

| Name | What for | Licence as read | Latest activity seen | Note |
|---|---|---|---|---|
| [Mapbox Maps SDK for iOS](https://github.com/mapbox/mapbox-maps-ios) | Globe, zoom to street, coloured countries, pins | **Proprietary**: "licensed under the Mapbox TOS" | 11.37.0 on 11 Dec 2026; docs list 11.37.1 | iOS 14+. 11.37 fixed layers flickering as the globe turns flat |
| [Natural Earth](https://github.com/nvkelso/natural-earth-vector) | Country **and** state shapes, for globe fills and passport outlines | Public domain; "Crediting the authors is unnecessary" | Version file says 5.2.0-pre; date not seen | One source for both. Pick a rule for disputed borders |
| [GeoNames](http://www.geonames.org/export/) | City names as you type, offline | CC BY; "commercial usage is allowed" | Daily data dump | Needs a visible credit and link. Bundle larger cities only |
| [turf-swift](https://github.com/mapbox/turf-swift) | Which country or state is this pin in? | ISC (licence read) | 4.1.0, about 2 months old | Runs on the phone. Snap to nearest near coasts |
| [Sticker Forge](https://github.com/CatsJuice/sticker-forge) | **Blueprint** for the peel: grab the die-cut edge, it curls, shows a satin back, casts a shadow, sounds follow speed | MIT (licence read) | Last push about 5 months ago; 751 stars | Web code, so port the maths to Metal. Its README does not say who owns the peel recording: record your own |
| [ShaderKit](https://github.com/jamesrochabrun/ShaderKit) | Gloss, glare and foil that move with phone tilt | MIT (licence read) | 1.3.0, about 5 months old | iOS 17+. Copy one or two effects. Use gloss for all, foil for rare ones |
| Apple [UIPageViewController](https://developer.apple.com/documentation/uikit/uipageviewcontroller.md) | Real page curl that follows the finger, with a spine and double-sided pages | Built into iOS | Current | Needs a small SwiftUI wrapper. One developer reported [glitches](https://developer.apple.com/forums/thread/734956) when sliding the book during a curl |
| [Haptiq](https://apps.apple.com/us/app/-/id6748824254) or [Haptrix](https://apps.apple.com/us/app/id887185157) | Design the peel, slap and stamp taps; export AHAP files (Apple's haptic format) | Commercial apps | Haptiq: not shown. Haptrix: 4.1.1, 4 Dec | Haptiq is free; Haptrix is $14.99, Mac. Nothing extra ships in the app |
| [Vortex](https://github.com/twostraws/Vortex) | One small burst for a new country | MIT (licence read) | 1.0.6, late Nov 2026 | Use rarely |
| [swift-snapshot-testing](https://github.com/pointfreeco/swift-snapshot-testing) | Catches screens that shift by accident | MIT (licence read) | 1.19.7, about 2 months old | Leave out the globe and shaders |

## Worth a look

**Stickers (all new to these notes)**
- [StickerLab](https://github.com/sajadabedi/StickerLab): the closest match in Swift and Metal. Peel from any corner, spring back if released halfway, or pull free and stick elsewhere, with tilt-driven foil. iOS 26+. **I found no licence**, so look, don't copy, unless the author grants one.
- [UnveilKit](https://github.com/yatimi/UnveilKit): MIT (licence read), iOS 17+. A peelable cover with VoiceOver, Reduce Motion and haptics handled. It uncovers what is beneath; it is not a loose die-cut sticker.
- [PeelKit](https://github.com/Alexdive/PeelKit): a peeling film that fits a view's outline, with sound and haptics. iOS 17+. Licence not read.
- *Flip:* I found nothing better than a plain SwiftUI 3D rotation (my judgement). [FlipKit](https://github.com/danielsaidi/FlipKit) says MIT; licence file not read.

**Page turns**
- [mekuri](https://github.com/AniCanon/mekuri): MIT (licence read), 0.3.0, iOS 18+. SwiftUI, two-page spreads, Reduce Motion handled. It had no stars in the September copy: try it, don't depend on it.
- [PageCurlKit](https://github.com/Orshanski/PageCurlKit): MIT (licence read), 2.1.0. Finger tracking is "a stub".

**Haptics:** [Pulsar](https://docs.swmansion.com/pulsar/sdk/ios/), MIT (licence read), 1.4.0, iOS 13+. Ready-made patterns. Its sound syncing is not yet in a release.

**Globe engines**

| Option | Whole countries and states coloured? | Catch |
|---|---|---|
| **Mapbox** | Yes, both, with your own shapes | Proprietary; usage-billed |
| **[MapLibre Native](https://github.com/maplibre/maplibre-native/releases/tag/ios-v2026.11.2-globe)** (BSD 2-Clause, licence read) | Should do both the same way (inference) | **Newer than the old notes:** an iOS globe pre-release came out on 2 Nov 2026. The normal release, 7.1.0, does not list it. You supply the map tiles |
| **Apple MapKit** | Untested. Apple confirmed only that [lines survive](https://developer.apple.com/forums/thread/825523) on its 3D map | Little restyling. An unanswered report shows [polygons copied at the poles](https://developer.apple.com/forums/thread/722753) |
| **RealityKit, drawn yourself** | Yes: paint shapes on a picture, wrap it round a ball, [swap it](https://developer.apple.com/documentation/realitykit/textureresource/replace(using:options:).md) when a visit is added (iOS 18+) | No street zoom |
| **[SekaiKit](https://github.com/Kaizosha/SekaiKit)** (MIT, licence read) | Countries only, as coloured dots; no states | iOS 26+; no street zoom. |

## Skills for the coding agent

| Skill | Publisher | Licence | Use |
|---|---|---|---|
| [Xcode 27 skills](https://blakecrosley.com/blog/xcode-27-agent-skills-export) | Apple | None stated in this third-party write-up | SwiftUI, simulator control, and VoiceOver, contrast and text-size audits. The plain export leaves out the three audits |
| [SwiftUI Pro](https://github.com/twostraws/SwiftUI-Agent-Skill) | Paul Hudson | MIT, read | Catches common SwiftUI mistakes; iOS 26+ |
| [mapbox-agent-skills](https://github.com/mapbox/mapbox-agent-skills) | Mapbox | MIT, read | Install only `mapbox-ios-patterns` and `mapbox-cartography` |
| [frontend-design](https://github.com/anthropics/skills) | Anthropic | Apache 2.0, read | Critique against the generic "AI look" |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | Emil Kowalski | MIT, read | `gestures`, `choreograph`, `break-ui`. Web-minded: take rules, not code |
| [App Store Review](https://github.com/3paws-ai/mobile-ai-skills) | 3 Paws AI Studio | MIT, read | Pre-submission checklist; last verified 24 July 2026 |
| [Widgets Skill](https://github.com/n0an/Widgets-Agent-Skill) | Anton Novoselov | MIT, read | Home Screen widgets |
| [XcodeBuildMCP](https://github.com/getsentry/XcodeBuildMCP) (tool) | Sentry | MIT, read | Build, run, screenshot. Try Apple's own first |

The [index that lists several of these](https://github.com/twostraws/Swift-Agent-Skills) advises reading any skill before installing it. Start with three or four, not all eight.

## Map engine: what the terms say

- **Unit:** monthly active users. "A user of your application will be counted as a monthly active user as soon as they view a map." Also: "Deleting and re-installing an app that uses the Maps SDK will result in an additional MAU." ([docs](https://docs.mapbox.com/ios/maps/guides/pricing/))
- **Price:** "Up to 25,000" is "Free"; 25,001 to 125,000 costs $4.00 per 1,000 ([pricing](https://www.mapbox.com/pricing/)). So 50,000 users would be about $100 a month (my sum).
- **Countries:** free. "Admin 0 level country boundaries are available through the countries-v1 tileset at no cost." ([Boundaries](https://mapbox.com/boundaries)) Mapbox's own [example](https://docs.mapbox.com/ios/maps/examples/data-join.md) colours countries this way.
- **States:** not in the free set. Everything beyond countries "requires a license", and "To purchase a Mapbox Boundaries license, please contact our sales team." No price is shown.
- **Way round it:** load your own shapes. Mapbox [documents](https://docs.mapbox.com/ios/maps/guides/add-your-data/style-layers.md) "static GeoJSON files hosted on the web or bundled with their app". Natural Earth costs nothing. Simplify the shapes, because the whole file loads at once.
- **Place search:** "Permanent Geocoding has no free tier"; it costs $5.00 per 1,000 results you keep. Search from bundled GeoNames data instead.
- **Must show:** "You must include the Mapbox wordmark on any map", plus attribution and a telemetry opt-out ([guide](https://docs.mapbox.com/ios/maps/guides.md)).

## Avoid or be careful

- **StickerLab, PeelKit, [sticker-effect](https://dev.to/petertech/recreating-imessages-sticker-peel-off-effect-i2g), and [this CD-shine gist](https://gist.github.com/dkun7944/e1e7e6bfed0362bc510c1766d5dc1428):** no licence seen. Visible code is not permission to use it.
- **[Shiiru](https://github.com/at-wr/shiiru)** (peeling stickers): GPL-2.0 or later, as its page states. Do not copy into a closed app.
- **[geoBoundaries](https://www.geoboundaries.org/):** "licenses compatible with CC-BY 4.0 or ODbL", varying by boundary, and credit is required. Natural Earth is simpler.
- **[us-atlas](https://github.com/topojson/us-atlas):** ISC (licence read), but 2017 Census shapes in TopoJSON, which needs converting. Backup only.
- **[bpisano/Sticker](https://github.com/bpisano/Sticker):** MIT (licence read), foil only, no peel. Last push seen was December 2024. ShaderKit covers it.
- **[Axiom](https://github.com/CharlesWiltgen/Axiom):** says MIT, but 290 skills plus hooks is far too much for this app.
- **Apple place search on a Mapbox map:** the blueprint notes say Apple's licence allows its place data only on an Apple map and bars storing it. I could not load that clause. Treat it as true until checked.

## Not verified

- **Mapbox Product Terms** (a PDF dated 20 October 2026), including storage, sharing and video. Read it before launch.
- Licence of Apple's Xcode skills; licences of StickerLab, PeelKit and sticker-effect (no file at the usual address). GitHub's reader limit blocked StickerLab's main page twice.
- Last-commit dates for mekuri, SekaiKit, PageCurlKit, UnveilKit and most skills.
- How any of this looks or performs on a real phone, especially the ported peel and filled states on the globe.
- That Natural Earth's state files suit this use: from memory; its download page extract did not mention them.
- Impeccable, writing-for-interfaces and Apple's sample projects: not rechecked. See the earlier notes.
