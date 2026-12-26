import SwiftUI

struct StickerView: View {
    let addPlace: () -> Void
    let replay: (Trip) -> Void
    @Environment(ArrivalDirector.self) private var director
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.colorSchemeContrast) private var contrast
    @Environment(\.dynamicTypeSize) private var textSize
    @Environment(\.scenePhase) private var scenePhase
    @ScaledMetric(relativeTo: .subheadline) private var paperHeight: CGFloat = 62
    @GestureState private var touching = false
    @State private var method: PeelMethod = .shader
    @State private var finish: VinylFinish = .collection
    @State private var feedback = PeelFeedback()
    @State private var drag: DragGesture.Value?
    @State private var phase: Phase = .idle
    @State private var open = false
    @State private var didPresent = false
    @State private var operation = 0
    @State private var haptics = true
    @State private var wave: CGFloat = 1
    @State private var pulseID: String?
    @State private var accepted: (code: String, personal: Bool)?
    @State private var share: PassportShare?
    @State private var renderFailed = false

    private enum Phase { case idle, lifting, landing, pressing, releasing, peeling, returning }
    private let history = SampleHistory.shared
    private let navy = Color(hex: 0x10264A)
    private let pink = Color(hex: 0xFF99CB)
    private var next: Trip? { history.pending.first }
    private var arriving: Bool { director.phase == .book }
    private var interactive: Bool { phase == .idle && !director.inTransit }

    var body: some View {
        VStack(spacing: 10) {
            controls
            GeometryReader { proxy in
                let layout = PassportLayout(size: proxy.size, paperHeight: paperHeight,
                                            count: history.trips.count, index: history.collected.count,
                                            code: next?.id ?? history.collected.last?.id ?? "AU")
                let frame = proxy.frame(in: .global)
                let trayFrame = layout.source.offsetBy(dx: frame.minX, dy: frame.minY)
                book(layout)
                    .frame(width: proxy.size.width, height: proxy.size.height, alignment: .topLeading)
                    .coordinateSpace(name: "passport")
                    .onAppear { if arriving { director.trayFrame = trayFrame } }
                    .onChange(of: trayFrame) { _, newFrame in
                        if arriving { director.trayFrame = newFrame }
                    }
                    .onChange(of: arriving) { _, started in
                        if started { director.trayFrame = trayFrame }
                    }
                    .onChange(of: proxy.size) { _, _ in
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
        .sheet(item: $share) { page in PassportSharePreview(page: page) }
        .alert("Couldn’t make a preview", isPresented: $renderFailed) {
            Button("OK", role: .cancel) {}
        } message: { Text("Your stickers are safe. Try opening the preview again.") }
        .task(id: arriving) { await presentBook() }
        .onDisappear { suspend() }
        .onChange(of: scenePhase) { _, state in
            if state == .active {
                if haptics && !reduceMotion { feedback.prepare() }
            } else { suspend() }
        }
        .onChange(of: history.isPersonal) { _, _ in
            share = nil
            resetInteraction()
        }
        .onChange(of: reduceMotion) { _, reduced in
            resetInteraction()
            if reduced { open = true; feedback.stop() }
            else if haptics { feedback.prepare() }
        }
        .onChange(of: director.inTransit) { _, moving in
            if arriving && !moving { open = true }
        }
        .onChange(of: haptics) { _, enabled in
            if enabled && !reduceMotion { feedback.prepare() } else { feedback.stop() }
        }
        .onChange(of: touching) { _, isTouching in
            if !isTouching && drag != nil { cancelPull() }
        }
        .onChange(of: phase) { _, current in
            if current == .releasing { returnToLiner() }
            if current == .pressing { settle() }
        }
    }

    private func presentBook() async {
        if haptics && !reduceMotion { feedback.prepare() }
        guard !didPresent || arriving else { return }
        didPresent = true
        #if targetEnvironment(simulator)
        if UserDefaults.standard.bool(forKey: "showCover") { return }
        #endif
        if reduceMotion || next == nil || (arriving && !director.inTransit) {
            open = true
        } else {
            open = false
            let id = operation
            try? await Task.sleep(for: .milliseconds(arriving ? 70 : 460))
            guard !Task.isCancelled, operation == id else { return }
            if !open { turnCover() }
        }
        #if targetEnvironment(simulator)
        let defaults = UserDefaults.standard
        if defaults.bool(forKey: "previewMotion") || (arriving && defaults.bool(forKey: "previewArrival")) {
            try? await Task.sleep(for: .milliseconds(2500))
            if !Task.isCancelled { place() }
        }
        #endif
    }

    private func book(_ layout: PassportLayout) -> some View {
        let progress = layout.progress(drag?.translation ?? .zero)
        let lift: CGFloat = phase == .lifting || phase == .peeling ? 1 : progress
        let ready = drag.map(layout.canPlace) ?? (phase == .lifting || phase == .landing)
        return ZStack(alignment: .topLeading) {
            PassportPage(layout: layout, collected: history.collected, waiting: next,
                         sample: !history.isPersonal, finish: finish,
                         lift: lift, ready: ready, wave: wave, pulseID: pulseID,
                         action: place, replay: replay)
                .allowsHitTesting(open && interactive && drag == nil)
                .accessibilityHidden(!open || !interactive)
            if open {
                tray(layout)
                if let next {
                    sticker(next, layout, lift: lift)
                        .id(next.id)
                        .opacity(director.inTransit ? 0 : 1)
                        .transition(.identity)
                    Color.clear
                        .frame(width: layout.source.width + 12, height: layout.source.height)
                        .contentShape(Rectangle())
                        .gesture(pullGesture(layout))
                        .onTapGesture { place() }
                        .position(layout.origin)
                        .allowsHitTesting(interactive)
                        .accessibilityHidden(true)
                }
            } else if !director.inTransit {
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
    }

    private var controls: some View {
        HStack(spacing: 8) {
            VStack(alignment: .leading, spacing: 0) {
                Text("Passport")
                    .font(.title.bold()).fontDesign(.rounded)
                    .lineLimit(1).minimumScaleFactor(0.65)
                if !history.isPersonal {
                    Text("Sample journal").font(.caption.weight(.medium))
                        .foregroundStyle(.white.opacity(0.82))
                }
            }
            Spacer(minLength: 0)
            Menu {
                Picker("Sticker finish", selection: $finish) {
                    ForEach(VinylFinish.allCases, id: \.self) { style in
                        Text(style.rawValue).tag(style)
                    }
                }
                .pickerStyle(.menu)
                Picker("Peel effect", selection: $method) {
                    ForEach(PeelMethod.allCases, id: \.self) { effect in
                        Text(effect.rawValue).tag(effect)
                    }
                }
                Toggle("Sticker haptics", isOn: $haptics)
                if let last = history.collected.last, open {
                    Button("Peel off \(last.country)", action: peelOff)
                }
            } label: {
                Image(systemName: "ellipsis").frame(width: 44, height: 44)
            }
            .glassEffect(.regular, in: Circle())
            .accessibilityLabel("Sticker options")
            if open && !history.collected.isEmpty {
                Button {
                    share = PassportShare(trips: history.collected, sample: !history.isPersonal, finish: finish)
                    renderFailed = share == nil
                } label: {
                    Image(systemName: "square.and.arrow.up").frame(width: 44, height: 44)
                }
                .glassEffect(.regular.interactive(), in: Circle())
                .accessibilityLabel("Preview page for sharing")
            }
            Button(action: turnCover) {
                Image(systemName: open ? "book.closed" : "book")
                    .frame(width: 44, height: 44)
            }
            .glassEffect(.regular.interactive(), in: Circle())
            .accessibilityLabel(open ? "Close passport" : "Open passport")
        }
        .buttonStyle(.plain)
        .dynamicTypeSize(...DynamicTypeSize.xLarge)
        .disabled(!interactive || drag != nil)
        .padding(.horizontal, 18)
    }

    private func tray(_ layout: PassportLayout) -> some View {
        let tray = layout.tray
        return HStack(spacing: 8) {
            if let next {
                releaseLiner(next, layout)
            } else if let last = history.collected.last {
                Image(systemName: "checkmark.circle.fill")
                    .font(.title2).foregroundStyle(Color(hex: 0x7BE6AD))
                Button { replay(last) } label: {
                    VStack(alignment: .leading, spacing: 1) {
                        Text(last.country)
                        if !textSize.isAccessibilitySize {
                            Text("Replay trip").font(.subheadline)
                                .foregroundStyle(.white.opacity(0.87))
                        }
                    }
                    .frame(minHeight: 44)
                }
                .accessibilityLabel("Replay \(last.country)")
                Spacer(minLength: 0)
                Button(action: peelOff) {
                    Text("Peel off").frame(minHeight: 44)
                }
                .accessibilityLabel("Peel \(last.country) off the page")
                .foregroundStyle(pink)
                .padding(.trailing, 8)
            } else {
                Button(action: addPlace) {
                    Label("Add a place", systemImage: "plus")
                        .frame(maxWidth: .infinity, minHeight: 44)
                        .contentShape(Rectangle())
                }
            }
        }
        .buttonStyle(.plain)
        .font(.headline).fontDesign(.rounded)
        .dynamicTypeSize(...DynamicTypeSize.accessibility1)
        .lineLimit(1).minimumScaleFactor(0.7)
        .foregroundStyle(next == nil ? .white : navy)
        .padding(.horizontal, 11)
        .frame(width: tray.width, height: tray.height)
        .background(next == nil ? Color.white.opacity(0.13) : Color(hex: 0xFAF6ED),
                    in: RoundedRectangle(cornerRadius: 20))
        .disabled(!interactive)
        .position(x: tray.midX, y: tray.midY)
    }

    @ViewBuilder
    private func releaseLiner(_ trip: Trip, _ layout: PassportLayout) -> some View {
        let compact = textSize.isAccessibilitySize || layout.tray.width < 315
        Image(trip.artwork).renderingMode(.template).resizable()
            .foregroundStyle(Color(hex: 0xE6DFD4))
            .frame(width: layout.source.width, height: layout.source.height)
            .rotationEffect(.degrees(reduceMotion ? 0 : -7))
            .background { BackingPrint().opacity(0.3).frame(height: layout.tray.height).clipped() }
            .accessibilityHidden(true)
        VStack(alignment: .leading, spacing: 2) {
            if let drag {
                Text(layout.canPlace(drag) ? "Let go to stick it in" : "Pull onto the page")
                if !textSize.isAccessibilitySize { hint("Or return it here") }
            } else {
                Text(trip.country)
                if !textSize.isAccessibilitySize {
                    hint(history.pending.count > 1 ? "\(history.pending.count) waiting" : "Peel to place")
                }
            }
        }
        Spacer(minLength: 0)
        if drag == nil {
            Button(action: place) {
                Text(compact ? "Stick it" : "Stick it for me")
                    .font(.subheadline.bold())
                    .padding(.horizontal, compact ? 10 : 14).frame(minHeight: 44)
                    .foregroundStyle(.white)
                    .background(navy, in: Capsule())
            }
            .accessibilityLabel("Stick \(trip.country) in my passport")
            .accessibilityValue("\(history.pending.count) waiting")
        }
    }

    private func hint(_ text: String) -> some View {
        Text(text).font(.subheadline)
            .foregroundStyle(contrast == .increased ? navy : Color(hex: 0x596075))
    }

    @ViewBuilder
    private func sticker(_ trip: Trip, _ layout: PassportLayout, lift: CGFloat) -> some View {
        let offset = drag?.translation ?? .zero
        let source = layout.source
        let target = layout.target
        let flying = phase == .lifting || phase == .peeling
        let onPage = phase == .landing || phase == .releasing
        let heldWidth = reduceMotion ? source.width : max(source.width, min(layout.width * 1.75, 198))
        let width = onPage ? layout.width : source.width + (heldWidth - source.width) * lift
        let curl: CGFloat = onPage || reduceMotion ? 0 : 0.22 + 0.78 * sin(2.53 * lift)
        let direction = max(-1, min(1, (offset.width + offset.height) / source.height))
        let tilt = onPage || reduceMotion ? 0 : -7 + 12 * Double(lift) + 4 * Double(direction)
        let center = CGPoint(x: source.midX + offset.width,
                             y: source.midY + offset.height - (reduceMotion ? 0 : 16 * lift))
        let peak = CGPoint(x: (source.midX + target.x) / 2,
                           y: (source.midY + target.y) / 2 - min(115, layout.page.height * 0.25))
        let style = finish.resolved(for: trip.id)
        let light: CGFloat = onPage || reduceMotion ? 0.34 : 0.34 + lift * 0.26 + direction * 0.24
        if reduceMotion && onPage {
            VinylPrint(artwork: trip.artwork, finish: style)
                .frame(width: layout.width, height: layout.width * layout.cut.aspect)
                .position(target)
                .transition(.opacity)
                .accessibilityHidden(true)
        } else {
            VinylSticker(method: method, artwork: trip.artwork, cut: layout.cut, finish: style,
                         light: light, curl: curl, heading: 0.5 - direction * 0.5)
                .frame(width: width, height: width * layout.cut.aspect)
                .shadow(color: Color(hex: 0x120F25).opacity(0.36), radius: 1.7 + 10 * lift,
                        x: 2 * lift, y: 1.4 + 12 * lift)
                .scaleEffect(x: phase == .landing ? 1.055 : 1, y: phase == .landing ? 0.97 : 1)
                .rotationEffect(.degrees(tilt))
                .allowsHitTesting(false)
                .accessibilityHidden(true)
                .position(onPage ? target : (flying ? peak : center))
                .transition(.opacity)
        }
    }

    private func pullGesture(_ layout: PassportLayout) -> some Gesture {
        DragGesture(minimumDistance: 4, coordinateSpace: .named("passport"))
            .updating($touching) { _, down, _ in down = true }
            .onChanged { value in
                guard interactive, next != nil, open, scenePhase == .active else { return }
                drag = value
                guard !reduceMotion && haptics else { return }
                let distance = hypot(value.location.x - layout.target.x, value.location.y - layout.target.y)
                feedback.pull(layout.progress(value.translation),
                              near: layout.canPlace(value) && distance < layout.width * 0.56)
            }
            .onEnded { value in
                guard drag != nil, interactive, let trip = next else { return }
                if layout.canPlace(value) {
                    operation += 1
                    accepted = (trip.id, history.isPersonal)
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
        guard interactive, let trip = next, drag == nil, open else { return }
        operation += 1
        let id = operation
        accepted = (trip.id, history.isPersonal)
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
        pulseID = accepted?.code
        wave = reduceMotion ? 1 : 0
        withAnimation(.timingCurve(0.32, 0.12, 0.67, 1, duration: reduceMotion ? 0.12 : 0.18)) {
            phase = .landing
            drag = nil
        } completion: {
            guard operation == id, phase == .landing else { return }
            withAnimation(.easeOut(duration: reduceMotion ? 0.12 : 0.22)) {
                let saved = commitPlacement()
                phase = saved ? .pressing : .idle
                feedback.release(placed: saved && haptics && !reduceMotion)
            }
        }
    }

    // Lock the command to a specific sticker and book. A second queued
    // country must never inherit the completion of an earlier release.
    private func commitPlacement() -> Bool {
        defer { accepted = nil }
        guard let accepted, accepted.personal == history.isPersonal,
              let trip = next, trip.id == accepted.code else { return false }
        history.setPlaced(true, for: trip)
        guard history.collected.last?.id == trip.id else { return false }
        if arriving { director.cancel() }
        return true
    }

    private func settle() {
        let id = operation
        withAnimation(reduceMotion ? nil : .easeOut(duration: 0.4)) {
            wave = 1
        } completion: {
            if operation == id && phase == .pressing { phase = .idle }
        }
    }

    private func peelOff() {
        guard interactive, let trip = history.collected.last else { return }
        operation += 1
        history.setPlaced(false, for: trip)
        guard next?.id == trip.id else { return }
        if !reduceMotion { phase = .releasing }
    }

    private func returnToLiner() {
        let id = operation
        feedback.pull(0.4, near: false)
        withAnimation(.easeOut(duration: 0.18)) {
            phase = .peeling
        } completion: {
            guard operation == id, phase == .peeling else { return }
            feedback.release(placed: false)
            withAnimation(.easeInOut(duration: 0.23)) {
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

    private func resetInteraction() {
        operation += 1
        feedback.release(placed: false)
        drag = nil
        if accepted != nil { _ = commitPlacement() }
        phase = .idle
        wave = 1
        pulseID = nil
    }

    private func suspend() {
        resetInteraction()
        feedback.stop()
    }
}
