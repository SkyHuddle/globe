# Travel globe app blueprint

## At a glance

Build a private, personal globe first, launch it, then add the social features.

- **In the first version:** a free photo scan that fills the globe, one continuous zoom from Earth to a single place, and place pages with visits, ratings and notes. It also has "one year ago today", basic statistics and a recap video.
- **After launch:** shared maps and "Same Day, Two Cameras", then "Before We Met" after its own safety and legal review.
- **The promise:** your cities automatically, your places in a few taps. Photos cannot reliably identify every restaurant.
- **The opening:** several apps already scan photos onto a globe. We found none that builds a lasting history for each place from years of old photos.

**Two decisions we need first**

1. Do we build the globe on Mapbox, a paid map engine we can restyle, instead of Apple's maps? We recommend yes.
2. Do we launch the personal app before the social features? We recommend yes. It changes the order we agreed.

**What the globe prototype must prove:** one engine can carry a globe as beautiful as your mockup down to a night-time city street. It must do so with no visible jump, with 1,300 photo pins and glass controls, at 60 frames per second on the oldest iPhone we support.

## Scope of the first version

The first version is everything one person needs to see their life on a globe, with no account and no server holding their history.

| Feature | When | Why |
|---|---|---|
| Photo history, globe, zoom, basic statistics | First version | The core promise |
| Place pages: visits, photos, ratings, notes, "one year ago today" | First version | The clearest open space in the market |
| Simple recap video | First version | It spreads the app without hosting anything private |
| Adding places by hand or from selected photos | First version | Apple expects alternatives to full photo access |
| Achievements, bucket lists, widgets | First update | Common elsewhere, not a reason to switch |
| Imports from Google Timeline and Pin Traveler | First update | Each needs its own file reader |
| Shared maps, Same Day Two Cameras | Social release 1 | Need consent, reporting and blocking |
| Before We Met | Social release 2 | Highest risk of harm |
| Detecting visits without photos | Later, optional | Needs "Always" location access, and a developer reports it is unreliable on iOS 26 |
| Public feed, face recognition | Not planned | High moderation or legal risk |

## Build order

Each stage must pass its test before the next one starts.

1. **Globe prototype.** Proves the look, the zoom and the speed with test pins (pass marks below).
2. **Photo engine.** Proves that real libraries become a history people recognise. Time scans of 50,000 to 200,000 items, and hand-check 1,000 visits from 10 to 20 volunteers.
3. **Launch of the personal app.** Proves that people finish the scan, share the recap and still return in month three.
4. **Social release 1.** Proves that invitations bring in friends and that consent, reporting and blocking work.
5. **Social release 2.** Proves that neither person can learn more than the agreed overlap. It needs an outside security review and advice from domestic abuse specialists.

**Pass marks for the globe prototype**

| Question | Pass mark |
|---|---|
| Is it beautiful enough? | You approve it side by side with the mockup |
| Is the zoom seamless? | No jump, flash or pin flicker from Earth to street, both ways, by free pinch |
| Is it smooth? | Steady 60 frames per second on the oldest supported iPhone, near 120 on a current Pro |
| Does it stay cool? | 10 minutes of browsing with no heat warning or slowdown |
| Do other places look good? | Chicago, a mid-size US city, Tokyo, Cape Town and a small town |
| Is the glass readable? | Clear over bright cities and snow, and with Reduce Transparency on |
| Does it survive a bad connection? | The globe always draws from images stored in the app |

## The globe and the zoom

Use Mapbox, with our own Earth drawn inside its engine. It is the only ready option we found with a real globe, a restylable night city and no handover between two maps.

| | Mapbox, our skin (recommended) | Apple MapKit | Our own globe plus a map engine |
|---|---|---|---|
| Globe | Glow and stars built in; we add clouds and night lights | Apple's satellite look, not restylable | Full control |
| City | Night lighting, own colours, 3D buildings | Detailed 3D in 40 listed places | Depends on the engine beneath |
| Zoom | One engine; turns flat near zoom level 6 | One engine; developers report the drawn style goes flat at globe scale | Two views to match, so a visible seam is the main risk |
| Effort (estimate, one or two experienced engineers, map only) | 8 to 14 weeks | 4 to 8 weeks | 16 to 28 weeks |

**The fallback** is Apple MapKit, if Mapbox fails on speed, heat, cost or terms. If it fails only on beauty, we draw our own globe and hide the switch inside a scripted flight. We build a small MapKit version beside the prototype for comparison.

### What premium means here

Premium means one unbroken world that answers your finger instantly and shows your own life first. These values are starting points for the prototype, not tested results.

| Level | Camera and light | Map detail | Pins |
|---|---|---|---|
| **Earth** (zoom 0 to 3) | Straight on, with a slow drift that stops on touch. Stars, blue edge glow, moving clouds, city lights on the night side | Country borders only. Visited countries brighter, others dimmer | At most 12 photo pins, one per country or region, with a count |
| **Country** (3 to 5) | Clouds thin out. Tilt up to 15 degrees | State lines fade in, visited countries first | One per state or main city |
| **State** (5 to 9) | Stars and glow gone by zoom 6. Tilt up to 30 degrees | Satellite texture gives way to the drawn map. City names appear | One per city, with its number of places |
| **City** (9 to 15) | Tilt up to 55 degrees. Night light, 3D buildings rising | Neighbourhood and water names, category filters | One per place, grouped where they would overlap |
| **Place** (15 and closer) | Camera settles around the building | Surroundings dim. The card rises into a full page | The chosen pin opens into its photos, by visit |

**Movement:** a pinch moves freely through every level. A tap flies there in about 2.5 seconds, any touch stops the flight, and going back retraces the path. With Reduce Motion on, flights become short cross-fades.

**Photo pins:**

- Each pin is a rounded photo tile with a stem and a dot, as drawn. The tile shifts to avoid overlaps.
- The chosen pin grows about 1.4 times, turns orange and shows its name.
- Groups split outward as you zoom in and fold back as you zoom out. Pins fade at the globe's edge.
- A solid outline means a confirmed place. A softer one means only the area is known.
- Mapbox says live pin views work well below about 100. So most pins are drawn as grouped images, and only the chosen one is live.

**Liquid Glass:**

- Use it for controls: tab bar, search, filters, back, share and the plus button. Keep the orange tint for the main action.
- Do not use it for content: statistics, the "1 year ago today" card, the place card and pins get solid dark surfaces. Apple's guidance keeps glass out of the content layer.
- Never put glass on glass. Glass over a moving 3D map may be the tightest performance point, and we found no measurements of it.

### Beating the mockups

- **The globe builds itself.** During the first scan, pins land in date order while the counters climb.
- **The light means something.** Opening a memory sets the city to dawn, day, dusk or night, matching when the photo was taken. Mapbox has those four settings.
- **The memory card is a doorway.** Tapping "1 year ago today" flies from Earth to that street.
- **The numbers are honest.** "Places" counts only confirmed or high-confidence matches.

### What the mockups show that is hard or unproven

- Nothing ready-made gives the "My world" screen as drawn. We found no example of the full effect inside Mapbox.
- The Chicago screen is an illustration. Mapbox can get near its mood, but lit windows on ordinary buildings are not confirmed, and other cities will look plainer.
- The Wildberry dot appears to sit in the park, not on a building. Real photo locations drift too. The header also says 24 places but five pins show, so grouping needs designing.

## The photo engine

The phone reads the date and location stored with each photo, works out where you were, and uploads no photos.

### Permission and first import

1. Show a sample globe, and ask for access only after a tap on "Build my globe". iOS shows its prompt once.
2. **Full access** gives the automatic history. **Selected photos** gives "add a trip". **Declined** still allows adding places by hand.
3. Ask early whether the person shares a photo library. Apple offers no way to tell a partner's shared photos apart, so trips must be easy to remove.
4. A quick first pass fills countries, states and cities from data stored in the app. A slower second pass finds places.

### From photos to places

1. Leave out screenshots, photos without a location and points at flight altitude. Treat airport-only stops as transit.
2. Group photos into visits, starting at about 50 metres and 60 to 90 minutes.
3. Work out home and work, ask the person to confirm, and keep both out of place matching.
4. Match each visit against an open place list, using distance, time of day, length of stay and what the photos show. Include places that have since closed.
5. Save each visit with its time zone and a confidence level. Later scans never overwrite the person's edits.

### How reliable is it?

Countries and cities should mostly be right, and restaurants in busy streets often wrong. **Every figure in this table is a research estimate, not a measurement.**

| Situation | Right first time | Right in top five | What the app does |
|---|---|---|---|
| Country, state, city | Over 99%, about 98%, 90 to 95% | Not applicable | Fills in automatically |
| Stadium, zoo, large park | 85 to 95% | About 98% | Names it |
| Large museum | 75 to 90% | About 95% | Names it when there are several photos |
| Stand-alone restaurant | 65 to 80% | About 90% | Names it only with food photos and no close rival |
| Restaurant in a dense block | 30 to 50% | 65 to 80% | Suggests, never asserts |
| Shop or restaurant in a mall | 15 to 35% | 40 to 60% | Names the mall, then asks |

Across a whole library, the research estimates 15 to 25% of photos matched to a place automatically and 20 to 30% needing a tap. The other 50 to 60% stay at city or neighbourhood level. In published tests, the nearest place was right anywhere from 17.5% to 90% of the time.

So the app asks one quick question per visit, with a best guess and four alternatives. It asks at most 10 to 15 per session and never holds up the globe.

### Staying up to date

"Your globe updates itself as you travel" is a fair promise, but "instantly" is not. iOS decides when background work runs. Regular users should usually see new photos by the next morning, and opening the app catches up.

## Social features and their privacy rules

Every social feature is off by default, invitation only, and shares a reduced copy, never the real history.

| Feature | Who already does it | How ours works | Privacy rules |
|---|---|---|---|
| **Shared maps** | Pin Traveler, Mapsake, been, Polarsteps | You pick trips; invited people see cities by month | View only. Exact places added one by one. A reminder every 90 days of who has access |
| **Same Day, Two Cameras** | TripTrace added a photo swap on 18 October 2026 | One person creates a memory and invites others. Each phone suggests photos to its owner only | Nothing pre-selected. Exact location and time removed. Any member shown can remove a photo |
| **Before We Met** | CrossedPaths, Crossi, Invisible String | Two people who know each other compare city and month, then reveal more in steps that both approve | See below |
| **Recaps** | Pin Traveler, Polarsteps, been | Vertical video, offered after a trip ends | No location data, no home. Anyone named approves first |

Nothing is ever live, and notifications never name a person or place. Homes, schools, health sites, places of worship and shelters are held back before anything is shared. Social features start at age 16.

### Before We Met

The likely misuse comes from someone the user knows, such as a controlling partner, so two yeses are not enough.

- Both people are 18 or over and connect in person or by a one-time link. The app never suggests strangers.
- Both enter the month they met, the two must agree, and nothing after it is compared.
- Each confirms on their own phone. Results wait until the next day, and either can cancel silently.
- Both always see the same thing at the same time. "No crossings to show" never says why.
- A repeat needs fresh agreement and a 90-day wait, so nobody can probe.
- The two phones compare through a method that reveals only matches, and no server of ours holds either history. An expert must review it.

Many pairs will have no overlap, so the empty result needs a good design.

## App Store review and privacy law checklist

Keeping history on the phone avoids most of the legal load. This is not legal advice, and a lawyer should review items marked **(lawyer)**.

**Dates**

- **1 January 2027:** California's app age law starts. Texas has applied to new Apple accounts since 4 June 2026. Even a non-social app probably needs the age check **(lawyer)**.
- **12 January 2027:** every app must have answered Apple's new "Shared Location" age question. We answer it at first submission and again before shared maps.

**Before the first submission**

- A company with an organisation developer account.
- A privacy policy **(lawyer)**, a privacy manifest and an accurate privacy label.
- The app works with selected photos or none, and paid features do not depend on photo access.
- No account, contacts permission or location permission.
- A "delete everything" button, a sample library for Apple's reviewers, and credits for imagery and place data.

**Before any social release**

- Filtering, reporting, blocking, and a published contact who answers.
- Separate consent for each feature and each person.
- A written privacy impact assessment, and a check of UK, EU and US rules on sharing **(lawyer)**.
- No face recognition. Illinois requires a written release from each person scanned.
- No upload of visits near health sites. Washington's health data law has no minimum revenue **(lawyer)**.
- No matchmaking language, because Apple's dating category carries an 18+ rating.

## What the research changed

The idea is still worth building, but photo scanning and a 3D globe are no longer special. We read listings and reviews, and did not install these apps.

- **Pin Traveler has moved on.** It has a paid photo scanner, a globe, shared maps, trip videos and Liquid Glass, with 4.7 from about 8,900 US ratings.
- **Scanning is common.** At least 13 iPhone apps do some version of it. TripTrace is closest, with a night globe and photo swap.
- **Apple is the quiet threat.** Apple Maps already records visited places for free, using location instead of photos.

**Where this app can win**

1. **The first two minutes:** a free, accurate scan. Pin Traveler charges for its scanner.
2. **Place memory:** one cafe, every visit, every photo, across the years.
3. **Calm and trust:** one globe, few modes, easy corrections. Some Pin Traveler reviewers complain of clutter.
4. **Two-person memories** that stay on both maps. We found nobody doing this.

**Where the research pulled in different directions**

| Tension | What we do |
|---|---|
| Apple's place data may appear only with an Apple map and may not be stored long term | Use Foursquare's open list of about 109.6 million places. We may store it, and it works with either map engine |
| The privacy promise versus Mapbox, which collects usage data unless people opt out | Offer a clear off switch and declare it. Download place data by broad area, never sending exact points. Do not claim "we collect nothing" |
| Growth favours web links that open without the app; privacy favours hosting nothing | Launch with exported video. Decide on hosted links before social release 1 |
| Pricing advice charges for place history, but also says never to hide people's own data | Keep places free and charge for extras |

## Costs

Map display is cheap, and we avoid paid place lookup, the cost that could hurt.

| Item | 10,000 monthly users | 100,000 monthly users | Note |
|---|---|---|---|
| Mapbox maps | $0 | $300 a month | Free to 25,000; a reinstall counts again |
| Apple maps (fallback) | $0 | $0 | Believed free, not confirmed |
| Open place data | Cents or less per user | Cents or less per user | Estimate, plus a monthly update job |
| Google place lookup (avoided) | $64 to $160 per first import | About $13 per import at high volume (calculated) | Its rules also forbid use with a non-Google map |

History sits in each person's own iCloud, at no cost to us. We did not price legal work, security review, test phones or answering reports.

On income, the median travel app charges $20 a year. At the median for free-to-start apps, 100,000 installs would bring about $38,000 in 60 days (an illustration, not a forecast). Polarsteps reports over EUR 20 million in revenue, long from printed books, so test books later.

## Decisions for you

The first two come before the next stage.

1. **Shall we build the globe on Mapbox?** We recommend yes. It is free up to 25,000 monthly users, and ties us to Mapbox's prices, visible logo and data disclosure. Apple's maps would save weeks but give up the custom look.
2. **Shall we launch before the social features?** We recommend yes. You learn sooner whether the scan delights people, but early growth rests on recap videos. Social first puts consent, moderation and legal work before launch.
3. **How much do we promise about restaurants?** We recommend "your cities automatically, your places in a few taps", a smaller claim we can keep.
4. **Is iOS 26 the minimum version?** We recommend yes, because Liquid Glass starts there. Apple counted 79% of iPhones on iOS 26 in June 2026, so some people are left out.
5. **What do we charge for?** We recommend a free scan, globe, places and basic recap. About $29.99 a year or $4.99 a month would add advanced statistics, styles and high-quality video.
6. **Will you form a company and pay for a lawyer?** We recommend both before the first submission. We have no prices yet.
7. **What is the app called?** Avoid "Globe", which a similar app uses. "Before We Met" is close to "CrossedPaths: Before You Met", so treat feature names as working titles until a trademark check.

**Settled for now** (tell us if you disagree)

- iPhone only, with a dark map and one orange accent.
- No advertising and no outside analytics tools in the first version.
- History lives on the phone, with a private, encrypted iCloud copy.
- One border dataset for both the map and the counts, and people can correct a country.
- Our own code layer around the map engine, so it can be replaced.

## Risks and open questions

The two largest risks are a custom Earth that fails to look or run as hoped, and people refusing full photo access.

- **Photo access:** the automatic promise fails without it, and we found no figures on how many refuse.
- **Speed:** nothing here has run on a device, and we found no published test of scanning very large libraries.
- **Wrong days:** time zones can put travel photos on the wrong date. iOS 27.3 helps; older versions need an approximation.

**Open questions**

- Which is the oldest iPhone we support, and which phones can we test on?
- Do Mapbox's product terms allow everything planned here? We have not read them in full.
- Will Apple accept private iCloud sharing that we cannot see or moderate? We should ask before building it.
- How complete is Foursquare's record of closed places for 2010 to 2015?

## Sources

All were read on 24 December 2026, many as extracts or stored copies. Check exact wording before relying on it.

- **Photos and iOS:** Apple developer documentation on PHAsset, photo privacy and background work. Apple Developer Forums on shared libraries and visit detection. Apple's iOS usage figures (7 June 2026).
- **Globe and design:** Mapbox pricing, iOS guides and Standard style guide. NASA image pages. Apple's MapStyle documentation, iOS 27 Feature Availability, design guidance on materials, and forum threads on the globe.
- **Place matching:** Apple Developer Program License Agreement, Attachment 6 (29 October 2026). Foursquare Open Source Places release notes (December 2026). Google Maps Platform pricing and service terms (December 2026). Studies: "Personalized Visited-POI Assignment to Individual Raw GPS Trajectories" and "POIFormer" (2025).
- **Review rules and law:** Apple's App Review Guidelines (16 October 2026), age rating notice (2 November 2026), age assurance Q&A and Texas update (3 June 2026). Security Boulevard on app store age laws (30 November 2026). Washington chapter 19.373. Illinois Biometric Information Privacy Act. UK Information Commissioner's Office on high-risk processing. Apple CloudKit documentation.
- **Competitors and pricing:** App Store listings for the apps named above. Pin Traveler's website, and mwm.ai's analysis of its reviews. MacRumors iOS 27 Maps guide. Polarsteps interview with Clare Jones (28 October 2026). RevenueCat, State of Subscription Apps 2026.
