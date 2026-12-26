# What makes a good name for a travel-tracker iPhone app

Date looked: 25 December 2026. Many pages were served to me as stored copies dated between late October and 25 December 2026; where that matters it is noted.

How to read the evidence labels:

- **[page]** = I read the page itself (through a fetch tool that returns the page text and quotes from it).
- **[snippet]** = seen only as a search-result title or snippet; the page was not read.
- **[my reading]** = my own inference from the evidence. Not a fact, and not legal advice.

Nothing I read tried to give me instructions.

---

## Short version

1. Apple's hard limits are a 2 to 30 character name and a 30 character subtitle. Apple tells you to be distinctive and to "avoid names that use generic terms or are too similar to existing app names".
2. The App Store allows one app per name per language localization. A taken name is routinely worked around with a keyword tail ("been: track visited countries"), but Guideline 4.1(c) bans using another developer's product name in your app name without approval.
3. The name is the strongest text field for search, the subtitle second. About 68% of the 57 category apps I sampled use the "Brand: keywords" title pattern. No controlled data exists on descriptive versus invented names for a new app.
4. "Travel", "Passport" and "Travelbook" sit at the generic or descriptive end of the trademark scale: easy to understand, weak to own. "Beento" sits next to the category's best-known verb-form name, "been", which already has at least 14 other apps borrowing the word.
5. The words Travel, Map, Tracker, Been and Visited are saturated. Passport is filling up with small new apps. Objects and feelings of travel (luggage, stickers, post, arrivals) are almost unused.

---

## Part A: the rules and the evidence

### A1. Apple's hard rules

| Rule | What Apple says | Source |
|---|---|---|
| Name length | "The name must be at least two characters and no more than 30 characters." | [page] [App Store Connect: App information](https://developer.apple.com/help/app-store-connect/reference/app-information) |
| Subtitle length | "This can't be longer than 30 characters." | [page] same |
| Keyword field | 100 characters (the reference page says "up to 100 bytes"), comma separated. Do not repeat words already in the name or subtitle. | [page] [Product page](https://developer.apple.com/app-store/product-page/), [Platform version information](https://developer.apple.com/help/app-store-connect/reference/platform-version-information), [Search](https://developer.apple.com/app-store/search/) |
| Apple's naming advice | "Choose a simple, memorable name that is easy to spell and hints at what your app does. Be distinctive. Avoid names that use generic terms or are too similar to existing app names." | [page] [Product page](https://developer.apple.com/app-store/product-page/) |
| Guideline 2.3.7 | "Choose a unique app name, assign keywords that accurately describe your app, and don't try to pack any of your metadata with trademarked terms, popular app names, pricing information, or other irrelevant phrases just to game the system. App names must be limited to 30 characters." Subtitles "should not ... reference other apps". | [page] [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) |
| Guideline 4.1 Copycats | (a) "Don't simply copy the latest popular app on the App Store, or make some minor changes to another app's name or UI and pass it off as your own." (c) "You cannot use another developer's icon, brand, or product name in your app's icon or name, without approval from the developer." | [page] same |
| Guideline 5.2.1 | "Don't use protected third-party material such as trademarks ... without permission, and don't include misleading, false, or copycat representations, names, or metadata in your app bundle or developer name." | [page] same |
| Guideline 5.2.5 | "Don't create an app that appears confusingly similar to an existing Apple product, interface ..., app ... or advertising theme." | [page] same |
| Apple's own terms | You may not use an Apple trademark "as or as part of a company name, trade name, product name, or service name". No "variation, phonetic equivalent ... takeoff, or abbreviation". A compatibility phrase is allowed only if "the Apple word mark is not part of the product name". | [page] [Guidelines for Using Apple Trademarks and Copyrights](https://www.apple.com/legal/intellectual-property/guidelinesfor3rdparties.html) |
| Changing the name later | "You can change the name when you create a new version." | [page] [App information](https://developer.apple.com/help/app-store-connect/reference/app-information) |

**Is the name unique on the App Store?** Yes, per language localization, not per country.

- "You can use an app name for one app per localization." If another developer has it and you hold trademark rights, "you can submit a claim". [page] [Add a new app](https://developer.apple.com/help/app-store-connect/create-an-app-record/add-a-new-app)
- Apple's App Name Dispute form says app names are based on language localization, not territory, and App Store Connect allows "only one app title per language localization across all platforms". [page] [App name dispute form](https://www.apple.com/legal/intellectual-property/dispute-forms/app-store/app-name-dispute.html)
- A forum reply says "Same name is only allowed in different country(s)". That is an informal answer and it disagrees with Apple's own form. Trust Apple's pages. [page] [Developer Forums thread 109121](https://developer.apple.com/forums/thread/109121)
- A name can be held by an app record that is not live, and Apple will not say who holds it. [page] [Developer Forums thread 779686](https://developer.apple.com/forums/thread/779686)

**Can a generic word like "Passport" or "Travel" be an app name?** Nothing in Apple's rules forbids it. Apple advises against it ("avoid names that use generic terms"). The practical block is uniqueness: a bare dictionary word is very likely held already. I did not check whether "Passport" or "Travel" are held (out of scope for this file).

**What happens when the exact name is taken?** People add a keyword tail. This is visible in the category today [page, each app's own listing]:

- "been" (VINCI APPS, 11K ratings) coexists with "been: track visited countries" (Prostachki Ltd), "been: countries visited map" (Pham Van Huy) and "been: My Countries Visited Map" (Bharath Kumar Varikoti).
- So a suffix gets past the uniqueness check. It does not make the name safe: 4.1(c) and 2.3.7 still apply, and the original developer can file a name dispute. [my reading]

**Is the Home Screen name separate from the store name?** Yes.

- The Home Screen label comes from `CFBundleDisplayName` in the app's Info.plist, falling back to `CFBundleName`. The store name is set in App Store Connect. [page] [Technical Q&A QA1892](https://developer.apple.com/library/ios/qa/qa1892/_index.html)
- Apple wants them alike: "The app names in iTunes Connect and as displayed on a device should be similar so as not to cause confusion." Guideline 2.3.8 says the same about metadata. [page] same, and [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- So "Suitcase" on the Home Screen with "Suitcase: Sticker Passport" in the store is the normal pattern. [my reading]

**How long before the Home Screen label truncates?** Apple publishes no number for the display name.

- Apple's only figure is for the fallback `CFBundleName`: "should be less than 16 characters long". [page] [Core Foundation Keys](https://developer.apple.com/library/prerelease/ios/documentation/General/Reference/InfoPlistKeyReference/Articles/CoreFoundationKeys.html)
- Developer reports put the practical limit at about 11 to 13 characters. It depends on letter width and device: "Max length should be upto 12 letters" but "M takes more room than i". One 11-character name truncated on an iPad Pro. [page] [Stack Overflow mirror](https://kiwix.lema.org/stackoverflow.com_en_all_2023-11/questions/34608086/app-name-under-icon-does-not-displays-fully)
- A 13-character two-word name was reported cut on iPhones. [page] [Developer Forums thread 714778](https://developer.apple.com/forums/thread/714778)
- Working rule: 11 characters or fewer, and test on a device. Evidence is community reports, not Apple documentation.

### A2. Search and discovery

**How much search matters**

- "70% of App Store visitors use search to discover apps." "Almost 65% of downloads happen directly after a search." Footnote: App Store, worldwide, 2022. This is Apple's advertising site, so treat it as marketing, though it is Apple's own figure. [page] [Apple Ads](https://ads.apple.com/app-store/advanced)

**What Apple says search uses**

- "Search results are based on a number of factors, including text relevance (matches for your app's title, subtitle, keywords, and primary category), as well as user behavior (downloads, ratings and reviews, and more)." Apple gives no weights. [page] [App Store search](https://developer.apple.com/app-store/search/)

**Weight of name versus subtitle (practitioner evidence, not Apple)**

- AppTweak: title and subtitle are "the most heavily weighted text fields for keyword relevance on the App Store". No numbers. [page] [AppTweak ranking factors](https://www.apptweak.com/en/aso-blog/app-store-ranking-factors) (published July 2025)
- Appfigures: Apple "combines keywords from the name and subtitle together but gives more weight to ones in the name". Earlier words in the name count more. Too many keyword groups dilute all of them. [page] [Appfigures name optimisation guide](https://appfigures.com/resources/guides/app-name-optimization)
- Appfigures teardown: "Name first, subtitle second, and repetition between the name and the subtitle makes the algorithm ignore the name." Based on one keyword, reverse-engineered. [page] [Teardown 58](https://app.appfigures.com/resources/keyword-teardowns/58-learn-spanish) (May 2022)
- The author calls the algorithms "black boxes and completely undocumented". All weight claims are inference from observed rankings. [page] [Teardown 26](https://appfigures.com/resources/keyword-teardowns/26-guitar-tuner) (October 2021)
- Semrush study (top 10 apps for the top 100 keywords in six categories, February 2022): on the App Store "apps taking over the top position typically have a close match to the target keyword" in the title. Review count also tracks rank. No percentages in the text. [page] [Semrush study](https://www.semrush.com/blog/app-store-optimization-study/)

**The "Brand: keyword phrase" pattern**

- AppTweak: put the brand first, then use the remaining characters for relevant keywords. In the top 100 free apps per category across seven countries, 41% of App Store apps carry generic keywords beside the brand. "The more recognizable and standalone your brand name is, the less you might need generic keywords." [page] [AppTweak: keywords vs brand name](https://www.apptweak.com/en/aso-blog/optimizing-your-app-title-keywords-vs-brand-name) (2022, updated 2024)
- Appfigures: "more than half of the top apps in the US use name optimization", joined with a hyphen or colon. For an unknown brand it suggests testing keywords before the brand. [page] [Appfigures guide](https://appfigures.com/resources/guides/app-name-optimization)
- In this category: 39 of the 57 titles I collected (68%) use a brand plus separator plus keywords. Of the 11 apps with 2,000 or more US ratings, 8 have keywords in the title. See Part B.

**Descriptive name or invented brand for a new app with no audience?** Evidence is thin.

- I found no controlled test. The sources above agree only that an unknown app needs descriptive keywords somewhere in its 30 characters.
- The Semrush study found brand terms dominate the top search queries, which favours a name people can remember and type. [page] same Semrush link
- The two needs do not conflict: a short distinctive brand word plus a keyword tail does both. [my reading]
- The keyword tail is disposable. Search results still showed older titles for several apps whose live pages now differ: Skratch ("Skratch - Where I've been" then "Skratch: Travel Map & eSIM"), Stampie ("Travel Journal & Map" then "Travel Tracker & Map"), Mapsake ("Travel Tracker & Map" then "Photo Travel Map"), Journo. [snippet for the old titles, page for the current ones] The brand word is the permanent decision. [my reading]

### A3. Trademark basics

**The distinctiveness scale** [page] [USPTO: Strong trademarks](https://www.uspto.gov/trademarks/basics/strong-trademarks)

| Level | USPTO definition | USPTO example | Protection |
|---|---|---|---|
| Fanciful | "invented words" | Exxon, Pepsi | Strongest |
| Arbitrary | "actual words that have no association with the underlying goods or services" | Apple for computers | Strong |
| Suggestive | "suggest some quality of the goods or services" without stating it outright | Coppertone | Strong enough to register |
| Descriptive | "merely describe some aspect of your goods or services" | "Creamy" for yogurt | "only registrable in certain circumstances", such as distinctiveness gained "through extensive use in commerce over many years" |
| Generic | "the common, everyday name for your goods or services" | "Bicycle" for bicycles | "not federally registrable" |

"Weak trademarks can be difficult and costly for you to defend."

**Where the candidate names fall** [my reading, not legal advice; no trademark register was searched]

- "Travel" for a travel app: generic or close to it. Cannot be owned.
- "Passport" for an app whose main feature is a passport booklet: descriptive of the feature. Weak.
- "Travelbook": two descriptive words joined. Descriptive. Weak.
- "Beento": a small change to the phrase "been to". Slightly more distinctive as a spelling, but see below.
- A word like "Suitcase" or "Postmark" for a country tracker: suggestive (it hints, it does not describe). Stronger.

**Likelihood of confusion** [page] [USPTO: Likelihood of confusion](https://www.uspto.gov/trademarks/search/likelihood-confusion)

- Two things must both be true: the marks are similar, and the goods or services are related.
- Marks are similar if alike in "sound, appearance, or meaning", or if they "create a similar commercial impression". "Trademarks don't have to be identical to be confusingly similar." USPTO's example: "T. Markey" and "Tee Marquee".
- Related means "identical, similar or competitive", used by the same buyers, or advertised together. Identical names can coexist only when the goods are unrelated (Dove soap, Dove ice cream).

**"Beento" against "been"** [my reading, not legal advice]

- Same category, same buyers, same store shelf. The "related goods" half is fully met.
- "Beento" contains "been" whole, sounds like "been" plus one syllable, and means the same thing. The "similar marks" half is at least arguable.
- Against that: "been" is an ordinary word used descriptively in this category. 15 of my 57 sampled titles contain it. A crowded field usually means each user of the word has narrow rights.
- Apple's rule is separate from trademark law and stricter in wording: 4.1(c) bans another developer's "product name in your app's ... name, without approval". A reviewer or a complaint from the developer of "been" could invoke it.
- Whether "been" is a registered mark was not checked here.
- Independent of law, the name would be one more "been" app among at least 15. That is a distinctiveness problem either way.

### A4. What naming professionals say

**Alexandra Watkins (Eat My Words): the SMILE and SCRATCH test** [page] [Eat My Words](https://eatmywords.com/?p=802)

- Keep a name that is **S**imple ("easy to spell, say, and understand"), **M**eaningful ("your customers instantly 'get it'"), **I**magery ("creates a picture in your mind"), **L**egs ("carries brand, rich wordplay, brand-extensions"), **E**motional.
- Scratch a name that is **S**pelling-challenged ("not spelled the way it sounds"), **C**opycat ("similar to competitor's names"), **R**andom, **A**nnoying ("hidden meaning, forced"), **T**ame ("flat, uninspired"), **C**urse of knowledge ("only insiders get it"), **H**ard to pronounce.
- Notes on her book give the first S as "Suggestive" and R as "Restrictive (limits future growth)". The two versions differ; the list above is from her own site. The same notes report "Don't sacrifice spelling for a domain name". [page] [Book notes by Nat Eliason](https://nateliason.com/notes/hello-name-awesome)

**Igor (Igor Naming Guide)** [page] [Igor Naming Guide PDF](https://igorinternational.com/process/i/Igor%20Naming%20Guide%202022A.pdf), [Igor site](https://igorinternational.com/)

- Four name types: functional or descriptive, invented, experiential, evocative.
- Descriptive names "fade into the background, indistinguishable from the bulk of their competitors".
- Experiential names (a direct link to the experience) are easy to accept but "harder to trademark" and weaken through overuse. "been" and "Visited" are this type. [my reading]
- Evocative names are rare and differentiating, and hardest to get agreed.
- Evaluation criteria: appearance, distinctive, depth, energy, humanity, positioning, sound, and "33" (word-of-mouth pull).
- "A good name has layers of meaning and association, evokes emotion and is easy to pronounce."

**David Placek (Lexicon Branding)** [page, free part of the article only] [Lenny's Newsletter interview](https://www.lennysnewsletter.com/p/how-to-find-the-perfect-name)

- "Anyone can describe what a company does."
- "Names that are too descriptive and too comfortable won't generate the interest or memorability."
- The winning reaction is "They're not like the other guys."
- "Don't underestimate the power of sound."
- He warns against narrow rules such as "under seven letters": "Set high standards, not narrow objectives."

**A Hundred Monkeys** [page] [Naming at length](https://medium.com/field-notes-from-a-hundred-monkeys/naming-at-length-5b1ad9add42), [You're doing it wrong](https://medium.com/field-notes-from-a-hundred-monkeys/youre-doing-it-wrong-34c614861c5f)

- Length matters less than stickiness: "The name makes people smile. No one ever forgets it."
- "Internet crowdsourcing doesn't work for naming."
- These two posts say nothing on descriptive names or domains. I found no A Hundred Monkeys source for those points.

**Where the professionals agree** [my reading of the sources above]

- Easy to say and to spell after hearing it once.
- Different from the names around it in the category.
- Hints at the experience instead of describing the function.
- Carries a picture or a feeling.
- Does not box the product in.

**Where they disagree with the owner's instinct.** All four sources warn against purely descriptive names. "Travel" and "Passport" are exactly what they warn about. A plain real word that is not the category label (an object from the passport and luggage world) keeps the plain feel and passes their tests. [my reading]

### A5. Domains

- Apple requires a Support URL and a privacy policy URL. A Marketing URL is optional. Any web address satisfies these. Apple does not require a domain matching the app name. [page] [Platform version information](https://developer.apple.com/help/app-store-connect/reference/platform-version-information), [App information](https://developer.apple.com/help/app-store-connect/reference/app-information)
- The case for the exact .com: Paul Graham, 2015: "If you have a US startup called X and you don't have x.com, you should probably change your name", because it "signals weakness". This is about venture-backed startups, not a solo iOS app. [page] [paulgraham.com](https://paulgraham.com/name.html)
- What new products actually do: Y Combinator startups on .com fell from 95% (2013) to 49% (2022). Product Hunt top products on .com: 40% in 2022. Recent popular "Show HN" posts: 38% .com, 11% .app. The source is a domain registrar's blog, which has a stake. [page] [Namecheap](https://www.namecheap.com/blog/why-many-startups-dont-use-com-domains) (January 2023)
- Modifiers are an accepted route: Watkins advises not to look up domains early because they can be modified, with teslamotors and getdropbox as examples. [page] [Book notes](https://nateliason.com/notes/hello-name-awesome), same Namecheap link
- I found no data on whether the exact .com affects downloads of an iOS app. Since about 65% of downloads follow an App Store search (Apple's figure), the store name matters more than the web address. [my reading]
- Practical position for a solo iOS app: name.app, getname.com or nameapp.com is normal. Do not pick a worse name to get a .com. [my reading]

---

## Part B: how the category is named today

**How this table was built.** App Store search pages could not be loaded, so apps were found by web search and each listing page was read individually. This is a sample of 57, biased toward my search words. It is not a census. Ratings are as shown on each page (US storefront unless noted), mostly from stored copies dated October to December 2026. "None" means the page said there were not enough ratings to show.

Pattern key: **V** verb form (been, visited) · **D** plain descriptive words · **I** invented or respelled word · **C** compound of real words · **M** metaphor or object · **+K** brand followed by a keyword tail.

| # | Exact App Store title | Subtitle | Developer | Ratings | Pattern |
|---|---|---|---|---|---|
| 1 | [Wanderlog - Travel Planner](https://apps.apple.com/app/id1476732439) | Itinerary & Road Trip Guide | Vacation and Travel Planner App LLC | 37K | C +K |
| 2 | [Visited: Travel Tracker & Map](https://apps.apple.com/app/id846983349) | Places Been with Bucket List | Arriving In High Heels | 13K | V +K |
| 3 | [been](https://apps.apple.com/us/app/id680148327) | Keep track of your visits. | VINCI APPS | 11K | V, name only |
| 4 | [Polarsteps](https://apps.apple.com/us/app/polarsteps/id947925763) | Trip Planner & Tracker | Polarsteps B.V. | 10K | C, name only |
| 5 | [Atlas Obscura Travel Guide](https://apps.apple.com/app/id1563250221) | Discover hidden wonders | Atlas Obscura, Inc | 10K | M +K |
| 6 | [Pin Traveler: Track Travel Map](https://apps.apple.com/app/id1335839375) | Been Countries, Cities, States | Pin Traveler LLC | 8.9K | D +K |
| 7 | [Tripsy: Travel Planner](https://apps.apple.com/app/id1429967544) | Trip Plan Itinerary Organizer | Tripsy LLC | 5.8K | I +K |
| 8 | [Fog of World](https://apps.apple.com/app/id505367096) | Unlock the real world! | Ollix | 3.2K | M, name only |
| 9 | [Mark O'Travel: Where I've Been](https://apps.apple.com/app/id866778149) | Your Travel Map. States of USA | Sergei Shpygar | 2.3K | Pun +K |
| 10 | [Skratch: Travel Map & eSIM](https://apps.apple.com/app/skratch-where-ive-been/id1457438876) | Plan & Track Your Travel Life | Zero Dawn Ltd | 2.2K | I (respelled) +K |
| 11 | [FindPenguins: Travel Tracker](https://apps.apple.com/app/id721334305) | Track, Plan & Journal Trips | FindPenguins GmbH | 2.1K | C, arbitrary +K |
| 12 | [Places Been - Travel Tracker](https://apps.apple.com/app/apple-store/id1480355919) | Visited Countries & States Map | Andrik Rieskamp | 1.2K | V/D +K |
| 13 | [been: track visited countries](https://apps.apple.com/app/id1659477938) | Travel Tracker & Places Map | Prostachki Ltd | 772 | V +K |
| 14 | [Journo: Travel & Trip Tracker](https://apps.apple.com/us/app/id1113657204) | Journal, Log & Map Your Trips | Journo Inc. | 567 | I +K |
| 15 | [been: countries visited map](https://apps.apple.com/app/id6747878721) | Visited Travel Map Places | Pham Van Huy | 169 | V +K |
| 16 | [Been & Done Travel Journal Map](https://apps.apple.com/us/app/-/id6444615703) | Trip log country state counter | Weather Maps LLC | 126 | V + D |
| 17 | [MTP: Most Traveled People](https://apps.apple.com/app/id1463245184) | On the Road to Everywhere | Most Traveled People, Inc. | 49 | Initials + D |
| 18 | [ScratchWorld: Where I've been](https://apps.apple.com/us/app/id1475105921) | (none shown) | Willem de Beijer | 47 | C +K |
| 19 | [Stampie: Travel Tracker & Map](https://apps.apple.com/app/id6752670353) | Visited countries and stamps | Noe Crafts | 39 | I (diminutive) +K |
| 20 | [Countries Been: Travel Tracker](https://apps.apple.com/us/app/countries-been/id1165849344) | Visited Countries Map & Stamps | Daniel Knoblauch | 36 | V/D +K |
| 21 | [NomadMania](https://apps.apple.com/us/app/nomadmania/id6502843543) | Hub for Global Explorers | NomadMania | 34 | C, name only |
| 22 | [BeenEverywhere: Travel Map](https://apps.apple.com/app/id6749190331) | Visited Countries & Cities Log | Dmitry Malov | 22 | V compound +K |
| 23 | [Mapsake: Photo Travel Map](https://apps.apple.com/app/id6775122085) | Countries Visited & Travel Log | Cole Jelinek | 17 | I (blend) +K |
| 24 | [Passporter \| Plan and Travel](https://apps.apple.com/app/id1234282611) | Group Travel Planner | Passporter Technologies SL | 16 | I (passport + er) +K |
| 25 | [World Country Tracker Been-Map](https://apps.apple.com/us/app/-/id6747844065) | Track Visited Countries | Pibardos LLC | 13 | D keywords only |
| 26 | [PassportPal - Travel Tracker](https://apps.apple.com/app/id6739184183) | Visited Countries & Cities Map | Kamil Borowski | 13 | C +K |
| 27 | [Countries Visited Map: Been](https://apps.apple.com/us/app/-/id6761336283) | Travel Tracker App | Nils Steffmann | 10 | D keywords, then V |
| 28 | [Been and Lived Travel Tracker](https://apps.apple.com/us/app/id6670152300) | Track Trips, Visits, Countries | Hemant Bhonsle | 8 | V + D |
| 29 | [Stamps - Travel Tracker](https://apps.apple.com/us/app/id6749786209) | Places Been & Trip Journal | Tiaan Johan van der Riel | 7 | D object +K |
| 30 | [Atlas: Countries Visited Map](https://apps.apple.com/app/id6762048747) | Travel Tracker, Journal & Quiz | Taiwo Omisore | 6 | D object +K |
| 31 | [Globetrotter Travel Timeline](https://apps.apple.com/us/app/-/id6469319235) | Trip photo memories & flags | Pixelfolio Inc. | 6 | D + D |
| 32 | [Travori - Travel Map Tracker](https://apps.apple.com/app/id6757798314) | Trip journal: visited country | Rolly AI Pty Ltd | 5 | I +K |
| 33 | [Setent: Travel Tracker](https://apps.apple.com/app/id6747686464) | Visited Countries Map | Liam Baev | 3 | I +K |
| 34 | [GetMap: Travel Tracker & Map](https://apps.apple.com/us/app/been-map-tracker-by-getmap/id6469494800?uo=4) | AI Trip Planner & Audio Guide | AI Travel Planner | 2 | C +K |
| 35 | [Scratch My Map](https://apps.apple.com/app/id1390601751) | Create your own scratch map! | Igor Steblii | 2 | D phrase |
| 36 | [Polaroids: Travel Photo Map](https://apps.apple.com/us/app/polaroids-travel-photo-map/id6755295328) | Trip memories on a real globe | Rootspace | 1 | M (object; also a third-party brand word) +K |
| 37 | [been: My Countries Visited Map](https://apps.apple.com/app/id6758524065) | Travel Tracker & Bucket List | Bharath Kumar Varikoti | 1 | V +K |
| 38 | [ScratchyMapp: AI Trip Planner](https://apps.apple.com/us/app/scratchymapp/id1548981625) | AI itineraries & scratch map | Dario Bruzzese | 1 | I (respelled) +K |
| 39 | [TravelGram: Travel Tracker](https://apps.apple.com/app/id6747738537) | Travel Map, Journal & Stats | Manoj Ahirwar | 1 | C +K |
| 40 | [Two Passports - Travel Journal](https://apps.apple.com/app/id6763908128) | Couples Trip Planner & Tracker | Ryan Cavanagh | 1 | D object +K |
| 41 | [PassportLog: Travel Tracker](https://apps.apple.com/us/app/-/id6745810255) | Track countries you visited | Offseed LLC | 1 | C +K |
| 42 | [World Traveller: Travel Diary](https://apps.apple.com/app/id6745434631) | Visited countries & cities | Enol Simon Parada | 1 | D +K |
| 43 | [Countried](https://apps.apple.com/app/countried/id6771442140) | Track countries you've visited | SW TECH LLC | None | I (verb made from a noun), name only |
| 44 | [Passported: Travel Charms](https://apps.apple.com/us/app/passported/id6764579599) | City Walks & Travel Souvenirs | Billy Paul Mason | None | I (verb made from a noun) +K |
| 45 | [Passporty: Travel Map Tracker](https://apps.apple.com/app/id6745896838) | Mark the places you've been | Upsilon Software UG | None | I (diminutive) +K |
| 46 | [Visited Countries Map Tracker](https://apps.apple.com/us/app/-/id6755877726) | Been Places & Bucket List | Alexander Parnev | None | D keywords only |
| 47 | [Been Atlas - Travel Map](https://apps.apple.com/us/app/-/id6760140195) | Mark countries,states & cities | Digisense Apps Limited | None | V + object +K |
| 48 | [Globe - Map where you've been](https://apps.apple.com/tm/app/globe-map-where-youve-been/id6451071849) | Share your trips in a link | ChelleStudio LLC | None (non-US storefront page) | D object +K |
| 49 | [Scratch map travel guide](https://apps.apple.com/us/app/-/id6450149936) | Explore, Mark & Collect Places | Leonid Shulga | None | D keywords only |
| 50 | [StampMap](https://apps.apple.com/us/app/stampmap/id6747825653) | Travel. Track. Collect stamps. | Phuc Hong Do | None | C, name only |
| 51 | [Roamory: Countries Visited Map](https://apps.apple.com/app/id6761378436) | Travel tracker & bucket list | Numan Haktan Kartal | None | I (blend) +K |
| 52 | [CountryLogs](https://apps.apple.com/app/id6450256646) | Your Digital Travel Passport | Mikel Garcia | None | C, name only |
| 53 | [World Passport](https://apps.apple.com/app/6790302281) | 45-country stamp book | HUIDING (HONG KONG) TECHNOLOGY LIMITED | None | D, name only |
| 54 | [Stamp Hunt: Visited Countries](https://apps.apple.com/app/id6762052566) | Travel Map & Passport Stamps | Rafael Silva | None | D phrase +K |
| 55 | [Travel Maps & Stats](https://apps.apple.com/app/id6470504673) | Your Travel Insights | Gaston Sobrevilla | None | D keywords only |
| 56 | [Travel Journal & Map: TripNote](https://apps.apple.com/app/id6523413565) | Visited Countries Trip Tracker | Jassim Alawwad | Reset, not shown | D keywords, then C |
| 57 | [TravelMapped](https://apps.apple.com/mx/app/travelmapped/id6747167736) | (none shown) | AppConsult / Elst Consulting | None (Mexico storefront page) | C, name only |

Not in the table: "Globetrotter+" and "Travel Mapper" from the starting list were not found under those exact names. Rows 31 and 57 are the nearest matches and may be different apps.

### Which words are saturated

Counts are out of the 57 sampled apps. Matching is by word stem, so "map" also counts Mapsake and StampMap, and "log" counts Wanderlog.

| Word | In the title | In title or subtitle | Reading |
|---|---|---|---|
| Travel | 36 | 45 | Saturated. It is the category label. |
| Map | 27 | 36 | Saturated. |
| Tracker | 17 | 25 | Saturated. |
| Countr(y/ies) | 12 | 27 | Saturated as a keyword. |
| Been | 15 | 20 | Saturated. Includes the leader "been", three "been: ..." titles, and eleven other titles that use the word. |
| Visited | 9 | 22 | Saturated, mostly as a keyword. |
| Passport | 7 | 9 | Filling up. All seven are small (16 ratings or fewer): Passporter, PassportPal, PassportLog, Passported, Passporty, Two Passports, World Passport. |
| World | 5 | 5 | Common. |
| Stamp | 4 | 6 | Filling up: Stampie, Stamps, StampMap, Stamp Hunt. |
| Scratch | 4 | 4 | One small cluster plus Skratch. |
| Trip | 4 | 16 | Common as a keyword, less so as a name. |
| Atlas | 3 | 3 | Atlas Obscura (10K) owns the association. |
| Journal | 3 | 9 | Common keyword. |
| Globe | 2 | 3 | Lightly used. |
| Book | 0 | 1 | Not used as a name ("stamp book" in one subtitle). This sample did not search for "Travelbook" itself. |
| Sticker, Decal, Peel | 0 | 0 | Unused in this sample. |
| Suitcase, Luggage, Trunk, Souvenir, Postcard | 0 | 1 ("Souvenirs" in one subtitle) | Unused as names in this sample. |

### How the titles are built

- 39 of 57 (68%) are a brand word, then a colon, hyphen or bar, then keywords.
- 10 of 57 are a brand alone: been, Polarsteps, Fog of World, NomadMania, Countried, StampMap, CountryLogs, World Passport, TravelMapped, Scratch My Map.
- 4 of 57 are keywords with no brand at all (for example "Visited Countries Map Tracker"). The most rated of these has 13 ratings.
- The other 4 run a brand phrase straight into keywords with no separator (for example "Atlas Obscura Travel Guide").
- No title exceeds 30 characters. Many are exactly 28 to 30.

### The biggest apps and their names

The 11 apps with 2,000 or more ratings:

| App | Brand part | Letters | One word? | Type |
|---|---|---|---|---|
| Wanderlog | Wanderlog | 9 | Yes | Compound |
| Visited | Visited | 7 | Yes | Verb |
| been | been | 4 | Yes | Verb |
| Polarsteps | Polarsteps | 10 | Yes | Compound |
| Atlas Obscura | Atlas Obscura | 12 + space | No | Metaphor |
| Pin Traveler | Pin Traveler | 11 + space | No | Descriptive |
| Tripsy | Tripsy | 6 | Yes | Invented |
| Fog of World | Fog of World | 10 + spaces | No | Metaphor |
| Mark O'Travel | Mark O'Travel | 11 + punctuation | No | Pun |
| Skratch | Skratch | 7 | Yes | Respelled |
| FindPenguins | FindPenguins | 12 | Yes | Arbitrary compound |

- 7 of 11 have a single-word brand of 4 to 12 letters.
- Only 3 of 11 run the brand alone as the store title (been, Polarsteps, Fog of World). The rest add keywords.
- None of the 11 is a bare category word such as "Travel" or "Passport".
- The two pure verb names, been and Visited, are the oldest type here and the most imitated. Their imitators in this sample mostly have under 1,000 ratings.
- Correlation only. Age, features and marketing explain size far more than the name does.

### Open and closed territories [my reading of the table]

**Closed or crowded**

- Verb forms: been, visited, and made-up ones (Countried, Passported).
- "Travel/Trip + Map/Tracker/Log/Gram" compounds.
- "Passport + suffix" (-y, -er, -ed, Pal, Log).
- "Stamp + suffix".
- Scratch-map wordplay.
- Invented "-ory / -ori / -sy" blends (Roamory, Travori, Tripsy).

**Open**

- Travel objects: suitcase, trunk, luggage tag, carry-on, postcard, postmark, ticket stub.
- The sticker itself: sticker, decal, peel. No app in the sample names the mechanic this app is built on.
- Airport and border words: arrivals, departures, customs, layover.
- The traveller's state: abroad, overseas, worldly, landed.
- "Book" as a container: only one subtitle uses it.

---

## Part C: a scoring sheet

Score each criterion 1 (poor) to 5 (excellent). Multiply by the weight, add up, divide by 5 for a mark out of 100. Weights are my judgement for this app.

| # | Criterion | Weight | What a 5 looks like | Basis |
|---|---|---|---|---|
| 1 | Distinct in the category | 20 | Shares no root with the top apps. Nobody could take it for a version of another app. | Apple product page advice; Guidelines 2.3.7, 4.1, 5.2.1; USPTO confusion test; Watkins "Copycat"; Igor "Distinctive" |
| 2 | Say it and spell it | 15 | A friend hears it once and types it correctly. | Apple "easy to spell"; Watkins "Simple"; Igor "Sound" |
| 3 | Suggests the experience | 15 | Brings to mind passports, stickers, collecting, or the pleasure of having been somewhere. | Apple "hints at what your app does"; Watkins "Meaningful", "Imagery"; Placek |
| 4 | Ownable | 15 | Suggestive or stronger on the USPTO scale, so the exact store name and a trademark are realistic. | USPTO strong trademarks; one name per localization |
| 5 | Home Screen label | 10 | One word, 11 characters or fewer, reads well under an icon. | Developer reports on truncation |
| 6 | Search fit | 10 | Leaves 15 or more characters for a keyword tail and is not a query that means something else. | Apple search page; AppTweak; Appfigures |
| 7 | Plain "Passport / Travel" feel | 10 | A real, everyday word. Nothing invented or respelled. | The owner's stated preference |
| 8 | Room to grow | 5 | Still fits if the app adds states, cities, parks or trips. | Watkins "Legs" |

### Worked examples

Scores are my judgement. Criterion 1 is scored against the 57-app sample only. No store, domain or trademark availability was checked, so these marks can only fall after those checks.

| Criterion (weight) | Travelbook | Beento | Passport |
|---|---|---|---|
| 1 Distinct (20) | 3 | 1 | 2 |
| 2 Say and spell (15) | 5 | 3 | 5 |
| 3 Suggests (15) | 3 | 3 | 5 |
| 4 Ownable (15) | 2 | 1 | 1 |
| 5 Home Screen (10) | 5 | 5 | 5 |
| 6 Search fit (10) | 4 | 4 | 3 |
| 7 Plain feel (10) | 5 | 3 | 5 |
| 8 Room to grow (5) | 5 | 4 | 4 |
| **Total out of 100** | **75** | **53** | **71** |

**Travelbook (75)**

- Easy to say and spell. 10 letters, so it should fit under the icon. No "book" names in the sample.
- Weak points: two descriptive words, so little to own. "Book" hints at the booklet but not at stickers.
- It is so plain that a prior user somewhere in travel is likely. That needs the availability check.

**Beento (53)**

- Short, friendly, and carries the search word "been".
- Fails on distinctiveness: the category leader is "been", and 15 of 57 sampled titles already use the word.
- Heard aloud it is "been to", two ordinary words, or misheard as "bento". A listener cannot tell how to type it.
- Exposed to Guideline 4.1(c) and a likelihood-of-confusion argument. Lowest ownability of the three.

**Passport (71)**

- The best fit to the product. Everyone can say and spell it. 8 letters.
- Weak points: descriptive, so nearly impossible to own. As a single dictionary word the exact store name is very likely held (not checked). Seven sampled apps already build on it.
- A search for "passport" may be someone looking for passport photos or official services. That is my assumption, not tested.
- Works better as the keyword tail than as the brand: "Something: Sticker Passport".

### 15 fresh ideas in the plain "Passport / Travel" spirit

Ideas only. No availability was checked for any of them. Each is a real word of 11 characters or fewer, from the open territories above. Treat each as the brand word in a title such as "Suitcase: Sticker Passport", since a bare dictionary word may be held as an exact store name.

1. **Suitcase** : old suitcases covered in travel stickers are the app's exact picture.
2. **Carry-On** : plain, friendly, and a pun on keeping going.
3. **Postmark** : a stamp that proves where something has been.
4. **Stickerbook** : names the mechanic no competitor names. 11 letters, so test the label.
5. **Arrivals** : the airport board word. Every country added is an arrival.
6. **Customs** : the passport desk in one word, with a second meaning (local customs).
7. **Abroad** : six letters, the plainest word for the subject.
8. **Landed** : a verb form like "been" that shares nothing with it.
9. **Stowaway** : playful and easy to picture.
10. **Worldly** : "Well Travelled" in one word.
11. **Roundtrip** : plain and complete-sounding.
12. **Layover** : a traveller's word, light in tone.
13. **Overseas** : plain and broad, though it fits US states less well.
14. **Jetset** : short and upbeat. Slightly glamorous for a simple app.
15. **Keepsake** : what the sticker booklet is. Note "Mapsake" exists in the category (17 ratings).

Two I considered and dropped: "Passbook" (Apple's former name for Wallet, so it risks Guideline 5.2.5 and Apple's trademark rules) and "Visa" (a famous third-party mark).

---

## Could not check

- **App Store search results and the iTunes search API.** Both refuse the fetch tool. So the saturation counts come from a 57-app sample found by web search, not from store-wide counts. Real numbers of apps using "Travel", "Map" or "Been" are certainly higher.
- **Globetrotter+ and Travel Mapper.** Not found under those exact names. One other listing (a "VisitAI" visited-countries app) failed to load.
- **Ratings counts.** Taken from the listing copies I was served, some weeks old. Two rows came from non-US storefront pages. Treat as rough.
- **Home Screen truncation.** No Apple-published character limit for the display name was found. The 11 to 13 figure is from developer reports.
- **Trademark registers.** No USPTO search was run for "been", "Visited", "Travelbook" or any other name. The trademark sections are general principles plus my reading.
- **Availability.** No App Store name, domain or social handle was checked for any candidate or any of the 15 ideas.
- **Descriptive versus invented names for a new app.** No controlled data found. Only practitioner guidance and correlations.
- **Search weights.** Apple publishes none. All weight claims are from ASO vendors (AppTweak, Appfigures, Semrush), who sell ASO tools.
- **Lexicon Branding.** Read only through the free part of one interview. The rest is paywalled. Lexicon's own site was not read.
- **A Hundred Monkeys.** Two posts read. Neither covers descriptive names or domains.
- **Watkins' book.** Not read directly. Her own site and one reader's notes were used, and they differ on two letters of the test.
- **Domains and downloads.** No data found linking an exact .com to iOS app installs.
- **The 65% search figure.** From Apple's advertising site, worldwide, 2022.
- **Fetched text.** Quotes came through a fetch tool that summarises pages. Wording should be re-checked on the live page before anyone relies on an exact quote.
