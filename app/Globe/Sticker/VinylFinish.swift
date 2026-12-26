import SwiftUI

enum VinylFinish: String, CaseIterable {
    case collection = "By country"
    case matte = "Matte"
    case glossy = "Glossy"
    case metallic = "Metallic"
    case holographic = "Holographic"

    func resolved(for code: String) -> Self {
        guard self == .collection else { return self }
        switch code {
        case "IS", "BS", "JP", "GR", "BR": return .holographic
        case "DE", "PT", "MX", "MA", "GB": return .metallic
        case "CA", "PE", "ES", "NL", "FR": return .matte
        default: return .glossy
        }
    }
}

/// Precompose the ink and the directional varnish before the sheet bends.
/// Screen preserves white. Both masks stop reflections above the lettering.
struct VinylPrint: View {
    let artwork: String
    let finish: VinylFinish
    var light: CGFloat = 0.34

    var body: some View {
        Image(artwork).resizable()
            .overlay {
                if finish != .matte {
                    reflection
                        .mask {
                            LinearGradient(stops: [
                                .init(color: .white, location: 0.46),
                                .init(color: .clear, location: 0.66)
                            ], startPoint: .top, endPoint: .bottom)
                        }
                        .mask(Image(artwork).resizable())
                        .blendMode(.screen)
                }
            }
            .compositingGroup()
    }

    private var reflection: some View {
        let gloss: [Color] = [.clear, .white.opacity(0.09), .white.opacity(0.41), .clear]
        let metal: [Color] = [.clear, Color(hex: 0xA07732).opacity(0.30),
                              .white.opacity(0.59), .clear,
                              Color(hex: 0xFFC869).opacity(0.52), .clear]
        let foil: [Color] = [.clear, .purple.opacity(0.48), .cyan.opacity(0.6),
                             .mint.opacity(0.46), .yellow.opacity(0.42),
                             .pink.opacity(0.54), .clear]
        let width: CGFloat = finish == .glossy ? 0.22 : 0.45
        return LinearGradient(
            colors: finish == .holographic ? foil : (finish == .metallic ? metal : gloss),
            startPoint: UnitPoint(x: light - width, y: 0.16),
            endPoint: UnitPoint(x: light + width, y: 0.57)
        )
    }
}

/// A tap revisits the trip. A longer rub moves the glint without launching
/// playback. The same static face is used when sharing a paper page.
struct CollectedVinyl: View {
    let trip: Trip
    let width: CGFloat
    let cell: CGSize
    let finish: VinylFinish
    let replay: (Trip) -> Void
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @GestureState private var contact: CGFloat?

    var body: some View {
        let aspect = VinylCut(trip.id).aspect
        let actual = finish.resolved(for: trip.id)
        VinylPrint(artwork: trip.artwork, finish: actual, light: contact ?? 0.34)
            .frame(width: width, height: width * aspect)
            .shadow(color: Color(hex: 0x29172B).opacity(0.33), radius: 1.7, y: 1.8)
            .frame(minWidth: min(44, cell.width), minHeight: min(44, cell.height))
            .contentShape(Rectangle())
            .gesture(
                DragGesture(minimumDistance: 0)
                    .updating($contact) { value, light, _ in
                        guard !reduceMotion else { return }
                        let location = value.location
                        light = max(0, min(1, (location.x + location.y * 0.34) / width - 0.17))
                    }
                    .onEnded { value in
                        if hypot(value.translation.width, value.translation.height) < 8 { replay(trip) }
                    }
            )
            .accessibilityElement(children: .ignore)
            .accessibilityLabel("\(trip.country), \(trip.stampLabel), \(actual.rawValue) sticker")
            .accessibilityHint("Replay this trip")
            .accessibilityAddTraits(.isButton)
            .accessibilityAction { replay(trip) }
    }
}
