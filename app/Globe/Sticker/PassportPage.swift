import SwiftUI

/// All positions use the same coordinate system as the drag, including when
/// the book reflows to a wider page in landscape.
struct PassportLayout {
    let page: CGRect
    let tray: CGRect
    let source: CGRect
    let header: CGFloat
    let columns: Int
    let rows: Int
    let cell: CGSize
    var target: CGPoint { center(19) }
    var width: CGFloat { min(cell.width * 0.88, cell.height * 0.78) }

    init(size: CGSize, paperHeight: CGFloat) {
        let wide = size.width > size.height * 1.25
        let width = max(1, min(size.width - 36, wide ? 650 : 470))
        let trayHeight = max(54, min(paperHeight, size.height * 0.17))
        let trayWidth = min(440, width)
        tray = CGRect(x: (size.width - trayWidth) / 2, y: size.height - trayHeight,
                      width: trayWidth, height: trayHeight)
        let stickerWidth = min(62, trayHeight * 0.94)
        source = CGRect(x: tray.minX + 11, y: tray.midY - stickerWidth * 617 / 1052,
                        width: stickerWidth, height: stickerWidth * 617 / 526)
        let height = max(1, min(width * 1.57, tray.minY - 23))
        page = CGRect(x: (size.width - width) / 2, y: (tray.minY - height - 9) / 2,
                      width: width, height: height)
        header = min(55, max(30, height * 0.095))
        columns = wide ? (height < 190 ? 10 : 7) : 4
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
        page.contains(drag.location) && progress(drag.translation) >= 1
    }
}

struct PassportPage: View {
    let layout: PassportLayout
    let placed: Bool
    let lift: CGFloat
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
                Text("Countries").font(.title3.bold())
                Spacer()
                Text("20").font(.title2.bold())
            }
            .fontDesign(.rounded)
            .lineLimit(1).minimumScaleFactor(0.7)
            .foregroundStyle(navy)
            .frame(width: max(1, page.width - 40), height: layout.header)
            .overlay(alignment: .bottom) { Rectangle().fill(navy.opacity(0.24)).frame(height: 1) }
            .position(x: page.midX, y: page.minY + layout.header / 2)
            collection
            if !placed { slot }
            LandingRipple(progress: wave)
                .frame(width: layout.width, height: layout.width)
                .position(layout.target)
                .allowsHitTesting(false)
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
                    .offset(y: CGFloat(3 - i) * 1.4)
            }
            outline.fill(Color(hex: 0xFBF7EC))
                .stroke(Color(hex: 0xBDB5A6), lineWidth: 0.7)
            PaperMarks().foregroundStyle(navy).opacity(0.065)
            LinearGradient(colors: [Color(hex: 0x6B5133).opacity(0.22), .clear],
                           startPoint: .leading, endPoint: UnitPoint(x: 0.085, y: 0.5))
                .clipShape(outline)
        }
        .frame(width: page.width, height: page.height)
        .compositingGroup()
        .shadow(color: .black.opacity(0.32), radius: 14, y: 8)
    }

    private var collection: some View {
        let side = min(layout.cell.width * 0.93, layout.cell.height * 0.84)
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
            Text("Australia").font(.caption.bold())
                .foregroundStyle(Color(hex: 0x91264B))
                .lineLimit(1).minimumScaleFactor(0.65)
                .frame(width: layout.width, height: layout.width * 1.07)
                .background {
                    RoundedRectangle(cornerRadius: 14)
                        .fill(Color(hex: 0xFFE4EF))
                        .stroke(Color(hex: 0xCD3A86),
                                style: StrokeStyle(lineWidth: 1.5 + lift, dash: [4, 4]))
                        .shadow(color: pink.opacity(0.38 + Double(lift) * 0.3), radius: 9)
                }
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
        Circle()
            .stroke(Color(hex: 0xF32189), lineWidth: 2)
            .shadow(color: Color(hex: 0xFF6FBB), radius: 7)
            .scaleEffect(0.8 + progress)
            .opacity(progress > 0 ? 1 - Double(progress) : 0)
    }
}

/// Low-contrast entry stamps and engraved lines behind the vinyl.
private struct PaperMarks: View {
    var body: some View {
        Canvas { context, size in
            let side = min(size.width, size.height)
            let radius = side * 0.16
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
