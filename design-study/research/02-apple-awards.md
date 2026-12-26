# Winning an Apple Design Award

Read 25 December 2026. Tags: **[A]** Apple's own page, **[P]** press or third party, **[I]** my inference.

## What this means for our app

**Aim at Visuals and Graphics.** Apple's wording is "stunning imagery, skillfully drawn interfaces, and high-quality animations with a distinctive and cohesive theme" [A]. The two nearest wins are both personal or live data made beautiful:
- **Any Distance** (2023): "rotating 3D maps" and shareable stats.
- **Tide Guide** (2026): full-screen charts and a palette that follows the sky through the day.

**Realistic second: Interaction**, "intuitive interfaces and effortless controls that are perfectly tailored to their platform" [A]. Flighty (2023) is the only travel app to win in 2023–2026. Moonlitt (2026) turns heavy location and 3D data into something simple. Our Earth-to-place zoom is an Interaction story if it never confuses anyone.

Apple picks the category, and one app can appear in two (Tide Guide did in 2026), so design for both. Inclusivity is a long shot, but its winners set our accessibility bar.

**The main risk [I]:** a dark globe with an orange accent is not a "distinctive theme" on its own. It is the default look for this kind of app. The identity has to come from something only we have, such as how a person's own photos and years change the globe.

**Timing [I]:** 2027 finalists would be named around mid-May if Apple repeats 2026. Several winners were finalists or App Store Award winners first, so treat 2027 as a stretch and 2028 as realistic.

### Checklist

**Identity and craft**
1. One signature idea, carried through every screen, icon, empty state and the recap. Test: hide the logo; is it still ours?
2. Our own map style (land, sea, labels, night side, pin shape). No stock Mapbox style visible anywhere.
3. Colour that means something (time of day, season, year), with orange kept for one job.
4. Photos are the brightest thing on screen; the interface recedes. CellWalk darkens and desaturates everything except the focus [A].
5. Draw about 20 concepts for the globe home before choosing, as Flighty does [A].
6. A recap people would post without being asked, usable as stills and as video.

**Interaction**

7. The zoom from Earth to place is one continuous, interruptible move. Back always returns to the same spot.
8. Every level answers one question at a glance; detail sits one layer deeper (Tide Guide, Guitar Wiz).
9. Liquid Glass on controls and navigation only. Apple: "Don't use Liquid Glass in the content layer." Apple also says "sparingly". No glass photo cards or stat tiles.
10. Standard system controls everywhere except two or three hero moments.
11. Custom haptics, plus optional sound, on those hero moments only (pin landing, country unlocked, memory opening).
12. First launch shows the person's own globe filling up within seconds. No account wall.
13. Smooth on the oldest supported iPhone with 20,000+ photos; test heat and battery.
14. Fine with 3 photos, no location data, or no connection.

**Platform**

15. "One year ago today" as a Home and Lock Screen widget. Live Activity only if there is a truly live event, such as a trip in progress.
16. App Intents, so Siri, Spotlight and Shortcuts can find a place, trip or memory.
17. Adopt that year's new system features at launch. For 2027 that means iOS 27 and iPhone Duo's two displays; Apple's October article on Duo apps named Flighty, Tide Guide and Tripsy.
18. A second platform done well. A Watch memory or an iPad globe beats four thin ports.

**Accessibility (details below)**

19. Every common task can be done with VoiceOver alone, screen off.
20. A designed Reduce Motion version of the zoom, pins and recap.
21. Text to at least 200%; contrast 4.5:1; 44 pt targets; nothing told by colour alone.
22. A button for every gesture.

**Trust**

23. Works with limited photo access and with none (add places by hand). Say in plain words what stays on the phone.
24. Hide home and other sensitive places from shared recaps by default.
25. A calm paywall: price, period and what you get in plain sight, an obvious close button, and memories never held hostage.

### Making the globe accessible

**What the evidence shows.** I found no published account of how an award-winning map app made a globe work in VoiceOver. AppleVis says of Flighty that "many elements (both buttons and images) lack meaningful accessibility labels" [P]. So this is an opening for us. The best documented models are:
- **Apple's own map example (WWDC20):** custom rotors, one per category. Items are sorted by distance, with the distance spoken [A].
- **Apple Maps:** rotor settings for Zoom and Points of Interest; three-finger swipe to pan [A].
- **Guitar Wiz (Inclusivity winner 2026):** turns a visual diagram into spoken instructions. With Increase Contrast on, it redraws diagrams in black and white rather than relying on the system change [A].
- **oko (winner 2024):** about 100 testers helped "codevelop" it, and they overturned the planned landscape layout [A].
- **Art of Fauna (winner 2025):** the developer uses his own app with Screen Curtain on [A].

**What to design:**
- **Mapbox needs manual work.** Its VoiceOver example hides the map itself, then builds an accessible element for each pin, plus a summary element, and refreshes them after every gesture [P]. Budget for this.
- **Start with a spoken summary:** "Your globe. 23 countries, 141 places. Last: Lisbon, May 2026."
- **Rotors** for Countries, Cities, Places, Years and Memories. Sort by most recent or by name; distance matters less for us.
- **Pins** read name, visits, last date and photo count as one item. Clusters read "Japan, 14 places" with an Open action.
- **Zoom** in and out as custom actions and visible buttons. After a zoom, announce the new level and move focus there.
- **A list view equal to the globe,** one tap away for everyone, not hidden in settings.
- **Photos:** speak place, date and any caption; let people add their own description. Apple's VoiceOver criteria ask for this on uploaded media.
- **Stats:** use Apple's chart accessibility, or a full text equivalent.
- **Reduce Motion:** Apple names spinning, parallax, multi-axis and multi-speed motion and animated blur as triggers. Stop idle rotation, crossfade between levels instead of flying, and offer the recap as stills. Keep the meaning of the change; do not just cut it.
- **Other settings:** solid panels under Reduce Transparency; shape as well as colour for visited and wish-list places; full names for Voice Control.
- **Orange:** a typical accent (#FF7A1A) is about 7.6:1 on near-black, but white text on it is only 2.6:1. Use black text on orange (my calculation).
- **Test** with blind and low-vision people from the prototype stage.

## 1. The categories

Six in 2025 and 2026, one app and one game winner in each [A]:

| Category | Apple's words (2026) |
|---|---|
| Delight and Fun | "memorable, engaging, and satisfying experiences enhanced by Apple technologies" |
| Inclusivity | "a great experience for all by reflecting a variety of backgrounds, abilities, and languages" |
| Innovation | "a state-of-the-art experience through a novel use of Apple technologies that sets them apart in their genre" |
| Interaction | "intuitive interfaces and effortless controls that are perfectly tailored to their platform" |
| Social Impact | "improve lives in a meaningful way and shine a light on crucial issues" |
| Visuals and Graphics | "stunning imagery, skillfully drawn interfaces, and high-quality animations with a distinctive and cohesive theme" |

2024 added a seventh, Spatial Computing. It was gone in 2025, and Vision Pro apps now compete in the main six.

## 2. Winners and finalists

★ = close to our idea. (n) = team size, where Apple states it. Games are named only. For 2023 and 2024 Apple's page gives no praise for finalists.

### 2026 [A]

| Category | App winner | App finalists | Games (winner first) |
|---|---|---|---|
| Delight | **grug** (2): "clever simplicity", hand-drawn, no login | Blippo+: world-building; Metaballs: joyful spatial shapes | Is This Seat Taken?; Ball x Pit, PowerWash Simulator |
| Inclusivity | **Guitar Wiz** (1): "robust VoiceOver", Dynamic Type, Increased Contrast | Hearing Buddy (solo): on-device captions; Structured: "easy to scan" | Pine Hearts; Sago Mini Jinja's Garden, Civilization VII |
| Innovation | **NBA**: live games on Vision Pro | D-Day: The Camera Soldier: "ingenious approach to history"; Detail: simple camera, pro editing | Blue Prince; Pickle Pro, TR-49 |
| Interaction | ★ **Moonlitt** (3): "simple elegance", "best-in-class Liquid Glass integration", easy onboarding | The Outsiders: beautiful readiness score; ★ Tide Guide | Sago Mini Jinja's Garden; Grand Mountain Adventure 2, TR-49 |
| Social Impact | **Primary**: "properly minimal UI" | Katha Room: Gond art and sound; Harvee: health data made friendly, on-device | Consume Me; Despelote, Spilled! |
| Visuals | ★ **Tide Guide**: Liquid Glass, crisp charts, sky palette, widgets | Caradise (solo): immersive car museum; ★ (Not Boring) Camera: tactile, haptic wheels | Cyberpunk 2077; Arknights: Endfield, SILT |

### 2025 [A]

| Category | App winner | App finalists | Games (winner first) |
|---|---|---|---|
| Delight | ★ **CapWords** (3): photos become stickers, with real-world sound | ★ Lumy: palette, widgets, Live Activities; Denim: custom haptics, smooth transitions | Balatro; Thank Goodness You're Here!, Prince of Persia |
| Inclusivity | **Speechify**: Dynamic Type, VoiceOver, low cognitive load | Evolve: inclusive tone; Train Fitness: no screen needed | Art of Fauna (1); puffies., Land of Livia |
| Innovation | **Play**: native prototyping | Moises: complex but easy to navigate; Capybara: endearing face on a complex task | PBJ; Pawz, Gears & Goo |
| Interaction | **Taobao**: 3D on Vision Pro | iA Writer: intuitive swipes; Mela: details, Dynamic Island timers | DREDGE; Gears & Goo, Skate City: New York |
| Social Impact | ★ **Watch Duty** (wildfire maps): clear, reliable, life-saving | Ground News: designed for trust; Opal: haptics, widgets | Neva; Ahoy! From Picardy, Art of Fauna |
| Visuals | **Feather**: power inside "a minimalist interface" | Vocabulary: "quietly does everything right"; CellWalk (2): real-time 3D | Infinity Nikki; Control, Neva |

### 2024 [A]

| Category | App winner | Game winner | Finalists |
|---|---|---|---|
| Delight | ★ **Bears Gratitude** (2, journaling): warm, thoughtful touchpoints | NYT Games | Rooms, Dudel Draw, WHAT THE CAR?, Hello Kitty Island Adventure |
| Inclusivity | **oko**: "flawless VoiceOver and Dynamic Type" | Crayola Adventures | Complete Anatomy 2024, Tiimo, Unpacking, quadline |
| Innovation | **Procreate Dreams**: every interaction polished | Lost in Play | Copilot Money, SmartGym, Wavelength, Call of Duty: Warzone Mobile |
| Interaction | **Crouton** (1): everything "right where you need it" | Rytmos | Procreate Dreams, Arc Search, Little Nightmares, finity. |
| Social Impact | ★ **Gentler Streak** (8): progress, not comparison | The Wreck | How We Feel, Ahead, Cityscapes, The Bear |
| Visuals | **Rooms**: "delightful detail", a retro world of its own | Lies of P | ★ Sunlitt, Meditate, Death Stranding, Honkai: Star Rail |
| Spatial | **djay**: a new way to play music | Blackbox | ★ Sky Guide, NBA, Synth Riders, Loóna |

### 2023 [A]

| Category | App winner | Game winner | Finalists |
|---|---|---|---|
| Delight | **Duolingo**: full redesign, playful | Afterplace | CREME, Chantlings, Pocket Card Jockey, Knotwords |
| Inclusivity | **Universe**: "fantastic" Dynamic Type and VoiceOver | stitch. | Anne, Passenger Assistance, Ancient Board Game Collection, Finding Hannah |
| Innovation | **SwingVision**: AI coach from a camera | MARVEL SNAP | Camo, Rise, Resident Evil Village, stitch. |
| Interaction | ★ **Flighty**: Live Activities, "best-in-class support for widgets", airport-sign look | Railbound | Shuffles, ★ Tide Guide, Automatoys, Kimono Cats |
| Social Impact | **Headspace**: easy to navigate, own illustration style | Endling | Duolingo, Sago Mini First Words, Hindsight, Beecarbonize |
| Visuals | ★ **Any Distance**: design-forward stats, 3D maps, collectibles | Resident Evil Village | ★ Gentler Streak, Riveo, Diablo Immortal, Endling |

Small teams do well. Of the 12 app winners in 2025 and 2026, Apple gives sizes of 1 to 3 people for four (Guitar Wiz, grug, Moonlitt, CapWords), and it described Tide Guide's maker as a self-taught solo developer in 2024. No photo-map or travel-diary app won or was a finalist in these four years.

## 3. App Store Awards [A]

Picked by App Store editors from 45 finalists. 2026: finalists 18 November, winners 3 December.

| | 2024 (11 Dec) | 2025 (4 Dec) | 2026 (3 Dec) |
|---|---|---|---|
| **iPhone** | Kino: "how cinematic life can be" | Tiimo: visual planner with "thoughtfully implemented AI" | ★ (Not Boring) Camera: helps users "unlock their most creative techniques" |
| **iPad** | Moises | Detail | Mockup |
| **Mac** | Adobe Lightroom | Essayist | Things 3 |
| **Watch** | Lumy: "the magic in each day" | Strava: "sleek design" | Bevel: metrics into "an actionable road map" |
| **Vision Pro** | What If…? | ★ Explore POV: "stunning locations around the world" | Museas |
| **Apple TV** | F1 TV | HBO Max | Letterboxd |
| **iPhone game** | AFK Journey | Pokémon TCG Pocket | BALL x PIT |
| **iPad game** | Squad Busters | DREDGE | Arknights: Endfield |
| **Mac game** | Thank Goodness You're Here! | Cyberpunk 2077 | Big Walk |
| **Vision Pro game** | THRASHER | Porta Nubi | Cueva de las Manos |
| **Arcade game** | Balatro+ | WHAT THE CLASH? | PowerWash Simulator |
| **Cultural Impact** | Oko, EF Hello, DailyArt, NYT Games, The Wreck, Do You Really Want to Know 2 | Art of Fauna, Chants of Sennaar, despelote, Be My Eyes, Focus Friend, StoryGraph | Hearing Buddy, Unedo, setlog, and Roger, Consume Me, Tiny Bookshop |

The last three iPhone winners are focused personal or creative tools, two of them cameras.

## 4. How the process works

- **No application found.** Apple's current awards page has no entry form and does not say who judges or how. It did take nominations in 2012, and said then that they did not affect the odds [P]. In 2009, 65 Apple engineers judged [P].
- **Timing in 2026:** finalists 18 May [P], winners 2 June [A], WWDC from 8 June [P]. In 2025 winners came on 3 June [A].
- **What we can submit:** a Featuring Nomination in App Store Connect. It goes to App Store editors, not to the Design Award team. Apple asks for at least two weeks on one page and three on another, and "up to three months in advance" for wider featuring. It accepts TestFlight links and notes on accessibility.
- **What editors weigh:** user experience, UI design, innovation, uniqueness, accessibility, localisation and the product page; "no checklist" [A].
- **Being known helps [I].** Tide Guide: finalist 2023, winner 2026, and a speaker at Apple's Liquid Glass showcase. Sunlitt: finalist 2024; its sister app Moonlitt won in 2026. Gentler Streak: Watch App of the Year 2022, finalist 2023, winner 2024. Polarsteps, a travel tracker, was featured by editors and then invited to speak at an Apple Liquid Glass event [P].
- **Ways in:** Meet with Apple sessions, labs, and one-to-one appointments "for guidance on your app or game" [A].

## 5. What winners share

1. **New platform features, in the year they matter.** The 2023 praise named Live Activities and Dynamic Island; 2026 named Liquid Glass and Foundation Models. Tide Guide's method was "adopt and then redesign".
2. **A look nobody else has.** grug drew its own lettering; otherwise it "would probably feel like a quote app with a cute font" (grug interview). "Design is difficult to copy" ((Not Boring) interview). Any Distance's identity began as "a photo in a mask", an oval.
3. **Restraint.** "What to leave out rather than bring in" (Crouton). "Almost boringly obvious" (Flighty). "The goal was never to make people feel the complexity" (Moonlitt). oko dropped ideas that felt "a little too complex".
4. **A real-world model.** Flighty borrowed from airport boards; CapWords from peeling stickers.
5. **Numbers with meaning.** "Statistics are just numbers" until interpreted (Gentler Streak). Compare people with their own past, not with others.
6. **Touch and sound at key moments.** Praised in CapWords, Denim, Vocabulary, Opal and (Not Boring) Camera.
7. **Accessibility inside the design.** Guitar Wiz aimed to be inclusive "without making accessibility feel separate from the main design".
8. **Privacy as a default.** Any Distance trims the start and end of public routes by default. Harvee's praise cites on-device models; grug's cites no login and no cloud syncing.
9. **Breadth, with exceptions.** Tide Guide covers six platforms and Moonlitt five, but grug won on iPhone alone.
10. **Languages.** Gentler Streak supports at least nine beyond English. Localisation is on the editors' list.

## 6. Why not the other categories

- **Delight and Fun:** possible if the globe becomes truly playful. CapWords and Bears Gratitude are good models, but our tone is calmer.
- **Innovation:** filling a map from photos is not new. We would need a new use of Apple technology.
- **Social Impact:** not a fit for version one.

## 7. What would weaken us

- **Looking generated or templated:** stock map style, glass cards everywhere, neon gradients on black, a grid of stat tiles. Apple can also reject apps built from a "commercialized template".
- **Looking like others:** guideline 4.3(b) bars apps "indistinguishable from what's already widely available".
- **Motion for show:** long unskippable flights, constant spin. Apple: "Let people cancel motion."
- **A globe that is silent in VoiceOver,** or text that breaks at large sizes.
- **Asking for all photos with no other route.** Guidelines ask for alternatives when people refuse, and for use without a login where accounts are not core.
- **Paywall tricks:** hidden close button, unclear price, fake urgency. The guidelines ban tricking people into purchases.
- **Guilt streaks and country-count bragging [I].** Gentler Streak won by doing the opposite.

## Not verified

- Who judges today, the criteria, any cut-off date, and whether featuring influences the Design Awards. No winner I read explains how Apple found them.
- 2027 dates and categories.
- Whether Watch Duty used Mapbox when it won. Mapbox announced an "expansion" in July 2025 with no start date.
- How Tide Guide, Moonlitt or Watch Duty behave with VoiceOver. Nobody tested them for this report.
- The MacStories audio interviews with 2026 winners; I read only the page.

**How I checked.** Quotes from developer.apple.com pages were mostly matched against the page text. apple.com, Mapbox, Polarsteps and press pages were read through a summarising reader, so check those quotes before publishing them. Quora refused access. No page tried to give me instructions.

## Sources (all read 25 December 2026)

**Apple: awards**
- Design Awards 2026: https://developer.apple.com/design/awards/
- 2025: https://developer.apple.com/design/awards/2025/ · 2024: https://developer.apple.com/design/awards/2024/ · 2023: https://developer.apple.com/design/awards/2023/
- 2026 winners, Newsroom: https://www.apple.com/newsroom/2026/06/apple-reveals-winners-of-the-2026-apple-design-awards/
- 2025 winners, Newsroom: https://www.apple.com/newsroom/2025/06/apple-unveils-winners-and-finalists-of-the-2025-apple-design-awards/
- 2026 iPhone finalists, App Store: https://apps.apple.com/us/iphone/story/id1896567319
- App Store Awards 2026: https://www.apple.com/newsroom/2026/12/apple-reveals-the-winners-of-the-2026-app-store-awards/ · finalists: https://apple.com/newsroom/2026/11/meet-the-2026-app-store-award-finalists
- 2025: https://www.apple.com/newsroom/2025/12/apple-unveils-the-winners-of-the-2025-app-store-awards/ · 2024: https://www.apple.com/newsroom/2024/12/apple-honors-2024-app-store-award-winners/

**Apple: interviews (developer.apple.com)**
- Flighty: https://developer.apple.com/news/?id=970ncww4 · Any Distance: https://developer.apple.com/news/?id=uiiopcl8
- Tide Guide: https://developer.apple.com/news/?id=4r9b23wx · Moonlitt: https://developer.apple.com/news/?id=v1nphz91
- Guitar Wiz: https://developer.apple.com/news/?id=5zi5a25j · grug: https://developer.apple.com/news/?id=ux44ymcr
- Gentler Streak: https://developer.apple.com/news/?id=3m0ht22s · Crouton: https://developer.apple.com/news/?id=9x75y43e
- Bears Gratitude: https://developer.apple.com/news/?id=i74v3f4r · CapWords: https://developer.apple.com/articles/capwords/
- Art of Fauna: https://developer.apple.com/news/?id=dgmr27r7 · oko: https://developer.apple.com/news/?id=58c4urmu
- CellWalk: https://developer.apple.com/news/?id=7qd3hzay · (Not Boring): https://developer.apple.com/news/?id=9ab1g4r3
- Liquid Glass showcase: https://developer.apple.com/videos/play/meet-with-apple/208/

**Apple: guidance**
- Getting featured: https://developer.apple.com/app-store/getting-featured/
- Featuring nominations: https://developer.apple.com/help/app-store-connect/manage-featuring-nominations/nominate-your-app-for-featuring/
- Meet with Apple: https://developer.apple.com/events/
- App Review Guidelines: https://developer.apple.com/app-store/review/guidelines/
- Interface guidelines: https://developer.apple.com/design/human-interface-guidelines/materials.md (also /motion.md, /accessibility.md, /voiceover.md, /designing-for-iphone-duo.md)
- Custom rotors, WWDC20: https://developer.apple.com/videos/play/wwdc2020/10116/
- VoiceOver criteria: https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/
- Reduced Motion criteria: https://developer.apple.com/help/app-store-connect/manage-app-accessibility/reduced-motion-evaluation-criteria/
- Maps with VoiceOver: https://help.apple.com/ipod-touch/7/en.lproj/iph3e2e456f.html (older guide)
- iOS 27 guide: https://developer.apple.com/wwdc26/guides/ios/
- iPhone Duo apps: https://www.apple.com/newsroom/2026/10/developers-bring-incredible-new-app-experiences-to-iphone-duo/

**Press and third party**
- MacRumors, 2026 finalists: https://www.macrumors.com/2026/05/18/apple-design-award-finalists-2026/
- Macworld, 2012 nominations: https://www.macworld.com/article/217530/apple_accepting_nominees_for_2012_apple_design_awards.html
- Macworld, 2009 judging: https://www.macworld.com/article/198538/apple_design_awards-2.html
- AppleVis, Flighty: https://applevis.com/apps/ios/travel/flighty
- Mapbox, VoiceOver example: https://docs.mapbox.com/ios/maps/examples/voice-over-accessibility/
- Mapbox, Watch Duty: https://www.mapbox.com/blog/mapbox-partners-with-watch-duty-award-winning-wildfire-alert-app-honored-by-time-apple-and-fast-company
- Polarsteps: https://www.polarsteps.com/news/apple-spotlights-polarsteps-as-one-of-its-most-loved-travel-apps-and-applauds-its-design-approach
- MacStories, AppStories 489: https://www.macstories.net/podcasts/appstories/489/
