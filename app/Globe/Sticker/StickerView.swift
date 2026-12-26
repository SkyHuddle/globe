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
    @State private var didPresent = false
    @State private var operation = 0
    @State private var haptics = true
    @State private var wave: CGFloat = 1

    private enum Phase { case idle, lifting, landing, pressing, peeling, returning }
    private let navy = Color(hex: 0x10264A)
    private let pink = Color(hex: 0xFF86C0)

    var body: some View {
        VStack(spacing: 10) {
            controls
            GeometryReader { proxy in
                let layout = PassportLayout(size: proxy.size, paperHeight: paperHeight)
                let progress = layout.progress(drag?.translation ?? .zero)
                let lift: CGFloat = phase == .lifting || phase == .peeling ? 1 : progress
                let ready = drag.map(layout.canPlace) ?? (phase == .lifting || phase == .landing)
                ZStack(alignment: .topLeading) {
                    PassportPage(layout: layout, placed: placed && phase != .peeling,
                                 lift: lift, ready: ready, wave: wave, action: place)
                        .allowsHitTesting(open && phase == .idle)
                        .accessibilityHidden(!open)
                    if open {
                        tray(layout)
                        sticker(layout, lift: lift)
                        if !placed {
                            Color.clear
                                .frame(width: layout.source.width + 12, height: layout.source.height)
                                .contentShape(Rectangle())
                                .gesture(pullGesture(layout))
                                .onTapGesture { place() }
                                .position(layout.origin)
                                .accessibilityHidden(true)
                        }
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
                            .accessibilityHidden(true)
                    }
                    PassportCover(turn: open ? 1 : 0)
                        .frame(width: layout.page.width, height: layout.page.height)
                        .position(x: layout.page.midX, y: layout.page.midY)
                        .allowsHitTesting(false)
                }
                .frame(width: proxy.size.width, height: proxy.size.height, alignment: .topLeading)
                .coordinateSpace(name: "passport")
                .onChange(of: layout) { _, _ in
                    if phase != .idle || drag != nil { resetInteraction() }
                }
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
            if haptics { feedback.prepare() }
            guard !didPresent else { return }
            didPresent = true
            #if targetEnvironment(simulator)
            if UserDefaults.standard.bool(forKey: "showCover") { return }
            #endif
            if placed || reduceMotion {
                open = true
            } else {
                let id = operation
                try? await Task.sleep(for: .milliseconds(540))
                if !Task.isCancelled && id == operation && !open { turnCover() }
                #if targetEnvironment(simulator)
                if UserDefaults.standard.bool(forKey: "previewMotion") {
                    try? await Task.sleep(for: .seconds(2))
                    if !Task.isCancelled { place() }
                }
                #endif
            }
        }
        .onDisappear { suspend() }
        .onChange(of: scenePhase) { _, state in
            if state == .active {
                if haptics { feedback.prepare() }
            } else { suspend() }
        }
        .onChange(of: reduceMotion) { _, _ in resetInteraction() }
        .onChange(of: haptics) { _, enabled in
            if enabled { feedback.prepare() } else { feedback.stop() }
        }
        .onChange(of: touching) { _, isTouching in
            if !isTouching && drag != nil { cancelPull() }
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
                Toggle("Sticker haptics", isOn: $haptics)
            } label: {
                Image(systemName: "ellipsis").frame(width: 44, height: 44)
            }
            .glassEffect(.regular, in: Circle())
            .accessibilityLabel("Sticker options")
            Button(action: turnCover) {
                Label(open ? "Cover" : "Open", systemImage: "book.closed")
                    .labelStyle(.titleAndIcon)
                    .font(.subheadline.bold())
                    .lineLimit(1)
                    .padding(.horizontal, 13)
                    .frame(minHeight: 44)
            }
            .buttonStyle(.plain)
            .glassEffect(.regular.interactive(), in: Capsule())
            .accessibilityLabel(open ? "Close passport" : "Open passport")
        }
        .dynamicTypeSize(...DynamicTypeSize.xLarge)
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
                Button(action: peelOff) {
                    Text("Peel off").frame(minHeight: 44)
                }
                    .accessibilityLabel("Peel Australia off the page")
                    .foregroundStyle(pink)
                    .padding(.trailing, 8)
            } else {
                AustraliaCut()
                    .fill(Color(hex: 0xE6DFD4))
                    .stroke(Color(hex: 0xB8AF9D), lineWidth: 0.7)
                    .frame(width: layout.source.width, height: layout.source.height)
                    .rotationEffect(.degrees(reduceMotion ? 0 : -7))
                    .background { BackingPrint().opacity(0.3).frame(height: tray.height).clipped() }
                    .accessibilityHidden(true)
                VStack(alignment: .leading, spacing: 2) {
                    if let drag {
                        Text(layout.canPlace(drag) ? "Let go to stick it in" : "Pull onto the page")
                        if !textSize.isAccessibilitySize { hint("Or return it here") }
                    } else if !textSize.isAccessibilitySize && tray.width >= 313 {
                        Text("Australia")
                        hint("Peel to place")
                    }
                }
                Spacer(minLength: 0)
                if drag == nil {
                    Button(action: place) {
                        Text(textSize.isAccessibilitySize || tray.width < 313 ? "Stick Australia" : "Stick it for me")
                            .font(.subheadline.bold())
                            .padding(.horizontal, 14).frame(minHeight: 44)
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
        .dynamicTypeSize(...DynamicTypeSize.accessibility1)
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
        let flying = phase == .lifting || phase == .peeling
        let landing = (placed && !flying) || phase == .landing
        let heldWidth = reduceMotion ? source.width : max(source.width, layout.width * 1.75)
        let width = landing ? layout.width : source.width + (heldWidth - source.width) * lift
        let curl: CGFloat = landing || reduceMotion ? 0 : 0.22 + 0.78 * sin(2.53 * lift)
        let direction = max(-1, min(1, (offset.width + offset.height) / source.height))
        let tilt = landing || reduceMotion ? 0 : -7 + 12 * Double(lift) + 4 * Double(direction)
        let center = CGPoint(x: source.midX + offset.width,
                             y: source.midY + offset.height - (reduceMotion ? 0 : 16 * lift))
        let peak = CGPoint(x: (source.midX + target.x) / 2,
                           y: (source.midY + target.y) / 2 - min(115, layout.page.height * 0.25))
        if reduceMotion && landing {
            Image("Vinyl-AU").resizable()
                .frame(width: layout.width, height: layout.width * 617 / 526)
                .position(target)
                .transition(.opacity)
                .accessibilityHidden(true)
        } else {
            VinylSticker(method: method, curl: curl, heading: -25 + direction * 5)
                .frame(width: width, height: width * 617 / 526)
                .shadow(color: Color(hex: 0x120F25).opacity(0.36), radius: 1.7 + 10 * lift,
                        x: 2 * lift, y: 1.4 + 12 * lift)
                .scaleEffect(x: phase == .landing ? 1.055 : 1, y: phase == .landing ? 0.97 : 1)
                .rotationEffect(.degrees(tilt))
                .allowsHitTesting(false)
                .accessibilityHidden(true)
                .position(landing ? target : (flying ? peak : center))
                .transition(.opacity)
        }
    }

    private func pullGesture(_ layout: PassportLayout) -> some Gesture {
        DragGesture(minimumDistance: 4, coordinateSpace: .named("passport"))
            .updating($touching) { _, down, _ in down = true }
            .onChanged { value in
                guard phase == .idle, !placed, open, scenePhase == .active else { return }
                drag = value
                let distance = hypot(value.location.x - layout.target.x, value.location.y - layout.target.y)
                feedback.pull(layout.progress(value.translation),
                              near: layout.canPlace(value) && distance < layout.width * 0.56)
            }
            .onEnded { value in
                guard drag != nil, phase == .idle else { return }
                if layout.canPlace(value) {
                    operation += 1
                    land(operation)
                } else { cancelPull() }
            }
    }

    private func turnCover() {
        guard phase == .idle && drag == nil else { return }
        operation += 1
        withAnimation(reduceMotion ? nil : .timingCurve(0.55, 0, 0.22, 1, duration: 0.82)) {
            open.toggle()
        }
    }

    private func place() {
        guard phase == .idle, !placed, drag == nil, open else { return }
        operation += 1
        let id = operation
        if reduceMotion {
            land(id)
            return
        }
        feedback.pull(0.4, near: false)
        withAnimation(.timingCurve(0.28, 0, 0.55, 1, duration: 0.22)) {
            phase = .lifting
        } completion: {
            guard operation == id, phase == .lifting else { return }
            land(id)
        }
    }

    private func land(_ id: Int) {
        guard !placed else { return }
        wave = reduceMotion ? 1 : 0
        withAnimation(.timingCurve(0.32, 0.12, 0.67, 1, duration: reduceMotion ? 0.12 : 0.18)) {
            phase = .landing
            drag = nil
        } completion: {
            guard operation == id, phase == .landing else { return }
            feedback.release(placed: true)
            withAnimation(reduceMotion ? nil : .easeOut(duration: 0.19)) {
                placed = true
                phase = .pressing
            } completion: {
                guard operation == id, phase == .pressing else { return }
                phase = .idle
            }
            if !reduceMotion { withAnimation(.easeOut(duration: 0.4)) { wave = 1 } }
        }
    }

    private func peelOff() {
        guard placed, phase == .idle else { return }
        operation += 1
        let id = operation
        if reduceMotion {
            withAnimation(.easeOut(duration: 0.12)) { placed = false }
            return
        }
        feedback.pull(0.4, near: false)
        withAnimation(.easeOut(duration: 0.18)) {
            phase = .peeling
        } completion: {
            guard operation == id, phase == .peeling else { return }
            feedback.release(placed: false)
            withAnimation(.easeInOut(duration: 0.23)) {
                placed = false
                phase = .returning
            } completion: {
                guard operation == id, phase == .returning else { return }
                phase = .idle
            }
        }
    }

    private func cancelPull() {
        feedback.release(placed: false)
        withAnimation(reduceMotion ? nil : .easeOut(duration: 0.24)) { drag = nil }
    }

    // A user-confirmed action persists through backgrounding. A live drag
    // cancels. Invalidate completions even if a second pull starts immediately.
    private func resetInteraction() {
        operation += 1
        feedback.release(placed: false)
        drag = nil
        if phase == .landing || phase == .lifting { placed = true }
        if phase == .peeling { placed = false }
        phase = .idle
        wave = 1
    }

    private func suspend() {
        resetInteraction()
        feedback.stop()
    }
}
