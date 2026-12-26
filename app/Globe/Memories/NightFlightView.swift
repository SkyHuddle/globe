import SwiftUI
import Accessibility

struct NightFlightView: View {
    @Environment(\.dismiss) private var dismiss
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.accessibilityVoiceOverEnabled) private var voiceOver
    @Environment(\.dynamicTypeSize) private var type
    @Environment(\.colorSchemeContrast) private var contrast
    @Environment(\.scenePhase) private var scenePhase
    @ScaledMetric(relativeTo: .largeTitle) private var titleSize = 44
    @State private var current: Trip
    @State private var flight: Flight?
    @State private var settled = false
    @State private var arrivals = 0
    @GestureState(resetTransaction: Transaction(animation: .easeOut(duration: 0.18)))
    private var drag: CGFloat = 0

    private enum Page { case memory, timeline, recap }
    @State private var page: Page
    private let personal: Bool
    private let itinerary: [Trip]
    private let chapters: [MemoryYear]
    private let origin: City

    init(trip: Trip, showTimeline: Bool = false) {
        let personal = SampleHistory.shared.isPersonal
        self.personal = personal
        let visits = Trip.visits
        let sequence = visits.reversed().map { !personal && $0.id == trip.id ? trip : $0 }
        itinerary = sequence
        origin = visits.last?.city ?? trip.city
        chapters = Set(sequence.map(\.year)).sorted().map {
            MemoryYear(year: $0, itinerary: sequence, personal: personal)
        }
        let focused = sequence.first { $0.visitID == trip.visitID } ?? sequence.last ?? trip
        _current = State(initialValue: focused)
        var firstPage: Page = showTimeline ? .timeline : .memory
        #if targetEnvironment(simulator)
        if UserDefaults.standard.bool(forKey: "previewTimeline") { firstPage = .timeline }
        if UserDefaults.standard.bool(forKey: "previewRecap") { firstPage = .recap }
        #endif
        _page = State(initialValue: firstPage)
    }

    private var years: [Int] { chapters.map(\.year) }
    private var chapter: MemoryYear? { chapters.first { $0.year == current.year } }
    private var memories: [Trip] { chapter?.visits ?? [] }
    private var playing: Bool { flight?.playsYear == true }
    private var isFirstStop: Bool { current.city == origin }
    private var caption: String {
        isFirstStop ? (personal ? "First visit" : "First sample stop") : "Illustrated route from \(origin.name)"
    }
    private var pale: Color { contrast == .increased ? .white : Color(hex: 0xC2D6F4) }

    var body: some View {
        VStack(spacing: 0) {
            navigation
            if itinerary.isEmpty {
                ContentUnavailableView("No memories yet", systemImage: "calendar",
                                       description: Text("Add a dated city to see it here."))
            } else {
                switch page {
                case .memory: memory
                case .timeline:
                    MemoryTimeline(years: chapters, open: { select($0) }, play: playYear, recap: recap)
                case .recap:
                    if let chapter {
                        YearRecap(year: chapter, personal: personal, play: { playYear(chapter) },
                                  open: { select($0) })
                    }
                }
            }
        }
        .padding(.vertical, 8)
        .background {
            Color(hex: 0x060E24).ignoresSafeArea()
            if page == .timeline {
                LinearGradient(colors: [Color(hex: 0x10294D), .clear],
                               startPoint: .top, endPoint: .center).ignoresSafeArea()
            }
        }
        .foregroundStyle(.white)
        .onAppear { if page == .memory && !itinerary.isEmpty { select(current) } }
        #if targetEnvironment(simulator)
        // Also capture a warm replay. On a hosted Mac, initial shader
        // compilation can consume most of the first flight.
        .task {
            guard UserDefaults.standard.bool(forKey: "previewMotion") else { return }
            try? await Task.sleep(for: .seconds(4))
            if !Task.isCancelled, page == .memory { select(current) }
        }
        #endif
        .onChange(of: scenePhase) { _, phase in
            if phase != .active { flight = nil }
        }
        .onChange(of: reduceMotion) { _, reduced in
            if reduced { flight = nil }
        }
        .onDisappear { flight = nil }
        .task(id: flight) { [flight] in
            if let flight { await play(flight) }
        }
        .sensoryFeedback(.impact(weight: .light), trigger: arrivals)
        .sensoryFeedback(.selection, trigger: current.visitID) { _, _ in !playing && !reduceMotion }
        .accessibilityAction(.escape) { dismiss() }
    }

    private var memory: some View {
        GeometryReader { geometry in
            let size = geometry.size
            if type.isAccessibilitySize || size.width < 340 || min(size.width, size.height) < 310
                || (size.height < 520 && size.width < size.height)
                || (type >= .xxLarge && size.height < 650) {
                ScrollView {
                    VStack(spacing: 12) {
                        heading(compact: false)
                        route.frame(height: max(260, min(400, size.height * 0.48)))
                        controls
                    }
                    .padding(.bottom, 16)
                }
            } else if size.width > size.height {
                HStack(spacing: 0) {
                    ScrollView {
                        VStack(spacing: 12) {
                            heading(compact: true)
                            controls
                        }
                        .frame(minHeight: size.height)
                    }
                    .scrollBounceBehavior(.basedOnSize)
                    .frame(width: size.width * 0.49)
                    route
                }
            } else {
                VStack(spacing: 0) {
                    heading(compact: size.height < 630)
                        .zIndex(1)
                    route
                    controls
                }
            }
        }
    }

    private var photosAvailable: Bool {
        #if targetEnvironment(simulator)
        let flags = UserDefaults.standard
        if flags.bool(forKey: "previewArrival") || flags.bool(forKey: "previewPersonal") { return false }
        #endif
        return personal
    }

    private var navigation: some View {
        HStack(spacing: 10) {
            if page != .timeline && !itinerary.isEmpty {
                Button {
                    flight = nil
                    page = .timeline
                } label: {
                    Label("Timeline", systemImage: "list.bullet")
                        .font(.subheadline.bold()).frame(minHeight: 44)
                }
            }
            if !personal {
                Text("SAMPLE").font(.caption2.bold()).tracking(1)
                    .foregroundStyle(pale)
            }
            Spacer(minLength: 0)
            if page == .memory && photosAvailable && !itinerary.isEmpty {
                VisitPhotoButton(visit: current) { flight = nil }
                    .id(current.visitID)
            }
            Button {
                flight = nil
                dismiss()
            } label: {
                Image(systemName: "xmark").font(.body.bold())
                    .frame(minWidth: 44, minHeight: 44)
                    .glassEffect(.regular.interactive(), in: Circle())
            }
            .accessibilityLabel("Close trip memories")
        }
        .buttonStyle(.plain)
        .padding(.horizontal, 20)
    }

    private func playYear(_ year: MemoryYear) {
        guard let first = year.visits.first else { return }
        select(first, playsYear: true)
    }

    private func recap(_ year: MemoryYear) {
        guard let last = year.visits.last else { return }
        flight = nil
        withAnimation(reduceMotion ? nil : .easeInOut(duration: 0.32)) {
            current = last
            page = .recap
        }
    }

    private func select(_ visit: Trip, playsYear: Bool = false) {
        withAnimation(reduceMotion ? nil : .easeOut(duration: 0.2)) {
            current = visit
            page = .memory
        }
        if playsYear && voiceOver {
            AccessibilityNotification.Announcement("\(visit.city.name), \(visit.country), \(visit.stampLabel)").post()
        }
        settled = false
        flight = Flight(from: origin, to: visit.city, playsYear: playsYear)
    }

    private func play(_ ticket: Flight) async {
        let clock = ContinuousClock()
        do {
            if !reduceMotion {
                try await clock.sleep(until: ticket.start.advanced(by: .seconds(ticket.touchdown)))
                guard flight == ticket, !Task.isCancelled else { return }
                arrivals += 1
                try await clock.sleep(until: ticket.start.advanced(by: .seconds(ticket.touchdown + 0.54)))
            }
            guard flight == ticket, !Task.isCancelled else { return }
            settled = true
            if ticket.playsYear {
                let dwell = voiceOver ? 7.0 : max(3.4, ticket.touchdown + 1.4)
                try await clock.sleep(until: ticket.start.advanced(by: .seconds(dwell)))
                guard flight == ticket, !Task.isCancelled else { return }
                if let index = memories.firstIndex(where: { $0.visitID == current.visitID }), index + 1 < memories.count {
                    select(memories[index + 1], playsYear: true)
                    return
                }
                if let chapter { recap(chapter) }
            }
            flight = nil
        } catch { /* A new selection, Stop or dismissal cancelled the old clock. */ }
    }

    private func step(_ increment: Int) {
        guard itinerary.count > 1, let index = itinerary.firstIndex(where: { $0.visitID == current.visitID }) else { return }
        select(itinerary[(index + increment + itinerary.count) % itinerary.count])
    }

    private func heading(compact: Bool) -> some View {
        VStack(alignment: .leading, spacing: 0) {
            if playing, let chapter, let index = memories.firstIndex(where: { $0.visitID == current.visitID }) {
                HStack {
                    Text("\(index + 1) of \(memories.count)")
                        .font(.caption.bold().monospacedDigit())
                        .accessibilityLabel("Memory \(index + 1) of \(memories.count)")
                    ProgressView(value: Double(index + 1), total: Double(memories.count))
                        .tint(Color(hex: 0xC3ECFF)).accessibilityHidden(true)
                    Button("Skip to recap") { recap(chapter) }
                        .font(.subheadline.bold())
                        .frame(minHeight: 44)
                }
            }
            HStack(spacing: 10) {
                VStack(alignment: .leading, spacing: 5) {
                    Text(current.city.name)
                        .font(.system(size: compact ? min(titleSize, 32) : titleSize, weight: .bold))
                        .tracking(-1.2)
                        .lineLimit(type.isAccessibilitySize ? nil : 2)
                        .minimumScaleFactor(0.64)
                    Text("\(current.country)  ·  \(current.stampLabel)")
                        .font(.subheadline.weight(.medium))
                        .foregroundStyle(pale)
                        .fixedSize(horizontal: false, vertical: true)
                }
                .accessibilityElement(children: .combine)
                .accessibilityAddTraits(.isHeader)
                Spacer(minLength: 0)
                if !type.isAccessibilitySize {
                    Image(current.artwork)
                        .resizable().scaledToFit()
                        .frame(width: compact ? 58 : 86, height: compact ? 58 : 86)
                        .rotationEffect(.degrees(7))
                        .shadow(color: .black.opacity(0.4), radius: 8, y: 5)
                        .accessibilityHidden(true)
                }
            }
            .id(current.visitID)
            .transition(.opacity)
        }
        .padding(.horizontal, 22)
    }

    @ViewBuilder private var route: some View {
        if itinerary.count > 1 {
            routeDrawing.accessibilityAdjustableAction { direction in
                step(direction == .increment ? 1 : -1)
            }
        } else {
            routeDrawing
        }
    }

    private var routeDrawing: some View {
        MemoryMap(origin: origin, destination: current.city,
                  flight: reduceMotion || settled ? nil : flight)
            .id(current.visitID)
            .transition(.opacity)
            .offset(x: reduceMotion ? 0 : drag)
            .contentShape(Rectangle())
            .simultaneousGesture(
                DragGesture(minimumDistance: 16)
                    .updating($drag) { value, offset, _ in
                        let delta = value.translation
                        if itinerary.count > 1 && abs(delta.width) > abs(delta.height) * 1.3 {
                            offset = min(28, max(-28, delta.width * 0.27))
                        }
                    }
                    .onEnded { value in
                        let delta = value.translation
                        guard abs(delta.width) > abs(delta.height) * 1.3,
                              abs(delta.width) > 48 || abs(value.predictedEndTranslation.width) > 100
                        else { return }
                        step(delta.width < 0 ? 1 : -1)
                    }
            )
            .accessibilityElement(children: .ignore)
            .accessibilityLabel(caption)
            .accessibilityValue("\(current.city.name), \(current.stampLabel)")
    }

    private var controls: some View {
        VStack(spacing: 12) {
            HStack(spacing: 8) {
                Text(caption)
                    .font(.footnote.weight(.medium))
                    .foregroundStyle(pale)
                    .fixedSize(horizontal: false, vertical: true)
                    .accessibilityHidden(true)
                Spacer(minLength: 0)
                if !reduceMotion && itinerary.count > 1 && !playing {
                    Button { select(current) } label: {
                        Label("Replay", systemImage: "arrow.counterclockwise")
                            .font(.subheadline.bold())
                            .fixedSize(horizontal: false, vertical: true)
                            .frame(minWidth: 44, minHeight: 44)
                    }
                    .accessibilityLabel("Replay \(current.city.name)")
                }
            }
            if (type.isAccessibilitySize && years.count > 1) || years.count > 4 {
                Picker("Year", selection: Binding(
                    get: { current.year },
                    set: { chooseYear($0) }
                )) {
                    ForEach(years, id: \.self) { year in Text(String(year)).tag(year) }
                }
                .pickerStyle(.menu).frame(minHeight: 44)
            } else if years.count > 1 {
                yearStrip
            }
            HStack(spacing: 12) {
                if itinerary.count > 1 { stepButton(previous: true) }
                Button {
                    if playing { flight = nil }
                    else if let chapter { playYear(chapter) }
                } label: {
                    Label(playing ? "Stop" : "Play \(String(current.year))",
                          systemImage: playing ? "stop.fill" : "play.fill")
                        .font(.headline)
                        .minimumScaleFactor(0.8)
                        .padding(.vertical, 8)
                        .frame(maxWidth: .infinity, minHeight: 52)
                        .foregroundStyle(Color(hex: 0x081730))
                        .background(Color(hex: 0xBCEAFF), in: Capsule())
                }
                .accessibilityLabel(playing ? "Stop year playback" : "Play memories from \(String(current.year))")
                if itinerary.count > 1 { stepButton(previous: false) }
            }
        }
        .buttonStyle(.plain)
        .padding(.horizontal, 20)
    }

    private func chooseYear(_ year: Int) {
        if let visit = itinerary.first(where: { $0.year == year }) { select(visit) }
    }

    private var yearStrip: some View {
        HStack(spacing: 0) {
            ForEach(years, id: \.self) { year in
                let selected = current.year == year
                Button { chooseYear(year) } label: {
                    Text(String(year))
                        .font(.headline.monospacedDigit())
                        .lineLimit(1).minimumScaleFactor(0.7)
                        .foregroundStyle(selected ? Color(hex: 0x081730) : pale)
                        .frame(maxWidth: .infinity, minHeight: 44)
                        .background(.white.opacity(selected ? 1 : 0), in: Capsule())
                        .contentShape(Rectangle())
                }
                .accessibilityAddTraits(selected ? .isSelected : [])
            }
        }
        .padding(4)
        .glassEffect(.regular, in: Capsule())
    }

    private func stepButton(previous: Bool) -> some View {
        Button { step(previous ? -1 : 1) } label: {
            Image(systemName: previous ? "chevron.left" : "chevron.right")
                .font(.headline)
                .frame(minWidth: 52, minHeight: 52)
                .glassEffect(.regular.interactive(), in: Circle())
        }
        .accessibilityLabel(previous ? "Previous memory" : "Next memory")
    }
}
