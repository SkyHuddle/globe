import SwiftUI

// The physical radius stays at one. Both the RealityKit lens and SwiftUI
// overlay use the apparent radius at the tangent, not at the equator.
enum OrbitLens {
    static let distance: CGFloat = 12
    static let tangent = sqrt(distance * distance - 1)
    static let maxZoom: CGFloat = 24

    static func radius(_ size: CGSize) -> CGFloat {
        let landscape = size.width > size.height * 1.25
        let clearance: CGFloat = landscape ? size.height * 0.46 : size.height * 0.5 - 105
        return max(1, min(size.width * 0.4725, max(size.height * 0.26, clearance)))
    }

    // Intersect a camera ray with the front of the unit sphere. A pinch
    // beginning on empty sky uses the nearest part of the globe.
    private static func normal(_ offset: CGPoint, radius: CGFloat) -> (x: CGFloat, y: CGFloat, z: CGFloat) {
        let r = max(radius, hypot(offset.x, offset.y) / 0.98)
        let x = offset.x / r, y = -offset.y / r
        let d = x * x + y * y
        let z = (distance * d + tangent * tangent * sqrt(1 - d)) / (d + tangent * tangent)
        let s = (distance - z) / tangent
        return (x * s, y * s, z)
    }

    static func pinch(from start: GlobePose, scale: CGFloat, anchor: UnitPoint, size: CGSize) -> GlobePose {
        let zoom = min(maxZoom, max(1, scale * start.zoom))
        guard zoom != start.zoom else { return start }
        let offset = CGPoint(x: (anchor.x - 0.5) * size.width, y: (anchor.y - 0.5) * size.height)
        let a = normal(offset, radius: radius(size) * start.zoom)
        let b = normal(offset, radius: radius(size) * zoom)
        let pitch = start.latitude * .pi / 180
        let north = a.y * cos(pitch) + a.z * sin(pitch)
        let depth = a.z * cos(pitch) - a.y * sin(pitch)
        // Near the pole there are two possible pitches. Stay on the
        // original branch, retaining north-up and bounding polar yaw.
        let theta = asin(min(1, max(-1, north / hypot(b.y, b.z))))
        let phi = depth >= 0 ? theta : (north >= 0 ? CGFloat.pi : -CGFloat.pi) - theta
        let newPitch = min(89 * CGFloat.pi / 180, max(-89 * CGFloat.pi / 180, phi - atan2(b.y, b.z)))
        let newDepth = b.z * cos(newPitch) - b.y * sin(newPitch)
        let shift = abs(depth) < 0.001 && abs(a.x) < 0.001 ? 0 :
            atan2(a.x, depth) - atan2(b.x, newDepth)
        return GlobePose(latitude: newPitch * 180 / .pi,
                         longitude: start.longitude + shift * 180 / .pi, zoom: zoom)
    }
}

struct GlobePose {
    var latitude: CGFloat = 30
    var longitude: CGFloat = -44
    var zoom: CGFloat = 1

    static func home(facing city: City?) -> GlobePose {
        guard let city else { return GlobePose() }
        return GlobePose(latitude: city.latitude, longitude: city.longitude)
    }

    func project(_ city: City, in size: CGSize) -> (point: CGPoint, alpha: Double) {
        let lat = CGFloat(city.latitude) * .pi / 180
        let lon = (CGFloat(city.longitude) - longitude) * .pi / 180
        let pitch = latitude * .pi / 180
        let x = cos(lat) * sin(lon)
        let y = sin(lat) * cos(pitch) - cos(lat) * cos(lon) * sin(pitch)
        let z = sin(lat) * sin(pitch) + cos(lat) * cos(lon) * cos(pitch)
        let scale = OrbitLens.radius(size) * zoom * OrbitLens.tangent / (OrbitLens.distance - z)
        let point = CGPoint(x: size.width / 2 + x * scale, y: size.height / 2 - y * scale)
        let edge = min(1, max(0, (z - 1 / OrbitLens.distance) / 0.23))
        return (point, Double(edge * edge * (3 - 2 * edge)))
    }
}

struct OrbitFlight {
    let start: GlobePose
    let end: GlobePose
    let began = Date.now
    let coast: Bool

    private var span: CGFloat {
        hypot(end.latitude - start.latitude, end.longitude - start.longitude)
    }
    var duration: TimeInterval {
        if coast { return 0.78 }
        let travel = min(1, Double(span) / 110)
        let zoom = min(1, abs(log2(Double(end.zoom / start.zoom))) / 3.5)
        return 0.36 + 0.41 * travel + 0.26 * zoom
    }

    func value(at time: Date) -> GlobePose {
        let t = min(1, max(0, time.timeIntervalSince(began) / duration))
        if t == 1 { return end }
        let k = coast ? CGFloat((1 - exp(-5 * t)) / (1 - exp(-5.0))) : CGFloat(t * t * (3 - 2 * t))
        // Pull back before covering a large distance at city scale. A
        // logarithmic lens keeps the apparent speed steady on the way in.
        let wide = max(1, min(start.zoom, end.zoom, 68 / max(1, span)))
        let zoom = coast ? start.zoom : wide * pow(start.zoom / wide, (1 - k) * (1 - k))
            * pow(end.zoom / wide, k * k)
        // Keep distant landmarks legible by doing most of the turn with
        // the lens wide. This remapping is monotone with exact endpoints.
        let bias = coast ? 0 : min(0.65, max(-0.65, log2(end.zoom / start.zoom) * 0.24))
        let turn = k + bias * k * (1 - k)
        return GlobePose(latitude: start.latitude + (end.latitude - start.latitude) * turn,
                         longitude: start.longitude + (end.longitude - start.longitude) * turn,
                         zoom: zoom)
    }
}

// Each bit addresses the corresponding one-based ID in OrbitIDs.png. All
// twenty bits fit exactly into one Float uniform (24 bits of precision).
enum OrbitInk {
    static let codes = ["US", "CA", "MX", "BS", "CR", "PE", "CO", "BR",
                        "FR", "GB", "IS", "IT", "ES", "PT", "NL", "DE", "GR",
                        "MA", "JP", "AU"]

    static func mask(_ trips: [Trip]) -> UInt32 {
        trips.reduce(into: UInt32(0)) { bits, trip in
            if let i = codes.firstIndex(of: trip.id) { bits |= UInt32(1) << i }
        }
    }

    static func parameters(mask: UInt32, target: String?, progress: Double,
                           zoom: CGFloat) -> SIMD4<Float> {
        guard let target, let i = codes.firstIndex(of: target), progress < 1 else {
            return [Float(mask), 0, 0, 0]
        }
        let t = Float(max(0, progress))
        // A soft leading edge covers the visible country first, then
        // accelerates out of frame to complete detached islands.
        let radius = (1.27 * t + 1.4 * t * t * t * t * t * t - 0.09) / Float(zoom)
        return [Float(mask), Float(i + 1), radius, 0.085 / Float(zoom)]
    }
}
