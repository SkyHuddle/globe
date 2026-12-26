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

    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.colorSchemeContrast) private var contrast
    @State private var scene: GlobeScene?
    @State private var failure: String?
    @State private var pose = GlobePose()
    @State private var startDrag: GlobePose?
    @State private var startZoom: GlobePose?
    @GestureState private var dragging = false
    @GestureState private var magnifying = false
    @State private var ignoreDrag = false
    @State private var choices: [OrbitPlace] = []
    @State private var arrived = 0
    @State private var previousView: (GlobePose, Trip?)?
    @State private var index = OrbitIndex(trips: [])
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
                Color(hex: 0x070E1E).ignoresSafeArea()
                if let scene {
                    world(scene, size: proxy.size)
                        .allowsHitTesting(!streets).accessibilityHidden(streets)
                    if streets {
                        streetOverlay
                    } else {
                        controls(for: scene, size: proxy.size)
                    }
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
        .sensoryFeedback(.impact(weight: .light), trigger: arrived)
        .onChange(of: Trip.cityCount, initial: true) { index = OrbitIndex(trips: Trip.samples) }
        .confirmationDialog("Choose a city", isPresented: Binding(
            get: { !choices.isEmpty }, set: { if !$0 { choices = [] } }
        ), titleVisibility: .visible) {
            ForEach(choices) { place in
                Button("\(place.city.name), \(place.trip.country)") {
                    showTrip(place.trip.focusing(place.city))
                }
            }
        }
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
                #if targetEnvironment(simulator)
                // Run the same camera and card transitions as a selection
                // from Places, after the initial frame is ready for capture.
                if UserDefaults.standard.bool(forKey: "previewOrbit"),
                   let trip = Trip.samples.first(where: { $0.id == "JP" }) {
                    try await Task.sleep(for: .seconds(4))
                    showTrip(trip, preserveZoom: false)
                    try await Task.sleep(for: .seconds(3))
                    reset()
                }
                #endif
            } catch {
                if !Task.isCancelled { failure = error.localizedDescription }
            }
        }
        .task(id: flight?.began) {
            guard let flight else { return }
            try? await Task.sleep(for: .seconds(flight.duration))
            guard !Task.isCancelled, flight.began == self.flight?.began else { return }
            self.flight = nil
            if !flight.coast && focus != nil { arrived += 1 }
        }
        .onChange(of: site, initial: true) {
            if let site {
                if stress { toggleStress() }
                streets = false
                showTrip(site, preserveZoom: false)
                self.site = nil
            }
        }
        .onChange(of: reduceMotion) {
            if reduceMotion {
                if spinningSince != nil { stopMoving() }
                flight = nil
            }
        }
        .onChange(of: dragging) {
            if !dragging {
                startDrag = nil
                ignoreDrag = false
            }
        }
        .onChange(of: magnifying) {
            if !magnifying { startZoom = nil }
        }
        .onDisappear {
            if flight?.coast == true || spinningSince != nil { stopMoving() }
            flight = nil
            startDrag = nil
            startZoom = nil
            ignoreDrag = false
        }
    }

    private func world(_ scene: GlobeScene, size: CGSize) -> some View {
        TimelineView(.animation(paused: spinningSince == nil && flight == nil)) { timeline in
            let frame = current(at: timeline.date)
            let radius = OrbitLens.radius(size)
            ZStack {
                if contrast != .increased && frame.zoom < 1.45 {
                    RadialGradient(stops: [
                        .init(color: Color(hex: 0x338DF9), location: 0),
                        .init(color: Color(hex: 0x1C4C88), location: 0.29),
                        .init(color: .clear, location: 1)
                    ], center: .center, startRadius: radius * 0.91, endRadius: radius * 1.63)
                    .opacity(min(1, (1.45 - frame.zoom) / 0.4))
                    .allowsHitTesting(false)
                }
                WorldRenderer(scene: scene, size: size, pose: frame)
                    .frame(width: size.width, height: size.height)
                    .accessibilityHidden(true)
                LinearGradient(stops: [
                    .init(color: Color(hex: 0x070E1E), location: 0),
                    .init(color: .clear, location: 0.28),
                    .init(color: .clear, location: 0.7),
                    .init(color: Color(hex: 0x070E1E), location: 1)
                ], startPoint: .top, endPoint: .bottom)
                .opacity(min(1, max(0, (frame.zoom - 1) * 2.3)))
                .allowsHitTesting(false)
                if !stress {
                    OrbitMarkers(index: index, pose: frame, size: size, selected: focus, activate: activate)
                }
            }
        }
        .frame(width: size.width, height: size.height)
        .contentShape(Rectangle())
        .simultaneousGesture(drag(radius: OrbitLens.radius(size)))
        .simultaneousGesture(pinch(size: size))
        .onTapGesture(count: 2, perform: reset)
        .accessibilityAction(named: "Reset view", reset)
    }

    private func controls(for scene: GlobeScene, size: CGSize) -> some View {
        let landscape = size.width > size.height * 1.25
        let compact = landscape || size.height < 550
        let edge = max(115, (size.width - OrbitLens.radius(size) * 2) / 2 - 22)
        return VStack(spacing: compact ? 4 : 8) {
            HStack(alignment: .top, spacing: 8) {
                if let focus {
                    HStack(spacing: 13) {
                        Button(action: reset) {
                            Image(systemName: "chevron.left").frame(width: 26, height: 32)
                        }
                        .buttonStyle(.glass).accessibilityLabel("Back to world")
                        Text(focus.country).font(.title.bold()).lineLimit(1).minimumScaleFactor(0.6)
                        Spacer(minLength: 0)
                    }
                    .transition(.opacity)
                } else {
                    let layout = landscape ? AnyLayout(VStackLayout(spacing: 6)) : AnyLayout(HStackLayout(spacing: 0))
                    layout {
                        count(stress ? scene.regionCount : Trip.samples.count,
                              stress ? "Shapes" : "Countries", compact)
                        if !landscape { Divider().frame(height: compact ? 26 : 42) }
                        count(stress ? scene.stateCount : Trip.stateCount, "US states", compact)
                        if !landscape { Divider().frame(height: compact ? 26 : 42) }
                        count(stress ? scene.pinCount : Trip.cityCount, stress ? "Pins" : "Cities", compact)
                    }
                    .frame(maxWidth: landscape ? edge : .infinity)
                    .transition(.opacity)
                }
                if landscape || focus != nil {
                    Spacer(minLength: 0)
                    mapActions
                }
            }
            if !landscape && focus == nil { mapActions }
            Spacer(minLength: 0)
            if !stress {
                tripCard(focus, compact: compact)
                    .id(focus?.city.name ?? "Australia sticker")
                    .transition(.opacity.combined(with: .scale(scale: reduceMotion ? 1 : 0.96)))
                    .frame(maxWidth: landscape ? max(239, edge) : 450)
                    .frame(maxWidth: .infinity, alignment: landscape ? .trailing : .center)
            }
        }
        .dynamicTypeSize(...(landscape ? DynamicTypeSize.xLarge : .xxxLarge))
        .padding(.horizontal, 18)
        .padding(.top, compact ? 4 : 17)
        .padding(.bottom, compact ? 4 : 19)
    }

    private var mapActions: some View {
        HStack {
            if spinningSince != nil {
                Button("Pause", systemImage: "pause.fill", action: stopMoving)
            } else if pose.zoom > 1.1 && focus == nil {
                Button(action: reset) { Image(systemName: "globe").frame(width: 24, height: 32) }
                    .accessibilityLabel("Show world")
            }
            if focus == nil { Spacer(minLength: 0) }
            globeMenu
        }
        .buttonStyle(.glass)
    }

    private var globeMenu: some View {
        Menu {
            Button("Show world", systemImage: "globe", action: reset)
            Button(spinningSince == nil ? "Spin" : "Pause",
                   systemImage: spinningSince == nil ? "play.fill" : "pause.fill") {
                if spinningSince != nil { stopMoving() }
                else {
                    stopMoving()
                    focus = nil
                    spinningSince = .now
                }
            }
            if let trip = focus ?? Trip.samples.first(where: { $0.id == "PT" }) {
                Button("Night Flight", systemImage: "airplane") { openMemories(trip) }
            }
            Button("See streets in Paris", systemImage: "map") {
                previousView = (current(at: .now), focus)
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
            Image(systemName: "ellipsis").frame(width: 26, height: 32)
        }
        .accessibilityLabel("Globe options")
    }

    private func tripCard(_ trip: Trip?, compact: Bool) -> some View {
        Button {
            if let trip { openMemories(trip) } else { openPassport() }
        } label: {
            HStack(spacing: compact ? 6 : 12) {
                Image(trip?.artwork ?? "Vinyl-AU")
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
                Image(systemName: trip == nil ? "arrow.right" : "play.fill").font(.subheadline.weight(.semibold))
                    .frame(width: compact ? 28 : 38, height: compact ? 28 : 38)
                    .background(.white.opacity(0.1), in: Circle())
            }
            .padding(.vertical, 6)
            .padding(.leading, 9)
            .padding(.trailing, compact ? 8 : 17)
            .background(LinearGradient(colors: [Color(hex: 0x23385A), Color(hex: 0x14233D)],
                                       startPoint: .leading, endPoint: .trailing),
                        in: RoundedRectangle(cornerRadius: 26))
            .overlay(RoundedRectangle(cornerRadius: 26).stroke(.white.opacity(0.22)))
        }
        .buttonStyle(.plain)
        .accessibilityHint(trip == nil ? "Opens Passport" : "Plays this trip in Night Flight")
        .shadow(color: .black.opacity(0.25), radius: 12, y: 6)
    }

    private func count(_ number: Int, _ label: String, _ compact: Bool) -> some View {
        VStack(spacing: 2) {
            Text(number, format: .number)
                .font(compact ? .title2.bold() : .largeTitle.weight(.bold))
                .monospacedDigit()
                .scaleEffect(compact ? 1 : 1.08)
                .contentTransition(.numericText())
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
        failure = nil
        stress.toggle()
    }

    private var cardAnimation: Animation {
        reduceMotion ? .easeOut(duration: 0.15) : .spring(duration: 0.56, bounce: 0.12)
    }

    private func reset() {
        withAnimation(cardAnimation) { focus = nil }
        show(GlobePose())
    }

    private func activate(_ places: [OrbitPlace], selected: Bool) {
        guard let place = places.first else { return }
        stopMoving()
        if places.count == 1 {
            showTrip(place.trip.focusing(place.city))
        } else if selected || pose.zoom >= OrbitLens.maxZoom {
            choices = places
        } else {
            withAnimation(cardAnimation) { focus = nil }
            // Zoom around the tapped tip. It remains in view even for a
            // group spanning the date line or an entire continent.
            let zoom = min(OrbitLens.maxZoom, max(3.1, pose.zoom * 2.6))
            show(.init(latitude: CGFloat(place.city.latitude),
                       longitude: CGFloat(place.city.longitude), zoom: zoom))
        }
    }

    private func showTrip(_ trip: Trip, preserveZoom: Bool = true) {
        withAnimation(cardAnimation) { focus = trip }
        let zoom: CGFloat = switch trip.id {
        case "PT", "NL", "CR", "BS": 11
        case "US", "CA", "AU", "BR": 3.7
        default: 5.4
        }
        show(.init(latitude: CGFloat(trip.city.latitude), longitude: CGFloat(trip.city.longitude),
                   zoom: preserveZoom ? max(zoom, current(at: .now).zoom) : zoom))
        if reduceMotion { arrived += 1 }
    }

    private func show(_ destination: GlobePose, coast: Bool = false) {
        stopMoving()
        var target = destination
        target.longitude += 360 * ((pose.longitude - target.longitude) / 360).rounded()
        if !reduceMotion { flight = OrbitFlight(start: pose, end: target, coast: coast) }
        pose = target
    }

    private func drag(radius: CGFloat) -> some Gesture {
        DragGesture(minimumDistance: 4)
            .updating($dragging) { _, state, _ in state = true }
            .onChanged { event in
                guard !ignoreDrag, startZoom == nil else { return }
                if startDrag == nil {
                    stopMoving()
                    startDrag = pose
                    if focus != nil { withAnimation(cardAnimation) { focus = nil } }
                }
                guard let startDrag else { return }
                let scale = 180 / CGFloat.pi * (OrbitLens.distance - 1) / (OrbitLens.tangent * radius * pose.zoom)
                let correction = max(0.20, cos(startDrag.latitude * .pi / 180))
                pose.longitude = startDrag.longitude - event.translation.width * scale / correction
                pose.latitude = min(89, max(-89, startDrag.latitude + event.translation.height * scale))
            }.onEnded { event in
                guard startDrag != nil else { return }
                startDrag = nil
                guard !reduceMotion, startZoom == nil, !ignoreDrag else { return }
                let scale = 0.155 * 180 / CGFloat.pi * (OrbitLens.distance - 1) / (OrbitLens.tangent * radius * pose.zoom)
                let correction = max(0.20, cos(pose.latitude * .pi / 180))
                let shift = min(145, max(-145, event.velocity.width * scale / correction))
                let tilt = min(55, max(-55, event.velocity.height * scale))
                if abs(shift) + abs(tilt) > 0.5 {
                    show(.init(latitude: min(89, max(-89, pose.latitude + tilt)),
                               longitude: pose.longitude - shift, zoom: pose.zoom), coast: true)
                }
            }
    }

    private func pinch(size: CGSize) -> some Gesture {
        MagnifyGesture()
            .updating($magnifying) { _, state, _ in state = true }
            .onChanged { event in
                if startZoom == nil {
                    stopMoving()
                    startZoom = pose
                    startDrag = nil
                }
                ignoreDrag = dragging
                guard let startZoom else { return }
                pose = OrbitLens.pinch(from: startZoom, scale: event.magnification,
                                       anchor: event.startAnchor, size: size)
                if pose.zoom < 1.7 && focus != nil {
                    withAnimation(cardAnimation) { focus = nil }
                }
            }
            .onEnded { _ in startZoom = nil }
    }

    private var showStreets: Bool { streetReady && flight == nil }

    private var streetOverlay: some View {
        ZStack(alignment: .topLeading) {
            ParisMap(ready: $streetReady, failed: $streetFailed)
                .opacity(showStreets ? 1 : 0.01)
                .animation(reduceMotion ? nil : .easeInOut(duration: 0.4), value: showStreets)
                .allowsHitTesting(showStreets).accessibilityHidden(!showStreets)
            HStack {
                Button("Globe", systemImage: "chevron.left") {
                    withAnimation(reduceMotion ? nil : .easeOut(duration: 0.22)) { streets = false }
                    if let previousView {
                        focus = previousView.1
                        show(previousView.0)
                        self.previousView = nil
                    }
                }
                .buttonStyle(.glass)
                if !showStreets {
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

    static func dismantleUIView(_ view: MKMapView, coordinator: Coordinator) {
        view.delegate = nil
    }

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
