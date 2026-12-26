# Critique of the version 1 mockups

Each PNG was viewed whole and in full-resolution crops. Pixel positions refer to the 1206 x 2622 files; "pt" is pixels divided by 3. Contrast was measured. Juror reactions are my judgement.

**Verdict.** Careful execution of a familiar picture. The design is the owner's own mockup tidied up, the pictures are visibly computer renders, and nothing on any screen could belong only to this app. "Not bad but needs a lot of work" is accurate.

---

## 01 Building your globe

**Three seconds:** "A nice loading screen, on the globe I have seen in every space-themed concept."

**Works.** The year is the right headline. The histogram doubles as an honest progress bar. The privacy line is plain and well placed. Unvisited countries stay dim, so the map does fill in.

**Problems, worst first**
1. **The photo trail tells a false story.** Tiles climb from the 2019 bar, off the bottom of the planet, past South America, to Lisbon. It reads as a flight from Antarctica.
2. **Four focal points.** The 34 pt title, the falling orange tile, "2019" (about 57 pt) and "22,304" all compete.
3. **It is screen 02 with different numbers.** Same globe, same camera, same pin positions.
4. **Glow as decoration.** A comet tail, a glowing trail, a pulse and a glowing bar, all orange. The default AI-concept finish.
5. **It counts instead of remembering.** "22,304 of 41,860 photos read" is a machine's achievement. The person wants "Lisbon, September 2019".
6. **Small faults.** The unread bars measure 1.23:1 against the ground, nearly invisible. The pause icon is an outline where iOS uses a filled glyph. There is no sign that the scan continues in the background; iOS offers a Live Activity in the Dynamic Island for this.

**Different from the owner's mockup?** The screen is new. The visual language is not.

**Redesign.** Remove the title, trail, bars, badges and pause circle.
- Full-bleed, almost black Earth, slightly larger than the screen, turning slowly to each place as it is read.
- One photo at a time, in its real proportions, about 220 pt wide, held in the upper third. It shrinks to its spot and leaves a small permanent light. The globe visibly gains lights.
- Bottom left: "Lisbon" at 40 pt, "September 2019" at 20 pt beneath.
- One thin line across the bottom edge, 2014 to 2026, with a moving mark. It becomes the time control used everywhere else.
- Below it, 15 pt: "Reading on this iPhone. Photos stay here."
- A plain text button, "Continue in background".
- Finish: the globe pulls back, says "19 countries", and is home.

---

## 02 My world

**Three seconds:** "A polished travel dashboard. Which one is this again?"

**Works.** The large number set against quiet labels beats the owner's four equal stats.

**Problems, worst first**
1. **There is no idea on the screen.** Title, globe, stat block, card, tabs, plus: six stacked bands. It ends at y=1660 and over a third of the screen is flat navy, though the brief asks for a map running under the controls.
2. **The globe is not personal.** It is a standard satellite Earth. Visited countries are slightly greener, which reads as vegetation.
3. **The light is false.** At 9:41 in either half of the day, Chicago cannot be in full sun while Lisbon is in night: at 9:41 AM in Chicago it is 3:41 PM in Lisbon and light; at 9:41 PM Chicago is dark. An app whose light means something cannot get this wrong.
4. **The glass is false.** The tab bar shows blurred tan, blue and plum patches (about 113,102,93), but the ground beside it is near-black (3,6,12). Nothing there could produce those colours.
5. **Photo tiles are thumbnails of landmarks.** Golden Gate, Manhattan, Sugarloaf, Machu Picchu: stock search results, not a life. At about 40 pt they are also unreadable. White borders and navy count badges make them app icons with notifications.
6. **Pin geometry is arbitrary.** Stems lean different ways at different lengths, so pins do not stand on a sphere.
7. **Orange everywhere.** Pin, dot, "148 new in 2026", bar, "1 year ago today", active tab, plus button, and card glow.
8. **The mini bar chart is ornament.** No scale, no unit, and an unexplained dip in 2020.
9. **The plus button.** A filled orange circle at bottom right is a Material floating action button. Apple's guidance is explicit: use a tab bar "to support navigation, not to provide actions". It also contradicts the promise that the map fills itself.
10. **Reflex tabs.** Globe, Places, Memories and Stats are four views of one dataset.
11. **The arch-shaped photo** on the memory card appears nowhere else.

**Different from the owner's mockup?** No. Same title, controls, globe, stats position, card, four tabs and orange plus. It is the owner's design made tidier. Theirs has the more legible globe and more convincing pictures.

**Redesign.** One object, one line, one control.
- Globe at about 135 percent of screen width, centre low, so it curves out of the frame and runs under everything to the bottom edge. Matte dark land, no clouds, no blue rim, no visible stars.
- Lights, not tiles, wherever the person has been. Brightness follows time spent; colour follows the hour of the photos taken there.
- Three upright photo prints at most, standing on the surface with true perspective and a contact shadow: today's memory, the most recent place, the nearest to the screen centre. No badges. The others rise as they turn toward you.
- No "My world" title. Top left, 17 pt: "19 countries". Tap for detail. Search is a single glass button at top right.
- Lower left, over the globe: "One year ago, Lisbon" at 28 pt, "5:42 PM" at 17 pt. No card.
- Bottom: the time control (see System). No tab bar in version one. Settings and manual adding live inside search.

---

## 03 City, Lisbon

**Three seconds:** "Impressive city model, very busy, and I cannot tell what I am meant to look at."

**Works.** The technical high point. The counts add up to 38. The dashed pin for an uncertain location is honest and unusual; keep that idea.

**Problems, worst first**
1. **The city drowns the person's places.** Hundreds of equally bright windows sit behind eleven pins.
2. **Chrome takes almost half the height.** Header and chips use the top 19 percent, card and tabs the bottom 26 percent.
3. **The same café twice.** The selected pin and the card show the same tart photo and the same name, about 170 pt apart.
4. **Toy city.** Repeated blocks, identical window grids, broccoli trees, uniform street glow. It sits between a map and a photograph, which is the uncanny valley: too detailed to be a diagram, too regular to be real.
5. **Daylight photos on a night city.** The white arch against a midday sky and the bright tablecloth look pasted on.
6. **No orientation.** The river is at the top, so south is up. With no compass, that confuses.
7. **Chips.** They are 35 pt high against a 44 pt minimum. The last one is cut to "Sta", which could be Stays, Stations or Stadiums. The white-on-orange "All" chip is about 3.1:1.
8. **Header is not iOS.** A 34 pt title squeezed beside the back button with three facts joined by dots is a web-app header.

**Different from the owner's mockup?** No. It is their Chicago screen, element for element, and theirs has the better city picture.

**Redesign.** Darken the world, light the life.
- Plain dark massing: buildings as matte forms with no windows, streets a shade lighter, water darker. Only places visited are lit, each spilling warm or cool light on the walls around it.
- The three trips appear as thin paths. The time control now spans the trips: 2019, 2023, 2025. Drag and the city relights to what was known that year.
- Pins are points of light. The focused place alone raises a photo, about 150 pt wide in its true proportions.
- "Lisbon" is set large and wide on the map plane in the river, as on a printed map. This replaces the header. Back is a glass button; compass appears when rotated.
- No chips. Search handles "museums".
- No card. The focused place has its name at 22 pt and "4 visits since 2019" at 15 pt beside the photo. Tap to dive in.

---

## 04 Place page

**Three seconds:** "The first screen with a human reason to exist, laid out like a database record."

**Works.** The best concept in the set. "Two warm custard tarts each" is the only line in the set that makes me feel something. "3 years, 7 months apart" is excellent: the gap is the story. The hero photo has believable light.

**Problems, worst first**
1. **The emotional beat is hidden.** The page exists to say "you keep coming back", yet the photos of the first visit, in 2019, are cut off by the tab bar.
2. **Everything is small.** Fourteen thumbnails in four strips. The date column takes a third of the width.
3. **The photos disprove the premise.** The same table picture appears as the hero, in December 2025 and in 2019. A tram and a street door appear inside a café visit. The years look identical, so there is no passage of time.
4. **Uncanny food.** Up close the tart shells have a woven texture and look like baskets. The latte foam is a noise pattern.
5. **Stat row by reflex.** "Mornings, most photos" and "6 years, first to latest" are trivia, and the timeline already says them.
6. **Navy count pills on every strip**, which already shows quantity.
7. **Five filled stars** turn a private memory into a review site. They sit above the name and outrank it in colour.

**Different from the owner's mockup?** They did not draw this screen. The concept goes past them; the styling does not.

**Redesign.** Make the return visible.
- One full-screen photo per visit, edge to edge. The person moves between years horizontally at the same table; matched framing makes the change the point.
- Bottom left: "Pastelaria Aurora" at 34 pt. Under it "December 24, 2025, 4:10 PM" at 17 pt. Moving back changes only the date, the photo and the light.
- The time control shows four marks spaced to scale, so the long gaps are felt. While crossing one, the words "3 years, 7 months" pass by.
- The note is the only other text, 20 pt, in the person's own voice, no quotation marks.
- Pull up for the rest: all photos of that visit, map, rating, editing.
- Rating becomes one private mark, such as a heart or "favourite", not stars.

---

## 05 One year ago today

**Three seconds:** "Warm and pretty; feels like a template with a memory placed in it."

**Works.** The one screen with atmosphere. The idea that the scene takes the light of the moment is the most ownable thought in the whole set. The day line shifting from morning blue to evening violet is the seed of a system.

**Problems, worst first**
1. **The feature is announced instead of felt.** A pill reading "Lit as it was: dusk" explains the magic.
2. **The light does not match.** The photo has a yellow horizon, the surrounding sky a hot salmon patch, the square below a floodlit yellow pool. Three evenings in one frame.
3. **The memory is small.** The main photo takes about an eighth of the screen, in a fat white border, in front of four tilted cards. A fanned carousel is a stock effect.
4. **Nothing gives way.** Close, pill, share, eyebrow, title, date, carousel, photo count, dots, pin, place label, day heading, five stops, large button. It should be nearly silent.
5. **The orange stem** makes the photo look like a road sign.
6. **Five columns of 12 pt centred labels** on two lines each. It breaks at larger text sizes.
7. **Copy.** "Dusk over Lisbon" is a generated caption, the kind of poetry nobody said. "Relive the day" is a marketing verb.

**Different from the owner's mockup?** Yes, the most different, mainly through colour.

**Redesign.** One photo, one minute.
- The photo fills the whole screen. No border, no carousel, no map.
- Bottom left: "5:42 PM" at 56 pt. Beneath, 20 pt: "Miradouro da Graça". Beneath, 15 pt: "One year ago today". Nothing else but a close button, and that fades.
- The time control holds that day, morning to night. Dragging moves through all 14 photos at this place, then to the café before and the bar after. The interface light follows the hour.
- Pinch out: the photo recedes to its spot in the city, lit to match, then the globe. The link between memory and map is a gesture, not a composite picture.
- Share is in the pull-up.

---

## 06 Year recap

**Three seconds:** "Well-made airline advertisement."

**Works.** The strongest composition: big year, planet rising in front. The type finally has scale.

**Problems, worst first**
1. **Glowing arcs from a hub on a night Earth** is the most used image in technology marketing.
2. **It has no person in it.** 3,912 photos were taken and three appear, at 34 pt. A recap people share is about them, not their mileage.
3. **Two heroes.** "2026" and "148" are both huge and both white. Then four more numbers, set over the planet's edge so "miles" crosses the bright rim.
4. **Video or interface?** Story progress bars, title and close sit in the frame; Save and Share sit under it; a hairline with rounded corners shows only at the bottom. Playback frame, end frame and share sheet are merged.
5. **The privacy line overclaims.** "No GPS data is saved in this video" is technically true while the picture names Chicago as the origin of every trip, which reveals a home city. Say what is visible, and offer to hide it.
6. **Badly seated text.** "Rio" almost touches "6 countries".

**Different from the owner's mockup?** New screen. More drama, same vocabulary.

**Redesign.** The year as light.
- Vertical film. The dark globe turns once; each day of 2026 with a photo flashes a light where it was taken. The final frame is the long-exposure trace of the year: a unique drawing per person, readable as a small still.
- That final frame has the trace, "2026" at 28 pt in a corner, and "148 new places" at 17 pt. Nothing else.
- Between trips, one photo at a time, full screen, for one or two seconds.
- During playback, no controls. Afterwards the frame shrinks and the standard iOS share sheet rises under it, with one switch: "Hide home city".

---

# The set as a whole

## Five reasons it would not win today
1. **No point of view.** It is the average of travel concepts: blue Earth, navy, orange, photo tiles, glass bar.
2. **The pictures are not believed.** An app about real photographs is shown entirely with renders. Landmarks, woven tarts and repeated tables remove the emotion the product depends on. This costs more than any layout decision.
3. **It explains itself in dashboards.** Home alone carries 15 counts, and stat blocks on four of six screens.
4. **Nothing is interactive in a new way.** Every control shown is a tap on a pill, card or tab. "One unbroken world" is claimed, but each screen is a separate page.
5. **Platform polish fails under inspection.** Invented glass reflections, a Material plus button, wrong sunlight, 35 pt targets, no consideration of large text. Together they say "picture of an app".

Two of the [2026 Apple Design Award winners](https://www.apple.com/uk/newsroom/2026/06/apple-reveals-winners-of-the-2026-apple-design-awards/) are Moonlitt, a moon-phase app praised for its Liquid Glass integration, and Tide Guide, a tide tracker. Both take one physical phenomenon and render it with conviction. Flighty found its form in [airport boards](https://developer.apple.com/news/?id=970ncww4), "one line per flight". This app has not chosen its phenomenon.

## What is missing as a system
- **The phenomenon.** I propose light: where you have been is lit, and the colour is the hour you were there.
- **A signature control: the time line.** One thin horizontal control at the bottom of every screen. On the globe it spans the years; in a city, the trips; at a place, the visits; in a memory, the hours. Same position, same haptics, same gesture. It replaces the tab bar, bar charts, glowing timeline, carousel dots and chips. Its risk is discoverability: test it with strangers before removing the tabs for good.
- **A signature motion.** Pinch is the only way up and down. A photo shrinks into its light and a light opens into its photo, with no cuts.
- **Type.** Inter looks like every web product. Use a family with a width axis and give width a meaning: countries very wide, cities wide, places normal, times narrow. The name narrows as you descend. SF Pro offers widths on iOS. The mockup machine has no such family, so one must be added for the next round.
- **Colour.** Replace the brand accent with an hour scale: pre-dawn blue-grey, morning pale rose, noon neutral white, late afternoon amber, dusk plum, night blue. Orange survives as golden hour, so it is earned. Interface controls are neutral.
- **Shape.** Today: rounded squares, pills, circles and one arch. Reduce to two: photographs with square or nearly square corners in their true proportions, and system glass circles for controls. Text needs no container.
- **Voice.** Facts only. Place, date, time, and the person's own words. No generated titles.

## Three art directions

**A. Hours of Light (my pick).**
*Palette:* near-black with a slight warmth, unlit graphite land, the hour scale. *Type:* one width-variable sans. *Shape:* true-proportion photos, points, one line. *Globe and pins:* matte night Earth lit only by the person's visits; photos stand on it as prints. *Draws on:* long-exposure photography, night aerial photography, James Turrell, Moonlitt and (Not Boring) Weather for commitment to one phenomenon. *Risk:* sliding back into dark-blue-with-orange-glow. Guard with firm rules: no bloom, no blue rim, small hard light sources, light falls on surfaces instead of hanging in air. New users with few places will see a mostly dark Earth, which needs a graceful state.

**B. Relief Atlas.**
*Palette:* cool grey-greens, pale sea, sharp black type, red for the person's marks. *Type:* cartographic lettering, wide capitals for regions, slanted for water. *Globe and pins:* a hand-shaded physical globe in daylight; places as small printed symbols, photos as tipped-in plates. *Draws on:* Eduard Imhof's relief maps, Swisstopo, Apple Maps' detailed cities. *Risk:* it abandons the owner's dark world, and one step wrong lands in cream paper, serif type and terracotta, now an AI cliché of its own.

**C. Mosaic Earth.**
*Palette:* pure black; all colour comes from photographs. *Type:* one plain grotesque, small. *Globe and pins:* land made of the person's own photos, each tile at its real location, unvisited land empty. Zoom in and the tiles become pictures. *Draws on:* contact sheets, Retro's respect for the photo, David Hockney's joiners. *Risk:* visual noise, weak legibility, dull for people whose photos cluster in one city, heavy to run smoothly.

**Choice: A**, borrowing one idea from C: at the closest globe zoom, lights resolve into photos. It keeps the owner's dark world, orange warmth and photo pins, but gives each a reason. Time and place are exactly what photo metadata holds, and the lit trace makes an unmistakable App Store image.

**Should the photoreal blue Earth stay?** Not as it is. Keep the Earth real in shape, relief and coastline. Drop the blue ocean, cloud layer, bright rim and starfield. If the owner wants the blue planet, let it appear once, when the scan ends and the camera is furthest out. Show both side by side before committing.

## The 15 changes with the highest payoff
1. Replace every rendered photo with real, properly licensed photographs that look like phone pictures: imperfect, ordinary, different in each year.
2. Make light the identity: visited places lit, colour by hour, everything else dark.
3. Introduce the one time control at every level.
4. Remove the plus button.
5. Remove the tab bar; one world, search, and pull-up detail. If tabs must stay, use two, drawn by the system.
6. Fill the screen with the globe and let it run under everything.
7. Make the memory a full-screen photo with a time and a place.
8. Rebuild the place page as one photo per visit, matched across years, first visit always reachable.
9. Cut numbers: one per screen at most, none on pins.
10. Drop the blue rim, clouds, starfield and all orange glow.
11. Replace Inter with a width-variable family that has a rule.
12. Three standing photo prints at most on the globe; no white borders, no badges, consistent geometry.
13. Quiet the city: no lit windows except where the person has been.
14. Remove all explanatory pills, chips, star rows, and generated titles.
15. Correct the physics and platform details: sunlight that matches the clock, glass showing only what is behind it, 44 pt targets, large-text versions, the system share sheet, and an honest home-city switch.

**Next test before drawing all six again:** draw only home, place page and memory in direction A, with real photographs, plus one strip of frames for the globe-to-photo pinch. If a stranger says "another travel app", rethink.

*Sources for platform facts: [Apple HIG, Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars.md); award and Flighty links above. Other app and artist references are from general knowledge, not re-checked.*
