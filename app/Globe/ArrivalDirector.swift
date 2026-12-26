import SwiftUI

/// The saved visit owns the collectible. Cancelling this presentation never
/// removes that visit, and every automatic handoff is tied to one run.
@Observable
final class ArrivalDirector {
    enum Phase { case idle, approach, ink, lift, book }
    private(set) var phase = Phase.idle
    private(set) var destination: Trip?
    private(set) var started = Date.now
    private(set) var inTransit = false
    var trayFrame: CGRect?
    private var journey: Task<Void, Never>?

    func start(_ trip: Trip) {
        cancel()
        destination = trip
        phase = .approach
    }

    func arrived() {
        guard phase == .approach else { return }
        started = .now
        phase = .ink
    }

    func choreograph(reduced: Bool, open: @escaping @MainActor () -> Void) {
        guard phase == .ink else { return }
        journey?.cancel()
        journey = Task { @MainActor [weak self] in
            guard let self else { return }
            do {
                if !reduced {
                    try await Task.sleep(for: .milliseconds(960))
                    started = .now
                    inTransit = true
                    phase = .lift
                    try await Task.sleep(for: .milliseconds(720))
                }
                try Task.checkCancellation()
                phase = .book
                open()
                if !reduced {
                    try await Task.sleep(for: .milliseconds(930))
                    inTransit = false
                }
            } catch { return }
        }
    }

    func skipToBook() {
        cancel()
        phase = .book
    }

    func cancel() {
        journey?.cancel()
        journey = nil
        phase = .idle
        inTransit = false
        destination = nil
        trayFrame = nil
    }
}

struct ArrivalTransfer: View {
    let director: ArrivalDirector
    let trip: Trip

    var body: some View {
        GeometryReader { proxy in
            let size = proxy.size
            let frame = proxy.frame(in: .global)
            let end = director.trayFrame.map { CGPoint(x: $0.midX - frame.minX, y: $0.midY - frame.minY) }
                ?? CGPoint(x: size.width * 0.16, y: size.height - 48)
            TimelineView(.animation) { clock in
                let t = max(0, clock.date.timeIntervalSince(director.started))
                let raise = smooth(t / 0.42)
                let settle = smooth((t - 0.42) / 0.22)
                let travel = smooth((t - 0.90) / 0.68)
                let side = max(1, min(162, min(size.width, size.height) * 0.41))
                let scale = (0.09 + 0.99 * raise - 0.08 * settle) * (1 - travel) + travel * (director.trayFrame?.width ?? 59) / side
                let x = size.width / 2 + (end.x - size.width / 2) * travel
                let y = size.height / 2 + (end.y - size.height / 2) * travel
                    - (38 * raise + 70 * travel) * (1 - travel)
                VinylPrint(artwork: trip.artwork, finish: VinylFinish.collection.resolved(for: trip.id),
                           light: 0.12 + 0.62 * raise - 0.4 * travel)
                    .frame(width: side, height: side * VinylCut(trip.id).aspect)
                    .shadow(color: .black.opacity(0.4), radius: 10, y: 11)
                    .scaleEffect(scale)
                    .rotation3DEffect(.degrees(-54 * (1 - raise)), axis: (x: 1, y: 0.3, z: 0))
                    .rotationEffect(.degrees(-17 + 24 * raise - 14 * travel))
                    .opacity(min(1, raise * 4))
                    .position(x: x, y: y)
            }
        }
        .allowsHitTesting(false)
        .accessibilityHidden(true)
    }

    private func smooth(_ value: Double) -> CGFloat {
        let t = min(1, max(0, value))
        return CGFloat(t * t * (3 - 2 * t))
    }
}
