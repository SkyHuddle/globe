import Foundation
import Metal
import RealityKit
import simd

private struct GlobePin: Decodable {
    let longitude: Float
    let latitude: Float
}

private struct GlobeRegion: Decodable {
    let code: String
}

private struct TriangleReader {
    var data: Data
    var offset = 0

    mutating func word() throws -> UInt32 {
        guard offset + 4 <= data.count else { throw CocoaError(.fileReadCorruptFile) }
        defer { offset += 4 }
        let raw = data.withUnsafeBytes { $0.loadUnaligned(fromByteOffset: offset, as: UInt32.self) }
        return UInt32(littleEndian: raw)
    }
}

private func direction(longitude: Float, latitude: Float) -> SIMD3<Float> {
    let phi = latitude * (.pi / 180)
    let theta = longitude * (.pi / 180)
    return [sin(theta) * cos(phi), sin(phi), cos(theta) * cos(phi)]
}

private struct Surface {
    var points = [SIMD3<Float>]()
    var uv = [SIMD2<Float>]()

    mutating func append(longitude: Float, latitude: Float) {
        points.append(direction(longitude: longitude, latitude: latitude))
        uv.append([(longitude + 180) / 360, (90 - latitude) / 180])
    }

    func mesh(named name: String, indices: [UInt32]) throws -> MeshResource {
        var descriptor = MeshDescriptor(name: name)
        descriptor.positions = MeshBuffers.Positions(points)
        descriptor.normals = MeshBuffers.Normals(points)
        descriptor.textureCoordinates = MeshBuffers.TextureCoordinates(uv)
        descriptor.primitives = .triangles(indices)
        return try MeshResource.generate(from: [descriptor])
    }

    static func sphere() throws -> MeshResource {
        // Duplicate the date-line vertices so interpolation never crosses the atlas.
        var surface = Surface()
        var indices = [UInt32]()
        for row in 0...180 {
            for col in 0...360 {
                surface.append(longitude: Float(col - 180), latitude: Float(row - 90))
                if row < 180, col < 360 {
                    let i = UInt32(row * 361 + col)
                    indices += [i, i + 1, i + 361, i + 361, i + 1, i + 362]
                }
            }
        }
        return try surface.mesh(named: "Blue Marble", indices: indices)
    }
}

@MainActor
final class GlobeScene {
    let earth = Entity()
    let camera = Entity()
    var warmup: EventSubscription?
    private(set) var regionCount = 0
    private(set) var stateCount = 0
    private(set) var pinCount = 0
    private var pinInstances: LowLevelInstanceData?
    private var pinDirections = [SIMD3<Float>]()
    private var previousFOV: Float = 0
    private var terrain: ModelEntity?
    private var inkMaterial: CustomMaterial?

    // Only a new journal mask or an active ink frame changes this material.
    // Drag, spin and pinch update the camera without rebinding textures.
    func apply(_ ink: SIMD4<Float>) {
        guard var material = inkMaterial, material.custom.value != ink else { return }
        material.custom.value = ink
        terrain?.model?.materials = [material]
        inkMaterial = material
    }

    func point(at latitude: CGFloat, longitude: CGFloat, zoom: CGFloat, size: CGSize) {
        let pitch = simd_quatf(angle: Float(latitude) * .pi / 180, axis: [1, 0, 0])
        let yaw = simd_quatf(angle: -Float(longitude) * .pi / 180, axis: [0, 1, 0])
        let rotation = pitch * yaw
        earth.orientation = rotation
        if pinInstances != nil { updatePins(rotation: rotation, zoom: Float(zoom)) }

        // A camera 12 radii away gives a nearly orthographic view. Zoom by
        // changing the lens so the back of the globe stays behind the horizon.
        let diameter = 2 * OrbitLens.radius(size) * zoom
        let slope = Float(max(1, size.height) / diameter / OrbitLens.tangent)
        let fov = 2 * atan(slope) * 180 / Float.pi
        guard fov != previousFOV else { return }
        previousFOV = fov
        camera.position = [0, 0, Float(OrbitLens.distance)]
        camera.components.set(PerspectiveCameraComponent(
            near: 9, far: 15, fieldOfViewInDegrees: fov, fieldOfViewOrientation: .vertical
        ))
    }

    private func resource(_ name: String, _ ext: String) throws -> URL {
        guard let url = Bundle.main.url(forResource: name, withExtension: ext) else {
            throw CocoaError(.fileNoSuchFile, userInfo: [NSFilePathErrorKey: name + "." + ext])
        }
        return url
    }

    func load(stress: Bool) async throws {
        let texture = try await TextureResource(contentsOf: resource(stress ? "Earth" : "OrbitLand", "jpg"),
                                                options: .init(semantic: .color))
        guard let library = MTLCreateSystemDefaultDevice()?.makeDefaultLibrary() else {
            throw CocoaError(.fileNoSuchFile, userInfo: [NSFilePathErrorKey: "default.metallib"])
        }
        var material = try CustomMaterial(
            surfaceShader: .init(named: "worldSurface", in: library), lightingModel: .unlit
        )
        material.baseColor = .init(tint: .white, texture: .init(texture))
        material.custom.value = .zero
        if !stress {
            let ids = try await TextureResource(contentsOf: resource("OrbitIDs", "png"),
                                                options: .init(semantic: .raw))
            material.custom.texture = .init(ids)
            inkMaterial = material
        }
        try Task.checkCancellation()
        let ocean = ModelEntity(mesh: try Surface.sphere(), materials: [material])
        terrain = ocean
        earth.addChild(ocean)
        // The single sphere already includes coast, relief and outlines.
        // Only the inspection workload draws the 308 individual regions.
        guard stress else { return }
        let metadata = try JSONDecoder().decode(
            [GlobeRegion].self, from: Data(contentsOf: resource("Regions", "json"))
        )
        var reader = TriangleReader(data: try Data(
            contentsOf: resource("Regions", "bin"), options: .mappedIfSafe
        ))
        guard try Int(reader.word()) == metadata.count else { throw CocoaError(.fileReadCorruptFile) }
        for (index, region) in metadata.enumerated() {
            if index.isMultiple(of: 8) {
                await Task.yield()
                try Task.checkCancellation()
            }
            let count = try Int(reader.word())
            guard count > 0, count.isMultiple(of: 3), count <= (reader.data.count - reader.offset) / 8
            else { throw CocoaError(.fileReadCorruptFile) }
            var surface = Surface()
            surface.points.reserveCapacity(count)
            surface.uv.reserveCapacity(count)
            for _ in 0..<count {
                let lon = Float(bitPattern: try reader.word())
                let lat = Float(bitPattern: try reader.word())
                surface.append(longitude: lon, latitude: lat)
            }

            let mesh = try surface.mesh(named: region.code, indices: Array(0..<UInt32(count)))
            let shape = ModelEntity(mesh: mesh, materials: [material])
            shape.name = region.code
            shape.scale = .init(repeating: 1.001)
            earth.addChild(shape)
        }
        regionCount = metadata.count
        stateCount = metadata.filter { $0.code.hasPrefix("US-") && $0.code != "US-DC" }.count
        let pins = try JSONDecoder().decode(
            [GlobePin].self, from: Data(contentsOf: resource("Pins", "json"))
        )
        try installPins(pins)
        pinCount = pins.count
    }

    private func updatePins(rotation: simd_quatf, zoom: Float) {
        // The horizon for this camera is at z = 1/12. Taper the silhouettes
        // before that point so far-side pins never stick out past the rim.
        let scale = min(1, 2.5 / zoom)
        let facing = rotation.inverse
        pinInstances?.withMutableTransforms { transforms in
            for (index, normal) in pinDirections.enumerated() {
                let position = rotation.act(normal)
                let visibility = min(1, max(0, (position.z - 1 / 12) * 5))
                let size = max(0.0001, scale * visibility)
                // Lift the head toward the camera so it clears the terrain
                // even south of the equator. Keep the tip on the sample point.
                let tilt = simd_quatf(angle: max(0, -position.y) * 1.5, axis: [1, 0, 0])
                transforms[index] = Transform(scale: .init(repeating: size),
                                              rotation: facing * tilt,
                                              translation: normal * 1.002).matrix
            }
        }
    }

    private func installPins(_ pins: [GlobePin]) throws {
        let data = try LowLevelInstanceData(instanceCount: pins.count)
        pinDirections = pins.map { direction(longitude: $0.longitude, latitude: $0.latitude) }
        pinInstances = data

        // One white teardrop, instanced once per sample coordinate.
        var vertices = [SIMD3<Float>]()
        var faces = [UInt32]()
        let rings: [(Float, Float)] = [(0, 0), (0.016, 0.026), (0.015, 0.036),
                                       (0.011, 0.041), (0.006, 0.044), (0, 0.045)]
        for (row, ring) in rings.enumerated() {
            for i in 0..<12 {
                let t = Float(i) * .pi / 6
                vertices.append([ring.0 * cos(t), ring.1, ring.0 * sin(t)])
                guard row > 0 else { continue }
                let a = UInt32((row - 1) * 12 + i)
                let b = UInt32((row - 1) * 12 + (i + 1) % 12)
                faces += [a, a + 12, b, b, a + 12, b + 12]
            }
        }
        var descriptor = MeshDescriptor(name: "Pin")
        descriptor.positions = MeshBuffers.Positions(vertices)
        descriptor.primitives = .triangles(faces)
        let mesh = try MeshResource.generate(from: [descriptor])
        let entity = ModelEntity(mesh: mesh, materials: [UnlitMaterial(color: .white)])
        let bounds = BoundingBox(min: .init(repeating: -1.06), max: .init(repeating: 1.06))
        entity.components.set(try MeshInstancesComponent(mesh: mesh, instances: data, bounds: bounds))
        earth.addChild(entity)
    }
}
