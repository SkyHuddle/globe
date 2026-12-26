# 03. Turning photo coordinates into places

Research date: 24 December 2026. Planning only.

**How to read the evidence tags**
- **[R]** page read for this report. **[R-raw]** I searched the full page text directly. **[S]** search snippet or title only. **[I]** my inference or arithmetic. **[E]** my estimate, not a measurement.
- Most [R] pages were read through a tool that extracts answers from the page and sometimes serves a stored copy. Copy dates are in Sources. Wording in quote marks came through that tool, except [R-raw] quotes. Re-read exact wording before relying on it legally.
- Numbers in square brackets, such as [12], point to the Sources table.

## Headlines

1. **Country, state and city: do it on the phone with bundled boundary data.** Apple's geocoder is network-based, throttled at about 50 requests a minute (observed), and not meant for bulk use.
2. **Apple's licence is the biggest design constraint found.** Apple place data may be shown only with an Apple map, may not be stored beyond temporary use, and may not feed a derived database. Apple does show developers storing its Place IDs. **If the globe is custom-drawn rather than MapKit, Apple place names cannot appear on it.**
3. **Google Places is a poor fit.** Its content may not be used with a non-Google map, and it costs about $64 to $160 for one user's first import at list price.
4. **Best base for venues: Foursquare Open Source Places** (about 109.6 million places, Apache 2.0, monthly). Names can be stored for good, and it keeps closed places with a closing date, which 15-year-old photos need.
5. **Taking the nearest venue is often wrong.** Published tests put the nearest place as the right one anywhere from 17.5% to 90% of the time, depending on density.
6. **Expected result [E]: about 15 to 25% of all photos auto-matched to a named place, 20 to 30% with a good suggestion to confirm, 50 to 60% at city or neighbourhood level only** (including home, work and street photos).

---

## 1. Findings

### 1.1 Country, state and city from coordinates

**Platform today**
- The latest iOS on Apple's update page is **27.3.1**, a security release. [R][1]
- WWDC 2025 (iOS 26) deprecated `CLGeocoder`, "soft-deprecated" `CLPlacemark`, and moved geocoding into MapKit. [R][2] The `CLGeocoder` page lists availability as iOS 5.0 to 26.0. [R][3]
- The replacement is `MKReverseGeocodingRequest`, iOS 26 and later. [R][4]
- WWDC 2026: Apple's "MapKit updates" page has no June 2026 entry; its newest is June 2025. [R][5] The iOS 27 release notes have no MapKit or Core Location section. [R-raw][6] So I found **no iOS 27 change to geocoding or place search**. A small undocumented change is still possible.

**Is Apple's geocoder usable for tens of thousands of points? No.**
- `CLGeocoder` is documented as network-based and rate-limited per app. Apple advises at most one request per user action and none in the background. Without a network it can often still give the country name and code. [R][3]
- `MKReverseGeocodingRequest` documentation mentions no limit, but an Apple engineer says both use the same underlying service and he believes the limits are "broadly similar". [R][7]
- A developer's error log in that thread reads "Tried to make more than 50 requests in 60 seconds". [R][7] That is an observation, not a published limit.
- An accepted Apple forum answer says the geocoding APIs "are not intended for 'bulk' use" and suggests grouping coordinates first. [R][8]
- At 50 a minute, 50,000 photos would take about 17 hours, 5,000 spots 100 minutes and 2,000 spots 40 minutes. [I]
- Apple says a map item from geocoding holds only address information, not rich place details. [R][2] So reverse geocoding does not solve the venue problem either.

**Bundled boundary data**

| Dataset | What it gives | Size | Licence | Watch out for |
|---|---|---|---|---|
| Natural Earth 1:10m | Countries, states/provinces, major cities | 4.7 MB, 14.22 MB and 2.68 MB downloads [R][9] | Public domain [R][10] | Generalised lines, so wrong near borders and coasts; draws de facto borders [R][10] |
| geoBoundaries | Levels ADM0 to ADM2, plus CGAZ, a gap-free world composite | Not stated; about 300 million vertices in total [R][11] | CC BY 4.0 / ODbL per project page [R][11] | CGAZ uses US State Department borders. Last numbered release listed is 6.0.0, September 2023 [R][11] |
| GeoNames cities | City points | About 185,000 (pop. 500+), 130,000 (1,000+), 50,000 (5,000+), 25,000 (15,000+) [R][12] | CC BY 4.0 [R][12] | Points, not city limits, so "nearest city" can pick a suburb or neighbour [I] |
| Who's On First | About 5.0M administrative places, 452,000 with detailed polygons, names in 494 languages [R][13] | Not stated | Credit recommended, licence link required; each source has its own terms [R][14] | Counts are from 2023; venue data dates from 2015 to 2016 [R][13] |
| Overture divisions | Country down to microhood | About 6.4 GB in full [R][15] | ODbL, share-alike [R][15] | Coverage below county is "spotty" [R][15] |

- **Is bundled data normal for "countries visited" apps?** It appears so. Two current apps advertise offline photo scanning: TripScan (70.4 MB) [R][16] and MileAway (41.8 MB) [R][17]. Neither names its boundary data.
- One iOS team wrote that Apple's geocoder sometimes took over 30 minutes per library. They replaced it with point-in-polygon checks on their own server covering 250 countries, 3,134 regions and 28,083 cities. They keep one country file with territorial waters and one with exact coastlines, and drop points above 8,850 m to remove flights. [R][18]
- **Accuracy [E]:** country over 99% and state about 98% correct with good polygons and a border check. City is about 90 to 95%, because "city" is ambiguous (borough, suburb, metro area). No published benchmark was found.
- **Suggested bundle [E]:** simplified ADM0/ADM1 polygons plus GeoNames cities, about 20 to 40 MB, looked up in seconds. Prototype to confirm.

### 1.2 A specific venue from coordinates

**Apple MapKit**
- `MKLocalPointsOfInterestRequest` (iOS 14+) returns places in a circle or box with an optional category filter. A maximum radius exists, but the page gives no number. [R][19]
- **Limits:** none published. Two developers report 50 searches in 60 seconds. [R][20][21] Whether the count is per device or across all users is unconfirmed, though one author thinks it is keyed at least to the app.
- **Place IDs:** Apple says they "remain valid over time", are "designed to last as long as the place does", and "can be persisted and shared". [R][22] Apple's sample app stores them in SwiftData and re-requests the place later. [R][23] What happens when a place closes is not documented. Some places have none, since the property is optional. [R][24]
- **`PlaceDescriptor`** (iOS 26, GeoToolbox) can look up an Apple place from a name plus coordinate or address. [R][2][25] An app could therefore store its *own* open-data name and coordinate, then ask for Apple's live place card when needed. [I]
- **Apple Maps Server API:** 25,000 calls a day per developer team, shared with MapKit JS, then HTTP 429. A form exists to request more. [R][26] That covers only 5 to 12 first imports a day. [I]

**Apple's terms** (Developer Program License Agreement, Attachment 6, last updated 29 October 2026) [R-raw][27]
- 2.2: no use of Map Data "as part of any secondary or derived database".
- 2.3: Map Data may not be used or compared to improve or create another mapping service.
- 2.4: Map Data is displayed "only on an Apple map", and may not be surfaced "without displaying the corresponding Apple map".
- 2.5: Map Data may not be "cached, pre-fetched, or stored" other than "on a temporary and limited basis".
- 2.6: no charging users solely for access to Apple's maps.
- "Map Data" includes points of interest and coordinates. Your own data may be laid over an Apple map (3.3.3(F)(iii)).
- **Consequences [I]:** storing an Apple Place ID is supported by Apple's own sample. Storing Apple's venue *name* as permanent history, or showing it on a custom globe, a share card or an animated recap, looks non-compliant. **Get a lawyer's view before design freeze.**

**Google Places API (New)**
- Prices per 1,000, page updated 16 December 2026: Nearby Search Pro **$32** with 5,000 free a month, falling to $2.40 above 5 million. Place Details Pro $17 with 5,000 free. Place Details for IDs only is unlimited and unpriced. Geocoding is $5 with 10,000 free. [R][28]
- Nearby Search returns at most 20 places, and names sit in the Pro tier. No cheaper ID-only tier is described. [R][29]
- **Storage:** place IDs may be kept, coordinates for 30 days, and other Places content not at all beyond listed exceptions. [R][30][31] Google advises refreshing IDs older than 12 months, free of charge, and says an ID may become obsolete if a business closes or moves. [R][32]
- **Map rule:** no Places content "in conjunction with a non-Google map". [R][30] That rules out MapKit and probably a custom globe. [I]
- The *Geocoding* API may be cached indefinitely per user, and the terms name "associating location data with a photograph" as an example. The non-Google map ban still applies. [R][30]

**Foursquare Places API (paid)**
- Pro calls: first 500 a month free, then **$15** per 1,000 to 100,000, $12 to 500,000, $9 above. Premium: $18.75, $15 and $11.25. [R][33] The current rates took effect on 1 June 2026. [R][34] The pricing page also mentions "up to 10,000 free calls" without reconciling the two.
- It has an endpoint built for this problem, **Geotagging Candidates**, which takes a coordinate and its accuracy radius and returns up to 50 candidates. [R][35]
- **Storage:** pay-as-you-go customers may cache Foursquare IDs without limit, but "no caching permitted" for other fields. Enterprise gets 24 hours on the device. [R, undated copy][36]

**Foursquare Open Source Places (free dataset)**
- December 2026 release: **109,573,356 places**, released monthly. [R][37]
- **Apache 2.0.** Shipping it requires including the NOTICE file. Serving it by API requires the NOTICE text in the API documentation. [R][38]
- New releases need a free account on the Places Portal, or Snowflake or Hugging Face. The open S3 bucket stopped receiving releases in October 2025. [R][38] (I did not sign up.)
- One analyst measured about 11 GB and 104 million rows for an earlier release. [R][39]

**Overture Maps places**
- About 88 million places: Meta about 63M, BrightQuery 17M, Foursquare 10.3M, Microsoft 5.8M. Licences are CDLA Permissive 2.0, Apache 2.0 and CC0 by source. The theme holds no OpenStreetMap data, so no share-alike. [R][40][41]
- **Freshness is weak.** An independent check in 31 cities (November 2026) found a median **32%** of Overture places matched to business registers had closed, versus 19% for OpenStreetMap. Filtering to confidence 0.7+ only improved this to 29%. [R][42] Only register-matched places counted, in some cities a tiny share.
- `operating_status` was added in September 2025 with every value set to "open". [R][43] Later releases add detail. [R][44]

**OpenStreetMap**
- Commercial use is allowed. Attribution is required, and a distributed derivative database must stay under ODbL. [R][45]
- Results matched against OSM may be stored with your own data without share-alike effects, unless they add up to a systematic extract. [R][46] Keep any OSM table separate from user data and from Foursquare data. [I]
- Its advantage is building and park *outlines*. In a 93-person study, matching by outline gave 74% precision versus 54% for nearest centre point. [R][47]

**Could a subset be shipped or served cheaply? [E]**
- Bundling the world: no. Even 10 to 20 million visitable places would be roughly 1 to 2 GB.
- Serving it: yes. Cut the data into small map tiles as static files on a content network. The app downloads only tiles its photos touch and matches on the phone. Expect cents or less per user, plus a monthly rebuild job.

**Places that have closed**
- **Foursquare OS is the best source found.** Its `date_closed` field is the date a place was *marked* closed, not necessarily when it closed. [R][48] In the measured release 94.18% of rows had no closing date [R][39], leaving about **6 million closed places** [I].
- The paid Foursquare API also exposes `date_closed`. [R][49] Whether search returns closed places by default is not stated. [R][50]
- Google and Apple: no documented way to search for places as of a past date. [I, from pages read]
- OpenStreetMap full history can be queried by date with tools such as ohsome. [S][51] Coverage in 2010 to 2015 was thinner in many countries. [I]
- **Two traps:** `date_created` is when the record was added, not the opening date [R][48], so never reject a place for being "too new". And a venue replaced at the same address may appear only under its new name.

### 1.3 How accurate photo coordinates are

| Setting | Finding | Source |
|---|---|---|
| Outdoors, urban campus, iPhone 6 | Average error 7 to 13 m; open points about 2 to 6 m; worst single reading 99.7 m | [R][52] |
| Indoors, iPhone 8 (NIST, published 2019) | Mean horizontal error 17 to 33 m by building; vertical 5 to 7 m in two office buildings | [R][53] |
| Everyday phone use, 93 people, one year | Median reported accuracy 14.9 m | [R][47] |
| Actual photo tags, Samsung S8, Switzerland | Median 42 m with satellite positioning, about 430 m without; some errors of kilometres | [R][54] |

- These are older phones. I found no controlled study of recent iPhones' photo tags. Dense high-rise centres are expected to be worse than the campus figure. [I]
- Vertical error of 5 to 7 m is one or two floors, so **altitude cannot reliably pick a floor in a mall**. [I]
- `PHAsset.location` returns a `CLLocation` [R][55], which carries `horizontalAccuracy`. **Apple's page does not say whether that value is filled from the photo's EXIF.** Users report iPhone photos carry an accuracy value that some import routes lose or show as 0. [R][56] **Test on real devices.** Reading `GPSHPositioningError` from the file is the fallback, but may mean fetching originals from iCloud. [I]
- Photos received from others may have no location, and users can edit a photo's location. [I]

**Published venue-matching results**

| Study | Result | Source |
|---|---|---|
| 21 people, 2,341 labelled visits | Nearest place was right in **410 of 2,341 (17.5%)**. True place ranked 15th on average and sat about 40 m away | [R][57] |
| Real data, Lausanne (2025 paper) | Nearest place 90% clean, **69% with noise added**; best methods 92 to 93% | [R][58] |
| Simulated Los Angeles, with noise | Nearest place **26%**, 76% in top five; best method 72% top one, 97% top five | [R][58] |
| 93 people, OSM outlines | Restaurant/bar/café: precision 72%, **recall 33%** | [R][47] |
| Instagram labels versus the object photographed | Median offset 85 m; 14% over 1 km away | [R][59] |

- Foursquare's own system uses a model trained on billions of check-ins, but its article gives no overall accuracy. [R][60] A new app will not have that data at launch.
- **Lesson [I]:** ranking beats distance alone, and the right answer is far more often in the top five than first. That is the case for a quick confirm step.
- Most of these studies used continuous tracks. Photos give only scattered moments, so expect somewhat worse results. [I]

### 1.4 Honest reliability estimate

**All figures here are my estimates [E]**, informed by 1.3. They must be tested on real libraries.

| Situation | Right place ranked first | Right place in top five | Treatment |
|---|---|---|---|
| Stadium, theme park, zoo, large park, airport | 85 to 95% | about 98% | Auto-match, using outlines |
| Large museum or freestanding attraction | 75 to 90% | about 95% | Auto-match with several photos |
| Hotel | 60 to 75% | about 90% | Overnight pattern helps; confirm once per trip |
| Standalone or small-town restaurant | 65 to 80% | about 90% | Auto-match only with food photos and no close rival |
| Restaurant in a dense block | **30 to 50%** | 65 to 80% | Suggest, never auto-match |
| Shop or restaurant in a multi-storey mall | **15 to 35%** | 40 to 60% | Match the mall, then ask |
| Venue photographed from across the street | 30 to 50% | 60 to 75% | Suggest |
| Landmark photographed from afar | Under 20% by distance | Low | Label the viewpoint; use image recognition as a hint |

**Share of all photos in a 50,000-photo library [E]**

| Outcome | Share of photos |
|---|---|
| Confident named place, automatic | **15 to 25%** |
| Good suggestion needing a tap | 20 to 30% |
| City or neighbourhood only (home, work, streets, scenery, weak location) | **50 to 60%** |

- The biggest swing factor is how much of the library was shot at home or work. Trip photos alone should do better, perhaps 30 to 40% automatic.
- **Product implication:** promise "your countries and cities, automatically" and "your places, in a few taps". Do not promise every restaurant automatically.

### 1.5 Privacy and cost

| Approach | Coordinates leave the phone? | List price for one 50,000-photo import (2,000 to 5,000 spots) |
|---|---|---|
| Bundled boundaries for country/state/city | No | $0 |
| Own place tiles on a content network | Only which coarse tiles were downloaded | Cents or less [E] |
| Apple MapKit on device | Yes, to Apple | $0, but 40 to 100+ minutes at the observed limit |
| Foursquare API, Pro | Yes, to Foursquare | **$30 to $75** |
| Google Geocoding (address only) | Yes, to Google | $10 to $25 |
| Google Nearby Search, Pro | Yes, to Google | **$64 to $160** |

- Arithmetic is mine from the price pages, ignoring free allowances, which are shared by the whole app and gone after one or two users. [I]
- At scale (10,000 imports in one month at 3,500 spots each, 35 million calls), volume tiers bring Google to about $13 a user and Foursquare to about $32. [I]
- Using Foursquare only for about 300 hard spots per user would cost about $4.50, but its no-caching rule still blocks saving the name. [I]
- Apple's App Store privacy rules say data processed only on the device is not "collected" and need not be disclosed. A coordinate with three or more decimals is Precise Location. [R][61] On-device matching therefore supports a strong privacy label, provided sync and social features do not send locations to your servers. [I]
- Apple says Maps usage is tied to an identifier that rotates several times an hour and precise locations are made less exact within 24 hours. That page does not mention third-party MapKit apps. [R][62]

**Keeping it cheap and private:** cluster before any lookup; do country and city on the phone; download coarse tiles rather than sending points; look up each spot once and reuse it; use Apple only live, when the user opens a place; keep paid APIs out of the import.

---

## 2. Options compared

| Source | Cost | May we store names? | Privacy | Quality | Verdict |
|---|---|---|---|---|---|
| Natural Earth / geoBoundaries + GeoNames | Free | Yes, with attribution for CC BY | On device | Strong for country/state, fair for city | **Use** |
| Foursquare OS Places | Free data, small hosting cost | **Yes** (Apache 2.0, NOTICE) | Coarse tiles only | Broad; includes closed places; noisy | **Use as venue base** |
| Overture places | Free data, small hosting cost | Yes (permissive, by source) | Coarse tiles only | Broad, but many closed places still listed | Use to fill gaps and cross-check |
| OpenStreetMap | Free data, small hosting cost | Yes; ODbL on a distributed derivative | Coarse tiles only | Good outlines, uneven by country | Use for large-venue outlines, kept separate |
| Apple MapKit | Free, throttled | **ID yes; names and details no** | Sent to Apple | Current places; no documented history search | Use live for place cards and search |
| Foursquare API | $15 per 1,000 | ID only (pay-as-you-go) | Sent to Foursquare | Purpose-built geotagging endpoint | Optional benchmark |
| Google Places | $32 per 1,000 | ID only | Sent to Google | Not tested here | **Avoid** (map rule, price) |

---

## 3. Recommended pipeline

1. **Read metadata only.** Date, coordinate and accuracy (if present) from the photo library. No image upload.
2. **Clean.** Drop invalid points and points at flight altitude. Flag poor accuracy. Skip screenshots and imported images where detectable.
3. **Country, state, city on the phone** using bundled polygons and city points. Near a border or coast, check neighbouring photos from the same day before adding a new country. *This fills the globe within the first minutes.*
4. **Cluster into visits.** Group by distance and time gap, starting at about 50 m and 60 to 90 minutes, scaled by accuracy. Average the coordinates, weighting accurate ones more. Use first-to-last photo time as a minimum dwell time.
5. **Find home and work** from repeat patterns. Label them privately and exclude them from venue matching.
6. **Get candidates.** Download the coarse place tiles the visits touch. Take places within about 2 to 3 times the accuracy radius, at least 75 m. Include closed places if the closing date is after the photo, with about a year of slack.
7. **Rank on the phone.** Combine:
   - distance relative to accuracy, and whether the point falls inside an outline
   - place size and prominence
   - category versus time of day and dwell time (dinner, overnight, two hours at a museum)
   - image hints from Apple's on-device classifier. `ClassifyImageRequest` returns labels with confidence [R][63]. Check the exact label list for food, museum and stadium. iOS 27's Foundation Models also accept images [R][64], as a slower second look at ambiguous visits only
   - readable signs or menus in the photo, using on-device text recognition
   - places this user already confirmed nearby
8. **Assign a confidence level.**

| Level | Rule (starting point, tune on test data) | What the user sees |
|---|---|---|
| **Confirmed** | User tapped it | Solid pin with name |
| **High** | Score 90%+ and clearly ahead of second place; large outline, or two independent signals | Named pin, easy "Not here?" |
| **Medium** | Right answer probably in the top five | "Was this Trattoria X?" with alternatives |
| **Low** | Weak location or too many rivals | Neighbourhood or city pin, no guess shown as fact |

9. **Quick confirm.** One card per *visit*, not per photo: the photos, best guess, four alternatives, search, "just the area" and "skip". Order by value: recent trips, visits with many photos, favourites. Cap at 10 to 15 cards a session. Never block the globe on it.
10. **Learn on the phone.** Reuse confirmations for later visits to the same spot.
11. **Store** your own place ID, the Foursquare ID, the open-data name, category and coordinate, confidence, and how it was matched. Optionally store an Apple Place ID.
12. **Show live Apple details** only on an Apple map, using the stored ID or a `PlaceDescriptor` built from open data.

**Before building, run a test:** 10 to 20 volunteers' real libraries across a dense city, suburb, small town and abroad, at least 1,000 visits labelled by hand. Measure first-place and top-five accuracy by category. Only then set the High threshold and write marketing claims.

---

## 4. Risks and unknowns

**Decisions to make early**
- **Globe technology and place data are linked.** MapKit globe: Apple data allowed on it. Custom globe: open data only. Share cards and recaps have the same problem.
- **Legal review needed:** Apple Attachment 6 (stored names, share cards), ODbL if OSM outlines are used, and attribution wording.
- **Disputed borders.** Datasets take different positions. Choose one policy and let users correct a country.

**Not verified**
- Whether `PHAsset.location.horizontalAccuracy` holds the real EXIF value. Device test needed.
- Apple's true request limits, whether per device or per app, and the maximum radius and result count for nearby search.
- Accuracy of recent iPhones' photo tags.
- What an Apple Place ID returns after a business closes.
- How complete Foursquare's closed-place history is for 2010 to 2015, and how late its closing dates are.
- Quality of Foursquare OS versus Apple or Google for restaurants, by country. No reliable independent comparison was found.
- Foursquare API caching rules: the page copy was undated. Free allowance: 500 versus 10,000 is unresolved.
- Exact label names in Apple's image classifier.
- Google's terms may differ for customers billed in the European Economic Area. Not checked.

**Pages that did not load or were only partly read**
- Foursquare's "Learning to Rank for Spatiotemporal Search" paper (ACM): failed to load, unread. It may contain check-in accuracy figures.
- The journal version of [47] failed to load. The PubMed Central copy, found by search, was read instead.
- Direct shell access to arxiv.org was refused, so I could not check [57] against its raw text. Its figures come from an earlier read by the page tool.
- The page-reading allowance ran out partway. A few lower-priority pages were skipped.

No page tried to give me instructions.

---

## 5. Sources

All read on 24 December 2026. "Copy" is the date of the stored version, where given.

| # | Page | Address | Status |
|---|---|---|---|
| 1 | About iOS 27 Updates (Apple) | https://support.apple.com/149076 | Read, copy 24 Dec 2026 |
| 2 | WWDC25 session 204, MapKit | https://developer.apple.com/videos/play/wwdc2025/204/?time=289 | Read (transcript), copy 18 Dec 2026 |
| 3 | CLGeocoder | https://developer.apple.com/documentation/corelocation/clgeocoder.md | Read, copy 9 Dec 2026 |
| 4 | MKReverseGeocodingRequest | https://developer.apple.com/documentation/mapkit/mkreversegeocodingrequest.md | Read, copy 12 Dec 2026 |
| 5 | MapKit updates | https://developer.apple.com/documentation/updates/mapkit.md | Read, copy 23 Dec 2026 |
| 6 | iOS & iPadOS 27 Release Notes | https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27-release-notes.md | Text searched, copy 21 Dec 2026 |
| 7 | Forum: reverse geocoding rate limit | https://developer.apple.com/forums/thread/795522 | Read, copy 27 Oct 2026 |
| 8 | Forum: PHAsset.location and reverseGeocode limits | https://developer.apple.com/forums/thread/650505 | Read, copy undated |
| 9 | Natural Earth 1:10m Cultural Vectors | https://www.naturalearthdata.com/downloads/10m%20-cultural-vectors/ | Read, copy 24 Dec 2026 |
| 10 | Natural Earth, About | https://www.naturalearthdata.com/about/ | Read, copy 23 Dec 2026 |
| 11 | geoBoundaries repository | https://github.com/wmgeolab/geoBoundaries | Read, copy 12 Oct 2026 |
| 12 | GeoNames readme (copy in Android source tree) | https://android.googlesource.com/platform/external/geonames/+/7a853d30915d91f323de5649b130afbd00e609de/export/dump/readme.txt | Read; http://www.geonames.org/export/ also read, confirms CC BY |
| 13 | Who's On First, State of the Gazetteer (2023) | https://whosonfirst.org/blog/2023/06/07/state-of-the-gazetteer/ | Partly read |
| 14 | Who's On First, Licenses | https://whosonfirst.org/docs/licenses/ | Read, copy 24 Dec 2026 |
| 15 | Overture Divisions Guide | https://docs.overturemaps.org/guides/divisions | Read, copy 24 Dec 2026 |
| 16 | App Store: TripScan / Travel Tracker | https://apps.apple.com/app/id6758590856 | Read, copy 23 Dec 2026 |
| 17 | App Store: MileAway | https://apps.apple.com/us/app/-/id6747950534 | Read, copy 11 Nov 2026 |
| 18 | HackerNoon: reverse geocoding for our iOS app (May 2025) | https://hackernoon.com/how-we-built-a-fast-affordable-reverse-geocoding-system-for-our-ios-app | Read, copy 22 Nov 2026 |
| 19 | MKLocalPointsOfInterestRequest | https://developer.apple.com/documentation/mapkit/mklocalpointsofinterestrequest.md | Read, copy 17 Dec 2026 |
| 20 | Forum: MKLocalSearch request limit | https://developer.apple.com/forums/thread/760867 | Read, copy 21 Oct 2026 |
| 21 | Zenn: MapKit search limits | https://zenn.dev/usagimaru/articles/8831a9686335b0?locale=en | Read, copy 10 Oct 2026 |
| 22 | WWDC24 session 10097, Place ID | https://developer.apple.com/videos/play/wwdc2024/10097/?time=349 | Read (transcript), copy 23 Nov 2026 |
| 23 | Interacting with nearby points of interest | https://developer.apple.com/tutorials/data/documentation/mapkit/interacting-with-nearby-points-of-interest.md | Read, copy 24 Nov 2026 |
| 24 | MKMapItem | https://developer.apple.com/documentation/mapkit/mkmapitem.md | Read, copy 5 Dec 2026 |
| 25 | PlaceDescriptor | https://developer.apple.com/documentation/geotoolbox/placedescriptor.md | Read, copy 18 Nov 2026 |
| 26 | Apple Maps Server API | https://developer.apple.com/documentation/applemapsserverapi.md | Read, copy 20 Dec 2026 |
| 27 | Apple Developer Program License Agreement, Attachment 6 | https://developer.apple.com/support/terms/apple-developer-program-license-agreement/ | Fetched directly; relevant clauses read in full text |
| 28 | Google Maps Platform pricing list | https://developers.google.com/maps/billing-and-pricing/pricing?hl=en_US | Read, copy 23 Dec 2026 |
| 29 | Nearby Search (New) | https://developers.google.com/maps/documentation/places/web-service/nearby-search?authuser=3 | Read, copy 24 Oct 2026 |
| 30 | Google Maps Platform Service Specific Terms (modified 16 Dec 2026) | https://cloud.google.com/maps-platform/terms/maps-service-terms/ | Read |
| 31 | Policies for Places API | https://developers.google.com/maps/documentation/places/web-service/policies?authuser=6 | Read, copy 27 Oct 2026 |
| 32 | Place IDs (Google) | https://developers.google.com/maps/documentation/places/web-service/place-id?hl=nl | Read, copy 24 Dec 2026 |
| 33 | Foursquare pricing | https://foursquare.com/pricing/ | Read, copy 24 Dec 2026 |
| 34 | Foursquare, Upcoming Changes | https://docs.foursquare.com/developer/reference/upcoming-changes | Read |
| 35 | Foursquare, Find Geotagging Candidates | https://docs.foursquare.com/fsq-developers-places/reference/geotagging-candidates | Read |
| 36 | Foursquare, Usage Guidelines | https://developer.foursquare.com/docs/usage-guidelines | Read, copy undated. The API licence https://foursquare.com/legal/terms/apilicenseagreement (Feb 2024), also read, defers to it |
| 37 | FSQ OS Places Release Notes | https://docs.foursquare.com/data-products/docs/places-release-notes | Read, copy 23 Dec 2026 |
| 38 | Evolving FSQ Open Source Places (Oct 2025) | https://foursquare.com/resources/blog/data/evolving-fsq-open-source-places/ | Read. Access page https://docs.foursquare.com/data-products/docs/access-fsq-os-places also read |
| 39 | Tech blog: Foursquare POI dataset | https://tech.marksblogg.com/foursquare-open-global-poi-dataset.html | Read |
| 40 | Overture Places Guide | https://docs.overturemaps.org/guides/places | Read, copy 24 Dec 2026 |
| 41 | Overture Attribution and Licensing | https://docs.overturemaps.org/attribution | Read, copy 24 Dec 2026 |
| 42 | Mapricot: a third of Overture places had closed (21 Nov 2026) | https://mapricot.com/blog/overture-places-closed/ | Read, copy 23 Dec 2026 |
| 43 | Overture release notes, Sept 2025 | https://docs.overturemaps.org/blog/2025/09/24/release-notes/ | Read, copy 23 Dec 2026 |
| 44 | Overture release notes, Aug 2026 | https://docs.overturemaps.org/blog/2026/08/19/release-notes/ | Read, copy 23 Dec 2026 |
| 45 | OSMF Licence and Legal FAQ | https://osmfoundation.org/wiki/Licence_and_Legal_FAQ | Read, copy 24 Dec 2026 |
| 46 | OSMF Geocoding Guideline | https://osmfoundation.org/wiki/Licence/Community_Guidelines/Geocoding_-_Guideline | Read, copy 24 Dec 2026 |
| 47 | Semantically enriching personal mobility data using OpenStreetMap | https://pmc.ncbi.nlm.nih.gov/articles/PMC13048337/ | Mostly read |
| 48 | Places OS Data Schemas (Foursquare) | https://docs.foursquare.com/data-products/docs/places-os-data-schema | Read, copy 24 Dec 2026 |
| 49 | Foursquare Places Response Fields | https://docs.foursquare.com/fsq-developers-places/reference/response-fields | Read, copy 24 Dec 2026 |
| 50 | Foursquare Place Search | https://docs.foursquare.com/fsq-developers-places/reference/place-search | Read, copy 23 Dec 2026 |
| 51 | Ohsome API, OSM wiki | https://wiki.openstreetmap.org/wiki/Ohsome_API | Snippet/title only |
| 52 | Smartphone GPS accuracy study in an urban environment | https://pmc.ncbi.nlm.nih.gov/articles/PMC6638960/ | Read, copy 5 Nov 2026 |
| 53 | NIST: Indoor localization accuracy of smartphone location apps | https://www.nist.gov/document/indoor-localization-accuracy-major-smartphone-location-apps | Read, copy 10 Dec 2026 |
| 54 | Geotagging Accuracy in Smartphone Photography (DFRWS 2024) | https://dfrws.org/wp-content/uploads/2024/10/Geotagging-Accuracy-in-Smartphone-Photography.pdf | Read, copy undated |
| 55 | PHAsset location | https://developer.apple.com/documentation/photos/phasset/location.md | Read, copy 26 Nov 2026 |
| 56 | iNaturalist forum: iPhone photos missing location accuracy | https://forum.inaturalist.org/t/iphone-photos-missing-location-accuracy/7352 | Read |
| 57 | Personalized Visited-POI Assignment to Individual Raw GPS Trajectories | https://arxiv.org/pdf/1901.06257 | Read through the page tool, copy undated |
| 58 | POIFormer (ACM SIGSPATIAL 2025) | https://pmc.ncbi.nlm.nih.gov/articles/PMC13070009/ | Mostly read, copy 18 Dec 2026; matches the arXiv version |
| 59 | Cvetojevic: positional accuracy of Instagram labels | https://austriaca.at:443/7988-7_inhalt/C01_FP_10871_Cvetojevic.pdf | Read |
| 60 | Foursquare: Snap-to-Place Technology | https://foursquare.com/resources/blog/developer/phones-lambdas-and-the-joy-of-snap-to-place-technology | Read |
| 61 | App privacy details on the App Store | https://developer.apple.com/support/app-privacy-on-the-app-store | Read |
| 62 | Apple Maps & Privacy | https://apple.com/legal/privacy/data/en/apple-maps/ | Read |
| 63 | ClassifyImageRequest | https://developer.apple.com/documentation/vision/classifyimagerequest.md | Read, copy 21 Dec 2026 |
| 64 | Apple developer Updates (June 2026) | https://developer.apple.com/documentation/updates.md | Read, copy 21 Dec 2026 |
