# Map, Places list and adding a place

Covers what zooming in can look like, how to colour the map, the Places list and the add flow. I opened 74 pages (many as stored copies, most dated November or December 2026) and looked at the version 3 screens, including round 2. No code was run and nothing was tested on a phone. Facts come from pages read today unless tagged **[earlier]** (read in `02-globe-map-tech.md`) or **[my view]**.

## "What does it look like when you zoom in? Does it show buildings?"

**Yes, it can, in one smooth pinch from the coloured globe to streets with 3D buildings. For that I would use Mapbox.** It is free until 25,000 people use the app in a month.

| Engine | World | Country | City | Cost | Verdict |
|---|---|---|---|---|---|
| **Mapbox Standard** | Globe is the default. Countries fill from a free Mapbox set; states need our own border file | Globe flattens by itself as you zoom | Simple 3D blocks, plus over 10,000 detailed landmarks in 370 cities. Day, dusk and night looks; colours can be changed | Free to 25,000 users a month, then $4 per 1,000 | **Pick this** |
| **Apple MapKit** | Globe only in the satellite styles. Developers report that the drawn map stays flat. Coloured countries on the globe: no proof found | Colouring works, but at the wrong layer setting it turns off 3D | Beautiful in 41 listed cities; flat ground elsewhere. Look Around photos in some places | No published fee found | Good and free, but it looks like Apple Maps |
| **MapLibre + open tiles** | Globe on iPhone is still a test release (latest 2 Nov 2026); not in stable 7.1.0 | Full colour control | Plain blocks from OpenStreetMap | Free. OpenFreeMap has no uptime promise and may close without notice | Later escape route |
| **Google 3D Maps** | Can draw polygons; globe not confirmed | Satellite photo look | Real photographed cities [earlier] | Free to 5,000 users a month, then $7 per 1,000 | Wrong look, dearest |

**One warning about the round 2 Lisbon mockup.** The red-roofed, hand-drawn city is an illustration. Expect plainer, one-colour buildings with the famous ones modelled in detail [my view]. Show the owner a real Mapbox capture of Lisbon, Chicago and one small town before promising the look.

## Ideas, ranked

1. **Counts that steer the map** (Map). Centre three equal columns: **19 countries, 23 states, 164 cities**. Tap *states* and the globe flies to the US with its states coloured; tap *countries* to go back out; tap *cities* to bring up the pins. When you zoom into Europe or Portugal, the same spot shows that place's count. This gives a states mode with no new button. *From:* [Been](https://justuseapp.com/en/app/680148327/been/reviews) reviewers ask for plain counts like "34/57"; [Visited](https://justuseapp.com/en/app/846983349/visited-map-where-i-ve-been/reviews) reviewers miss a states map. **Cheap.** Risk: it must look tappable.

2. **Colour, then pins, then streets** (Map). One recipe for the whole zoom:
   - *World:* solid coloured countries, small dots.
   - *Country:* paler fill, named pins, clusters.
   - *City:* no fill, only a coloured border fading out; full pins, streets and buildings.

   Fade the fill while the globe is flattening (around zoom 6 [earlier]) so nobody notices the change; buildings start near zoom 15. *From:* Mapbox's [zoom-switching example](https://docs.mapbox.com/mapbox-gl-js/example/updating-choropleth.md), [building example](https://docs.mapbox.com/ios/maps/examples/building-extrusions.md) and Apple's indoor-map advice to [adjust detail by zoom](https://developer.apple.com/design/human-interface-guidelines/maps.md). **Medium.**

3. **The country is a coloured header that sticks** (Places). "United States" set large on its continent colour with "66 cities, 23 states"; its places sit below in quiet rows. While scrolling, the header shrinks to a slim strip and stays until the next country pushes it away. The solid colour also avoids a known iOS 26 fault where pinned headers [overlap the text](https://developer.apple.com/forums/thread/795159). **Cheap.** Layouts below.

4. **Type a place, get it instantly, even on a plane** (Add). Ship a city list inside the app instead of asking an online service. "Kyo" shows Kyoto, Japan, with its country colour; one tap adds it. For a café or a beach, drop a pin and name it yourself. *From:* Visited reviewers could not find [Hamburg or Seattle](https://justuseapp.com/en/app/846983349/visited-map-where-i-ve-been/reviews), and a [Been](https://apps.apple.com/app/id680148327) reviewer says many cities are missing and cannot be added. **Medium.** Uses [GeoNames](http://www.geonames.org/export/), which allows commercial use with a credit.

5. **Colour spreads from the pin** (Add). Drop the first pin in a new country and its colour floods out from the pin to the border, the count ticks up, and a short "Kyoto added, Undo" appears. A second city in Japan only drops the pin. *From:* Apple's rule to [show the result of undo](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo.md); the motion is my idea. **Medium.** Needs a plain fade for Reduce Motion.

6. **"Tick everywhere you've been"** (Add, first run). One long list by continent, with the globe colouring in behind it at each tap; US states next. Most people could fill in years of travel in a minute or two [my view]. No dates asked. *From:* tapping countries off is what [Been](https://justuseapp.com/en/app/680148327/been/reviews) and Visited reviewers praise most; Pin Traveler added a [swipe mode](https://apps.apple.com/app/id1335839375) for adding quickly. **Medium.**

7. **Pale country, bold states** (Map). Once you have been to any US state, the whole country gets a light coral wash and visited states get full coral. Now the US reads as visited, and you can still see what is left. *From:* a Been reviewer complains that [one state marks the whole country](https://justuseapp.com/en/app/680148327/been/reviews); Visited users want shaded progress instead of grey. **Cheap.**

8. **Two shades per continent** (Map). Coral Canada beside coral Mexico is fine, but in Europe neighbours melt into one yellow shape. Alternate two close shades so that neighbours rarely match, and keep the white border. *From:* Mapbox's country data already gives each country a [colour group from 1 to 6](https://docs.mapbox.com/data/tilesets/reference/mapbox-countries-v1.md) that no neighbour shares; [Esri](https://www.esri.com/arcgis-blog/products/arcgis-pro/mapping/color-theorem-maps) gives the reason. **Cheap.** A third shade may be needed where many countries meet; check by eye.

9. **Fix the palette for colour-blind people** (Whole app). My own simulation of the current colours: Europe's yellow and Africa's orange become nearly the same for the most common type of colour blindness, and coral and green move close too. White borders on yellow have only 1.6:1 contrast. Shift orange darker, add a thin dark line outside the white border, and always print the place name. *From:* [vary lightness more than hue](https://spatialturn.github.io/DataVisualization/accessibility.html); a colour-blind [Visited](https://justuseapp.com/en/app/846983349/visited-map-where-i-ve-been/reviews) user complains about its colours. **Cheap.**

10. **Tap a country, get a small card** (Map, Add). A low card above the tab bar: "Portugal, 6 cities, first in 2016". Tap it to open that country in Places. On a country you have not visited, it offers one button: "I've been here". Outline the selected country as well as brightening it, as [Apple advises](https://developer.apple.com/design/human-interface-guidelines/maps.md). **Cheap.** Use a card, not a tall sheet, so the map stays visible.

11. **Small countries get a dot** (Map). Singapore or Malta would be invisible on the globe, so a visited tiny country also gets a coloured dot that is easy to tap. *From:* a Swiss newspaper's phone-map study with [333 readers](https://jonasoesch.ch/articles/thematic-worldmaps-on-mobile/), where a layout that enlarged small countries raised correct answers from 72% to 87%; [Natural Earth](https://www.naturalearthdata.com/downloads/50m%20-cultural-vectors/) ships ready-made points for them. **Cheap.**

12. **"When?" is optional, and a year is enough** (Add). After adding, offer *This year*, *Pick a year* and *Not sure*. Never block on it. Places with no year simply show no year. *From:* [Worldly](https://apps.apple.com/app/id6753927223) handles dated and undated trips; Visited users ask for dates. **Cheap.**

13. **Fold any country with a tap** (Places). Tap the header to fold it; the app remembers. A long US list then never buries Peru. The menu offers three orders only: continent, most recent, A to Z. *From:* SwiftUI has [collapsible sections](https://developer.apple.com/documentation/swiftui/section.md), though only its sidebar list style draws the arrow for you. **Cheap.**

14. **Swipe or long-press a place** (Places). Swipe to delete, with undo; long-press for *Show on map*, *Change year*, *Delete*. No Edit mode. *From:* Apple Maps removes [visited places with a swipe](https://9to5mac.com/2026/03/19/ios-26s-new-apple-maps-feature-has-quickly-become-a-favorite/); a Visited user hates needing [edit mode](https://justuseapp.com/en/app/846983349/visited-map-where-i-ve-been/reviews) just to look. **Cheap.**

15. **Quiet map with your places only** (Map). Hide shops, transit and restaurants at every zoom. Show your pins, city names and street names. *From:* Mapbox has [switches for each label type](https://docs.mapbox.com/map-styles/standard/guides); Apple recommends a [muted map](https://developer.apple.com/design/human-interface-guidelines/maps.md) under rich content. **Cheap.**

16. **Clusters that fly open** (Map). Nearby pins join into one with a number; a tap flies in until they separate. *From:* [Mapbox's own example](https://docs.mapbox.com/ios/maps/examples/cluster-point-annotations.md) does exactly this. **Cheap.**

17. **Flatten the globe** (Map). A globe hides half of your places. One small button turns it into a flat world with everything in view, which is also the picture people will share. *From:* [Been](https://apps.apple.com/app/id680148327) and [Worldly](https://apps.apple.com/app/id6753927223) offer both; a 2022 [Pin Traveler](https://apps.apple.com/app/id1335839375) reviewer could not see all pins at once. **Medium.** Leave it for later if the Map must stay at zero buttons.

### Three layouts for Places

Round 2's `02-places.png` already moves this way, and I would keep it.

**A. Header and rows (recommended).** A full-width colour block with the country at 28 to 34 pt, the count line and one sticker. Below it, dark rows: for the US, one row per **state** with its cities in grey underneath; elsewhere, one row per **city**. Year at the right. Four rows, then "19 more states", which opens **in place** instead of a new screen.

**B. Printed index.** Same header, but no rows, lines or arrows. Under it, running text as in the back of an atlas:
> **Illinois** Chicago, Galena, Springfield
> **New York** Hudson, Ithaca, New York

The most compact and the least like a settings screen. Small tap areas are its weakness, so a tap on a state's paragraph opens that state.

**C. Spines.** Every country is one bold colour bar, name left, city count right, all folded: 19 countries in about a screen and a half. Tap one and it opens where it is, as in A. This borrows Flighty's [one line per flight](https://developer.apple.com/news/?id=970ncww4) rule.

**My pick:** A with idea 13's folding, so the folded state *is* C. Order countries by most places first inside each continent. Skip the A to Z scrubber: Apple says not to combine it with [arrows at the row ends](https://developer.apple.com/design/human-interface-guidelines/lists-and-tables.md), and 19 countries do not need it.

## What to avoid

- **Losing people's places.** Reviews of data vanishing are the ones that sting most, in both [Visited](https://justuseapp.com/en/app/846983349/visited-map-where-i-ve-been/reviews) and [Been](https://apps.apple.com/app/id680148327). Save on the phone at once and back up through iCloud.
- **Silent rules about what counts.** Puerto Rico as a country annoys users of [both](https://justuseapp.com/en/app/680148327/been/reviews) [apps](https://justuseapp.com/en/app/846983349/visited-map-where-i-ve-been/reviews). Official lists run from [193 UN members to 249 ISO codes](https://www.naturalearthdata.com/about/disputed-boundaries-policy/). Pick one, state it in one line, and still let people add Puerto Rico as a place.
- **Online place search as the backbone.** Mapbox's free results [may not be stored](https://docs.mapbox.com/help/dive-deeper/understand-temporary-vs-permanent-geocoding.md); storable ones cost [$5 per 1,000 with no free tier](https://www.mapbox.com/pricing). Apple's results may only be shown on an Apple map, and storing them is doubtful [earlier]. Apple's city results can also arrive [without a stable ID](https://developer.apple.com/forums/thread/764820).
- **Charging for states or cities.** [Worldly](https://apps.apple.com/app/id6753927223), [Been](https://apps.apple.com/app/id680148327) and [Visited](https://apps.apple.com/app/id846983349) lock parts of this, and a Visited user is angry that counties already entered were hidden. States and cities are this owner's core ask.
- **"Lived", "want to go" and tags in version one.** Each adds a choice to every single add. If one comes later, make it "want to go", drawn as a hollow pin.
- **Building a custom map engine for charm.** [Zenly](https://techcrunch.com/2022/05/18/social-maps-app-zenly-rolls-out-its-own-maps/amp/) made a lovely toy-like world, but wrote its own engine in C and C++. Big work.
- **GADM borders.** The licence bars [commercial use without permission](https://gadm.org/license.html).

## Evidence

| Topic | What I read |
|---|---|
| Apple's own rival | Visited Places in Maps lists by category, city and month, but you [cannot add a place by hand](https://www.popsci.com/diy/apple-maps-visited-places/), no country count is described, and it is [not offered in the EU](https://heise.de/-11077230). **Adding by hand and counting are exactly this app's gap.** |
| MapKit | [No June 2026 entry](https://developer.apple.com/documentation/updates/mapkit.md) in Apple's list of MapKit changes. An Apple engineer: overlays above labels [force the map flat](https://developer.apple.com/forums/thread/825523); placed above roads, lines keep 3D. Drawn style flat at globe scale: [2026 report](https://developer.apple.com/forums/thread/823043), no Apple reply |
| Mapbox | Official iPhone example [colours countries](https://docs.mapbox.com/ios/maps/examples/data-join.md) from the free set. An unofficial [web project](https://mintlify.com/elliotleelewis/been/concepts/map-integration) already combines visited fills, a globe and 3D buildings from zoom 15 |
| Buildings | Mapbox: [370 cities](https://mapbox.com/blog/global-cities-3d-landmarks). Apple: [41 cities](https://9to5mac.com/2026/10/14/apple-maps-launches-detailed-city-experience-in-austin-texas/), [flat ground elsewhere](https://developer.apple.com/videos/play/wwdc2022/10035/?time=1440) |
| Patterns on fills | Best kept for [flagging exceptions](https://datawrapper.de/blog/pattern-overlay-in-choropleth-maps). Use borders, shades and names here instead |

**Border and name data**

| Source | Terms | Use |
|---|---|---|
| Natural Earth | Public domain [earlier] | States, tiny countries, country shapes for stickers |
| Mapbox Countries | Free to Mapbox users | Country fills on the map |
| GeoNames | CC BY, credit needed, commercial use allowed | City search |
| geoBoundaries | README says CC BY 4.0 / ODbL; LICENSE file not read | Only if more regions are added |
| GADM | No commercial use without permission | Do not use |
| Who's On First | Mixed [earlier] | Not needed |

**First test, about three days** [my view]: a bare Mapbox globe with 19 filled countries, 23 states and 164 pins, pinched down to Lisbon and back. If it feels right, the engine question is closed.

## Not verified

- How any of these engines looks, feels or heats up on a real phone; whether MapKit can keep filled countries on its globe.
- What ordinary Mapbox buildings look like city by city, and whether the globe can flatten with an animation.
- MapKit being free without limits: I found no Apple price page.
- Whether Google's 3D SDK zooms out to a full globe; its overview page could not be fetched.
- GeoNames city counts and file size (the readme blocks automated reading), so the size of the built-in list is unknown.
- Review pages on justuseapp.com are a third party's copies without individual dates; some complaints may be old or fixed.
- My colour-blind check used a standard formula on the six flat colours and a guessed sea blue, not the shaded map.
- Contacts, Apple Music, Things, Letterboxd, Airbnb, Find My, Wanderlog, Felt, Strava, Atlas Obscura and Fog of World: not researched; the shared page limit ran out twice.

## Sources

Every page opened.

**Apple:** [forum 823043](https://developer.apple.com/forums/thread/823043), [forum 825523](https://developer.apple.com/forums/thread/825523), [forum 760542](https://developer.apple.com/forums/thread/760542), [forum 764820](https://developer.apple.com/forums/thread/764820), [forum 795159](https://developer.apple.com/forums/thread/795159), [overlays](https://developer.apple.com/documentation/mapkit/displaying-overlays-on-a-map.md), [search completer](https://developer.apple.com/documentation/mapkit/mklocalsearchcompleter.md), [MapKit updates](https://developer.apple.com/documentation/updates/mapkit.md), [WWDC22 MapKit](https://developer.apple.com/videos/play/wwdc2022/10035/?time=1440), [section index](https://developer.apple.com/documentation/swiftui/view/sectionindexlabel(_:).md), [Section](https://developer.apple.com/documentation/swiftui/section.md), [HIG lists](https://developer.apple.com/design/human-interface-guidelines/lists-and-tables.md), [HIG maps](https://developer.apple.com/design/human-interface-guidelines/maps.md), [HIG undo](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo.md), [Behind the Design: Flighty](https://developer.apple.com/news/?id=970ncww4), [Apple Maps](https://www.apple.com/maps/)

**Mapbox:** [pricing](https://www.mapbox.com/pricing), [Standard](https://docs.mapbox.com/map-styles/standard/guides), [Countries](https://docs.mapbox.com/data/tilesets/reference/mapbox-countries-v1.md), [data join](https://docs.mapbox.com/ios/maps/examples/data-join.md), [buildings](https://docs.mapbox.com/ios/maps/examples/building-extrusions.md), [clusters](https://docs.mapbox.com/ios/maps/examples/cluster-point-annotations.md), [projections](https://docs.mapbox.com/ios/maps/guides/projections.md), [globe](https://docs.mapbox.com/mapbox-gl-js/guides/globe.md), [zoom switching](https://docs.mapbox.com/mapbox-gl-js/example/updating-choropleth.md), [geocoding storage](https://docs.mapbox.com/help/dive-deeper/understand-temporary-vs-permanent-geocoding.md), [landmarks](https://mapbox.com/blog/global-cities-3d-landmarks), [unofficial Been web project](https://mintlify.com/elliotleelewis/been/concepts/map-integration)

**Google, MapLibre:** [3D SDK](https://developers.google.com/maps/documentation/maps-3d/ios-sdk), [quick reference](https://developers.google.com/maps/documentation/maps-3d/ios-sdk/quick-reference), [billing](https://developers.google.com/maps/documentation/maps-3d/ios-sdk/usage-and-billing), [prices](https://developers.google.com/maps/billing-and-pricing/pricing?hl=ru), [MapLibre releases](https://github.com/maplibre/maplibre-gl-native-distribution/releases), [globe issue](https://github.com/maplibre/maplibre-native/issues/3161), [roadmap](https://maplibre.org/roadmap/maplibre-native/globe-view), [newsletters](https://maplibre.org/categories/newsletter), [OpenFreeMap terms](https://openfreemap.org/tos/)

**Data, colour:** [GeoNames](http://www.geonames.org/export/), [GADM](https://gadm.org/license.html), [geoBoundaries](https://github.com/wmgeolab/geoboundaries), [Natural Earth 50m](https://www.naturalearthdata.com/downloads/50m%20-cultural-vectors/), [disputed borders](https://www.naturalearthdata.com/about/disputed-boundaries-policy/), [Datawrapper patterns](https://datawrapper.de/blog/pattern-overlay-in-choropleth-maps), [Datawrapper choropleths](https://www.datawrapper.de/academy/what-to-consider-when-creating-choropleth-maps), [Esri](https://www.esri.com/arcgis-blog/products/arcgis-pro/mapping/color-theorem-maps), [map accessibility](https://spatialturn.github.io/DataVisualization/accessibility.html), [phone world maps](https://jonasoesch.ch/articles/thematic-worldmaps-on-mobile/), [note on it](https://notes.billmill.org/link_blog/2025/05/World_map_design_for_mobile.html)

**Apps:** [Been](https://apps.apple.com/app/id680148327), [Been reviews](https://justuseapp.com/en/app/680148327/been/reviews), [Visited](https://apps.apple.com/app/id846983349), [Visited reviews](https://justuseapp.com/en/app/846983349/visited-map-where-i-ve-been/reviews), [Pin Traveler](https://apps.apple.com/app/id1335839375), [Polarsteps](https://apps.apple.com/us/app/polarsteps/id947925763), [its 2026 release](https://www.polarsteps.com/summer-release), [its 2025 release](https://www.polarsteps.com/news/polarsteps-summer-2025-release-is-here), [Mapstr](https://apps.apple.com/us/app/id917288465), [Corner](https://apps.apple.com/app/id1668282277), [Worldly](https://apps.apple.com/app/id6753927223), [Globly](https://apps.apple.com/us/app/globly/id6760666141), [Globe](https://apps.apple.com/us/app/-/id6451071849), [Mapped Out](https://apps.apple.com/us/app/id6755650517), [Umbra Sphere](https://apps.apple.com/app/id6753129532), [Been Atlas](https://apps.apple.com/us/app/-/id6760140195)

**Press:** [Visited Places praise](https://9to5mac.com/2026/03/19/ios-26s-new-apple-maps-feature-has-quickly-become-a-favorite/), [MacRumors](https://www.macrumors.com/guide/ios-26-maps/), [PopSci](https://www.popsci.com/diy/apple-maps-visited-places/), [heise](https://heise.de/-11077230), [iOS 27 Maps](https://9to5mac.com/2026/08/10/heres-everything-new-for-apple-maps-in-ios-27/), [Local Lists](https://www.idownloadblog.com/2026/09/16/local-lists-apple-maps/), [Austin 3D](https://9to5mac.com/2026/10/14/apple-maps-launches-detailed-city-experience-in-austin-texas/), [Flighty Passport](https://9to5mac.com/2026/12/09/flighty-passport-recaps-your-year-of-travel-and-compares-it-with-others/), [Zenly](https://techcrunch.com/2022/05/18/social-maps-app-zenly-rolls-out-its-own-maps/amp/), [Snap Footsteps](https://techcrunch.com/2024/09/30/snapchats-new-footsteps-feature-tracks-your-location-history)
