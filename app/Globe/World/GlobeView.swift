import SwiftUI
import RealityKit
import Metal
import MapKit

private enum InspectionSite: String, CaseIterable {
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

struct GlobeView: View {
    @Binding var site: Trip?
    let placed: Bool
    let openPassport: () -> Void
    let openMemories: (Trip) -> Void
    let addPlace: () -> Void

    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.colorSchemeContrast) private var contrast
    @State private var scene: GlobeScene?
    @State private var failure: String?
    @State private var pose = GlobePose()
    @State private var startDrag: GlobePose?
    @State private var startZoom: CGFloat?
    @State private var flight: OrbitFlight?
    @State private var spinningSince: Date?
    @State private var focus: Trip?
    @State private var stress = false
    @State private var streets = false
    @State private var streetReady = false
    @State private var streetFailed = false

    var body: some View {
        GeometryReader { proxy in
            ZStack {
                let side = min(proxy.size.width, proxy.size.height)
                Color(hex: 0x070E1E).ignoresSafeArea()
                if contrast != .increased {
                    RadialGradient(colors: [Color(hex: 0x2D8CFF), Color(hex: 0x123467), .clear],
                                   center: .center, startRadius: side * 0.37, endRadius: side * 0.79)
                }
                if let scene {
                    world(scene, size: proxy.size)
                    controls(for: scene, compact: proxy.size.height < 470)
                    if streets { streetOverlay }
                } else if let failure {
                    ContentUnavailableView("Globe unavailable", systemImage: "globe",
                                           description: Text(failure))
                } else {
                    ProgressView("Preparing the globe…")
                }
            }
        }
        .foregroundStyle(.white)
        .preferredColorScheme(.dark)
        .task(id: stress) {
            guard scene == nil else { return }
            guard MTLCreateSystemDefaultDevice() != nil else {
                failure = "This device needs Metal to draw the globe."
                return
            }
            do {
                let result = GlobeScene()
                try await result.load(stress: stress)
                try Task.checkCancellation()
                scene = result
            } catch {
                if !Task.isCancelled { failure = error.localizedDescription }
            }
        }
        .task(id: flight?.began) {
            guard let flight else { return }
            try? await Task.sleep(for: .seconds(flight.duration))
            guard !Task.isCancelled else { return }
            self.flight = nil
        }
        .onChange(of: site, initial: true) {
            if let site {
                if stress { toggleStress() }
                streets = false
                showTrip(site)
                self.site = nil
            }
        }
        .onChange(of: reduceMotion) {
            if reduceMotion { flight = nil }
        }
        .onDisappear { stopMoving() }
    }

    private func world(_ scene: GlobeScene, size: CGSize) -> some View {
        TimelineView(.animation(paused: spinningSince == nil && flight == nil)) { timeline in
            let frame = current(at: timeline.date)
            ZStack {
                WorldRenderer(scene: scene, size: size, pose: frame)
                if !stress {
                    OrbitMarkers(pose: frame, size: size, selected: focus, select: showTrip)
                }
                LinearGradient(stops: [
                    .init(color: Color(hex: 0x070E1E), location: 0),
                    .init(color: .clear, location: 0.28),
                    .init(color: .clear, location: 0.7),
                    .init(color: Color(hex: 0x070E1E), location: 1)
                ], startPoint: .top, endPoint: .bottom)
                .opacity(min(1, max(0, (frame.zoom - 1) * 2.3)))
                .allowsHitTesting(false)
            }
        }
        .contentShape(Rectangle())
        .simultaneousGesture(drag(radius: min(size.width, size.height) * 0.4725))
        .simultaneousGesture(pinch)
        .onTapGesture(count: 2, perform: reset)
        .accessibilityAction(named: "Reset view", reset)
    }

    @ViewBuilder
    private func controls(for scene: GlobeScene, compact: Bool) -> some View {
        VStack(spacing: 8) {
            if let focus {
                HStack(spacing: 14) {
                    Button(action: reset) { Image(systemName: "chevron.left").frame(width: 26, height: 32) }
                        .buttonStyle(.glass)
                        .accessibilityLabel("Back to world")
                    Text(focus.country).font(.title.bold()).lineLimit(1).minimumScaleFactor(0.6)
                    Spacer()
                    Button("Show world", action: reset).font(.subheadline.bold())
                }
                .padding(.horizontal, 18)
                .transition(.move(edge: .top).combined(with: .opacity))
            } else {
                HStack(spacing: 0) {
                    count(stress ? scene.regionCount : Trip.samples.count,
                          stress ? "Shapes" : "Countries", compact)
                    Divider().frame(height: compact ? 26 : 45)
                    count(stress ? scene.stateCount : Set(Trip.samples.flatMap(\.cities).compactMap(\.region)).count, "US states", compact)
                    Divider().frame(height: compact ? 26 : 45)
                    count(stress ? scene.pinCount : Trip.samples.reduce(0) { $0 + $1.cities.count },
                          stress ? "Pins" : "Cities", compact)
                }
                .padding(.horizontal, 8)
                .transition(.opacity)
            }
            HStack {
                if pose.zoom > 1.1 && focus == nil {
                    Button(action: reset) { Image(systemName: "globe").frame(width: 24, height: 30) }
                        .accessibilityLabel("Show world")
                } else if spinningSince != nil {
                    Button("Pause", systemImage: "pause.fill", action: stopMoving)
                }
                Spacer()
                globeMenu
            }
            .buttonStyle(.glass)
            .padding(.horizontal, 18)
            Spacer(minLength: 0)
            if !stress {
                tripCard(focus, compact: compact)
                    .id(focus?.id ?? "Australia sticker")
                    .transition(.opacity.combined(with: .scale(scale: reduceMotion ? 1 : 0.92)))
                    .frame(maxWidth: compact ? 310 : 450)
                    .frame(maxWidth: .infinity, alignment: compact ? .leading : .center)
                    .padding(.horizontal, 19)
            }
        }
        .padding(.top, compact ? 2 : 17)
        .padding(.bottom, compact ? 4 : 20)
    }

    private var globeMenu: some View {
        Menu {
            Button("Show world", systemImage: "globe", action: reset)
            Button(spinningSince == nil ? "Spin" : "Pause",
                   systemImage: spinningSince == nil ? "play.fill" : "pause.fill") {
                if spinningSince != nil { stopMoving() }
                else { stopMoving(); spinningSince = .now }
            }
            if let trip = focus ?? Trip.samples.first(where: { $0.id == "PT" }) {
                Button("Night Flight", systemImage: "airplane") { openMemories(trip) }
            }
            Button("See streets in Paris", systemImage: "map") {
                focus = nil
                show(.init(latitude: 48.86, longitude: 2.35, zoom: 18))
                streetReady = false
                streetFailed = false
                streets = true
            }
            Divider()
            Menu("Inspect close-ups", systemImage: "magnifyingglass") {
                ForEach(InspectionSite.allCases, id: \.rawValue) { spot in
                    Button(spot.rawValue) {
                        focus = nil
                        show(spot.pose)
                    }
                }
            }
            Button(stress ? "Return to Orbit" : "Test 300 pins", systemImage: "gauge.with.dots.needle.67percent",
                   action: toggleStress)
        } label: {
            Image(systemName: "ellipsis").frame(width: 24, height: 30)
        }
        .accessibilityLabel("Globe options")
    }

    private func tripCard(_ trip: Trip?, compact: Bool) -> some View {
        Button {
            if let trip { openMemories(trip) } else { openPassport() }
        } label: {
            HStack(spacing: 12) {
                Image(trip?.artwork ?? "Australia")
                    .resizable().scaledToFit().frame(width: compact ? 44 : 68, height: compact ? 44 : 68)
                    .rotationEffect(.degrees(-8))
                    .shadow(color: .black.opacity(0.4), radius: 3, y: 2)
                    .accessibilityHidden(true)
                VStack(alignment: .leading, spacing: 5) {
                    if let trip {
                        Text(trip.country).font(.title2.bold())
                        Text("\(trip.city.name)  ·  \(trip.dateLabel)")
                            .font(.subheadline).foregroundStyle(Color(hex: 0xCCDAEE))
                    } else {
                        Text(placed ? "STICKER COLLECTED" : "NEW STICKER")
                            .font(.caption2.bold()).tracking(1.25)
                            .foregroundStyle(Color(hex: 0xFF92C9))
                        Text(placed ? "See your passport" : "Stick in Australia").font(.title3.bold())
                    }
                }
                .lineLimit(1).minimumScaleFactor(0.63)
                Spacer(minLength: 0)
                Image(systemName: "arrow.right").font(.body.weight(.semibold))
                    .frame(width: 38, height: 38)
                    .background(.white.opacity(0.1), in: Circle())
            }
            .padding(.vertical, 6)
            .padding(.leading, 9)
            .padding(.trailing, 17)
            .background(LinearGradient(colors: [Color(hex: 0x23385A), Color(hex: 0x14233D)],
                                       startPoint: .leading, endPoint: .trailing),
                        in: RoundedRectangle(cornerRadius: 26))
            .overlay(RoundedRectangle(cornerRadius: 26).stroke(.white.opacity(0.22)))
        }
        .buttonStyle(.plain)
        .shadow(color: .black.opacity(0.25), radius: 12, y: 6)
    }

    private func count(_ number: Int, _ label: String, _ compact: Bool) -> some View {
        VStack(spacing: 2) {
            Text(number, format: .number)
                .font(compact ? .title2.bold() : .largeTitle.weight(.bold))
                .scaleEffect(compact ? 1 : 1.16)
                .tracking(-1)
            Text(label).font(.subheadline.weight(.medium))
                .foregroundStyle(contrast == .increased ? Color.white : Color(hex: 0xCCD8ED))
        }
        .frame(maxWidth: .infinity)
        .accessibilityElement(children: .combine)
        .lineLimit(1)
        .minimumScaleFactor(0.6)
    }

    private func current(at time: Date) -> GlobePose {
        if let flight { return flight.value(at: time) }
        var result = pose
        if let spinningSince {
            result.longitude += CGFloat(time.timeIntervalSince(spinningSince)) * 18
        }
        return result
    }

    private func stopMoving() {
        pose = current(at: .now)
        spinningSince = nil
        flight = nil
    }

    private func toggleStress() {
        stopMoving()
        pose = GlobePose()
        focus = nil
        scene = nil
        stress.toggle()
    }

    private var cardAnimation: Animation {
        reduceMotion ? .easeOut(duration: 0.15) : .spring(duration: 0.56, bounce: 0.12)
    }

    private func reset() {
        withAnimation(cardAnimation) { focus = nil }
        show(GlobePose())
    }

    private func showTrip(_ trip: Trip) {
        withAnimation(cardAnimation) { focus = trip }
        let zoom: CGFloat = switch trip.id {
        case "PT", "NL", "CR", "BS": 11
        case "US", "CA", "AU", "BR": 3.7
        default: 5.4
        }
        show(.init(latitude: CGFloat(trip.city.latitude), longitude: CGFloat(trip.city.longitude), zoom: zoom))
    }

    private func show(_ destination: GlobePose, coast: Bool = false) {
        stopMoving()
        var target = destination
        target.longitude += 360 * ((pose.longitude - target.longitude) / 360).rounded()
        if !reduceMotion { flight = OrbitFlight(start: pose, end: target, coast: coast) }
        pose = target
    }

    private func drag(radius: CGFloat) -> some Gesture {
        DragGesture(minimumDistance: 4).onChanged { event in
            if startDrag == nil {
                stopMoving()
                startDrag = pose
            }
            guard let startDrag else { return }
            let scale = 180 / CGFloat.pi / max(1, radius * pose.zoom)
            let correction = max(0.20, cos(startDrag.latitude * .pi / 180))
            pose.longitude = startDrag.longitude - event.translation.width * scale / correction
            pose.latitude = min(89, max(-89, startDrag.latitude + event.translation.height * scale))
        }.onEnded { event in
            startDrag = nil
            guard !reduceMotion, startZoom == nil else { return }
            let scale = 0.16 * 180 / CGFloat.pi / max(1, radius * pose.zoom)
            let correction = max(0.20, cos(pose.latitude * .pi / 180))
            let shift = min(145, max(-145, event.velocity.width * scale / correction))
            let tilt = min(55, max(-55, event.velocity.height * scale))
            if abs(shift) + abs(tilt) > 0.5 {
                show(.init(latitude: min(89, max(-89, pose.latitude + tilt)),
                           longitude: pose.longitude - shift, zoom: pose.zoom), coast: true)
            }
        }
    }

    private var pinch: some Gesture {
        MagnifyGesture().onChanged { event in
            if startZoom == nil {
                stopMoving()
                startZoom = pose.zoom
            }
            pose.zoom = min(24, max(1, (startZoom ?? 1) * event.magnification))
            if pose.zoom < 1.4 && focus != nil {
                withAnimation(cardAnimation) { focus = nil }
            }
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

private struct WorldRenderer: View {
    let scene: GlobeScene
    let size: CGSize
    var pose: GlobePose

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
