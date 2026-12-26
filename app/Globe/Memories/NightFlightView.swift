import SwiftUI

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

    private let itinerary: [Trip]
    private let origin: City

    init(trip: Trip) {
        _current = State(initialValue: trip)
        // Samples are newest first. Keep a focused city (including a new
        // sample addition) when returning to this visit during year playback.
        let samples = Trip.samples
        origin = samples.last?.city ?? trip.city
        itinerary = samples.reversed().map { $0.id == trip.id ? trip : $0 }
    }

    private var years: [Int] { Set(itinerary.map(\.year)).sorted() }
    private var memories: [Trip] { itinerary.filter { $0.year == current.year } }
    private var playing: Bool { flight?.playsYear == true }
    private var isFirstStop: Bool { current.city == origin }
    private var pale: Color { contrast == .increased ? .white : Color(hex: 0xC2D6F4) }

    var body: some View {
        GeometryReader { geometry in
            let size = geometry.size
            if type.isAccessibilitySize || size.width < 340 || min(size.width, size.height) < 310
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
        .padding(.vertical, 8)
        .background(Color(hex: 0x060E24).ignoresSafeArea())
        .foregroundStyle(.white)
        .onAppear { select(current) }
        #if targetEnvironment(simulator)
        // Also capture a warm replay. On a hosted Mac, initial shader
        // compilation can consume most of the first flight.
        .task {
            guard UserDefaults.standard.bool(forKey: "previewMotion") else { return }
            try? await Task.sleep(for: .seconds(4))
            if !Task.isCancelled { select(current) }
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
        .sensoryFeedback(.selection, trigger: current.id) { _, _ in !playing }
        .accessibilityAction(.escape) { dismiss() }
    }

    private func select(_ visit: Trip, playsYear: Bool = false) {
        withAnimation(reduceMotion ? nil : .easeOut(duration: 0.2)) {
            current = visit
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
                if let index = memories.firstIndex(where: { $0.id == current.id }), index + 1 < memories.count {
                    select(memories[index + 1], playsYear: true)
                    return
                }
            }
            flight = nil
        } catch { /* A new selection, Stop or dismissal cancelled the old clock. */ }
    }

    private func step(_ increment: Int) {
        guard let index = itinerary.firstIndex(where: { $0.id == current.id }) else { return }
        select(itinerary[(index + increment + itinerary.count) % itinerary.count])
    }

    private func heading(compact: Bool) -> some View {
        VStack(alignment: .leading, spacing: 0) {
            HStack {
                Text("TRIP MEMORY")
                    .font(.caption.bold()).tracking(2)
                    .foregroundStyle(contrast == .increased ? .white : Color(hex: 0xA5DCFF))
                if !type.isAccessibilitySize, memories.count > 1,
                   let index = memories.firstIndex(where: { $0.id == current.id }) {
                    Text("\(index + 1) of \(memories.count)")
                        .font(.caption.monospacedDigit())
                        .foregroundStyle(pale)
                        .accessibilityLabel("Memory \(index + 1) of \(memories.count) this year")
                }
                Spacer()
                Button { dismiss() } label: {
                    Image(systemName: "xmark")
                        .font(.body.bold())
                        .frame(minWidth: 44, minHeight: 44)
                        .glassEffect(.regular.interactive(), in: Circle())
                }
                .buttonStyle(.plain)
                .accessibilityLabel("Close trip memories")
            }
            HStack(spacing: 10) {
                VStack(alignment: .leading, spacing: 5) {
                    Text(current.city.name)
                        .font(.system(size: compact ? min(titleSize, 32) : titleSize, weight: .bold))
                        .tracking(-1.2)
                        .lineLimit(type.isAccessibilitySize ? nil : 2)
                        .minimumScaleFactor(0.64)
                    Text("\(current.country)  ·  \(current.dateLabel)")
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
            .id(current.id)
            .transition(.opacity)
        }
        .padding(.horizontal, 22)
    }

    private var route: some View {
        MemoryMap(origin: origin, destination: current.city,
                  flight: reduceMotion || settled ? nil : flight)
            .id(current.id)
            .transition(.opacity)
            .offset(x: reduceMotion ? 0 : drag)
            .contentShape(Rectangle())
            .simultaneousGesture(
                DragGesture(minimumDistance: 16)
                    .updating($drag) { value, offset, _ in
                        let delta = value.translation
                        if abs(delta.width) > abs(delta.height) * 1.3 {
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
            .accessibilityLabel(isFirstStop ? "First sample stop" : "Illustrated route from \(origin.name)")
            .accessibilityValue("\(current.city.name), \(current.dateLabel)")
            .accessibilityAdjustableAction { direction in
                step(direction == .increment ? 1 : -1)
            }
    }

    private var controls: some View {
        VStack(spacing: 12) {
            HStack(spacing: 8) {
                Text(isFirstStop ? "First sample stop" : "Illustrated route from \(origin.name)")
                    .font(.footnote.weight(.medium))
                    .foregroundStyle(pale)
                    .fixedSize(horizontal: false, vertical: true)
                    .accessibilityHidden(true)
                Spacer(minLength: 0)
                if !reduceMotion {
                    Button { select(current) } label: {
                        Label("Replay", systemImage: "arrow.counterclockwise")
                            .font(.subheadline.bold())
                            .fixedSize(horizontal: false, vertical: true)
                            .frame(minWidth: 44, minHeight: 44)
                    }
                    .accessibilityLabel("Replay \(current.city.name)")
                }
            }
            if type.isAccessibilitySize {
                Picker("Year", selection: Binding(
                    get: { current.year },
                    set: { chooseYear($0) }
                )) {
                    ForEach(years, id: \.self) { year in Text(String(year)).tag(year) }
                }
                .pickerStyle(.menu).frame(minHeight: 44)
            } else {
                yearStrip
            }
            HStack(spacing: 12) {
                stepButton(previous: true)
                Button {
                    if playing { flight = nil }
                    else if let first = memories.first { select(first, playsYear: true) }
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
                stepButton(previous: false)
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
