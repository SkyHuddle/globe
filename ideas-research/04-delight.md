# Delight: haptics, sound, motion, sharing, widgets

Sixty-nine pages opened on 25 December 2026: Apple documentation, WWDC sessions, makers' write-ups, store listings. Values marked **ours** are starting points to tune on a phone; no source published them. Animation tables in the earlier studies are not repeated.

**The rule behind the ranking:** spend delight by rarity. Family's designer says the rarer a feature is used, the more delight it can carry ([essay](https://hn.jakechampion.name/reader/https://benji.org/family-values)); Apple says to avoid extra motion on frequent interactions ([Motion](https://developer.apple.com/design/human-interface-guidelines/motion.md)). So: a new city is quick, a new country is a moment, a 50th state is an event.

## Ideas, ranked

1. **Colour pours in from the pin** (Map, Add). Add Lisbon: the globe turns, the pin drops, and yellow spreads from the pin to Portugal's borders. The map *is* the reward, so nothing need cover it. From: Apple's ripple effect, which spreads from a touch point ([WWDC24](https://developer.apple.com/videos/play/wwdc2024/10151)). **Medium** (plain fade: cheap). Risk: spreading inside a globe engine is unproven.
2. **The stamp that lands** (Passport). A new country's stamp presses onto the page with a thud you feel, slightly crooked, unevenly inked. Plays once per country. From: Apple's haptics guidance; [Airbnb's passport animation](https://medium.com/airbnb-engineering/animations-bringing-the-host-passport-to-life-on-ios-72856aea68a7). **Cheap.** Risk: stamps are a familiar idea, so the feel must be better.
3. **Colour in your world** (Add, first launch). Tap or type the places you know. Each new country fills instantly and plays the next note up a scale. Twenty countries become a small tune. From: Clear's rising notes, described by [(Not Boring)](https://notbor.ing/words/the-sound-of-software). **Cheap.** Risk: must work silently.
4. **Two things worth posting** (Passport, share). The count poster as an image, and any stamp or map as a see-through sticker for your own photo. From: Strava's [transparent stickers](https://support.strava.com/en-us/articles/17718841-how-do-i-share-my-strava-activity-to-instagram-stories-as-a-transparent-sticker); [Flighty Passport 2026](https://9to5mac.com/2026/12/09/flighty-passport-recaps-your-year-of-travel-and-compares-it-with-others/), which overlays one stat on your photo. **Cheap.**
5. **Widgets that are posters** (Whole app). "19 countries" on colour bands; a coloured world map; the 50-state tiles on the Lock Screen. Never a nag. From: [Duolingo's widget](https://blog.duolingo.com/widget-feature), which shows only two facts. **Medium.**
6. **Drag the plus onto the globe** (Add, Map). Tap works as normal. Or pull the button onto the map: the country under it lights up, a tick marks each border, let go to drop a pin. From: Things' [Magic Plus](https://www.macstories.net/reviews/things-3-beauty-and-delight-in-a-task-manager/). **Medium.** Risk: hidden, so never the only way. Needs a custom button.
7. **Milestones sized to rarity** (Passport, Map). Finish a continent and the globe turns once to show it whole; its passport band gets one foil stamp. From: Duolingo's [milestone redesign](https://blog.duolingo.com/streak-milestone-design-animation), where a low-energy picture became a transformation. **Medium.**
8. **Foil that catches light** (Passport). Only milestone stamps have a sheen, moved by scrolling or a finger. From: Flighty's swipeable blacklight passport; the [Sticker package](https://github.com/bpisano/sticker) (page says MIT; LICENSE file not opened). **Medium.** Risk: foil everywhere is a cliché.
9. **Peel to remove, tap to undo** (Passport, Places). Removing a stamp peels a corner and lifts it off; colour drains from the map; a small Undo stays. From: Family's bin with its sound; a published [peel technique](https://dev.to/petertech/recreating-imessages-sticker-peel-off-effect-i2g). **Medium** (plain lift and fade: cheap).
10. **"Add Lisbon to [app]"** (Add). One App Shortcut for Siri, Spotlight and the Action button, plus one Control Center button. From: [App Shortcuts](https://developer.apple.com/design/human-interface-guidelines/app-shortcuts.md), ready as soon as the app is installed. **Cheap.**
11. **Your stamps in Messages** (Whole app). The 22 city stickers as a sticker pack, available from the emoji keyboard. From: [Apple](https://developer.apple.com/documentation/messages/adding-sticker-packs-and-imessage-apps-to-the-system-stickers-app-messages-camera-and-facetime.md). **Cheap**; the art exists.
12. **Three sounds, one family** (Whole app). A pin tap, a stamp thud, a rising note. All paper, ink and wood. From: [Craft](https://www.craft.do/blog/designing-sound-in-craft), which used real desk objects and later cut sounds that intruded. **Cheap.**
13. **"You're in Lisbon. Add it?"** (Add). When you open Add, your current city is the first row. No background tracking. **Cheap.** Location permission is asked for there and refusal costs nothing.
14. **Small secrets** (Passport, Map). Tap a stamp and it re-inks at a new tilt. Flick the globe hard and it takes a while to stop. A place dated 1 January gets a one-off postmark. From: Family's QR ripple; CARROT's [secret locations](https://www.macstories.net/reviews/carrot-weather-45-brings-achievements-alternate-icons-and-more/). **Cheap.** Ship three, mention none.
15. **App icon in your continent's colour** (Whole app). Six colourings, offered on finishing or first reaching a continent, never changed for you. From: [Apple's icon guidance](https://developer.apple.com/design/human-interface-guidelines/app-icons.md). **Cheap.**
16. **Globe reel** (share, later). Six seconds: the globe turns and fills in the order you went. [Been](https://apps.apple.com/gb/app/been/id680148327) sells a timeline video; [Mapsake](https://apps.apple.com/app/id6775122085) makes looping globe reels. **Medium to big.** Not in version one.

## The top five, ready to draw and build

**1. Colour pours in** (about 2 s, ours; touch anywhere to skip)

| Time | Seen | Felt and heard |
|---|---|---|
| 0 to 0.9 s | Sheet closes; globe turns to the place | Nothing |
| 0.9 s | Pin drops 40 pt, small squash | `.impact(weight: .light)`, pin tap |
| 1.0 to 1.7 s | Colour spreads from pin, slowing at the borders; white outline brightens, settles | Nothing |
| 1.7 s | "19" rolls to "20" | `.success`, only for a new country |

- API: engine camera; `contentTransition(.numericText(value:))` ([docs](https://developer.apple.com/documentation/swiftui/contenttransition.md)); `sensoryFeedback`. Try the spread as a growing mask in a custom map layer; fall back to a 0.5 s opacity fade.
- City in a country already coloured: pin, tap, done, under 1 s.
- Reduce Motion: globe cross-dissolves to the new view; colour fades in place; haptics stay. Apple lists spinning as a trigger to replace, and dissolve, highlight fade and colour shift as [replacements](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/reduced-motion-evaluation-criteria).
- **Change to the current mockup:** 05-added.png floats a large sticker over the globe. The owner asked for no stickers on that map. Show the place name and count only; send the stamp to Passport, whose tab icon dips once.

**2. The stamp that lands** (0.6 s, ours)
- Trigger: first time Passport opens after a new country. Several waiting: they land 0.12 s apart, only the last has the full thud, 1.5 s total at most.
- 0 to 0.18 s: stamp falls from 1.35x to 1x, speeding up. 0.18 s: dead stop; the *page* gives (0.985x, back over 0.25 s). 0.18 to 0.6 s: ink darkens unevenly from 60% to full. Rest tilt is random, 2 to 7 degrees, fixed per stamp.
- A [published stamp recipe](https://vp0.com/blogs/loyalty-punch-card-stamp-animation-swiftui) overshoots (2.2x to 1x, damping 0.5). We advise against: rubber stops dead, and bounce makes it a toy badge.
- Haptic: a custom pattern file ([AHAP](https://developer.apple.com/documentation/corehaptics/representing-haptic-patterns-in-ahap-files.md)). Hit: intensity 1.0, sharpness 0.3. Under it, 0.09 s continuous, 0.4 falling to 0. At 0.07 s, a small crisp lift: 0.3, sharpness 0.7. The thud sound goes in the same file as an `AudioCustom` event, so they start together. Fallback: `.impact(weight: .heavy)`.
- API: `KeyframeAnimator` ([WWDC23](https://developer.apple.com/videos/play/wwdc2023/10157/)). Reduce Motion: fade in, keep the thud.

**3. Colour in your world**
- Empty blue globe above, search field and a short row of likely countries below. No tour, no permission.
- Each add: colour in 0.25 s, count rolls, light tap, next note. No flight, no stamp. Notes climb about eight steps, then turn back down.
- Finish: globe pulls back 1.2 s to show it all; one `.success`; Passport tab dips.
- Later rule: a second add within 3 s of the first uses this quick form.

**4. Two things worth posting**
- One Share button on Passport opens a full-size preview; swipe between story poster (1080 x 1920), square map, and see-through sticker. Copy and Share only.
- Poster: huge number, colour bands, country names. No ad line; app name small at the foot.
- Sticker: hold any stamp, it lifts, then Copy or Share. Strava users reach it by [copy, then paste into the Story](https://www.tomsguide.com/wellness/fitness/stop-screenshotting-your-runs-this-hidden-strava-feature-looks-much-cleaner-on-instagram).
- API: `ImageRenderer`, `Transferable`, `ShareLink` with a [`SharePreview`](https://developer.apple.com/documentation/swiftui/sharepreview.md) reading "19 countries, 23 states". `.impact(weight: .medium)` on lift. No sound.

**5. Widgets that are posters**

| Size | Shows |
|---|---|
| Small, StandBy | "19 countries" and nothing else |
| Medium | World map, countries in continent colours |
| Large | The Passport count poster |
| 4x6 (new on iPhone in iOS 27) | Poster plus state tiles |
| Lock Screen circle | 19 |
| Lock Screen rectangle | State tiles, filled or hollow; colour not needed |

- Live maps are [not allowed in widgets](https://useyourloaf.com/blog/showing-maps-in-widgets) and snapshots omit overlays, so draw our own flat map from border data.
- In tinted and clear modes the system removes the background ([Widgets](https://developer.apple.com/design/human-interface-guidelines/widgets.md)): the number must work without the bands. StandBy also removes it.
- Reload only when a place is added. Tap opens the matching tab. Number change animates under 2 s, Apple's limit.

## Moments map

| Moment | One treatment | Haptic | Sound |
|---|---|---|---|
| First launch | Colour in your world; no tour | Light tap each | Rising notes |
| Add a city | Pin drops, city count rolls, under 1 s | Light tap | Pin tap |
| New country | Colour pours in; stamp waits in Passport | Tap, then success | Pin tap |
| New state | State fills in 0.4 s; its tile flips from hollow to solid | Tap | Pin tap |
| Continent done | Globe turns once; foil stamp | Thud, then success | Thud, three-note phrase |
| 50th state | All tiles flip west to east in 1.2 s, then a gold foil stamp and a poster to share | A tick per column, then thud | Climbing notes, thud |
| Open Passport, nothing new | Nothing. It is simply there | None | None |
| Open Passport, new stamp | Stamp lands | Thud | Thud |
| Sharing | Chosen item lifts off the page | Medium tap | None |

Tab changes, pull to refresh and scrolling: system behaviour, nothing added. The app is local, so there is nothing to refresh. **Empty states:** a hollow outline where the first stamp goes and one plain line, such as "Your first stamp goes here."

## Building notes

- **Haptics.** Use `sensoryFeedback` for everything except the thud. It has no custom patterns; those need Core Haptics ([list](https://developer.apple.com/documentation/swiftui/sensoryfeedback.md)). We found no headline haptics news in Apple's iOS 26 or 27 SwiftUI update notes, though press and release types now appear in the list.
- **Restraint.** Apple's audio-haptic team: imagine using it 100 times and remove what grates ([WWDC19](https://developer.apple.com/videos/play/wwdc2019/810)). Same feel, same meaning, always. Offer one switch for sounds and one for haptics.
- **Sync.** Any lag breaks the illusion (same talk). Sound and haptic need not share a rhythm: for Apple Pay, two simple taps beat copying the sound.
- **Sound.** Record it ourselves (a real rubber stamp costs little) or use Freesound under CC0 or, with credit, CC BY; its [non-commercial licence](https://freesound.org/help/faq) is out. (Not Boring) suggests 8 to 12 variations of common sounds; three with random pitch will do. Use the Ambient audio category: it obeys the silent switch and does not stop music ([Playing audio](https://developer.apple.com/design/human-interface-guidelines/playing-audio.md)).
- **The plus button.** iOS 27 adds a "prominent" tab role that sits apart at the trailing end of the tab bar ([SwiftUI updates](https://developer.apple.com/documentation/updates/swiftui.md)). It is the standard replacement to try for the yellow circle, but probably not draggable, so choose between it and idea 6.
- **Siri.** Apple's Maps schemas cover navigation, not places visited ([list](https://developer.apple.com/documentation/appintents/app-schema-domain-maps.md)). Free-form custom requests are developer preview only, [off for App Store builds](https://developer.apple.com/documentation/appintents/siri-ai-developer-preview.md). Ship the App Shortcut; the phrase must include the app's name.
- **Skip in version one.** Live Activities (nothing starts and ends), Watch app, App Clip, "next stamp" widget (invents homework), web link to a map (needs a server), shipped posters.

## What to avoid

- **Sound as the only signal.** (Not Boring) puts 50 to 60% of phones on silent ([source](https://notbor.ing/words/the-sound-of-software)).
- **Background location for "somewhere new".** It needs Always permission, which Apple says to avoid where possible ([guide](https://developer.apple.com/documentation/bundleresources/choosing-the-location-services-authorization-to-request.md)). A developer also reports visit detection failing on some phones since iOS 26 ([forum](https://developer.apple.com/forums/thread/807301)). Apple Maps' own automatic list was reviewed as [missing and mislabelling places](https://www.tomsguide.com/phones/iphones/ive-tried-out-the-biggest-addition-to-ios-26-maps-heres-what-i-like-and-what-i-dont).
- **Tilting the phone to move things.** Apple advises against it outside games and says motion data needs a permission prompt ([source](https://developer.apple.com/design/human-interface-guidelines/gyro-and-accelerometer.md)). A finger or scroll gives the same sheen.
- **Celebrating every add.** Entering 60 old trips with a two-second flourish each would be punishment. Let people cancel motion.
- **An icon that changes itself.** Commenters said Duolingo's moody icon made them delete, or want to delete, the app ([report](https://www.ghacks.net/2023/10/20/why-is-there-melting-duolingo-app-icon/)).
- **Reusing shake.** On iPhone it means undo ([source](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo.md)). No shake easter egg.
- **Lost or awkward edits.** Reviews of [Visited](https://apps.apple.com/us/app/visited-map-where-ive-been/id846983349) complain of re-entering trips; of Been, that deleting is harder than it should be. Both want small countries easier to see, which also affects our colour moment: zoom until tiny countries read.
- **Confetti.** Earlier research already rejected it; the coloured country is better.

## Evidence

| Source | Useful fact |
|---|---|
| (Not Boring) Habits | Press and hold, slow swell, "ka-thunk"; haptic pattern derived from the sound file. Apple's article reports thousands of iterations |
| Things 3 (older review) | Haptics on lifting a task, on the plus button, on pulling to search. Few and physical |
| WWDC21 haptics session | A 500 ms transformation felt right only once sound and haptic had the same shape |
| CapWords (2025 award) | Tiny animation hides processing time; click, motion and sound together |
| Apple Design Awards 2026 | Announcement praises "playful interactive elements" in one winner; never mentions haptics or widgets |
| Spotify Wrapped analysis | Argues people share to show both belonging and difference. Opinion, not data. Hence country names on our poster |
| Duolingo widget | Half of widget users have streaks over six months; correlation only, its own figures |
| Stamped! | A small rival already has tilted, dated stamps with a haptic |

## Not verified

- Every timing and haptic value marked ours; none has been felt on a phone.
- Spreading colour inside a country on Mapbox or MapKit.
- Haptics in Flighty, Duolingo, Amie, Family, Lumy, Clear, CARROT, Halide, Opal, Retro and Honk: found no reliable account of where they fire. Someone should feel them on a phone.
- 4x6 widgets: Apple's WWDC26 session says iOS 27 has them; its guidelines table still says iPhone is unsupported. Trust the session, test it.
- Whether basic tilt data triggers a prompt in practice, and whether Core Haptics audio follows the Ambient setting.
- `ImageRenderer`, `ShareLink` and TipKit details: from memory or search listings.
- Sticker size limits; Polarsteps, Apple Invites and Retro sharing.
- Many pages came through a reader that summarises, so recheck exact figures before quoting. One group of fetches was refused by a shared limit; most were retried, but one design article was not.
- No page tried to give me instructions.

## Sources

Linked above, plus: [Playing haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics.md), [WWDC21 haptics](https://developer.apple.com/videos/play/wwdc2021/10278), [WWDC26 widgets](https://developer.apple.com/videos/play/wwdc2026/277), [WWDC26 graphics](https://developer.apple.com/videos/play/wwdc2026/322/), [WWDC26 iOS guide](https://developer.apple.com/wwdc26/guides/ios/), [WWDC26 SwiftUI guide](https://developer.apple.com/wwdc26/guides/swiftui/), [App Intents updates](https://developer.apple.com/documentation/updates/appintents.md), [alternate icons](https://developer.apple.com/tutorials/data/documentation/xcode/configuring-your-app-to-use-alternate-app-icons.md), [MSSticker](https://developer.apple.com/documentation/messages/mssticker.md), [Habits](https://developer.apple.com/news/?id=9ab1g4r3), [Sound advice](https://developer.apple.com/news/?id=k8jj66ki), [CapWords](https://developer.apple.com/articles/capwords), [Design Awards 2026](https://www.apple.com/newsroom/2026/06/apple-reveals-winners-of-the-2026-apple-design-awards/), [satisfying checkbox](https://notbor.ing/words/the-most-satisfying-checkbox), [Strava stickers](https://www.bikeradar.com/news/strava-sticker-stats-spring-2025-updates), [Wrapped analysis](https://theconversation.com/the-marketing-genius-of-spotify-wrapped-270135), [4x6 widgets](https://androidauthority.com/ios-27-extra-large-widgets-3675846), [Stamped!](https://georgeclinkscalesdev.com/stamped.html), [Flighty Passport](https://flighty.com/passport), [Globe](https://apps.apple.com/us/app/id6451071849), [Apple Sports cards](https://www.macrumors.com/2025/04/18/apple-sports-app-game-card-sharing), [Clear, TechCrunch](https://techcrunch.com/2024/01/08/an-original-app-store-innovator-clear-relaunches-its-swipeable-to-do-list-app-with-in-app-perks), [Clear 2, The Verge](https://hn.jakechampion.name/reader/https://www.theverge.com/2024/1/8/24026950/clear-2-to-do-list-app-iphone-ipad), [Clear, MacStories](https://www.macstories.net/stories/clear-an-interview-with-impendings-phill-ryu/), [Things study](https://blakecrosley.com/blog/design-study-things) (author's reconstruction), [apps with heart](https://www.revenuecat.com/blog/growth/apps-with-heart.md), [delighters](https://uxdesign.cc/designing-product-delighters-people-remember-and-share-d7efd29a0379) (introduction only).
