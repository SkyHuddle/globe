# Travel globe app blueprint

## At a glance

The app is a colourful iPhone travel record: add the places you have been, watch your countries and US states fill in, and stick each new country into your own passport.

**The first version we recommend:** the coloured globe, adding by typing or by a pin, and Places with dates. It also has the passport with stickers you peel and place, your photo behind each sticker, and pictures to share. It needs no account or server.

**What changed since the last plan**

- Sticker photos, share pictures (in place of the poster), large text, and regions for Canada and Australia join the first version.
- iCloud sync, the year wheel, widgets and photo search come in updates. Some screens and store pictures show them too early, so we list the fixes.
- A price page is drawn, but nothing is decided. The plan assumes nothing is paid until you choose.

**What we need from you first**

1. Which Mac and iPhone you have.
2. Whether streets as a second step is acceptable.
3. A start on Apple's developer membership ($99 a year), which can take a day or several weeks.
4. A yes or no to the first version.

**What the first proof must show on a real iPhone:** a fully coloured globe turns smoothly, stays cool for 10 minutes and looks good to you up close. The sticker must follow your finger as it peels.

## What you need before building starts

A suitable Mac and an iPhone hold up the start. Apple's membership can run alongside.

| Item | Detail | Cost | Time |
|---|---|---|---|
| Mac | Apple chip (M1 or later) and macOS 26.6 or later. Xcode 27, Apple's app-building program, does not run on Intel Macs | None if you own one; prices not researched | 1 day to confirm |
| iPhone | A recent one, plus an old one such as an iPhone 11 if you can borrow it. A free Apple Account runs early builds, reinstalled every 7 days | None if owned | 1 day |
| Apple Developer Program | Needed for test releases and the App Store | $99 a year | 1 to 3 days hoped for, allow 6 weeks (estimate) |

**Only you can do these**, and we cannot do them for you:

- Enrol, prove your identity with photo ID, and pay.
- Accept Apple's agreements and make the legal declarations in your account.
- Press Submit and Release.
- **If you sell:** sign the Paid Apps Agreement and type in your bank and tax details, before we can test purchases on Apple's servers. Allow an hour (estimate), and never give these details to a coding agent.
- **If you sell:** join Apple's Small Business Program, whose lower fee can take up to two months to start (estimate). Also choose the contact details EU customers may see.

## What goes in the first version

We recommend building nearly everything drawn, but over a few releases, so the hardest parts do not hold up the first.

| Feature | When | Why |
|---|---|---|
| First launch, coloured globe, three counts, numbered markers that split into pins | First version | The heart of the app, filled in about two minutes |
| Add by typing, or with a fixed pin while the globe moves under it | First version | You asked for both |
| Places list with map tiles, dates, edit, remove, undo | First version | Where mistakes get fixed |
| Passport, world map, vinyl stickers you stick in, states map | First version | What sets the app apart. If the peel fails, we start with a corner fold |
| One photo behind each sticker | First version | You really like it, and it needs no photo permission |
| Share pictures: all time, one year, one sticker, sticker with photo | First version | They do not need the year wheel |
| Regions for Canada and Australia | First version | Little code, more map checking. First to go if time runs short |
| Large text and stronger contrast | First version | Slow to add to every screen later |
| Settings, credits, full backup and restore | First version | Needed. Credits and restore are not drawn |
| See streets, from a city | First version, simple form | You asked about buildings. Still not drawn |
| Price page and extras | First version, only if you charge | Adding a first purchase later can trigger parental consent rules |
| iCloud sync (a private copy in each person's own iCloud) | First update | Hard to get right, and its data layout is permanent |
| Year wheel, clock button, "Share this year", December's "Your year" | First update | Needs dated places and a finished globe |
| Finding places in your photos | Second update | Now drawn, but the largest new part |
| Home Screen and Lock Screen widgets | Second update | Medium effort, and safe to add later |
| More cover colours, the "years" share picture | An update | Covers exist only as small drawings |
| Dragging the plus off as a pin; colour spreading from it | A later update | Hard, and the spread may not be possible |
| Seven-second year clip | Later, if wanted | Large effort for its value |
| Social features | Once the app has proved itself | They bring consent and reporting duties |
| Places on cream paper, "Want to go", a sticker on the globe | Dropped for now | You did not pick them |
| Restaurants, ratings, night city, no-tabs layout | Dropped | No longer in the design |

You can overrule this, but a bigger first version means a later launch. The research puts photo search and iCloud sync among the hardest new parts, and rates widgets and the year wheel as medium. We will put weeks on each after stage 1.

## Build order

Each stage must prove its point before the next starts. We have no sound basis for timing stages 1 to 6 until stage 1 is done.

1. **Prove the two risky parts.** Build only the globe and one peeling sticker, on your iPhone. *Proves:* the pass marks below.
2. **Data and artwork machinery.** Prepare borders, cities, counting rules, storage, map tiles and plain stickers. *Proves:* the counts are right, and no tile or sticker looks broken.
3. **Map and adding.** Build first launch, numbered markers, typing, the fixed pin, dates and undo. *Proves:* a new person fills their map in about two minutes, in flight mode.
4. **Places.** Build the list, opening tiles, regions, search and editing. *Proves:* it scrolls smoothly with 80 countries, and every tab agrees.
5. **Passport.** Build the booklet, stickers, peel, sound, states page and sticker photos. *Proves:* you want to do it again, even with 100 photos stored.
6. **Sharing and finish.** Add share pictures, Settings, backup, the age check, other iPhone sizes, and the price page if you chose one. *Proves:* a backup restores everything on a second phone, and a trial upload passes Apple's checks.
7. **TestFlight** (Apple's service for test releases). You test for a week, then 10 to 20 people for 2 to 3 weeks. *Proves:* strangers can use it without help, with no known crash.
8. **App Store release.** Submit, then release by hand on a chosen day. *Proves:* Apple accepts it.
9. **First update.** Fix what people report, then add iCloud sync and the year wheel. *Proves:* two phones agree after both were changed offline.
10. **Second update.** Add widgets and photo search. *Proves:* searching 20,000 or more photos does not overheat the phone.

Large text and contrast go into every screen from stage 3. From a finished app to release, the research estimates 6 to 8 weeks, if your membership is active.

**Pass marks for stage 1** (our proposals)

| Question | Pass mark |
|---|---|
| Is the globe smooth? | No visible stutter on the oldest iPhone we support, with 300 pins and the glass tab bar |
| Does it stay cool? | No heat warning after 10 minutes of spinning |
| Is it sharp enough? | You accept France, Japan, the Maldives and Illinois up close |
| Does the peel feel real? | It follows your finger with no lag, including when you let go halfway |
| Do streets feel right? | The move looks deliberate and never flashes blank |

We also spend half a day testing Apple's own satellite globe, as a second fallback.

## The technology

The app is a native iPhone app that keeps your travels on the phone. Every part below is free to use.

| Part | Use | Risk |
|---|---|---|
| Screens | SwiftUI (Apple's screen toolkit), Xcode 27, iOS 26 or later | Low |
| Globe | RealityKit (Apple's 3D toolkit) with our own drawing code | High until tested |
| Earth picture, and streets | NASA Blue Marble, and Apple's maps | Medium: Earth is soft up close |
| Country and region shapes | Natural Earth, public domain | Disputed borders, small islands |
| City names, and finding a pin's country | GeoNames (about 50,000 places, by an old copy) and turf-swift | Low; coasts need care |
| Storage | SwiftData (Apple's on-phone database) | Low now, medium with sync |
| Peel, shine, touch, sound | Our own, with ideas from Sticker Forge and ShaderKit. Pages turn with Apple's page curl | High until tested |
| Photo behind a sticker | Apple's picker, which hands over only the photo a person taps | Low now, medium with sync |
| Share pictures | Apple's drawing tools and share sheet | Medium: neat sticker packing |
| Purchase, if you charge | StoreKit (Apple's payment tool) | Medium |
| Widgets, later | WidgetKit, with ready-made pictures, not a live globe | Medium |
| Photo search, later | Apple's photo library, with permission | Medium, large effort |

We choose iOS 26 because the glass controls start there. Apple counted 79% of iPhones on it in June 2026.

### Our own globe or Mapbox

We recommend drawing our own globe, with Mapbox (a paid map service) as the fallback. By default, Mapbox bars exporting its maps, which clashes with share pictures (we read extracts of the terms). It also puts its logo on the main screen, and collects usage data unless a person opts out.

**What you give up.** You asked about seeing buildings. Our globe stops at about country size, so there is no single pinch from space to street. "See streets" then fades to Apple's map, which needs a signal.

Our globe is also more work and less proven. Saying "use Mapbox" overrules us and brings the unbroken zoom, with its logo, data collection and terms.

## The data and the rules

The counts depend on a few rules, and three of them need your word.

**Yours to decide**

- **What counts as a country.** We suggest 197: the 193 United Nations members plus Vatican City, Palestine, Taiwan and Kosovo.
- **Territories.** We suggest that places such as Bermuda and Puerto Rico fill only their own shape. They get a separate "territories" line, outside the country count.
- **Borders.** We suggest drawing them as they are in practice and marking disputed ones with a dashed edge, everywhere. Western Sahara becomes its own shape.

**Ours, unless you object**

- A country counts once you add it, or a region or city in it. Home counts too, and repeat visits add nothing.
- There are 50 US states. Washington, DC fills with colour but is not counted.
- Canada has 13 provinces and territories, and Australia 8 states and territories. They fill from your cities, only in Places, with no fourth count.
- People who have not added the United States see no states count, states step or states page.
- Each country belongs to one continent, on a fixed list. Antarctica is a continent, not a country, and still needs a colour and a sticker.
- A date is a year, with a month if you know it. Places sorts by the latest visit, and the year wheel uses the first. A one-year picture counts every country visited that year except home.
- Removing the last city keeps the country. Removing a country removes its cities, sticker and photo, with Undo.
- The app keeps its own smaller copy of a sticker photo, without location details.
- The backup is one file with all places, dates, home, stickers and photos.
- If you charge, a refund locks the extras but deletes nothing.

**Hard or impossible to change after launch**

- The country list and region counts, because people's totals would change.
- The storage layout once iCloud is on, because fields can then only be added. We design for this now and switch sync on only after tests on two phones.
- Where the database is kept, because moving it can make a person's record look empty.
- The backup format, because old files must always open.
- Any "free for good" promise, the purchase's internal identifier, and Family Sharing once it is on.

## Artwork and content still to make

Stickers are the largest job left outside the code.

| Item | Have | Still needed |
|---|---|---|
| Drawn stickers | 20 countries | About 177 more countries, and 50 US states if you want them |
| Plain stickers (country shape and name) | 2 | One method for every country, with a back and a peel corner |
| Map tile views | 20, framed by a formula | A check of about 177 |
| Region shapes | 51 US, 13 Canada, 8 Australia, as drawings | A clean set from Natural Earth |
| Cover colours | Cobalt, plus small drawings of wine and forest | Full covers, if we offer them |
| Widget pictures | 5 designs, dark and light | Tinted and empty versions |
| Share pictures | All kinds designed, 5 friendly sentences | Layouts for 1 to 40 or more stickers, more sentences |
| Store pictures | 6 designed at the large size | Real captures in large and medium sizes, with invented travel data |
| "Often visited" lists | A US estimate | One for each home country or region |
| Sounds and touch patterns | Described in words | 10 to 15 recordings, and patterns tuned on a phone |
| Icon, name, store text | None | All of it |

**Ways to get the stickers made**

1. **20 drawn, plain for the rest (the plan assumes this).** No art bill is expected, and more can arrive in updates.
2. **All made by AI and drawing scripts.** The main cost is checking each one. A lawyer should confirm the rights.
3. **A hired illustrator.** Prices are not researched. The contract must give you the rights.

Keep a record of who or what made each sticker. Avoid modern buildings, logos and official emblems.

## Design fixes the plan depends on

Some new screens disagree with each other or with the first version, and need settling before we build them.

| Conflict | Suggested fix |
|---|---|
| Photo search promises "We never copy or upload a photo", but a sticker photo is a copy kept in the app and later in iCloud | Limit the promise to searching, and say on the sticker that the app keeps a copy |
| "Save a copy" holds only city, state, country and year, too little to restore from | Make the full backup file and draw a restore screen |
| Three screens promise iCloud, and most Map screens show the clock button | Remove both until they ship |
| Store picture 4 shows colour spreading, and picture 6 the year wheel | Retake 4 with the finished colour. Hold 6 back until the wheel ships |
| Western Sahara is still coloured as Morocco | Give it a dashed shape, and explain disputed land in Settings |
| Territories are only mentioned in Settings, and one screen shows "0 states" | Draw the territories line. Hide the states count for people without the US |
| Settings promises the country list "will not change under you" | Print it only once you confirm the list |
| Holding a sticker opens a menu on one screen and lifts it on another | Hold and drag moves it; hold still opens the menu |
| One photo idea ticks countries at once, against "Nothing is added until you say so" | Offer photo search only after first launch |
| If you charge: photo buttons lack the "Extra" label, no screen picks a cover, and "Your 2026 is ready" leads to a price | Add both, and keep that December picture free |

Still to draw: streets, restore, credits, changing home, adding your name, a state's own card, and errors.

## How the code gets written

An AI coding agent on your Mac writes and tests the code, and you judge how it feels. You asked for Opus agents at high effort, so we assume the same here.

- **Tools.** Start with Apple's own connection between Xcode and coding agents. Add Apple's Xcode skills (instruction packs), SwiftUI Pro and an App Store review checklist, reading each before installing it.
- **How you check progress.** Each stage ends with a build on your phone and a short list to try. The peel, heat and beauty need a real phone and a person. Your yes opens the next stage.

## The App Store path

The slowest step may be Apple confirming your membership, so start it first. This is not legal or tax advice, and items marked (lawyer) or (accountant) need checking by one.

| Step | Who | Rough time (estimates) |
|---|---|---|
| Enrol, as an individual or a company (accountant) | You | 1 to 3 days, allow 6 weeks |
| Choose a name, then reserve it | We search, you choose | 2 to 3 days |
| If you sell: agreement, bank, tax forms (accountant), lower-fee programme, and the purchase's price and permanent identifier | You | 1 hour, then up to 2 months for the lower fee |
| Declare your EU trader status (lawyer) | You | Before submission |
| Privacy policy (lawyer) covering photo copies and any purchase, support page, credits | We draft, you approve | 2 to 4 days |
| Check age laws, sticker rights and borders (lawyer) | You | 1 to 2 weeks |
| Age check and trial upload, then test releases | We build, you authorise and invite | 2 to 3 days, then 3 to 4 weeks |
| Ask Apple to feature the app | We draft, you send | 8 to 12 weeks before release, 3 at the latest |
| Icon, store pictures, text and legal declarations | We draft, you approve | 1 to 2 weeks |
| Submit, with any purchase alongside, then release | You | 1 to 2 days, or 2 weeks after a rejection |

**Dates that matter**

- **Now:** the Texas age law applies, and an appeal continues.
- **1 January 2027:** California's law starts. We found no exemption for simple apps, so we add a check that stores nothing (lawyer).
- **12 January 2027:** Apple's new age questions become compulsory. We answer them at first submission.
- **April 2027:** uploads must be built with the iOS 27 tools. Apps like ours will also need extra pictures for the folding iPhone Duo.
- **6 May and 1 July 2027:** the Utah and Louisiana laws start.

**Likeliest review problems**

- **Unfinished parts.** Apple says over 40% of unresolved issues fall here.
- **Artwork rights.** We use original art only.
- **Looking like other trackers.** Dozens exist, so we suggest the sticker and peel pictures come first in the store, ahead of the globe.
- **Store pictures that do not match.** They must show the released app, label any paid extra and show no price.
- **A wrong privacy label.** We expect "Data Not Collected", even with iCloud and a purchase. That is our reading of Apple's rules, so we check the final app first.
- **A purchase the reviewer cannot find.** Our notes to Apple would say where it is.
- **Photo access, when search ships.** It must be optional and free, because Apple bars paid features that depend on it. The sticker photo needs no permission.

The app must credit NASA, GeoNames and its open-source code.

## Costs

With our own globe, the only fixed bill we know of is Apple's $99 a year.

| Item | Cost |
|---|---|
| Map, storage and sync | None. People use their own iCloud space |
| Mapbox fallback | Free to 25,000 monthly users, about $100 a month at 50,000, $300 at 100,000 |
| Apple's share of sales, if you charge | 15% in the Small Business Program. Otherwise 30% in most countries and 26% in the EU |
| Trademark (optional) | $350 for each class of goods |

On a $9.99 US sale you would receive about $8.49 at 15%, or $6.99 at 30%, before income tax. Not priced: a Mac, test phones, a lawyer, an accountant, an illustrator, a P.O. box, hosting and the coding agent.

## Aiming for an Apple award

Nobody can promise an award, but the plan gives the app a fair chance. Small apps do win: the 2026 Apple Design Award winners include a moon tracker. We found no application form, and no explanation of how Apple chooses.

Our closest categories are Delight and Fun, and Visuals and Graphics. Being featured on the App Store is the realistic first goal, and it has a form. June 2027 is a long shot; late 2027 (the App Store Awards) and June 2028 (the Design Awards) are more sensible targets.

## Decisions for you

The first two hold up stage 1, the third starts the longest wait, and the next two hold up stage 2.

1. **Which Mac and iPhone do you have?** With an Apple chip Mac, you spend nothing more. Otherwise you would buy or rent one, and we would price both first.
2. **Is streets as a second step acceptable?** We recommend yes. The other choice is Mapbox, on the terms above.
3. **Will you enrol as an individual or a company?** Both cost $99 a year. We recommend individual, which shows your legal name as the seller. A company shows its own name, but adds 2 to 6 weeks and unpriced state fees.
4. **Do you agree with the first version above?** We recommend yes. You would wait for iCloud sync, the year wheel, widgets and photo search.
5. **Do you accept the 197 countries, the separate territories and the dashed borders?** We recommend yes. Any choice may upset someone.
6. **Is anything paid?** The options are below. We need your answer before stage 6, or sooner if you lean towards selling.
7. **How should we make the remaining stickers?** The plan assumes 20 drawn and the rest plain, at no expected art cost. Do you also want drawn stickers for the 50 states?
8. **Which countries do we launch in?** We recommend everywhere except mainland China and India, which have their own map rules.
9. **Will you pay for a short legal review?** We recommend it, and selling makes it more pressing. We have no price yet.
10. **What is the app called?** The facts we have are below.

### The price options

The plan assumes nothing is paid until you choose. The $9.99 on the drawn page is a placeholder. For comparison, the rival "been" charges $19.99 a year.

| Option | What people pay for | What it commits you to |
|---|---|---|
| Nothing paid | Nothing | No income, and no bank or tax forms. A stronger case for not being an EU trader |
| The proposal as drawn | $9.99 once for widgets, one-year pictures, sticker photos and two cover colours | The owner-only forms. Widgets and covers join the first version, or stay off the page |
| Sticker photos free, or just the first one | One payment for the rest: one-year pictures and covers now, widgets later | The same forms, and covers join the first version. The part you like most reaches everyone, but there is less to sell |

Before you choose:

- **Selling later is harder.** In Texas, a new purchase is a "significant change" that brings notice and parental consent for minors. From 6 May 2027, Utah adds the same for an app that had none (lawyer).
- **Contact details.** Selling points towards "trader" status in the EU (lawyer). Your address or P.O. box, phone number and email address would then be public there, unless you leave the EU out.
- **What stays free.** Apple's rules keep photo search and iCloud off the paid list. The drawn page also promises the passport, every sticker and backup free for good (lawyer).
- **Finished extras only.** "Coming soon" on the page risks a rejection.
- **Family Sharing.** One purchase could cover up to five other family members, but once on it can never be turned off.

### What we know about names

You want a name in the spirit of Passport or Travel. The four you raised (Travelbook, Beento, BeenThere and Travel'd) are all in use. "BEEN" also became a registered US trademark for this kind of app on 25 August 2026.

We found no app with exactly these names on 25 December, but each has a weak spot:

- **Globebook:** Facebook has objected to "-book" names before.
- **Passport Book:** searches show ID photo apps first.
- **Went Places:** two small apps pair the same words.
- **Sticky Passport:** close to a US trademark for children's activity books.
- **Stickerport:** an invented word.

Avoid "Globe" alone, which a close rival uses. Only your Apple account can show whether a name is free.

### Already settled

**Settled for now** (tell us if you disagree)

- iPhone only, on iOS 26 or later. Screens must resize for the folding iPhone Duo.
- Dark backgrounds with six bright continent colours, and a violet Passport. No full light version is drawn.
- Home sits first in Places until you add dates.

**Decided by you**

- A simple, fun app that counts the countries, states and places you add.
- Our own passport, the "Real vinyl" stickers and a sticker map for states.
- One photo behind each sticker, openness to a price screen, and a new look that "feels pretty good".
- Map tiles in Places, pointed pins and no "Map" title.
- Tabs at the bottom. The three names were our choice, so you can still change them.
- No social features at the start, and the engine choice left to us.

## Risks and what we could not verify

No part of the app has been built or run on a phone. The largest risk is that our own globe looks soft or runs hot, which is why it comes first.

- **The peel** depends on feel, and its motion has never been tested.
- **Membership** can stall: some developers report waits of one to nine weeks.
- **Losing data.** Until sync ships, a lost phone with no saved backup file may mean a lost record, photos included.
- **Photo sync and storage.** We have not confirmed how Apple's tools send photos to iCloud. A rough, unchecked guess is 30 to 80 MB for 100 countries.
- **Photo search** may disappoint people who share only some photos, and it cannot tell a partner's photos apart in a shared library.
- **Age laws** are still changing, and we read summaries, not every word. In Texas, large new features may also need consent.
- **Apple's maps** should cost nothing extra, but the only statement we found is from January 2020.
- **Paid widgets.** We found no rule against them, and no clear approval from Apple.
- **Shapes.** Only 20 tiles and 2 plain stickers exist. We could not open the region map files.

## Sources

All were read between 24 and 26 December 2026, many as extracts or stored copies.

- **Globe, maps and shapes:** Mapbox pricing, guides, Product Terms (20 October 2026) and privacy FAQ. Apple on RealityKit and MapKit. NASA Blue Marble. Natural Earth. Government of Canada on provinces. GeoNames.
- **Building:** Apple on Xcode 27, coding agents, SwiftData, iOS usage (7 June 2026), iPhone Duo, photos, image drawing, widgets, purchases and Family Sharing. Apple's developer forums. Project pages for Sticker Forge, ShaderKit, turf-swift, SwiftUI Pro and the 3 Paws App Store Review skill.
- **App Store:** App Review Guidelines (16 October 2026). Apple on enrolment, TestFlight, privacy labels, age rules, store pictures, the Small Business Program, EU traders, featuring and the 2026 Design Awards. Extract of the Paid Apps Agreement (13 October 2026). Apple's August 2026 notice on EU fees.
- **Law and borders:** summaries of the Texas and Utah bills. Wiley, Kelley Drye, the Future of Privacy Forum, Security Boulevard, CalMatters and NBC DFW on age laws. Zhong Lun on Chinese map rules. Survey of India guidelines. US trademark office fees.
- **Names, rivals and design:** our name research (25 December 2026). App Store listings for "been" and "Globe - Map where you've been". Our reviews of the current 132 pictures and the earlier 70 screens, and the designers' price notes.
