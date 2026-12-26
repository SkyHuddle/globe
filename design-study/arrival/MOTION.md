# From Tokyo to the passport

Save the visit and queue Japan before the camera moves. The map can then show the whole country even if the traveller leaves halfway through. Only a deliberate drop or tap places the sticker. A second Japanese city changes the map and visit history without triggering another reward.

## Timing from the Swift source

I calculated this schedule from [OrbitFlight](../../app/Globe/World/OrbitCamera.swift), [GlobeView](../../app/Globe/World/GlobeView.swift), [ArrivalDirector](../../app/Globe/ArrivalDirector.swift) and [StickerView](../../app/Globe/Sticker/StickerView.swift). It starts with the first camera move and excludes saving, sheet dismissal, globe preparation and scheduling delays.

| Elapsed from the default globe | What to look for |
| --- | --- |
| 0–0.966 s | Turn 176.31° west from 44°W and zoom from 1× to 6.2×. Tokyo finishes at the centre. Other starting poses change this interval. |
| 0.966–1.866 s | Keep the camera still. Violet spreads from Tokyo, clipped by Japan’s country mask. Hold the finished colour for 60 ms. |
| 1.926–2.646 s | Lift the illustration from the city over 420 ms, settle from 108% to full size over 220 ms, then hold for 80 ms before switching tabs. |
| 2.646–3.576 s | Keep the sticker visible over the tab change. The cover begins turning 70 ms after presentation and turns for 820 ms. The sticker starts towards the liner 180 ms after the switch and reaches it 680 ms later. |
| Until the traveller acts | Leave Japan on the liner with the Passport badge visible. The Simulator capture flags can supply an automatic tap. Test the wait with those flags off. |
| After input | An assisted tap adds 220 ms of lift. A valid drop goes straight to the 180 ms landing. The stamp and count update on successful placement with a 220 ms transition, overlapping the 400 ms settling effect. A rejected pull returns in 240 ms. |

## Decisions and interruption checks

The first implementation in `c7058ba` began fading the transfer image 70 ms before enabling the tray. Cancelling and simply selecting Passport could also start the ordinary 460 ms cover delay or leave a previously closed book shut. These are the two transitions to inspect most closely.

- **Keep one sticker in sight.** A cut straight to a filled page would be quicker but would hide where the souvenir came from and remove the choice to place it. The [Duolingo milestone study](https://blog.duolingo.com/streak-milestone-design-animation) is a useful precedent for reserving a transformation for a milestone. Inspect the last 100 ms of the transfer frame by frame on a narrow phone and in landscape. Watch for a disappearing edge, size jump or second sticker where the overlay meets the liner.
- **Let the traveller take over.** [Apple’s motion guidance](https://developer.apple.com/design/human-interface-guidelines/motion) favours interruptible motion. Try **Open Passport** during the turn, wash and lift, including after closing the book manually. Expect the open liner without a replay. Repeat with Reduce Motion. Confirm the date, country and placement action remain legible without a flight, curl or impact.
- **Resume from the saved visit.** Interrupt each stage with a drag, a tab change, Add or a lock. Wait five seconds and check for a late tab change or haptic. Relaunch and find Japan waiting. Add Kyoto and then Portugal before placing either. Portugal should be first in the tray, Japan second. Interrupt an unconfirmed pull and then an accepted drop. Only the accepted one should count. The badge should clear after both placements.

[InteractionChecks.swift](../../app/Tools/InteractionChecks.swift) exercises journal restoration, duplicate prevention, camera endpoints and mask state. The tab handoff, gesture interruptions and indefinite wait still need interaction tests. Verify haptics and frame pacing on signed hardware.
