import SwiftUI

@main
struct GlobeProofApp: App {
    var body: some Scene {
        WindowGroup {
            PrototypeTabs()
                .preferredColorScheme(.dark)
        }
    }
}

extension Color {
    nonisolated init(hex: UInt32) {
        self.init(.sRGB, red: Double(hex >> 16 & 255) / 255,
                  green: Double(hex >> 8 & 255) / 255, blue: Double(hex & 255) / 255)
    }
}

private enum Page: String, CaseIterable {
    case map, places, passport

    var icon: String {
        switch self {
        case .map: "globe.americas"
        case .places: "mappin.and.ellipse"
        case .passport: "book.closed"
        }
    }
}

private struct PrototypeTabs: View {
    @State private var page = Page(rawValue: UserDefaults.standard.string(forKey: "startTab") ?? "") ?? .map
    @State private var site: Trip?
    @State private var memory: Trip?
    @State private var showTimeline = false
    @State private var adding = false
    @State private var director = ArrivalDirector()
    @State private var history = SampleHistory.shared
    @State private var saved: Trip?
    @State private var firstCountry = false
    @Namespace private var transitions
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.scenePhase) private var scenePhase

    var body: some View {
        VStack(spacing: 8) {
            destinations
                .id(history.isPersonal)
                .overlay {
                    if director.inTransit, let trip = director.destination {
                        ArrivalTransfer(director: director, trip: trip)
                    }
                }
            TravelBar(page: Binding(get: { page }, set: { selected in
                site = nil
                if selected == .passport { openPassport() }
                else {
                    director.cancel()
                    page = selected
                }
            }), placed: history.pending.isEmpty, transitions: transitions, add: add)
                .fixedSize(horizontal: false, vertical: true)
        }
        .background(Color(hex: page == .passport ? 0x0B1732 : 0x070E1E).ignoresSafeArea())
        .environment(director)
        .tint(.white)
        .sheet(isPresented: $adding, onDismiss: focusSaved) {
            let form = AddPlace(save: save)
            if reduceMotion {
                form
            } else {
                form.navigationTransition(.zoom(sourceID: "add", in: transitions))
            }
        }
        .fullScreenCover(item: $memory) { trip in
            NightFlightView(trip: trip, showTimeline: showTimeline)
        }
        .alert("Journal", isPresented: Binding(
            get: { !adding && history.problem != nil }, set: { if !$0 { history.problem = nil } }
        )) { Button("OK") { history.problem = nil } }
        message: { Text(history.problem ?? "") }
        .onChange(of: director.phase) { _, phase in
            if phase == .ink {
                director.choreograph(reduced: reduceMotion) { page = .passport }
            }
        }
        .onChange(of: history.isPersonal) { _, _ in
            director.cancel()
            site = nil
            page = .map
        }
        .onChange(of: scenePhase) { _, phase in
            if phase == .background { site = nil; director.cancel() }
        }
        .onChange(of: reduceMotion) { _, _ in director.cancel() }
        .task {
            #if targetEnvironment(simulator)
            let flags = UserDefaults.standard
            if flags.bool(forKey: "showNightFlight") {
                if let trip = Trip.samples.first(where: { $0.id == "PT" }) { play(trip) }
            }
            if flags.bool(forKey: "previewPersonal") { adding = true }
            if flags.bool(forKey: "previewArrival") {
                try? await Task.sleep(for: .seconds(4))
                guard !Task.isCancelled, let japan = Trip.catalog.first(where: { $0.id == "JP" }) else { return }
                save(japan, Date())
                focusSaved()
            }
            #endif
        }
    }

    private var destinations: some View {
        TabView(selection: $page) {
            Tab("Map", systemImage: Page.map.icon, value: .map) {
                GlobeView(site: $site, placed: history.pending.isEmpty,
                          openPassport: openPassport, openMemories: play, addPlace: add,
                          obscured: adding || memory != nil)
                    .id(history.removed)
                    .toolbar(.hidden, for: .tabBar)
            }
            Tab("Places", systemImage: Page.places.icon, value: .places) {
                TripList(show: show, replay: play, addPlace: add, timeline: {
                    guard let visit = Trip.visits.first else { return }
                    director.cancel()
                    showTimeline = true
                    memory = visit
                })
                .toolbar(.hidden, for: .tabBar)
            }
            Tab("Passport", systemImage: Page.passport.icon, value: .passport) {
                StickerView(addPlace: add, replay: play)
                    .toolbar(.hidden, for: .tabBar)
            }
        }
    }

    private func play(_ trip: Trip) {
        director.cancel()
        showTimeline = false
        memory = trip
    }

    private func openPassport() {
        site = nil
        if director.destination != nil && !history.pending.isEmpty { director.skipToBook() }
        else { director.cancel() }
        page = .passport
    }

    private func add() {
        site = nil
        director.cancel()
        adding = true
    }

    @discardableResult private func save(_ trip: Trip, _ date: Date) -> Bool {
        firstCountry = !history.trips.contains { $0.id == trip.id }
        if history.isPersonal {
            if history.record(trip, date: date) {
                saved = history.visits.first { $0.visitID == trip.visitID }
            }
        } else {
            history.append(trip)
            saved = trip
        }
        guard let saved else { return false }
        if firstCountry { director.start(saved) }
        adding = false
        return true
    }

    private func focusSaved() {
        guard let saved else { return }
        site = saved
        page = .map
        self.saved = nil
    }

    private func show(_ trip: Trip) {
        director.cancel()
        site = trip
        page = .map
    }
}

struct TravelPress: ButtonStyle {
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .opacity(configuration.isPressed ? 0.79 : 1)
            .scaleEffect(configuration.isPressed && !reduceMotion ? 0.966 : 1)
            .animation(reduceMotion ? nil : .spring(duration: 0.23, bounce: 0.12),
                       value: configuration.isPressed)
    }
}

private struct TravelBar: View {
    @Binding var page: Page
    let placed: Bool
    let transitions: Namespace.ID
    let add: () -> Void

    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.verticalSizeClass) private var vertical
    @Environment(\.accessibilityReduceTransparency) private var solid
    @Namespace private var capsule
    private var compact: Bool { vertical == .compact }

    var body: some View {
        HStack(spacing: 14) {
            HStack(spacing: 0) {
                ForEach(Page.allCases, id: \.self) { item in
                    Button { page = item } label: {
                        VStack(spacing: 4) {
                            Image(systemName: item.icon)
                                .symbolVariant(item == page ? .fill : .none)
                                .font(.title3.weight(.medium))
                                .contentTransition(reduceMotion ? .identity : .symbolEffect(.replace))
                                .frame(height: 23)
                                .overlay(alignment: .topTrailing) {
                                    if !placed && item == .passport {
                                        Circle().fill(Color(hex: 0xFF86C0))
                                            .frame(width: 9, height: 9)
                                            .offset(x: 8, y: -2)
                                            .transition(reduceMotion ? .opacity : .scale.combined(with: .opacity))
                                    }
                                }
                            if !compact {
                                Text(item.rawValue.capitalized)
                                    .font(.caption.weight(.semibold))
                                    .lineLimit(1).minimumScaleFactor(0.65)
                            }
                        }
                        .frame(maxWidth: .infinity)
                        .frame(minHeight: compact ? 44 : 56)
                        .contentShape(Capsule())
                        .background {
                            if item == page {
                                Capsule().fill(.white.opacity(0.14))
                                    .matchedGeometryEffect(id: "page", in: capsule)
                            }
                        }
                    }
                    .foregroundStyle(.white.opacity(item == page ? 1 : 0.8))
                    .accessibilityLabel(item.rawValue.capitalized)
                    .accessibilityValue(item == .passport && !placed ? "Sticker waiting" : "")
                    .accessibilityAddTraits(item == page ? .isSelected : [])
                }
            }
            .padding(5)
            .background(solid ? Color(hex: 0x172740) : .clear, in: Capsule())
            .glassEffect(.regular.tint(Color(hex: 0x172740).opacity(0.68)), in: Capsule())
            .animation(reduceMotion ? nil : .snappy(duration: 0.22), value: placed)
            .animation(reduceMotion ? nil : .spring(duration: 0.34, bounce: 0.17), value: page)
            Button(action: add) {
                Image(systemName: "plus")
                    .font(.title2.weight(.semibold))
                    .foregroundStyle(Color(hex: 0x10264A))
                    .frame(width: compact ? 48 : 64, height: compact ? 48 : 64)
                    .background(.white, in: Circle())
            }
            .matchedTransitionSource(id: "add", in: transitions)
            .accessibilityLabel("Add a place")
        }
        .buttonStyle(TravelPress())
        .sensoryFeedback(.selection, trigger: page)
        .dynamicTypeSize(...DynamicTypeSize.xxxLarge)
        .frame(maxWidth: 490)
        .padding(.horizontal, 17)
        .padding(.bottom, compact ? 0 : 5)
    }
}
