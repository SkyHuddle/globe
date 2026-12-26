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
    private var generation = 0
    private var enabled = false
    private var lastTick = ContinuousClock.now - .seconds(1)
    private let available = CHHapticEngine.capabilitiesForHardware().supportsHaptics

    func prepare() {
        enabled = true
        guard engine == nil, available else { return }
        do {
            let engine = try CHHapticEngine()
            engine.playsHapticsOnly = true
            engine.isAutoShutdownEnabled = true
            let id = generation
            // A delayed stop from a former tab must never clear the new
            // engine. Recreate the players after media-server resets.
            engine.resetHandler = { @Sendable [weak self] in
                Task { @MainActor in self?.invalidate(id: id, restart: true) }
            }
            engine.stoppedHandler = { @Sendable [weak self] _ in
                Task { @MainActor in self?.invalidate(id: id, restart: false) }
            }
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
            engine.start { @Sendable [weak self] error in
                if error != nil {
                    Task { @MainActor in self?.invalidate(id: id, restart: false) }
                }
            }
        } catch {
            // Dragging must still work on devices without haptic output.
            stop()
        }
    }

    private func invalidate(id: Int, restart: Bool) {
        guard generation == id, enabled else { return }
        stop()
        enabled = true
        if restart { prepare() }
    }

    func pull(_ progress: CGFloat, near: Bool) {
        guard available, enabled else { return }
        if engine == nil { prepare() }
        let step = Int(progress * 7)
        let now = ContinuousClock.now
        if near && !nearTarget {
            try? ready?.start(atTime: CHHapticTimeImmediate)
            lastTick = now
        } else if step > lastStep && now - lastTick > .milliseconds(42) {
            lastTick = now
            try? friction?.start(atTime: CHHapticTimeImmediate)
        }
        lastStep = step
        // Crossing the edge back and forth must not buzz continuously.
        nearTarget = nearTarget || near
    }

    func release(placed: Bool) {
        lastStep = 0
        nearTarget = false
        if placed && enabled {
            if engine == nil { prepare() }
            try? press?.start(atTime: CHHapticTimeImmediate)
        }
    }

    func stop() {
        enabled = false
        generation += 1
        release(placed: false)
        engine?.stop(completionHandler: nil)
        engine = nil
        friction = nil
        ready = nil
        press = nil
    }
}
