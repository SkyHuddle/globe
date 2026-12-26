import Foundation

/// A presentation clock, never a measured flight duration. The same clock drives
/// both the drawing and the arrival cue, even when the device drops a frame.
nonisolated struct Flight: Equatable {
    let start = ContinuousClock().now
    let playsYear: Bool
    let touchdown: Double

    init(from origin: City, to destination: City, playsYear: Bool) {
        self.playsYear = playsYear
        let rad = Double.pi / 180
        let a = origin.latitude * rad, b = destination.latitude * rad
        let d = (destination.longitude - origin.longitude) * rad
        let angle = acos(min(1, max(-1, sin(a) * sin(b) + cos(a) * cos(b) * cos(d))))
        touchdown = origin == destination ? 0.28 : 1.78 + min(1, angle / 1.7) * 0.94
    }

    var elapsed: Double {
        let parts = start.duration(to: ContinuousClock().now).components
        return Double(parts.seconds) + Double(parts.attoseconds) * 1e-18
    }
}

/// Orthographic projection, inverted by nightEarth. The midpoint of the two
/// unit vectors keeps a hop over ±180° on the near side of the globe.
nonisolated struct FlightCamera {
    let latitude: Double
    let longitude: Double
    let radius: Double
    let size: CGSize
    let start: CGPoint
    let end: CGPoint
    let control: CGPoint
    private static let rad = Double.pi / 180

    init(origin: City, destination: City, size: CGSize) {
        self.size = size
        let a = origin.latitude * Self.rad, b = destination.latitude * Self.rad
        let delta = (destination.longitude - origin.longitude) * Self.rad
        let x = cos(a) + cos(b) * cos(delta), y = cos(b) * sin(delta)
        latitude = atan2(sin(a) + sin(b), hypot(x, y))
        longitude = origin.longitude * Self.rad + atan2(y, x)
        let p = Self.project(destination, lat: latitude, lon: longitude)
        // Reserve the outside edges for the names. Magnify close pairs
        // proportionately, without moving either endpoint off its coordinate.
        let horizontal = size.width * 0.38 / max(abs(p.x), 1e-7)
        let vertical = max(1, size.height / 2 - 58) / max(abs(p.y), 1e-7)
        let span = min(size.width, size.height)
        let ideal = origin == destination ? size.width * 0.64 : max(size.width * 0.72, span * 0.24 / max(1e-7, hypot(p.x, p.y)))
        radius = max(1, min(horizontal, vertical, ideal))
        let dx = radius * p.x, dy = radius * p.y
        let mx = size.width / 2, my = size.height / 2
        start = CGPoint(x: mx - dx, y: my - dy)
        end = CGPoint(x: mx + dx, y: my + dy)

        // An illustrated arc. Bend nearly vertical journeys sideways. A
        // perpendicular control keeps the tangent nonzero for the entire trip.
        let factor = min(0.86, min(92, span * 0.36) / max(1, hypot(dx, dy)))
        let side = dx < 0 ? -factor : factor
        control = CGPoint(x: mx + side * dy, y: my - side * dx)
    }

    private static func project(_ city: City, lat: Double, lon: Double) -> SIMD3<Double> {
        let a = city.latitude * rad, delta = city.longitude * rad - lon
        let f = cos(a) * cos(delta)
        return [cos(a) * sin(delta), f * sin(lat) - sin(a) * cos(lat),
                f * cos(lat) + sin(a) * sin(lat)]
    }

    func point(_ city: City) -> CGPoint? {
        let v = Self.project(city, lat: latitude, lon: longitude)
        guard v.z > 0.12 else { return nil }
        return CGPoint(x: size.width / 2 + radius * v.x, y: size.height / 2 + radius * v.y)
    }

    /// Split the quadratic exactly. Both the last dash and the plane follow
    /// this same curve, including the first and last frame.
    func trace(at t: CGFloat) -> (control: CGPoint, tip: CGPoint, angle: Double) {
        func mix(_ a: CGPoint, _ b: CGPoint) -> CGPoint {
            CGPoint(x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t)
        }
        let a = mix(start, control), b = mix(control, end)
        return (a, mix(a, b), atan2(Double(b.y - a.y), Double(b.x - a.x)))
    }

    /// Place the two names on opposite sides of the route, clearing the wings
    /// as well as the pins. Only evaluate these samples when laying out names.
    func labelPosition(at pin: CGPoint, above: Bool, width: CGFloat) -> CGPoint {
        let x = min(size.width - width / 2 - 8, max(width / 2 + 8, pin.x))
        var edge = pin.y
        for i in 0...24 {
            let p = trace(at: CGFloat(i) / 24).tip
            if abs(p.x - x) < width / 2 + 12 {
                edge = above ? min(edge, p.y) : max(edge, p.y)
            }
        }
        return CGPoint(x: x, y: edge + (above ? -32 : 32))
    }
}

/// Personal entries each identify one dated city. A demo entry represents an
/// entire country with a shared month and a list of cities.
nonisolated struct MemoryYear: Identifiable {
    let year: Int
    let visits: [Trip]
    let countries: [Trip]
    let cityCount: Int

    var id: Int { year }
    var countryCount: Int { countries.count }

    init(year: Int, itinerary: [Trip], personal: Bool) {
        self.year = year
        let entries = itinerary.filter { $0.year == year }
        visits = entries
        var seen: Set<String> = []
        countries = entries.filter { seen.insert($0.id).inserted }
        if personal {
            cityCount = Set(entries.map(\.visitID)).count
        } else {
            cityCount = countries.reduce(0) { $0 + $1.cities.count }
        }
    }

    var totals: String {
        let places = countryCount == 1 ? "1 country" : "\(countryCount) countries"
        let cities = cityCount == 1 ? "1 city" : "\(cityCount) cities"
        return "\(places) · \(cities)"
    }
}
