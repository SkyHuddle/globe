# Skills and repositories worth borrowing from

Read on 25 December 2026. Nothing was installed, cloned or run. "Licence" means I read the repo's LICENSE file today unless marked otherwise. GitHub pages came through a cached reader, so star counts are from the date shown (Oct to Dec 2026), and GitHub did not show last-commit dates. "Active" dates for Swift packages come from Swift Package Index.

## The shortlist

### For the mockups now

| # | Use | Why | Licence |
|---|---|---|---|
| 1 | **Anthropic `frontend-design` skill** (current version) | Its named list of AI-look tells is the best checklist for the owner's "no AI look" rule | Apache 2.0 |
| 2 | **Impeccable** (pbakaus): read its iOS file and critique rubric | Has an "iOS slop test" and native iOS guidance, rare in design skills | Apache 2.0 |
| 3 | **emilkowalski/skills** | Exact motion rules: when not to animate, durations, springs | MIT |
| 4 | **mapbox-agent-skills**: `mapbox-cartography` | What to show at each zoom level; label and road rules for a night map | MIT |
| 5 | **takram three-geospatial** (atmosphere) and **three.js** | Physically based sky and limb glow for browser-drawn Earth frames | MIT |
| 6 | **globe.gl day-night example** | Short, readable shader for the terminator and city lights | MIT (code only) |
| 7 | **NASA Blue/Black Marble, Natural Earth** | Real Earth imagery and borders | NASA: generally not copyrighted, credit NASA; Natural Earth: public domain |
| 8 | **Apple iOS 27 UI kit** and product bezels | Correct system bars, sheets and glass | Apple licence: mockups of Apple-platform apps only |

### For the build

| # | Use | Why | Licence |
|---|---|---|---|
| 9 | **Xcode 27's own agent skills** (`swiftui-specialist`, `swiftui-whats-new-27`, accessibility trio) | Written by Apple | Licence not confirmed (ships inside Xcode) |
| 10 | **SwiftUI Pro** (twostraws) | Short, targets mistakes agents actually make | MIT |
| 11 | **MobileBuildMCP** (formerly XcodeBuildMCP) | Lets agents build, run and screenshot on the simulator | MIT |
| 12 | **mapbox-maps-ios** and its Examples | Our engine; examples cover globe-to-street flight and Metal layers on the globe | **Proprietary**, Mapbox terms |
| 13 | **Apple samples**: Landmarks (Liquid Glass), Creating visual effects with SwiftUI, Hello World | Best reference code for glass, shaders and Earth | Apple sample licence; read the file in each zip |
| 14 | **Inferno** and **Vortex** (twostraws) | Shaders and particles, copied in selectively | MIT |
| 15 | **Nuke** | Thumbnails and remote images | MIT |
| 16 | **GRDB**, plus **SQLiteData** if we want iCloud sync | Tens of thousands of photo locations need real queries | MIT |
| 17 | **GeoNames + Natural Earth + SwiftyH3** | On-device country and city lookup without rate limits | CC BY; public domain; Apache 2.0 |
| 18 | **swift-snapshot-testing, AccessibilitySnapshot, `performAccessibilityAudit`** | Keeps polish from regressing | MIT; Apache 2.0; built into Xcode |

**Skip:** superpowers (MIT, but engineering process, not design), Taste Skill (web-only, and it runs a Node script through a "Stop" hook), theme-factory (ten preset themes are the generic look), dpearson2699/swift-ios-skills (non-compete licence), Shimmer, confetti and bottom-sheet libraries (native equivalents exist), and any "awesome" list as a source of truth.

## The three findings that matter most

**1. Mapbox can probably carry our day/night Earth.** Its own `CustomLayerExample.swift` has a separate globe pipeline: it positions points in Earth-centred coordinates and reads `getTransitionPhase()`, the globe-to-flat blend. So night lights, a terminator, clouds and a better atmosphere can be drawn in Metal in the same scene as the map, then faded as we descend. The stock `Atmosphere()` gives a halo and stars; I found no documented day/night side. *My inference: feasible, but unproven at our quality. Make it the first engineering spike.*

**2. The one-zoom flight already exists as a sample.** `GlobeFlyToExample.swift` flies from zoom 1 to zoom 12.5 at 75° pitch over 12 seconds, with terrain. The Standard style takes a `.night` light preset. Version 11.37 (late 2026) also fixed map flicker in the globe-to-flat transition, so use that or newer.

**3. The recap video should not depend on Mapbox footage until someone reads the terms.** The Mapbox pages I could read do not cover it, and I did not get into the Product Terms PDF (20 Oct 2026). Safer plan: render the recap's Earth ourselves from public-domain imagery.

# Half A: Skills for AI agents

## Comparison

| Skill | Maker | What it does | Licence | Maturity | Mockups | Build |
|---|---|---|---|---|---|---|
| [frontend-design](https://github.com/anthropics/skills) | Anthropic | Art direction, anti-template rules | Apache 2.0 | Repo 198k stars (20 Nov) | **Yes** | No |
| canvas-design, algorithmic-art, theme-factory, web-artifacts-builder | Anthropic | Posters, generative art, preset themes, web bundles | Apache 2.0 | Same repo | Canvas: for a recap poster only | No |
| [Impeccable](https://github.com/pbakaus/impeccable) | Paul Bakaus | 24 commands, critique, 63 automatic slop checks | Apache 2.0 | v4.13.20; 128k (19 Dec) | **Yes, read** | Audit pass |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | Emil Kowalski (ex Vercel, Linear) | Motion craft and review | MIT | 58k (19 Nov) | **Yes** | Rules, not CSS |
| [Taste Skill](https://github.com/leonxlnx/taste-skill) | Leonxlnx | Website design kit | MIT | 2.6.0, 17 Dec 2026; 127k | Skip | Skip |
| [design-taste](https://github.com/h3nryprod01/design-taste) | Nguyễn Phú Cường | Merge of the three above | MIT | Stars not read | Read its `anti-slop.md` once | No |
| [Xcode 27 skills](https://www.avanderlee.com/ai-development/using-xcode-27s-agent-skills-in-claude-codex-and-cursor/) | Apple | SwiftUI, Dynamic Type, contrast, VoiceOver, device checks | Not confirmed | Ships with Xcode 27; up to 16 skills in 27.2 | No | **Yes** |
| [SwiftUI Pro](https://github.com/twostraws/SwiftUI-Agent-Skill) | Paul Hudson | Review rules for iOS 26+ | MIT | 6.4k (26 Oct) | No | **Yes** |
| [SwiftUI Expert](https://github.com/AvdLee/SwiftUI-Agent-Skill) | Antoine van der Lee | Performance, Instruments traces, SDK 27, glass | MIT | 3.9k, 327 commits (23 Nov) | No | Yes, for performance |
| [fwc-swiftui-skills](https://github.com/FloWritesCode/fwc-swiftui-skills) | Florian Schweizer | Glass, and **iPhone Duo** (fold) layouts | MIT | 476 (30 Nov) | Duo rules | Yes, for Duo |
| [platform-design-skills](https://github.com/ehmo/platform-design-skills) | ehmo | 67+ iPhone HIG rules | MIT | 637 (1 Nov) | Checklist | Optional |
| [mapbox-agent-skills](https://github.com/mapbox/mapbox-agent-skills) | Mapbox | iOS patterns, cartography, style quality, token security | MIT | 86 (10 Nov) | **Yes** | **Yes** |
| [writing-for-interfaces](https://github.com/andrewgleave/skills) | Andrew Gleave | Interface copy | MIT | Stars not read | Yes | Yes |
| [iOS Accessibility skill](https://github.com/dadederk/iOS-Accessibility-Agent-Skill) | Daniel Devesa | VoiceOver, Dynamic Type | MIT | 177; calls itself work in progress | No | Second to Apple's |
| [swift-ios-skills](https://github.com/dpearson2699/swift-ios-skills) | dpearson2699 | Broad iOS set | **PolyForm Perimeter (non-compete)** | Not read | Skip | Skip |

Best index: [twostraws/Swift-Agent-Skills](https://github.com/twostraws/Swift-Agent-Skills) (MIT, 2.9k). [Dimillian/Skills](https://github.com/Dimillian/Skills) (MIT, 4.0k) has a tidy glass checklist but overlaps SwiftUI Pro.

**Tools (MCP servers)**

| Tool | Use for us | Licence | Note |
|---|---|---|---|
| [MobileBuildMCP](https://github.com/getsentry/XcodeBuildMCP) | Build, run, tap, screenshot | MIT | Renamed; now under Sentry; 6.7k stars. Error telemetry goes to Sentry, with an opt-out |
| Apple `xcrun mcpbridge` | Xcode's own MCP bridge | Part of Xcode | Try this first; use MobileBuildMCP for gaps |
| [ios-simulator-mcp](https://github.com/joshuayoes/ios-simulator-mcp) | Simulator taps and accessibility tree | MIT | Versions before 1.3.3 had command-injection holes. Overlaps the two above |
| [Figma MCP](https://github.com/figma/mcp-server-guide) | Only if we move to Figma | No licence file; Figma Developer Terms | Starter, View and Collab seats: 6 tool calls a month |

## Rules worth adopting, from the actual texts

**From `frontend-design`.** It names the current AI looks. Those that threaten *us*:
- Near-black background with one acid-green or vermilion accent.
- Warm cream, high-contrast serif and terracotta: the obvious "travel journal" reflex.
- Content chopped into identical rounded cards, one radius everywhere, the same soft shadow.
- An all-caps, letter-spaced label above every heading; "A · B · C" meta lines; monospaced small data labels; "→" on buttons.
- Big number, small label, gradient accent. This is the default travel-stats screen, so ours needs another form.
- One italic or coloured word in a headline.

Its process: write a short plan (4 to 6 named colours, type roles, layout, principles), ask "would I have produced this for any similar brief?", revise, then draw. Spend boldness in one place. For us that is the Earth; everything else stays quiet.

**From the older Anthropic prompt** ([blog](https://claude.com/blog/improving-frontend-design-through-skills), [cookbook](https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics)): dominant colours with sharp accents beat evenly spread palettes; one well-staged moment beats scattered effects. *Do not adopt its ban on system fonts.* On iOS, San Francisco belongs in controls and body text; a second face may carry display moments.

**From Impeccable's iOS file:**
- The tell on iOS is "ported from a website": invented navigation bars, custom back gestures, web-shaped buttons.
- Reinventing platform controls for flavour is "the most common native slop".
- One tint colour for interaction, never decoration. 44 pt targets, 11 pt text floor, edge-swipe back always alive.

**From `anti-slop.md`:** two questions. Could someone guess the palette from the category alone ("travel, so blue and sand")? Then, could they guess it from the category plus what we avoided? Also: no fake-perfect numbers (1,847 photos, not 10,000).

**From Emil Kowalski's skills:**
- Decide by frequency. Things seen many times a day get little or no motion; rare moments (first globe reveal, recap) carry the delight.
- Every animation needs a named purpose: feedback, spatial consistency, state, explanation, avoiding a jolt.
- Never start from scale 0; start near 0.95 with opacity. Press feedback around 0.97 in 100 to 160 ms. Routine interface motion under 300 ms, sheets up to 500 ms.
- Springs for anything a finger can interrupt; bounce 0.1 to 0.3 at most.
- Panels grow from what opened them. For us: the place page grows out of its pin.

**From the SwiftUI skills:**
- One shared set of constants for spacing, radii and timings.
- Never use `UIScreen.main`: iPhone Duo has two displays. Use `ConcentricRectangle()` near screen or sheet edges.
- Every tappable thing is a `Button` with a text label. Reduce Motion swaps large movement for opacity. This applies directly to our globe flight.
- Glass cannot sample other glass: group neighbours in a `GlassEffectContainer`; apply `glassEffect` last; `.interactive()` only on controls that respond.

**From Mapbox's skills:** under about 100 pins, annotations are fine; beyond that use a `GeoJSONSource` with a `SymbolLayer`, which also clusters. On a night map, base roads stay neutral dark grey and colour is kept for our own data. Ignore its generic palettes.

**Where they conflict.** [swiftui-design-principles](https://github.com/arjitj2/swiftui-design-principles) recommends tracked uppercase labels and monospaced type everywhere, exactly the tells above, so skip it. The "no pure black" and "cards max 16 px radius" rules are web rules: space is black, and iOS corners follow the device.

# Half B: Repositories

## 1. Earth and globe

| Name | Use for us | Licence | Alive? | Caveat |
|---|---|---|---|---|
| [mapbox-maps-ios](https://github.com/mapbox/mapbox-maps-ios) | The engine. Read SpinningGlobe, GlobeFlyTo, CustomLayer, StandardStyleImport, 3D model examples | **Proprietary, Mapbox TOS**; ends if the account lapses | 11.37.1, 15 Dec 2026 | Billed by monthly active users; attribution required; SDK sends de-identified location data |
| [globe.gl](https://github.com/vasturiano/globe.gl), [three-globe](https://github.com/vasturiano/three-globe) | Terminator and city-light blend; clouds; arcs | MIT | 3.3k stars | Web only. Its cloud image comes from a repo with **no licence** (turban/webgl-earth): do not reuse |
| [three-geospatial](https://github.com/takram-design-engineering/three-geospatial) | Atmosphere and volumetric clouds for mockup frames | MIT | 3,356 commits; 1.8k | Beta; web only |
| [precomputed_atmospheric_scattering](https://github.com/ebruneton/precomputed_atmospheric_scattering) | Reference maths for the limb and sunset band | BSD 3-Clause | Not checked | Likely heavy for a phone |
| [UnrealEngineSkyAtmosphere](https://github.com/sebh/UnrealEngineSkyAtmosphere) | Faster modern method (Hillaire) to port to Metal | MIT | Not checked | HLSL, needs porting |
| [glsl-atmosphere](https://github.com/wwwtyro/glsl-atmosphere) | Smallest scattering shader | Public domain (Unlicense) | Not checked | First pass only |
| [Geographical-Adventures](https://github.com/SebLague/Geographical-Adventures) | Stylised real-geography globe game | MIT | Not checked | Unity |
| [threejs-earth](https://github.com/bobbyroe/threejs-earth) | Tutorial-sized layered Earth | MIT (code) | Tutorial | Textures from Planet Pixel Emporium, which states no licence |
| Apple [Hello World](https://developer.apple.com/documentation/visionos/world.md) | RealityKit Earth with lit clouds and night-side lights | Not confirmed | Updated for visionOS 26 | visionOS project; check asset terms in the zip |
| [Cesium](https://github.com/CesiumGS/cesium) | Reference for planet-scale precision | Apache 2.0 | 2026 copyright date | Web; do not adopt |
| [MapLibre Native](https://github.com/maplibre/maplibre-native) | Open fallback, later | BSD 2-Clause | News Aug 2026 | **Globe not shipped as of Aug 2026**; a 30,000-line pull request was open |
| [Graviton](https://github.com/DJBen/Graviton) | Star maps | **GPL-3.0** | Not checked | **Do not copy** |

**Imagery**

| Source | Terms | Note |
|---|---|---|
| NASA Blue Marble / Black Marble | "Generally are not subject to copyright in the United States"; credit NASA; no logo, no implied endorsement | The page describes educational and informational use and sets endorsement limits on commercial use. Third-party images on NASA sites are excluded |
| [Natural Earth](https://github.com/nvkelso/natural-earth-vector) | Public domain, commercial use included | Best source for borders and coastlines |
| [live-cloud-maps](https://github.com/matteason/live-cloud-maps) | CC0, but must show "Contains modified EUMETSAT data" | Updated every 3 hours; poles are mirrored, occasional holes. Cache it on our server; no uptime promise. Today's real clouds would be a lovely detail |

**MapKit as fallback.** The confirmed 3D option is realistic elevation. An Apple forum question about using iOS 27's new 3D city imagery in third-party apps had no answer, so do not design around it.

## 2. Camera, transitions, clustering

| Name | Use for us | Licence | Alive? | Caveat |
|---|---|---|---|---|
| Mapbox examples: [fly-to](https://docs.mapbox.com/ios/maps/examples/fly-to.md), camera-animators, viewport, cluster-point-annotations, 3D-lights | Copy the patterns | Mapbox TOS | Current | Give cluster circles emissive strength 1 or they go black at night (now the default) |
| [supercluster](https://github.com/mapbox/supercluster) | Reference algorithm | ISC | Not checked | JavaScript. I found no maintained Swift port; Mapbox clusters natively |
| [ClusterMap](https://github.com/vospennikov/ClusterMap) | Clustering if we fall back to MapKit | MIT | 3.0.0, autumn 2026 | Not needed with Mapbox |

Photo pins: draw thumbnails with their ring into images for the symbol layer; reserve native view annotations for the selected pin and its neighbours.

## 3. SwiftUI motion and polish

| Name | Use for us | Licence | Alive? | Verdict |
|---|---|---|---|---|
| Apple [Landmarks](https://developer.apple.com/tutorials/data/documentation/swiftui/landmarks-building-an-app-with-liquid-glass.md) | Glass bars, morphing badges, extended images | Sample licence, not read | Updated for iOS 27 | **Use** |
| Apple: Creating visual effects; Controlling timing and movements; Composing advanced graphics effects | Shaders, scroll effects, phase and keyframe animation | As above | Current library | **Use** |
| [Inferno](https://github.com/twostraws/Inferno) | Transition and light shaders | MIT | Touched about May 2026; release 1.1.0 is about 3 years old | **Copy single shaders** |
| [Vortex](https://github.com/twostraws/Vortex) | Particles for one rare moment | MIT | 1.0.6, Nov 2026 | **Use sparingly** |
| [Pow](https://github.com/EmergeTools/Pow) | Ready-made effects | MIT (was paid) | 1.0.6, about 10 months old | Look, borrow one; its effects are recognisable |
| [Transmission](https://github.com/nathantannar4/Transmission) | Interactive custom presentations | BSD 2-Clause | 2.18.0, Sep 2026 | Only if native zoom transitions fall short |
| [Wave](https://github.com/jtrivedi/Wave), [Motion](https://github.com/b3ll/Motion) | Interruptible springs | MIT; BSD 2-Clause | Code about 2 years old | Skip; SwiftUI springs retarget |
| [Lottie](https://github.com/airbnb/lottie-ios) | After Effects playback | Apache 2.0 | 4.6.1; active Dec 2026 | Only with a motion designer |
| [Rive](https://github.com/rive-app/rive-ios) | Interactive vector animation | MIT runtime | 6.32.1, Dec 2026 | Free-plan exports show a Rive splash; Cadet is $17 a seat a month |
| [Pulsar](https://github.com/software-mansion/pulsar) | Haptic patterns and presets | MIT | iOS 1.4.0; 467 stars | Good for design; ship native Core Haptics |
| [Haptica](https://github.com/efremidze/Haptica) | Haptic wrapper | MIT | Over a year quiet | Skip; `sensoryFeedback` covers it |
| [ConfettiSwiftUI](https://github.com/simibac/ConfettiSwiftUI), [Shimmer](https://github.com/markiv/SwiftUI-Shimmer), [BottomSheet](https://github.com/lucaszischka/BottomSheet) | As named | MIT | 11 months; 2 years; release 3 years | Skip; cliché or native now |
| [Nuke](https://github.com/kean/Nuke) | Image pipeline | MIT | 13.2.3 and 14.0 RC, Nov 2026 | **Use** |
| [Kingfisher](https://github.com/onevcat/Kingfisher) | Same job | MIT | 8.17.2, Dec 2026 | Equal choice; pick one |

Local photo thumbnails should come from PhotoKit's own caching manager, not Nuke.

## 4. Photos and places

| Name | Use for us | Licence | Alive? | Caveat |
|---|---|---|---|---|
| Apple PhotoKit samples (Browsing and modifying photo albums; Bringing Photos picker to SwiftUI) | Library access, change tracking, limited access | Sample licence, not read | In library | `PHAsset.location` gives coordinates without opening files |
| [GRDB](https://github.com/groue/GRDB.swift) | Main store | MIT | 7.12.1, Nov 2026; 8.8k | None serious |
| [SQLiteData](https://github.com/pointfreeco/sqlite-data) | SwiftData-like layer with CloudKit sync | MIT | 1.13.0, autumn 2026 | Young; built for exactly this gap |
| [NSHipster/DBSCAN](https://github.com/NSHipster/DBSCAN) | Reading only | MIT | **Archived** | Write our own small time-and-distance clusterer |
| [SwiftyH3](https://github.com/pawelmajcher/SwiftyH3) | "How much of the world have I seen" cells; fast grouping | Apache 2.0 | 0.6.0, Aug 2026 | Only 21 stars. [uber/h3](https://github.com/uber/h3) (Apache 2.0) is the safe C fallback |
| [GeoNames](http://www.geonames.org/export/) | Offline city names | CC BY; commercial use allowed | Daily dump | Visible credit needed |
| [Who's On First](https://github.com/whosonfirst-data/whosonfirst-data) | Neighbourhoods and region hierarchy | Mixed: CC0 plus source licences | Not checked | Linking to the licence is required; check each source |
| [Foursquare OS Places](https://docs.foursquare.com/data-products/docs/access-fsq-os-places) | Restaurants, museums, stadiums | Apache 2.0, attribution and NOTICE | Portal releases since Oct 2025 | Needs an account and token; server-side only |

**Design consequence.** Apple's reverse geocoder throttles: a developer logged a limit of 50 requests in 60 seconds, and an Apple engineer believes old and new APIs have similar limits. A 20,000-photo library cannot be named live. Resolve countries and cities on the device first so the globe fills at once, then name places slowly, most-visited first.

## 5. Recap video

| Name | Use for us | Licence | Alive? | Caveat |
|---|---|---|---|---|
| Apple [AVVideoCompositionCoreAnimationTool](https://developer.apple.com/documentation/avfoundation/avvideocompositioncoreanimationtool.md) | Titles over video | System API | Current | Uses the video's clock; avoid layers tied to UIViews |
| Apple sample: Editing and playing HDR video | Metal frames into a custom compositor | Sample licence, not read | In library | Best starting point for our own look |
| [AsyncGraphics](https://github.com/heestand-xyz/AsyncGraphics) | Metal image and video effects in Swift | MIT | 3.3.1, 2026 | Useful for prototypes |

Recommendation: render offline, frame by frame, with Metal into `AVAssetWriter`, using our own Earth.

## 6. Quality tooling

| Name | Use | Licence | Alive? |
|---|---|---|---|
| [swift-snapshot-testing](https://github.com/pointfreeco/swift-snapshot-testing) | Pixel checks per screen, text size and appearance | MIT | 1.19.7, autumn 2026 |
| [AccessibilitySnapshot](https://github.com/cashapp/AccessibilitySnapshot) | Pictures of what VoiceOver sees | Apache 2.0 | 0.13.1, autumn 2026 |
| [`performAccessibilityAudit`](https://developer.apple.com/documentation/accessibility/performing-accessibility-audits-for-your-app.md) | Contrast, hit area, clipped text and Dynamic Type checks in UI tests | Built in | Current |
| [SwiftFormat](https://github.com/nicklockwood/SwiftFormat) / [SwiftLint](https://github.com/realm/SwiftLint) | Style | MIT | 0.64.8, 6 Dec 2026 / 0.65.1 |

A globe is invisible to VoiceOver unless we design for it. Plan an equivalent list of places from the start; judges notice.

## 7. Design references

| Source | Terms | Verdict |
|---|---|---|
| Apple [Design Resources](https://developer.apple.com/design/resources/) (iOS 27 kits for Figma and Sketch, Icon Composer, SF Symbols 27, bezels) | Mockups for Apple platforms only; no embedding, extracting or redistribution (2023 licence). Bezels follow Apple's marketing guidelines | **Use.** The iOS 26 kit is no longer listed |
| SF Symbols | Not in app icons, logos or trademarks | Draw our own icon and custom place symbols |
| San Francisco fonts | Separate licence. Forum answer: downloaded files for mockups only | In browser mockups use `system-ui`; never bundle the file |
| [Mobbin](https://mobbin.com/mcp.md) | Paid plan (Pro and up) for agent access | Worth one month for flows |
| [ScreensDesign](https://screensdesign.com/mcp) | Research needs Pro | 3,000+ iOS apps with **video recordings**; better than Mobbin for motion |
| Lapa, Godly | Websites | Skip |

## Instructions found in pages, ignored

- READMEs with install commands, newsletter sign-ups and donation links.
- SwiftUI Expert tells agents to recommend its author's app, RocketTrace, once per conversation. Strip that line if we adopt it.
- Impeccable runs a bundled script each session and can tell the agent to send only an update message and stop. Read its text files; do not run the launcher without review.
- Taste Skill registers a hook that runs a script when the agent stops.

## Not verified

- Mapbox Product Terms on video, sharing, caching and offline use; the size of the free tier. **Read the PDF before the recap is designed around map footage.**
- Quality and frame rate of a custom night-side layer on the Mapbox globe.
- Licence text of Xcode's skills and of the Apple samples above. (`apple/sample-food-truck` carries a permissive, MIT-style text; others may differ.)
- Exact Black Marble and Blue Marble download files and resolutions; the NASA feature page now redirects.
- Last-commit dates for GitHub repos (GitHub disallowed reading commit pages), and anything marked "not checked" or "not read".
- From memory: that SwiftUI springs, `sensoryFeedback`, sheet detents, zoom transitions and PhotoKit caching replace the skipped libraries; that Pow was once paid.
- Refused or failed: shell access to github.com, its API and docs.mapbox.com (public pages read through the web reader instead), and Swift Package Index pages for Pulsar and DBSCAN.

## Sources

All repositories, docs and tools are linked where they appear; for each repo I read LICENSE and README (and SKILL.md for skills) on raw.githubusercontent.com. Also read:

- Anthropic: claude.com/blog/improving-frontend-design-through-skills; platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics
- Xcode skills: avanderlee.com; blakecrosley.com/blog/xcode-27-agent-skills-export
- Mapbox: docs.mapbox.com/ios/maps (llms.txt, projections, custom-layer, rotating-globe, pricing); docs.mapbox.com/help/dive-deeper/attribution; mapbox.com/legal (tos, product-terms, public-use); mapbox-maps-ios CHANGELOG and example sources
- MapLibre: globe roadmap; August 2026 newsletter
- Imagery: nasa.gov/nasa-brand-center/images-and-media; earthobservatory.nasa.gov/ImageUse; svs.gsfc.nasa.gov/12573; planetpixelemporium.com/earth.html
- Places: foursquare.com (Evolving FSQ Open Source Places)
- Apple: Design Resources License (21 June 2023); HIG SF Symbols; sample code library; MKReverseGeocodingRequest; forum threads 795522, 840376, 719561
- Packages: swiftpackageindex.com; rive.app/docs/account-admin/pricing
