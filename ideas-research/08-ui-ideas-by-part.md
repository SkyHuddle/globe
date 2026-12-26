# New UI ideas, by part of the app

I opened 42 web pages on 25 December 2026; two turned out to have nothing useful. They came through a summarising reader, often as stored copies, so I read words, not screens. The earlier notes already cover rival trackers and their complaints, sticker looks and peeling, stamp feel, sounds, sharing, widgets, map engines and zoom levels, list layouts and Liquid Glass measurements. Thin spots were how to aim at things on a globe, a country's own page, moving around inside the booklet, what may sit at the bottom of the screen, and the first minute. These ideas target those. "Mine" marks my judgement; all costs are my estimates.

## 1. Map and globe

1. **The globe turns under a fixed ring.** While you drag, a small ring shows at the centre. The country beneath it lights up and its name and your cities appear below: "Portugal, 6 cities". Malta needs no precise tap.
   - From: Radio Garden, where bringing a dot into the centre circle starts that station ([Digital Trends](https://digitaltrends.com/mobile/radio-garden-offers-a-fun-way-to-explore-stations-of-the-world/)).
   - Cost: medium. Risk: clutter, so hide the ring when the globe is still.
2. **The map never fully leaves.** Pull Places or a country right up and a strip of globe stays at the top. Tap it to go back.
   - From: Google Maps on iPhone, which keeps a thin strip behind the status bar and closes with an X ([9to5Google](https://9to5google.com/2025/03/07/google-maps-iphone-sheet-redesign/)).
   - Cost: cheap to medium. Risk: Apple's own full-height sheet covers the map, so this needs a custom height.
3. **Places you return to look heavier.** One visit is a small pin; ten visits is a bigger one.
   - From: Flighty's past-flights map, where thicker lines mean more frequent routes ([App Store](https://apps.apple.com/app/id1358823008)).
   - Cost: cheap. Risk: home dominates; cap it at three sizes.

## 2. Places and a country's page

1. **A colour strip tied to the list.** Above Places sits one thin bar of coloured blocks, one per country, wider for more cities. Scroll the list and the strip follows; drag the strip and the list jumps.
   - From: Fantastical's DayTicker, where strip and list move each other ([MacStories](https://www.macstories.net/reviews/fantastical-for-iphone-review/), an older review).
   - Cost: medium. Risk: narrow blocks are hard to hit, so drag rather than tap, and show the name while dragging.
2. **"How big is it, really?"** A country's page opens with its outline at true scale beside your home state or country. Drag one over the other.
   - From: [The True Size](https://thetruesize.com/), where you drag and rotate countries to compare them. An iPhone app doing this has 4.7 from 481 ratings ([App Store](https://apps.apple.com/app/id6754521525)).
   - Cost: medium. Risk: needs equal-area outlines; a stretched map would be wrong.
3. **First time, last time.** The page leads with two facts, "First 2016, last 2024", and the city list can be ordered by either.
   - From: eBird's place pages, which switch between "last seen" and "first seen" ([eBird help](https://support.ebird.org/en/support/solutions/articles/48000961496)).
   - Cost: cheap. Risk: needs dates. Without them, show only the cities.

## 3. Passport

**Read this first.** Stampie already sells much of the booklet: cover colours, cover stickers, realistic page turning, and two pages side by side on iPhone Duo ([App Store](https://apps.apple.com/app/id6752670353), copy from 11 November). A page turn alone won't stand out. Moving through the book and the sticker art can.

1. **Pinch out of the book.** On a page, pinch a little and every page lies flat in front of you. Keep pinching and the book closes and drops back onto the map. One movement, reversible halfway.
   - From: Paper, where "a small pinch would take you back to your pages and a big pinch" to the row of journals ([(Not Boring)](https://notbor.ing/words/paper-at-10)).
   - Cost: medium to big. Risk: hidden. Apple says custom gestures should supplement, not replace, a Back button ([Gestures](https://developer.apple.com/design/human-interface-guidelines/gestures.md)), so keep a Close button.
2. **Add from the page, stay on the page.** Each page has one quiet "add" spot. Add Chile there and its sticker lands there, without throwing you to the map.
   - From: a Flighty fix. Adding a past flight from Passport now keeps you there "so you can keep filling in your history" ([App Store](https://apps.apple.com/app/id1358823008)).
   - Cost: cheap. Risk: none serious.
3. **Drag to rearrange, using Apple's own tool.** Hold a sticker and its neighbours shift aside.
   - From: iOS 27, which adds drag-to-reorder for any layout. Apple's demo is a sticker collection ([WWDC26](https://developer.apple.com/videos/play/wwdc2026/269?time=896)).
   - Cost: cheap on iOS 27. Risk: it reorders positions; it doesn't allow free overlapping. iOS 26 needs another way.

## 4. Getting around

**What Apple's rules say about the bottom of the screen**

| Thing | Verdict |
|---|---|
| Tab bar | For moving between sections, "not to provide actions". Keep it visible except under a modal ([Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars.md)) |
| Separate circle beside the tabs | One per app; for any tab but search it needs iOS 27 ([docs](https://developer.apple.com/documentation/swiftui/tabrole/prominent.md)). It is still a tab: Apple's demo is a shopping cart. Using it for "add" stretches the rule |
| Capsule above the tabs | Allowed; Music's mini player ([docs](https://developer.apple.com/tutorials/data/documentation/swiftui/view/tabviewbottomaccessory(content:).md)) |
| Bottom sheet over a map | Allowed, but one sheet at a time ([Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets.md)). Search then moves to the top, as in Stocks ([WWDC26](https://developer.apple.com/videos/play/wwdc2026/292)) |
| Bottom toolbar | Allowed, for actions and search |

1. **Two tabs: Map and Passport.** Places becomes the list view of the map, one switch away, because it is the same information. The plus is a normal button, not a tab.
   - From: Apple Photos dropped tabs in iOS 18, then returned with exactly two ([MacRumors](https://www.macrumors.com/guide/ios-26-photos-app)). MacStories found two-item bars well sized ([review](https://www.macstories.net/stories/ios-and-ipados-26-the-macstories-review/3)). Flighty introduced a glass tab bar with My Flights, Friends and Passport in March 2026 ([version history](https://scout.appaloosa.io/apps/ios/com.flightyapp.flighty/history)).
   - Cost: cheap. Risk: Apple has no official pattern for tabs plus an add button; one designer calls a floating button the least bad choice ([Ryan Wesley](https://www.ryanwesley.com/ios-26-tab-bar-beef)).
2. **No tabs: one sheet on the globe** (the `02-one-sheet` mockup). Bolder, and suits a map.
   - From: Apple Maps and Find My. Asked about this pattern, an Apple engineer called it subjective and pointed to tabs or a standard navigation stack ([forum](https://developer.apple.com/forums/thread/794346)).
   - Cost: medium. Risk: Add must replace the Places sheet, never stack on it.
3. **The passport opens as a full-screen object.** Tap the book, it grows to fill the screen, and Close shrinks it back.
   - From: Apple suggests full-screen views over sheets for immersive content and longer tasks (Sheets, above).
   - Cost: medium. Risk: in `01-passport-in-your-pocket` the book sits on the home indicator. A swipe up there leaves the app, so make it a tap and lift it clear (mine).

**My pick:** build 1, with 3 for the passport. Draw 2 beside it before deciding.

## 5. Adding a place and the first minute

1. **Start with home.** The only first question is "Where's home?" Answer, the globe turns, your state and country fill in, and the first sticker is in the book. Nobody starts at zero.
   - From: a car-wash study. Cards with two of ten stamps already filled were completed by 34%, against 19% for eight blank spaces, with the same washes needed ([Coglode](https://www.coglode.com/nuggets/endowed-progress-effect)).
   - Cost: cheap. Risk: one old study in another setting; some people won't count home, so allow a switch.
2. **Tap Spain, and Portugal appears.** A screen of country stickers. Tap one and it flies to the globe; its neighbours take the empty place. The sheet follows your travels instead of listing 200 names.
   - From: Apple Music's genre bubbles, where a reader says held bubbles are replaced by new ones ([Cult of Mac](https://www.cultofmac.com/news/apple-musics-setup-screen-is-short-a-few-bubbles)). Neighbours are my addition.
   - Cost: medium. Risk: that article's complaint was missing choices, so keep search on screen.
3. **Write it as you'd say it.** Type "Rome, Florence and Venice 2019". Each word it recognises lights up and drops onto the map as a pin before you save.
   - From: Fantastical, whose recognised words animate into the event as you type (review above).
   - Cost: medium. Risk: Paris, Texas. Show the match and let people tap to change it.
4. **Move the world, not the pin.** To drop a pin, it stays in the middle while you slide the map beneath, and the place name updates live. Reuses the ring from part 1.
   - From: Radio Garden, as above.
   - Cost: cheap once the ring exists. Risk: offer a long press too.

## Checked today

- **Still true:** tabs are for navigation, not actions; any one tab can be the separate one in iOS 27; search moves up when a sheet holds the bottom; Photos has two tabs.
- **Needs updating:** the notes list Stampie's covers, stickers, page turn and Duo spreads piecemeal. Together they are nearly our booklet concept.
- **New:** Flighty now has a tab bar.
- **Easier now:** iOS 27 allows swipe-to-delete in any scrolling layout, so coloured country blocks needn't be a standard list (WWDC26 session in part 3).

## Not verified

- I saw none of these apps running.
- Flighty's tab bar date comes from a third-party version tracker. The App Store summary tied it to a different version.
- That Maps and Find My stack sheets is a developer's description in the forum question.
- "A swipe up leaves the app" is general iPhone knowledge, not from a page.
- Apple's 2026 design gallery returned no app details, so its examples are unread.
- No idea has been drawn or tested. No page tried to direct me.
