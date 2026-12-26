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
            if turn < 0.65 {
                ZStack {
                    spine.fill(LinearGradient(
                        colors: [Color(hex: 0x1C4995), Color(hex: 0x123875), Color(hex: 0x062453)],
                        startPoint: .topLeading, endPoint: .bottomTrailing))
                    Weave()
                    LinearGradient(colors: [.black.opacity(0.5), .white.opacity(0.12), .clear],
                                   startPoint: .leading, endPoint: UnitPoint(x: 0.045, y: 0.5))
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
                    .foregroundStyle(LinearGradient(
                        colors: [Color(hex: 0xDF9B41), Color(hex: 0xFFF3B8), Color(hex: 0xD2A052)],
                        startPoint: .topLeading, endPoint: UnitPoint(x: 1 - turn, y: 0.76)))
                    .shadow(color: .black.opacity(0.48), radius: 0.6, y: 1)
                    LinearGradient(colors: [.clear, .yellow.opacity(0.05), .white.opacity(0.3), .clear],
                                   startPoint: .leading, endPoint: .trailing)
                        .opacity(Double(gleam))
                        .offset(x: w * (turn * 3.8 - 1))
                }
                .clipShape(spine)
                .shadow(color: .black.opacity(0.4), radius: gleam * 14, x: gleam * 13, y: 2)
                .rotation3DEffect(.degrees(-175 * Double(turn)), axis: (x: 0, y: 1, z: 0),
                                  anchor: .leading, perspective: 0.42)
                .opacity(min(1, max(0, Double((0.65 - turn) * 8))))
            }
        }
        .accessibilityHidden(true)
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
