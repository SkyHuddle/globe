# Mockup spec sheet

Canvas 402 x 874 pt, 3x (1206 x 2622 px). iPhone 17 Pro, iOS 27, dark. Checked 25 Dec 2026.

Source codes: **[A]** Apple's words or tables. **[M]** measured or reported by a named third party. **[I]** my inference. **[?]** common design-kit value or general knowledge, not confirmed. Numbers in the sources list are given as (n).

| Element | Value (pt) | Src |
|---|---|---|
| Safe area | top 62, bottom 34, sides 0 | M (12) |
| Status bar | 54 high; the safe area is 8 lower | M (12) |
| Dynamic Island, empty | 125 x 36.7 at x 138.5, y 14, full capsule, pure black | M (13), read on a 16 Pro |
| Screen corner radius | 62, continuous curve | M (14) |
| Home indicator | 144 x 5 at x 129, y 861 (8 from the bottom) | ? (15) |
| Side margin | 16 at 402 wide; 20 only on 420 and 440 wide phones | M (16) |
| Navigation bar | y 62, 54 high. Buttons sit in the first 44 (y 62 to 106); content starts at y 116 | M (17), position I |
| Toolbar button | 44 x 44 glass circle; groups are 44-high capsules | A for 44 hit area, shape I |
| Tab bar | 62 high, radius 31, 21 from sides and bottom: y 791 to 853 | M (18, 19, 20) |
| Tab bar width | 86 per tab + 8, centred: 3 tabs 266, 4 tabs 352; 5 tabs fill 360 | M (20), sums I |
| Selected pill | 94 x 54, radius 27, 4 inside the bar | M (20) |
| Tab icon and label | icon fits a 40 x 30 box; label 10 pt, about semibold | M (18, 21), weight ? |
| Partial-height sheet | inset 8 left, right and bottom: x 8, width 386, bottom edge y 866 | M (22), Maps, iOS 27.2 |
| Its corners | top 36. Bottom: 54 = 62 - 8 by Apple's concentric rule | M (22) / I |
| Full-height sheet | inset 0, bottom radius 0, opaque background | A (4) + M (22) |
| Grabber | about 58 x 4, 5 below the sheet top, about 22% white in dark | M (22); Apple's kit says 60 x 4 (21) |
| Grouped list card | radius 26, row 52 min, 16 inside padding, separator inset 16 both ends | M (16) |
| Switch | 63 x 28 measured (16); 64 x 28 in Apple's kit (21) | M |
| Segmented control | 32 high (large: 50) | M (21) |
| Large glass button | 50 high capsule; default 34 | M (18) |
| Touch target | 44 x 44 default, 28 x 28 minimum | A |
| Space between controls | about 12 around bezelled, 24 around bezel-less | A |
| Smallest text | 11, default 17. System tab labels at 10 are the exception | A |
| Backgrounds, dark | base #000000; elevated #1C1C1E, then #2C2C2E, #3A3A3C | M (23) |
| Text, dark | #FFFFFF; #EBEBF5 at 60%; at 30%; quaternary at 16-18% | M (23), last ? |
| Separator, dark | #545458 at 60%, or #38383A opaque | M (23), first ? |
| Accent | system orange, dark: **#FF9230** (increased contrast #FFA056) | A |

Apple does not publish the bar, sheet, island or glass numbers. **Do one overlay check against a real iOS 27 screenshot before locking the drawing script.**

---

# What changed in iOS 27 (many write-ups still describe iOS 26)

1. **The glass looks different.** Apple: it "diffuses content behind it much more effectively" and has "a darkened edge with brighter specular highlights" (8). Draw more blur, a thin dark rim and a crisp highlight, not the watery iOS 26.0 look.
2. **A system slider**, Settings > Appearance > Liquid Glass, runs from ultra clear to fully tinted (8, 24). MacStories finds the new default more tinted than iOS 26's Clear. Draw the default.
3. **Search is back inside the tab bar by default** (24, 25). The separate circle still exists as a "prominent tab". Apple says to use it when a tap should raise the keyboard at once, as in Phone (7).
4. **Any one tab can be the separate, prominent one**, and it stays visible when the bar minimises (5). Apple's demo is a shopping cart: a place, not an action (6).
5. **Scroll edge effects were redrawn.** The automatic style "provides its own visuals for additional clarity", and `.soft` "no longer matches the default system appearance" (5). A June beta write-up saw a harder blur with a bottom border at the top, and nothing at the bottom (26). Release look not verified.
6. **Selected tab pill in dark mode:** the same beta write-up says it is now *darker* than the bar, not lighter as in iOS 26 (26). MacStories says only that it is much more readable (24). Check a screenshot.
7. **No opting out** of the new design once built with Xcode 27 (8).

---

# 1. Liquid Glass

**Optics [A, 2].** Apple calls it a "digital meta-material that dynamically bends and shapes light". Defining cue: **lensing**, light bending at the edge, where older materials scattered light. Its layers:
- *Highlights* follow the shape, travel around the rim and sometimes respond to device motion.
- *Shadow* gets stronger over text and weaker over a plain light background.
- *Size matters.* Larger glass (menus) looks thicker: deeper shadow, more lensing, softer scattering.

**Light or dark flip [A].** Small elements (navigation and tab bars) flip with what is behind them, and their glyphs flip too. Large ones (menus, sidebars) adapt but do not flip.

**Where to use it [A, 1].** It is "a distinct functional layer for controls and navigation elements".
- "**Don't use Liquid Glass in the content layer.**" Exception: a slider or switch knob while touched.
- "Always avoid glass on glass" (2). On top of glass, use fills, transparency and vibrancy.
- At rest, no headline should be cut by a bar (2).

**Regular or clear [A].** Never mix them. *Regular* blurs and adjusts brightness and works anywhere; most system parts use it. *Clear* is only for elements over rich media, where a dimming layer does no harm and what sits on top is bold and bright. Over bright content, add a dark layer of **35% opacity**.
For us: regular everywhere. Clear only for controls over a full-screen photo or the recap video.

**Tint [A].** Glass has no colour of its own. Colour the *background* of the one primary action, not several controls. Tinted glass still varies with what is behind it; a flat opaque fill looks wrong (2).

**Standard materials** (ultra-thin, thin, regular, thick) are Apple's answer *inside* the content layer.

**Drawing recipe [I]**, not Apple values:
- Background blur of about 12 to 20 pt, saturation up slightly.
- Dark neutral fill, about 45 to 60% over dark content.
- Edge band of 3 to 6 pt where the background is displaced inward.
- Outer hairline of black at about 25%.
- Inner top-left highlight of white at 35 to 50%, fading round and returning faintly at bottom right.
- Wide, faint shadow: y 4 to 8, blur 20 to 30, black 15 to 25%.

Apple's Figma kit reportedly uses frost 6, refraction 0.7, depth 30 for most controls (27).

**Concentric corners [A, 3].** Three shape types: fixed; capsule (radius = half the height); concentric (radius = parent radius minus padding). On phones, near the screen edge, Apple says to use "a capsule with extra margin". So the tab bar is a capsule, while a photo inside a card must be concentric: card radius 26 with 8 padding gives a photo radius of 18.

**Scroll edge effect [A].** It replaces bar backgrounds. "Scroll edge effects are not decorative"; use one only where content really scrolls under floating controls, and one per view. In a mockup: at the top of a page, draw none; scrolled, draw a soft blurred band behind the status bar and toolbar. Never a solid bar.

---

# 2. Tab bar

- Floating glass capsule. Content runs behind it to the bottom of the screen.
- **Filled** icon above a **one-word** label, on every tab [A]. Unselected items are near-white, not grey [A: monochrome by default]. The selected one takes the accent, inside a pill.
- "Use a tab bar to support navigation, not to provide actions." It stays visible while navigating; only a modal covers it. Fewer tabs is better [A].
- **Minimised:** collapses to a small circle with the current tab, bottom left; the accessory drops inline beside it; a prominent tab stays bottom right (Music) [A, 1].
- **Accessory:** a glass capsule above the bar, for things that persist across the whole app, like a mini player. Apple: avoid screen-specific actions there (3).

**How many for us [I]:** three or four. Three gives a neat 266 pt centred capsule and shows more of the globe.

## The "add" action

A round plus beside the tab bar is common in third-party apps but is **not an Apple pattern**. The HIG bars actions from tab bars. Developers get the look by misusing the search or prominent tab, which VoiceOver then announces as a tab (19). Options, best first:
1. **"+" at the top right**, as a glass toolbar button. Fully standard with a tab bar. Best for us: photos fill the globe by themselves, so adding by hand is rare.
2. **No tab bar.** Notes puts a search field and compose button at the bottom (28); Reminders and Journal also have a prominent bottom button (29). This also suits a Maps-like globe with a sheet.
3. A custom floating button. Possible, but it reads as an Android habit [I].

## Apple's own apps

| App | Structure | Src |
|---|---|---|
| Music | Tab bar, mini player accessory, minimises on scroll, search tab | A |
| Apple TV | Search as a normal tab with a browsing page | A (7) |
| Photos | Library and Collections tabs, plus search (separate in iOS 26; Apple's apps now use the unified style) | M (30, 24) |
| News | Has a search tab | M (29) |
| Journal | Prominent add button at the bottom | M (29) |
| Maps | Full-bleed map, floating glass buttons, card with search field at the bottom | A (1, 4) |
| Stocks | A sheet holds the bottom, so search moves to the **top toolbar**: the precedent for globe plus sheet | A (7) |

---

# 3. Toolbars and navigation

- Bars have **no background**. Items float in glass groups. Image buttons share one capsule; text buttons, Done, Close and prominent buttons each get their own (4).
- At most **three groups** [A]. Never put a text button and a symbol in one capsule.
- **Back is a glass circle with a chevron only.** The HIG shows the "< Back" capsule as wrong. Close is an X, Done a tinted checkmark.
- Toolbar symbols are **outline**, without their own circles, in monochrome. One tinted primary action at most, on the trailing side.
- **Large title:** 34 pt, bold, left-aligned, under the button row; it scrolls with the content (4). Inline titles are 17 pt semibold, centred. Keep titles under 15 characters [A], and never use the app name.
- iOS 26 added a small **subtitle** under the title (4), good for "14 countries".
- **Over a hero photo:** the image runs to the very top, behind the status bar. Buttons stay glass circles. Shade the top of the photo so the clock stays readable. Never add a bar.

---

# 4. Sheets, and our city place card

- Detents: *medium* (about half height), *large*, or custom [A].
- Apple (4b): partial sheets are "inset by default with a Liquid Glass background. At smaller heights, the bottom edges pull in, nesting in the curved edges of the display." Going to full height, glass becomes opaque and anchors to the screen edge.
- **Modal** sheets dim what is behind. **Non-modal** ones, like Maps, do not. Our place card is non-modal: **no dimming**, and the map stays live.
- Show a **grabber** on resizable sheets [A]. In modal sheets, Cancel or Close sits top left and Done top right.
- **Maps removes its floating buttons as the sheet expands**, so glass never overlaps glass (4). Keep our map controls above the card, and hide them once it is expanded.
- Keep the selected place visible above the card [A].
- Inside a glass sheet, use plain fills for buttons and tiles, not more glass.
- Maps' smallest card is inset further, about 28 pt (22).

---

# 5. Typography

| Style | Size / leading | Weight / emphasised | SF Pro tracking (pt) |
|---|---|---|---|
| Large Title | 34 / 41 | Regular / Bold | +0.40 |
| Title 1 | 28 / 34 | Regular / Bold | +0.38 |
| Title 2 | 22 / 28 | Regular / Bold | -0.26 |
| Title 3 | 20 / 25 | Regular / Semibold | -0.45 |
| Headline | 17 / 22 | Semibold | -0.43 |
| Body | 17 / 22 | Regular / Semibold | -0.43 |
| Callout | 16 / 21 | Regular / Semibold | -0.31 |
| Subhead | 15 / 20 | Regular / Semibold | -0.23 |
| Footnote | 13 / 18 | Regular / Semibold | -0.08 |
| Caption 1 | 12 / 16 | Regular / Semibold | 0 |
| Caption 2 | 11 / 13 | Regular / Semibold | +0.06 |

All [A], default text size.

- iOS 26 type is "bolder and left-aligned" in key moments (3).
- Avoid Ultralight, Thin and Light [A].
- **Families:** SF Pro for everything; Rounded for soft elements; New York (serif) for an editorial voice; SF Mono for code; Condensed and Expanded widths exist. [I] At most, New York for one memory quote or Expanded for one big number.
- **Numbers [I]:** tabular digits where values line up or change; proportional for a single large figure.

## Making Inter pass for SF Pro

Measured here: Inter's capitals are 0.728 em tall and its x-height is 0.546 (Inter Display 0.516). iOS reported 14.09 and 10.44 for the system font at 20 pt, so 0.705 and 0.522 (31). **Inter at the same point size looks about 3% too big.**

1. Draw at **0.97 x the SF size**: 17 becomes 16.5, 34 becomes 33. Keep SF's leading.
2. Below 20 pt use **Inter**; from 20 pt use **Inter Display** [I].
3. **Do not copy the SF tracking column.** It belongs to SF's own spacing. Inter's published (version 3) formula gives, in points: 11: +0.05, 13: -0.04, 15: -0.13, 17: -0.22 (32). For Inter Display start at 0 and tighten to about -0.01 em for bold titles [I].
4. Turn on tabular figures (`tnum`) and contextual alternates (`calt`) for the clock.

I found no closer free face. The real app must use the system font.

---

# 6. Colour and legibility

- Dark mode has *base* and *elevated* backgrounds: things in front are **lighter** [A]. Depth comes from that, not shadows.
- Contrast [A]: 4.5:1 up to 17 pt; 3:1 from 18 pt or bold. Aim for 7:1 for custom colours in small text.
- My sums: orange #FF9230 is 9.4:1 on black and 7.6:1 on #1C1C1E, so it works as text. Secondary text is 6.4:1 on black. **Tertiary text is only about 2.3:1: never use it for something people must read.**
- **White on orange is 2.2:1, black on orange 9.4:1. Put black glyphs and text on orange buttons.**
- One meaning per colour [A]: if orange means "tappable or selected", never use it as decoration.
- With colourful content, Apple prefers monochrome bars [A]. Over photos, keep glyphs white and save orange for the selected tab and one primary action.
- A permanently dark app is allowed "in rare cases", including immersive media [A].

**Text on glass over a bright photo:** regular glass, not clear; white semibold; darken the photo locally behind the control. Text placed straight on a photo needs a gradient in the photo, never a text shadow.

---

# 7. Maps and photos

- Use the **muted** map style when your own content matters more [A]. Maps itself switches to dark controls over satellite imagery [A], as our globe should.
- **Cluster** overlapping pins into one pin with a number; it splits as you zoom [A].
- Selected pins need a distinct shape or outline, **not colour alone** [A]. Pin text: two to three characters [A].
- If Apple's map is used, the Apple logo and legal link must show: 7 pt side padding, 10 above and below, 10 above the card's lowest position [A]. **A city map without them is an easy tell.**
- Map controls: a vertical 44-wide glass capsule at the right, 16 from the edge [I].
- Photo grid: edge to edge, square corners, hairline gaps about 2 pt; rounded corners only for album-style cards [?].
- Full-bleed art extends beneath bars; hide the status bar only for full-screen media [A].

---

# 8. Motion a still should imply

- **Zoom from the source** (4): pin to card, thumbnail to photo. Show the same image in both frames, same crop.
- Menus and sheets **morph out of the button** that opened them.
- Glass "materializes", it does not fade (2). Symbols bounce or swap (Magic Replace).
- **Haptics [I]:** selection ticks while scrubbing years, light impact when the globe snaps, success at import end.
- **Reduce Motion [A]:** crossfades instead of globe fly-ins and depth moves, tighter springs, no animated blurs.

---

# 9. Accessibility to design now

- **Dynamic Type:** text up to at least 200% [A]. Mock one screen at a large size, with side-by-side items stacked.
- **The globe needs a non-visual version** [I, from A]: a list of places, a one-sentence summary ("14 countries, most visits in Italy"), adjustable zoom and custom actions. Apple recommends custom actions for controls that move in two dimensions (33), and Audio Graphs for charts.
- **Reduce Transparency:** frostier glass. **Increase Contrast:** mostly black or white elements with a contrasting border (2). Draw one mockup of each.
- **Differentiate Without Colour:** visited or unvisited needs a fill, texture or icon as well as orange. Apple names blue and orange as a difficult pair.
- Offer a button for every gesture. Recap video: playback controls and captions [A].

---

# 10. Checklist: signs a mockup is not a real iOS 26+ app

**Hardware and status bar**
- [ ] Island is not 125 x 37 at y 14, is dark grey, or has a visible camera
- [ ] Old notch, or time and icons not centred on the island's height (about y 32)
- [ ] Carrier text, wrong Wi-Fi, signal or battery shapes, or a low colon in the clock
- [ ] Screen radius not 62, or circular instead of continuous corners
- [ ] Home indicator missing, coloured or the wrong length; content stopping above it with a blank strip
- [ ] A black band behind the status bar

**Tab bar**
- [ ] Full-width, opaque, with a top hairline
- [ ] Touching the screen edges, or not 21 in
- [ ] Icon-only, outline icons, or two-word labels
- [ ] Unselected tabs in dim grey; selection shown by a dot, underline or glow
- [ ] A raised centre plus button, or a notch cut in the bar
- [ ] Six or more tabs, or tabs missing on a pushed screen

**Navigation**
- [ ] "< Back" as text, or a bare chevron without glass
- [ ] App logo or name as the title; a hamburger menu; a profile avatar beside "Good morning, Alex"
- [ ] A solid or tinted bar; a hairline under a bar at rest
- [ ] Circled icons inside glass circles; every button tinted
- [ ] Android's three vertical dots, left arrow or share icon

**Glass**
- [ ] Glass on cards, list rows, stats or photo tiles
- [ ] Glass on glass, such as glass buttons in a glass sheet
- [ ] "Glassmorphism": plain blur, even white 1 px border, no edge bending
- [ ] Glass over flat black, where nothing shows through and it reads as a grey pill
- [ ] Web-style drop shadow on everything; coloured glow under buttons
- [ ] Clear glass over a bright photo with no dimming

**Sheets**
- [ ] Partial sheet stuck to the edges with only its top corners rounded
- [ ] Full sheet still inset or still see-through
- [ ] Old 36 x 5 grabber; dimmed map behind a Maps-style card
- [ ] Floating controls overlapping the sheet, or two sheets stacked

**Shape and spacing**
- [ ] Cards at 8, 12 and 16 radius mixed at random; nested corners not concentric
- [ ] Old 10 pt list corners or 44 pt rows
- [ ] Buttons as small rounded rectangles instead of capsules
- [ ] Margins of 24 or 32; targets under 44

**Type and colour**
- [ ] Centred hero headline with a grey subtitle and a pill button
- [ ] Sizes outside the text styles; light weights; body under 15; text under 11
- [ ] Wide-tracked ALL-CAPS labels above every section
- [ ] Inter at full SF size with default tracking
- [ ] White text on orange; tertiary grey for real information
- [ ] Purple-blue gradients or gradient text

**Icons and content**
- [ ] Icons thinner than their text; filled and outline mixed in one toolbar
- [ ] Emoji as interface icons
- [ ] Map with no Apple logo or legal link (when Apple's map is implied)
- [ ] Stock photos that share no person, place or season; round numbers everywhere

---

# 11. Icons

| Set | Grid and stroke | Licence | Fit |
|---|---|---|---|
| **Phosphor** | 256 grid, six drawn weights including Fill and Bold | MIT (34) | **Best choice.** Real weights and a matching Fill set |
| Framework7 Icons | iOS-style, outline and filled | MIT per its site (35) | Closest shapes, but see below |
| Lucide, Tabler | 24 grid, 2 px stroke | ISC, MIT (34) | Web look; Lucide has one style only |

**Use [I]:** Phosphor Fill in the tab bar, at about 25 to 26 pt. Phosphor Regular at 22 to 24 pt in toolbars; use Bold if it looks thinner than the 17 pt semibold text beside it. Draw plain versions of the most recognisable ones (chevron, share, ellipsis, plus, magnifier).

**Caution [I]:** Framework7's glyphs look very close to SF Symbols, whatever its own licence says. Get advice before publishing them. The shipped app uses real SF Symbols, which Apple forbids in app icons and logos [A].

---

# Not verified

- Release-version look of the iOS 27 scroll edge effect and the dark selected pill. Both rest on one beta article. MacRumors reports a "uniform toolbar" on iOS (9); Apple's session names it only for macOS (8).
- Bottom corner radius of a partial sheet: 54 is Apple's rule applied by me. The measurer used 36 but had not measured a native one.
- Ionicons were not checked. Home indicator size, status bar glyph sizes and positions, the 52 pt large-title row, photo grid gaps, and quaternary text and fill opacities.
- Island position on the 17 Pro itself (measured on a 16 Pro with the same screen).
- iOS 27 layouts of Journal, News, Photos and Maps, beyond the table above. Apple Support pages gave no usable text.
- Tab label weight, and optical glyph size inside the 40 x 30 box.

**Access.** GitHub's API is closed to this session, so GitHub measurements come from the public pages through web fetch, some as stored copies. Several pages could not be read (fetch limits, errors, or refusals). No page tried to give instructions about the task.

# Sources

Apple, read directly:
1. Human Interface Guidelines, live text (developer.apple.com/design/human-interface-guidelines): materials, tab-bars, toolbars, sheets, layout, typography, color, dark-mode, maps, scroll-views, status-bars, search-fields, buttons, motion, playing-haptics, accessibility, voiceover, charts, icons, sf-symbols. Tab bars, scroll views and search fields updated 8 June 2026; layout 9 Sept 2026. Also "Adopting Liquid Glass"
2. WWDC25 219, Meet Liquid Glass
3. WWDC25 356, Get to know the new design system
4. WWDC25 284, Build a UIKit app with the new design; 4b. WWDC25 323, the SwiftUI version
5. WWDC26 278, Modernize your UIKit app
6. WWDC26 269, What's new in SwiftUI
7. WWDC26 292, Design intuitive search experiences
8. Meet with Apple 277, The biggest updates from WWDC26

Third parties:
9. macrumors.com/2026/06/10/how-liquid-glass-is-changing-in-ios-27
12. useyourloaf.com/blog/iphone-17-screen-sizes
13. github.com/paulstraw/slashplayed/pull/13
14. github.com/kylebshr/ScreenCorners (reported values)
15. github.com/wishym1shy/opentitlecard/pull/63 (says its values are commonly cited, not measured)
16. github.com/JarX-Concepts/react-native-platform-components/pull/193 (iOS 26.5)
17. github.com/dotnet/maui/issues/40068
18. github.com/Dm-code-prog/liquid-glass (iOS 26.5 simulator)
19. github.com/ryanashcraft/fabbar; bar height also in developer.apple.com/forums/thread/796986
20. github.com/codenameone/CodenameOne/pull/5906 (iOS 27)
21. appetiteui.com/blog/ios-27-figma-components (reads Apple's iOS 27 Figma kit)
22. github.com/nickschot/ember-mobile-drawer/pull/110 (iOS 27.2 simulator, iPhone 17)
23. themeandcolor.com/blog/ios-dark-mode-colors
24. macstories.net/stories/ios-and-ipados-27-review/2
25. sarunw.com/posts/swiftui-search-tab-ios-27
26. designfornative.com/what-designers-need-to-know-about-ios-27 (first beta)
27. liquidglassdesign.com/blog/ios-27-liquid-glass-changes
28. macstories.net/stories/ios-and-ipados-26-the-macstories-review/6
29. ryanwesley.com/ios-26-tab-bar-beef
30. macrumors.com/guide/ios-26-photos-app
31. cloud.tencent.com/developer/article/2052942
32. d.rsms.me/inter-website/v3/dynmetrics
33. WWDC26 220, Refine accessibility for custom controls (Apple)
34. dev.to/svgicons, Lucide vs Tabler vs Phosphor
35. framework7.io/icons
