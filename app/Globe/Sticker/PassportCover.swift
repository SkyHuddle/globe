import SwiftUI

/// The hinge stays on the spine. Sweep reflected light across the foil as
/// the cover turns towards the viewer, then hide its reverse off the page.
struct PassportCover: View, Animatable {
    var turn: CGFloat

    var animatableData: CGFloat {
        get { turn }
        set { turn = newValue }
    }

    var body: some View {
        GeometryReader { proxy in
            let w = proxy.size.width
            let h = proxy.size.height
            let trim = min(w, h * 0.72)
            let spine = RoundedRectangle(cornerRadius: 14)
            let gleam = sin(.pi * turn)
            let sweep = Double(turn) * 2.7 - 0.18
            // Fade the unprinted lining only after the board clears the page.
            if turn < 0.75 {
                ZStack {
                    if turn < 0.5 {
                        board(w: w, h: h, trim: trim, sweep: sweep)
                    } else {
                        Color(hex: 0x0B2C60)
                        spine.fill(Color(hex: 0xE7DECA)).padding(5)
                        PaperMarks().foregroundStyle(Color(hex: 0x614B34)).opacity(0.09)
                    }
                }
                .overlay {
                    LinearGradient(stops: [
                        .init(color: .black.opacity(0.52), location: 0),
                        .init(color: .white.opacity(0.15), location: 0.022),
                        .init(color: .black.opacity(0.25), location: 0.035),
                        .init(color: .clear, location: 0.058)
                    ], startPoint: .leading, endPoint: .trailing)
                }
                .overlay { spine.strokeBorder(.white.opacity(0.2), lineWidth: 0.7) }
                .clipShape(spine)
                .compositingGroup()
                .shadow(color: .black.opacity(0.46), radius: 1 + gleam * 11, x: gleam * 15, y: 2)
                .rotation3DEffect(.degrees(-180 * Double(turn)), axis: (x: 0, y: 1, z: 0),
                                  anchor: .leading, perspective: 0.34)
                .opacity(min(1, max(0, Double((0.75 - turn) * 6))))
            }
        }
        .accessibilityHidden(true)
    }

    private func board(w: CGFloat, h: CGFloat, trim: CGFloat, sweep: Double) -> some View {
        ZStack {
            Rectangle().fill(LinearGradient(
                colors: [Color(hex: 0x1C4995), Color(hex: 0x123875), Color(hex: 0x062453)],
                startPoint: .topLeading, endPoint: .bottomTrailing))
            Weave()
            ZStack {
                RoundedRectangle(cornerRadius: 12)
                    .stroke(lineWidth: 1.35).padding(trim * 0.04)
                RoundedRectangle(cornerRadius: 10)
                    .stroke(style: StrokeStyle(lineWidth: 0.9, lineCap: .round, dash: [3, 1.5]))
                    .padding(trim * 0.052)
                Text("PASSPORT")
                    .font(.system(size: trim * 0.092, weight: .bold, design: .rounded))
                    .tracking(trim * 0.009)
                    .position(x: w / 2, y: h * 0.20)
                CompassRose()
                    .stroke(lineWidth: trim * 0.003)
                    .frame(width: trim * 0.56, height: trim * 0.56)
                Image(systemName: "airplane")
                    .font(.system(size: trim * 0.2))
                    .rotationEffect(.degrees(-45))
                    .shadow(color: Color(hex: 0x061B48), radius: 3, y: 2)
                Text("WORLD TRAVELLER")
                    .font(.system(size: trim * 0.035, weight: .semibold))
                    .tracking(trim * 0.008)
                    .position(x: w / 2, y: h * 0.83)
            }
            // A continuous gold foil highlight confined to the ink.
            .foregroundStyle(LinearGradient(
                colors: [Color(hex: 0xBF8136), Color(hex: 0xFFE08A),
                         Color(hex: 0xFFFACE), Color(hex: 0xE6AC4B),
                         Color(hex: 0xFFE496)],
                startPoint: UnitPoint(x: sweep - 0.35, y: 0),
                endPoint: UnitPoint(x: sweep + 1, y: 0.85)))
            .shadow(color: .black.opacity(0.55), radius: 0.55, y: 1)
            LinearGradient(colors: [.clear, .white.opacity(0.08), .clear],
                           startPoint: .topLeading, endPoint: .bottomTrailing)
                .offset(x: w * (turn * 5 - 1.25))
        }
    }
}

private struct Weave: View {
    var body: some View {
        Canvas { context, size in
            var horizontal = Path()
            var vertical = Path()
            for y in stride(from: CGFloat(0), to: size.height, by: 2) {
                horizontal.move(to: CGPoint(x: 0, y: y))
                horizontal.addLine(to: CGPoint(x: size.width, y: y))
            }
            for x in stride(from: CGFloat(0), to: size.width, by: 2) {
                vertical.move(to: CGPoint(x: x, y: 0))
                vertical.addLine(to: CGPoint(x: x, y: size.height))
            }
            context.stroke(horizontal, with: .color(.white.opacity(0.06)), lineWidth: 0.55)
            context.stroke(vertical, with: .color(.black.opacity(0.12)), lineWidth: 0.45)
        }
    }
}

private struct CompassRose: Shape {
    nonisolated func path(in rect: CGRect) -> Path {
        let r = rect.width / 2
        var path = Path()
        for radius: CGFloat in [1, 0.86, 0.83] {
            path.addEllipse(in: rect.insetBy(dx: r * (1 - radius), dy: r * (1 - radius)))
        }
        for radius: CGFloat in [0.30, 0.55, 0.73] {
            path.addEllipse(in: rect.insetBy(dx: r * (1 - radius), dy: r * 0.17))
        }
        for i in -3...3 {
            let y = CGFloat(i) * 0.2
            let dx = r * sqrt(0.83 * 0.83 - y * y)
            path.move(to: CGPoint(x: r - dx, y: r * (1 + y)))
            path.addLine(to: CGPoint(x: r + dx, y: r * (1 + y)))
        }
        for i in 0..<72 {
            let angle = CGFloat(i) * .pi / 36
            let inner = r * (i.isMultiple(of: 6) ? 0.89 : 0.94)
            path.move(to: CGPoint(x: r + cos(angle) * inner, y: r + sin(angle) * inner))
            path.addLine(to: CGPoint(x: r + cos(angle) * r * 0.98, y: r + sin(angle) * r * 0.98))
        }
        return path
    }
}
