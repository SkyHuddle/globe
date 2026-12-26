import Foundation
import CoreHaptics

/// Short transients at successive points of separation. The pulse train
/// follows the drag speed and falls silent immediately when the finger stops.
@MainActor
final class PeelFeedback {
    private var engine: CHHapticEngine?
    private var friction: (any CHHapticPatternPlayer)?
    private var ready: (any CHHapticPatternPlayer)?
    private var press: (any CHHapticPatternPlayer)?
    private var lastStep = 0
    private var nearTarget = false

    func prepare() {
        guard engine == nil, CHHapticEngine.capabilitiesForHardware().supportsHaptics else { return }
        do {
            let engine = try CHHapticEngine()
            engine.playsHapticsOnly = true
            func tap(_ intensity: Float, _ sharpness: Float) throws -> any CHHapticPatternPlayer {
                let event = CHHapticEvent(eventType: .hapticTransient, parameters: [
                    .init(parameterID: .hapticIntensity, value: intensity),
                    .init(parameterID: .hapticSharpness, value: sharpness)
                ], relativeTime: 0)
                let pattern = try CHHapticPattern(events: [event], parameters: [])
                return try engine.makePlayer(with: pattern)
            }
            friction = try tap(0.20, 0.8)
            ready = try tap(0.42, 0.65)
            press = try tap(0.87, 0.30)
            self.engine = engine
            engine.start(completionHandler: nil)
        } catch {
            // Dragging must still work on devices without haptic output.
            stop()
        }
    }

    func pull(_ progress: CGFloat, near: Bool) {
        let step = Int(progress * 12)
        if near && !nearTarget {
            try? ready?.start(atTime: CHHapticTimeImmediate)
        } else if step != lastStep && step > 0 {
            try? friction?.start(atTime: CHHapticTimeImmediate)
        }
        lastStep = step
        nearTarget = near
    }

    func release(placed: Bool) {
        lastStep = 0
        nearTarget = false
        if placed { try? press?.start(atTime: CHHapticTimeImmediate) }
    }

    func stop() {
        release(placed: false)
        engine?.stop(completionHandler: nil)
        engine = nil
        friction = nil
        ready = nil
        press = nil
    }
}
