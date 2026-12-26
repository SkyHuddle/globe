# 08. The path from "no developer account" to "live on the App Store"

Researched 25 December 2026. Planning input only, not legal, tax or accounting advice.

**How to read this**
- **[R]** = I opened that page with the page-reading tool. The tool returns passages extracted by a small model, often from a stored copy hours to weeks old. Re-check exact wording on the live page before relying on it.
- **[S]** = seen only as a search-result title. **[E]** = taken from an earlier file in this folder, not rechecked. **[I]** = my inference. **[M]** = from memory, not checked today.
- [1], [2] and so on point to the Sources table.
- "This app" means version 1 as designed now: no account, no server, no social features, no photo scan, no ads, no location tracking.

---

## Short answer

1. **Cost to get in: $99 a year.** Nothing else is compulsory. A trademark filing ($350 per class) and a company are optional.
2. **Start enrolment first.** Apple expects to confirm membership within 24 hours of purchase, but developers on Apple's own forum report waits of one to nine weeks during 2026. It is the least predictable step and it does not depend on any code.
3. **Enrolling as an individual is enough for this app.** The owner's **personal legal name** is then shown as the seller. A company name needs a legal entity, a D-U-N-S number, a website and a matching work email.
4. **April 2027 changes the technical rules.** Uploads must then use the iOS 27 SDK and target iOS 15 or later, and apps built with the iOS 27.1 SDK or later must supply iPhone Duo screenshots. Build with Xcode 27 from the start.
5. **"Data Not Collected" is not a safe label while Mapbox is in the app.** Mapbox keeps IP addresses for 30 days and sends usage data. Its *location* telemetry runs only if the person has granted location permission, which this app never asks for.
6. **Age laws reach simple apps too.** Texas is in force. California starts **1 January 2027**. A small on-device age check is the cautious answer even for a 4+ travel log.
7. **Likeliest review problems:** an incomplete or buggy build (2.1), looking like the many existing trackers (4.3(b)), sticker artwork rights (5.2.1), a privacy label that does not match Mapbox, and undisclosed hidden features (2.5.19).
8. **Awards: no application form was found.** Featuring does have a form in App Store Connect, open to small and new apps. Nominate at least three weeks ahead, ideally up to three months.
9. **Borders need a written rule.** Mainland China and India have specific map rules. The simplest first step is to leave those two out at launch and treat Western Sahara as its own entry.

---

## Findings

### 1. Apple Developer Program

| Point | Individual | Organisation | Source |
|---|---|---|---|
| Price | $99 a year, renews automatically | Same | [1] R |
| Seller name on the App Store | Personal legal name. No alias or company name | Legal entity name | [1] R |
| Legal entity | Not needed. A sole proprietor or single-person business enrols as an individual | Required. Trade names and DBAs are not accepted | [1] R |
| D-U-N-S number | Not needed | Required, free. Up to 5 business days to issue, then up to 2 more for Apple to receive it | [1] [2] R |
| Website and email | Not needed to enrol | Working public website on the organisation's own domain, and a work email on that domain | [1] R |
| Identity check | Legal name, phone, street address (no P.O. box). Apple may ask for photo ID | D-U-N-S check plus proof of authority to sign. Business documents may be requested | [3] R |
| Apple Account | Two-factor sign-in on, legal age of majority | Same | [1] R |

- **Enrolling in the Apple Developer app:** needs an iPhone, iPad or recent Mac with a passcode or Touch/Face ID. The person photographs a driving licence or passport. The same device must be used throughout. Fees for the current year are not refundable [4] R.
- **How long it takes.** Apple says to contact it if no confirmation arrives "within 24 hours of your purchase" [1] R. It gives no time for identity or company checks. A forum thread on stuck enrolments has reports from about a week to nine weeks, one of "over 3 months", with no official staff answer [5] R. Search shows many similar threads, including an individual waiting 38 days [6] S. These are complaints, so they do not show the typical wait [I]. Plan for 1 to 3 days, allow 6 weeks [I].
- **Avoid delays [I]:** type the legal name exactly as on the ID, use the owner's own payment card, use one device, and do not start twice.
- **Agreements, all the owner's to accept:** the Apple Developer Agreement if prompted, the Apple Developer Program License Agreement [4] R, and, only if money is charged, the Paid Apps Agreement, which only the Account Holder can sign [7] R.
- **Switching later** from individual to organisation is possible by contacting Apple [1] R.

**Before paying.** A free Apple Account can install the app on your own iPhone through Xcode [8] R:
- up to 3 devices, 3 apps per device and 10 app IDs,
- everything expires after **7 days**, then the app has to be built and installed again,
- App Store Connect (and so beta testing and release) is described as part of membership.
- Whether iCloud sync can be tested on the free tier is **unconfirmed**. The table's tick marks did not load [9] R. [M] iCloud and in-app purchase need the paid membership.

**A Mac is needed** to run Xcode and install builds, or a rented cloud Mac [M]. The project notes I read do not say whether the owner has one. A coding agent on Linux cannot build or sign an iPhone app by itself [M].

### 2. What a first submission needs today

**Build rules**

| Rule | Now | Next change |
|---|---|---|
| SDK | Xcode 26 or later with the iOS 26 SDK, since 28 April 2026 [10] R | **April 2027:** iOS 27 SDK or later [11] R |
| Oldest iPhone system an app may target | iOS 13, since 9 September 2026 [10] R | **April 2027:** iOS 15 [11] R |
| iPhone Duo screenshots | Optional. They add a badge to the product page [12] R | **April 2027:** required for any app using the iOS 27.1 SDK or later [12] R |

Apple gives "April 2027", not a day. Apple's page of upcoming requirements does not list it yet; the submissions page does.

- **Bundle ID and signing [M]:** a bundle ID is a permanent reverse-domain name such as com.example.appname. It is registered in the owner's account. Xcode can manage signing automatically.
- **Mapbox fits:** SDK 11 needs at least Xcode 16, recommends Xcode 26.4, and supports iOS 14 and up [13] R.

**Store listing**

| Item | Rule | Source |
|---|---|---|
| Name | 2 to 30 characters, unique. No prices, other apps' names or trademarked terms | [14] [15] R |
| Subtitle | Up to 30 characters. No claims that cannot be checked | [14] [15] R |
| Description | Up to 4,000 characters, plain text | [16] R |
| Keywords | Up to 100 bytes. Do not repeat the app name. No other app or company names | [16] R |
| Promotional text | Up to 170 characters, editable without a new version | [16] R |
| Support address | **Required.** The page must show real contact details | [16] R |
| Privacy policy address | **Required, even if nothing is collected.** A link must also be easy to find inside the app. It must say what data, "if any", is collected | [14] [15] R |
| Copyright line, review contact, notes for review | Required or strongly needed. Notes up to 4,000 bytes | [16] R |
| Screenshots | 1 to 10 per size, JPEG or PNG, no transparency. Must show the app in use, not only title art | [12] [15] R |
| Preview video | Screen capture of the app only | [15] R |

**Which screenshot size.** One large set is enough: 1320 x 2868, 1290 x 2796 or 1260 x 2736 pixels (large Dynamic Island iPhones). Only if that is missing is the older large size (1284 x 2778 or 1242 x 2688) required. Smaller sizes are scaled down. If the app also runs natively on iPad, a 13-inch iPad set (2064 x 2752) is required too [12] R. **Ship as iPhone only** to avoid that work [I]. iPhone Duo sizes are 1398 x 2034 (outer) and 2007 x 2853 (inner) [12] R.

**Icon.** Apple's current tool, Icon Composer, makes one layered file for all appearances (default, dark, clear, tinted) from SVG or PNG layers on a 1024 x 1024 canvas, in at most four groups. Leave out the rounded corners, shadows and blurs, because the system adds them [17] R. The design rules page itself did not load.

**App Privacy details ("nutrition label")**

Apple's test: data is "collected" if it leaves the device in a way that lets you *or a partner whose code is in your app* keep it longer than needed to answer the request [18] R.

| Data | What happens in this app | Label [I] |
|---|---|---|
| Cities, dates, stickers | Stay on the phone | Not collected |
| The same, synced through the person's private iCloud | The developer cannot read a private CloudKit database [E, file 04]. Apple says you need not disclose data Apple itself collects [18] R | Not collected |
| IP address | Mapbox keeps it for 30 days in its logs [19] R | **Declare.** Apple says to choose types by use, such as diagnostics or device ID [18] R |
| Billing ID, session ID, device model, OS, timestamps, map requests | Sent to Mapbox. IDs are random and rotated [19] R | **Declare** as identifiers and usage or diagnostic data, not linked to the person |
| Device location | Mapbox says it is collected "only when an app using the mobile SDKs has the user's authorization for device location" [19] R | Not collected **if the app never asks for location** |
| Tracking | No ad SDKs. Mapbox says it does not record advertising identifiers [20] R | No tracking |

- Mapbox's guide says less precisely that the SDK sends "de-identified location and usage data" by default [13] R. **Settle the final answer from the privacy file inside the exact Mapbox version shipped,** using Xcode's privacy report. Mapbox links an "App disclosure FAQ" PDF, which I did not find or read.
- The opt-out must be reachable. The built-in Mapbox info button provides it. If the button is hidden, the app must offer another switch [13] [21] R. Put a plain "Share map usage with Mapbox" switch in Settings as well [I].
- Apple's own map engine would allow a clean "Data Not Collected" label [I], but file 02 found it cannot give the wanted look. This is a real trade-off to put to the owner.
- For comparison, the rival "been" declares usage data **used to track** people, plus linked user and device IDs [22] R. An honest short label is still a selling point.

**Privacy manifest.** The app needs a privacy file listing collected data and approved reasons for certain system calls. App Store Connect has refused uploads without those reasons since 1 May 2024 [10] R. Mapbox is **not** on Apple's list of SDKs that must supply their own manifest and signature, but the developer stays responsible for its behaviour [23] R. Mapbox does ship one: an older version was rejected as invalid and fixed in 10.17.0 [24] R. [I] Do a test upload early to catch this.

**Age rating.** The questionnaire covers in-app controls, capabilities (web access, user content, social media, messaging, shared location, advertising), mature themes, medical, sexual content, violence and chance-based items [25] R. The current version has been required since 31 January 2026 [10] R. Two questions were added on 16 November 2026, Shared Location and Dating, and all apps must have answered them by **12 January 2027** [26] R.
- **Likely result: 4+** [I], with every answer "No" or "None". been and Visited are both 4+ [22] [27] R.
- **Shared Location** means sharing a real-world location "with another person or group", including approximate location [25] R. A finished poster the person sends through the share sheet is a picture of past trips, so "No" looks right [I]. If unsure, ask App Review. A "Yes" still gives 4+ generally but A16 in Brazil [26] R.

**Export compliance.** No documents are needed if the app uses only encryption built into iOS. If it includes standard encryption *not* provided by iOS, a French declaration is needed for sale in France [28] R. [I] This app itself adds none, but check whether the Mapbox library bundles its own encryption before answering. The page did not mention HTTPS directly.

**Content rights.** You declare whether the app contains or uses third-party content and that you have the rights in every country where it is sold [14] R. Answer yes: Mapbox maps, Natural Earth, GeoNames [I].

**EU trader status**
- Everyone must declare a status, even if not selling in the EU [29] R. Apps without it are removed from EU stores [10] R.
- Factors pointing to "trader": revenue from the app, promotion, tax registration, a business connection. Apple says a hobbyist with no intention to commercialise may not be a trader. It will not decide for you [29] R.
- **A trader's address or P.O. box, phone and email are shown publicly** on the EU product page after document checks [29] R. For an individual that could mean a home address [I].
- [I] Free with no purchases points to "not a trader". Charging points to "trader". This belongs in the pricing decision.

**Countries.** Availability is chosen country by country. See part 6 for mainland China and India.

### 3. Age-assurance laws

| Place | Status on 25 December 2026 | Who enforces | Source |
|---|---|---|---|
| **Texas** (SB 2420) | **In force.** Apple has applied it to new accounts since 4 June 2026. An appeal is pending with no decision seen as of 30 November | State attorney general. A policy group's chart says private lawsuits are also possible | [30] [31] [32] [33] R |
| **California** (AB 1043, amended by AB 1856, signed 10 Sept 2026) | **Starts 1 January 2027.** Existing installs must be handled by 1 July 2027 (secondary) | Attorney general, up to $2,500 per affected child if negligent and $7,500 if intentional | [30] [33] [34] [35] R |
| **Alabama** (HB 161) | Law starts 1 January 2027. **Apple has paused its rollout** while rules are pending. A trade group has sued | Rules pending | [30] [33] R |
| **Utah** | Store and developer duties start **6 May 2027** | **Private lawsuits only:** actual damages or $1,000 per violation, whichever is more | [31] [32] R |
| **Louisiana** | Delayed to **1 July 2027** (HB 977) | Attorney general, 45 days to fix a problem first | [31] [32] R |
| **Outside the US** | Brazil live. Apple also lists Australia, Singapore, South Korea and the UK, with Indonesia and the UAE coming | Varies | [30] [36] R |

**Does a 4+ app with no accounts have to do anything?** No page exempts such an app.
- Texas, Utah and Louisiana cover apps made available through an app store. The listed exceptions are narrow (emergency services, some test-prep apps) [32] R.
- California's law is described as requiring the developer to request an age signal when the app is downloaded and launched, with no exemption mentioned [33] [34] R.
- Apple says to check age "in regions where legally required", that developers are "solely responsible" for compliance, and to consult a lawyer [30] [37] R. It does not discuss apps without accounts.
- Developers on Apple's forum read it as applying to every app sold in the US, without staff confirmation [38] R.

**Cautious approach for version 1 [I]**
1. On launch, ask the system whether the person is in a regulated region. Apple supplies this check, so the app needs no list of states [37] R.
2. If yes, request the age range. Everything in the app suits all ages, so nothing changes on screen.
3. Do not store, log or send the answer. Mention it in the privacy policy.
4. Declare the Declared Age Range capability in Xcode [37] R and test with Apple's sandbox ages.
5. Include Apple's "significant change" consent flow before any later update that needs it.

**A planning trap.** In Utah, adding in-app purchases or ads counts as a significant change that needs fresh parental consent [31] R. In Texas a changed age rating does [39] R. Deciding on money **before** launch avoids that [I]. Consent withdrawal needs no server for basic compliance on the phone, because Apple stops the app from opening [30] R; Apple's server notification has nowhere to go in an app without a server, so ask a lawyer whether that matters.

### 4. TestFlight

| | Internal testers | External testers |
|---|---|---|
| Limit | 100 | 10,000 |
| Who | People given access in the owner's App Store Connect account | Anyone, by email or public link |
| Review | None mentioned | First build in a group goes to App Review. Later builds may not need a full review |
| Build life | 90 days | 90 days |

Source: [40] R. It needs the paid membership [I from 8].

**Plan for one person [I]**
1. **Week 1:** owner only, as an internal tester, on their own phone.
2. **Weeks 2 to 3:** 10 to 20 friends through one external group. Include one small iPhone, one large, someone with 50 or more countries, someone with only two, someone using VoiceOver or very large text, and someone outside the US.
3. **Week 4:** a release candidate with no new features. Test with no signal, in Dark Mode, on a fresh install, on an upgrade from the previous build, and with iCloud off.
4. The first external review doubles as an early warning about guideline problems.

### 5. App Review

**Times.** Apple now says it reviews "at least 50% of submissions in less than 24 hours and 90% in less than 48 hours" [41] R. An older statement of 90% within 24 hours (December 2023) is out of date; that notice also warned of slower reviews from 22 to 27 December [42] R. Guidelines were last updated 16 October 2026 [15] R.

**Most likely to bite**

| Guideline | Risk here | Prevention [I] |
|---|---|---|
| **2.1 Completeness** | Over 40% of unresolved issues, says Apple [41] R. Crashes, placeholder content, dead links | Every country and state has a finished sticker or a deliberate general one. Privacy and support pages live before submitting |
| **4.3(b) Spam** | Apps "indistinguishable from what's already widely available" are refused [15] R. File 05 lists dozens of trackers | Lead the screenshots and review notes with what is different: peel-and-stick passport, year wheel, no account |
| **5.2.1 Intellectual property** | No protected third-party material without permission [15] R | Original artwork only. See part 9 on landmarks, logos and sports marks |
| **5.1.1 and 2.3 Privacy accuracy** | Label must match Mapbox's behaviour | Never write "collects nothing" unless true. "Your travels stay on your phone" is accurate |
| **2.5.19 Hidden features** | New in October 2026. No hidden or undocumented features [15] R | List any surprise sticker or easter egg in the review notes |
| **2.3 Metadata** | Screenshots must match the app. Extras that cost money must be labelled | Real captures, invented travel data |
| **4.1 Copycats** | No other developer's name, brand or icon [15] R | Name search first |
| **4.2 Minimum functionality** | Low risk. The app is interactive and works alone | None needed |
| **5.2.5** | Must not look confusingly like an Apple product, and Apple emoji may not be used in sticker packs [15] R | Draw flags and icons yourself instead of using emoji flags as sticker art |

I found **no guideline that names flags, national symbols or borders** in the text I read. The governing rule is that apps must follow the law wherever they are sold [15] R.

**If rejected.** Read the cited guideline, reply in App Store Connect with a specific answer or a screen recording, fix and resubmit. If Apple misunderstood, appeal once per rejection to the App Review Board with specific reasons [41] R. Allow one rejection round in the plan [I].

**Expedited review** exists for critical bugs or a release tied to an event you are directly associated with [41] R. A missed launch date alone does not fit [I].

**Free help.** Apple offers 30-minute video appointments with App Review [41] R. [I] Worth booking once, to ask about the similar-apps rule, borders and the Shared Location answer.

### 6. Maps and borders

**What Apple requires.** Only that local law is followed. No map-specific field appeared in App Store Connect's compliance page [14] R.

| Place | What is known | Suggested position [I] |
|---|---|---|
| **Mainland China** | A Chinese law firm says every map must pass government review and carry an approval number, only qualified Chinese publishers can apply, and online map services need licences that are hard for foreigners to get [43] R. Some apps also need an ICP filing number [14] R | **Do not offer there at launch** |
| **India** | Official guidelines make Survey of India maps the standard for political maps [44] R. In December 2024 the Survey of India complained to Google about MAPS.ME's borders for Jammu, Kashmir and Ladakh. Google removed the app, and Apple's store removed it too [45] R, one press source | **Leave out at launch,** or ship an India-specific border set after legal advice |
| **Morocco** | Google says people using Maps in Morocco do not see Western Sahara, while people elsewhere see a dotted line [46] R. I found no case of an app removed over this, but did not check Moroccan law | Needs the owner's decision, below |
| **Others** | Mapbox offers separate border views for Argentina, Chile, China, India, Japan, Morocco, Russia, Serbia, Turkey, Vietnam and the US [47] R. That list is a fair guide to where borders are sensitive | Check before heavy promotion there |

**What apps commonly do.** Change disputed lines by the viewer's region, as Google describes, or choose one view and label disputed areas.

**A technical problem to fix.** The app would have **two border sources**:
- Natural Earth draws borders by who actually controls the ground. It also publishes ready-made versions for about 30 national views, including Morocco, India, China and the US [48] R.
- Mapbox draws its own lines, with "US" listed as the default view, and it can be set in code [47] R.

If the coloured shapes come from one and the lines from another, they can disagree on screen. Choose matching views, or hide Mapbox's border layer and draw only our own [I].

**Morocco and Western Sahara.** Project notes say the current outline takes Morocco down to about 21.4 degrees north, which includes part of Western Sahara, and also holds a separate Western Sahara shape. The options:

| Option | For | Against |
|---|---|---|
| **A. Separate entry, dashed edge, never coloured by a visit to Morocco** | Matches the display Google describes outside Morocco. Accurate for travellers who went there | Likely to offend some users in Morocco |
| B. Part of Morocco everywhere | Simple. Matches Morocco's own view | Takes one side. Offends others |
| C. Change by App Store country | What large map companies do | More work and testing. The two versions can still be compared in screenshots |

[I] **Suggest A at launch,** with one written rule used on the globe, the Places shapes, the passport and the poster: "We show borders as they are in practice, mark disputed ones with a dashed line, and let you name the place you visited." Apply it equally to Kosovo, Taiwan, Palestine, Northern Cyprus, Crimea and Kashmir. Avoid printing a total "countries in the world" without saying which list is used.

### 7. Money

**Commission.** The Small Business Program charges **15%** on paid apps and in-app purchases for new developers and those with up to $1 million a year in proceeds. Above that, the standard rate applies [49] R ([M] 30%). It is **not automatic**: the Account Holder signs the Paid Apps Agreement, then enrols. The lower rate starts 15 days after the end of the Apple fiscal month of approval [49] R. So enrol at least two months before the first sale [I].

**To get paid (owner only):**
- Paid Apps Agreement, bank details, and for a US person a **W-9** with a Social Security number or other tax number [7] [50] R.
- Payment comes within 45 days of the end of the fiscal month of the sale, once a minimum is passed [51] R.
- The owner types bank and tax numbers directly into Apple's site. They should never be given to an agent [I].
- A free app needs none of this [7] R.

**Ways to charge**

| Model | Fit [I] |
|---|---|
| **Free, no purchases** | Fastest route. No bank or tax forms, and a better case for "not a trader". No income |
| **Free with one permanent unlock** | Best fit if charging. The app has little running cost. A free trial is allowed as a zero-price item named like "7-day Trial" [52] R |
| Paid up front | Simple and honest, but hurts downloads and word of mouth |
| Subscription | Must give "ongoing value" [52] R. Hard to justify for a personal log with no server |

**StoreKit basics.** Digital features must be sold through in-app purchase, with a way to restore them [52] R. Test in Apple's sandbox first. Purchases must be complete and visible to the reviewer [15] R. Do not sell iCloud sync itself (4.10) [E, file 04].

**Linking out to pay (US).** US-store apps may include external purchase links without special permission [52] R. A court order currently stops Apple charging commission on them, but the Supreme Court agreed in June 2026 to hear Apple's appeal, in the term that began in October, and a lower court is working out a possible fee [53] R. Not worth using here: it adds a website, payment processing and tax work [I].

**Rival prices**

| App | Price | Checked |
|---|---|---|
| been | Free. $19.99 a year, $4.99 a week, $2.29 "Premium Features" | [22] R, copy of 30 Nov 2026 |
| Visited | Free. $3.99 a month, $34.99 a year, $59.99 Pro, plus separate unlocks from $3.99 | [27] R, undated copy |
| Skratch | $9.99 once | [E, file 05] |
| Pin Traveler | $24.99 to $34.99 a year, $39.99 to $44.99 lifetime | [E, file 05] |

[I] If charging, a single $4.99 to $9.99 unlock would stand out against $20 to $35 a year. Do not cap the number of places in the free version, which file 05 found to be a common complaint.

### 8. Winning an Apple award

**Apple Design Awards**
- Six categories: Delight and Fun, Inclusivity, Innovation, Interaction, Social Impact, Visuals and Graphics. One app and one game win in each, from 36 finalists in 2026 [54] [55] R.
- 2026 winners were announced on **2 June 2026** [56] R.
- **How apps are chosen:** none of the Apple pages I read explains it, and I found no application form or entry rules. Treat it as Apple's own choice [I].
- **Small teams do win:** 2026 winners include Moonlitt, a moon phase tracker (Interaction), and grug, a tiny daily-wisdom app (Delight and Fun). Tide Guide won Visuals and Graphics. Apple praised Moonlitt's "best-in-class Liquid Glass integration" and Tide Guide's custom animations and sky-matching palette [55] R.
- [I] The pattern is one ordinary subject done with great care. The closest targets here are **Delight and Fun** (peeling and sticking) and **Visuals and Graphics** (globe and stickers).

**App Store Awards.** Chosen by App Store editors. 45 finalists were named on 18 November 2026 and winners in December. Apple cites "exceptional user experience, design, innovation, and cultural impact" [57] R.

**Featuring (the realistic first goal).** Apple's editors list user experience, UI design, innovation, uniqueness, accessibility, localisation and the product page. New and old apps are eligible [58] R.
- The form is in App Store Connect under Featuring > Nominations. The Account Holder can submit it. It has an "App Launch" type and takes up to five links, including a TestFlight link [59] R.
- **Lead time differs between Apple's pages:** at least two weeks [58] R, or at least three [59] R. Up to three months is recommended for wider consideration [58] R. Use **three weeks minimum, eight to twelve weeks as the target** [I].

**What a small new app can do [I]**
1. Finish one signature moment to an exceptional standard: the sticker peel, with sound, touch feedback and a still alternative for Reduce Motion.
2. Treat accessibility as a feature: VoiceOver reading the passport, large text, no meaning by colour alone.
3. Use current Apple features well: Liquid Glass, widgets, iPhone Duo layouts.
4. Translate the store page and app into a few languages, checked by a person.
5. Nominate at launch and again for each real update.
6. **Set expectations.** June 2027 is a long shot for an app not yet built. June 2028 and the late-2027 App Store Awards are more sensible targets. No one can promise either.

### 9. Legal odds and ends

- **Name.** Search the App Store, the web and the US trademark database before settling. Filing is **$350 per class**, with surcharges of $100 to $200 for incomplete or free-form entries [60] R. Filing is optional; searching is not [I]. File 05 found "Globe" already used by a direct rival, so keep it as a project name only. Reserve the name in App Store Connect as soon as membership is active [I].
- **Credits that must appear**

| Source | Requirement |
|---|---|
| **Mapbox** | Wordmark and attribution visible on every Mapbox map, plus a telemetry opt-out [13] [21] R |
| **OpenStreetMap** | Text credit with links if not using Mapbox's built-in button [21] R |
| **GeoNames** | Creative Commons Attribution. Credit with a link or other reference [61] R |
| **Natural Earth** | Public domain, no credit required [E, file 02]. A thank-you line is polite |
| **Open-source code** | Include each licence text on an Acknowledgements screen [M] |

- **The poster.** An image containing Mapbox map content needs a Mapbox and OpenStreetMap credit, and printing Mapbox Studio exports needs Mapbox's agreement [21] [62] R. **Draw the poster from our own Natural Earth shapes, with no Mapbox imagery** [I]. That avoids the question and allows printing later.
- **Sticker artwork [I, needs a lawyer's view].** Safe: original drawings of food, animals, landscapes, old landmarks. Risky: modern buildings and sculptures, artworks, sports teams, airline or brand logos, the Olympic rings, the Red Cross, official seals and coats of arms. The passport must not copy a real passport's cover or national emblem. Keep a record of who or what made each sticker and under which terms, including AI tools.
- **Privacy policy.** Required. It should cover on-device storage, optional iCloud, Mapbox's processing and opt-out, the age check, how to delete everything, and a contact address.
- **Terms of use.** Apple's standard licence agreement applies in all regions unless you supply your own [14] R. Enough for version 1 [I].
- **A company: advisable, not required.** The US Small Business Administration says a sole proprietor can be personally liable for business debts, while an LLC protects personal assets "in most instances" [63] R. An LLC also hides the owner's personal name as seller, but adds cost, tax filing and enrolment steps. File 04 advised a company because Guideline 5.1.1(ix) expects a legal entity for apps needing sensitive information. **That reasoning was for photo and location histories with sharing. It is much weaker for this version** [I].

---

## Checklist to launch

Times are planning estimates [I] unless a source is given above. App building time is **not** included: it belongs in the build plan. An agent can draft anything marked "Agent", and the owner approves it.

| # | Step | Who | Rough time | Cost |
|---|---|---|---|---|
| 1 | Decide: individual or company, free or paid, launch countries, border rule | **Owner** | 1 to 2 days | $0 |
| 2 | Confirm access to a Mac, and an iPhone for testing | **Owner** | 1 day | $0 if owned |
| 3 | Enrol in the Apple Developer Program and accept agreements | **Owner** | 1 to 3 days hoped for, **allow 6 weeks** | $99 a year |
| 3b | *Only if a company:* form it, get a D-U-N-S number, website and email | **Owner,** with a lawyer or accountant | 2 to 6 weeks | State fees vary, not researched. D-U-N-S free |
| 4 | Create the Mapbox account and accept its terms | **Owner** | 1 hour | Free up to 25,000 monthly users [E, file 02] |
| 5 | Name search and shortlist | Agent searches, **owner** decides | 2 to 3 days | $0 |
| 6 | Trademark filing (optional) | **Owner,** ideally with a lawyer | Not checked | $350 per class |
| 7 | Run early builds on the owner's phone with a free account | Agent and **owner** | From the first build, reinstall every 7 days | $0 |
| 8 | Reserve the app name and bundle ID | **Owner,** agent gives the values | 1 hour, after step 3 | $0 |
| 9 | Test upload with Mapbox included, to catch signing and privacy-file errors | Agent prepares, **owner** authorises | 1 day | $0 |
| 10 | Privacy policy, support page and credits screen | Agent drafts, **owner** approves | 2 to 4 days | Small hosting or domain cost |
| 11 | *Only if charging:* Paid Apps Agreement, bank, W-9, Small Business Program | **Owner** | 1 hour, then up to 2 months for the 15% rate | $0 |
| 12 | Age check built and tested in the sandbox | Agent | 1 to 2 days | $0 |
| 13 | Legal check on age laws, sticker art, borders, EU trader status | **Owner** with a lawyer | 1 to 2 weeks | Not researched |
| 14 | Private testing by the owner | **Owner** | 1 week | $0 |
| 15 | Outside testing, 10 to 20 people | **Owner** invites, agent fixes | 2 to 3 weeks, including first beta review | $0 |
| 16 | Icon, screenshots, description, keywords, review notes | Agent prepares, **owner** approves | 1 week, alongside step 15 | $0 |
| 17 | Featuring nomination | Agent drafts, **owner** submits | 3 weeks before release at the latest, ideally 8 to 12 | $0 |
| 18 | Privacy label, age rating, export, content rights and trader answers | Agent drafts, **owner** confirms each | Half a day | $0 |
| 19 | Submit for review, set to release manually | **Owner** | 1 to 2 days, allow 2 weeks for one rejection | $0 |
| 20 | Release on the nominated date | **Owner** | 1 day | $0 |

**From a feature-complete app to public release: about 6 to 8 weeks [I],** if membership is already active. If the release falls in or after April 2027, the new SDK rules apply, and iPhone Duo screenshots too if built with the iOS 27.1 SDK or later.

**Only the owner can do:** enrol and prove identity, accept any agreement, pay, enter bank and tax details, state trader status, confirm legal declarations, and press Submit and Release.

---

## Decisions that are the owner's

1. **Individual or company?** Suggest individual for version 1, unless the owner does not want their legal name shown publicly.
2. **Free or paid?** Suggest free at launch, or one permanent unlock. Decide before launch, because adding purchases later can trigger parental-consent duties.
3. **Which countries?** Suggest everywhere except mainland China and India at first. Consider delaying the EU if charging and not wanting an address published.
4. **Borders and Western Sahara.** Suggest a separate, dashed entry, with the same rule for all disputed places.
5. **Mapbox or Apple's map?** Mapbox gives the look. Apple's gives the cleanest privacy label.
6. **iPhone only?** Suggest yes. Decide about iPhone Duo layouts before April 2027.
7. **App name,** after a search.
8. **Award target year.** Suggest building for quality and featuring first, not for June 2027.

---

## Risks and unknowns

**Biggest risks**
1. Enrolment stalls for weeks with no explanation.
2. App Review sees another travel tracker.
3. A privacy promise that Mapbox quietly breaks.
4. Sticker artwork with unclear rights, multiplied by about 250 stickers.
5. Age laws changing during 2027.
6. Border complaints or a takedown request.

**A lawyer should confirm**
- Whether a free 4+ app with no accounts must request age signals in Texas and California, and what "handling" is enough. I did not read any of the state statutes.
- Trader status in the EU, and what address may be shown.
- Landmark, emblem and flag use in stickers, and rights in AI-made artwork.
- Border display in India, Morocco and elsewhere.
- The privacy policy's wording, and the final name.

**An accountant should confirm**
- Company or sole proprietor, how app income is taxed, and whether any registration is needed.

**Not verified**
- Real enrolment and review times for a new account today. Apple gives no enrolment figure.
- Whether free accounts can test iCloud sync.
- Mapbox's App Store disclosure PDF and its current privacy file, and whether telemetry can be off by default.
- Whether Mapbox bundles its own encryption.
- Apple's icon design rules page, Apple's export overview page, and the minimum payment amounts.
- How Apple picks Design Award finalists, or any cut-off date for release.
- Which apps need a Chinese ICP number.
- Apple's age page lists iOS 27.4 for Texas age categories, while its Texas consent feature lists 26.2. I saw the same numbers as file 04. The reason is unknown.
- GeoNames' own readme file could not be read (the site disallows it). The credit rule comes from its export page.
- One Apple notice on age rules in Utah and Louisiana (news id f5zj08ey) failed to load.

**Corrections and updates to file 04**

| File 04 said | Now |
|---|---|
| Utah date unresolved | **6 May 2027** for store and developer duties, enforced only by private lawsuits [31] [32] |
| Louisiana date unresolved | **1 July 2027,** after HB 977 [31] |
| Form a company before submitting | Written for photo and location histories. Not clearly needed for this version [I] |
| All on device means "Data Not Collected" | True for the travel data, but **not for the whole app** while Mapbox is included |
| Mapbox telemetry (also file 02) seen as a location worry | Mapbox says location is sent only with location permission, which this app never requests. IP address and usage data remain |
| Not covered | April 2027 SDK, iOS 15 and iPhone Duo screenshot rules |
| Not covered | Review time is now 50% in 24 hours and 90% in 48 |
| User content, account deletion, sign-in and social duties | Do not apply to this version |

No page I read tried to give me instructions. One forum post quoted a Chinese regulator's notice asking a developer to contact a website. It was addressed to someone else and I ignored it.

---

## Sources

All read on 25 December 2026. "Copy" is the date of the stored page where the tool gave one. Pages without a date were live, or their date is unknown.

| # | Page | Address | Status |
|---|---|---|---|
| 1 | Enrollment, Apple Developer Help | https://developer.apple.com/help/account/membership/program-enrollment/ | Read, copy 25 Dec |
| 2 | D-U-N-S Number | https://developer.apple.com/help/account/membership/D-U-N-S/ | Read, copy 25 Dec |
| 3 | Identity verification | https://developer.apple.com/help/account/membership/identity-verification/ | Read, copy 23 Dec |
| 4 | Enrolling with the Apple Developer app | https://developer.apple.com/help/account/membership/enrolling-in-the-app/ | Read, copy 23 Dec |
| 5 | Forum: enrollment stuck for weeks | https://developer.apple.com/forums/thread/822540 | Read, user reports |
| 6 | Forum: individual enrollment pending 38 days | https://developer.apple.com/forums/thread/864353 | Snippet only |
| 7 | Sign and update agreements | https://developer.apple.com/help/app-store-connect/manage-agreements/sign-and-update-agreements/ | Read, copy 25 Dec |
| 8 | Developer account overview | https://developer.apple.com/support/compare-memberships/ | Read, copy 25 Dec, table ticks missing |
| 9 | Supported capabilities (iOS) | https://developer.apple.com/help/account/reference/supported-capabilities-ios/ | Read, table ticks missing |
| 10 | Upcoming requirements | https://developer.apple.com/news/upcoming-requirements/ | Read, copy 25 Dec |
| 11 | Submit your apps and games today | https://developer.apple.com/app-store/submissions/ | Read |
| 12 | Screenshot specifications | https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/ | Read twice, copy 25 Dec, last part unread |
| 13 | Mapbox Maps SDK for iOS guide | https://docs.mapbox.com/ios/maps/guides/ | Read |
| 14 | App and compliance information | https://developer.apple.com/help/app-store-connect/reference/app-information/app-and-compliance-information/ | Read, copy 24 Dec |
| 15 | App Review Guidelines (updated 16 Oct 2026) | https://developer.apple.com/app-store/review/guidelines/ | Read in sections, copy 25 Dec |
| 16 | Platform version information | https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/ | Read, copy 25 Dec, last part unread |
| 17 | Creating your app icon using Icon Composer | https://developer.apple.com/documentation/xcode/creating-your-app-icon-using-icon-composer.md | Read, copy 23 Dec |
| 18 | App privacy details | https://developer.apple.com/app-store/app-privacy-details/ | Read, copy 25 Dec |
| 19 | Mapbox Customer FAQ: Data Privacy and Security | https://www.mapbox.com/legal/legal-faq | Read, copy 25 Dec |
| 20 | Mapbox Location Telemetry | https://www.mapbox.com/telemetry | Read, copy 25 Dec |
| 21 | Mapbox attribution | https://docs.mapbox.com/help/how-mapbox-works/attribution/ | Read |
| 22 | been, App Store US | https://apps.apple.com/us/app/680148327 | Read, copy 30 Nov |
| 23 | Third-party SDK requirements | https://developer.apple.com/support/third-party-SDK-requirements/ | Read, copy 22 Dec |
| 24 | rnmapbox issue 3447, privacy manifest | https://www.github.com/rnmapbox/maps/issues/3447 | Read, copy 30 Oct, user reports |
| 25 | Age ratings reference | https://developer.apple.com/help/app-store-connect/reference/age-ratings | Read in two parts, copy 24 Dec |
| 26 | New age rating content descriptors, 2 Nov 2026 | https://developer.apple.com/news/?id=yxkh08us | Read, copy 30 Nov |
| 27 | Visited, App Store | https://apps.apple.com/app/id846983349 | Read, undated copy |
| 28 | Export compliance documentation for encryption | https://developer.apple.com/help/app-store-connect/reference/app-information/export-compliance-documentation-for-encryption/ | Read, copy 24 Dec |
| 29 | EU Digital Services Act trader requirements | https://developer.apple.com/help/app-store-connect/manage-compliance-information/manage-european-union-digital-services-act-trader-requirements/ | Read, copy 25 Dec |
| 30 | Age assurance frameworks and updates | https://developer.apple.com/support/age-assurance | Read, copy 25 Dec |
| 31 | Wiley: state app store accountability acts | https://www.wiley.law/alert-Key-Developments-With-State-App-Store-Accountability-Acts-as-Texas-Act-Takes-Effect | Read, law firm |
| 32 | Future of Privacy Forum: TX, UT, LA comparison chart, June 2026 | https://fpf.org/wp-content/uploads/2026/06/FPF-Legislation-TX-UT-LA-App-Store-Accountability-Act-Comparison-Chart.pdf | Read, secondary, some dates inconsistent |
| 33 | Security Boulevard: what changes on 1 January 2027 | https://securityboulevard.com/2026/12/app-store-age-laws-what-changes-on-january-1-2027/ | Read, secondary |
| 34 | Kelley Drye: California FAQ (law as first passed in 2025) | https://www.kelleydrye.com/viewpoints/blogs/ad-law-access/faq-digital-age-assurance-act-california-youth-safety-on-the-internet | Read, law firm |
| 35 | Digital Policy Alert: AB 1856 | https://digitalpolicyalert.org/change/21430-age-verification-signals-software-applications-act-ab-1856 | Read, cut short |
| 36 | MacRumors: California account rules, 23 Dec 2026 | https://www.macrumors.com/2026/12/23/apple-account-rules-california/ | Read, press |
| 37 | Requesting people's age range information | https://developer.apple.com/documentation/declaredagerange/requesting-people-share-their-age-range-with-your-app.md | Read, copy 24 Dec |
| 38 | Forum: guidance on Declared Age Range and Texas | https://developer.apple.com/forums/thread/810754 | Read, user opinion |
| 39 | Next steps for apps distributed in Texas | https://developer.apple.com/news/?id=2ezb6jhj | Read, copy 30 Nov, dates superseded by [30] |
| 40 | TestFlight overview | https://developer.apple.com/help/app-store-connect/test-a-beta-version/testflight-overview/ | Read, copy 24 Dec |
| 41 | App Review | https://developer.apple.com/distribute/app-review/ | Read, copy 25 Dec |
| 42 | Get your apps ready for the holidays, 5 Dec 2023 | https://developer.apple.com/news/?id=uijoypq9 | Read, old |
| 43 | Zhong Lun: China's digital map regulations | https://en.zhonglun.com/research/articles/54675.html | Read, law firm |
| 44 | Survey of India: geospatial guidelines | https://onlinemaps.surveyofindia.gov.in/GeospatialGuidelines.aspx | Read |
| 45 | Analytics Insight: MAPS.ME removal, 13 Jan 2025 | https://www.analyticsinsight.net/news/google-and-apple-remove-mapsme-app-over-incorrect-indian-boundary-depiction | Read, press |
| 46 | Free Malaysia Today: Google on Western Sahara, 12 Nov 2025 | https://www.freemalaysiatoday.com/category/world/2025/11/12/google-denies-removing-w-sahara-border-for-morocco-users | Read, press |
| 47 | Mapbox maps internationalization (worldviews) | https://docs.mapbox.com/help/dive-deeper/maps-internationalization/ | Read |
| 48 | Natural Earth disputed boundaries policy | https://www.naturalearthdata.com/about/disputed-boundaries-policy/ | Read, copy 25 Dec |
| 49 | App Store Small Business Program | https://developer.apple.com/app-store/small-business-program/ | Read, copy 25 Dec |
| 50 | Provide tax information | https://developer.apple.com/help/app-store-connect/manage-tax-information/provide-tax-information/ | Read, copy 25 Dec, last part unread |
| 51 | Overview of receiving payments | https://developer.apple.com/help/app-store-connect/getting-paid/overview-of-receiving-payments/ | Read, copy 19 Dec |
| 52 | App Review Guidelines, section 3.1 | same as 15 | Read |
| 53 | MacRumors: Supreme Court to hear Apple and Epic, 30 June 2026 | https://macrumors.com/2026/06/30/apple-epic-games-supreme-court | Read, press. No later ruling searched for in depth |
| 54 | Apple Design Awards | https://developer.apple.com/design/awards/ | Read, copy 24 Dec |
| 55 | Apple newsroom: 2026 Design Award winners | https://www.apple.com/newsroom/2026/06/apple-reveals-winners-of-the-2026-apple-design-awards/ | Read |
| 56 | Introducing the 2026 winners, 2 June 2026 | https://developer.apple.com/news/?id=vbvsocwh | Read, copy 22 Nov |
| 57 | 2026 App Store Award finalists | https://www.apple.com/newsroom/2026/11/meet-the-2026-app-store-award-finalists/ | Read, copy 25 Dec. Winners page seen as a title only |
| 58 | Getting featured on the App Store | https://developer.apple.com/app-store/getting-featured/ | Read, copy 23 Dec |
| 59 | Nominate your app for featuring | https://developer.apple.com/help/app-store-connect/manage-featuring-nominations/nominate-your-app-for-featuring/ | Read, copy 22 Dec, last part unread |
| 60 | USPTO trademark fees | https://www.uspto.gov/trademarks/trademark-fee-information | Read, copy 25 Dec |
| 61 | GeoNames export page | https://www.geonames.org/export | Read, copy 25 Dec |
| 62 | Mapbox static and print maps | https://docs.mapbox.com/help/getting-started/static-maps/ | Read |
| 63 | SBA: choose a business structure | https://www.sba.gov/business-guide/launch-your-business/choose-business-structure | Read |

**Failed or empty:** GeoNames readme (disallowed), Apple news f5zj08ey (server error), Apple app icon design guidelines (needs JavaScript).
