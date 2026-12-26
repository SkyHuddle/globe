import SwiftUI

/// All positions use the same coordinate system as the drag, including when
/// the book reflows to a wider page in landscape.
struct PassportLayout: Equatable {
    let page: CGRect
    let tray: CGRect
    let source: CGRect
    let header: CGFloat
    let columns: Int
    let rows: Int
    let cell: CGSize
    var target: CGPoint { center(19) }
    var origin: CGPoint { CGPoint(x: source.midX, y: source.midY) }
    var width: CGFloat { min(cell.width * 0.88, cell.height * 0.77) }

    init(size: CGSize, paperHeight: CGFloat) {
        let wide = size.width > size.height * 1.25
        let width = max(1, min(size.width - 36, wide ? 650 : 470))
        let trayHeight = max(54, min(paperHeight, max(62, size.height * 0.17)))
        let trayWidth = min(440, width)
        tray = CGRect(x: (size.width - trayWidth) / 2, y: size.height - trayHeight,
                      width: trayWidth, height: trayHeight)
        let stickerWidth = min(62, trayHeight * 0.94, trayWidth * 0.165)
        source = CGRect(x: tray.minX + 11, y: tray.midY - stickerWidth * 617 / 1052,
                        width: stickerWidth, height: stickerWidth * 617 / 526)
        let height = max(1, min(width * 1.57, tray.minY - 23))
        page = CGRect(x: (size.width - width) / 2, y: (tray.minY - height - 9) / 2,
                      width: width, height: height)
        header = min(61, max(36, height * 0.095))
        columns = wide ? (height < 202 ? 10 : 7) : (height < width * 1.16 ? 5 : 4)
        rows = (20 + columns - 1) / columns
        cell = CGSize(width: max(1, width - 18) / CGFloat(columns),
                      height: max(1, height - header - 14) / CGFloat(rows))
    }

    func center(_ index: Int) -> CGPoint {
        CGPoint(x: page.minX + 9 + cell.width * (CGFloat(index % columns) + 0.5),
                y: page.minY + header + 3 + cell.height * (CGFloat(index / columns) + 0.5))
    }

    func progress(_ drag: CGSize) -> CGFloat {
        min(1, hypot(drag.width, drag.height) / source.height)
    }

    func canPlace(_ drag: DragGesture.Value) -> Bool {
        page.contains(drag.location) && progress(drag.translation) >= 0.8
    }
}

struct PassportPage: View {
    let layout: PassportLayout
    let placed: Bool
    let lift: CGFloat
    let ready: Bool
    let wave: CGFloat
    let action: () -> Void

    private let codes = ["MX", "IS", "PT", "PE", "FR", "CR", "US", "MA", "CA", "GR",
                         "JP", "BR", "ES", "GB", "BS", "DE", "IT", "CO", "NL"]
    private let navy = Color(hex: 0x10264A)
    private let pink = Color(hex: 0xFF6FBB)
    private var page: CGRect { layout.page }
    private var outline: RoundedRectangle { RoundedRectangle(cornerRadius: 14) }

    var body: some View {
        ZStack(alignment: .topLeading) {
            paper.position(x: page.midX, y: page.midY)
            HStack {
                Text("Countries")
                    .font(.title2.bold()).fontDesign(.serif)
                    .foregroundStyle(navy)
                Spacer()
                Text(Trip.samples.count, format: .number)
                    .font(.title3.bold()).fontDesign(.rounded)
                    .foregroundStyle(Color(hex: 0xA34633))
                    .padding(4)
                    .frame(width: layout.header * 0.95, height: layout.header * 0.81)
                    .background {
                        Ellipse().stroke(lineWidth: 1.3)
                        Ellipse().stroke(lineWidth: 0.6).padding(2.5)
                    }
                    .foregroundStyle(Color(hex: 0xB5553F))
                    .rotationEffect(.degrees(8))
            }
            .lineLimit(1).minimumScaleFactor(0.65)
            .dynamicTypeSize(...DynamicTypeSize.xxxLarge)
            .accessibilityElement(children: .ignore)
            .accessibilityLabel("\(Trip.samples.count) countries")
            .frame(width: max(1, page.width - 40), height: layout.header)
            .overlay(alignment: .bottom) { Rectangle().fill(navy.opacity(0.24)).frame(height: 1) }
            .position(x: page.midX, y: page.minY + layout.header / 2)
            LandingRipple(progress: wave)
                .frame(width: layout.width, height: layout.width * 617 / 526)
                .position(layout.target)
                .mask {
                    outline.frame(width: page.width, height: page.height)
                        .position(x: page.midX, y: page.midY)
                }
                .allowsHitTesting(false)
                .accessibilityHidden(true)
            collection
            if !placed { slot }
        }
    }

    private var paper: some View {
        ZStack {
            RoundedRectangle(cornerRadius: 18)
                .fill(Color(hex: 0x1C59AD))
                .stroke(Color(hex: 0x518AE6), lineWidth: 1)
                .padding(-6)
            ForEach(0..<3, id: \.self) { i in
                outline.fill(Color(hex: 0xEEE6D4))
                    .stroke(Color(hex: 0xBDB5A6), lineWidth: 0.6)
                    .offset(x: CGFloat(3 - i) * 0.44, y: CGFloat(3 - i) * 1.4)
            }
            outline.fill(LinearGradient(
                colors: [Color(hex: 0xF6F0E3), Color(hex: 0xFFFBF2), Color(hex: 0xF7F0E1)],
                startPoint: .topLeading, endPoint: .bottomTrailing))
                .stroke(Color(hex: 0xBDB5A6), lineWidth: 0.7)
            PaperMarks().foregroundStyle(navy).opacity(0.088).clipShape(outline)
            LinearGradient(colors: [Color(hex: 0x6B5133).opacity(0.22), .clear],
                           startPoint: .leading, endPoint: UnitPoint(x: 0.085, y: 0.5))
                .clipShape(outline)
        }
        .frame(width: page.width, height: page.height)
        .compositingGroup()
        .shadow(color: .black.opacity(0.32), radius: 14, y: 8)
    }

    private var collection: some View {
        let side = min(layout.cell.width * 0.92, layout.cell.height * 0.91)
        return ZStack {
            ForEach(codes.indices, id: \.self) { i in
                Image("Vinyl-" + codes[i])
                    .resizable().scaledToFit()
                    .frame(width: side, height: side)
                    .rotationEffect(.radians(0.057 * sin(Double(i) * 4.6)))
                    .shadow(color: .black.opacity(0.3), radius: 2, y: 2)
                    .position(layout.center(i))
            }
        }
        .opacity(1 - Double(lift) * 0.49)
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(placed ? "20 country stickers including Australia" : "19 country stickers")
    }

    private var slot: some View {
        Button(action: action) {
            Text(layout.width < 57 ? "AU" : "Australia").font(.caption.bold())
                .dynamicTypeSize(...DynamicTypeSize.xLarge)
                .foregroundStyle(Color(hex: 0x91264B))
                .lineLimit(1).minimumScaleFactor(0.65)
                .offset(y: layout.width * 0.18)
                .frame(width: layout.width, height: layout.width * 617 / 526)
                .background {
                    AustraliaCut()
                        .fill(Color(hex: ready ? 0xFFB6D7 : 0xFFE4EF))
                        .stroke(Color(hex: 0xCD3A86),
                                style: StrokeStyle(lineWidth: ready ? 2.3 : 1.35, dash: ready ? [] : [4, 3]))
                        .shadow(color: pink.opacity(0.38 + Double(lift) * 0.3), radius: 9)
                }
                .frame(minWidth: 44, minHeight: 44)
                .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .accessibilityLabel("Stick Australia in the empty space")
        .position(layout.target)
    }
}

private struct LandingRipple: View, Animatable {
    var progress: CGFloat

    var animatableData: CGFloat {
        get { progress }
        set { progress = newValue }
    }

    var body: some View {
        AustraliaCut()
            .stroke(Color(hex: 0xF32189), lineWidth: 2)
            .shadow(color: Color(hex: 0xFF6FBB), radius: 7)
            .scaleEffect(0.96 + progress * 0.56)
            .opacity(progress > 0 ? 1 - Double(progress) : 0)
    }
}

/// Low-contrast entry stamps and engraved lines behind the vinyl.
struct PaperMarks: View {
    var body: some View {
        Canvas { context, size in
            let side = min(size.width, size.height)
            let radius = side * 0.16
            var dots = Path()
            for y in stride(from: CGFloat(8), to: size.height, by: 12) {
                for x in stride(from: CGFloat(8), to: size.width, by: 12) {
                    dots.addEllipse(in: CGRect(x: x, y: y, width: 1, height: 1))
                }
            }
            context.fill(dots, with: .foreground)
            for point in [CGPoint(x: 0.26, y: 0.38), CGPoint(x: 0.72, y: 0.73)] {
                var stamp = context
                stamp.translateBy(x: point.x * size.width, y: point.y * size.height)
                stamp.rotate(by: .degrees(point.x < 0.5 ? -18 : 14))
                let rect = CGRect(x: -radius, y: -radius, width: radius * 2, height: radius * 2)
                stamp.stroke(Path(ellipseIn: rect), with: .foreground, lineWidth: 1.8)
                stamp.stroke(Path(ellipseIn: rect.insetBy(dx: 4, dy: 4)),
                             with: .foreground, lineWidth: 0.9)
                let plane = Image(systemName: "airplane").renderingMode(.template)
                stamp.draw(plane, in: rect.insetBy(dx: radius * 0.56, dy: radius * 0.56))
                for j in -2...2 {
                    let y = CGFloat(j) * 5
                    var path = Path()
                    path.move(to: CGPoint(x: radius * 0.64, y: y))
                    path.addCurve(to: CGPoint(x: radius * 1.65, y: y),
                                  control1: CGPoint(x: radius, y: y - 8),
                                  control2: CGPoint(x: radius * 1.25, y: y + 8))
                    stamp.stroke(path, with: .foreground, lineWidth: 1)
                }
            }
        }
        .clipped()
        .accessibilityHidden(true)
    }
}


/// A simplified die line shared by the backing, the slot and the press wave.
/// Coordinates are fractions of the supplied Australian sticker.
struct AustraliaCut: Shape {
    nonisolated func path(in rect: CGRect) -> Path {
        var p = Path()
        p.move(to: CGPoint(x: 0.42, y: 0.05))
        p.addQuadCurve(to: CGPoint(x: 0.48, y: 0), control: CGPoint(x: 0.43, y: 0))
        p.addLine(to: CGPoint(x: 0.64, y: 0.01))
        p.addQuadCurve(to: CGPoint(x: 0.79, y: 0.09), control: CGPoint(x: 0.67, y: 0.06))
        p.addCurve(to: CGPoint(x: 0.96, y: 0.38), control1: CGPoint(x: 0.93, y: 0.12),
                   control2: CGPoint(x: 1.01, y: 0.23))
        p.addCurve(to: CGPoint(x: 0.99, y: 0.91), control1: CGPoint(x: 0.92, y: 0.53),
                   control2: CGPoint(x: 1, y: 0.59))
        p.addQuadCurve(to: CGPoint(x: 0.91, y: 1), control: CGPoint(x: 1, y: 1))
        p.addLine(to: CGPoint(x: 0.08, y: 0.98))
        p.addQuadCurve(to: CGPoint(x: 0, y: 0.9), control: CGPoint(x: 0, y: 0.98))
        p.addLine(to: CGPoint(x: 0.03, y: 0.65))
        p.addCurve(to: CGPoint(x: 0.26, y: 0.44), control1: CGPoint(x: 0, y: 0.55),
                   control2: CGPoint(x: 0.17, y: 0.54))
        p.addLine(to: CGPoint(x: 0.43, y: 0.29))
        p.closeSubpath()
        return p.applying(CGAffineTransform(translationX: rect.minX, y: rect.minY)
            .scaledBy(x: rect.width, y: rect.height))
    }
}
