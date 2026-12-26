import SwiftUI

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
