# The AI look, and how to avoid it

Researched 25 December 2026. [n] points to the source list. "Mine" marks my own judgement. No mockups were in the shared folder, so nothing here reviews our own screens.

**The uncomfortable finding.** Anthropic's own design guidance names the clusters that AI-made design falls into. One is "a near-black background with a single bright acid-green or vermilion accent" [1]. Our dark globe with one orange accent sits very close to that. The usual escape is also on the list: cream paper, a high-contrast serif and terracotta. So is the newspaper look with hairline rules. Swapping one for another fixes nothing. The same text says these looks are fine when the brief asks for them [1]. The owner did, so we can keep dark and orange, but each needs a reason.

## The 20 tells that matter most for a dark globe travel app

Tick means "not present".

- [ ] 1. Glossy blue-marble Earth on a starfield with a blue rim glow
- [ ] 2. Tinted navy or near-black everywhere, orange on everything that matters
- [ ] 3. Glow behind pins, buttons, cards or the selected item
- [ ] 4. Photo thumbnails with white borders, all one size, on stems
- [ ] 5. The stat row: "12 Countries, 28 States, 147 Cities"
- [ ] 6. Every piece of content in a rounded card, or a card inside a card
- [ ] 7. Glass on content, or glass on glass
- [ ] 8. A 1px white hairline at about 10% on every box
- [ ] 9. Bold sans title plus small grey subtitle on every screen
- [ ] 10. Small tracked capitals above headings
- [ ] 11. "Paris · France · 2024" strings joined with middle dots
- [ ] 12. Grey-on-navy secondary text below 4.5:1
- [ ] 13. A row of filter chips under the title
- [ ] 14. Reflex tab bar (Home, Explore, Stats, Profile) plus a floating plus button
- [ ] 15. Progress rings, streaks and badge grids
- [ ] 16. Sparkle icons, or "AI" named as a feature
- [ ] 17. Eiffel Tower, Golden Gate and palm beach as the sample photos
- [ ] 18. Tidy sample data: no long names, bad photos or missing dates
- [ ] 19. Slogan copy: "Your journey, beautifully mapped"
- [ ] 20. Every feature visible on one screen, all at the same volume

## Why models do this

Anthropic calls it "distributional convergence": safe choices dominate the training data, so they dominate the output [2]. Tailwind's Adam Wathan apologised in August 2025 for making every Tailwind UI button `bg-indigo-500`, "which caused every AI-generated interface on Earth to turn indigo" [3]. Designer Erik Kennedy adds: "If you ask it to be bold, it will be bold in a safe, reasonable, well-trod way" [4]. So prompt with a specific reference, not "premium": Nielsen Norman Group found vague style words give generic results [5].

## The catalogue

Fixes, and causes without a citation, are mine.

### A. Colour

| Tell | Why it happens | Spot it | Fix |
|---|---|---|---|
| Purple-to-blue gradient | Tailwind indigo in training data [3] | Any violet-to-blue blend not from a photo | Ban it. Colour comes from photos, terrain or time of day |
| Neon glow on dark | An easy route to "premium". Humble: remove any effect that communicates nothing [6] | Turn off blurs: does meaning change? | Show depth by tone and scale. One light source, the sun |
| Navy with one bright accent | Named default [1] | Accent appears on more than two kinds of thing | Give orange one job, such as "where you are now". Selection uses size and brightness |
| Halo behind everything | Fills empty space | Radial gradient behind text or a card | Leave it empty |
| Gradient text | Cheap emphasis | Any blended glyph | Solid colour; emphasise with size |
| Uniform blue atmosphere ring | Copied space renders | Same width and brightness all the way round | Thin, uneven, only on the sunlit edge. Or none |
| Orange and teal grade | Film-poster habit | All photos share one tint | Never grade users' photos |
| Grey on navy | Looks refined at desktop zoom | Measure it | Apple uses 4.5:1 up to 17pt, 3:1 at 18pt and above or for bold [7]. On #0B1020, Tailwind grey #6B7280 gives 3.9:1 and fails; white at 60% gives 7.2:1 (calculated) |

### B. Type

| Tell | Why it happens | Spot it | Fix |
|---|---|---|---|
| Inter, Roboto, Geist by default | Named as an AI tell by Anthropic [8] and Hacker News users [9] | Inter in an "iOS" mockup is also simply wrong | SF Pro for controls. One face with character for place names and dates |
| No contrast in scale or weight | Safe middle sizes | Squint: do all lines look alike? | Two or three sizes, far apart. For example 60pt place name, 17pt text, nothing between |
| Title and grey subtitle on every screen | Template header | Swap titles between screens; nothing breaks | Drop the subtitle. Let the photo, date or map be the header |
| Tight tracking everywhere | Web headline fashion | Large Title looks squeezed | Apple's SF Pro table is −0.43pt at 17pt but **+0.40pt at 34pt** [10]. Use the table |
| Big number, small label | Anthropic calls it "the default treatment" [1] | A numeral over a grey noun | Write a sentence, or draw the thing being counted |
| Small capitals above headings; middle-dot strings; mono for data | "Template chrome" [1] | Delete it. Is anything lost? | Delete it |
| Mixed Title Case and sentence case | Screens made in separate runs | List every label in one column | Pick one rule and check every label against it |
| One word in italic or colour | Among the "commonest tells" [1] | A lone accented word | Set the whole line one way |
| Emoji as icons | Fast and always available | Any emoji the user didn't type | SF Symbols, or a word |

### C. Layout

| Tell | Why it happens | Spot it | Fix |
|---|---|---|---|
| Everything in cards | "In AI-generated interfaces, everything goes in a card" [6] | Count the containers | Refero's test: remove border, background and radius; if nothing is lost, remove the card [11] |
| Card in card | Components stacked without judgement | Two nested radii | Keep at most one container; group with space |
| Same radius everywhere | One token applied to all | Photos, buttons and sheets match | Photos square or barely rounded; controls are capsules; sheets follow the system |
| Same padding everywhere | One spacing value applied to all | Equal gaps within and between groups | "Break the uniformity on purpose" [12]: gaps between groups about three times those inside |
| Everything centred | Lowest-risk composition | Fold the screen: halves match | Crop the globe off one edge; hang text from one left line |
| Three- or four-up stat row | "Hero metric layout" [13] | Equal columns split by hairlines | One fact, chosen because it surprises |
| Dashboard | Broad prompts add elements [5] | More than three modules at rest | One idea per screen; the rest on scroll or tap |
| Bento grid | Used without enough content to justify it [14] | Tiles sized to fill space | A list, one large photo, or a contact sheet |
| Chips and pills | Looks interactive | More than one pill group | A menu, search, or pinching the map |
| No focal point | The model lacks "a contextual understanding of what is essential" [5] | Blur the screen: count the bright spots | One spot, at least three times larger than the next |

### D. Effects

| Tell | Why it happens | Spot it | Fix |
|---|---|---|---|
| Glass on content | "Glassmorphism" is an old habit relabelled as Liquid Glass | Glass behind photos, stats or text | Apple: "Don't use Liquid Glass in the content layer" [15] |
| Glass on glass | Layers piled up | A glass button on a glass sheet | Apple: "always avoid glass on glass" [16]. Use fills on top |
| Drawn glass in mockups | HTML blur is not Liquid Glass | Milky panel, white outline, no bending at the edges | Label it a stand-in, then judge glass only on a real device |
| Hairline plus soft shadow | "Ghost card" [13] | 1px border and a wide blur on one box | Neither, or a small tonal step |
| Glowing selected item | Easy in code | Selection visible only by blur | Scale the pin up, dim the others |
| Sparkles, lens flare, bokeh | Shorthand for "magic" | Any light with no source | Remove |
| Rendered 3D icons | Image-generator habit | Plastic icons beside flat symbols | Either the whole app is an object world (direction 4), or no 3D icons |
| Everything fades up in turn | "Everything fades in with the same timing" [12] | Same delay on each item | Motion follows the finger; one staged moment, the first globe fill |

### E. Content and copy

*Why:* models invent plausible averages, and marketing pages dominate what they learned from.

| Tell | Spot it | Fix |
|---|---|---|
| Round or too-neat numbers | 12, 28, 147 | Derive every number from one invented but consistent photo library |
| Generic people | "Sarah", "Alex", smiling avatars | No avatars in version one; there is no social yet |
| Marketing voice | Could be printed on an advert | Say the fact: "You were last here in March 2019" |
| Restated labels | "Photos" above photos | Delete |
| Star ratings by reflex | Five stars on a memory | The user's own words, or a simple "go again" |
| Every feature shown | "Shows everything, all at once" [12] | Hide what this person hasn't earned or used |
| "It's not X, it's Y", exclamation marks | Read it aloud | Plain verbs, no exclamation marks |

### F. Icons and images

*Why:* the most common picture of a word wins, so "travel" becomes the Eiffel Tower.

| Tell | Spot it | Fix |
|---|---|---|
| Mixed icon sets | Stroke weights differ | SF Symbols only, matched to text weight |
| Globe, pin, chart, plus icons | Every nav item is a noun from the brief | Fewer icons; use words where clear |
| AI "photos" | Plastic skin, perfect dusk, no clutter | Real, licensed phone photos: screenshots, receipts, thumbs, blur |
| Landmark stock | Postcard views only | A hotel corridor, a petrol station, a meal half eaten |
| Over-saturated Earth | Turquoise seas, neon green land | Choose a rendering on purpose. NASA's 2002 Blue Marble was itself composed by hand; its maker aimed for "how I *imagined* the Earth would look" [17] |

### G. UX structure

*Why:* the model averages every app it has seen. *Spot it:* could this skeleton hold a banking app?

| Tell | Fix |
|---|---|
| Home, Explore, Stats, Profile tabs | The globe is the app. Consider no tab bar: globe, a sheet, search. If tabs stay, use the system bar for navigation only [18] |
| Floating plus button | A Material Design pattern. The app fills itself, so manual add is rare: put it in a toolbar |
| Chip-row filters | Zoom and time are the filters: pinch for place, scrub for year |
| Onboarding carousel | Ask for photo access, then show the globe filling with their life |
| Rings, streaks, badges | Progress implies travel is a target. One rival lists 200+ achievements [19]; Pin Traveler's notes list "over 500" [20]. Skipping them sets us apart |
| "AI" features | Name the result ("Found 41 places"), never the method |
| Settings dumped in Profile | One quiet button from the globe |
| Only the happy path | Design no access, limited access, no location data, 40,000 photos, one country only |

### H. Mockup presentation

*Why:* the picture is optimised to impress, not to be built.

- **Wrong hardware.** iPhone 17 and 17 Pro are 402 × 874pt, with 62pt top and 34pt bottom safe areas [21]. Use Apple's official templates, never a hand-drawn Dynamic Island.
- **Impossible text.** The minimum is 11pt and the default 17pt [7]. At the largest accessibility size, Body becomes 53pt [10]. Show one screen at that size.
- **Generated-image mockups.** Image models treat text as pixels, so small labels garble [22]. Use them for mood only, never for interface.
- **Ideal state only.** Include "Llanfairpwllgwyngyll", a place with one blurry photo, and a trip with no name.
- **No point of view.** If the only description is "clean, modern, premium", start again.

### I. Our genre: is the whole look the cliché?

Yes, mostly. A small check of App Store listings shows the *idea* is common too:

- **Mapsake**: photo library to 3D globe, "On This Day", yearly Rewind [19].
- **TripRevue**: photo locations to globe, passport and milestone badges [23].
- **MythExplorer**: places glow on a 3D globe, with daylight and flight arcs [24].

I read listings, not screenshots, so I can't say how alike they look. But photos on a globe is the entry ticket, not the identity.

Specific fixes for the genre's props:

- **Starfield:** plain black, or the real sky for that date and place.
- **Photos on stems with white borders:** unbordered photos lying on the surface, sized by how much time was spent there. Merge neighbours into one image, not a numbered bubble.
- **Glowing flight arcs:** draw only a route the user opens, as one plain line.

A dark globe can still win. Tide Guide took the 2026 Apple Design Award for Visuals and Graphics [25], and Apple's caption describes its tide chart on "a dark navy background" [26]. Its palette follows the sky through the day [26], so dark has a reason there. Ours needs one too.

## Six art directions

Pick **one** as primary. Refero warns against averaging references into "the least risky intersection" [11].

1. **The engraved globe (my pick).** Land and sea as fine engraved line in one ink on black. The only colour in the app is the user's own photos. An untravelled world is monochrome; a life fills it in. *References:* engraved globe gores, banknote engraving. *Risk:* cold before photos arrive; line shimmer when zooming. *Keeps:* dark, and orange for one live marker.
2. **Real light.** The globe is lit by the actual sun right now, and each memory opens in the light of its hour. Dark means night. *References:* Tide Guide; Moonlitt, 2026 Interaction winner, which wanted "the elegance and quiet of the moon" [27]. *Risk:* MythExplorer already shows daylight, so the per-memory light is the new part.
3. **Swiss relief atlas.** Matte terrain, lit from the north-west, highest peaks in highest contrast. *References:* Eduard Imhof's relief maps [28]; Stamen's hand-textured Watercolor map, now in Cooper Hewitt's collection [29]. *Risk:* cream paper plus serif is the number one AI default [1]. Use cold greys, glacier blue and moss, with a sans.
4. **The object.** A desk globe you own: weight, friction, a brass arm, enamel pins that click in. *References:* (Not Boring) Habits, and (Not Boring) Camera, Apple's 2026 iPhone App of the Year [30]. *Risk:* half-done skeuomorphism looks worse than none; needs a real 3D artist and sound.
5. **The travel record.** Dense, exact, typographic, like a departures board or logbook. *References:* Flighty, whose guide is airport boards with "one line per flight" [31]; Nadieh Bremer's *A Year in Flights* [32]. *Risk:* emotionally dry, and close to Flighty.
6. **The photo magazine, light first.** Full-bleed photos, huge place names, white space; the globe is the contents page. *References:* National Geographic and Monocle as printed objects. *Risk:* slides into cream-and-serif; depends on ordinary phone photos looking good.

**My recommendation:** mock up 1, 2 and 4 with the same three screens and the same photo set, then choose. 1 and 2 respect the owner's dark globe. 4 is the boldest and most expensive.

## The taste test

Every answer should be the one in brackets.

1. Blurred, is there exactly one focal point? (Yes)
2. With the logo gone, is it still recognisably this app? (Yes)
3. Swap the nouns: could it be a fitness or finance app? (No)
4. Is any effect here only because it was easy? (No)
5. Can I say in one sentence why the background is dark? (Yes)
6. Does orange mean exactly one thing? (Yes)
7. Could I remove one more element without loss? (No)
8. Is there a container that groups nothing? (No)
9. Is glass only on controls, and never on glass? (Yes)
10. Does all text pass 4.5:1, or 3:1 if large or bold? (Yes)
11. Is there one awkward piece of real content on it? (Yes)
12. Would the user recognise their own life here, not a brochure? (Yes)
13. Does it survive the largest text size and Reduce Motion? (Yes)
14. Would I be embarrassed to read the copy aloud? (No)
15. Can I name the reference, and what we took from it? (Yes)

## What human craft looks like instead

1. **Decide what to leave out.** Apple, WWDC26: "choosing what to build, is often a matter of deciding what not to include" [33]. *Tide Guide's* maker: "I just needed to show current conditions" [26].
2. **Be bold once.** "Spend your boldness in one place" [1]. *Habits* poured "thousands of iterations" into one checkbox [34].
3. **Keep controls standard so custom parts shine.** *Habits* uses mostly "off-the-shelf" standard controls [34].
4. **Aim for obvious.** *Flighty* wants to feel "almost boringly obvious" [31].
5. **Borrow from the subject's world.** *Flighty* took airport boards, "50 years of figuring out what's important" [31].
6. **Colour carries information.** *Tide Guide* follows the sky [26]; *Timepage* deepens a day's colour as it gets busier [35].
7. **Hide the machinery.** *Moonlitt*: "the goal was never to make people feel the complexity" [27].
8. **Reveal gradually.** *Family* puts the essentials at hand and lets the rest appear when relevant [36].
9. **Ration delight.** *Family*: "Mastering delight is mastering *selective emphasis*" [36]. Apple: "Don't mistake delight for decoration" [37].
10. **Animate by frequency.** Emil Kowalski: "sometimes the best animation is no animation" [38]. Rauno Freiberg praises interruptible motion, citing the *iOS App Switcher* [39].
11. **Have an opinion.** *Linear's* Karri Saarinen: "The best design is opinionated" [40]. *(Not Boring)*: "When you design something to work for everyone, you make it special for no one" [41].
12. **Try far more than you show.** *Flighty* makes 20 ideas per concept [31]. We should discard at least ten globes.
13. **Design the failures.** Researcher Donghoon Shin says error handling reveals whether an app was carefully designed [42]. For us: photo access denied.
14. **Align by eye.** Nudge numerals and play icons until they look right (mine).

## Not verified

- Web pages were read through a fetch tool, often from stored copies, and some quotes came via its summary. Check the original before publishing any quote.
- Dynamic Island dimensions: not found in a source I could read. Take them from Apple's templates.
- Globe gores, banknote engraving, National Geographic and Monocle as references: my knowledge, no source fetched.
- The floating button as a Material pattern comes from search results listing Google's documentation; I did not open it.
- Whether any rival already uses directions 1 to 6. Someone should view their screenshots before we commit.
- LinkedIn refused access, and Business Insider's "3 telltale signs" was readable only through a third-party rewrite [42].

## Sources

1. Anthropic, frontend-design skill: github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md
2. Anthropic, "Improving frontend design through Skills", 12 Nov 2025: claude.com/blog/improving-frontend-design-through-skills
3. AIBase on Adam Wathan, 7 Aug 2025: news.aibase.com/news/20365
4. Erik D. Kennedy: learnui.design/blog/wheres-the-ai-design-renaissance.html
5. Huei-Hsin Wang, NN/g, 5 Dec 2025: nngroup.com/articles/vague-prototyping
6. Jeff Humble: thefountaininstitute.com/blog/signs-vibe-coded-ui
7. Apple HIG, Accessibility
8. Anthropic cookbook: platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics
9. Hacker News: news.ycombinator.com/item?id=49290499
10. Apple HIG, Typography
11. Refero, anti-ai-slop.md: github.com/referodesign/refero_skill
12. Kosta Canatselis, 23 Jul 2026: world.hey.com/kostac
13. Impeccable, 68 patterns: impeccable.style/slop
14. Andrija Prelec: supercharge.design/blog/60-signs-of-ai-slop-in-ui-design
15. Apple HIG, Materials
16. Apple, WWDC25 session 219
17. NASA, "Crafting the Blue Marble": science.nasa.gov/blogs/earth-matters/2011/10/06/crafting-the-blue-marble
18. Apple HIG, Tab bars
19. Mapsake: apps.apple.com/app/id6775122085
20. Pin Traveler: apps.apple.com/app/id1335839375
21. useyourloaf.com/blog/iphone-17-screen-sizes
22. Dora Czerna, UX Collective, 1 Feb 2026: "Lost for words"
23. TripRevue: apps.apple.com/app/id6767074862
24. MythExplorer: apps.apple.com/app/id6757424040
25. Apple Newsroom, 2026 Apple Design Awards
26. Apple Developer on Tide Guide: developer.apple.com/news/?id=4r9b23wx
27. Apple Developer on Moonlitt: developer.apple.com/news/?id=v1nphz91
28. National Geographic: nationalgeographic.com/culture/article/mountain-elevation-maps-illustration
29. Cooper Hewitt, 18 May 2021, Watercolor Maptiles
30. DPReview (dpreview.com/?p=685295); Daring Fireball, 6 Dec 2026
31. Apple Developer on Flighty: developer.apple.com/news/?id=970ncww4
32. informationisbeautifulawards.com/showcase/3037-a-year-in-flights
33. Apple, WWDC26 session 250, "Principles of great design"
34. Apple Developer on (Not Boring) Habits: developer.apple.com/news/?id=9ab1g4r3
35. MacStories, Timepage review
36. Benji Taylor, "Family Values", 8 Jul 2024: benji.org/family-values (read via a reader page)
37. Apple HIG, Design principles, June 2026
38. emilkowal.ski/ui/you-dont-need-animations
39. rauno.me/craft/interaction-design
40. Figma blog, Karri Saarinen's 10 rules
41. notbor.ing/words/no-more-boring-apps, 17 Sep 2020
42. benzatine.com/news-room/spotting-ai-crafted-apps-3-key-indicators-of-inadequate-design
