import SwiftUI

struct StickerView: View {
    @Binding var placed: Bool
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.colorSchemeContrast) private var contrast
    @Environment(\.dynamicTypeSize) private var textSize
    @Environment(\.scenePhase) private var scenePhase
    @ScaledMetric(relativeTo: .subheadline) private var paperHeight: CGFloat = 62
    @GestureState private var touching = false
    @State private var method: PeelMethod = .shader
    @State private var feedback = PeelFeedback()
    @State private var drag: DragGesture.Value?
    @State private var phase: Phase = .idle
    @State private var open = false
    @State private var wave: CGFloat = 1

    private enum Phase { case idle, lifting, landing }
    private let navy = Color(hex: 0x10264A)
    private let pink = Color(hex: 0xFF86C0)

    var body: some View {
        VStack(spacing: 10) {
            controls
            GeometryReader { proxy in
                let layout = PassportLayout(size: proxy.size, paperHeight: paperHeight)
                let progress = layout.progress(drag?.translation ?? .zero)
                let lift: CGFloat = phase == .lifting ? 1 : progress
                ZStack(alignment: .topLeading) {
                    PassportPage(layout: layout, placed: placed, lift: lift, wave: wave, action: place)
                        .allowsHitTesting(open && phase == .idle)
                        .accessibilityHidden(!open)
                    if open {
                        tray(layout)
                        sticker(layout, lift: lift)
                    } else {
                        Color.clear
                            .frame(width: layout.page.width, height: layout.page.height)
                            .contentShape(Rectangle())
                            .onTapGesture { turnCover() }
                            .position(x: layout.page.midX, y: layout.page.midY)
                            .accessibilityHidden(true)
                        Text("Tap to open")
                            .font(.subheadline.weight(.medium))
                            .position(x: layout.tray.midX, y: layout.tray.midY)
                            .onTapGesture { turnCover() }
                    }
                    PassportCover(turn: open ? 1 : 0)
                        .frame(width: layout.page.width, height: layout.page.height)
                        .position(x: layout.page.midX, y: layout.page.midY)
                        .allowsHitTesting(false)
                }
                .frame(width: proxy.size.width, height: proxy.size.height, alignment: .topLeading)
                .coordinateSpace(name: "passport")
            }
        }
        .foregroundStyle(.white)
        .padding(.bottom, 9)
        .background {
            LinearGradient(colors: [Color(hex: 0x091836), Color(hex: 0x193E6D), Color(hex: 0x0B1732)],
                           startPoint: .top, endPoint: .bottom)
                .ignoresSafeArea()
        }
        .task {
            feedback.prepare()
            if placed || reduceMotion {
                open = true
            } else {
                try? await Task.sleep(for: .milliseconds(320))
                if !Task.isCancelled && !open { turnCover() }
            }
        }
        .onDisappear {
            suspend()
            open = false
        }
        .onChange(of: scenePhase) { _, state in
            if state == .active { feedback.prepare() } else { suspend() }
        }
        .onChange(of: touching) { _, isTouching in
            if !isTouching && drag != nil { returnToPaper() }
        }
    }

    private var controls: some View {
        HStack(spacing: 10) {
            Text("Passport")
                .font(.title.bold()).fontDesign(.rounded)
                .lineLimit(1).minimumScaleFactor(0.65)
            Spacer(minLength: 0)
            Menu {
                Picker("Peel effect", selection: $method) {
                    ForEach(PeelMethod.allCases, id: \.self) { method in
                        Text(method.rawValue).tag(method)
                    }
                }
            } label: {
                Image(systemName: "ellipsis").frame(width: 35, height: 36)
            }
            .accessibilityLabel("Peel effect")
            Button(action: turnCover) {
                Label(open ? "Cover" : "Open", systemImage: "book.closed")
                    .font(.subheadline.bold())
                    .lineLimit(1)
                    .padding(.horizontal, 14).padding(.vertical, 9)
                    .background(.white.opacity(contrast == .increased ? 0.17 : 0.08), in: Capsule())
                    .overlay { Capsule().stroke(.white.opacity(0.23), lineWidth: 1) }
            }
            .buttonStyle(.plain)
        }
        .disabled(phase != .idle || drag != nil)
        .padding(.horizontal, 18)
    }

    private func tray(_ layout: PassportLayout) -> some View {
        let tray = layout.tray
        return HStack(spacing: 10) {
            if placed {
                Image(systemName: "checkmark.circle.fill")
                    .font(.title2).foregroundStyle(Color(hex: 0x7BE6AD))
                Text(textSize.isAccessibilitySize ? "Stuck in" : "Australia is stuck in")
                    .accessibilityLabel("Australia is stuck in")
                Spacer(minLength: 0)
                Button("Peel off") { returnToPaper() }
                    .foregroundStyle(pink)
                    .padding(.trailing, 8)
            } else {
                RoundedRectangle(cornerRadius: 12)
                    .fill(Color(hex: 0xE6DFD4))
                    .frame(width: layout.source.width, height: tray.height * 0.74)
                    .accessibilityHidden(true)
                VStack(alignment: .leading, spacing: 2) {
                    if let drag {
                        Text(layout.canPlace(drag) ? "Release on the page" : "Pull onto the page")
                        if !textSize.isAccessibilitySize { hint("Or return it here") }
                    } else if !textSize.isAccessibilitySize {
                        Text("Australia")
                        hint("Peel to place")
                    }
                }
                Spacer(minLength: 0)
                if drag == nil {
                    Button(action: place) {
                        Text(textSize.isAccessibilitySize ? "Stick it" : "Stick it for me")
                            .font(.subheadline.bold())
                            .padding(.horizontal, 14).padding(.vertical, 12)
                            .foregroundStyle(.white)
                            .background(navy, in: Capsule())
                    }
                    .accessibilityLabel("Stick Australia in my passport")
                }
            }
        }
        .buttonStyle(.plain)
        .font(.headline)
        .fontDesign(.rounded)
        .lineLimit(1)
        .minimumScaleFactor(0.7)
        .foregroundStyle(placed ? .white : navy)
        .padding(.horizontal, 11)
        .frame(width: tray.width, height: tray.height)
        .background(placed ? Color.white.opacity(0.13) : Color(hex: 0xFAF6ED),
                    in: RoundedRectangle(cornerRadius: 20))
        .disabled(phase != .idle)
        .position(x: tray.midX, y: tray.midY)
    }

    private func hint(_ text: String) -> some View {
        Text(text).font(.subheadline)
            .foregroundStyle(contrast == .increased ? navy : Color(hex: 0x596075))
    }

    @ViewBuilder
    private func sticker(_ layout: PassportLayout, lift: CGFloat) -> some View {
        let offset = drag?.translation ?? .zero
        let source = layout.source
        let target = layout.target
        let landing = placed || phase == .landing
        let width = landing ? layout.width : source.width + (layout.width * 1.57 - source.width) * lift
        let curl: CGFloat = landing || reduceMotion ? 0 : 0.22 + 0.57 * lift + 0.44 * sin(.pi * lift)
        let tilt: Double = landing || reduceMotion ? 0 : -7 + 14 * Double(lift)
        let center = CGPoint(x: source.midX + offset.width, y: source.midY + offset.height)
        let peak = CGPoint(x: (source.midX + target.x) / 2,
                           y: (source.midY + target.y) / 2 - min(115, layout.page.height * 0.25))
        if reduceMotion && landing {
            Image("Vinyl-AU").resizable()
                .frame(width: layout.width, height: layout.width * 617 / 526)
                .position(target)
                .transition(.opacity)
                .accessibilityHidden(true)
        } else {
            VinylSticker(method: method, curl: min(1, curl))
                .frame(width: width, height: width * 617 / 526)
                .shadow(color: .black.opacity(0.32), radius: 2 + 10 * lift, y: 2 + 13 * lift)
                .scaleEffect(phase == .landing ? 1.06 : 1)
                .rotationEffect(.degrees(tilt))
                .contentShape(Rectangle())
                .gesture(pullGesture(layout))
                .allowsHitTesting(!landing && phase == .idle)
                .accessibilityHidden(true)
                .position(landing ? target : (phase == .lifting ? peak : center))
                .transition(.opacity)
        }
    }

    private func pullGesture(_ layout: PassportLayout) -> some Gesture {
        DragGesture(minimumDistance: 1, coordinateSpace: .named("passport"))
            .updating($touching) { _, down, _ in down = true }
            .onChanged { value in
                drag = value
                let point = value.location
                let distance = hypot(point.x - layout.target.x, point.y - layout.target.y)
                feedback.pull(layout.progress(value.translation), near: distance < layout.width / 2)
            }
            .onEnded { value in
                if layout.canPlace(value) { land() } else { returnToPaper() }
            }
    }

    private func turnCover() {
        withAnimation(reduceMotion ? nil : .timingCurve(0.55, 0, 0.22, 1, duration: 0.78)) {
            open.toggle()
        }
    }

    private func place() {
        guard phase == .idle, !placed, drag == nil else { return }
        if reduceMotion {
            land()
            return
        }
        feedback.pull(0.4, near: false)
        withAnimation(.timingCurve(0.33, 0, 0.6, 1, duration: 0.21)) {
            phase = .lifting
        } completion: {
            if phase == .lifting { land() }
        }
    }

    private func land() {
        guard !placed else { return }
        wave = reduceMotion ? 1 : 0
        withAnimation(.easeOut(duration: 0.18)) {
            phase = .landing
            drag = nil
        } completion: {
            guard phase == .landing else { return }
            feedback.release(placed: true)
            withAnimation(reduceMotion ? nil : .easeOut(duration: 0.2)) {
                placed = true
                phase = .idle
            }
            withAnimation(.easeOut(duration: 0.38)) { wave = 1 }
        }
    }

    private func returnToPaper() {
        feedback.release(placed: false)
        withAnimation(reduceMotion ? nil : .snappy(duration: 0.3)) {
            placed = false
            phase = .idle
            drag = nil
        }
    }

    private func suspend() {
        feedback.stop()
        drag = nil
        if phase == .landing { placed = true }
        phase = .idle
    }
}
