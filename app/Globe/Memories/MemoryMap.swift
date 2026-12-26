import SwiftUI

struct MemoryMap: View {
    let origin: City
    let destination: City
    let flight: Flight?
    @Environment(\.colorSchemeContrast) private var contrast

    // The sample atlas has twenty countries baked into it. For a personal
    // journal, let only the recorded city lights carry the travel history.
    private static let terrain = texture("OrbitLand")
    private static let demo = texture("Orbit")

    private static func texture(_ name: String) -> Image {
        guard let path = Bundle.main.path(forResource: name, ofType: "jpg"),
              let texture = UIImage(contentsOfFile: path) else { return Image(name + ".jpg") }
        return Image(uiImage: texture)
    }

    var body: some View {
        GeometryReader { geometry in
            let camera = FlightCamera(origin: origin, destination: destination, size: geometry.size)
            let outbound = origin != destination
            let startAbove = camera.start.y <= camera.end.y
            ZStack {
                earth(camera)
                cityLights(camera)
                // The map, its lights and its labels don't need a display clock.
                TimelineView(.animation(paused: flight == nil)) { _ in
                    FlightTrace(camera: camera, outbound: outbound,
                                elapsed: flight?.elapsed ?? 1, touchdown: flight?.touchdown ?? 0)
                }
                if outbound {
                    marker(origin.name, at: camera.start, above: startAbove, camera: camera)
                }
                marker(destination.name, at: camera.end, above: !startAbove, camera: camera)
            }
        }
    }

    private func earth(_ camera: FlightCamera) -> some View {
        // Let the horizon continue behind the header. Both rectangles share
        // their centre so the lights and route stay registered to the atlas.
        let bleed = min(56, camera.size.height * 0.15)
        let size = CGSize(width: camera.size.width, height: camera.size.height + 2 * bleed)
        let shader = ShaderLibrary.nightEarth(
            .float2(size),
            .float3(Float(camera.latitude), Float(camera.longitude), Float(camera.radius)),
            .image(SampleHistory.shared.isPersonal ? Self.terrain : Self.demo)
        )
        return Rectangle()
            .fill(.white)
            .colorEffect(shader)
            .mask(LinearGradient(
                colors: [.clear, .black, .black, .black, .black, .clear],
                startPoint: .top, endPoint: .bottom
            ))
            .padding(.vertical, -bleed)
    }

    private func cityLights(_ camera: FlightCamera) -> some View {
        let trips = Trip.samples
        return Canvas { context, size in
            for trip in trips {
                for city in trip.cities {
                    guard let p = camera.point(city), p.y > 20, p.y < size.height - 20,
                          p.x > 0, p.x < size.width,
                          hypot(p.x - camera.end.x, p.y - camera.end.y) > 22,
                          hypot(p.x - camera.start.x, p.y - camera.start.y) > 22 else { continue }
                    let major = city.id == trip.city.id
                    let color = major ? Color(hex: 0xA5EAFF) : Color(hex: 0xFFDF89)
                    let r: CGFloat = major ? 13 : 4
                    let glow = CGRect(x: p.x - r, y: p.y - r, width: r * 2, height: r * 2)
                    context.fill(Path(ellipseIn: glow), with: .radialGradient(
                        Gradient(colors: [color.opacity(0.42), color.opacity(0)]),
                        center: p, startRadius: 0, endRadius: r
                    ))
                    let dot = major ? CGFloat(2.3) : CGFloat(0.9)
                    let core = CGRect(x: p.x - dot, y: p.y - dot, width: 2 * dot, height: 2 * dot)
                    context.fill(Path(ellipseIn: core), with: .color(color))
                }
            }
        }
    }

    private func marker(_ label: String, at pin: CGPoint, above: Bool, camera: FlightCamera) -> some View {
        let width = min(camera.size.width * 0.55, max(82, CGFloat(label.count) * 8.4 + 24))
        return Text(label)
            .font(.footnote.bold())
            .dynamicTypeSize(...DynamicTypeSize.xLarge)
            .lineLimit(1).minimumScaleFactor(0.76)
            .padding(.horizontal, 8).frame(width: width, height: 30)
            .background(Color(hex: 0x102344), in: Capsule())
            .overlay(Capsule().stroke(contrast == .increased ? .white : .cyan.opacity(0.55), lineWidth: 1))
            .shadow(color: .black.opacity(0.28), radius: 4, y: 2)
            .position(camera.labelPosition(at: pin, above: above, width: width))
    }
}

private struct FlightTrace: View {
    let camera: FlightCamera
    let outbound: Bool
    let elapsed: Double
    let touchdown: Double
    @Environment(\.colorSchemeContrast) private var contrast

    var body: some View {
        let t = elapsed
        let phase = min(1, max(0, (t - 0.2) / max(0.01, touchdown - 0.2)))
        let progress = phase * phase * (3 - 2 * phase)
        let landing = min(1, max(0, (t - touchdown) / 0.52))
        let tint = contrast == .increased ? Color.white : Color(hex: 0xB2F1FF)
        let gold = Color(hex: 0xFFDA70)
        ZStack {
            if outbound {
                let arc = camera.trace(at: progress)
                let path = Path { path in
                    path.move(to: camera.start)
                    path.addQuadCurve(to: arc.tip, control: arc.control)
                }
                let style = StrokeStyle(lineWidth: contrast == .increased ? 2.7 : 1.9,
                                        lineCap: .round, dash: [3, 5])
                path.stroke(tint, style: style)
                    .shadow(color: Color(hex: 0x031332), radius: 1.5, y: 1)
                    .shadow(color: .cyan.opacity(0.75), radius: 4)
                beacon(Color(hex: 0xFF817C), active: true)
                    .position(camera.start)
            }

            if landing > 0 && landing < 1 {
                Circle().stroke(gold.opacity(1 - landing), lineWidth: 2)
                    .frame(width: 20, height: 20)
                    .scaleEffect(1 + 2.8 * (1 - pow(1 - landing, 2)))
                    .position(camera.end)
            }
            beacon(gold, active: t >= touchdown).position(camera.end)

            if outbound && landing < 0.35 {
                let arc = camera.trace(at: progress)
                let lift = min(1, max(0, (t - 0.08) / 0.26))
                Image(systemName: "airplane")
                    .font(.system(size: 21, weight: .medium))
                    .foregroundStyle(tint)
                    .rotationEffect(.radians(arc.angle))
                    .shadow(color: .black, radius: 2)
                    .shadow(color: .cyan, radius: 6)
                    .scaleEffect((0.64 + 0.36 * lift) * (1 - landing))
                    .opacity(lift * (1 - landing / 0.35))
                    .position(arc.tip)
            }
        }
    }

    private func beacon(_ tint: Color, active: Bool) -> some View {
        ZStack {
            Circle().fill(Color(hex: 0x0D2444).opacity(0.85))
            Circle().stroke(active ? tint : .white, lineWidth: 1.5)
            if active { Circle().fill(tint).padding(4) }
        }
        .frame(width: 17, height: 17)
        .shadow(color: active ? tint : .black, radius: active ? 7 : 3)
    }
}
