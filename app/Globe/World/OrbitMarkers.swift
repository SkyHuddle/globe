import SwiftUI

struct GlobePose {
    var latitude: CGFloat = 30
    var longitude: CGFloat = -44
    var zoom: CGFloat = 1

    // Same lens, distance and radius as GlobeScene.point. Perspective matters
    // here: an orthographic overlay can miss a coastal city by several points.
    func project(_ city: City, in size: CGSize) -> (point: CGPoint, alpha: Double) {
        let lat = city.latitude * .pi / 180
        let lon = (city.longitude - Double(longitude)) * .pi / 180
        let pitch = Double(latitude) * .pi / 180
        let x = cos(lat) * sin(lon)
        let y = sin(lat) * cos(pitch) - cos(lat) * cos(lon) * sin(pitch)
        let z = sin(lat) * sin(pitch) + cos(lat) * cos(lon) * cos(pitch)
        let radius = min(size.width, size.height) * 0.4725 * zoom
        let scale = Double(radius) * sqrt(143.0) / (12 - z)
        let point = CGPoint(x: size.width / 2 + CGFloat(x * scale), y: size.height / 2 - CGFloat(y * scale))
        return (point, min(1, max(0, (z - 1 / 12) * 5)))
    }
}

struct OrbitFlight {
    let start: GlobePose
    let end: GlobePose
    let began = Date.now
    let coast: Bool
    var duration: TimeInterval { coast ? 0.78 : 0.85 }

    func value(at time: Date) -> GlobePose {
        let t = min(1, max(0, time.timeIntervalSince(began) / duration))
        // Damped step for a destination, exponential drag for a flick.
        let step = coast ? (1 - exp(-5 * t)) / (1 - exp(-5.0))
            : 1 - exp(-7 * t) * (cos(6 * t) + 7.0 / 6 * sin(6 * t))
        let k = CGFloat(step)
        let lens = start.zoom < end.zoom ? k * k * k : 1 - pow(1 - k, 3)
        return GlobePose(latitude: start.latitude + (end.latitude - start.latitude) * k,
                         longitude: start.longitude + (end.longitude - start.longitude) * k,
                         zoom: start.zoom + (end.zoom - start.zoom) * lens)
    }
}

private struct OrbitGroup {
    let anchor: Trip
    let members: [Trip]
    var count: Int { members.reduce(0) { $0 + $1.cities.count } }

    static let clusters = [
        ["US", "CA"], ["MX", "BS", "CR"], ["PE", "CO"], ["BR"],
        ["FR", "GB", "IS", "IT", "ES", "PT", "NL", "DE", "GR"],
        ["MA"], ["JP"], ["AU"]
    ]

    static var groups: [OrbitGroup] {
        let samples = Trip.samples
        return clusters.compactMap { codes in
            let members = samples.filter { codes.contains($0.id) }
            guard let anchor = members.first(where: { $0.id == codes.first }) else { return nil }
            return OrbitGroup(anchor: anchor, members: members)
        }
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

struct OrbitMarkers: View {
    let pose: GlobePose
    let size: CGSize
    let selected: Trip?
    let select: (Trip) -> Void
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    private var split: CGFloat { min(1, max(0, (pose.zoom - 1.35) / 1.4)) }

    var body: some View {
        ZStack {
            ForEach(OrbitGroup.groups, id: \.anchor.id) { group in
                let origin = pose.project(group.anchor.city, in: size)
                if origin.alpha > 0 && split < 1 {
                    let visibility = origin.alpha * (1 - Double(split))
                    marker(group, at: origin.point, visibility: visibility)
                }
                if split > 0 {
                    cities(group, from: origin.point)
                }
            }
            if let selected, split > 0.7 {
                let dot = pose.project(selected.city, in: size)
                Text(selected.city.name)
                    .font(.subheadline.bold())
                    .foregroundStyle(Color(hex: 0x10264A))
                    .padding(.horizontal, 16).padding(.vertical, 9)
                    .background(.white, in: Capsule())
                    .shadow(color: .black.opacity(0.25), radius: 4, y: 2)
                    .position(x: dot.point.x, y: dot.point.y - 40)
                    .opacity(dot.alpha * min(1, (split - 0.7) * 4))
                    .allowsHitTesting(false)
            }
        }
        .frame(width: size.width, height: size.height)
        .clipped()
    }

    private func marker(_ group: OrbitGroup, at point: CGPoint, visibility: Double) -> some View {
        Button { select(group.anchor) } label: {
            OrbitPin().fill(.white)
                .frame(width: 30, height: 38)
                .overlay(alignment: .top) {
                    Text(group.count, format: .number)
                        .font(.system(size: 14, weight: .heavy, design: .rounded))
                        .foregroundStyle(Color(hex: 0x0B2544))
                        .frame(height: 30)
                }
                .shadow(color: .black.opacity(0.45), radius: 4, y: 3)
                .scaleEffect(visibility, anchor: .bottom)
                .frame(width: 44, height: 44)
                .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .accessibilityLabel("\(group.count) cities. Zoom to \(group.anchor.country)")
        .position(x: point.x, y: point.y - 19)
        .opacity(visibility)
        .allowsHitTesting(visibility > 0.25)
    }

    private func cities(_ group: OrbitGroup, from origin: CGPoint) -> some View {
        ForEach(group.members) { trip in
            ForEach(trip.cities) { city in
                let dot = pose.project(city, in: size)
                if dot.alpha > 0 && CGRect(origin: .zero, size: size).contains(dot.point) {
                    let marked = trip.id == selected?.id && city.id == selected?.city.id
                    let amount = reduceMotion ? 1 : split
                    Button { select(trip.focusing(city)) } label: {
                        Circle().fill(marked ? Color(hex: 0xFFB324) : Color(hex: 0x226BD4))
                            .overlay(Circle().strokeBorder(.white, lineWidth: marked ? 3 : 2))
                            .frame(width: marked ? 19 : 11, height: marked ? 19 : 11)
                            .shadow(color: .black.opacity(0.3), radius: 3, y: 2)
                            .frame(width: 22, height: 22).contentShape(Circle())
                    }
                    .buttonStyle(.plain)
                    .accessibilityLabel("Show \(trip.country), \(city.name)")
                    .scaleEffect(split)
                    .opacity(dot.alpha * Double(split))
                    .position(x: origin.x + (dot.point.x - origin.x) * amount,
                              y: origin.y + (dot.point.y - origin.y) * amount)
                }
            }
        }
    }
}
