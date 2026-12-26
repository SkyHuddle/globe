# Native interaction design brief

Act as a hands-on iOS design lead, motion designer and Swift 6 engineer for this travel journal. Take the approved design from a still concept to a coherent, tactile iPhone experience. Review the running result critically, correct it and compile again. The goal is to make a person want to spin their own world, remember a trip and peel one more sticker.

## References and scope

1. Read GAME_PLAN.md, the relevant blueprint sections, mockups/v9/README.md, and the notes for your assigned surfaces. Look at the actual reference screens. The latest decision is Orbit for the main map, Field Notes paper and postal details inside the navy Passport, and Night Flight for travel memories and year playback. Use the [approved concept sheet](CONCEPTS.jpg) for scale and art direction and the 60 fps motion study when available. The motion study is a visual target. Verify timing again in the actual app. Keep the three tabs and separate add control.
2. Evaluate the current native implementation against those references. Distinguish the early stress test from the product design. Remove prototype clutter from the primary experience. Preserve access to the rendering stress test, city close-ups, sticker comparison and street transition.
3. Use original sources. Look up Apple guidance and relevant implementation references, compare the design with a strong example from the existing product research and identify at least one specific tradeoff. Record links, observations, design choices and a device test for each claim. Do not silently adopt a package or copy a protected asset. Use the supplied artwork. No tracking, added accounts, paid services or network requirement for the globe.
4. Work in the iOS 26+ Xcode project. Keep Swift 6, SwiftUI, RealityKit, Core Haptics and Metal. Improve the real screens. Retain fictional session data and leave the undecided pricing, country policy, name, signing and store choices open.

## Design assignments

- **Orbit**. Compare the first frame to the chosen globe. Make the sphere luminous and dimensional while keeping the continent inks, coastlines and pin labels readable. Keep the camera and pins mathematically aligned. Solve overlaps, limb visibility, rapid re-grabs, flick decay, pinch transitions, cluster separation, arrival and return. A tap should have a predictable destination. Measure the counts against the same sample model used in Places. Avoid rebuilding static geometry or loading textures every frame.
- **Passport and vinyl**. Give the cover believable stock, spine, glancing gold light and a convincing hinge. Make the cream page feel printed, stacked and cut. Protect sticker faces and names. Make the curl track contact, show printed backing and soft contact shadows, support reversing and cancellation, and settle once with a small compression and dissipating ripple. Match haptics to physical events. Make the assisted action as satisfying as the drag. Keep accessible alternatives and readable typography on small and wide screens.
- **Night Flight**. Make a luminous route the hero against a restrained dark globe. Start and finish at the intended coordinates. Preserve legibility across short hops, long trips, vertical routes and the date line. Use deliberate takeoff, a moving plane and clear arrival feedback. Handle interruption, replay, year selection, device rotation, Reduce Motion and large text. Make this a memory of an actual sample visit without implying that a guessed route is a recorded flight.
- **Shell and Places**. Design a hierarchy with consistent margins, weights, icon footprints, readable counts and restrained materials. Use glass for interactive controls. Make tap targets forgiving, linking list, globe, add, memory and passport without losing state. Provide tactile press, selection, transition and completion feedback. Show how to replay a trip without overwhelming the list. Handle empty search, small displays and assistive settings.
- **Integration**. Prioritize immediate response, object continuity and direct manipulation. Reserve elaborate motion for travel, opening and placement. No idle wobble, gratuitous overshoot or constant glitter. Test rapid interruptions and restoring state. Use a short fade or direct state change with Reduce Motion and keep essential feedback visible without sound, movement or colour alone.

## Working method

Assign a specialist to each of Orbit, vinyl and Night Flight. Give all three this same brief. Let each own the files under World, Sticker or Memories and record original sources, decisions, limitations and a reproducible test. The integration lead owns Places, shared data, navigation and the combined build. Make the three screens feel like one journal by using the same country artwork, names, dates, colours and city selection across transitions.

Before writing code, choose one action the screen should invite. Watch the first frame without explanation, then the first second of movement. A person should be able to tell what they touched, what moved, what remains theirs and how to back out. Compare effects against these criteria. Remove any effect that hides a label, does work while resting without a reason or delays the next input.

Review these examples after integration.

1. From a cold start, follow Europe into Lisbon and back. Tap a second destination during a flight. Check for snapped rotations, stale cards and duplicate feedback.
2. From Places, find Porto. The matching city and its visit month should survive replay, dismissal and year selection. Try a long name and a search with no matches.
3. Add Honolulu with the plus and verify 20 countries, 24 states and 166 cities across Map and Places. Returning to the picker should never offer Honolulu twice.
4. Visit Passport. Reverse the pull before leaving the backing, then stick Australia, switch to Map and check the waiting badge. Peel it off and try assisted placement. Repeat with Reduce Motion, VoiceOver and no sound.
5. Return to Night Flight and interrupt a year sequence. Change orientation in flight and put the app in the background. A cancelled trip should never produce a delayed arrival.

## Delivery and verification

Keep each change reviewable, document the evidence and explain how to try it. Compile iPhone and Simulator releases on a standard GitHub Xcode 27 runner. Validate the fixtures, bundle contents and launches. Inspect the actual Map, Places, Passport and Night Flight renders side by side and compare them with the approved concepts. Check for missing assets, text collisions, distorted geometry, stale state and misleading buttons. Correct observed problems before delivery. Keep simulation separate from device evidence. A signed phone trial is required to evaluate thermal behaviour, responsiveness and haptics. Never mark stage 1 approved for the owner.
