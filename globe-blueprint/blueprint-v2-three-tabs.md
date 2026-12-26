# Travel globe app blueprint

## At a glance

The app is a colourful iPhone travel record: add the places you have been, watch your countries and US states fill in, and stick each new country into your own passport.

**The first version we recommend:** the coloured globe, adding by typing or by a pin, the Places list with dates, and the passport with stickers you peel and place. No account, server or social feature is needed.

**What changed since yesterday's plan**

- You now add places yourself. The photo scan is no longer the starting point, and a city is the smallest place we track.
- We now recommend drawing our own globe instead of using Mapbox. Streets then open as a second step, not in one unbroken zoom.
- The year wheel, the poster and dragging the plus onto the globe move to the first updates.

**What we need from you first**

1. Which Mac and iPhone you have.
2. Whether streets as a second step is acceptable.
3. A start on Apple's developer membership ($99 a year), which can take a day or several weeks.

**What the first proof must show on a real iPhone:** a fully coloured globe turns smoothly, stays cool for 10 minutes and looks good to you up close. The sticker must follow your finger as it peels.

## What you need before building starts

A suitable Mac and an iPhone hold up the start. Apple's membership can run alongside.

| Item | Detail | Cost | Time |
|---|---|---|---|
| Mac | Apple chip (M1 or later) and macOS 26.6 or later. Xcode 27, Apple's app-building program, does not run on Intel Macs | None if you own one; prices not researched | 1 day to confirm |
| iPhone | A recent one, plus an old one such as an iPhone 11 if you can borrow it | None if owned | 1 day |
| Apple Developer Program | Needed for test releases and the App Store | $99 a year | 1 to 3 days hoped for, allow 6 weeks (estimate) |
| Free Apple Account | Runs early builds on your own phone, reinstalled every 7 days | $0 | Same day |

**Only you can do these**, and we cannot do them for you:

- Enrol, prove your identity with photo ID, and pay.
- Accept Apple's agreements and make the legal declarations in your account.
- If you charge money, sign the Paid Apps Agreement and type in your bank and tax details yourself. Never give those to a coding agent.
- Press Submit and Release.

## What goes in the first version

You said everything we sent should be built. We recommend that too, but over a few releases, so the hardest parts do not delay the first.

| Feature | When | Why |
|---|---|---|
| First launch: home, tap your countries, tap your states | First version | Fills the map in about two minutes |
| Coloured globe, three counts, city pins | First version | The heart of the app |
| Add by typing, or with a fixed pin while the globe moves under it | First version | Covers "write in places" and "put a pin" |
| Places list with map tiles, dates, edit, remove, undo | First version | The only place to fix mistakes |
| Passport, vinyl stickers, stick it in yourself, states sticker map | First version | What sets the app apart. If the full peel fails its test, we start with a simple corner fold |
| See streets, from a city | First version, simple form | You asked about buildings. It still needs a screen drawn |
| Settings, credits, backup file | First version | Needed, but not drawn yet |
| Year wheel and poster | First update | They need dated places and a finished globe |
| Dragging the plus off as a pin; colour spreading from it | First or second update | Among the hardest parts. The spreading colour may not be possible as drawn |
| iCloud sync, Home Screen widgets | An update | Sync rules are hard to change once live |
| Finding places in your photos | After the first update, if you still want it | Only the offer card is designed. We leave it out until the feature exists |
| Social features | Once the personal app has proved itself | You agreed to none at the start. They bring consent, reporting and blocking duties |
| Restaurants, ratings, recap video, night city, no-tabs layout | Dropped | No longer in the design, or reversed by you |

You can overrule this. Moving the wheel or the draggable pin into the first version means a later launch.

## Build order

Each stage must prove its point before the next starts. We have no sound basis for timing stages 1 to 6 yet, so we will estimate after stage 1.

1. **Set up and prove the two risky parts.** Build only the globe and one peeling sticker, on your iPhone. *Proves:* the pass marks below.
2. **Data and artwork machinery.** Prepare borders, cities, counting rules, storage, map tiles and plain stickers for every country. *Proves:* the counts are always right, and no tile or sticker looks broken.
3. **Map and adding.** Build first launch, typing, the fixed pin, dates and undo. *Proves:* a new person fills their map in about two minutes, in flight mode.
4. **Places.** Build the list, the opening tiles, search and editing. *Proves:* it scrolls smoothly with 80 countries, and every tab shows the same numbers.
5. **Passport.** Build the booklet, all stickers, the peel with touch feedback and sound, and the states page. *Proves:* you want to do it again.
6. **Finish.** Add settings, backup, the age check, accessibility and other iPhone sizes. *Proves:* the app is complete, and a trial upload passes Apple's checks.
7. **TestFlight** (Apple's service for test releases). You test for a week, then 10 to 20 people for 2 to 3 weeks. *Proves:* strangers can use it without help, with no known crash.
8. **App Store release.** Submit, then release by hand on a chosen day. *Proves:* Apple accepts it.
9. **First update.** Fix what people report, then add the year wheel and poster.

From a finished app to release, the research estimates 6 to 8 weeks, if your membership is active.

**Pass marks for stage 1** (our proposals)

| Question | Pass mark |
|---|---|
| Is the globe smooth? | No visible stutter on the oldest iPhone we support, with 300 pins and the glass tab bar |
| Does it stay cool? | No heat warning after 10 minutes of spinning |
| Is it sharp enough? | You accept France, Japan, the Maldives and Illinois up close |
| Does the peel feel real? | It follows your finger with no lag, including when you let go halfway |
| Do streets feel right? | The move looks deliberate and never flashes blank |

We also spend half a day testing Apple's own satellite globe with coloured countries, as a second fallback.

## The technology

The app is a native iPhone app, built mostly with free Apple tools, that keeps your travels on the phone.

| Part | Use | Cost or licence | Risk |
|---|---|---|---|
| Screens | SwiftUI (Apple's screen toolkit), Xcode 27, iOS 26 or later | Free | Low |
| Globe | RealityKit (Apple's 3D toolkit) with our own drawing code | Free | High until tested |
| Earth picture | NASA Blue Marble | Free, with credit | Medium: soft up close |
| Streets | Apple's maps | No extra cost expected | Low |
| Country and state shapes | Natural Earth, built into the app | Public domain | Disputed borders |
| City names | GeoNames, built in: about 50,000 places of over 5,000 people | Free, credit required | The count is from an old copy |
| Finding a pin's country | turf-swift, plus our own search | Free, open licence | Low; coasts need care |
| Storage | SwiftData (Apple's on-phone database) | Free | Low now, medium with sync |
| Peel, shine, touch feedback, sound | Our own, with ideas from Sticker Forge and ShaderKit | Free, open licence | High until tested |
| Page turning | Apple's built-in page curl | Free | Medium |

We choose iOS 26 because the glass controls start there. Apple counted 79% of iPhones on it in June 2026.

### Why we no longer recommend Mapbox

We told you "Mapbox" twice, yesterday and today. Its terms, and your simpler design, changed our answer.

- **Terms.** By default, Mapbox bars saving or exporting its map content, and limits its use in images and video. That clashes with the poster and saved map tiles. We read extracts of the terms, not the full text.
- **Privacy.** Mapbox collects usage data unless a person opts out.
- **Look and signal.** Its logo must sit on the main screen, and a first launch with no signal would probably show no Earth.
- **Fit.** The night city and photo pins that made Mapbox the best choice are gone.

**What you give up.** You asked about seeing buildings, and we said Mapbox can show them. Our globe stops at about country size, with no single pinch from space to street. "See streets" then fades to Apple's map, which needs a signal. Apple lists only 40 places with its most detailed 3D cities.

Our own globe is also less proven, and its Earth picture turns soft up close. It is more work too. For yesterday's harder design, the research estimated 8 to 14 weeks for the map alone with Mapbox, and 16 to 28 with our own globe. We have no new estimate.

**The fallback is Mapbox**, if our globe fails its pass marks. Even then, we would draw the poster, tiles and stickers from our own shapes. You can overrule us by saying "use Mapbox", which brings the unbroken zoom with its logo, data collection and terms.

## The data and the rules

The counts depend on a few rules, and three of them need your word.

**Yours to decide**

- **What counts as a country.** We suggest 197: the 193 United Nations members plus Vatican City, Palestine, Taiwan and Kosovo.
- **Territories and disputed land.** We suggest that places such as Bermuda, Puerto Rico and Western Sahara fill only their own shape. They get a separate "territories" line, not yet designed, and do not add to the country count.
- **Borders.** We suggest drawing them as they are in practice and marking disputed ones with a dashed edge, everywhere in the app. The current drawings colour most of Western Sahara as Morocco, which needs fixing.

**Ours, unless you object**

- A country counts once you add it, or a state or city in it. Home counts too. Repeat visits do not add to the counts.
- There are 50 states. Washington, DC fills with colour but is not counted as a state.
- People who have not added the United States see no states count, states step or states page.
- Each country belongs to one continent, on a fixed list. Antarctica can be added and counts as a continent, not a country. It still needs a colour and a sticker.
- A date is a year, with a month if you know it. Places sorts by the latest visit, and the year wheel will use the first.
- Removing the last city keeps the country. Removing a country removes its cities and sticker, with Undo.

Changing the country list after launch would change people's totals, so we settle it first.

## Artwork and content still to make

Stickers are the largest job left outside the code.

| Item | Have | Still needed |
|---|---|---|
| Drawn country stickers | 20 | About 177 more, if all 197 get one |
| Plain stickers (country shape and name) | 2 | One method that works for every country |
| Drawn stickers for US states | None | 50 more, only if you want them. The design uses coloured state shapes with letter codes |
| Map tile views | 20 | About 177, made by rule and fixed by hand |
| "Often visited" lists | A US estimate | One for each home country or region |
| Sounds and touch patterns | Described in words | 10 to 15 recordings, and patterns tuned on a phone |
| Icon, name, store pictures and text | None | All of it, using invented travel data |
| Undrawn screens | None | Settings, streets, territories, errors and empty states |

**Ways to get the stickers made**

1. **20 drawn, plain for the rest (the plan assumes this).** No art bill is expected, and more drawn ones can arrive in updates.
2. **All made by AI and drawing scripts in the current style.** The main cost is checking each one. A lawyer should confirm the rights.
3. **A hired illustrator.** We have not researched prices. The contract must give you the rights.

Keep a record of who or what made each sticker. Avoid modern buildings, logos and official emblems.

## How the code gets written

An AI coding agent on your Mac writes and tests the code, and you judge how it feels. You asked for Opus agents at high effort, so we assume the same here.

- **Tools.** Start with Apple's own connection between Xcode and coding agents. It can build the app, run it on a pretend iPhone on the Mac, and take screenshots.
- **Skills** (instruction packs for the agent). Start with Apple's Xcode skills, SwiftUI Pro and an App Store review checklist. Read each one before installing it.
- **What an agent cannot judge.** The feel of the peel, touch feedback, heat, smoothness and beauty need a real phone and a person.
- **How you check progress.** Each stage ends with a build on your phone and a short list to try. Your yes opens the next stage.

## The App Store path

The slowest step may be Apple confirming your membership, so start it first. This is not legal advice, and items marked (lawyer) or (accountant) need checking by one.

| Step | Who | Rough time (estimates) | Cost |
|---|---|---|---|
| Enrol, as an individual or a company (accountant) | You | 1 to 3 days, allow 6 weeks | $99 a year |
| Search names, then reserve one | We search, you choose | 2 to 3 days | $0 |
| Privacy policy (lawyer), support page, credits | We draft, you approve | 2 to 4 days | Small hosting cost |
| Check age laws, sticker rights, borders and EU status (lawyer) | You | 1 to 2 weeks | Not researched |
| Age check, trial upload | We build, you authorise | 2 to 3 days | $0 |
| Test releases | You invite, we fix | 3 to 4 weeks | $0 |
| Ask Apple to feature the app | We draft, you send | 8 to 12 weeks before release, 3 at the latest | $0 |
| Icon, screenshots, text and legal declarations | We draft, you approve | 1 to 2 weeks | $0 |
| Submit and release | You | 1 to 2 days, or 2 weeks after a rejection | $0 |

**Dates that matter**

- **1 January 2027:** California's app age law starts. Texas already applies its own. We found no exemption for simple apps, so we add a check that stores nothing (lawyer).
- **12 January 2027:** every app must have answered Apple's new age questions. We answer them at first submission.
- **April 2027:** uploads must be built with the iOS 27 tools. Apps like ours will also need screenshots for the folding iPhone Duo.
- **6 May and 1 July 2027:** the Utah and Louisiana age laws start.

**Likeliest review problems**

- **Unfinished parts.** Apple says over 40% of unresolved issues fall here. Every sticker and button must be finished.
- **Looking like other trackers.** Dozens exist, so our pictures lead with the passport and the peel. Delaying the year wheel weakens this a little.
- **Artwork rights.** We use original art only.
- **A wrong privacy label.** We expect "Data Not Collected", because no advertising, analytics or Mapbox code is inside. We check the final app before declaring it.

**Credits.** The app must credit NASA, GeoNames and the open-source code it uses.

## Costs

With our own globe, the map costs nothing at any size.

| Monthly users | Our own globe | Mapbox fallback |
|---|---|---|
| 10,000 | $99 a year | $99 a year |
| 50,000 | $99 a year | Plus about $100 a month |
| 100,000 | $99 a year | Plus $300 a month |

Optional: a trademark costs $350 for each class of goods. Not priced: a Mac, test phones, a lawyer, an accountant, an illustrator, web hosting and running the coding agent. If you charge, Apple keeps 15% if you join its small business programme, or 30% otherwise.

## Aiming for an Apple award

Nobody can promise an award, but the plan gives the app a fair chance. We found no application form for the Apple Design Awards, and no explanation of how Apple chooses.

- Small apps do win. The 2026 winners include a moon tracker and a tiny daily-wisdom app.
- Our closest categories are Delight and Fun, and Visuals and Graphics.
- Being featured on the App Store is the realistic first goal, and that does have a form.
- The plan serves this aim with one superb moment (the peel), good accessibility and later translations.

June 2027 is a long shot. Late 2027 (the App Store Awards) and June 2028 (the Design Awards) are more sensible targets.

## Decisions for you

The first two hold up stage 1, the third starts the longest wait, and the next two hold up stage 2.

1. **Which Mac and iPhone do you have?** If you own a Mac with an Apple chip, you spend nothing more. Otherwise you would buy or rent one, and we would price both first.
2. **Is streets as a second step acceptable?** We recommend yes. The other choice is Mapbox, on the terms above.
3. **Will you enrol as an individual or a company?** Both cost $99 a year. We recommend individual, which shows your legal name as the seller. A company shows its own name, but adds 2 to 6 weeks and unpriced state fees. We advised one yesterday because of photos and sharing.
4. **Do you agree with the first version above?** We recommend yes.
5. **Do you accept the 197 countries, the separate territories and the dashed borders?** We recommend yes. Any choice may upset someone.
6. **How should we make the remaining stickers?** The plan assumes 20 drawn and the rest plain, at no expected art cost. Do you also want drawn stickers for the 50 states?
7. **Free or paid?** The plan assumes free, with no purchases and no income.
   - The alternative is one permanent unlock at about $4.99 to $9.99. It needs bank and tax forms, and may make your address public in the EU.
   - Decide before launch. Adding purchases later can trigger parental consent rules in Utah (lawyer).
8. **Which countries do we launch in?** We recommend everywhere except mainland China and India, which have their own map rules.
9. **Will you pay for a short legal review?** We recommend it. We have no price yet.
10. **What is the app called?** Avoid "Globe", which a close rival uses. We can bring a shortlist.

**Settled for now** (tell us if you disagree)

- iPhone only, on iOS 26 or later. Screens must resize for the folding iPhone Duo.
- Dark backgrounds with six bright continent colours. A light version is not drawn.
- A backup file you can save and restore comes first, and iCloud sync later.
- Home sits first in Places until you add dates. There is no clock button until the year wheel ships.

**Decided by you**

- A simple, fun app that counts the countries, states and places you add.
- Our own passport, the "Real vinyl" stickers and a sticker map for states.
- Map tiles in Places, pointed pins and no "Map" title.
- Tabs at the bottom. The three names were our choice, so you can still change them.
- No social features at the start, and the engine choice left to us.

## Risks and what we could not verify

Nothing in this plan has run on a phone. The largest risk is that our own globe looks soft or runs hot, which is why it comes first.

- **The peel** depends on feel, and its motion has never been tried.
- **Membership delays.** Some developers report waits of one to nine weeks.
- **Apple's maps** should cost nothing extra, but the only statement we found is from January 2020.
- **Losing data.** Until sync ships, a lost phone with no saved backup file may mean a lost record.
- **Age laws** are still changing, and we read summaries, not the laws themselves.
- **Tiny and long countries** may look poor. Only 20 tiles and 2 plain stickers have been tried.

## Sources

All were read on 24 or 25 December 2026, many as extracts or stored copies.

- **Globe and maps:** Mapbox pricing, iOS guides, Product Terms (20 October 2026) and privacy FAQ. Apple documentation on RealityKit and MapKit, iOS 27 feature availability, and Apple forum threads on MapKit cost and the globe. NASA Blue Marble Next Generation.
- **Shapes and cities:** Natural Earth terms and disputed boundaries policy. GeoNames export page, and an older copy of its readme.
- **Building:** Apple's pages on Xcode 27, outside agents, Simulator limits, SwiftData sync, iOS usage (7 June 2026) and iPhone Duo. Project pages for Sticker Forge, ShaderKit, turf-swift, SwiftUI Pro and the 3 Paws App Store Review skill.
- **App Store:** Apple's pages on enrolment, membership types, TestFlight, App Review, privacy details, age ratings, screenshots, submissions, the Small Business Program, age assurance, featuring and the 2026 Design Awards. App Review Guidelines (16 October 2026). Apple forum thread on enrolment delays.
- **Law, borders and names:** Wiley, Kelley Drye, the Future of Privacy Forum and Security Boulevard on age laws. Zhong Lun on Chinese map rules. Survey of India guidelines. US trademark office fees. App Store listing for "Globe - Map where you've been".
- **Design:** our inventory of the 70 current screens (25 December 2026).
