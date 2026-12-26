# 01. Photo import: what iOS allows today

Research date: 24 December 2026.

**How to read this file**

- `[n]` points to the numbered list under Sources.
- **[Inference]** marks my own reasoning. **[Unconfirmed]** marks something I could not verify.
- **[Report]** marks a claim by an individual developer, not by Apple.
- All pages were opened through a fetch tool that usually serves a stored copy, mostly from November to December 2026. Apple documentation pages came back as full text. WWDC, forum and news pages came back as extracts or summaries made by the tool, so re-check exact wording there before quoting it publicly.

## Short answer

- The core idea works. With full photo access, an app can read location and date for every photo without downloading originals.
- Full access is the make-or-break moment. Under limited access the "rebuild my whole history" promise does not work.
- "Grows automatically" is realistic as "usually caught up by the next morning, always caught up when you open the app". It is not realistic as "instant and guaranteed".
- Recommended minimum: **iOS 26**, with extra accuracy on iOS 27 and 27.3.

---

## Findings

### 0. Current platform

- The current public release is **iOS 27.3**, released 14 December 2026 [1]. Its SDK ships with **Xcode 27.3** [2].
- iOS 27.0 made photo-related API additions that matter here (section 2). I found no change to the photo permission model in the iOS 27, 27.2 or 27.3 release notes [2][3][4], and Apple's "PhotoKit updates" page lists nothing after June 2024 [5]. That page is incomplete: it omits the iOS 26 and 27 APIs described below. So absence of a note is weak evidence.
- Adoption: on 7 June 2026, 79% of all iPhones, and 86% of those introduced in the last four years, ran iOS 26 [6]. One search for iOS 27 adoption figures from Apple found none. **[Unconfirmed]**

### 1. Permission to read the library

**Levels**

| Level | What the app can do | Source |
|---|---|---|
| No permission (system picker only) | Receives only the items the person picks. The picker runs in a separate process, and the app cannot see or screenshot it. | [7][8] |
| Add-only | Can save to the library, cannot read back | [9][10] |
| Limited | PhotoKit works largely as normal, but only on the selected items. Cannot create or fetch user albums. Library changes are reported only for selected items. | [7][11] |
| Full | Everything exposed by PhotoKit | [7] |

**The prompt**

- The system shows the prompt once. After that the person must change the setting in Settings [7].
- It offers full access, a "select photos" option, or refusal [7]. Since iOS 17 it also shows the number of photos and a sample of what would be shared [12]. I did not see the exact iOS 27 button wording. **[Unconfirmed]**
- Apple advises against triggering it at first launch. It should follow a direct user action [7].
- The system **periodically reminds people** that an app has full photo access [12]. Expect some people to downgrade later.
- The old authorization calls report "authorized" even when access is only limited. Use the `for: .readWrite` versions [7].

**Limited library**

- By default the system re-prompts once per app life cycle to update the selection. Suppress this with `PHPhotoLibraryPreventAutomaticLimitedAccessAlert` and show the picker from your own button (`presentLimitedLibraryPicker`) [7][13].
- The callback version returns the identifiers of newly selected items [7].
- New photos do not join the selection on their own, except those the app itself creates. **[Inference]** from [7].
- **Practicality:** limited access cannot rebuild a life of travel, because the person would have to hand-pick everything and repeat it after each trip. It is workable for "add this one trip". **[Inference]**

**The system picker (PHPicker / PhotosPicker) and location**

- Picked items include all image metadata by default, but the picker's Options menu lets the person remove sensitive metadata such as location. That menu is not shown to apps with full library access [8].
- An app reads the metadata by loading the file data and parsing it. Apple warns that transcoding may drop some properties, and an original held only in iCloud may have to be downloaded [14].
- So the picker can carry location, but it is never guaranteed, and it is far slower per photo than PhotoKit. **[Inference]**

**App Review position**

- Guideline 5.1.1(iii): "Where possible, use the out-of-process picker or a share sheet rather than requesting full access to protected resources like Photos or Contacts." [15]
- 5.1.1(ii): "Paid functionality must not be dependent on or require a user to grant access to this data." [15]
- 5.1.1(iv): provide alternatives, where possible, for people who decline [15].
- An automatic whole-library travel history is a strong justification for full access, since the picker cannot do it. The app still needs a usable path without it. **[Inference]**
- App Store Connect Analytics includes a "Photos Library Access" report on how people respond to the prompt [16]. Useful for tuning onboarding.

### 2. Reading location and date at scale

**No downloads needed**

- `PHAsset` "contain[s] only metadata"; the image or video itself might not be on the device [17]. It exposes `location`, `creationDate`, `mediaType`, `mediaSubtypes`, `isFavorite`, `burstIdentifier` and more [17].
- With "Optimize iPhone Storage", the phone keeps space-saving versions and iCloud keeps originals [18]. Reading `location` and `creationDate` should therefore work without a download. **[Inference]**, strongly implied by [17].
- Image requests do **not** download from iCloud unless `isNetworkAccessAllowed` is turned on (default off) [19].

**New and very relevant APIs**

| API | Since | Why it matters | Source |
|---|---|---|---|
| `PHAsset.addedDate` | iOS 26.0 | Tells "added to library" from "taken". The iOS 27 notes list a fix for it wrongly returning nil. | [20][3] |
| `PHAssetExtendedMetadata` (caption, keywords, original filename) | iOS 27.0 | The person's own captions and keywords become readable | [21] |
| `PHFetchOptions.prefetchAssetExtendedMetadata` | iOS 27.0 | Fetches the above in one go, instead of one fetch per photo | [22] |
| `PHAssetExtendedMetadata.timeZone` | **iOS 27.3** | Capture time zone. Fixes the biggest date problem (below). | [23] |
| `PHAsset.rating` | iOS 27.0 | Star ratings, readable from Photos | [81][10] |

There is still no API to *query* by keyword [10].

**Speed**

- `PHFetchResult` loads its contents in batches as needed, is thread-safe, and is described as performing well with large result sets. Objects outside the cached batch are fetched again when accessed [24].
- **[Report]** On a 140,000-photo library, filtering by media type took 3 to 5 seconds, while an unfiltered fetch was almost instant [25]. The post is old and undated in my copy.
- **[Report]** On 15,000 photos (iPhone X era), dropping the custom sort made loading much faster [26].
- **[Report]** Real apps do see users with 100,000+ items [27].
- I found **no published benchmark** for reading location and date from 50,000 to 200,000 items on current phones. This must be measured. **[Unconfirmed]**

Recommended pattern **[Inference]**:

1. One unfiltered fetch, enumerated on a background queue. Read sequentially, never at random.
2. Copy only plain values (identifier, date, coordinates, type flags) into the app's own database, in batches of about 1,000 to 2,000, with a resume point after each batch.
3. Filter in memory. `location` is **not** among the supported query keys [28], so the app cannot ask PhotoKit for "only photos with a location".
4. Show results as they arrive, so the globe fills up while the import runs.

**Time zones**

- `creationDate` is an absolute moment with no time zone. An Apple engineer confirmed that date objects carry none [29]. A sunset photo from Tokyo shown in New York time lands on the wrong hour and often the wrong **day**, which breaks "one year ago today" and trip boundaries.
- On iOS 27.3+, use `timeZone`. Apple says it comes from the file's own offset or GPS, or from a zone set by the user or an app. If none is known, it is the **device's zone when the photo was added**, and it can be nil [23]. Photos imported later from a camera may therefore carry the wrong zone.
- On earlier versions, look the zone up from the coordinates with an offline time zone map. For photos without coordinates, use the zone of the surrounding visit. **[Inference]**
- **[Report]** Dates or zones edited in Photos show up in `creationDate` but not in the EXIF of the extracted image data [30]. Trust PhotoKit over EXIF.

**Photos with missing or misleading data**

| Case | What to do |
|---|---|
| Screenshots, screen recordings | Exclude. PhotoKit identifies them by subtype and smart album [17][31]. |
| Images received or downloaded | Often no location. **[Report]** Some get the save time as their capture date; an Apple engineer asked for a bug report [32]. Never let a photo without coordinates create a visit. |
| Imported camera photos | Usually no GPS, and the clock may be wrong. Attach to a visit by time, at low confidence. |
| Edited photos | The asset keeps its location and date fields; the person can also remove or change location in Photos [33]. The app must react to changes. |
| Videos, Live Photos | Also `PHAsset` items with the same fields [17]. |
| Bursts | Only the representative photo is returned unless requested otherwise. **[Inference]** from [28]. |
| Hidden photos | Excluded by default [34]. Keep it that way. |

Statements in this table without a source number are **[Inference]**.

**Other people's photos in the library**

- **iCloud Shared Photo Library:** there is **no API** to tell personal from shared-library photos. Apple confirmed this [35], and a developer reports that a normal fetch returns both [36]. A partner's solo trip could therefore appear in the user's history.
- **Shared Albums:** these are identifiable (`typeCloudShared`) and can be left out via `includeAssetSourceTypes` [37][38].

### 3. Staying up to date

**Detecting what changed**

- `PHPhotoLibraryChangeObserver` reports changes while the app is running. Persistent change history (iOS 16+) covers changes made while it was not [11][39].
- Save the token and later ask for all inserted, updated and deleted identifiers since then. The token is local to the device. If it has expired, or details are unavailable, re-scan [11].
- iOS 27 adds `PHPhotoLibraryPersistentChangesObserver`, but Apple's page has no description [40]. I found nothing saying it wakes a closed app. **[Unconfirmed]**

**Background time**

| Mechanism | What Apple says | Fit |
|---|---|---|
| `BGAppRefreshTask` | Up to 30 seconds; the system picks the time [41]. Favours frequently used apps [42]. | Good for picking up a few days of new photos |
| `BGProcessingTask` | Can run for minutes, only while the device is idle, and stops when the person picks up the phone [43]. Can require charging [42]. | Good for overnight classification and place naming |
| `BGContinuedProcessingTask` (iOS 26+) | Starts in the foreground from an explicit user action, shows progress in a Live Activity, can be cancelled [44]. Apple says to avoid automatic work such as "maintenance, backups, or photo syncing" [42]. | Good for the **first import** after the person taps a button. Not for ongoing sync. |
| Background upload extension (iOS 26.1+, redesigned in 27) | The system calls the extension and then "enters monitoring mode for library changes". Needs **full** access and a declared upload server. Purpose: cloud backup. [45] | Only if the app really offers photo backup or sync |

- Background work "isn't guaranteed" and is opportunistic [42]. Asked about 6 to 8 hour gaps in app refresh, an Apple engineer called it expected behaviour [46].
- After a force-quit: Apple engineers say app refresh does not relaunch the app, while processing tasks may still run. The behaviour is undocumented and can change [47].

**Can it grow without being opened?** Mostly, but with no promise about when. For someone who uses the app regularly, new photos will usually be picked up overnight or during the day. For someone who has not opened it in weeks, expect catch-up on next launch. **[Inference]**

Using the upload extension purely as a trick to learn about new photos would sit badly with guideline 2.5.4 (background services only for their intended purposes [15]). **[Inference]**

### 4. Recognising what is in a photo

- `ClassifyImageRequest` (Vision, iOS 18+) returns labels with confidence values, on device [48]. Apple's sample shows how to trade more matches against fewer false ones [49].
- **Speed:** Apple reported in 2022 that its scene-analysis model, including all its tasks, ran in under 9.7 ms on an iPhone 13, using about 24.6 MB of memory. It says Vision apps are among the users of that model [50].
  - Arithmetic: 100,000 photos at 9.7 ms is about 16 minutes of pure model time. Loading and decoding thumbnails comes on top and will likely dominate. **[Inference]**
  - I found no Apple figure for battery cost. **[Unconfirmed]**
- Work from small local thumbnails with network access off, and classify a few photos per visit, not all of them. **[Inference]**
- iOS 27's Foundation Models framework accepts images [51]. Better kept for occasional captions than bulk work. **[Inference]**

**Apple Photos' own knowledge is off limits (confirmed as far as public documentation shows)**

- **People:** an accepted forum answer says there is no API for the People album [52].
- **Places, Trips, Memories, scene labels:** the documented fields of `PHAsset`, its extended metadata and the album types include none of these [17][21][31]. A 2026 developer comment also says People and Places are not available as albums [53].
- **Moments** (groups by time and place) are deprecated: their availability ends at iOS 13 [54].
- **Place names:** PhotoKit gives coordinates only. An Apple forum answer advises grouping nearby coordinates and looking up one per group [55].

**Naming places has a hard limit**

- Apple's geocoding is "not intended for bulk use" [55]. The newer `MKReverseGeocodingRequest` (iOS 26+) is also rate-limited [56][57].
- **[Report]** One developer's error showed a limit of 50 requests per 60 seconds [57]. At that rate, 5,000 distinct places would take about 100 minutes.
- So country, state and city must come from map data **bundled with the app**. Use Apple's lookup only for individual venues, gradually or on demand. **[Inference]** One earlier app bundled country outlines at about 2 MB compressed [58].

### 5. Beyond photos

**Automatic visit detection (`CLVisit`)**

- Gives a coordinate, an accuracy value and approximate arrival and departure times. Either time may be missing [59].
- The system relaunches a terminated app for visits, significant location changes and region monitoring, but **only with "Always" permission** [60].
- "Always" can be requested as an upgrade after "When in Use", but **only once** [60].
- Still delivered through the older `CLLocationManager`; Apple confirmed this in June 2026 [61].
- **Reliability warning [Report]:** one developer reported 20 to 30 user complaints a week that visits stopped after iOS 26 updates until the app was reinstalled. Apple replied that it sounded like a regression and asked for a bug report [62]. I found no confirmation of a fix. **[Unconfirmed]**
- An independent write-up calls the timing unpredictable and the location imprecise [63].

**Alternatives**

- Significant-change: fires after about 500 m of movement and no more than once every five minutes [64]. An Apple engineer says it relaunches the app even after a force-quit, and does **not** need the background "location" mode [65].
- `CLMonitor` (iOS 17+): watches specific places, at most **20** at once [66][67]. Useful for "left home", not for discovering new places. **[Inference]**

**App Review**

- Guideline 5.1.5: location only when directly relevant, with notice and consent. 5.1.2(i): an app may not require people to enable location in order to use it [15].
- Apps have been rejected under 2.5.4 for declaring the background "location" mode without persistent tracking. Apple's rejection text itself suggests significant-change or region monitoring instead [65][68].
- So: do not declare that mode, make "Always" optional, and offer it only after the person has seen value. **[Inference]**

**Google Maps Timeline import: feasible**

- On iPhone: Google Maps > profile picture > Settings > Personal content > Export Timeline data, which saves `location-history.json` [69]. These steps come from an individual's guide. Google's own pages, as I read them, do not describe the iPhone export [70][71].
- Timeline now lives on the device, not on the web, and people can set it to delete data automatically [70][71].
- The format is not officially documented, as far as I found. It varies between iPhone and Android exports, uses several coordinate notations, and some entries are low-confidence guesses [72][73].
- Offer it as an optional import from Files. Budget for a tolerant parser. **[Inference]**

**Journaling Suggestions (iOS 17.2+)**

- Apple's picker can hand the app a visited location with place name, city, coordinates, date and an Apple Maps place identifier, but only when the person picks it [74]. A nice low-permission way to add a place by hand. **[Inference]**

### 6. Required declarations

| Item | When | Source |
|---|---|---|
| `NSPhotoLibraryUsageDescription` | Any read access. The app **crashes** without it. | [7][75] |
| `NSPhotoLibraryAddUsageDescription` | Only for an app that adds and never reads | [75] |
| `PHPhotoLibraryPreventAutomaticLimitedAccessAlert` | Recommended, set to true | [13] |
| `NSLocationWhenInUseUsageDescription` | Any location request | [60] |
| `NSLocationAlwaysAndWhenInUseUsageDescription` | Additionally, if asking for "Always" | [60] |
| `BGTaskSchedulerPermittedIdentifiers` and the matching background modes | Background tasks. Processing tasks need the `processing` mode [43]. The key name is from a tool-generated example, so check it. **[Unconfirmed]** | [43][47] |
| Privacy manifest (`PrivacyInfo.xcprivacy`) | Apps using "required reason" APIs without declaring them are rejected at upload | [76] |

- **Required-reason APIs:** Apple's page points to a category list that did not appear in the text I could load. Secondary sources name user defaults (CA92.1; 1C8F.1 for app groups), file timestamps (C617.1), system boot time (35F9.1) and disk space (E174.1) [77][78]. Neither photo library nor location appears there. **[Unconfirmed against Apple's own list]**
- **App Store privacy label:** "collect" means sending data off the device. Data processed only on the device need not be declared. Coordinates with three or more decimal places count as **Precise Location** [79].
- So a private, on-device globe needs almost no disclosure. The moment shared maps, friend matching or a server is involved, photos and precise location must be declared, with explicit permission before sharing. **[Inference]** from [15][79].

### 7. From raw photos to visits and trips

**A published approach from an earlier photo-story app (Storyo)** [58]:

1. **Frequent places:** cluster all photo coordinates, splitting repeatedly until clusters are small enough.
2. **Reject false "homes":** a frequent place must cover several distinct months, *and* several different calendar months, so a yearly ski resort does not count.
3. **Home:** the frequent place with the widest spread of months. **Home country:** the country with the most distinct months, *not* the most photos.
4. **Moments:** split consecutive photos when the time gap or the distance passes a threshold.
5. **Trips:** walk through photos in date order, splitting wherever photos return to a frequent place. Far from home, allow longer gaps before splitting.
6. **Photos without location:** place them by the date range of the surrounding trip.

The article does not publish its thresholds.

A small academic study took the densest cluster as home and reported "low error" in 70% of cases, without defining low error [80]. Home detection will be wrong for some people and needs a confirmation step.

**Pitfalls to design for [Inference]**

- **Moving house.** Home must be a series of date ranges, not one place.
- **Most photos is not the same as home.** People photograph trips more than home.
- **DBSCAN** (density clustering) chains neighbouring venues together in dense cities, and one distance setting cannot suit both a museum and a national park. Split by time first, then by distance.
- **Transit.** Photos from planes, trains and layovers create false visits. Check the implied travel speed, and mark airport-only stops as transit.
- **Venue guesses.** GPS is often not precise enough indoors to choose between adjacent restaurants. Offer candidates; do not assert one.
- **Stable identity.** When a late photo arrives, re-clustering must not destroy the ratings and notes attached to a visit.

---

## What this means for the app

1. **Minimum version: iOS 26.** It brings `BGContinuedProcessingTask` for the first import, `MKReverseGeocodingRequest`, and `addedDate`. My understanding is that it is also where Liquid Glass begins; that was not checked in this research. Use iOS 27 features (captions, keywords, ratings) when present, and `timeZone` on 27.3+, with a coordinate-based fallback below that. If launch is well into 2027, reconsider iOS 27 as the minimum once Apple publishes adoption figures.
2. **Make full access the emotional centre of onboarding, never the first screen.** Show a sample globe, state plainly that photos are read on the phone and not uploaded, then ask after a tap on something like "Build my globe".
3. **Support three access states:**
   - Full: the automatic experience.
   - Limited: "add a trip", with a visible button to add more photos.
   - Declined: add places by hand, plus optional Google Timeline import.
   - Do not sell a paid feature that works only if photo access is granted.
4. **Import in two passes.** Pass one reads only dates and coordinates and fills countries and cities from bundled map data. Pass two adds venue names and photo types slowly, overnight or when a place is opened.
5. **Keep the travel database on the device and process there.** It is the best privacy story, needs the least disclosure and has no server cost.
6. **Catch-up design:** check the change history on every launch, plus one refresh task and one overnight processing task. Fall back to a full re-scan when the token expires.
7. **Word the promise carefully.** "Your globe updates itself as you travel" is defensible. "Instantly" and "always" are not.
8. **Leave location tracking out of version 1.** Add it later as an optional "remember places I don't photograph" feature, using visits plus significant-change, without the background location mode.
9. **Always store for each visit** the UTC time, the time zone, where the zone came from, and a confidence level. Keep the person's edits separate from computed data so re-processing never overwrites them.
10. **Ask one early question:** "Do you share a photo library with someone?" If so, offer quick removal of trips that were not theirs.

**Prototype first (before design is locked)**

- Time a full metadata scan at 50,000, 100,000 and 200,000 items, on an older supported iPhone and a new one, with and without extended metadata prefetch.
- Time thumbnail classification of 1,000 photos with iCloud downloads off, and record battery and heat.
- Count how often background tasks really run over two weeks on several everyday phones.
- Run the visit and trip logic on five or more real libraries and count the corrections people make.

---

## Risks and unknowns

| Risk | Severity | Note |
|---|---|---|
| People choose limited access or refuse | High | Breaks the core promise. No public figures found on how many do. |
| App Review questions full access | Medium | 5.1.1(iii) prefers the picker. Needs a clear purpose text and working alternatives. |
| Partner's photos through Shared Library | High for couples | No API to tell them apart. Also distorts any "Before We Met" matching. |
| Wrong day because of time zones | Medium | Solved on iOS 27.3+, approximate below it. |
| Place-name limits | High for the "every restaurant" idea | Bulk lookup is not possible with Apple's service. |
| Background updates are irregular | Medium | No timing guarantee; depends on how much the app is used. |
| Visit detection reliability | Medium | Unresolved iOS 26 report. |
| Periodic system reminder about full access | Medium | People may downgrade; handle it gracefully. |

**Not verified**

- Exact wording and layout of the iOS 27 photo prompt.
- Real scan speed for 50,000 to 200,000 items.
- Battery cost of classification.
- Apple's own current list of required-reason API categories.
- Whether the new iOS 27 change observer can wake an app.
- Whether the iOS 26 visit-monitoring problem has been fixed.
- iOS 27 adoption.
- Whether WWDC26 included a privacy session changing photo access. My searches found none, which is not proof.

**Pages that would not load**

- `developer.apple.com/documentation/corelocation/using-the-visits-location-service.md` (address was my guess).
- `developer.apple.com/documentation/bundleresources/information-property-list/phphotolibrarypreventautomaticlimitedaccessalert.md`. The key itself is confirmed by [13].
- `developer.apple.com/news/releases/` returned only an outdated copy from 2025 and was not used.

No page I read contained instructions aimed at an AI reader.

---

## Sources

All read on 24 December 2026. "Read (full text)" means Apple's documentation text was returned in full. "Read (extract)" means the page was opened but returned as an extract or summary. No finding above rests on a search snippet alone.

| # | Page | Address | Status |
|---|---|---|---|
| 1 | MacRumors: iOS 27.3 release notes | https://www.macrumors.com/2026/12/14/ios-27-3-release-notes/ | Read (extract) |
| 2 | iOS & iPadOS 27.3 Release Notes | https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27_3-release-notes.md | Read (full text) |
| 3 | iOS & iPadOS 27 Release Notes | https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27-release-notes.md | Searched in full for photo, location, privacy and background items |
| 4 | iOS & iPadOS 27.2 Release Notes | https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27_2-release-notes.md | Read (full text) |
| 5 | PhotoKit updates | https://developer.apple.com/documentation/Updates/PhotoKit.md | Read (full text) |
| 6 | MacRumors: iOS 26 adoption | https://www.macrumors.com/2026/06/09/ios-26-adoption-stats-wwdc/ | Read (extract) |
| 7 | Delivering an Enhanced Privacy Experience in Your Photos App | https://developer.apple.com/documentation/photokit/delivering-an-enhanced-privacy-experience-in-your-photos-app.md | Read (full text) |
| 8 | WWDC23: Embed the Photos Picker in your app | https://developer.apple.com/videos/play/wwdc2023/10107/ | Read (extract) |
| 9 | MacRumors: control which apps have Photos access | https://www.macrumors.com/how-to/control-which-apps-have-photos-access/ | Read (extract) |
| 10 | WWDC26: Camera and Photo Technologies Group Lab | https://developer.apple.com/videos/play/wwdc2026/8018/ | Read (extract) |
| 11 | WWDC22: What's new in PhotoKit | https://developer.apple.com/videos/play/wwdc2022/10132/ | Read (extract) |
| 12 | WWDC23: What's new in privacy | https://developer.apple.com/videos/play/wwdc2023/10053/ | Read (extract) |
| 13 | PHAuthorizationStatus.limited | https://developer.apple.com/documentation/photos/phauthorizationstatus/limited.md | Read (full text) |
| 14 | Selecting Photos and Videos in iOS | https://developer.apple.com/documentation/photokit/selecting-photos-and-videos-in-ios.md | Read (full text) |
| 15 | App Review Guidelines | https://developer.apple.com/app-store/review/guidelines/ | Read (extract, both halves) |
| 16 | Photos Library Access analytics report | https://developer.apple.com/documentation/analytics-reports/photos-library-access.md | Read (full text) |
| 17 | PHAsset | https://developer.apple.com/documentation/photos/phasset.md | Read (full text) |
| 18 | Apple Support: Set up and use iCloud Photos | https://support.apple.com/en-il/108782 | Read (extract) |
| 19 | isNetworkAccessAllowed | https://developer.apple.com/documentation/photos/phimagerequestoptions/isnetworkaccessallowed.md | Read (full text) |
| 20 | PHAsset.addedDate | https://developer.apple.com/documentation/photos/phasset/addeddate.md | Read (full text) |
| 21 | PHAssetExtendedMetadata | https://developer.apple.com/documentation/photos/phassetextendedmetadata.md | Read (full text) |
| 22 | prefetchAssetExtendedMetadata | https://developer.apple.com/documentation/photos/phfetchoptions/prefetchassetextendedmetadata.md | Read (full text) |
| 23 | PHAssetExtendedMetadata.timeZone | https://developer.apple.com/documentation/photos/phassetextendedmetadata/timezone.md | Read (full text) |
| 24 | PHFetchResult | https://developer.apple.com/documentation/photos/phfetchresult.md | Read (full text) |
| 25 | Forum: performant method to fetch just images | https://developer.apple.com/forums/thread/79409 | Read (extract) |
| 26 | Stack Overflow question (copy hosted at kiwix.lema.org, as returned by search) | https://kiwix.lema.org/stackoverflow.com_en_all_2023-11/questions/51329822/performance-for-retrieving-phassets-with-moments | Read (extract) |
| 27 | Forum: fetch slower in iOS 16+ | https://developer.apple.com/forums/thread/720907 | Read (extract) |
| 28 | PHFetchOptions | https://developer.apple.com/documentation/photos/phfetchoptions.md | Read (full text) |
| 29 | Forum: Time zone for PHAsset creationDate | https://developer.apple.com/forums/thread/729007 | Read (extract) |
| 30 | Forum: metadata differs, PHAsset vs PHPickerResult | https://developer.apple.com/forums/thread/768203 | Read (extract) |
| 31 | PHAssetCollectionSubtype | https://developer.apple.com/documentation/photos/phassetcollectionsubtype.md | Read (full text) |
| 32 | Forum: capture date displayed is incorrect | https://developer.apple.com/forums/thread/842991 | Read (extract) |
| 33 | Apple: Photos & Privacy | https://www.apple.com/legal/privacy/data/en/photos | Read (extract) |
| 34 | includeHiddenAssets | https://developer.apple.com/documentation/photos/phfetchoptions/includehiddenassets.md | Read (full text) |
| 35 | Forum: Personal vs Shared Library assets (Apple reply) | https://developer.apple.com/forums/thread/833093 | Read (extract) |
| 36 | Forum: only fetch from current user's library | https://developer.apple.com/forums/thread/798440 | Read (extract) |
| 37 | PHAssetSourceType | https://developer.apple.com/documentation/photos/phassetsourcetype.md | Read (full text) |
| 38 | includeAssetSourceTypes | https://developer.apple.com/documentation/photos/phfetchoptions/includeassetsourcetypes.md | Read (full text) |
| 39 | PHPersistentChangeToken | https://developer.apple.com/documentation/photos/phpersistentchangetoken.md | Read (full text) |
| 40 | PHPhotoLibraryPersistentChangesObserver | https://developer.apple.com/documentation/photos/phphotolibrarypersistentchangesobserver.md | Read (full text; no description on page) |
| 41 | Choosing Background Strategies for Your App | https://developer.apple.com/documentation/backgroundtasks/choosing-background-strategies-for-your-app.md | Read (full text) |
| 42 | WWDC25: background tasks session (227) | https://developer.apple.com/videos/play/wwdc2025/227/ | Read (extract) |
| 43 | BGProcessingTask | https://developer.apple.com/documentation/backgroundtasks/bgprocessingtask.md | Read (full text) |
| 44 | Performing long-running tasks on iOS and iPadOS | https://developer.apple.com/documentation/backgroundtasks/performing-long-running-tasks-on-ios-and-ipados.md | Read (full text) |
| 45 | Uploading asset resources in the background | https://developer.apple.com/documentation/photokit/uploading-asset-resources-in-the-background.md | Read (full text) |
| 46 | Forum: BGAppRefreshTask pending 6 to 12 hours | https://developer.apple.com/forums/thread/862563 | Read (extract) |
| 47 | Forum: processing task after force-quit (Apple replies) | https://developer.apple.com/forums/thread/793189 | Read (extract) |
| 48 | ClassifyImageRequest | https://developer.apple.com/documentation/vision/classifyimagerequest.md | Read (full text) |
| 49 | Classifying images for categorization and search | https://developer.apple.com/documentation/vision/classifying-images-for-categorization-and-search.md | Read (full text) |
| 50 | Apple ML Research: on-device scene analysis | https://machinelearning.apple.com/research/on-device-scene-analysis | Read (extract) |
| 51 | Apple documentation: Updates (27 releases) | https://developer.apple.com/documentation/updates.md | Read (full text) |
| 52 | Forum: Accessing photo library personas | https://developer.apple.com/forums/thread/722050 | Read (extract) |
| 53 | Forum: People, Places and Shared Albums | https://developer.apple.com/forums/thread/688345 | Read (extract) |
| 54 | fetchMoments(with:) | https://developer.apple.com/documentation/photos/phassetcollection/fetchmoments(with:).md | Read (full text) |
| 55 | Forum: PHAsset.location and geocoding limits | https://developer.apple.com/forums/thread/650505 | Read (extract) |
| 56 | MKReverseGeocodingRequest | https://developer.apple.com/documentation/mapkit/mkreversegeocodingrequest.md | Read (full text) |
| 57 | Forum: MKReverseGeocodingRequest rate limit (Apple reply) | https://developer.apple.com/forums/thread/795522 | Read (extract) |
| 58 | Storyo: Automatic Curation of Photo Memories | https://medium.com/storyo/automatic-curation-of-photo-memories-through-unsupervised-learning-53cc985aa7ac | Read (extract) |
| 59 | CLVisit | https://developer.apple.com/documentation/corelocation/clvisit.md | Read (full text) |
| 60 | Requesting authorization to use location services | https://developer.apple.com/documentation/corelocation/requesting-authorization-to-use-location-services.md | Read (full text) |
| 61 | Forum: visits and significant changes (Apple reply, June 2026) | https://developer.apple.com/forums/thread/791470 | Read (extract) |
| 62 | Forum: didVisit unreliable after iOS 26 | https://developer.apple.com/forums/thread/807301 | Read (extract) |
| 63 | Independent write-up: Visit Monitoring (2020) | https://felginep.github.io/2020-06-09/visit-monitoring | Read (extract) |
| 64 | startMonitoringSignificantLocationChanges() | https://developer.apple.com/documentation/corelocation/cllocationmanager/startmonitoringsignificantlocationchanges().md | Read (full text) |
| 65 | Forum: significant change without background mode (Apple reply) | https://developer.apple.com/forums/thread/818370 | Read (extract) |
| 66 | CLMonitor | https://developer.apple.com/documentation/corelocation/clmonitor-2r51v.md | Read (full text) |
| 67 | Monitoring the user's proximity to geographic regions | https://developer.apple.com/documentation/corelocation/monitoring-the-user-s-proximity-to-geographic-regions.md | Read (full text) |
| 68 | Forum: 2.5.4 rejection about background location | https://developer.apple.com/forums/thread/750991 | Read (extract) |
| 69 | Individual's guide: Manage your Google Maps Timeline | https://groups.google.com/g/dennisallard/c/05cQw6LTHJA | Read (extract) |
| 70 | Google: Manage Timeline for iPhone | https://support.google.com/accounts/answer/4388034 | Read (extract) |
| 71 | Google: Update Google Maps to use Timeline on your device | https://support.google.com/maps/answer/14169818 | Read (extract) |
| 72 | Dawarich: What's inside your Google Timeline export | https://dawarich.app/blog/whats-inside-your-google-timeline-export/ | Read (extract) |
| 73 | Developer gist: Timeline viewer with iOS format fixes | https://gist.github.com/epk/a70dd9b7a2d5bf8e5d86ebdcaefb6b32 | Read (extract; nothing downloaded or run) |
| 74 | JournalingSuggestion.Location | https://developer.apple.com/documentation/journalingsuggestions/journalingsuggestion/location.md | Read (full text) |
| 75 | NSPhotoLibraryUsageDescription | https://developer.apple.com/documentation/bundleresources/information-property-list/nsphotolibraryusagedescription.md | Read (full text) |
| 76 | Describing use of required reason API | https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api.md | Read (full text; category list not included) |
| 77 | Microsoft: Apple privacy manifest (.NET MAUI) | https://learn.microsoft.com/dotnet/maui/ios/privacy-manifest | Read (extract) |
| 78 | Sentry: Apple privacy manifest | https://docs.sentry.io/platforms/apple/data-management/apple-privacy-manifest/ | Read (extract) |
| 79 | App Privacy Details on the App Store | https://developer.apple.com/app-store/app-privacy-details/ | Read (extract) |
| 80 | "They Know Where You Live!" (arXiv 1202.3504) | https://arxiv.org/pdf/1202.3504 | Read (extract) |
| 81 | PHAsset.rating | https://developer.apple.com/documentation/photos/phasset/rating-swift.property.md | Read (full text) |
