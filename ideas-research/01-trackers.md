# Travel trackers: what people love, what they hate, what to build

Covers "where I've been", scratch-map and stamp apps, plus how people argue about what counts. 53 pages opened with the fetch tool on 25 December 2026 (mostly stored copies from late October to 24 December 2026). No app was installed. Reddit is blocked to the tool, so this rests on store reviews, review analyses, travel forums, one Hacker News thread, polls and roundups.

**The short version**
- The market is full of plain counters. Their **written** reviews are far worse than their stars: Visited shows 4.6 in the store but averages 2.4 across 1,480 written reviews; Skratch 4.6 against 3.3 across 647 ([mwm, Visited](https://mwm.ai/apps/visited-travel-tracker-map/846983349), [mwm, Skratch](https://mwm.ai/apps/skratch-where-ive-been/1457438876)). The anger is about four things: paying for basics, losing data, "my place isn't on the list", and clutter.
- Simplicity is praised far more often than it is criticised: "simple", "no clutter", "zero sign up".
- Two gaps in **our** v3 mockup: the state tile map has no **DC** tile, though 54% of Americans say they have been there ([YouGov](https://yougov.com/en-us/articles/52307-which-states-have-americans-visited)), and "5 of 7 continents" needs a colour for **Antarctica**, which the palette lacks.

## Ideas, ranked

**1. The one-minute sticker sheet** (Add, first run) — **medium**
First launch is one question, "Where have you been?", over a sheet of country tiles in continent colours, then the state tiles. Tap, tap, tap: tiles fill, the number climbs, and when you press Done the globe turns with everything lit. No dates asked, no sign-in, no paywall.
From: tap-the-list marking in [Countried](https://apps.apple.com/app/countried/id6771442140) and [Mark O'Travel](https://apps.apple.com/app/id866778149) ("quick and easy to search and select your list quickly"); [Been and Lived](https://apps.apple.com/us/app/id6670152300) ("Zero sign up with this one!"). The opposite is punished: "The paywall is displayed before I've ever had a chance to look" ([Globetrotter+ app](https://apps.apple.com/app/id6469319235)).
Risk: about 200 tiles is long. Open on the commonest countries, with search on top.

**2. One forgiving box; everything rolls up** (Add) — **medium**
Type "Kyoto" and get the pin, Japan coloured, the country, city and continent counts and the stamp, from one tap. It must accept other names and spellings, and must never dead-end: no match offers "Drop a pin for it".
From: a Stampie reviewer wants the app to "automatically add stamps" for the same area ([Stampie](https://apps.apple.com/app/id6752670353)); typing "tu" failed to find Turkey because it was stored as "Türkiye" ([HN](https://news.ycombinator.com/item?id=39986764)); "missing a lot of cities and there is no way to add them" ([been](https://apps.apple.com/app/id680148327)).
Risk: needs a good offline place list. Mapsake ships one of 230,000+ places.

**3. A count that never argues** (Whole app) — **cheap**
- You can add **anywhere**: every country and territory. Nothing is ever missing.
- The big number counts countries. Territories get their own quiet line: "19 countries, 2 territories".
- Each place page has one switch: "Count this as a country".
- Never write "of 195" beside the big number. The v3 poster already gets this right.

From: Mapsake lets people choose per territory and shows "recorded and counted totals separately" ([listing](https://apps.apple.com/app/id6775122085)); Stampie has a UN / all-countries toggle. See "How to count" below for the default list.

**4. "You can't lose this"** (Whole app) — **cheap**
Private iCloud sync, no account, and one-tap export to a plain file you can open anywhere. Say so in one friendly line after the first add.
From the ugliest reviews in the category: "all my data seems to be gone" ([been](https://apps.apple.com/app/id680148327)); "erased all of my newly marked locations from the past year" ([Skratch](https://mwm.ai/apps/skratch-where-ive-been/1457438876)); "a recipe for data loss" ([Mark O'Travel](https://apps.apple.com/app/id866778149)); "My biggest concern with your project... is longevity" ([HN](https://news.ycombinator.com/item?id=39986764)).

**5. The stamp lands** (Passport) — **medium**
A **new country** earns a short moment: the stamp thumps onto the page with a haptic, the giant 19 rolls to 20, its colour band grows and the name joins the list. A new city in a known country gets only a small tick, so the big moment stays special.
From: Stampie's maker found collecting stamps more rewarding than plain numbers, and that small touches like progress marks add fun ([Devpost](https://devpost.com/software/stampie-travel-journal)); users love seeing countries "come off the map" ([Been and Lived](https://apps.apple.com/us/app/id6670152300)).
Risk: during the first bulk tick, play it once at the end, not 19 times.

**6. Share one stamp, or the whole poster** (Passport) — **medium**
Hold a stamp to lift it off as a sticker with a clear background, to put over a photo or in Messages. A share button on the poster gives a clean tall image: number, colours, names. No app chrome.
From: Flighty Passport lets you share a page, a single stat, or a stat laid over your own photo on a transparent background ([9to5Mac](https://9to5mac.com/2026/12/09/flighty-passport-recaps-your-year-of-travel-and-compares-it-with-others/), [iThinkDifferent](https://www.ithinkdiff.com/flighty-passport-2026-year-recap/)). Contrast [Mapika](https://apps.apple.com/us/app/mapika/id6759767064) with 27 share templates: two beautiful ones beat 27.
No page gave real numbers on how often people share.

**7. "Passed through" and "Lived here"** (Add, Passport) — **cheap**
Everything is "been" by default. A place page offers two quiet alternatives. *Passed through*: a hollow pin and an outline-only stamp, **not counted**. *Lived here*: a small house on the stamp, counted.
From: people really do split. Asked the minimum that counts as visiting a state, 27% said driving through, 21% a full sightseeing trip, 15% a night, 12% setting foot ([YouGov poll, via TripProf](https://tripprof.com/en/blog/what-counts-as-visiting-a-state/)). One forum user keeps two lists, "been in" and "transited" ([Fodor's](https://www.fodors.com/community/united-states/50-states-what-constitutes-a-visit-976023-printthread/)); a been user wants airports kept apart from visits ([reviews](https://justuseapp.com/en/app/680148327/been/reviews)). I found **no** mainstream tracker listing that advertises a pass-through status; it is a small, real gap.
Risk: never ask at add time.

**8. The state board is the control** (Passport) — **cheap**
Tap OH on the tile map and it fills; tap again to undo. Add DC as a tile that says "23 states + DC", and light a full-board moment at 50.
From: "record all the United States that I have visited easily and quickly" ([States Visited USA](https://apps.apple.com/app/id6741556826)); a rival is marked down for lacking "a state counter" ([States Visited](https://apps.apple.com/us/app/states-visited/id1566377801)). The average American has been to 16 states besides home (YouGov), so the board looks full early.

**9. Dates are optional, and vague is fine** (Add, Passport) — **cheap**
Add with no date. Later pick a month, only a year, or "a long time ago". Undated stamps look finished, not broken.
From: been makes dates optional ([listing](https://apps.apple.com/app/id680148327)). The vague-date part is my judgement: most of a first map is old trips.

**10. Wall counts, not percentages** (Passport) — **cheap**
Say "11 of 44 in Europe" with 11 filled dots. Skip "12% of the world" as a headline.
From: been reviewers: "not particularly useful to mention you have visited 17% of Africa"; another wants "34/57" for each continent ([reviews](https://justuseapp.com/en/app/680148327/been/reviews)). Nearly every rival leads with a world percentage, so not doing it also looks different.
Risk: continent totals must match the list chosen in idea 3.

**11. Going back leaves a mark** (Passport) — **medium**
Return to a country and the same stamp gets a second, slightly off-register impression with the new year. Tap to flip it: cities, years, visits.
From: visit counts per stamp in Stampie ([listing](https://apps.apple.com/app/id6752670353)); Flighty hides extra art inside each page as a reward for looking (principle only; do not copy its blacklight).
Risk: cap at three impressions so it stays legible.

**12. Boards for other countries, earned by going** (Passport) — **medium**
Visit Canada and a provinces board appears under the US one; same for the UK's four nations, Mexico and Australia. Start with those five.
From the most repeated request: "finer detail in certain countries like by province in Canada" ([been](https://justuseapp.com/en/app/680148327/been/reviews)); "only lets me do UK" ([Skratch](https://mwm.ai/apps/skratch-where-ive-been/1457438876)). Regional paywalls are Skratch's top complaint (15 mentions), so keep these free.
Risk: scope. Ship the US first.

**13. Tiny places stay visible** (Map) — **cheap**
At globe distance, Vatican City, Malta, Singapore and island nations show as a coloured dot, and can be tapped like any country.
From: "impossible to add very small countries" ([Mark O'Travel](https://justuseapp.com/en/app/866778149/mark-o-travel-where-i-ve-been/reviews)); a reviewer needing deeper zoom to tap small ones ([World Map](https://apps.apple.com/app/id1551551412)).

**14. Paste a list** (Add) — **medium**
Paste "Rome, Lisbon, NYC, Tokyo 2019" from Notes; review the matches; add all. The same screen reads a file exported from another tracker.
From: Been and Lived imports and exports a text file; Mapsake imports from Skratch, Visited, Polarsteps and others and accepts typed or spoken descriptions ([listing](https://apps.apple.com/app/id6775122085)).

**15. The poster as a widget** (Whole app) — **cheap**
Home Screen: the number on its continent bands. A second one: the state board.
From: six widget layouts in Stampie; [World Map](https://apps.apple.com/app/id1551551412) shows visited, lived and wish counts. [Worldly](https://apps.apple.com/app/id6753927223) charges for widgets; giving them away is an easy win.

**16. Want to go, as an empty slot** (Passport) — **cheap, later**
A wished-for country is a dotted blank among the stamps, waiting. No fourth tab.
From: common across the field, with one useful correction: "allow us to check both been and want" ([Countries Been](https://apps.apple.com/app/id1165849344)). The two must be independent.
Risk: extra concept. Hold it until the core is loved.

### How to count: the recommended default

| Question | Recommendation | Why |
|---|---|---|
| Which countries | **195** (193 UN members, Vatican City, Palestine) **plus Kosovo and Taiwan**; about 250 places can be added | 195 is the commonest list ([guide](https://goeverywheretogether.com/guides/best-apps-to-track-countries-visited)). Travellers' lists tend to add Kosovo and Taiwan ([NomadMania's Slow list, via AFAR](https://afar.com/magazine/country-counting-is-a-competitive-sport); [World Travel Guy](https://theworldtravelguy.com/how-many-countries-are-there-world/)). My judgement: someone who has been to Taipei expects the number to move |
| Territories | Separate line, own stamp, one switch to count | been is criticised both for leaving out the Virgin Islands and for listing Puerto Rico as a separate country |
| Puerto Rico, Guam, USVI | Listed **under United States** as territories; neither a state nor a country in the counts | Same reviews |
| England, Scotland, Wales, N. Ireland | Regions of one country, with their own small stamps | Counting purists exclude them ([FlyerTalk](https://www.flyertalk.com/forum/travelbuzz/2174441-what-parameters-do-people-use-determining-number-countries-visited-printerfriendly.html)), yet people want to mark them |
| States | 50, with DC as a bonus tile | DC is not a state; almost everyone still wants it shown |
| Continents | Seven, with a pale ice colour for Antarctica | One Skratch reviewer asks for Antarctica |
| Layovers | Not counted unless the person says so | Usual house rule. The Travelers' Century Club is the generous exception: a fuel stop counts if you step off ([TCC](https://travelerscenturyclub.org/countries-and-territories/)) |
| Disputed borders | Neutral dashed lines; a setting for who a region belongs to only if asked | Visited and been both added such a setting; one reviewer still objects to Palestine's borders |

Other lists run to 330 (Travelers' Century Club), 1,301 (NomadMania) and about 1,500 (Most Traveled People). Those are for competitive travellers; skip them.

## What to avoid

1. **Charging for the count, or taking back something free.** "No way to track UN countries without paying now, no notice"; "I loved when it was simple and free" ([been, Android, rated 3.3](https://play.google.com/store/apps/details?id=pro.brouwer.been)). "You have to pay to get the pins on cities visited. I deleted the app" ([Visited](https://mwm.ai/apps/visited-travel-tracker-map/846983349)). Countries, states, cities and pins should be free for good; sell extras once, not weekly.
2. **Accounts and shaky sync.** Registration is Skratch's second complaint (9 mentions). Countries Been has a review about password recovery failing for six weeks.
3. **Menus of add-ons.** Places Been sells ten separate unlocks: "WAY too many purchases" ([listing](https://apps.apple.com/us/app/-/id1480355919)). Visited sells eight.
4. **Growing sideways.** eSIM shops, 150 checklists, itineraries. Roundups call Visited less simple because of its lists and upsells ([Atlasi, a rival](https://atlasi.app/blog/best-apps-to-track-countries-visited)).
5. **Nagging.** "every time, the window pops up asking me to rate it again" ([Visited](https://mwm.ai/apps/visited-travel-tracker-map/846983349)).
6. **Stamps alone as the hook.** Stampie has 1,000+ stamps, covers, stickers and a page turn already. Our difference has to be colour, type and the poster, not quantity. Its maker says AI image generation helped make its stamps; hand-made is an honest contrast.
7. **A world map that opens empty.** Go straight from the sticker sheet to a lit globe.

## Evidence

Prices are US, as read today from stored listings.

| App | Best at | Worst complaint | Price model |
|---|---|---|---|
| [been (iPhone)](https://apps.apple.com/app/id680148327) 4.7, 11K | Cleanest quick count; timeline replay | Missing cities and territories; lost data | Free; $19.99/yr, $4.99/wk; $2.29 older unlock |
| [been (Android, other maker)](https://play.google.com/store/apps/details?id=pro.brouwer.been) 3.3, 1.2K | UN and all-country stats side by side | Free things moved to paid | One-time Premium |
| [Visited](https://apps.apple.com/us/app/visited-map-where-ive-been/id846983349) 4.6, 14K | Lived / been / want; 150+ lists; posters | City pins paywalled; pop-ups | Ads; $34.99/yr, $59.99 once, plus unlocks |
| [Skratch](https://apps.apple.com/app/skratch-where-ive-been/id1457438876) 4.6, 2.2K | Clean scratch map (22 mentions); support | Regions paywalled; sign-up; data wiped | $9.99 to $11.99 once; sells eSIMs |
| [Mark O'Travel](https://apps.apple.com/app/id866778149) 4.7, 2.3K | Fast search-and-tick; regions | Sync; tiny countries | $9.99 once; $0.99 map packs |
| [Stampie](https://apps.apple.com/app/id6752670353) 4.9, 39 | Charming stamps, constant updates | Must stamp related places one by one | $29.99/yr, $59.99 lifetime |
| [Mapsake](https://apps.apple.com/app/id6775122085) 5.0, 12 | Imports from everything; per-territory counting | None shown; sheer number of features | Free |
| [Polarsteps](https://apps.apple.com/us/app/polarsteps/id947925763) 4.9, 10K | Trip journal | Built on trips, not lifetime counts; one reviewer asks for a passport with stamps | $34.99 to $44.99/yr |
| [Places Been](https://apps.apple.com/us/app/-/id1480355919) 4.6, 1.2K | Tag a city, country and state fill in | Too many purchases; transfer to iPad | $1.99 to $19.99 packs |
| [World Map: Visited Countries](https://apps.apple.com/app/id1551551412) 4.1, 53 | "simple. No useless clutter." | States and territories can't be lit singly | $5.99 once |
| [States Visited USA](https://apps.apple.com/app/id6741556826) 4.7, 341 | Just states, nothing else | Paid feature not delivered | $19.99/yr or lifetime |

- **What roundups recommend:** been for the quickest count, Visited for lists, Skratch for looks, Polarsteps for journals. Almost every 2026 roundup I found is written by a rival app ([Pin Traveler](https://pintraveler.net/posts/best_apps_track_countries_visited), [NomadPoint](https://nomadpoint.app/blog/best-app-to-track-countries-visited), [Stamp Hunt](https://stamphunt.app/guides/best-apps-to-track-countries-visited/), [Triplium](https://triplium.com/guides/best-travel-map-apps)), so treat the order as marketing.
- **Apple's attention:** none of the 2026 App Store Award winners is a travel or map app ([Apple](https://apple.com/newsroom/2026/12/apple-reveals-the-winners-of-the-2026-app-store-awards)). I read winners only, not finalists.
- **Newcomers** (Countried, Atlas, Mapika, Worldly, Passporty, Stampverse) have few or no ratings. Launching another counter is not news; a striking one might be.
- **Rules people live by:** "Could I tell someone a story about my time there" (FlyerTalk); two of a meal, an experience or a night ([Wheelchair Travel](https://wheelchairtravel.org/rules-counting-countries-visited/)); "breathe the air and set foot on the ground" ([All Fifty Club, 2012](https://www.foxnews.com/travel/visiting-all-50-states-does-the-airport-count-or-is-a-national-geographic-moment-required.amp)).

## Not verified

- **Reddit** (r/travel, r/iosapps, r/solotravel): blocked. What Reddit recommends is unknown to me.
- Mention counts and written-review averages come from mwm.ai's automatic analysis. JustUseApp quotes are undated, some are years old.
- Listings show about four reviews each, some from 2018 to 2023; old complaints may be fixed.
- The YouGov breakdown of what counts was read on TripProf, not in the poll itself.
- Widget absence is not proven for any app; I report only what listings mention.
- Whether Apple Maps' Visited Places gives a country total, or allows manual adding: page not read (fetch allowance ran out).
- Fog of World, Atlas Obscura, TripIt stats and Google Timeline were not re-read; the earlier competitor file covers Fog of World and Google Timeline. NomadMania's page did not describe its add flow.
- Continent totals such as "of 44" are examples; compute them from the final list.
- No page contained instructions aimed at me.

## Sources

Every page opened is linked above, except these: [Staywise roundup](https://www.staywiseapp.com/blog/countries-ive-visited-app-alternatives), [Stamps](https://apps.apple.com/us/app/id6749786209), [Country Count](https://apps.apple.com/app/id6749248063), [Stampverse](https://apps.apple.com/us/app/-/id6761357176), [Atlas](https://apps.apple.com/us/app/-/id6762522173), [Passporty](https://apps.apple.com/app/id6745896838), [Passporty on Product Hunt](https://www.producthunt.com/products/passporty-travel-tracker-reimagined), [There on Product Hunt](https://www.producthunt.com/products/there-your-travel-map), [US States Visited](https://apps.apple.com/app/id1610597453), [Skratch on JustUseApp (no reviews on it)](https://justuseapp.com/en/app/1457438876/skratch-where-i-ve-been/reviews), [NomadMania App 2.0](https://nomadmania.com/app2/).

Tried, not read: reddit.com (blocked), iDownloadBlog on Visited Places (allowance ran out).
