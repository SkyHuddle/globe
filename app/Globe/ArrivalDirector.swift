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
    private(set) var journey: Task<Void, Never>?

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
