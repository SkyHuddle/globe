import SwiftUI

struct PassportPage: View {
    let layout: PassportLayout
    let collected: [Trip]
    let waiting: Trip?
    let sample: Bool
    let finish: VinylFinish
    let lift: CGFloat
    let ready: Bool
    let wave: CGFloat
    var pulseID: String? = nil
    let action: () -> Void
    let replay: (Trip) -> Void
    var exporting = false

    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    private let navy = Color(hex: 0x10264A)
    private let rust = Color(hex: 0xA34633)
    private var page: CGRect { layout.page }
    private var outline: RoundedRectangle { RoundedRectangle(cornerRadius: 14) }

    var body: some View {
        ZStack(alignment: .topLeading) {
            paper.position(x: page.midX, y: page.midY)
            header
            if layout.count == 0 {
                empty
            } else {
                collection
                if let waiting { slot(waiting) }
                if layout.single, let trip = waiting ?? collected.first {
                    caption(trip)
                }
            }
        }
        .foregroundStyle(navy)
    }

    private var header: some View {
        HStack(spacing: 8) {
            Text("Stickers")
                .font(.title2.bold()).fontDesign(.serif)
                .layoutPriority(1)
            Spacer(minLength: 0)
            if !layout.single, let last = collected.last {
                postmark(last, compact: true)
            } else if sample {
                Text("SAMPLE").font(.caption2.bold()).tracking(1.1)
                    .foregroundStyle(navy.opacity(0.69))
            }
            Text(collected.count, format: .number)
                .contentTransition(reduceMotion ? .identity : .numericText(value: Double(collected.count)))
                .font(.title3.bold()).fontDesign(.rounded)
                .monospacedDigit()
                .foregroundStyle(rust).padding(4)
                .frame(width: layout.header * 0.95, height: layout.header * 0.81)
                .background {
                    Ellipse().stroke(lineWidth: 1.3)
                    Ellipse().stroke(lineWidth: 0.6).padding(2.5)
                }
                .foregroundStyle(rust)
                .rotationEffect(.degrees(8))
        }
        .lineLimit(1).minimumScaleFactor(0.67)
        .dynamicTypeSize(...DynamicTypeSize.xLarge)
        .accessibilityElement(children: .combine)
        .frame(width: max(1, page.width - 40), height: layout.header)
        .overlay(alignment: .bottom) { Rectangle().fill(navy.opacity(0.24)).frame(height: 1) }
        .position(x: page.midX, y: page.minY + layout.header / 2)
    }

    private func postmark(_ trip: Trip, compact: Bool) -> some View {
        Text("\(trip.id)  ·  \(trip.stampLabel)")
            .textCase(.uppercase)
            .font(compact ? .caption2.bold() : .subheadline.bold())
            .fontDesign(.monospaced)
            .lineLimit(1).minimumScaleFactor(0.65)
            .padding(.horizontal, compact ? 6 : 12)
            .padding(.vertical, compact ? 3 : 7)
            .overlay {
                RoundedRectangle(cornerRadius: 4).strokeBorder(lineWidth: 1.3)
                RoundedRectangle(cornerRadius: 2).strokeBorder(lineWidth: 0.5).padding(2.5)
            }
            .foregroundStyle(rust)
            .rotationEffect(.degrees(compact ? -3 : -5))
            .id(trip.id)
            .transition(reduceMotion ? .opacity : .scale(scale: 1.16).combined(with: .opacity))
            .accessibilityLabel("\(trip.country) visited \(trip.stampLabel)")
    }

    private func caption(_ trip: Trip) -> some View {
        VStack(spacing: layout.footer < 100 ? 6 : 12) {
            Text("\(trip.city.name), \(trip.country)")
                .font(.title2.bold()).fontDesign(.serif)
                .lineLimit(1).minimumScaleFactor(0.59)
            if collected.isEmpty {
                Text(trip.stampLabel).font(.subheadline.weight(.medium))
                    .foregroundStyle(navy.opacity(0.76))
            } else {
                postmark(trip, compact: layout.footer < 100)
            }
        }
        .dynamicTypeSize(...DynamicTypeSize.xLarge)
        .frame(width: page.width - 40, height: layout.footer)
        .position(x: page.midX, y: page.maxY - layout.footer / 2 - 8)
    }

    private var empty: some View {
        VStack(spacing: 10) {
            if page.height > 260 {
                Image(systemName: "globe.americas")
                    .font(.system(size: min(92, page.height * 0.2), weight: .thin))
                    .foregroundStyle(rust)
                    .accessibilityHidden(true)
            }
            Text("Your first sticker")
                .font(.title2.bold()).fontDesign(.serif)
            if page.height > 170 {
                Text("Add a place you’ve been to and your sticker will be waiting here.")
                    .font(.body).multilineTextAlignment(.center)
            }
        }
        .dynamicTypeSize(...DynamicTypeSize.xxLarge)
        .frame(width: max(1, min(270, page.width - 44)))
        .position(x: page.midX, y: page.midY + layout.header / 2)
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
        ZStack {
            ForEach(Array(collected.enumerated()), id: \.element.id) { index, trip in
                let cut = VinylCut(trip.id)
                let width = layout.stickerWidth(cut)
                let last = index == collected.count - 1
                let pressure: CGFloat = pulseID == trip.id ? max(0, 1 - 2 * wave) : 0
                if last && !exporting && pulseID == trip.id {
                    LandingRipple(artwork: trip.artwork, progress: wave)
                        .frame(width: width, height: width * cut.aspect)
                        .position(layout.center(index))
                        .mask {
                            outline.frame(width: page.width, height: page.height)
                                .position(x: page.midX, y: page.midY)
                        }
                        .allowsHitTesting(false)
                        .accessibilityHidden(true)
                }
                CollectedVinyl(trip: trip, width: width, cell: layout.cell, finish: finish, replay: replay)
                    .scaleEffect(x: 1 + 0.055 * pressure, y: 1 - 0.03 * pressure)
                    .rotationEffect(.radians(layout.single || last ? 0 : 0.049 * sin(Double(index) * 4.6)))
                    .position(layout.center(index))
                    .transition(.identity)
            }
        }
        .opacity(1 - Double(lift) * 0.47)
    }

    private func slot(_ trip: Trip) -> some View {
        Button(action: action) {
            Image(trip.artwork).renderingMode(.template).resizable()
                .foregroundStyle(Color(hex: ready ? 0xFFB6D7 : 0xF9D9E8))
                .frame(width: layout.width, height: layout.width * layout.cut.aspect)
                .shadow(color: Color(hex: 0xBE3076).opacity(0.75), radius: 1.2)
                .shadow(color: Color(hex: 0xFF6FBB).opacity(0.3 + Double(lift) * 0.32), radius: 9)
                .overlay {
                    VStack(spacing: 5) {
                        if layout.width > 95 {
                            Image(systemName: ready ? "checkmark.circle.fill" : "hand.draw")
                                .font(.title)
                                .accessibilityHidden(true)
                        }
                        Text(layout.width < 58 ? trip.id : trip.country)
                            .font(layout.width > 95 ? .headline : .caption.bold())
                            .lineLimit(1).minimumScaleFactor(0.65)
                    }
                    .padding(.horizontal, 4)
                    .foregroundStyle(Color(hex: 0x862645))
                    .dynamicTypeSize(...DynamicTypeSize.xLarge)
                    .offset(y: layout.width * 0.19)
                }
                .frame(minWidth: min(44, layout.cell.width), minHeight: min(44, layout.cell.height))
                .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .accessibilityLabel("Stick \(trip.country) in the empty space")
        .position(layout.target)
    }
}

private struct LandingRipple: View, Animatable {
    let artwork: String
    var progress: CGFloat

    var animatableData: CGFloat {
        get { progress }
        set { progress = newValue }
    }

    var body: some View {
        if progress < 1 {
            Image(artwork).renderingMode(.template).resizable()
                .foregroundStyle(Color(hex: 0xFF6FBB))
                .shadow(color: Color(hex: 0xE92379), radius: 6)
                .scaleEffect(0.96 + progress * 0.38)
                .opacity(progress > 0 ? (1 - Double(progress)) * 0.6 : 0)
        }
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
