# First arrival on Orbit

## What changed

The earlier Simulator home matched the blue Orbit concept well, particularly the Atlantic framing and the six white markers. Its texture already had all twenty countries painted. That made it impossible to show an honest first visit. Map now uses a separate neutral globe and a country lookup generated from the project's Natural Earth and NASA inputs. Night Flight's original artwork and the optional full-geometry stress test remain separate.

The first screen says “Your world” and offers “Add your first city”. Adding Tokyo centres the city before violet reaches the rest of Japan. The camera turns by the shorter longitude difference while the lens is wide, then closes in at the end. At 6.2× zoom most of the archipelago fits beside the marker. The date comes from the selected visit. A second city adds a marker without a second reveal. An interruption retains the trip and its country colour. The first waiting sticker supplies the Passport invitation at world scale.

## Decisions and evidence

| Decision and source | Alternative and tradeoff | Verify on a phone |
| --- | --- | --- |
| [Apple's Maps guidance](https://developer.apple.com/design/human-interface-guidelines/maps) recommends progressive disclosure of clustered points. The numbered head recedes into its real tip as local points grow at projected city coordinates. | The previous abrupt swap was cheap but difficult to follow during a slow pinch. A continuous crossfade briefly draws both layers. Only one layer accepts touches and VoiceOver at any time. | Oscillate around 1.67× over Europe. Confirm that a tap picks just one group. Repeat with VoiceOver and Reduce Motion. |
| [Apple on motion](https://developer.apple.com/design/human-interface-guidelines/motion) recommends interruptible feedback. The approach uses the camera already on screen. The reveal uses the director's start time. | A route cut or second globe would allow independent staging but lose the current pose. The north-up approach minimises yaw and does not claim to trace an actual journey. | Add Tokyo from the Atlantic view. Drag during approach and again during the wash on a different country. Check the latest visit and queued sticker after each interruption. Reduce Motion should reach the completed state directly. |
| [RealityKit's Metal API reference](https://developer.apple.com/metal/Metal-RealityKit-APIs.pdf), [BaseColor](https://developer.apple.com/documentation/realitykit/custommaterial/basecolor-swift.property) and [raw texture values](https://developer.apple.com/documentation/realitykit/textureresource/semantic-swift.enum/raw) distinguish display colour from data. A single sphere uses a lit relief texture, a lookup and a four-float uniform. | Per-country meshes for every frame would increase draw calls and risk overlapping coasts. The lookup adds one texture in memory. Its 4096×2048 grid limits tiny islands and border precision. | Compare empty, Japan only and sample. Inspect Tokyo, Lisbon, Detroit, the Bahamas and the date line at maximum zoom. Check for jumps in edge colour and measure memory and GPU time in Instruments. |
| [SceneEvents.Update](https://developer.apple.com/documentation/realitykit/sceneevents/update) provides a frame event. The one-shot subscription delays controls and halo until the scene starts updating. | A fixed timer guesses the cost of texture decoding. A scene update is a readiness signal, not proof that every pixel has reached the display. SwiftUI's animation timeline pauses at rest. RealityKit can still render independently. | Cold-launch offline on the oldest supported phone. Look for detached markers or a featureless blue disc. Check idle GPU activity, then run Test 300 pins and Spin for ten minutes. |

## Rebuild and scope

Use the same verified inputs and environment as [the offline geography tools](../../app/Tools/geo/README.md). From the repository root run `python3 app/Tools/geo/orbit_land.py "$work"`. No generator or external download runs on the phone.

- `OrbitLand.jpg` contains neutral slate relief, shelves, sea and fine boundaries.
- `OrbitIDs.png` stores eight times the one-based country index in red. Green contains fractional land coverage of eligible countries. Blue contains outline intensity. Sample red at the nearest base-level texel to avoid inventing IDs along borders.
- The twenty codes match `OrbitInk.codes`. A twenty-bit integer fits exactly in one Float. The other uniform values specify the current country, front radius and softness. During the wash the camera points directly at the selected city. Distance between unit surface directions is continuous around the date line. The country lookup clips both colour and leading highlight. Only uniforms change during the wash.
- The prototype colours a whole illustrated country once visited. US subdivisions share one country ID. US state totals still come from recorded region codes. These drawing units do not establish final country or territory policy.

## Local checks

I verified the three source hashes and matched the twenty generated codes against the Swift order and Trips.json. An independent Python check compared each single-country bit against all 8,388,608 texels. Empty selected none. All 165 original cities had the intended country within one texel horizontally and vertically. Five spot checks included Tokyo, Lisbon, Paris, Chicago and Brasília. A point in open ocean had ID zero.

For the Tokyo approach, the percentage of Japan's lookup texels reached by the midpoint of the front at 0%, 25%, 50%, 75% and 100% of its 0.90-second wash was respectively 0%, 20.6%, 53.1%, 97.6% and 100%. These are CPU checks of the input data and equations. They do not establish actual Metal frame timing, display quality or thermal behaviour.
