# Skills and repositories for the simple, colourful tracker

This updates `design-study/research/04-skills-repos.md` for the three-tab app. I opened about 100 pages on 25 December 2026. The web reader often served stored copies dated September to December 2026, so star counts are from those copies. Nothing was installed, cloned or run. "LICENSE read" means I read the repository's own licence file today. "Earlier round" means the figure comes from the older file and I did not check it again.

**The short version**

1. **We may not need to pay for a map engine.** An Apple engineer confirmed in 2026 that drawn lines can sit on MapKit's realistic 3D map if they are added at the right level. If filled countries work too, that gives us the coloured Earth *and* real buildings on zoom, free. It needs a one-day test before we rely on it.
2. **The passport effects exist under open licences or in iOS.** Foil is MIT-licensed, sticker placing is built into iOS 26, and the ink effect is one small shader of our own.
3. **The app needs very few packages.** A sensible version one ships one or two small packages, two or three public data files and one font.

## Ideas, ranked

### A. Skills and agent tooling

| # | Skill or tool | Part | What it gives us | Licence | Maturity | Cost | Risk |
|---|---|---|---|---|---|---|---|
| 1 | **Apple's Xcode 27 skills** ([write-up](https://blakecrosley.com/blog/xcode-27-agent-skills-export)) | Whole app | Apple-written help: SwiftUI, what changed in iOS 27, driving the simulator with screenshots and touches, and audits for VoiceOver, contrast and text size | Not confirmed (ships in Xcode) | 16 skills in Xcode 27.2; write-up updated 11 Nov 2026 | cheap | The plain `export` leaves out the three accessibility audits and was seen to hang on 27.2. Use the packaged plugin |
| 2 | **frontend-design** ([Anthropic](https://github.com/anthropics/skills)) | Whole app | Best checklist against the "AI look"; ask it to critique each mockup | Apache 2.0, LICENSE read | 198k stars (earlier round) | cheap | Web-minded. Ignore its advice against system fonts for controls |
| 3 | **SwiftUI Pro** ([twostraws](https://github.com/twostraws/SwiftUI-Agent-Skill)) | Whole app | Catches mistakes agents make in SwiftUI | MIT, LICENSE read | 6.4k stars (earlier round) | cheap | None found |
| 4 | **emilkowalski/skills** ([repo](https://github.com/emilkowalski/skills)) | Passport, Add | 21 skills. Use `find-animation-opportunities`, `choreograph`, `break-ui` (long names, empty lists, huge counts) and `learn-taste` (saves the owner's corrections as rules) | MIT, LICENSE read | 58k stars (earlier round) | cheap | Written for the web; take the rules, not the code |
| 5 | **MobileBuildMCP** ([repo](https://github.com/getsentry/XcodeBuildMCP), formerly XcodeBuildMCP) | Whole app | Fills gaps in Apple's own simulator control: build, run, logs | MIT, LICENSE read | Active, under Sentry | cheap | Sends error reports to Sentry unless switched off. Try Apple's bridge first |
| 6 | **Impeccable** ([repo](https://github.com/pbakaus/impeccable)) | Whole app | Its iOS critique file: "does this look like a website in an app?" | Apache 2.0, LICENSE read | 128k stars (earlier round) | cheap | Runs a script each session. Read its text files; do not install |
| 7 | **writing-for-interfaces** ([repo](https://github.com/andrewgleave/skills)) | Whole app | Reviews button labels, empty states and stamp captions against Apple's writing advice | MIT, LICENSE read | Small, stars not read | cheap | None found |
| 8 | **app-store-screenshots** ([ParthJadhav](https://github.com/ParthJadhav/app-store-screenshots)) | Launch | Makes a small editor for App Store pictures with device frames and correct export sizes | MIT, LICENSE read | 7.7k stars (30 Oct) | cheap | Its templates look like everyone's. Use the export, design our own frames |
| 9 | **App Store Connect CLI and skills** ([repo](https://github.com/rorkai/App-Store-Connect-CLI)) | Launch | Uploads screenshots, text and builds; captures many languages and sizes in one go | MIT, LICENSE read | Active; unofficial | medium | Needs an App Store key and can change the live listing. Usage reporting is on by default. Only with the owner's say-so |
| 10 | **apple-icon-composer-skill** ([giginet](https://github.com/giginet/apple-icon-composer-skill)) | App icon | Builds and checks Apple's layered `.icon` file from our own artwork | Apache 2.0, LICENSE read | Only 8 stars; last push 31 May 2026 | cheap | Very young; Apple's Icon Composer app does the same by hand |

**Use only if we pick that route:** `mapbox-agent-skills` (MIT per its README; 31 skills) if we choose Mapbox.

**Asset generation.** I found no illustration skill I would trust with our stickers. The ones in search results produce generic icons. Our 22 stickers already have a look, so write a one-page style rule from them (palette, light direction, border, level of detail) and use that as the prompt for new ones.

### B. Repositories, data and built-in parts

**1. MapKit as the globe and the map: test this first.** *Map.*
The person sees a satellite Earth with visited countries coloured in, then pinches down to streets and buildings without a screen change. In [a May 2026 thread](https://developer.apple.com/forums/thread/825523) an Apple engineer explained that shapes added *above labels* force the map flat, while shapes added *above roads* keep the realistic 3D surface. The developer confirmed that it worked for lines.
- Apple's `MKGeoJSONDecoder` and `MKMultiPolygon` read and draw country shapes ([sample](https://developer.apple.com/documentation/mapkit/displaying-overlays-on-a-map.md)), so no geometry package is needed.
- Only the satellite styles become a globe. The standard style stays flat, still reported on [iOS 26.5 beta](https://developer.apple.com/forums/thread/823043).
- **Licence:** Apple system part. **Cost:** cheap to test, medium to finish.
- **Risk:** nobody in the thread tried filled countries on the full globe. Apple's look cannot be restyled much. One developer in mainland China saw [only a flat map](https://developer.apple.com/forums/thread/756976).

**2. Natural Earth.** *Map, Passport, Places.*
One free source for the coloured countries on the globe, the outlines inside stamps, and "which country is this pin in?". The [licence](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/LICENSE.md) is public domain: paid apps are fine and no credit is required ("Made with Natural Earth" is optional).
- Shortcut: [world-atlas](https://github.com/topojson/world-atlas) and [us-atlas](https://github.com/topojson/us-atlas) are smaller ready-made files (ISC, LICENSE read for both). They are older: world-atlas uses Natural Earth 4.1, us-atlas the 2017 Census shapes.
- Natural Earth offers [31 national viewpoints](https://www.naturalearthdata.com/about/disputed-boundaries-policy/) on disputed borders. **Cost:** cheap.
- **Risk:** borders are political. By default it draws who controls the land, and treats Somaliland as a country. Pick one rule for "what counts as a country" and say so in Settings.

**3. ShaderKit.** *Passport.*
A foil or holographic sheen that slides across a stamp as the phone tilts. [ShaderKit](https://github.com/jamesrochabrun/ShaderKit) has 52 Metal effects and a container that follows the phone's motion and tilts the card. Copy one or two effects and tune them.
- **Licence:** MIT, LICENSE read. **Maturity:** 1.3.0, 485 stars (18 Oct). **Cost:** cheap.
- **Risk:** the defaults look like trading cards. Keep foil for rare stamps (first country on a continent, all 50 states), or it becomes a cliché.
- Smaller alternative: [bpisano/Sticker](https://github.com/bpisano/Sticker) (MIT, LICENSE read; 449 stars; last push January 2025).

**4. PaperKit, already in iOS 26.** *Passport.*
A page where the person drags, turns and layers their own stickers, like a laptop lid. Apple's [PaperKit](https://developer.apple.com/documentation/paperkit/papermarkup.md) places images with a position and rotation, saves the page as data, and can draw it out as a picture for sharing. A [2026 session](https://developer.apple.com/videos/play/wwdc2026/372/?time=0) shows how to control whether each item can move, turn, resize or be deleted.
- **Licence:** Apple system part. **Cost:** medium.
- **Risk:** it is a markup tool, so its selection handles may feel like a document editor. Prototype it against a plain drag gesture. My mapping from markup to stickers is an inference.

**5. One ink shader of our own.** *Passport.*
Each stamp lands slightly uneven: patchy ink, soft edges, a different tilt every time. I found no ready-made SwiftUI stamp effect worth using. Apple's [2026 graphics session](https://developer.apple.com/videos/play/wwdc2026/322) teaches the needed technique, using a noise picture to disturb a view, and has a sample project.
- Seed the noise from the place, so Peru's stamp always looks the same.
- **Cost:** cheap. **Risk:** a developer's [bug list](https://github.com/robb/ShaderBugs) quotes Apple's documentation as allowing only one extra picture per shader.

**6. Locale.Region, already in iOS.** *Places, Add.*
Apple's [built-in list](https://developer.apple.com/documentation/foundation/locale/region-swift.struct.md) has every ISO region with its continent and sub-continent, and iOS supplies names in the person's language. It replaces the popular `mledoze/countries` file, whose licence is awkward.
- **Cost:** cheap. **Risk:** check how it splits North and South America before using it for our continent colours, and keep our own small exceptions table.

**7. GeoNames cities.** *Add, Places.*
City names appear as you type, even on a plane, and the city count comes from the same list. The [terms](http://www.geonames.org/export/) are Creative Commons Attribution: commercial use allowed, with a visible credit and link on our About page. **Cost:** cheap. **Risk:** strip it to larger cities so the app stays small; use Apple's search for everything else.

**8. turf-swift.** *Add, Map.*
Tells us which country or state a dropped pin is in, offline. Its [polygon check](https://swiftpackageregistry.com/mapbox/turf-swift) needs no other package and works without Mapbox. **Licence:** ISC, LICENSE read. **Maturity:** 4.0.0, December 2024. **Cost:** cheap. **Risk:** simplified borders are wrong near coasts and frontiers, so snap to the nearest country and let the person correct it. The check is short enough to write ourselves.

**9. SwiftData, on the phone first.** *Whole app.*
A few hundred places do not need the database the older plan chose. SwiftData gained grouped lists in its [2026 update](https://mjtsai.com/blog/2026/06/23/swiftdata-in-appleos-27/), which suits "group by country". **Cost:** cheap.
- **Risk:** iCloud sync. A developer reported [sync stopping entirely after iOS 26](https://developer.apple.com/forums/thread/811675), with no fix in the thread. Test sync hard before promising it.
- Fallback: [SQLiteData](https://github.com/pointfreeco/sqlite-data) (MIT, LICENSE read; 1.13.0; 1,971 stars), a similar style with its own iCloud sync.

**10. Mona Sans.** *Passport, Places.*
A bold, wide display face for the giant "19", with width and weight we can animate. The [licence](https://raw.githubusercontent.com/github/mona-sans/main/OFL.txt) is the SIL Open Font Licence 1.1: it may be bundled in a paid app if we include the copyright line and licence text. **Cost:** cheap. **Risk:** we may not call a modified version "Mona". Keep Apple's system font for controls.

**11. Vortex.** *Add, Passport.*
A short burst when a new country lands. [Vortex](https://github.com/twostraws/Vortex) has a ready burst effect; use paper flecks in the continent's colour rather than stock confetti (custom particle shapes not checked). **Licence:** MIT, LICENSE read. **Maturity:** 1.0.6, about October 2026; 1,599 stars. **Cost:** cheap. **Risk:** confetti is a cliché; first visit to a country only.

**12. swift-snapshot-testing.** *Whole app.*
Takes a picture of every screen at each text size and flags anything that moved, which matters with agents editing quickly. **Licence:** MIT, LICENSE read. **Maturity:** 1.19.7; 4,418 stars (19 Nov). **Cost:** cheap. **Risk:** shaders and maps vary between machines; leave them out.

### If the MapKit test fails

| Option | Good | Bad | Cost |
|---|---|---|---|
| **Our own globe in RealityKit**, fading to MapKit up close | Full control of colour and style; works offline; no fees. Paint countries onto a flat picture and wrap it round a ball, replaced with [`replace(using:)`](https://developer.apple.com/documentation/realitykit/textureresource/replace(using:options:).md) when a visit is added. No triangulation needed | Two maps to join smoothly. At 8,192 pixels wide, one pixel is about 5 km, so hand over before country level fills the screen | medium |
| **Mapbox** | One continuous zoom, custom colours, buildings | Proprietary. [Free to 25,000 monthly users](https://www.mapbox.com/pricing/), then $4 per 1,000. Its free [countries set](https://docs.mapbox.com/data/tilesets/reference/mapbox-countries-v1.md) has no US states | medium |
| **[ImmersiveMap](https://github.com/artembobkin/ImmersiveMap)** | Swift and Metal globe with 3D buildings; low-zoom globe built in; MIT, LICENSE read | One maintainer. Its author called it "[still early](https://forums.swift.org/t/immersivemap-an-mit-swift-metal-map-engine-for-swiftui/87879)" in June 2026. No filled-country feature documented; three on-screen credits | big. Watch it, do not build on it |

## What changed from the older list

**Still matters:** frontend-design, Impeccable (read only), Emil Kowalski's skills, Xcode skills, SwiftUI Pro, MobileBuildMCP, writing-for-interfaces, Natural Earth, GeoNames, Vortex, snapshot tests, and Apple's design kit and visual-effects samples.

**No longer needed:**
- The photo pipeline: Nuke, Kingfisher, photo-clustering code, PhotoKit samples, SwiftyH3, and the geocoding limits for 20,000 photos.
- The recap video: AVFoundation samples, AsyncGraphics.
- Night Earth: globe.gl's day-night shader, atmosphere shaders, Black Marble, live clouds, night-map cartography.
- GRDB as the main store, Foursquare and Who's On First.
- Mapbox as the assumed engine. It is now the fallback.

**Was missing:** stickers, foil and ink; PaperKit; MapKit's overlay rule; built-in country lists; state shapes; app icon and App Store tooling.

## What to avoid

- **Adding country shapes with MapKit's default call.** They sit above labels and flatten the globe ([Apple reply](https://developer.apple.com/forums/thread/825523)).
- **Realistic 3D during constant camera movement.** A developer reported [heat and lag](https://developer.apple.com/forums/thread/835549) on an iPhone 17 Pro Max while driving. Keep our flights short.
- **`mledoze/countries` without legal thought.** Its [Open Database Licence](https://raw.githubusercontent.com/mledoze/countries/master/LICENSE) needs a notice, and a changed copy of the data must be shared under the same terms.
- **Shipping Apple's artwork.** SF Symbols cannot appear in the app icon or logo ([guideline](https://developer.apple.com/design/human-interface-guidelines/sf-symbols.md)). The downloadable San Francisco font is [for mockups only](https://developer.apple.com/fonts/). Flag emoji typed as text are fine; saving Apple's emoji as pictures inside the app is not ([App Review rule 4.5.6, quoted here](https://developer.apple.com/forums/thread/736577)).
- **No way to get data out.** A reviewer of a leading tracker said "[all my data seems to be gone](https://apps.apple.com/app/id680148327)" in 2023, and another asked for Google Timeline import. A plain CSV and GeoJSON export is cheap insurance, needs no package, and is a good App Store line.
- **Sharing a live effect.** Apple says [ImageRenderer](https://developer.apple.com/documentation/swiftui/imagerenderer.md) replaces some views with a placeholder. Design the share picture as plain text, shapes and images, and test shaders separately.

## Skip

| Item | Why |
|---|---|
| WhirlyGlobe-Maply | README says it "isn't being actively maintained" |
| MapLibre Native for the globe | Globe was still an unmerged 30,000-line change in August 2026; the November newsletter says nothing new |
| SceneKit globes (dot-globe, osmglobe) | Apple has [soft-deprecated SceneKit](https://developer.apple.com/documentation/realitykit/bringing-your-scenekit-projects-to-realitykit.md); both quiet since 2023 or 2021 |
| Swift earcut wrappers, iTriangle | No triangulation needed on any recommended route |
| GeoProjector | Early, flat drawing only; `Path` draws stamp outlines |
| geoBoundaries | Mixed licences per country and a required credit; Natural Earth is free of both |
| lipis/flag-icons | MIT and fine, but flags fight our continent colours; flag emoji covers a small use |
| Noto, Twemoji, Fluent emoji | Another artist's look beside our own stickers |
| Phosphor | MIT (LICENSE read) and good, but SF Symbols fits iOS controls better |
| iMessage-style peel code (petertechstories) | 2023 UIKit; article incomplete; licence not read. Prototype the peel ourselves |
| Tile-map packages | Fifty hand-typed grid positions do the job |
| ios-simulator-skill (conorluddy) | MIT per README, 27 scripts, but overlaps Apple's and MobileBuildMCP |
| aso-appstore-screenshots (adamlyttle) | Sends screenshots to Google's image model and needs an SF font file |
| RevenueCat for now | Free to $2,500 a month, then [1%](https://www.revenuecat.com/pricing.md). One simple purchase can use Apple's StoreKit directly; revisit for subscriptions |
| Analytics in version one | No account and no tracking is a better promise. TelemetryDeck later: [50,000 free events a month](https://telemetrydeck.com/blog/pricing-update-2026/) for new accounts |
| Haptic, number-ticker, card-flip and shimmer packages | iOS covers these (from my own knowledge) |

## Evidence

| Question | Finding | Where |
|---|---|---|
| Can MapKit keep 3D with shapes? | Yes for lines at the `aboveRoads` level. A 2022 session said any shape flattens the map, so the newer reply needs our own test | Thread 825523; WWDC22 10035 |
| What do buildings look like up close? | The realistic style streams dense 3D building models | Thread 835549 |
| Does the reported SwiftData fault have a cause? | Apple asked for logs; nothing confirmed | Thread 811675 |
| May open fonts ship in paid apps? | Yes, with copyright line and licence text | [OFL FAQ](https://ctan.csail.mit.edu/fonts/gentium/Gentium/OFL-FAQ.txt) |

**Suggested first week:** one day on the MapKit globe with 19 filled countries and 23 states; one day on a single stamp with ink, tilt and foil; one day on a PaperKit sticker page. Those three answers settle most of the plan.

**Text addressed to agents or readers, ignored:** install commands and marketplace commands in most READMEs. The older file also records that SwiftUI Expert tells agents to promote its author's app, and that Impeccable's launcher can tell an agent to stop. I followed none.

## Not verified

- Filled countries on MapKit's globe, on a real phone, and how iOS 27 behaves.
- The licence on Apple's Xcode skills and sample projects.
- Whether iOS 27's new Flyover imagery reaches other apps.
- Licence files for petertechstories/sticker-effect, ios-simulator-skill (README only), iTriangle and mapbox-agent-skills (README only).
- Star counts marked "earlier round", and exact release dates where a page said only "two months ago".
- Mapbox's attribution and offline terms.
- How ImageRenderer treats Metal shaders.
- From my own knowledge: that iOS covers number tickers, haptics, card flips and localised country names, and that StoreKit alone suits a one-time purchase.

## Sources

Linked above. Also opened:
- **Apple:** [MapStyle](https://developer.apple.com/documentation/mapkit/mapstyle.md), [MKOverlayLevel](https://developer.apple.com/documentation/mapkit/mkoverlaylevel.md), [MapKit overlays](https://developer.apple.com/documentation/mapkit/mapkit-overlays.md), [WWDC22 10035](https://developer.apple.com/videos/play/wwdc2022/10035/), [replaceAsync](https://developer.apple.com/documentation/realitykit/textureresource/replaceasync(withimage:options:).md); forum threads [760542](https://developer.apple.com/forums/thread/760542), [803756](https://developer.apple.com/forums/thread/803756), [719516](https://developer.apple.com/forums/thread/719516).
- **Maps:** [MapLibre globe roadmap](https://maplibre.org/roadmap/maplibre-native/globe-view), [August](https://maplibre.org/news/2026-09-02-maplibre-newsletter-august-2026/) and [November](https://maplibre.org/news/2026-12-03-maplibre-newsletter-november-2026/) newsletters, [newsletter list](https://maplibre.org/categories/newsletter), [Mapbox iOS pricing](https://docs.mapbox.com/ios/maps/guides/pricing/), [WhirlyGlobe README](https://raw.githubusercontent.com/mousebird-consulting-inc/WhirlyGlobe/main/README.md), [GeoProjector](https://swiftpackageregistry.com/maparoni/GeoProjector), [dot-globe](https://awesome.ecosyste.ms/projects/github.com%2Finventhq%2Fdot-globe), [osmglobe](https://awesome.ecosyste.ms/projects/github.com%2Fbryceco%2Fosmglobe), [iTriangle](https://github.com/iShape-Swift/iTriangle), [earcut-swift](https://awesome.ecosyste.ms/projects/github.com%2Fschwa%2Fearcut-swift), [SwiftUI world map article](https://khorbushko.github.io/article/2023/11/09/All-the-world-around.html).
- **Data and art:** [geoBoundaries](https://www.geoboundaries.org/), [mledoze README](https://raw.githubusercontent.com/mledoze/countries/master/README.md), [flag-icons licence](https://raw.githubusercontent.com/lipis/flag-icons/main/LICENSE), [Phosphor licence](https://raw.githubusercontent.com/phosphor-icons/core/main/LICENSE), [emoji set licences](https://shop.emojipedia.org/pages/licenses), [Mona Sans README](https://raw.githubusercontent.com/github/mona-sans/main/README.md).
- **Skills and effects:** [Swift-Agent-Skills index](https://raw.githubusercontent.com/twostraws/Swift-Agent-Skills/main/README.md), [mapbox-agent-skills](https://raw.githubusercontent.com/mapbox/mapbox-agent-skills/main/README.md), [asc-skills](https://cdn.jsdelivr.net/gh/rudrankriyam/asc-skills@main/README.md), [ios-simulator-skill](https://cdn.jsdelivr.net/gh/conorluddy/ios-simulator-skill@main/README.md), [aso-appstore-screenshots](https://github.com/adamlyttleapps/claude-skill-aso-appstore-screenshots), [Inferno licence](https://raw.githubusercontent.com/twostraws/Inferno/main/LICENSE), [sticker peel article](https://dev.to/petertech/recreating-imessages-sticker-peel-off-effect-i2g), and Swift Package Index pages for ShaderKit, Vortex, ImmersiveMap, SQLiteData and swift-snapshot-testing.
- **Refused or unread:** GitHub's page for bpisano/Sticker (busy; read its README, licence and a listing instead) and a 2025 MapKit 3D talk (PDF failed). The shared page-reading limit ran out twice, so I did not re-check every star count.
