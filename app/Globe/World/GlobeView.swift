import SwiftUI
import RealityKit
import Metal
import MapKit

enum InspectionSite: String, CaseIterable {
    case france = "France", japan = "Japan", maldives = "Maldives", illinois = "Illinois"

    fileprivate var pose: GlobePose {
        switch self {
        case .france: .init(latitude: 46.4, longitude: 2.2, zoom: 8)
        case .japan: .init(latitude: 37.4, longitude: 138, zoom: 6)
        case .maldives: .init(latitude: 3.3, longitude: 73.1, zoom: 13)
        case .illinois: .init(latitude: 40, longitude: -89.2, zoom: 14)
        }
    }
}

private struct GlobePose {
    var latitude: CGFloat = 35
    var longitude: CGFloat = -51
    var zoom: CGFloat = 1
}

struct GlobeView: View {
    @Binding var site: InspectionSite?
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @State private var scene: GlobeScene?
    @State private var failure: String?
    @State private var pose = GlobePose()
    @State private var startDrag: GlobePose?
    @State private var startZoom: CGFloat?
    @State private var spinningSince: Date?
    @State private var streets = false
    @State private var streetReady = false
    @State private var streetFailed = false

    var body: some View {
        GeometryReader { proxy in
            ZStack {
                let side = min(proxy.size.width, proxy.size.height)
                RadialGradient(colors: [Color(hex: 0x20569A), Color(hex: 0x0B0C0E)],
                               center: .center, startRadius: side * 0.37, endRadius: side * 0.82)
                    .ignoresSafeArea()
                if let scene {
                    TimelineView(.animation(paused: spinningSince == nil)) { timeline in
                        WorldRenderer(scene: scene, size: proxy.size, pose: current(at: timeline.date))
                    }
                    .contentShape(Rectangle())
                    .gesture(drag(radius: side * 0.4725).simultaneously(with: pinch))
                    .onTapGesture(count: 2) { show(GlobePose()) }
                    .accessibilityLabel("Globe. Drag to turn, pinch to zoom.")
                    .accessibilityAction(named: "Reset view") { show(GlobePose()) }
                    controls(for: scene)
                } else if let failure {
                    ContentUnavailableView("Globe unavailable", systemImage: "globe",
                                           description: Text(failure))
                } else {
                    ProgressView("Preparing the globe…")
                }
                if streets {
                    streetOverlay
                }
            }
        }
        .preferredColorScheme(.dark)
        .task {
            guard scene == nil else { return }
            guard MTLCreateSystemDefaultDevice() != nil else {
                failure = "This device needs Metal to draw the globe."
                return
            }
            do {
                let result = GlobeScene()
                try await result.load()
                scene = result
            } catch {
                if !Task.isCancelled { failure = error.localizedDescription }
            }
        }
        .onChange(of: site, initial: true) {
            if let site {
                streets = false
                show(site.pose)
                self.site = nil
            }
        }
        .onDisappear { stopSpinning() }
    }

    private func controls(for scene: GlobeScene) -> some View {
        VStack {
            HStack {
                count(scene.regionCount, "shapes")
                count(scene.stateCount, "states")
                count(scene.pinCount, "pins")
            }
            .padding(.top, 8)
            Spacer()
            HStack {
                Button {
                    if spinningSince != nil { stopSpinning() } else { spinningSince = .now }
                } label: {
                    Label(spinningSince == nil ? "Spin" : "Pause",
                          systemImage: spinningSince == nil ? "play.fill" : "pause.fill")
                }
                Spacer()
                Menu {
                    Button("Whole globe", systemImage: "globe") { show(GlobePose()) }
                    ForEach(InspectionSite.allCases, id: \.rawValue) { spot in
                        Button(spot.rawValue) { show(spot.pose) }
                    }
                    Divider()
                    Button("See streets in Paris", systemImage: "map") {
                        show(.init(latitude: 48.86, longitude: 2.35, zoom: 18))
                        streetReady = false
                        streetFailed = false
                        streets = true
                    }
                } label: {
                    Label("Explore", systemImage: "magnifyingglass")
                }
            }
            .buttonStyle(.glass)
            .padding()
        }
        .foregroundStyle(.white)
    }

    private func count(_ number: Int, _ label: String) -> some View {
        VStack(spacing: 0) {
            Text(number, format: .number).font(.largeTitle.bold()).monospacedDigit()
            Text(label).font(.subheadline)
        }
        .frame(maxWidth: .infinity)
        .accessibilityElement(children: .combine)
        .lineLimit(1)
        .minimumScaleFactor(0.6)
    }

    private func current(at time: Date) -> GlobePose {
        var result = pose
        if let spinningSince {
            result.longitude += CGFloat(time.timeIntervalSince(spinningSince)) * 18
        }
        return result
    }

    private func stopSpinning() {
        guard spinningSince != nil else { return }
        pose = current(at: .now)
        spinningSince = nil
    }

    private func show(_ destination: GlobePose) {
        stopSpinning()
        var target = destination
        target.longitude += 360 * ((pose.longitude - target.longitude) / 360).rounded()
        withAnimation(reduceMotion ? nil : .easeInOut(duration: 0.48)) { pose = target }
    }

    private func drag(radius: CGFloat) -> some Gesture {
        DragGesture().onChanged { event in
            stopSpinning()
            if startDrag == nil { startDrag = pose }
            guard let startDrag else { return }
            let scale = 180 / CGFloat.pi / max(1, radius * pose.zoom)
            let correction = max(0.20, cos(startDrag.latitude * .pi / 180))
            pose.longitude = startDrag.longitude - event.translation.width * scale / correction
            pose.latitude = min(89, max(-89, startDrag.latitude + event.translation.height * scale))
        }.onEnded { _ in startDrag = nil }
    }

    private var pinch: some Gesture {
        MagnifyGesture().onChanged { event in
            stopSpinning()
            if startZoom == nil { startZoom = pose.zoom }
            pose.zoom = min(24, max(1, (startZoom ?? 1) * event.magnification))
        }.onEnded { _ in startZoom = nil }
    }

    private var streetOverlay: some View {
        ZStack(alignment: .topLeading) {
            ParisMap(ready: $streetReady, failed: $streetFailed)
                .opacity(streetReady ? 1 : 0.01)
                .animation(reduceMotion ? nil : .easeInOut(duration: 0.4), value: streetReady)
                .allowsHitTesting(streetReady)
            HStack {
                Button("Globe", systemImage: "chevron.left") {
                    withAnimation(reduceMotion ? nil : .easeOut(duration: 0.3)) { streets = false }
                }
                .buttonStyle(.glass)
                if !streetReady {
                    Text(streetFailed ? "Streets need a connection." : "Opening Paris…")
                        .font(.callout)
                        .padding(10)
                        .background(.regularMaterial, in: Capsule())
                }
            }
            .padding()
        }
        .task {
            try? await Task.sleep(for: .seconds(10))
            if !Task.isCancelled && !streetReady { streetFailed = true }
        }
    }
}

private struct WorldRenderer: View, Animatable {
    let scene: GlobeScene
    let size: CGSize
    var pose: GlobePose

    var animatableData: AnimatablePair<CGFloat, AnimatablePair<CGFloat, CGFloat>> {
        get { .init(pose.latitude, .init(pose.longitude, pose.zoom)) }
        set {
            pose = .init(latitude: newValue.first, longitude: newValue.second.first,
                         zoom: newValue.second.second)
        }
    }

    var body: some View {
        RealityView { content in
            content.camera = .virtual
            scene.point(at: pose.latitude, longitude: pose.longitude, zoom: pose.zoom, size: size)
            content.add(scene.camera)
            content.add(scene.earth)
        } update: { _ in
            scene.point(at: pose.latitude, longitude: pose.longitude, zoom: pose.zoom, size: size)
        }
    }
}

// Wait for the first fully rendered city frame before covering the globe.
private struct ParisMap: UIViewRepresentable {
    @Binding var ready: Bool
    @Binding var failed: Bool

    func makeCoordinator() -> Coordinator { Coordinator(parent: self) }

    func makeUIView(context: Context) -> MKMapView {
        let view = MKMapView()
        view.setRegion(MKCoordinateRegion(center: .init(latitude: 48.86, longitude: 2.35),
                                          latitudinalMeters: 1_200, longitudinalMeters: 1_200),
                       animated: false)
        view.delegate = context.coordinator
        return view
    }

    func updateUIView(_ view: MKMapView, context: Context) {}

    final class Coordinator: NSObject, MKMapViewDelegate {
        let parent: ParisMap
        init(parent: ParisMap) { self.parent = parent }

        func mapViewDidFinishRenderingMap(_ mapView: MKMapView, fullyRendered: Bool) {
            if fullyRendered { parent.ready = true }
        }

        func mapViewDidFailLoadingMap(_ mapView: MKMapView, withError error: any Error) {
            parent.failed = true
        }
    }
}
