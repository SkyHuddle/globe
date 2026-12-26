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
    @State private var adding = false
    @State private var placed = false

    var body: some View {
        TabView(selection: $page) {
            Tab("Map", systemImage: Page.map.icon, value: .map) {
                GlobeView(site: $site, placed: placed,
                          openPassport: { page = .passport },
                          openMemories: { memory = $0 },
                          addPlace: { adding = true })
                    .toolbar(.hidden, for: .tabBar)
            }
            Tab("Places", systemImage: Page.places.icon, value: .places) {
                TripList(show: show, replay: { memory = $0 })
                    .toolbar(.hidden, for: .tabBar)
            }
            Tab("Passport", systemImage: Page.passport.icon, value: .passport) {
                StickerView(placed: $placed)
                    .toolbar(.hidden, for: .tabBar)
            }
        }
        .safeAreaInset(edge: .bottom, spacing: 8) {
            TravelBar(page: $page, placed: placed) { adding = true }
        }
        .background(Color(hex: 0x070E1E).ignoresSafeArea())
        .tint(.white)
        .sheet(isPresented: $adding) {
            AddSamplePlace { suggestion in
                SampleHistory.shared.append(suggestion)
                adding = false
                show(suggestion)
            }
        }
        .fullScreenCover(item: $memory) { trip in
            NightFlightView(trip: trip)
        }
        .task {
            #if targetEnvironment(simulator)
            if UserDefaults.standard.bool(forKey: "showNightFlight") {
                memory = Trip.samples.first { $0.id == "PT" }
            }
            #endif
        }
    }

    private func show(_ trip: Trip) {
        site = trip
        page = .map
    }
}

private struct TravelBar: View {
    @Binding var page: Page
    let placed: Bool
    let add: () -> Void

    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.verticalSizeClass) private var vertical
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
                                .frame(height: 23)
                                .overlay(alignment: .topTrailing) {
                                    if !placed && item == .passport {
                                        Circle().fill(Color(hex: 0xFF86C0))
                                            .frame(width: 9, height: 9)
                                            .offset(x: 8, y: -2)
                                    }
                                }
                            if !compact {
                                Text(item.rawValue.capitalized)
                                    .font(.caption.weight(.semibold))
                                    .lineLimit(1).minimumScaleFactor(0.65)
                            }
                        }
                        .frame(maxWidth: .infinity)
                        .frame(minHeight: compact ? 39 : 56)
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
            .glassEffect(.regular.tint(Color(hex: 0x172740).opacity(0.7)), in: Capsule())
            .animation(reduceMotion ? nil : .spring(duration: 0.34, bounce: 0.17), value: page)
            Button(action: add) {
                Image(systemName: "plus")
                    .font(.title2.weight(.semibold))
                    .foregroundStyle(Color(hex: 0x10264A))
                    .frame(width: compact ? 48 : 64, height: compact ? 48 : 64)
                    .background(.white, in: Circle())
            }
            .accessibilityLabel("Add a sample city")
        }
        .buttonStyle(.plain)
        .sensoryFeedback(.selection, trigger: page)
        .dynamicTypeSize(...DynamicTypeSize.xxxLarge)
        .frame(maxWidth: 490)
        .padding(.horizontal, 17)
        .padding(.bottom, compact ? 0 : 5)
    }
}
