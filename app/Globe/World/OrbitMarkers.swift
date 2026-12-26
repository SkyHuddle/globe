import SwiftUI

struct OrbitPlace: Identifiable {
    let id: String
    let trip: Trip
    let city: City

    init(trip: Trip, city: City) {
        self.id = trip.id + "/" + city.name
        self.trip = trip
        self.city = city
    }
}

// Build this once per sample change, outside the animation timeline.
struct OrbitIndex {
    let mask: UInt32
    let groups: [[OrbitPlace]]
    let places: [OrbitPlace]

    init(trips: [Trip]) {
        mask = OrbitInk.mask(trips)
        let buckets = [
            ["US", "CA"], ["MX", "BS", "CR"], ["PE", "CO"], ["BR"],
            ["FR", "GB", "IS", "IT", "ES", "PT", "NL", "DE", "GR"],
            ["MA"], ["JP"], ["AU"]
        ]
        let entries = trips.flatMap { trip in trip.cities.map { OrbitPlace(trip: trip, city: $0) } }
        var regions = buckets.map { codes in
            codes.flatMap { code in
                entries.filter { $0.trip.id == code && $0.city.region != "US-HI" }
            }
        }
        // Offshore additions like Honolulu should spin into view on their
        // own side of the planet, even when the mainland faces away.
        let known = Set(regions.flatMap { $0.map(\.id) })
        regions += entries.filter { !known.contains($0.id) }.map { [$0] }
        groups = regions.filter { !$0.isEmpty }
        places = entries
    }
}

private struct OrbitPin: Shape {
    nonisolated func path(in rect: CGRect) -> Path {
        var path = Path()
        path.move(to: CGPoint(x: 15, y: 38))
        path.addCurve(to: .init(x: 0, y: 15), control1: .init(x: 10, y: 30), control2: .init(x: 0, y: 24))
        path.addArc(center: .init(x: 15, y: 15), radius: 15,
                    startAngle: .degrees(180), endAngle: .degrees(360), clockwise: false)
        path.addCurve(to: .init(x: 15, y: 38), control1: .init(x: 30, y: 24), control2: .init(x: 20, y: 30))
        return path
    }
}

private struct OrbitMark: Identifiable {
    let id: String
    var places: [OrbitPlace]
    let center: CGPoint
    let alpha: Double
    let selected: Bool
}

struct OrbitMarkers: View {
    let index: OrbitIndex
    let pose: GlobePose
    let size: CGSize
    let selected: Trip?
    let activate: ([OrbitPlace], Bool) -> Void

    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.colorSchemeContrast) private var contrast
    @ScaledMetric(relativeTo: .subheadline) private var labelSize: CGFloat = 15

    private var landscape: Bool { size.width > size.height * 1.25 }

    // Fit complete 44-point targets before drawing. At city scale, every
    // collision contributes to a numbered group, including dense capitals.
    private func layout(world: Bool) -> [OrbitMark] {
        var marks: [OrbitMark] = []
        let bounds = CGRect(x: 0, y: landscape ? 7 : 79, width: size.width,
                            height: size.height - (landscape ? 14 : 179))
        let diameter: CGFloat = 44
        var reservedLabel: CGRect?
        let label = selected.map { OrbitPlace(trip: $0, city: $0.city) }

        func insert(_ place: OrbitPlace, members: [OrbitPlace], primary: Bool = false) {
            let projection = pose.project(place.city, in: size)
            guard projection.alpha > 0 else { return }
            let center = CGPoint(x: projection.point.x, y: projection.point.y - (world ? 19 : 0))
            let inset = min(center.x, size.width - center.x,
                            center.y - bounds.minY, bounds.maxY - center.y)
            let clip = min(1, max(0, Double((inset - 15) / 12)))
            guard clip > 0 else { return }
            let alpha = clip * projection.alpha
            if let reservedLabel, reservedLabel.insetBy(dx: -22, dy: -22).contains(center) {
                marks[0].places += members
                return
            }
            if let other = marks.firstIndex(where: {
                abs($0.center.x - center.x) < diameter && abs($0.center.y - center.y) < diameter
            }) {
                marks[other].places += members
                return
            }
            if primary { reservedLabel = nameFrame(place.city.name, at: center) }
            marks.append(OrbitMark(id: place.id, places: members, center: center,
                                   alpha: alpha, selected: primary))
        }
        if world {
            for group in index.groups {
                if let anchor = group.first { insert(anchor, members: group) }
            }
        } else {
            if let label { insert(label, members: [label], primary: true) }
            for place in index.places where place.id != label?.id {
                insert(place, members: [place])
            }
        }
        return marks
    }

    var body: some View {
        // Let the numbered head shrink into its geographic tip as local
        // pins grow at their own projected coordinates. Switch input and
        // VoiceOver together at the midpoint, never exposing both sets.
        let t = min(1, max(0, Double(pose.zoom - 1.32) / 0.70))
        let split = reduceMotion ? (t >= 0.5 ? 1.0 : 0.0) : t * t * (3 - 2 * t)
        ZStack {
            if split < 1 {
                layer(world: true, reveal: 1 - split, interactive: split < 0.5)
            }
            if split > 0 {
                layer(world: false, reveal: split, interactive: split >= 0.5)
            }
        }
        .frame(width: size.width, height: size.height)
        .clipped()
    }

    private func layer(world: Bool, reveal: Double, interactive: Bool) -> some View {
        let marks = layout(world: world)
        return ZStack {
            ForEach(marks) { mark in
                let opacity = mark.alpha * reveal
                let enabled = interactive && mark.alpha >= 0.52
                Button { activate(mark.places, mark.selected) } label: {
                    glyph(mark, world: world)
                        .scaleEffect(reduceMotion ? 1 : 0.28 + 0.72 * sqrt(opacity),
                                     anchor: world ? .bottom : .center)
                        .frame(width: 44, height: 44)
                        .contentShape(Rectangle())
                }
                .buttonStyle(.plain)
                .accessibilityLabel(description(mark))
                .accessibilityHidden(!enabled)
                .allowsHitTesting(enabled)
                .opacity(opacity)
                .position(mark.center)
            }
            if let mark = marks.first, mark.selected, let selected {
                cityName(selected.city.name, mark: mark)
                    .opacity(mark.alpha * reveal)
                    .allowsHitTesting(false)
                    .accessibilityHidden(true)
            }
        }
    }

    private func description(_ mark: OrbitMark) -> String {
        guard let first = mark.places.first else { return "" }
        if mark.places.count == 1 { return "Show \(first.city.name), \(first.trip.country)" }
        let action = mark.selected || pose.zoom >= OrbitLens.maxZoom ? "Choose a city" : "Zoom in"
        return "\(mark.places.count) cities near \(first.city.name). \(action)"
    }

    @ViewBuilder
    private func glyph(_ mark: OrbitMark, world: Bool) -> some View {
        let count = mark.places.count
        if world {
            OrbitPin().fill(.white)
                .frame(width: 30, height: 38)
                .overlay(alignment: .top) {
                    Text(count, format: .number)
                        .font(.system(size: 15, weight: .heavy, design: .rounded))
                        .foregroundStyle(Color(hex: 0x0B2544))
                        .frame(width: 27, height: 30)
                        .minimumScaleFactor(0.8).lineLimit(1)
                }
                .shadow(color: .black.opacity(0.44), radius: 4, y: 3)
        } else if count > 1 && !mark.selected {
            Text(count, format: .number)
                .font(.system(size: 13, weight: .bold, design: .rounded))
                .foregroundStyle(Color(hex: 0x0B2544))
                .frame(width: 26, height: 26)
                .background(.white, in: Circle())
                .overlay(Circle().strokeBorder(Color(hex: 0x10264A).opacity(0.4)))
                .shadow(color: .black.opacity(0.38), radius: 3, y: 2)
        } else {
            let width: CGFloat = mark.selected ? 21 : 12
            Circle().fill(mark.selected ? Color(hex: 0xFFB324) : Color(hex: 0x165BC8))
                .overlay(Circle().strokeBorder(.white, lineWidth: mark.selected ? 3 : 2))
                .frame(width: width, height: width)
                .background {
                    if mark.selected {
                        Circle().fill(Color(hex: 0xFFC53D).opacity(0.38)).padding(-7)
                            .overlay(Circle().stroke(.white.opacity(0.7)).padding(-7))
                    }
                }
                .shadow(color: .black.opacity(contrast == .increased ? 0.8 : 0.35), radius: 3, y: 2)
        }
    }

    private func nameFrame(_ name: String, at p: CGPoint) -> CGRect? {
        let width = min(size.width - 32, min(230, max(96, CGFloat(name.count) * 10 + 36)))
        let height: CGFloat = 38
        let bounds = CGRect(x: 10, y: landscape ? 10 : 70, width: size.width - 20,
                            height: size.height - (landscape ? 20 : 170))
        let candidates = [CGFloat(-51), 51].map { dy in
            CGRect(x: p.x - width / 2, y: p.y + dy - height / 2, width: width, height: height)
        }
        return candidates.first { bounds.contains($0) }
    }

    @ViewBuilder
    private func cityName(_ name: String, mark: OrbitMark) -> some View {
        if let frame = nameFrame(name, at: mark.center) {
            Text(name).font(.system(size: min(22, labelSize), weight: .bold))
                .lineLimit(1).minimumScaleFactor(0.75)
                .foregroundStyle(Color(hex: 0x10264A))
                .padding(.horizontal, 10)
                .frame(width: frame.width, height: frame.height)
                .background(.white, in: Capsule())
                .shadow(color: .black.opacity(0.27), radius: 5, y: 3)
                .position(x: frame.midX, y: frame.midY)
        }
    }
}
