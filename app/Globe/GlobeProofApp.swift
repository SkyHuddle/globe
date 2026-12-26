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

private enum Page: String { case map, places, passport }

private struct PrototypeTabs: View {
    // Lets each proof open directly in Simulator without saving any user state.
    @State private var page = Page(rawValue: UserDefaults.standard.string(forKey: "startTab") ?? "") ?? .map
    @State private var site: InspectionSite?

    var body: some View {
        TabView(selection: $page) {
            Tab("Map", systemImage: "globe.americas.fill", value: .map) {
                GlobeView(site: $site)
            }
            Tab("Places", systemImage: "mappin.and.ellipse", value: .places) {
                CloseUps { selection in
                    site = selection
                    page = .map
                }
            }
            Tab("Passport", systemImage: "book.closed.fill", value: .passport) {
                StickerView()
            }
        }
        .tint(.white)
    }
}

// Just the four inspection points in the stage 1 plan. No saved travel history.
private struct CloseUps: View {
    @Environment(\.colorSchemeContrast) private var contrast
    let select: (InspectionSite) -> Void

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(alignment: .leading, spacing: 10) {
                    Text("Explore the globe up close")
                        .font(.headline).padding(.bottom, 6)
                    ForEach(InspectionSite.allCases, id: \.rawValue) { site in
                        Button { select(site) } label: {
                            HStack(spacing: 18) {
                                Image(site.rawValue)
                                    .resizable().scaledToFit()
                                    .frame(width: 68, height: 68)
                                    .shadow(color: .black.opacity(0.35), radius: 4, y: 3)
                                    .accessibilityHidden(true)
                                Text(site.rawValue)
                                    .font(.title3.bold())
                                Spacer()
                                Image(systemName: "globe.americas.fill")
                                    .font(.title2)
                            }
                            .padding(14)
                            .background(
                                LinearGradient(colors: [Color(hex: 0x0F3C78), Color(hex: 0x13498F)],
                                               startPoint: .leading, endPoint: .trailing),
                                in: RoundedRectangle(cornerRadius: 20)
                            )
                        }
                        .buttonStyle(.plain)
                        .accessibilityLabel("Show \(site.rawValue) on map")
                    }
                    Text("Blue Marble: Next Generation by Reto Stöckli, NASA Earth Observatory\nBoundaries by Natural Earth")
                        .font(.footnote)
                        .foregroundStyle(contrast == .increased ? Color.white : Color.white.opacity(0.75))
                        .padding(.top, 14)
                }
                .padding()
            }
            .background {
                Color(hex: 0x0B0C0E).ignoresSafeArea()
                if contrast != .increased {
                    LinearGradient(colors: [Color(hex: 0x132C55), .clear],
                                   startPoint: .top, endPoint: .center).ignoresSafeArea()
                }
            }
            .navigationTitle("Places")
        }
    }
}
