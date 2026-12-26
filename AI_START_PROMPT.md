# Prompt to start the build

This is the original starting prompt. Stage 1 now has [working code](app/README.md). Use the [current design and motion brief](design-study/native/BRIEF.md) when continuing this branch.

---

You are starting the build of an iPhone travel app. This repository holds the plan, the research and the designs. It holds no app code yet: you are writing the first of it.

## Read these first, in this order

1. `GAME_PLAN.md`: the stack, the rules the code must follow, the build order and what is still undecided.
2. `globe-blueprint/blueprint.md`: the full plan. Where it differs from `GAME_PLAN.md`, the blueprint wins.
3. `mockups/v9/README.md`: the current designs, with exact colour values and wording. Then look at the pictures in `mockups/v9/map-tab/`, `mockups/v9/passport/` and `mockups/v9/stick-it-in/`. Where the blueprint and v9 differ on looks or wording, v9 wins.
4. `globe-blueprint/research/07-build-tech.md`: why each part of the stack was chosen, with sources and licences.

Read the rest when a task needs it: `globe-blueprint/research/` (ten research files, with `10-additions-tech-store.md` covering photos, purchase, widgets, regions and large text), `design-study/`, `ideas-research/` and `naming-research/`.

Treat the research as claims, not facts. It was read between 24 and 26 December 2026, often as extracts. Check a version number, a licence or an Apple rule at its source before you depend on it. Nothing in this repository has been built or run, so nothing about speed, heat or looks has been measured.

## What the app is

A colourful iPhone travel record with three tabs: Map, Places and Passport. People add the places they have been, watch their countries and US states fill in on a globe, and stick each new country into their own passport as a vinyl sticker they peel and place. Everything stays on the phone. There is no account and no server.

## The stack, already chosen

- Swift 6.4 and SwiftUI, built with Xcode 27, for iOS 26 or later. iPhone only.
- The globe is our own, drawn with RealityKit. Streets open in Apple MapKit as a second step.
- Shapes from Natural Earth, city names from GeoNames, pin-to-country with turf-swift.
- SwiftData for storage, with iCloud sync switched off in the first version.
- The sticker peel is our own shader or mesh work.

Do not swap any of these without asking the owner. Do not add analytics, a crash service, or any third-party SDK that collects data. Read a package's licence and source before you add it, and add nothing whose licence you cannot confirm.

## What to do first

**Before writing any code,** check the machine and tell the owner what you find: the Mac's chip and macOS version, the Xcode version, and which iPhone is available for testing. The plan needs an Apple silicon Mac, macOS 26.6 or later and Xcode 27. The plan does not yet know which Mac and iPhone the owner has, so this is the first open question. If the machine does not fit, stop and say so.

**Then build stage 1 only: prove the two risky parts on a real iPhone.**

1. Create the Xcode project in a new `app/` folder at the top of this repository. Use a placeholder app name and bundle identifier, and say which you chose. The app's real name is not decided.
2. Build a globe screen: a RealityKit sphere with the Earth picture, every country and US state as its own coloured shape above it, 300 sample pins, and a glass tab bar on top. Use the colour values in `mockups/v9/README.md` and `mockups/v9/map-tab/01-home.png` as the target look.
3. Build one sticker that peels: grab it, curl it, let go halfway, pull it free and place it, with haptics tied to the movement. Use `mockups/v9/stick-it-in/` as the target. Try both a flat shader and a small bending mesh, and keep the better one.
4. Put both on the owner's iPhone and hand over a short list of things to try.

Stage 1 passes only when the owner says so, on a real phone:

- The globe shows no visible stutter on the oldest iPhone supported.
- There is no heat warning after 10 minutes of spinning.
- The owner accepts how France, Japan, the Maldives and Illinois look up close.
- The peel follows the finger with no lag, including when let go halfway.

You cannot judge these yourself. The Simulator cannot measure smoothness or heat, and you cannot feel a haptic or judge beauty. Report what you built and what you could check, and say plainly what only the owner can check.

**Do not start stage 2 until the owner says stage 1 passed.** If the globe fails, the plan's fallbacks are a half-day test of Apple's own satellite globe, then Mapbox. Raise them; do not switch on your own.

## Rules for the code, from the first commit

Stage 1 is a proof and can be rough. From stage 2 on, follow the section "Rules the code must follow from day one" in `GAME_PLAN.md`. The ones that cannot be fixed later:

- Fixed codes such as `FR` and `US-IL` as identities; no reliance on unique constraints.
- Every stored field designed for iCloud sync now, with sync set to `.none`.
- The database location set explicitly, in a shared app group.
- A versioned backup package. Older backup files must always open.
- Text styles and two colour sets on every screen, for large text and increased contrast.
- Everything except streets works in flight mode.

## Still undecided: mark these, do not fill them in

- Which Mac and iPhone the owner has.
- Whether streets as a second step is acceptable, or the owner wants Mapbox's unbroken zoom.
- Whether anything is paid. Assume nothing is paid. Build no purchase code and no price page until the owner decides. The $9.99 on the drawn price page is a placeholder.
- The app's name. "Globe" is only this repository's working name.
- The country list (197 is suggested), how territories count, and how disputed borders are drawn.
- How the remaining stickers get made. Stickers are drawn for 20 countries only.
- Which countries the app launches in.

When your work reaches one of these, stop and ask the owner. Keep a short `OPEN_QUESTIONS.md` at the top of the repository with each open point and what it is holding up.

## Things you must not do

- Do not enrol with Apple, accept an agreement, make a legal declaration, or press Submit or Release. Those are the owner's.
- Do not ask for, read or store bank details, tax details, passwords or Apple account sign-ins.
- Do not copy code from StickerLab (its licence is unknown) or use Sticker Forge's peel sound.
- Do not use an unofficial way to run Xcode 27 on an Intel Mac.
- Do not use real people's travel data in tests, screenshots or store pictures. Use invented data.

## How to work

- Work one stage at a time. End each stage with a build on the owner's phone and a short list of things for them to try.
- Commit small, with messages that say what changed and why.
- Write tests for the counting rules and place matching from stage 2. Do not snapshot-test the globe or shaders.
- When you are unsure whether something is decided, look in the blueprint's "Decisions for you" and "Already settled" sections. If it is not there, ask.

Start now with the machine check, then tell the owner your plan for stage 1 before you write code.
