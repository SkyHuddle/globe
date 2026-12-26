# Playful, colourful award winners, and what a small tracker needs to be noticed by Apple

Written 25 December 2026. I opened 56 pages (mostly Apple's own) and checked our own mockup colours. Pages were read through a summarising reader, some as copies saved in autumn 2026, so check quotes before publishing them. **[J]** means my judgement.

**The short answer.** Aim at **Delight and Fun**. Its last three app winners were made by two or three people each: Bears Gratitude (2), CapWords (3) and grug (2). Each does one small thing, looks handmade, and has one moment you want to repeat. Two of them have no sign-in. The earlier advice to aim at Visuals and Graphics was right for the dark photo globe, not for this one.

## Ideas, ranked

1. **Press the stamp yourself** (Passport, Add). Adding a new country ends with a stamp you push down with your thumb. You hold it, feel resistance, then a thud, and it lands slightly crooked in the Passport. New countries only; another city gets a light tick.
   - From: [(Not Boring) Habits](https://developer.apple.com/news/?id=9ab1g4r3), which rebuilt one checkbox as a press-and-hold event with "thousands of iterations", and [puffies](https://developer.apple.com/news/?id=5t9gew40), whose sticker lands with a "gentle haptic 'blop'".
   - Cost: **medium**. Risk: tiresome when adding 19 past countries at once, so bulk adding should stamp them in one quick run.

2. **Let the glass take its colour from the page** (Whole app). This also fixes the yellow plus button. Use a clear glass plus with a dark symbol. Over coral it warms, over green it turns green. Colour lives in the content and the controls borrow it.
   - From: Apple's 2026 session on [brand identity](https://developer.apple.com/videos/play/wwdc2026/251/). It says to move brand colour into the scrolling content, so glass controls "pick up your brand color dynamically".
   - Cost: **cheap**. Risk: test it over the black Map screen, where a clear button could get lost.

3. **First stamp in under 20 seconds** (Add, Whole app). First launch is one question: "Where have you been?" Type a place, the globe turns to it, the country fills with colour, the count goes from 0 to 1, and you stamp it. No sign-up, tour or permission request first.
   - From: [Bears Gratitude](https://developer.apple.com/news/?id=i74v3f4r) skipped sign-in so people could "go straight into the experience". Apple praised [grug](https://developer.apple.com/design/awards/) for the same.
   - Cost: **cheap**.

4. **Our own drawn numerals** (Passport, Map, widget, icon). Draw ten digits with real character and use them for every count, stamp date and widget. The big "19" is already the strongest thing in the Passport, but a bold standard typeface is easy to copy.
   - From: [grug](https://developer.apple.com/news/?id=ux44ymcr). Its makers say that without their own lettering it would "feel like a quote app with a cute font".
   - Cost: **medium**. Risk: keep the system font for everything small, so text still scales.

5. **Colour plus a second clue** (Map, Places, Passport). Never let colour be the only sign of a continent.
   - I measured the mockup. In greyscale, green and orange are nearly identical (contrast 1.06 to 1), as are coral and violet (1.02 to 1). In a simulation of red-green colour blindness, sunflower and orange are the closest pair, followed by coral and orange, then coral and green.
   - Fix: name the continent on each block, keep one fixed order, give each continent its own stamp shape, and say the continent when you tap the map. If the system setting Differentiate Without Color is on, add a light pattern to the map fills.
   - From: Apple's [test](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/differentiate-without-color-alone-evaluation-criteria): if you can't use your app in greyscale, "rethink your app's design". The page also says not to remove colour.
   - Cost: **cheap**.

6. **A poster widget** (Whole app). Small: the huge number on continent bands. Medium: one stamp that changes daily, or "Three years ago: Peru". Lock Screen: the number alone.
   - From: Apple praised [Lumy](https://developer.apple.com/design/awards/2025/) for "elegant widgets" and grug ships doodle widgets. [Widget guidance](https://developer.apple.com/design/human-interface-guidelines/widgets.md) says content that never seems to change loses its place, hence the daily stamp.
   - Cost: **cheap**. Risk: people can tint widgets, which strips our colours, so the design must also work in one colour.

7. **Black text on every colour** (Whole app). Black scores 7.5 to 13.3 to 1 on our five colours. White scores only 1.6 to 2.8, which fails. The Passport already does this. Make it a rule everywhere, including stamps, widgets and share images.
   - From: my measurement; Apple's "Sufficient Contrast" [store label](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/overview-of-accessibility-nutrition-labels).
   - Cost: **cheap**.

8. **Stickers that catch the light** (Passport). Tilt the phone and stamps show a slight sheen and depth. Press one and it gives a little. Nothing moves on its own.
   - From: [puffies](https://developer.apple.com/news/?id=5t9gew40), which uses tilt for a subtle vinyl shine.
   - Cost: **medium**. Risk: turn it off under Reduce Motion. The puffies team spent about three months on how stickers behave when stacked, so don't build free-form sticker piles in version one.

9. **Ask Siri, and find it in Search** (Whole app). "Add Lisbon." "How many countries have I been to?" Typing "Lisbon" in iPhone search shows your stamp.
   - From: Apple's [2026 developer summary](https://developer.apple.com/news/?id=lvart8mq) makes App Intents the way apps reach Siri. MacStories picked out small apps for exactly this ([volume 2](https://www.macstories.net/reviews/our-favorite-indie-apps-for-ios-27-vol-2/), [volume 3](https://www.macstories.net/reviews/our-favorite-indie-apps-for-ios-27-vol-3/)).
   - Cost: **cheap** for two or three actions.

10. **A Passport you can listen to** (Passport, Map). With VoiceOver on, it opens with "19 countries, 23 states, last stamp Peru, May 2022", and each stamp reads as one item. At very large text sizes, the country list drops below the number instead of shrinking.
    - From: [Guitar Wiz](https://developer.apple.com/design/awards/), 2026 Inclusivity winner, one developer. Apple named VoiceOver, Dynamic Type, Increased Contrast and Differentiate Without Color.
    - Cost: **medium**. The list in Places does much of the work the globe can't.

11. **A small, warm voice** (Whole app). Choose four qualities and turn them up or down by moment, say plain, warm, a bit cheeky, curious. Our lines might be: empty Passport, "Nothing here yet. Everyone starts at zero."; tenth country, "Ten. That's a proper list."; an error stays plain.
    - From: Apple's [writing session](https://developer.apple.com/videos/play/wwdc2024/10140/?time=0), which treats each quality as a dial and saves exclamation marks for real achievements.
    - Cost: **cheap**. Risk: jokes wear thin, so one line per moment.

12. **Private by design, said in one line** (Whole app). No account. Places stay on the phone. Aim for a store privacy label with nothing collected.
    - From: Apple's [definition](https://developer.apple.com/app-store/app-privacy-details/): data handled only on the device "is not 'collected'". Apple praised grug for having "no login, no cloud syncing".
    - Cost: **cheap**. Risk: any analytics tool changes the label. How private iCloud sync is declared needs checking.

13. **An icon with one shape, then a few alternates** (Whole app). A single fat stamp or pin on one bright ground. Later, one alternate per continent colour.
    - From: Apple's [icon guidance](https://developer.apple.com/design/human-interface-guidelines/app-icons.md) suggests alternates, using sports teams as its example, and asks for "a minimal number of shapes".
    - Cost: **cheap** for one. Each alternate also needs dark, clear and tinted versions.

14. **Tiny surprises on tap** (Passport). Tap a city sticker and one small thing happens: the boat rocks, the lantern lights. No hint that it exists.
    - From: [Is This Seat Taken?](https://developer.apple.com/news/?id=z12xq8fa) (2 people, 2026 Delight and Fun game winner). Apple praised its "playful and unexpected responses".
    - Cost: **medium**; start with five of the 22 stickers.

15. **Two or three stamp sounds** (Passport). Record real objects, such as a rubber stamp on paper. Quiet, off when the phone is silenced.
    - From: [Pok Pok](https://developer.apple.com/news/?id=5bcex7xf) (2021 article) recorded household objects and aimed for sounds that don't tire people. Apple praised CapWords for "a real-world sound" on each card.
    - Cost: **cheap**.

### Which award category fits

| Category | Fit | Why |
|---|---|---|
| **Delight and Fun** | Best | Winners share one idea, a handmade look, one satisfying action and very few features |
| **Interaction** | Second | Moonlitt won for "simple elegance", easy onboarding and Liquid Glass |
| **Inclusivity** | Real chance, few try | Solo-made Guitar Wiz won; a colour-coded map done accessibly is a good story [J] |
| **Visuals and Graphics** | Harder | Recent names there are richer (Tide Guide, Caradise), though the simpler Vocabulary was a 2025 finalist |
| **Innovation** | Weak | Needs "a novel use of Apple technologies" |

### Award checklist for a simple colourful tracker (most important first)

1. One moment people want to repeat, tuned for weeks: the stamp press.
2. A look nobody else has: own numerals, own stamp shapes, own five colours.
3. Nothing extra. For every feature ask, like Is This Seat Taken?, "Is this necessary?"
4. First stamp in under 20 seconds, no account.
5. Works in greyscale, with VoiceOver, at 200% text and with Reduce Motion.
6. Standard Liquid Glass controls; personality stays in the content.
7. A widget people keep on their Home Screen.
8. Siri and Search know your places.
9. Smooth and crash-free, including with hundreds of places.
10. Honest store page: real screens, accessibility labels filled in, simple price.
11. Country names and copy in several languages.
12. Nominate early, then again with each real update.

### Platform features: cheap wins and what to skip

| Feature | Version one? | Reason |
|---|---|---|
| Standard Liquid Glass bars and sheets | Yes | Comes with Apple's own parts; named in 2026 praise |
| Home and Lock Screen widgets | Yes | Small widgets also appear in StandBy and CarPlay |
| Siri, Shortcuts, Search (App Intents) | Yes, two or three actions | Apple's main push in 2026 |
| Accessibility store labels | Yes | Voluntary now, required later; may help in accessibility searches |
| Haptics | Yes | Named in praise for Denim, Opal, Vocabulary and (Not Boring) Camera |
| Layout that adapts to window size | Yes, basic | iPhone apps are resizable in iOS 27 |
| Control Center button to add a place | Maybe | Small job once the Siri action exists [J] |
| Apple Watch app | Later | Helped Lumy win Watch App of the Year, but its data changes hourly; ours doesn't [J] |
| Live Activities | No | Apple wants "a defined beginning and end", under eight hours |
| On-device AI | No | We don't need it; Apple's praise for grug and Is This Seat Taken? mentions none |
| Vision Pro, Apple TV, full Mac app | No | Each is a separate design job. grug won on iPhone alone |

### How to ask Apple to feature the app

The form is **Featuring Nominations** in App Store Connect, and needs an Account Holder, Admin, App Manager or Marketing role. I filled nothing in. [It asks for](https://developer.apple.com/help/app-store-connect/manage-featuring-nominations/nominate-your-app-for-featuring/):
- a name, a type (App Launch, App Enhancements or New Content), a description and a publish date
- platforms, countries and languages
- up to five links, which can include a public TestFlight link
- "Helpful Details": accessibility, inclusivity, or what is unusual about the app or its maker

Apple's pages disagree on notice: [one](https://developer.apple.com/app-store/getting-featured/) says at least two weeks, the form's help page says three. To be safe, go by its other figure: up to **three months** ahead for wider featuring. Editors say there is "no checklist", but list user experience, design, innovation, uniqueness, accessibility, localisation and the store page.

## What to avoid

- **Confetti as delight.** Apple's 2026 [design principles session](https://developer.apple.com/videos/play/wwdc2026/250) says delight isn't made "by adding confetti". Pick a feeling and support it all the way through.
- **Personality in the controls.** Reinvented buttons can look "less native - or even dated" ([brand session](https://developer.apple.com/videos/play/wwdc2026/251/)).
- **More systems to fix a dull spot.** The Is This Seat Taken? team cut features after playtests instead ([interview](https://developer.apple.com/news/?id=z12xq8fa)). No levels, streaks or coins.
- **Guilt.** Focus Friend's sad bean works for screen time ([Fast Company](https://www.fastcompany.com/91388304/focus-friend-app-store-hank-green-bria-sullivan)). A travel app that makes you feel under-travelled would be sour [J].
- **A widget that never changes,** or one that means nothing without colour ([widget guidance](https://developer.apple.com/design/human-interface-guidelines/widgets.md)).
- **Claiming accessibility we haven't tested.** Apple can ask for misleading labels to be corrected ([overview](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/overview-of-accessibility-nutrition-labels)).

## Evidence

### Small, playful apps

| App | What it does | Apple's words or key fact | The move that carries it | Team |
|---|---|---|---|---|
| grug (Delight winner 2026) | A daily grunt of wisdom | "a little masterpiece of clever simplicity" | Hand-drawn everything, even release notes | 2 |
| CapWords (Delight winner 2025) | Photos become word stickers | "as simple as it is revolutionary" | Peeling an object off the world | 3 |
| Bears Gratitude (Delight winner 2024) | Short gratitude journal | "The art drives everything" (maker) | Drawn bears, prompt cards you flip | 2 |
| Is This Seat Taken? (Delight game winner 2026) | Seat fussy people | "lots of smiles" | Few colours, hidden jokes | 2 |
| Denim (Delight finalist 2025) | Playlist covers | "a simple, well-executed idea" | Custom haptics, gradients | Not stated |
| Lumy (Delight finalist 2025) | Sun and moon times | "carefully curated color palette" | One palette, strong widgets | 1 creator named |
| puffies (Inclusivity finalist 2025) | Puffy sticker puzzles | Accessibility "from Day 1" | Sticker feel, optional outlines | 8 |
| Vocabulary (Visuals finalist 2025) | A word a day | "quietly does everything right" | Consistent illustration | Not stated |
| (Not Boring) Camera (iPhone App of the Year 2026) | Camera with big dials | "big, bold designs" | Giant buttons, haptic wheels | "only two of us" (2022) |
| Focus Friend (Cultural Impact winner 2025) | Focus timer | A bean knits while you focus | One character, one consequence | Mostly 1, plus contractors |

### How long it took

- **CapWords:** four months from idea to store, by its makers' account.
- **(Not Boring) Habits:** two months.
- **Focus Friend:** about a year and a half.
- **Sunlitt and Moonlitt (same studio):** first app out in summer 2022, finalist 2024, winner with the second app in 2026.
- Building can be quick; recognition may take years [J].

### What makers say mattered

- **grug:** "Build with the platform, not against it", and "protect the fun".
- **(Not Boring):** "design is difficult to copy", unlike features.
- **Bears Gratitude:** they wrote it "as if we were the only ones using it".
- **Going global:** Apple's [interviews](https://developer.apple.com/articles/global-success/) advise using local people to catch wrong cultural references.
- **Third-party guides:** AppTweak, an app marketing company, says 95% of featured apps average 4.0 stars or more. It sells this data, so treat it as a hint.

### What our mockup colours measure

| Colour | Hex | Black text | White text |
|---|---|---|---|
| Coral | #FF6A5A | 7.5 | 2.8 |
| Green | #34D17F | 10.6 | 2.0 |
| Sunflower | #FFC53D | 13.3 | 1.6 |
| Orange | #FF9A3D | 9.9 | 2.1 |
| Violet | #9B8CFF | 7.6 | 2.8 |

Sampled from `00-tabs.png`. Oceania's pink isn't on that screen, so I couldn't measure it.

## Not verified

- **First-hand accounts of being featured in 2025 and 2026 are thin.** I found many guides by marketing companies and one developer's account of an old feature (about 2010). No winner explained how Apple found them.
- **The hourly page-fetch limit shared by the agents ran out near the end,** so these stayed unread: RevenueCat on Tiimo's App of the Year win, the press release on Unedo's App of the Day, a Substack piece on featuring, a Japanese CapWords article, and an App Store "Editors' Choice" story that came up in a travel tracker search. Worth reading next.
- **Turning earned stamps into Messages stickers** looks possible and suits the app, but I didn't read Apple's sticker pages, so it isn't ranked.
- Whether private iCloud sync still allows a "nothing collected" label.
- I saw no screens of these apps, only descriptions. The colour-blindness result is a simulation, so test with real people.
- No page I read tried to give me instructions.

## Sources

**Apple: awards and stories**
[Awards 2026](https://developer.apple.com/design/awards/) · [Awards 2025](https://developer.apple.com/design/awards/2025/) · [2022 stories](https://developer.apple.com/news/?id=b4kk777r) · [2026 finalists, App Store](https://apps.apple.com/us/iphone/story/id1896567319) · [App Store Award finalists 2026](https://apple.com/newsroom/2026/11/meet-the-2026-app-store-award-finalists) · [Winners 2026](https://www.apple.com/newsroom/2026/12/apple-reveals-the-winners-of-the-2026-app-store-awards/) · [Story index](https://developer.apple.com/developer-stories/) · [grug](https://developer.apple.com/news/?id=ux44ymcr) · [CapWords](https://developer.apple.com/articles/capwords/) · [Bears Gratitude](https://developer.apple.com/news/?id=i74v3f4r) · [(Not Boring)](https://developer.apple.com/news/?id=9ab1g4r3) · [puffies](https://developer.apple.com/news/?id=5t9gew40) · [Is This Seat Taken?](https://developer.apple.com/news/?id=z12xq8fa) · [Sunlitt](https://developer.apple.com/articles/sunlitt/) · [Lumy](https://apps.apple.com/us/story/id1773333753) · [Broadcasts](https://apps.apple.com/us/story/id1566659988) · [Streaks](https://developer.apple.com/news/?id=67dti69d) · [Pok Pok](https://developer.apple.com/news/?id=5bcex7xf) · [Carrot Weather](https://developer.apple.com/news/?id=kf623ldf) · [Small teams](https://developer.apple.com/articles/start-small-code-big/) · [Going global](https://developer.apple.com/articles/global-success/)

**Apple: guidance**
[Getting featured](https://developer.apple.com/app-store/getting-featured/) · [Nomination form](https://developer.apple.com/help/app-store-connect/manage-featuring-nominations/nominate-your-app-for-featuring/) · [Nominations session](https://developer.apple.com/wwdc24/10063?time=1063) · [Principles of great design](https://developer.apple.com/videos/play/wwdc2026/250) · [Brand identity on iOS](https://developer.apple.com/videos/play/wwdc2026/251/) · [Writing with personality](https://developer.apple.com/videos/play/wwdc2024/10140/?time=0) · [Inclusive design](https://developer.apple.com/videos/play/wwdc2025/316/) · [App icons session](https://developer.apple.com/videos/play/wwdc2025/220/) · [Design videos](https://developer.apple.com/videos/design) · [Icons](https://developer.apple.com/design/human-interface-guidelines/app-icons.md) · [Widgets](https://developer.apple.com/design/human-interface-guidelines/widgets.md) · [Live Activities](https://developer.apple.com/design/human-interface-guidelines/live-activities.md) · [Differentiate Without Color](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/differentiate-without-color-alone-evaluation-criteria) · [Accessibility labels](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/overview-of-accessibility-nutrition-labels) · [Privacy details](https://developer.apple.com/app-store/app-privacy-details/) · [2026 takeaways](https://developer.apple.com/news/?id=lvart8mq) · [iOS 27 story](https://apps.apple.com/us/iphone/story/id1896606813) · [Design updates](https://developer.apple.com/design/whats-new?q=vision) · [Hello Developer](https://developer.apple.com/hello/) · [December 2025 issue](https://developer.apple.com/hello/december25) · [Forum thread](https://developer.apple.com/forums/thread/824409)

**Press and third party**
[Fast Company](https://www.fastcompany.com/91388304/focus-friend-app-store-hank-green-bria-sullivan) and [TechCrunch](https://techcrunch.com/2025/08/18/hank-greens-focus-friend-app-is-climbing-the-app-store-charts-and-its-extremely-cute) on Focus Friend · MacStories [volume 2](https://www.macstories.net/reviews/our-favorite-indie-apps-for-ios-27-vol-2/), [volume 3](https://www.macstories.net/reviews/our-favorite-indie-apps-for-ios-27-vol-3/), [awards night](https://www.macstories.net/stories/a-night-at-the-app-store-awards/), [whimsy](https://www.macstories.net/roundups/whimsy-roundup-six-playful-apps-and-customizations-for-your-mac/) · [Daring Fireball](https://daringfireball.net/linked/2026/12/06/winners-of-the-2026-app-store-awards) · [9to5Mac indie list](https://9to5mac.com/guides/indie-app-spotlight) · [App Intents notes](https://matthewcassinelli.com/wwdc26-sessions-new-capabilities-app-intents-framework/) · [AppTweak](https://www.apptweak.com/en/aso-blog/how-to-get-your-app-featured-on-the-app-store?lang=en-US) · [Vendredi](https://vendredi-app.fr/blog/featured-by-apple/) · [AppClimb](https://appclimb.app/blog/how-to-get-featured-on-app-store) · [App Screenshot Studio](https://appscreenshotstudio.com/blog/get-featured-on-the-app-store-2026-nominations-guide) · [Sonar](https://trysonar.app/blog/app-store-featuring-how-apple-picks-apps)
