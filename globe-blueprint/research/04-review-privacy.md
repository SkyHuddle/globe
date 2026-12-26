# App Store review rules, privacy law and privacy design

Research date: 24 December 2026. Planning input only, not legal advice.

**How to read this file**
- [S1] etc. point to the Sources table at the end, which gives the address and says whether the page was read.
- "Read" means the page was opened with the WebFetch tool, which returns passages and answers extracted by a small model, often from a stored copy a few hours to a few weeks old. Quotes are as that tool returned them. Re-check any wording against the live page before relying on it in a filing or policy.
- **(Inference)** marks my own reasoning. **(Unread)** marks something I only saw as a search-result title. **(Memory)** marks something I did not check today.
- The session's page-reading budget ran out before the last 14 pages (Snap Map, Instagram Map, Find My, the cryptography papers, Ofcom, TAKE IT DOWN Act and others). The tool said to stop and use what I had, so I did. Those gaps are listed under "Risks and unknowns".

---

## Findings

### 1. Apple's App Review Guidelines

Current version: **last updated 16 October 2026** [S1]. Apple's change list for that date is at [S2]: it tightened 1.2 (user-generated content), added 2.3.14 (creative assets) and 2.5.19 (hidden features). Earlier 2026 revisions were on 6 February and 8 June, per a news site [S3].

#### Data collection and consent
| Rule | What it says (from [S1]) | What it means for this app (Inference) |
|---|---|---|
| 5.1.1(i) | Privacy policy link in App Store Connect and in the app. Must state what is collected, how, all uses, retention and deletion, and how to revoke consent. | Needed even if nothing leaves the phone. |
| 5.1.1(ii) | Consent needed to collect user or usage data, even if anonymous. "Paid functionality must not be dependent on or require a user to grant access to this data." Easy way to withdraw. Purpose strings must "clearly and completely describe your use of the data". | A subscription must not be useless without full photo access. Manual entry and hand-picked photos must work, including for paying users. |
| 5.1.1(iii) | Ask only for data relevant to core function. "Where possible, use the out-of-process picker or a share sheet rather than requesting full access to protected resources like Photos or Contacts." | Reading the whole library is defensible because rebuilding history is the core feature. Contacts access is not: use a share link or picker. |
| 5.1.1(iv) | Respect permission choices, do not manipulate, offer alternatives. Apple's own example: if location is declined, allow manual address entry. | Limited-library mode and "add a place by hand" are requirements, not extras. |
| 5.1.1(v) | No login if there are no significant account-based features. If accounts can be created, account deletion must be offered in the app. | Version 1 should have no account. |
| 5.1.1(viii) | Apps that compile personal information "from any source that is not directly from the user or without the user's explicit consent, even public databases, are not permitted". | Do not build a history or profile of someone from a friend's photos. Matters for "Same Day, Two Cameras". |
| 5.1.1(ix) | Apps that "require sensitive user information should be submitted by a legal entity that provides the services, and not by an individual developer". | Form a company and use an organisation developer account before submitting. |

#### Data use and sharing
- **5.1.2(i)**: "you may not use, transmit, or share someone's personal data without first obtaining their permission." Must disclose where data goes to third parties, "including with third-party AI", and get explicit permission first. The app may not require people to turn on location services or push notifications to use it [S1].
- **5.1.2(ii)**: data collected for one purpose may not be repurposed without further consent. (Inference) Permission to build my own map is not permission to compare my history with a friend. Each social feature needs its own consent.
- **5.1.2(iii)**: no surreptitious user profiles, and no re-identifying people from "anonymized" data.
- **5.1.2(iv) and (v)**: do not build a contact database from Contacts or Photos. Do not message people from contacts except one by one at the user's initiative, with no "Select All", and show how the message will look.
- **5.1.2(vi)**: data from "depth and/or facial mapping tools (such as ARKit, Camera APIs, or Photo APIs)" may not be used for marketing, advertising or data mining.
- **1.6**: appropriate security measures are required.

**One user's location history shown to another.** I found no guideline written only for this. The rules that govern it are 5.1.2(i) (permission of the person whose data it is), 5.1.2(ii) (separate purpose, separate consent), 5.1.5 (consent before "collecting, transmitting, or using location data"), 1.2 (user content), and the new Shared Location declaration below.

#### Location
- **5.1.5**: use Location Services only when directly relevant, notify and obtain consent before collecting, transmitting or using location data, and explain the purpose in the app [S1].
- (Inference) An app that reads locations only from photo metadata may not need the location permission at all. Skipping it in version 1 removes one prompt and one review question.

#### User-generated content (1.2, wording changed October 2026)
Apps that let people "create, generate, upload, share, or otherwise contribute content" must include [S1]:
1. a method for filtering objectionable material from being posted,
2. a way to report offensive content, with timely responses,
3. the ability to block abusive users,
4. published contact information.

Failing to put safeguards in place, or to fix violations after notice, may now breach the Developer Code of Conduct [S1][S2]. (Inference) Private sharing between friends is still sharing, so plan for all four from the first social release.

#### Sign-in
- **4.8**: if the app uses a third-party or social login (Google, Facebook and similar) for the main account, it must also offer an equivalent login that limits data to name and email, lets people hide their email, and does not collect app interactions for advertising without consent. Not required if the app uses only its own sign-in system [S1].
- The current text does not name Sign in with Apple as the required option. (Inference) Offering **only** Sign in with Apple is the simplest compliant choice when accounts arrive.
- **Account deletion** [S4]: must be easy to find, delete the whole account and its data (deactivation is not enough), and include content shared with others. Apps with Sign in with Apple should revoke tokens. Tell subscribers that Apple billing continues until they cancel. Manual or slower deletion is allowed if you say how long and confirm when done.

#### Payments
- **3.1.1**: digital features are unlocked with in-app purchase. US storefront apps may include external purchase links without the entitlement [S1].
- **3.1.2**: subscriptions need ongoing value, a period of at least seven days, work on all the user's devices, and must not require extra tasks "such as posting on social media, uploading contacts". Say clearly what the user gets before asking [S1].
- **4.10**: "You may not monetize built-in capabilities ... or Apple services and technologies, such as ... iCloud storage" [S1]. (Inference) Do not sell "iCloud sync" as the paid feature. Sell the app's own features.
- (Inference) Do not make a growth feature that unlocks paid content only after inviting friends or posting a recap. 3.1.2(a) bars this for what subscribers have paid for, and 3.2.2(x) bars forced store actions.

#### Notifications
- **4.5.4**: push must not be required and "should not be used to send sensitive personal or confidential information". Marketing pushes need an explicit opt-in in the app [S1]. (Inference) "You and Sam were both in Lisbon" must not appear in a push. Send "You have a new shared memory" and show the detail inside the app. "One year ago today" reminders should be opt-in and leave out place names on the lock screen.

#### Age rating (new, with a deadline)
- Ratings are now 4+, 9+, 13+, 16+ and 18+ [S5][S6].
- **Shared Location declaration.** Since 16 November 2026 the age questionnaire asks whether the app includes "Sharing of real-world location with another person or group". **Every app must have answered by 12 January 2027** [S7].
- Apple's help text says Shared Location "may include: sharing a current or ongoing location ... live or background sharing, and precise or approximate location" [S6]. (Inference) It does not limit this to live location, so a shared travel map should be declared as Shared Location. Confirm with Apple.
- Effect on rating, from [S6]:

| Feature declared | General rating | Brazil (self-rated) |
|---|---|---|
| User-generated content | 4+ | A6 |
| Messaging and chat | 4+ | A12 |
| Shared Location | 4+ | **A16** |
| Social media (feeds that spread content to many people) | 13+ | A16 |
| Dating and Relationships | **18+ minimum** [S7] | A18 [S7] |

- **Dating trap.** Dating and Relationships covers "profiles, matching, or introductions intended to connect people for these purposes" [S6]. (Inference) "Before We Met" between two people who already know each other is not that. If it ever suggests strangers whose paths crossed, or is marketed as matchmaking, it risks an 18+ rating.

#### Age-assurance laws and the Declared Age Range API
These laws are moving quickly and sources disagree. Best current picture:

| Place | Status | Source |
|---|---|---|
| **Texas** (SB 2420) | In force for new Apple Accounts since **4 June 2026**, after an appeals court lifted the block. The Supreme Court declined to restore the block on 6 July 2026. Appeal still pending. | Apple [S8]; secondary [S9][S10] |
| **California** (AB 1043) | From **1 January 2027**. Apple will share age categories automatically for new accounts when an app asks. Apps downloaded before that date must request a signal by 1 July 2027 (secondary). | Apple [S5b]; secondary [S9] |
| **Alabama** (HB 161) | Takes effect 1 January 2027, but Apple has **paused** its rollout because rules are pending. A trade group has sued. | Apple [S5b]; secondary [S9] |
| **Utah** | Apple now says "Coming soon". One source says obligations start 6 May 2027 after an amendment, another says they began 6 May 2026. **Unresolved.** | [S5b][S9][S10] |
| **Louisiana** | Apple now says "Coming soon". One source says a replacement act starts 1 July 2027, another lists 1 July 2026. **Unresolved.** | [S5b][S9][S10] |
| **Brazil** | Age category shared when the user or parent agrees. | Apple [S5b] |
| **Federal bill** | Introduced, not enacted as of October 2026. | Secondary [S10] |

What developers must do, in outline:
- Request the age category through the **Declared Age Range API** where the law requires. Apple's page says "In regions where legally required, you need to check the age of the people using your app" and tells developers to use its eligibility check rather than keep their own region list [S5b].
- Get renewed parental consent for minors on a **significant change**, through PermissionKit. The developer decides what counts [S8][S5b].
- Handle withdrawn parental consent (a server notification; Apple stops the app launching) [S5b].
- Texas duties described by a law firm: rate the app, report significant changes "such as new data practices, added monetization, or rating changes", use store age data only for age enforcement, legal compliance and safety, then delete it [S11].

(Inference) These duties are described as applying to apps generally, not just social ones, so even a fully offline version 1 needs the age-range check. Adding location sharing in a later version would probably count as a significant change in Texas. A lawyer should confirm both.

The tool returned iOS version requirements for Texas (27.4), California (27.3) and Brazil (27.1) from [S5b]. The Texas number looks wrong for a service live since June 2026. Check these on the live page.

### 2. Privacy labels and privacy manifests

**Definitions, from Apple [S12]**
- **Collect**: "transmitting data off the device in a way that allows you and/or your third-party partners to access it for a period longer than what is necessary to service the transmitted request in real time."
- "Data that is processed only on device is not 'collected' and does not need to be disclosed." Anything derived and sent off the device is considered separately.
- "You are not responsible for disclosing data collected by Apple" (given for frameworks such as MapKit and CloudKit). You do disclose what you collect through them.
- **Precise location**: same or finer than latitude and longitude with three or more decimal places. **Coarse**: anything less precise.
- **Linked**: usually yes, unless identifiers are stripped before collection and never re-linked.
- **Tracking**: joining app data with other companies' data for ads or ad measurement, or sharing it with a data broker. An SDK that does this counts even if you do not use it for that.

**What this app would declare** (Inference from those definitions)

| Data type | All on device, plus the user's own private iCloud | Uploaded to the app's servers |
|---|---|---|
| Photos or videos | Not collected | Collected, linked |
| Precise location | Not collected | Collected, linked (photo coordinates are far finer than three decimals) |
| Coarse location | Not collected | Collected, linked (city-level history) |
| Contacts | Not collected if invites use the share sheet | Collected if an address book or friend graph is uploaded |
| Other user content (notes, ratings) | Not collected | Collected, linked |
| User ID, name, email | Not collected if there is no account | Collected, linked |
| Usage and crash data | Only if an analytics or crash service is added | Declare per service |
| Tracking | No | Still no, provided there are no ad SDKs and no data brokers |

Points that change the answer (Inference):
- **Place lookup can break the promise.** Turning coordinates into "Louvre" or "that ramen place" means asking a map service. Sending coordinates to a third party such as a places API could be collection by a partner and triggers the 5.1.2(i) disclosure. Prefer a bundled offline city and country dataset, then Apple's own map services, and look up exact venues only when the user opens a place.
- **Analytics.** One analytics or attribution SDK can turn "Data Not Collected" into a long label. Decide this before version 1.
- **Apple's "coarse" is not the law's "coarse".** California treats a location inside a circle of 1,850 ft radius (about 564 m, about 1.0 sq km) as precise [S20]. Two decimal places gives a cell of about 1.24 sq km at the equator, shrinking with latitude, so above roughly 36 degrees it is smaller than that circle. Rounding to two decimals would be "coarse" to Apple but could still be "precise" to California across much of the US and Europe. Use city level instead.

**Privacy manifests** [S13][S14]: the app needs a `PrivacyInfo.xcprivacy` file listing data collected, tracking, tracking domains, and reasons for using certain "required reason" APIs. App Store Connect has refused apps that omit those reasons since 1 May 2024. Third-party SDKs need their own.

**Photo access** [S15]: iOS lets people grant a limited set of photos. `PHPickerViewController` needs no permission because the user picks each photo. Apple says to ask at the moment of a user action, not at launch. Automatic history needs the full PhotoKit permission, so the app must also behave well in limited mode.

### 3. Privacy law

#### EU GDPR and UK GDPR
The regulation text below was read at gdpr-info.eu, an unofficial but widely used reproduction [S16]. A lawyer should work from the official text.

- **Location history and photos are personal data.** Article 4(1): "any information relating to an identified or identifiable natural person."
- **Consent** must be freely given, specific, informed and unambiguous (Art. 4(11)). Withdrawing must be as easy as giving it (Art. 7(3)). Consent tied to data a service does not need is suspect (Art. 7(4)).
- **Special categories** (Art. 9): health, religion, sexual orientation and similar need an exception such as explicit consent. The UK regulator says that when you infer such a detail, "you are processing special category data regardless of how confident you are that the inference is correct" [S17]. (Inference) Labelling someone's visits to a clinic, mosque or gay bar, or computing overlaps there, can fall into this category.
- **Photos** are not automatically biometric data. They become so through specific technical processing, usually creating a template to identify someone [S17]. (Inference) No face recognition means staying out of the biometric rules.
- **Data protection by default** (Art. 25(2)): only necessary data, and not made accessible to an indefinite number of people without the person acting.
- **Impact assessment** (Art. 35): required where processing is likely to be high risk. The UK regulator's list includes tracking geolocation (when combined with another factor), combining or matching data from multiple sources, innovative technology (combined with another factor), and data whose breach could endanger physical safety [S18]. (Inference) "Before We Met" hits at least two. **Do an assessment before building any server-side social feature.**
- **Children** (Art. 8): consent age is 16, which countries may lower to no less than 13. The UK Children's Code says geolocation off by default, a clear sign when active, and options that make a child's location visible to others must return to "off" at the end of each session [S19].
- **EU representative** (Art. 27): a company outside the EU that is covered generally needs to appoint one, with a narrow exception.
- **UK changes**: most of the Data (Use and Access) Act 2025 data protection provisions took effect 5 February 2026. A complaints-handling duty was due 19 June 2026. Services likely to be accessed by children must consider how to protect them [S21][S22].

**On-device processing and the "household exemption".** The GDPR does not apply to processing by a person "in the course of a purely personal or household activity" (Art. 2(2)(c)). The French regulator's 2025 recommendation on mobile apps addresses this directly [S23]:
- it gives an app that "records and stores data only locally, without an external connection" for personal use as an example of the exemption, and a photo gallery example where data stays in the user's device,
- it describes the publisher in that case as a third party,
- it still expects data minimisation and security,
- when the publisher sets the purposes and data reaches its servers, the publisher is generally responsible.

This is the strongest source I found for keeping history on the device. (Inference) How far it stretches to iCloud sync and CloudKit sharing is not settled by what I read. **Lawyer question.**

**Photos of other people** (Inference). A person keeping photos of friends on their own phone is household activity. Once the company's servers hold those photos, the company holds data about people who never signed up. Those people can ask for access or removal, and there is no account to match them to. This is a strong reason to avoid hosting photos.

#### California (CCPA/CPRA)
- Applies to a for-profit business meeting any one threshold: annual revenue of **$26.625 million** or more (effective January 2025), buying, selling or sharing data of 100,000 or more residents or households, or half its revenue from selling or sharing data [S24]. The Attorney General's page still shows the older $25 million figure [S25].
- **Precise geolocation is sensitive personal information** [S24]. People can limit its use to providing the service they asked for, and can demand deletion [S25].
- (Inference) A new small app is probably below the thresholds, but should be built to these standards anyway. A lawyer should confirm.

#### Washington: My Health My Data Act
- No revenue threshold in the definition of a regulated entity: any legal entity doing business in Washington or targeting its residents that decides how consumer health data is handled [S26].
- Consumer health data includes "Precise location information that could reasonably indicate a consumer's attempt to acquire or receive health services or supplies" [S27]. Precise means within a radius of 1,750 ft [S26].
- "Collect" is broad: it includes access, infer, derive or otherwise process [S26].
- Requires a separate health data policy, separate consents for collecting and for sharing, deletion within 45 days including telling recipients, and a signed authorisation for any sale. It bans certain geofences around health care providers. Violations are enforceable under the state Consumer Protection Act [S28]. (Memory) That act allows private lawsuits.
- (Inference) **This is the US law most likely to catch a small app that stores photo locations on a server.** Never upload or label visits near health facilities.

#### Illinois: BIPA
- Covers scans of face geometry. Photographs themselves are excluded [S29].
- Before collecting: written notice, stated purpose and duration, and a written release. Damages of $1,000 (negligent) or $5,000 (intentional or reckless), plus legal fees [S29]. A 2024 amendment allows electronic signatures and limits recovery to one per person for repeated collection by the same method [S30].
- (Inference) Friends in a photo never sign a release, so face matching across users is close to impossible to do safely. **Do not ship face recognition.**

#### Other US states
- **Bans on selling precise location**: Virginia (from 1 July 2026) and Connecticut (from 1 October 2026) joined Maryland and Oregon. New Jersey banned the sale of sensitive data (30 June 2026). Connecticut also requires consent to process sensitive data [S31]. Law-firm summary, not checked against the statutes.
- (Inference) The app should never sell or share location data, so state it as a promise and the bans do not bite.

#### Children: COPPA
- Applies to services aimed at under-13s, and to general-audience services with **actual knowledge** they are collecting from a child under 13 [S32].
- Personal information includes a photo containing a child's image, and location precise enough to identify a street and town [S32]. The amended rule, with a compliance date of 22 April 2026, added biometric identifiers such as faceprints [S33].
- A general-audience service may block under-13s, using a neutral age question. A box saying "I am over 12" is not neutral [S32].
- Adults uploading photos of children to a general-audience service generally does not trigger COPPA [S32].
- A secondary source says California treats a store age signal as actual knowledge of age under its own law, and that whether this carries over to COPPA is unsettled [S9].

#### Rules I saw but could not read
- **TAKE IT DOWN Act** (US). FTC guidance and a May 2026 enforcement notice exist (Unread). (Memory) It requires covered platforms to remove reported non-consensual intimate images within 48 hours. Check whether a private photo-sharing feature is covered.
- **UK Online Safety Act** (Unread). (Memory) It covers user-to-user services of any size with UK users, with risk-assessment duties. Ofcom has also consulted on guidance about raising the age for social media accounts to 16 (title only). Check before launching sharing in the UK.
- **EU Digital Services Act**: not researched.

### 4. Precedents

#### Apps that already do "Before We Met"
At least three are live. This matters for product positioning as well as privacy.

| App | What it does | Privacy approach | Signals |
|---|---|---|---|
| **CrossedPaths: Before You Met** [S34][S35] | Partner invited by link. Finds times both were within about 30 miles and two weeks. 3D globe. Free top 3, then $4.99 premium, $24.99 a year, $49.99 lifetime, credits at $2.99. | Photos stay on the phone, but its label lists **precise location, name, email and user ID linked to you**, and its site says location metadata is encrypted "in transit and at rest". (Inference) So histories reach a server. Each partner opts in on their own phone. | Launched 28 Feb (2026). 7 ratings, 3.7. Rated 4+. |
| **Crossi: Crossed Paths Before?** [S36] | "Crossings" with people you know, group "Circles", chat, photo sharing, celebrity crossings. | Says photos upload only when shared. Label shows usage data **used to track you**. The label I saw lists no location or photo data. Has report and block. | 258 ratings, 4.6 (UK). Visible reviews complain about paywalls, wrong crossings including future dates, and misleading celebrity matches. |
| **Invisible String** [S37][S38] | Couples only. One-time purchase of $2.99. | Matching on the device. Label: **Data Not Collected**. Pairing by code sends an encrypted list through a relay that expires after 12 hours and is deleted within a day; pairing by file uses no relay at all. | Small: 5 ratings (US), 100+ Android installs. |

(Inference) Lessons:
- The concept is proven but small, and nobody has made it feel premium. As a stand-alone app it is a one-time novelty. As one moment inside a lifelong map it has a home.
- Invisible String shows a single developer can do this with **no accounts and no stored histories**.
- Wrong matches destroy trust. Photos saved from messages, camera clocks and time zones all create false crossings. Show how confident a match is.
- "Before You Met" is already in a competitor's name. Get a trademark check before using "Before We Met" as a brand. Guideline 4.1(c) bars using another developer's brand or product name [S39].

#### Older failures
| Case | What went wrong | What became normal |
|---|---|---|
| **Strava heatmap**, 2018 [S40] | An "anonymous" public heatmap revealed military sites. Some users who chose enhanced privacy were reportedly still included. | Privacy as the default, not a buried opt-out. |
| **Strava again**, 2023 [S41] | NC State researchers identified some users' home addresses from the aggregate map plus public profile details. A minimum-users rule did not prevent it. | Aggregation is not anonymity. Trails must not start and end at home. |
| **Life360**, 2021 to 2022 [S42][S43] | Sold precise location to about a dozen data brokers, earning about $16 million in 2020, nearly 20% of revenue. Advertising IDs were attached. Disclosure was in small print. Stopped most sales after press coverage. | Location is never a revenue stream. |
| **Dating apps**, 2024 [S44] | Researchers found six apps, Happn among them, open to finding a user by measuring distance from several points. Happn used rounded distances; its CEO said an extra protection layer was not considered. | Never answer distance questions. **Repeated small queries defeat rounding.** |
| **Google Maps Timeline**, announced December 2023 [S45] | Years of history held on servers. | Moved to **on-device storage**, optional encrypted backup Google cannot read, default auto-delete cut from 18 months to 3. |
| **Data brokers and the FTC**, 2024 to 2026 [S46][S47] | Sold visits to clinics, places of worship and shelters. | Orders require maintained lists of sensitive locations. A May 2026 order requires affirmative express consent before sharing sensitive location data, except for a service the person directly requested. |

**Snap Map, Instagram Map (2025) and Find My**: I could not read the primary pages. Search results show coverage of safety worries at Snap Map's 2017 launch and a backlash to Instagram Map in August 2025 (Unread). (Memory) Ghost Mode and friends-only visibility are the familiar Snap controls. Treat these as open until checked.

### 5. What makes the social features risky

(Inference throughout, unless a source is given.)

**The likely attacker is someone the user knows.** A controlling partner, an ex, a suspicious parent. "Before We Met" can expose a lie ("you said you had never been to Miami"). Two people sitting together, one pressuring the other, will satisfy any "both tapped yes" check. The design must reduce what is at stake, not only collect taps.

**Hiding something in the interface is not protection.** If my phone receives your list of cities and months so it can compare locally, a modified app can read the whole list. The other person's device must be treated as the other person.

**Hashing does not fix that.** There are roughly 50,000 cities x 12 months x 15 years = 9 million city-month combinations. Anyone with the hashing key can test all of them almost instantly. An FTC article makes the general point in its title, "No, hashing still doesn't make your data anonymous" (Unread).

**How each comparison method holds up**

| Method | Server sees histories? | Other person can learn more than the overlap? | Practical for a small team? |
|---|---|---|---|
| Server compares raw histories | Yes, everything | No, if built well | Easy, but creates the worst breach risk and the most legal duties. **Avoid.** |
| Server compares city and month buckets | Yes, a coarse life history | No, if built well | Easy, still sensitive. **Avoid.** |
| Hashed buckets on a server | Effectively yes: guessable | Effectively yes | Easy but misleading. **Avoid, and never call it anonymous.** |
| Phones swap encrypted bucket lists through a relay and compare on device | No | **Yes: a modified app sees all buckets sent** | Practical now. Invisible String appears to work this way. Honest only if the consent screen says so. |
| **Private set intersection** (each side scrambles its list with its own secret, then the other scrambles it again; only items on both lists line up) | No | Only matches and list length. A cheater can still submit invented places. | Feasible for lists of a few thousand items, and the lists are small here. Needs a reviewed library and a cryptographer's check. Do not invent it in-house. |

Even private set intersection does not stop someone claiming to have been everywhere. That is why the limits below matter as much as the mathematics.

I found open-source and academic work on private set intersection and on private proximity testing but could not read it, so the "feasible" rating is my judgement and needs a prototype and an expert.

### 6. Can version 1 avoid most of this?

**Yes, largely, if version 1 is personal and stays on the device.** (Inference, built on these facts:)
- On-device processing is not "collection" for Apple's label [S12].
- In the user's private CloudKit database, "Only the user can access their private database, by default" and the data "isn't visible in the developer portal". It uses the user's own iCloud storage [S48].
- Fields can be encrypted with keys in the user's iCloud Keychain. Encrypted fields cannot be searched on the server, and existing fields cannot be converted later, so **choose encryption for every location, date and note field on day one** [S49].
- If the user resets their iCloud Keychain, encrypted data is permanently lost and the app must re-upload from the phone [S49]. The local copy must be the master copy.

What version 1 still needs: privacy policy, clear purpose strings, limited-photo support, privacy manifest, honest age answers including Shared Location, the age-range check where required, a delete-everything button, and ordinary subscription rules.

**What CloudKit sharing offers for shared maps** [S50][S51]
- The owner shares records from their own private database. No developer server is needed. Participants see only what is in the share.
- Private shares: only invited people can join. A public link share lets anyone with the link in.
- Read-only or read-write permission. The owner can remove people. Deleting the share ends it.
- Limit: **100 participants per share**, each with an iCloud account. A record can be in only one share.
- Sharing a whole zone exposes everything in it, so shared maps need their own zone holding **copies** of chosen entries.

**Limits of CloudKit sharing** (Inference)
- iPhone only in practice. No Android friends, which weakens "invite a friend" growth.
- Invitations are tied to the person's iCloud account, by email or phone number. People may not want a new acquaintance to have that.
- The developer cannot see shared content, so cannot filter it on a server or remove it. Guideline 1.2 still asks for filtering, reporting and blocking. A workable answer is on-device screening before sharing, plus a report button that sends the developer only what the reporter chooses to attach. **Whether App Review accepts this is unknown. Ask before building.**
- Removing someone stops access but cannot recall screenshots or copies.
- CloudKit sharing does not provide a private comparison. On its own it is the "swap lists" method in the table above.

**Recommended path**
1. **Version 1**: personal map, on device, private iCloud sync, no account, no server, exported recaps.
2. **Version 1.x**: shared maps and "Same Day, Two Cameras" by CloudKit sharing, invited people only.
3. **Later, separately reviewed**: "Before We Met", with private set intersection or an honestly labelled encrypted swap, after an impact assessment, a security review and a talk with a domestic-abuse technology-safety organisation.

---

## Rules the app must meet

**Before the first submission**
- [ ] Company formed and organisation developer account in use (5.1.1(ix)).
- [ ] Privacy policy in the App Store listing and in the app (5.1.1(i)).
- [ ] Photo purpose string that says what is read, that it stays on the phone, and why. Asked after a user action, not at launch.
- [ ] Works with limited photo access, hand-picked photos, and manual entry, for free and paying users (5.1.1(ii), (iv)).
- [ ] No account and no login in version 1 (5.1.1(v)).
- [ ] No contacts permission. Invites go through the share sheet.
- [ ] No location permission unless a feature truly needs it (5.1.5).
- [ ] `PrivacyInfo.xcprivacy` in place. Every SDK checked. No ad or attribution SDKs.
- [ ] Privacy label matches what the app really sends, including place lookups and crash reports.
- [ ] Age questionnaire answered, including Shared Location (all apps by 12 January 2027).
- [ ] Declared Age Range API and significant-change handling where the law requires.
- [ ] Subscription screen states exactly what is included. iCloud sync is not sold as a paid feature (4.10).
- [ ] Demo mode or sample photo library for App Review (2.1), since reviewers' phones have no travel history.

**Before any social feature ships**
- [ ] Separate consent per feature and per person (5.1.2(i), (ii)).
- [ ] Filter, report, block, published contact details, and someone who actually answers reports (1.2).
- [ ] Notifications carry no names or places (4.5.4).
- [ ] If accounts exist: delete account in the app, including shared content. Sign in with Apple tokens revoked.
- [ ] Data protection impact assessment written.
- [ ] Significant-change process run for minors in covered states.
- [ ] No face recognition or cross-user face matching.
- [ ] Written promise: location is never sold, shared with brokers, or used for ads.
- [ ] A lawyer has cleared the UK, EU, Washington and TAKE IT DOWN Act questions.

---

## Privacy design for the social features

These are my recommendations. Numbers such as 3 comparisons a month are starting points to test, not standards.

### Rules for every social feature
1. **Off by default, one person at a time.** No "share with all friends", no public profile, no search for people.
2. **Copies, not a window.** Sharing makes a separate reduced copy. The other person never gets access to the real history.
3. **City and month is the ceiling by default.** Anything finer is a separate choice for that one item.
4. **Preview exactly what the other person will see** before anything is sent.
5. **Past only.** Nothing appears until the trip is over. Never show live location or that someone is away from home now.
6. **Sensitive places are held back silently**, on the device, before any sharing or comparison:
   - home and workplace (worked out on the phone), and anyone else's home,
   - health and care facilities, including pharmacies and clinics,
   - places of worship,
   - shelters and support services for abuse, homelessness, refugees or immigrants,
   - schools and childcare,
   - prisons, courts, union offices, military sites,
   - services for racial or ethnic communities; also LGBTQ+ venues, addiction support, political offices.

   Most of this list follows the categories in the FTC's Gravy Analytics order [S46]; workplaces, courts and the last three are my additions. The owner sees them normally on their own map and can change the setting per place. Others are never told something was held back.
7. **Show a hidden home as the city name, not a blurred circle.** A circle has a centre, and trails point to it.
8. **Stopping is one tap, immediate, and gives no reason.** Keep a "Who can see what" screen listing every share, with "Stop sharing with this person" and "Stop everything".
9. **Say what cannot be undone.** Copies and screenshots cannot be recalled. Tell people before they share.
10. **Do not announce a refusal.** "Not now", "no" and "no answer" look the same to the other person.
11. **Ages.** Under 16: no social features. "Before We Met": 18 and over. Use the store age signal where available and a neutral age question elsewhere. (A cautious choice: GDPR consent age is up to 16 and Brazil rates Shared Location A16.)
12. **Delete everything**: one action that removes local data, private iCloud data, every share the person owns, their contributions to others' shares, and any server record, then confirms it is finished.

### Shared travel maps
- **Default**: countries and cities, with month and year. No exact pins, dates, notes, spending or ratings.
- The owner picks trips to include. New trips are never added automatically; the app offers to add them after the trip ends.
- Viewers are invited by name, read-only. Link-anyone sharing is off. Viewers cannot re-share.
- Everyone in a group map can see who else is in it.
- A reminder every 90 days shows who still has access.
- Exact places can be added one at a time ("share this restaurant").
- **Leaving** removes the person's entries from the group map.

### Same Day, Two Cameras
- **Starts from an event, not a scan.** One person creates a memory (place and day they choose) and invites people. The app never says "Alex was here too" from Alex's data.
- Each person's phone suggests their own matching photos **to them only**. They choose what to add. Nothing is pre-selected.
- Remove precise coordinates, exact time and device details from shared copies. The memory already has a place and a day.
- Screen for nudity on the device before sharing. Apple has a framework for this (Memory: Sensitive Content Analysis; confirm its terms).
- **People in the photos**
  - No face recognition and no automatic naming. Tags are added by hand and appear only after the tagged person accepts.
  - Any member can use "I'm in this, remove it". The photo is hidden from everyone at once and the owner is told only that a member asked.
  - Someone who is not a user can ask by email through the published contact.
  - Show a short reminder when adding photos of children or strangers.
- Contributors can withdraw a photo at any time.
- Blocking someone removes both people's view of each other's contributions and prevents future invitations.

### Before We Met
**Who**: two adults who already know each other and have connected in person (by scanning a code on the other's screen) or by a one-time link. Never strangers, never suggestions, never public or celebrity histories.

**Before starting**
1. Both enter the month they met. The two must agree. **Nothing after that date is ever compared.** This is the most important protection against using it to check on a partner.
2. Each privately chooses the years and countries to include, and can exclude any trip. The other person sees neither the choices nor that any were made.
3. Each sees a plain statement of what the other will learn at this step and what they cannot learn.
4. Each confirms on their own phone with Face ID. The request expires after 7 days.
5. A waiting period (for example until the next day) before results appear, with a silent cancel. This gives someone who was pressured a private way out.

**Reveal in steps, each needing both people**

| Step | Both see | Needs |
|---|---|---|
| 1 | "You crossed paths" with a rough level such as once or a few times. | Both joined |
| 2 | City and month | Both tap "show" |
| 3 | Day and a rough distance such as "same neighbourhood" | Both agree, per crossing |
| 4 | Venue or a photo | Both agree, per crossing; each picks their own photo |

- Either person's "no" stops at the current step and looks the same as "nothing more to show".
- If nothing overlaps, or someone withdraws, both see the same message: "No crossings to show". It does not say why.
- **Both sides always see the same thing at the same time.** Neither gets a result the other lacks.
- Never show misses such as "Sam was not in Paris", totals of the other's trips, list sizes or distances for non-matches.

**Against probing**
- One comparison per pair. A repeat needs both to agree again and a 90-day wait, so nobody can test by adding one invented trip at a time.
- A person can run at most 3 new comparisons a month.
- Only places backed by photos in the library count. Hand-entered places are excluded. (This raises the effort but does not stop faked photo data.)
- Lists are capped and padded to a fixed size, so the length reveals nothing and "I was everywhere" does not fit.
- Compare at city and month only. Finer detail is exchanged later, item by item, after both agree.
- Warn or stop when one phone is being used for both sides or both confirmations come within seconds.

**Where it is computed**
- First choice: private set intersection between the two phones. A small relay passes scrambled data, stores no names, and deletes it within hours.
- Second choice: an end-to-end encrypted swap of the chosen city and month list, with a consent screen that says "Sam's phone will receive this list". Honest and buildable, with weaker protection.
- Never: histories on the company's servers, in raw, coarse or hashed form.

**Afterwards**: results live on each phone. Either person can delete the result for both. Blocking deletes it immediately. Sharing the reveal card needs both to approve, shows city and year only, and carries no hidden location data.

### Recaps
- Exported videos and images carry no location metadata and show countries and cities, not pins or home.
- Offered only after the trip ends.
- If a recap includes a shared memory or another person's name, they approve it first.

### Block, report, safety
- Block is available on every person, share and memory. The blocked person is not told.
- Report sends only what the reporter chooses. Someone reads reports on a stated timetable.
- A "quick exit and stop sharing" entry sits in settings, with links to local support organisations.

---

## Risks and unknowns

### Biggest risks
1. **Harm to someone in a controlling relationship** through "Before We Met" or a shared map. This is a safety risk first and a legal and press risk second.
2. **Holding location histories on a server.** One breach exposes homes, clinics and routines. It also brings in GDPR, the Washington act and a heavy privacy label.
3. **Quiet leaks from an "on-device" app**: place lookups, analytics, crash logs, shared images with location still attached. A false "Data Not Collected" claim would be worse than no claim.
4. **App Review and private sharing**: how the filter, report and block rule applies when the developer cannot see CloudKit content.
5. **Shifting age laws.** California starts 1 January 2027. Texas is in force. Others are paused, delayed or in court.
6. **Growth versus privacy.** iPhone-only private sharing limits viral spread. The safest growth engine is the exported recap.
7. **False matches** from wrong clocks, time zones and saved images.

### Questions for a lawyer
- Does the GDPR household exemption cover on-device history, private iCloud sync and CloudKit sharing? Is the company a controller for any of it?
- Is the company a "regulated entity" collecting health data in Washington if it only processes locations on the phone, or runs an encrypted relay?
- Which state age laws apply to a non-social version 1, and is adding sharing a "significant change"?
- TAKE IT DOWN Act, UK Online Safety Act and EU Digital Services Act: do small private sharing groups fall in scope?
- Need for EU and UK representatives.
- Wording of consent screens, privacy policy and terms.
- Trademark position of "Before We Met", "Same Day, Two Cameras" and the app name.

### Not verified
- **Unread because the page-reading budget ran out**: Snap Map, Instagram Map, Apple's Find My privacy page and Personal Safety guide, a CrossedPaths comparison post, a Crossi design breakdown, the private proximity testing paper, the "Unique in the Crowd" mobility study, the FTC hashing article, NNEDV and eSafety safety-by-design guides, the FTC TAKE IT DOWN page, and two Ofcom pages.
- **California statute**: the official PDF at cppa.ca.gov would not load, so count the official statute text as **unread**. I then read section 1798.140 on a third-party law site [S20]. That is a republished copy of the same text, so it may be the kind of workaround the brief ruled out. Only the 1,850 ft radius depends on it. The thresholds and the "sensitive" status come from official pages [S24][S25]. Confirm the radius from the official text.
- **Utah and Louisiana dates** conflict between sources. So does the exact date of the Texas appeals ruling (28 May or 4 June 2026).
- **iOS version numbers** for the age API, as noted above.
- **GDPR quotes** come from an unofficial reproduction.
- State sale bans come from a law-firm summary, not the statutes.
- Competitor privacy claims are the developers' own. Apple does not verify labels, and I tested none of the apps.
- Whether App Review treats a historic, city-level shared map as "Shared Location".
- Cost, speed and library choice for private set intersection on iPhone.
- No page I read tried to give me instructions.

---

## Sources

All read on 24 December 2026. "Read" is explained at the top of this file.

| Ref | Page | Address | Status |
|---|---|---|---|
| S1 | App Review Guidelines (last updated 16 Oct 2026) | https://developer.apple.com/app-store/review/guidelines/ | Read |
| S2 | Updated App Review Guidelines are now available, 16 Oct 2026 | https://developer.apple.com/news/?id=92th7e5i | Read |
| S3 | Mac Observer: guideline changes in 2026 | https://www.macobserver.com/news/apple-app-review-guidelines-2026-changes-explained/ | Read (secondary) |
| S4 | Offering account deletion in your app | https://developer.apple.com/support/offering-account-deletion-in-your-app/ | Read |
| S5 | Apple Developer news index (age rating tiers) | https://developer.apple.com/news/ | Read in part; no items after March 2026 were visible |
| S5b | Age assurance frameworks Q&A | https://developer.apple.com/support/age-assurance | Read |
| S6 | App Store Connect Help: age ratings | https://developer.apple.com/help/app-store-connect/reference/age-ratings | Read |
| S7 | Upcoming: new age rating content descriptors, 2 Nov 2026 | https://developer.apple.com/news/?id=yxkh08us | Read |
| S8 | Update for apps distributed in Texas, 3 Jun 2026 | https://developer.apple.com/news/?id=sg176nne | Read |
| S9 | Security Boulevard: app store age laws, status at 30 Nov 2026 | https://securityboulevard.com/2026/12/app-store-age-laws-what-changes-on-january-1-2027/ | Read (secondary) |
| S10 | AVPA: App Store Accountability Act tracker | https://avpassociation.com/app-store-accountability-act/ | Read (secondary, trade body) |
| S11 | Morrison Foerster: Texas app store law, 10 Jun 2026 | https://www.mofo.com/resources/insights/251111-texas-targets-app-stores-with-new-accountability-law | Read (secondary) |
| S12 | App privacy details on the App Store | https://developer.apple.com/app-store/app-privacy-details/ | Read |
| S13 | Privacy manifest files | https://developer.apple.com/documentation/bundleresources/privacy-manifest-files.md | Read |
| S14 | Describing use of required reason API | https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api.md | Read |
| S15 | Delivering an enhanced privacy experience in your photos app | https://developer.apple.com/documentation/photokit/delivering-an-enhanced-privacy-experience-in-your-photos-app.md | Read |
| S16 | GDPR articles 2, 4, 7, 8, 9, 25, 27, 35 (unofficial reproduction) | https://gdpr-info.eu/art-2-gdpr/ and /art-4-gdpr/, /art-7-gdpr/, /art-8-gdpr/, /art-9-gdpr/, /art-25-gdpr/, /art-27-gdpr/, /art-35-gdpr/ | Read |
| S17 | ICO: what is special category data? | https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/special-category-data/what-is-special-category-data | Read |
| S18 | ICO: examples of processing likely to result in high risk | https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/data-protection-impact-assessments-dpias/examples-of-processing-likely-to-result-in-high-risk | Read |
| S19 | ICO Children's Code, standard 10: geolocation | https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/10-geolocation/ | Read |
| S20 | California Civil Code 1798.140 (third-party copy, read after the official PDF failed; see "Not verified") | https://california.public.law/codes/civil_code_section_1798.140 | Read (unofficial) |
| - | CCPA statute, official PDF | https://cppa.ca.gov/regulations/pdf/20260101_ccpa_statute.pdf | **Unread: would not load** |
| S21 | ICO statement on commencement of the Data (Use and Access) Act, 5 Feb 2026 | https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/02/statement-on-the-commencement-of-the-data-use-and-access-act-duaa | Read |
| S22 | GOV.UK: Data (Use and Access) Act privacy changes | https://www.gov.uk/guidance/data-use-and-access-act-2025-data-protection-and-privacy-changes | Read |
| S23 | CNIL: recommendation on mobile applications (PDF, 2025) | https://cnil.fr/sites/cnil/files/2025-05/recommendation-mobiles-app.pdf | Read in part (first 100,000 characters) |
| S24 | California Privacy Protection Agency FAQ | https://cppa.ca.gov/faq.html | Read |
| S25 | California Attorney General: CCPA (updated 28 Aug 2026) | https://oag.ca.gov/ccpa | Read |
| S26 | RCW 19.373.010, definitions | https://app.leg.wa.gov/RCW/default.aspx?cite=19.373.010 | Read |
| S27 | RCW 19.373.010 (legislature file copy) | https://lawfilesext.leg.wa.gov/Law/RCW/RCW%20%2019%20%20TITLE/RCW%20%2019%20.373%20%20CHAPTER/RCW%20%2019%20.373%20.010.htm | Read |
| S28 | RCW chapter 19.373 (full chapter PDF) | https://lawfilesext.leg.wa.gov/Law/RCWPDF/RCW%20%2019%20%20TITLE/RCW%20%2019%20.373%20%20CHAPTER/RCW%20%2019%20.373%20%20COMBINEDCHAPTER.pdf | Read |
| S29 | Illinois Biometric Information Privacy Act | https://ilga.gov/legislation/ilcs/ilcs3.asp?ActID=3004 | Read |
| S30 | Illinois Public Act 103-0769 | https://ilga.gov/legislation/publicacts/103/103-0769.htm | Read |
| S31 | Morgan Lewis: state privacy law update, Jul 2026 | https://www.morganlewis.com/pubs/2026/07/us-state-consumer-privacy-law-update-notable-changes-across-existing-frameworks | Read (secondary) |
| S32 | FTC: complying with COPPA, FAQ | https://ftc.gov/tips-advice/business-center/guidance/complying-coppa-frequently-asked-questions | Read in part |
| S33 | Federal Register: COPPA rule amendments, 22 Apr 2025 | https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule | Read in part |
| S34 | CrossedPaths: Before You Met, App Store (US) | https://apps.apple.com/us/app/-/id6757625289 | Read |
| S35 | CrossedPaths blog: how it works | https://www.crossedpaths.ai/blog/did-we-cross-paths-app | Read (company claims) |
| S36 | Crossi, App Store (UK) | https://apps.apple.com/gb/app/crossi-crossed-paths-before/id6765632953 | Read |
| S37 | Invisible String, App Store (US) | https://apps.apple.com/us/app/invisible-string/id6757892661 | Read |
| S38 | Invisible String, Google Play | https://play.google.com/store/apps/details?id=com.invisiblestring&hl=en | Read |
| S39 | Apple news, 13 Nov 2025: guideline changes, including 4.1(c) and 5.1.2(i) | https://developer.apple.com/news/?id=ey6d8onl | Read |
| S40 | TechCrunch: US military and Strava, 29 Jan 2018 | https://techcrunch.com/2018/01/29/us-military-reviewing-tech-use-after-strava-privacy-snafu | Read |
| S41 | NC State News: Strava heatmap study, 2023 | https://news.ncsu.edu/?p=573544 | Read |
| S42 | The Markup: Life360 is selling precise location data, 6 Dec 2021 | https://themarkup.org/privacy/2021/12/06/the-popular-family-safety-app-life360-is-selling-precise-location-data-on-its-tens-of-millions-of-user | Read |
| S43 | The Markup: Life360 says it will stop, 27 Jan 2022 | https://themarkup.org/privacy/2022/01/27/life360-says-it-will-stop-selling-precise-location-data | Read |
| S44 | Engadget: location flaws in six dating apps | https://www.engadget.com/belgian-researchers-found-a-huge-privacy-hole-in-six-dating-apps-223227855.html | Read (secondary; year is from memory) |
| S45 | Google: updates to Location History, 12 Dec 2023 | https://blog.google/products-and-platforms/products/maps/updates-to-location-history-and-new-controls-coming-soon-to-maps/ | Read |
| S46 | FTC: Gravy Analytics and Venntel, Dec 2024 | https://ftc.gov/news-events/news/press-releases/2024/12/ftc-takes-action-against-gravy-analytics-venntel-unlawfully-selling-location-data-tracking-consumers | Read |
| S47 | FTC: Kochava, 4 May 2026 | https://www.ftc.gov/news-events/news/press-releases/2026/05/ftc-ban-kochava-subsidiary-selling-sensitive-location-data-settle-charges-they-sold-location-data | Read |
| S48 | CloudKit: privateCloudDatabase | https://developer.apple.com/documentation/cloudkit/ckcontainer/privateclouddatabase.md | Read |
| S49 | CloudKit: encrypting user data | https://developer.apple.com/documentation/cloudkit/encrypting-user-data.md | Read |
| S50 | CloudKit: shared records | https://developer.apple.com/documentation/cloudkit/shared-records.md | Read |
| S51 | CloudKit: CKShare | https://developer.apple.com/documentation/cloudkit/ckshare.md | Read |

**Found by search, not read** (page-reading budget ran out). Nothing in this file should be treated as confirmed by these:

| Page | Address |
|---|---|
| Snap: Snap Map privacy | https://values.snap.com/privacy/privacy-by-product/snap-map |
| NBC News: Instagram Map concerns | https://www.nbcnews.com/tech/tech-news/instagram-maps-feature-raises-privacy-concerns-some-users-rcna223706 |
| Apple: Find My and Privacy | https://www.apple.com/legal/privacy/data/en/find-my/ |
| Apple: Personal Safety User Guide page | https://support.apple.com/guide/personal-safety/ips05ede4573/web |
| CrossedPaths blog: Crossi comparison | https://www.crossedpaths.ai/blog/crossi-vs-crossedpaths |
| Crossi design breakdown | https://screensdesign.com/showcase/crossi-crossed-paths-before |
| Location Privacy via Private Proximity Testing (paper) | https://www.ndss-symposium.org/wp-content/uploads/2017/09/nara.pdf |
| Unique in the Crowd (mobility study) | https://pmc.ncbi.nlm.nih.gov/articles/PMC3607247 |
| FTC: No, hashing still doesn't make your data anonymous | https://ftc.gov/policy/advocacy-research/tech-at-ftc/2024/07/no-hashing-still-doesnt-make-your-data-anonymous |
| NNEDV: considerations for app developers | https://www.techsafety.org/considerations-app-developers |
| eSafety: preventing coercive control guide, Nov 2026 | https://www.esafety.gov.au/sites/default/files/2026-11/safety-by-design-guide-preventing-coercive-control.pdf |
| FTC: complying with the TAKE IT DOWN Act | https://www.ftc.gov/business-guidance/resources/complying-take-it-down-act |
| Ofcom: small services and the Online Safety Act | https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/helping-small-services-navigate-the-online-safety-act |
| Ofcom: draft guidance on raising the age for accounts to 16 | https://www.ofcom.org.uk/siteassets/resources/documents/consultations/category-3-4-weeks/consultation-guidance-for-social-media-services-on-new-duties-to-raise-the-age-for-accounts-to-16/guidance-on-self-assessment-notification-and-other-duties.pdf |
