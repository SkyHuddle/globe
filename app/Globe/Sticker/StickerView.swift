import SwiftUI

struct StickerView: View {
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.colorSchemeContrast) private var contrast
    @Environment(\.dynamicTypeSize) private var textSize
    @Environment(\.scenePhase) private var scenePhase
    @ScaledMetric(relativeTo: .subheadline) private var paperHeight: CGFloat = 60
    @GestureState private var touching = false
    @State private var method: PeelMethod = .shader
    @State private var feedback = PeelFeedback()
    @State private var drag: DragGesture.Value?
    @State private var phase: Phase = .waiting

    private enum Phase { case waiting, landing, placed }
    private let pink = Color(hex: 0xFF7AB8)
    private var blue: Color { Color(hex: contrast == .increased ? 0x121954 : 0x2734BD) }

    var body: some View {
        VStack(spacing: 8) {
            HStack {
                Text("Passport").font(.title2.bold()).lineLimit(1).minimumScaleFactor(0.6)
                Spacer()
                Picker("Peel", selection: $method) {
                    ForEach(PeelMethod.allCases, id: \.self) { method in
                        Text(method.rawValue).tag(method)
                    }
                }
                .pickerStyle(.segmented)
                .frame(maxWidth: 200)
                .disabled(drag != nil || phase == .landing)
            }
            .padding(.horizontal, 16)
            GeometryReader { proxy in
                let layout = PassportLayout(size: proxy.size, paperHeight: paperHeight)
                ZStack(alignment: .topLeading) {
                    book(layout)
                    tray(layout)
                    sticker(layout)
                }
                .frame(width: proxy.size.width, height: proxy.size.height, alignment: .topLeading)
                .coordinateSpace(name: "passport")
            }
        }
        .padding(.bottom, 8)
        .background {
            RadialGradient(colors: [Color(hex: 0x17416E), Color(hex: 0x09142E)],
                           center: .center, startRadius: 0, endRadius: 460)
                .ignoresSafeArea()
        }
        .onAppear { feedback.prepare() }
        .onDisappear { suspend() }
        .onChange(of: scenePhase) { _, active in
            if active == .active { feedback.prepare() } else { suspend() }
        }
        .onChange(of: touching) { _, isTouching in
            // A system gesture can cancel a drag without an onEnded callback.
            if !isTouching && drag != nil { returnToPaper() }
        }
    }

    private func book(_ layout: PassportLayout) -> some View {
        let page = layout.page
        let width = page.width - 18
        let target = layout.target
        let pulling = drag != nil
        return ZStack {
            VStack(spacing: 0) {
                HStack(spacing: 6) {
                    Image(systemName: "globe")
                        .background(Circle().fill(Color(hex: 0xFFC53D)))
                    Text("Countries")
                    Spacer(minLength: 0)
                    if phase == .placed {
                        ViewThatFits {
                            Text("First time in Oceania")
                                .font(.caption.bold())
                                .foregroundStyle(.black)
                                .padding(4)
                                .background(pink, in: Capsule())
                            EmptyView()
                        }
                    }
                    Text("20").font(.title.bold()).foregroundStyle(.black)
                }
                .font(.title3.bold())
                .foregroundStyle(blue)
                .lineLimit(1)
                .minimumScaleFactor(0.7)
                .overlay(alignment: .bottom) { Rectangle().fill(blue).frame(height: 2) }
                .padding(.horizontal, 10)
                .frame(height: layout.header)
                Image("Collection")
                    .resizable()
                    .frame(width: width, height: width * 1600 / 1086)
                    .opacity(pulling ? 0.54 : 1)
                    .frame(height: page.height - layout.header - 10, alignment: .bottom)
                    .clipped()
                    .accessibilityLabel(phase == .placed
                                        ? "20 country stickers including Australia"
                                        : "19 country stickers and a space for Australia")
            }
            .frame(width: page.width, height: page.height)
            .background(Color(hex: 0xF6F1E7))
            .clipShape(RoundedRectangle(cornerRadius: 14))
            .overlay {
                RoundedRectangle(cornerRadius: 14)
                    .strokeBorder(.black.opacity(0.16), lineWidth: 1)
            }
            .background {
                ForEach(1..<4, id: \.self) { i in
                    RoundedRectangle(cornerRadius: 14)
                        .fill(Color(hex: 0xF6F1E7))
                        .stroke(.black.opacity(0.22), lineWidth: 1)
                        .offset(x: CGFloat(4 - i), y: CGFloat(4 - i))
                }
                .background(blue, in: RoundedRectangle(cornerRadius: 16))
                .padding(-5)
            }
            .shadow(color: .black.opacity(0.3), radius: 12, y: 8)
        }
        .position(page.center)
        .overlay {
            Image("Australia").renderingMode(.template).resizable()
                .foregroundStyle(pink)
                .frame(width: target.width, height: target.height)
                .shadow(color: pink, radius: 9)
                .scaleEffect(phase == .placed && !reduceMotion ? 1.22 : 1)
                .opacity(pulling ? 0.48 : phase == .landing && !reduceMotion ? 1 : 0)
                .animation(reduceMotion ? nil : .easeOut(duration: 0.4), value: phase == .placed)
                .position(target.center)
                .allowsHitTesting(false)
                .accessibilityHidden(true)
        }
    }

    private func tray(_ layout: PassportLayout) -> some View {
        let tray = layout.tray
        return HStack(spacing: 6) {
            if phase == .placed {
                Text(textSize.isAccessibilitySize ? "Stuck in" : "Australia is stuck in")
                    .font(.headline)
                    .accessibilityLabel("Australia is stuck in")
                Spacer()
                Button("Peel off") { returnToPaper() }
                    .buttonStyle(.bordered)
            } else {
                Image("Australia").renderingMode(.template).resizable()
                    .foregroundStyle(.black.opacity(0.10))
                    .frame(width: layout.source.width, height: layout.source.height)
                    .accessibilityHidden(true)
                if let drag {
                    VStack(alignment: .leading) {
                        Text(layout.canPlace(drag) ? "Let go to stick it in" : "Pull onto the page").bold()
                        if !textSize.isAccessibilitySize {
                            Text("Or put it back here")
                        }
                    }
                    Spacer(minLength: 0)
                } else {
                    if !textSize.isAccessibilitySize {
                        ViewThatFits(in: .horizontal) {
                            Text("**Australia**\nsticker is waiting").fixedSize()
                            Text("Australia").bold()
                        }
                    }
                    Spacer(minLength: 0)
                    Button(textSize.isAccessibilitySize ? "Stick it" : "Stick it for me") { place() }
                        .buttonStyle(.borderedProminent)
                        .buttonBorderShape(.capsule)
                        .tint(.black)
                        .foregroundStyle(.white)
                        .accessibilityLabel("Stick Australia in my passport")
                        .disabled(phase == .landing)
                }
            }
        }
        .font(.subheadline)
        .lineLimit(2)
        .minimumScaleFactor(0.75)
        .foregroundStyle(phase == .placed ? .white : .black)
        .padding(.horizontal, 8)
        .frame(width: tray.width, height: tray.height)
        .background(phase == .placed ? Color.white.opacity(0.14) : Color(hex: 0xF7F5F0),
                    in: RoundedRectangle(cornerRadius: 12))
        .position(tray.center)
    }

    @ViewBuilder
    private func sticker(_ layout: PassportLayout) -> some View {
        let offset = drag?.translation ?? .zero
        let progress = layout.progress(offset)
        let curl = phase == .waiting && !reduceMotion
            ? 0.32 + 0.08 * progress + 0.20 * sin(progress * .pi) : 0
        let size = phase == .waiting
            ? layout.source.width + (layout.target.width * 1.5 - layout.source.width) * progress
            : layout.target.width
        let center = phase == .waiting ? CGPoint(
            x: layout.source.midX + offset.width, y: layout.source.midY + offset.height
        ) : layout.target.center

        if reduceMotion && phase != .waiting {
            Image("Australia").resizable()
                .frame(width: layout.target.width, height: layout.target.height)
                .position(layout.target.center)
                .transition(.opacity)
                .accessibilityHidden(true)
        } else {
            VinylSticker(method: method, curl: curl)
                .frame(width: size, height: size * 617 / 526)
                .shadow(color: .black.opacity(0.32), radius: 2 + 10 * progress, y: 2 + 12 * progress)
                .scaleEffect(phase == .landing ? 1.06 : 1)
                .rotationEffect(.degrees(reduceMotion ? 0 : Double(progress * 8)))
                .contentShape(Rectangle())
                .gesture(pullGesture(layout))
                .allowsHitTesting(phase == .waiting)
                .accessibilityHidden(true)
                .position(center)
                .transition(.opacity)
        }
    }

    private func pullGesture(_ layout: PassportLayout) -> some Gesture {
        DragGesture(minimumDistance: 1, coordinateSpace: .named("passport"))
            .updating($touching) { _, down, _ in down = true }
            .onChanged { value in
                drag = value
                let point = value.location
                let distance = hypot(point.x - layout.target.midX, point.y - layout.target.midY)
                feedback.pull(layout.progress(value.translation), near: distance < layout.target.width / 2)
            }
            .onEnded { value in
                if layout.canPlace(value) {
                    place()
                } else {
                    returnToPaper()
                }
            }
    }

    private func place() {
        guard phase == .waiting else { return }
        withAnimation(.easeOut(duration: 0.18)) {
            phase = .landing
            drag = nil
        } completion: {
            guard phase == .landing else { return }
            feedback.release(placed: true)
            withAnimation(reduceMotion ? nil : .easeOut(duration: 0.2)) { phase = .placed }
        }
    }

    private func returnToPaper() {
        feedback.release(placed: false)
        withAnimation(reduceMotion ? nil : .easeOut(duration: 0.2)) {
            phase = .waiting
            drag = nil
        }
    }

    private func suspend() {
        feedback.stop()
        drag = nil
        if phase == .landing { phase = .placed }
    }
}

private struct PassportLayout {
    let page: CGRect
    let tray: CGRect
    let target: CGRect
    let source: CGRect
    let header: CGFloat

    init(size: CGSize, paperHeight: CGFloat) {
        let width = min(450, max(19, size.width - 34))
        let stripHeight = max(54, min(paperHeight, size.height * 0.16))
        header = min(50, max(36, size.height * 0.08))
        tray = CGRect(x: (size.width - width) / 2, y: size.height - stripHeight,
                      width: width, height: stripHeight)
        let stickerHeight = min(72, stripHeight * 1.05)
        source = CGRect(x: tray.minX + 8, y: tray.midY - stickerHeight / 2,
                        width: stickerHeight * 526 / 617, height: stickerHeight)

        // Keep the bottom row visible even on a short or landscape display.
        let boardWidth = min(width - 18, max(1, (tray.minY - header - 38) * 1086 / 327))
        let scale = max(0.001, boardWidth / 1086)
        let height = max(header + 11, min(1600 * scale + header + 10, tray.minY - 28))
        page = CGRect(x: (size.width - boardWidth - 18) / 2, y: (tray.minY - height - 10) / 2,
                      width: boardWidth + 18, height: height)
        // Last slot in the 1086 × 1600 v9 sample artwork, measured from its foot.
        target = CGRect(x: page.minX + 9 + 812 * scale, y: page.maxY - 5 - 323 * scale,
                        width: 264 * scale, height: 310 * scale)
    }

    func progress(_ drag: CGSize) -> CGFloat {
        min(1, hypot(drag.width, drag.height) / source.height)
    }

    func canPlace(_ drag: DragGesture.Value) -> Bool {
        page.contains(drag.location) && progress(drag.translation) >= 1
    }
}

private extension CGRect {
    var center: CGPoint { CGPoint(x: midX, y: midY) }
}
