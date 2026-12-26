# Game plan: how we build the travel globe app

This is the builder's summary of the full plan in [`globe-blueprint/blueprint.md`](globe-blueprint/blueprint.md). Where the two differ, the blueprint wins. The research behind each choice is in [`globe-blueprint/research/`](globe-blueprint/research/), most of all `07-build-tech.md` (the stack) and `10-additions-tech-store.md` (photos, purchase, widgets, regions, large text).

**Stage 1 is in progress.** The [native sample](app/README.md) compiles for iPhone and Simulator on GitHub. See the [design brief](design-study/native/BRIEF.md) for the current interaction work. Physical phone testing, heat checks and owner approval remain open. Version numbers, prices and rules come from research read between 24 and 26 December 2026, often as extracts, so check them again at the source before relying on them.

## The app in one paragraph

A colourful iPhone travel record. You add the places you have been, watch your countries and US states fill in on a globe, and stick each new country into your own passport as a vinyl sticker you peel and place. It has three tabs: Map, Places and Passport. It keeps everything on the phone and needs no account and no server.

## The stack

A native iPhone app. Every part below is free to use; the only fixed bill we know of is Apple's developer membership at $99 a year.

| Part | Use | Risk |
|---|---|---|
| Language and tools | Swift 6.4, Xcode 27, on an Apple silicon Mac with macOS 26.6 or later | Low |
| Screens | SwiftUI, iOS 26 or later (the first version with Liquid Glass controls) | Low |
| Globe | RealityKit (`RealityView`, `CustomMaterial`, `MeshInstancesComponent` for pins) with our own drawing code | **High until tested** |
| Earth picture | NASA Blue Marble, bundled | Medium: soft up close |
| Streets | Apple MapKit, opened as a second step from a city | Low; needs a signal |
| Country and region shapes | Natural Earth, public domain: 1:50m for the far globe, 1:10m for close zoom, stickers and Australia | Disputed borders, small islands |
| City names | GeoNames (CC BY 4.0, credit required), converted on the Mac into one small read-only SQLite file | Low; file sizes unconfirmed |
| Pin to country | turf-swift (`Polygon.contains`, ISC licence) plus our own nearest-outline and nearest-city search | Low; coasts need care |
| Storage | SwiftData, with iCloud sync switched off (`.none`) in the first version | Low now, medium with sync |
| Sticker peel, shine | Our own Metal shaders (`layerEffect`, `distortionEffect`) or a small bending mesh; ideas from Sticker Forge and ShaderKit (both MIT) | **High until tested** |
| Touch and sound | Core Haptics with AHAP files, our own recordings | Low; needs a real phone |
| Passport pages | `UIPageViewController` page curl | Medium: joining it to stickers |
| Tilt gloss | Core Motion; off with Reduce Motion | Low |
| Photo behind a sticker | `PhotosPicker`, which needs no photo permission | Low now, medium with sync |
| Share pictures | Our own drawing, `RealityRenderer` or flat shapes, then `ImageRenderer` and `ShareLink` | Medium: neat sticker packing |
| Purchase, only if the owner charges | StoreKit 2 | Medium |
| Tests | swift-snapshot-testing (MIT), not for the globe or shaders | Low |
| Later: iCloud sync | CloudKit through SwiftData, in each person's own iCloud | Medium: duplicates, a permanent layout |
| Later: widgets | WidgetKit with ready-made pictures, not a live globe | Medium |
| Later: photo search | PhotoKit, optional and free | Medium, large effort |

**Fallback for the globe:** Mapbox, if our own globe fails the first tests or the owner wants one unbroken pinch from space to street. It brings its logo on the main screen, usage data collection, a bill above 25,000 monthly users, and terms that by default bar exporting its maps, which clashes with share pictures. A half-day test of Apple's own satellite globe is the second fallback.

**Do not use:** StickerLab's code (licence unknown) or Sticker Forge's peel sound (owner unknown).

## Rules the code must follow from day one

These are cheap now and hard or impossible to change after launch.

- **Identities are fixed codes**, such as `FR` and `US-IL`. Never rely on unique constraints: iCloud sync does not enforce them, so the app merges duplicates itself.
- **Design every stored field for sync now**, even though sync ships later. Every relationship is optional, there is no "deny" delete rule, and once sync is live fields can only be added.
- **Set the database location explicitly** in the first version, in a shared app group, so widgets can come later without moving it. Give widgets a small separate file.
- **A sticker photo is its own record**, linked to the country, optional, kept outside the main store, with a crop position, a format number and room for more than one photo. The app keeps its own smaller copy without location details.
- **The backup is one versioned package**: a data file plus a photos folder, not photos inside JSON. Old files must always open. On restore, show what will be added before changing anything.
- **Text styles and two colour sets from the first screen**, so large text and increased contrast are not retrofitted.
- **Everything except streets works in flight mode**, first launch included.
- **Stickers are pure SwiftUI drawing**, because shaders may show a placeholder over UIKit-backed views.
- **No analytics, crash service or third-party SDK that collects data.** The plan expects a "Data Not Collected" privacy label.
- **Layouts resize.** No fixed screen sizes; the folding iPhone Duo must work.
- **The app credits** NASA, GeoNames and its open-source code.

### Counting rules

The owner still has to confirm the first three (see "Still undecided").

- Suggested country list: 197, which is the 193 United Nations members plus Vatican City, Palestine, Taiwan and Kosovo.
- Suggested: territories such as Bermuda and Puerto Rico fill only their own shape and sit on a separate "territories" line, outside the country count.
- Suggested: borders drawn as they are in practice, disputed ones with a dashed edge. Western Sahara is its own shape.
- A country counts once you add it, or a region or city in it. Home counts. Repeat visits add nothing.
- 50 US states. Washington, DC fills with colour but is not counted. People who have not added the United States see no states count, states step or states page.
- Canada has 13 provinces and territories and Australia 8 states and territories. They fill from your cities, only in Places, with no fourth count.
- Each country belongs to one continent, on a fixed list. Antarctica is a continent, not a country, and still needs a colour and a sticker.
- A date is a year, with a month if known. Places sorts by the latest visit; the year wheel uses the first.
- Removing the last city keeps the country. Removing a country removes its cities, sticker and photo, with Undo.

## What goes in the first version

| Feature | When |
|---|---|
| First launch, coloured globe, three counts, numbered markers that split into pins | First version |
| Add by typing, or with a fixed pin while the globe moves under it | First version |
| Places list with map tiles, dates, edit, remove, undo | First version |
| Passport, world map, vinyl stickers you stick in, states map | First version (a corner fold if the peel fails) |
| One photo behind each sticker | First version |
| Share pictures: all time, one year, one sticker, sticker with photo | First version |
| Regions for Canada and Australia | First version; first to go if time runs short |
| Large text and stronger contrast | First version, on every screen from stage 3 |
| Settings, credits, full backup and restore | First version |
| See streets, from a city | First version, simple form |
| Price page and extras | First version, only if the owner charges |
| iCloud sync; year wheel, clock button, "Share this year", December's "Your year" | First update |
| Photo search; Home Screen and Lock Screen widgets | Second update |
| More cover colours, the "years" share picture, dragging the plus off as a pin, the year clip, social features | Later |

## Build order

Each stage must prove its point before the next starts. There is no sound basis for timing until stage 1 is done.

1. **Prove the two risky parts.** Only the globe and one peeling sticker, on a real iPhone.
2. **Data and artwork machinery.** Borders, cities, counting rules, storage, map tiles and plain stickers. *Proves:* the counts are right, and no tile or sticker looks broken.
3. **Map and adding.** First launch, numbered markers, typing, the fixed pin, dates and undo. *Proves:* a new person fills their map in about two minutes, in flight mode.
4. **Places.** The list, opening tiles, regions, search and editing. *Proves:* it scrolls smoothly with 80 countries, and every tab agrees.
5. **Passport.** The booklet, stickers, peel, sound, states page and sticker photos. *Proves:* the owner wants to do it again, even with 100 photos stored.
6. **Sharing and finish.** Share pictures, Settings, backup, the age check, other iPhone sizes, and the price page if chosen. *Proves:* a backup restores everything on a second phone, and a trial upload passes Apple's checks.
7. **TestFlight.** The owner tests for a week, then 10 to 20 people for 2 to 3 weeks.
8. **App Store release.** Submitted and released by the owner.
9. **First update.** Fixes, then iCloud sync and the year wheel. *Proves:* two phones agree after both were changed offline.
10. **Second update.** Widgets and photo search. *Proves:* searching 20,000 or more photos does not overheat the phone.

### Pass marks for stage 1

| Question | Pass mark |
|---|---|
| Is the globe smooth? | No visible stutter on the oldest iPhone we support, with every country and state coloured, 300 pins and the glass tab bar |
| Does it stay cool? | No heat warning after 10 minutes of spinning |
| Is it sharp enough? | The owner accepts France, Japan, the Maldives and Illinois up close |
| Does the peel feel real? | It follows the finger with no lag, including when let go halfway |
| Do streets feel right? | The move looks deliberate and never flashes blank |

The Simulator cannot settle smoothness, heat, tilt, haptics or how glass looks. Those need a real iPhone and a person.

### Pieces worth building once

- One still-globe renderer, for share pictures, widgets and any clip.
- One place-matching engine, for the pin and later the photo search.
- One "is this unlocked?" check, if anything is paid.
- One picture-shrinking routine.

## The designs

The current designs are in [`mockups/v9/`](mockups/v9/): 132 screens across the whole app, plus the app icon. Start with `mockups/v9/README.md`, which lists the colour values and the wording. Each folder has a `notes.md` saying what is still weak. A tap-through of the screens is in `mockups/v9/tap-through/site/`.

Three things to know before building from them:

- **All places, dates, names and photos in the pictures are sample data.** The stand-in photos are computer-made.
- **The blueprint was written a few hours before v9.** v9 applies ten visual changes, so where they differ on looks or wording, v9 wins. The clearest example: the blueprint says the Passport is violet, and v9 makes it navy.
- **Some screens show features too early or disagree with each other.** The fixes are listed under "Design fixes the plan depends on" in the blueprint. Screens still to draw: streets, restore, credits, changing home, adding your name, a state's own card, and errors.

## Artwork still to make

- Drawn stickers exist for 20 countries. About 177 more are needed; the plan assumes a plain sticker (country shape and name) for the rest, made by one method.
- Map tile views exist for 20 countries; about 177 need checking.
- Region shapes for the US, Canada and Australia need a clean set cut from Natural Earth.
- Sounds and touch patterns are described in words only: 10 to 15 recordings are needed.
- Keep a record of who or what made each sticker. Avoid modern buildings, logos and official emblems.

## Still undecided

Mark these as open in the code and the docs. Do not fill them in.

| Open point | What it holds up |
|---|---|
| **Which Mac and iPhone the owner has** | Stage 1. Xcode 27 needs an Apple silicon Mac |
| **Whether streets as a second step is acceptable** (or Mapbox instead) | Stage 1 |
| **Enrolling in the Apple Developer Program**, as an individual or a company | Test releases and the App Store |
| A yes or no to the first version above | Stage 2 |
| The 197 countries, the separate territories and the dashed borders | Stage 2 |
| **Whether anything is paid.** The plan assumes nothing is paid until the owner chooses. The $9.99 on the drawn price page is a placeholder | Stage 6, sooner if leaning towards selling |
| How the remaining stickers get made, and whether the 50 states get drawn stickers | Stage 2 |
| Which countries the app launches in | Release |
| Whether to pay for a short legal review | Release |
| **The app's name.** "Globe" is this repository's working name only; the blueprint advises against "Globe" alone as the app name | Release |

## Only the owner can do these

A coding agent must never do them or be given the details for them.

- Enrol with Apple, prove identity, and pay.
- Accept Apple's agreements and make legal declarations.
- Press Submit and Release.
- If selling: sign the Paid Apps Agreement and enter bank and tax details.

## Biggest risks

1. Our own globe looks soft or runs hot. It is the most work and the least proven, which is why it comes first.
2. The peel depends on feel, which a coding agent cannot test.
3. Border choices can upset people and change totals.
4. The iCloud data layout is permanent once live.
5. Age laws and Apple's rules are still changing, and the plan read summaries, not every word. Items the blueprint marks (lawyer) or (accountant) need a professional.
