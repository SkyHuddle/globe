import SwiftUI

/// Shares its inverse projection with nightEarth, including antimeridian crossings.
nonisolated private struct FlightCamera {
    let latitude: Double
    let longitude: Double
    let radius: Double
    let size: CGSize
    let start: CGPoint
    let end: CGPoint

    private static let rad = Double.pi / 180

    init(origin: City, destination: City, size: CGSize) {
        self.size = size
        let a = origin.latitude * Self.rad, b = destination.latitude * Self.rad
        let delta = (destination.longitude - origin.longitude) * Self.rad
        let x = cos(a) + cos(b) * cos(delta)
        let y = cos(b) * sin(delta)
        // Aim at the midpoint on the sphere, rather than averaging longitudes.
        latitude = atan2(sin(a) + sin(b), hypot(x, y))
        longitude = origin.longitude * Self.rad + atan2(y, x)
        let p = Self.project(destination, lat: latitude, lon: longitude)
        let horizontal = size.width * 0.39 / max(abs(p.x), 0.045)
        let vertical = size.height * 0.29 / max(abs(p.y), 0.045)
        let ideal = min(size.width, size.height) * 0.72
        // Nearby capitals still need space between both endpoints.
        let usable = max(ideal, 58 / max(0.04, hypot(p.x, p.y)))
        radius = max(1, min(horizontal, vertical, usable))
        let dx = radius * p.x, dy = radius * p.y
        start = CGPoint(x: size.width / 2 - dx, y: size.height / 2 - dy)
        end = CGPoint(x: size.width / 2 + dx, y: size.height / 2 + dy)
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
}

struct MemoryMap: View {
    let origin: City
    let destination: City
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @State private var progress: CGFloat = 0

    private static let atlas: Image = {
        guard let path = Bundle.main.path(forResource: "Orbit", ofType: "jpg"),
              let texture = UIImage(contentsOfFile: path) else { return Image("Orbit.jpg") }
        return Image(uiImage: texture)
    }()

    var body: some View {
        GeometryReader { geometry in
            let camera = FlightCamera(origin: origin, destination: destination, size: geometry.size)
            let shader = ShaderLibrary.nightEarth(
                .float2(camera.size),
                .float3(Float(camera.latitude), Float(camera.longitude), Float(camera.radius)),
                .image(Self.atlas)
            )
            ZStack {
                Rectangle()
                    .fill(.white)
                    .colorEffect(shader)
                    .mask(LinearGradient(
                        colors: [.clear, .black, .black, .black, .black, .clear],
                        startPoint: .top, endPoint: .bottom
                    ))
                cityLights(camera)
                FlightTrace(start: camera.start, end: camera.end, progress: reduceMotion ? 1 : progress)
                marker(origin.name, at: camera.start, in: camera.size,
                       tint: Color(hex: 0xFF817C), above: true)
                marker(destination.name, at: camera.end, in: camera.size,
                       tint: Color(hex: 0xFFDD77), above: false)
            }
            .clipped()
        }
        .task {
            guard !reduceMotion else { progress = 1; return }
            // Let SwiftUI display the newly selected memory before takeoff.
            try? await Task.sleep(for: .milliseconds(200))
            guard !Task.isCancelled else { return }
            withAnimation(.easeInOut(duration: 2.7)) { progress = 1 }
        }
    }

    private func cityLights(_ camera: FlightCamera) -> some View {
        let trips = Trip.samples
        return Canvas { context, size in
            for trip in trips {
                for city in trip.cities {
                    guard let p = camera.point(city), p.y > 20, p.y < size.height - 20,
                          p.x > 0, p.x < size.width,
                          hypot(p.x - camera.end.x, p.y - camera.end.y) > 12,
                          hypot(p.x - camera.start.x, p.y - camera.start.y) > 12 else { continue }
                    let major = city.id == trip.city.id
                    let color = major ? Color(hex: 0xA5EAFF) : Color(hex: 0xFFDF89)
                    let r: CGFloat = major ? 14 : 4
                    let glow = CGRect(x: p.x - r, y: p.y - r, width: r * 2, height: r * 2)
                    context.fill(Path(ellipseIn: glow), with: .radialGradient(
                        Gradient(colors: [color.opacity(0.48), color.opacity(0)]),
                        center: p, startRadius: 0, endRadius: r
                    ))
                    let dot = major ? CGFloat(2.7) : CGFloat(0.9)
                    let core = CGRect(x: p.x - dot, y: p.y - dot, width: 2 * dot, height: 2 * dot)
                    context.fill(Path(ellipseIn: core), with: .color(color))
                }
            }
        }
    }

    private func marker(_ label: String, at point: CGPoint, in size: CGSize,
                        tint: Color, above: Bool) -> some View {
        let offset: CGFloat = above ? -30 : 30
        let width = min(size.width * 0.44, max(78, CGFloat(label.count) * 8.2 + 24))
        let x = min(size.width - width / 2 - 4, max(width / 2 + 4, point.x))
        return ZStack {
            Circle().fill(tint.opacity(0.25))
                .stroke(tint, lineWidth: 1)
                .frame(width: 16, height: 16)
                .overlay(Circle().fill(tint).frame(width: 7, height: 7))
                .shadow(color: tint, radius: 8)
                .position(point)
            Text(label)
                .font(.caption.bold()).lineLimit(1).minimumScaleFactor(0.65)
                .padding(.horizontal, 8).frame(width: width, height: 28)
                .background(Color(hex: 0x13294A).opacity(0.95), in: Capsule())
                .overlay(Capsule().stroke(.cyan.opacity(0.42), lineWidth: 1))
                .position(x: x, y: min(size.height - 15, max(15, point.y + offset)))
        }
    }
}

private struct FlightTrace: View, Animatable {
    let start: CGPoint
    let end: CGPoint
    var progress: CGFloat

    var animatableData: CGFloat {
        get { progress }
        set { progress = newValue }
    }

    var body: some View {
        let horizontal = abs(end.x - start.x)
        let vertical = abs(end.y - start.y)
        let bend = min(70, max(0, vertical - horizontal) * 0.5)
        let control = CGPoint(x: (start.x + end.x) / 2 + bend,
                              y: (start.y + end.y) / 2 - min(84, horizontal * 0.58))
        let tint = Color(hex: 0xA5EAFF)
        // A partial quadratic Bézier keeps the plane exactly tangent to its wake.
        let a = interpolate(start, control, progress)
        let b = interpolate(control, end, progress)
        let tip = interpolate(a, b, progress)
        let plane = min(progress, 0.8)
        let before = interpolate(start, control, plane)
        let after = interpolate(control, end, plane)
        ZStack {
            Path { path in
                path.move(to: start)
                path.addQuadCurve(to: tip, control: a)
            }
            .stroke(tint, style: StrokeStyle(lineWidth: 1.8, lineCap: .round, dash: [3, 5]))
            .shadow(color: .cyan.opacity(0.6), radius: 4)
            Image(systemName: "airplane")
                .font(.title3)
                .foregroundStyle(tint)
                .rotationEffect(.radians(atan2(after.y - before.y, after.x - before.x)))
                .shadow(color: .cyan, radius: 6)
                .position(interpolate(before, after, plane))
        }
    }

    private func interpolate(_ a: CGPoint, _ b: CGPoint, _ t: CGFloat) -> CGPoint {
        CGPoint(x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t)
    }
}
