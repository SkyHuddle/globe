import SwiftUI

struct TripList: View {
    let show: (Trip) -> Void
    let replay: (Trip) -> Void
    let addPlace: () -> Void
    let timeline: () -> Void
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.colorSchemeContrast) private var contrast
    @State private var query = ""
    @State private var searching = false
    @State private var oldestFirst = false
    @State private var expanded: String?
    @FocusState private var focused: Bool

    private var term: String { query.trimmingCharacters(in: .whitespacesAndNewlines) }

    var body: some View {
        VStack(spacing: 0) {
            if searching {
                HStack(spacing: 10) {
                    HStack(spacing: 10) {
                        Image(systemName: "magnifyingglass").foregroundStyle(.secondary)
                        TextField("Country or city", text: $query)
                            .autocorrectionDisabled().focused($focused)
                            .submitLabel(.search)
                        if !query.isEmpty {
                            Button { query = "" } label: {
                                Image(systemName: "xmark.circle.fill").frame(width: 44, height: 44)
                            }
                            .accessibilityLabel("Clear search")
                        }
                    }
                    .padding(.leading, 14)
                    .frame(minHeight: 48)
                    .background(.white.opacity(0.12), in: Capsule())
                    Button("Cancel") {
                        focused = false
                        withAnimation(response) { searching = false; query = "" }
                    }
                    .frame(minHeight: 44)
                }
                .padding(.horizontal, 18).padding(.vertical, 10)
                .frame(maxWidth: 660)
                .transition(.opacity)
                .onAppear { focused = true }
            }
            ScrollView {
                LazyVStack(alignment: .leading, spacing: 10) {
                    if !searching {
                        header
                        journalControls
                    }
                    if Trip.samples.isEmpty {
                        ContentUnavailableView {
                            Label("Your first city", systemImage: "mappin.and.ellipse")
                        } description: {
                            Text("Add a visit to start your map and collect a sticker.")
                        } actions: {
                            Button("Add a place", action: addPlace).buttonStyle(.borderedProminent).tint(.blue)
                            Button("Explore sample trips") { SampleHistory.shared.switchBook() }.frame(minHeight: 44)
                        }
                        .padding(.vertical, 30)
                    } else if term.isEmpty {
                        index
                    } else {
                        searchResults
                    }
                    Text("Blue Marble: Next Generation by Reto Stöckli, NASA Earth Observatory\nBoundaries by Natural Earth")
                        .font(.footnote).foregroundStyle(.secondary).padding(.vertical)
                }
                .frame(maxWidth: 620)
                .padding(.horizontal, 18).padding(.top, 10)
                .frame(maxWidth: .infinity)
            }
            .scrollDismissesKeyboard(.interactively)
            .id(searching)
        }
        .background {
            LinearGradient(colors: [Color(hex: contrast == .increased ? 0x070E1E : 0x122D56),
                                    Color(hex: 0x070E1E)],
                           startPoint: .top, endPoint: .center).ignoresSafeArea()
        }
    }

    private var response: Animation? { reduceMotion ? nil : .snappy(duration: 0.32) }

    @ViewBuilder private var journalControls: some View {
        if !Trip.samples.isEmpty {
            HStack {
                Button(action: timeline) {
                    Label("Timeline", systemImage: "calendar")
                        .padding(.horizontal, 14).frame(minHeight: 44)
                        .background(.white.opacity(0.13), in: Capsule())
                }.buttonStyle(TravelPress())
                Spacer()
                Menu {
                    Button(SampleHistory.shared.isPersonal ? "Explore sample trips" : "My journal",
                           systemImage: "book") { SampleHistory.shared.switchBook() }
                } label: {
                    HStack(spacing: 5) {
                        Text(SampleHistory.shared.isPersonal ? "My journal" : "Sample trips")
                        Image(systemName: "chevron.down").font(.caption)
                    }
                    .foregroundStyle(Color(hex: 0xB8DDF8))
                    .frame(minHeight: 44)
                }
            }
            .font(.subheadline.bold())
        }
    }

    private var header: some View {
        HStack(alignment: .top, spacing: 8) {
            VStack(alignment: .leading, spacing: 5) {
                Text("Places").font(.largeTitle.bold()).tracking(-1)
                    .accessibilityAddTraits(.isHeader)
                let countries = Trip.samples.count == 1 ? "1 country" : "\(Trip.samples.count) countries"
                let cities = Trip.cityCount == 1 ? "1 city" : "\(Trip.cityCount) cities"
                Text("\(countries)  ·  \(cities)")
                    .font(.subheadline.weight(.medium))
                    .foregroundStyle(.secondary)
                    .contentTransition(.numericText())
            }
            Spacer(minLength: 0)
            GlassEffectContainer(spacing: 8) {
                HStack(spacing: 10) {
                    Button {
                        withAnimation(response) { searching = true }
                    } label: {
                        Image(systemName: "magnifyingglass").frame(width: 44, height: 44)
                    }
                    .glassEffect(.regular.interactive(), in: Circle())
                    .accessibilityLabel("Search places")
                    Menu {
                        Picker("Sort by date", selection: $oldestFirst) {
                            Text("Latest first").tag(false)
                            Text("Oldest first").tag(true)
                        }
                    } label: {
                        Image(systemName: "arrow.up.arrow.down").frame(width: 44, height: 44)
                    }
                    .glassEffect(.regular.interactive(), in: Circle())
                    .accessibilityLabel("Sort trips")
                    .accessibilityValue(oldestFirst ? "Oldest first" : "Latest first")
                }
                .font(.headline).dynamicTypeSize(...DynamicTypeSize.xxxLarge)
            }
        }
        .padding(.top, 6)
    }

    @ViewBuilder private var index: some View {
        let visitsByYear = Dictionary(grouping: Trip.visits, by: \.year)
        let groups = SampleHistory.shared.isPersonal
            ? visitsByYear.mapValues { Journal.countries(in: $0) } : visitsByYear
        let years = groups.keys.sorted { oldestFirst ? $0 < $1 : $0 > $1 }
        ForEach(years, id: \.self) { year in
            let visits = groups[year] ?? []
            HStack(alignment: .firstTextBaseline) {
                Text(String(year)).font(.title3.bold())
                Spacer()
                Text(visits.count == 1 ? "1 country" : "\(visits.count) countries")
                    .font(.subheadline).foregroundStyle(.secondary)
            }
            .accessibilityElement(children: .combine)
            .accessibilityAddTraits(.isHeader)
            .padding(.top, 10)
            ForEach(oldestFirst ? Array(visits.reversed()) : visits) { trip in
                TripRow(trip: trip, expanded: expanded == "\(year)-" + trip.id,
                        toggle: {
                            let key = "\(year)-" + trip.id
                            withAnimation(response) { expanded = expanded == key ? nil : key }
                        }, show: show, replay: replay)
            }
        }
    }

    @ViewBuilder private var searchResults: some View {
        let ordered = oldestFirst ? Array(Trip.samples.reversed()) : Trip.samples
        let matches = ordered.filter { trip in
            trip.country.localizedStandardContains(term)
                || trip.cities.contains { $0.name.localizedStandardContains(term) }
        }
        if matches.isEmpty {
            ContentUnavailableView.search(text: term)
        }
        ForEach(matches) { trip in
            Text(trip.country).font(.headline).padding(.top, 10)
                .accessibilityAddTraits(.isHeader)
            let cities = trip.country.localizedStandardContains(term)
                ? trip.cities : trip.cities.filter { $0.name.localizedStandardContains(term) }
            ForEach(cities) { city in
                CityLine(trip: trip, city: city, show: show, replay: replay)
                    .padding(.horizontal, 10)
                    .background(Color(hex: 0x152A48), in: RoundedRectangle(cornerRadius: 18))
            }
        }
    }
}

private struct TripRow: View {
    let trip: Trip
    let expanded: Bool
    let toggle: () -> Void
    let show: (Trip) -> Void
    let replay: (Trip) -> Void
    @Environment(\.dynamicTypeSize) private var typeSize
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.colorSchemeContrast) private var contrast

    var body: some View {
        VStack(spacing: 0) {
            Button(action: toggle) {
                HStack(spacing: 12) {
                    if !typeSize.isAccessibilitySize {
                        Image(trip.artwork).resizable().scaledToFit()
                            .frame(width: 64, height: 70)
                            .rotationEffect(.degrees(expanded && !reduceMotion ? 0 : -5))
                            .shadow(color: .black.opacity(0.34), radius: 3, y: 4)
                            .accessibilityHidden(true)
                    }
                    VStack(alignment: .leading, spacing: 5) {
                        HStack(spacing: 7) {
                            Text(trip.country).font(.title3.bold()).tracking(-0.5)
                                .fixedSize(horizontal: false, vertical: true)
                            Image(systemName: "chevron.down")
                                .font(.caption.bold()).foregroundStyle(.secondary)
                                .rotationEffect(.degrees(expanded ? 180 : 0))
                        }
                        let count = trip.cities.count
                        Text("\(count == 1 ? "1 city" : "\(count) cities")  ·  \(trip.dateLabel)")
                            .font(.subheadline).foregroundStyle(.white.opacity(0.86))
                            .fixedSize(horizontal: false, vertical: true)
                    }
                    .frame(maxWidth: .infinity, alignment: .leading)
                    if typeSize <= .large {
                        Image("Coast-" + trip.id).resizable().scaledToFit()
                            .frame(width: 65, height: 66)
                            .shadow(color: .black.opacity(0.22), radius: 2, y: 2)
                            .accessibilityHidden(true)
                    }
                }
                .padding(.horizontal, 14).padding(.vertical, 9)
                .contentShape(Rectangle())
            }
            .accessibilityValue(expanded ? "Expanded" : "Collapsed")
            .accessibilityHint(expanded ? "Hide cities" : "Show cities and trip replays")
            .sensoryFeedback(.selection, trigger: expanded) { _, newValue in newValue }
            if expanded {
                VStack(spacing: 0) {
                    ForEach(trip.cities) { city in
                        Divider()
                        CityLine(trip: trip, city: city, show: show, replay: replay)
                    }
                }
                .padding(.horizontal, 14).padding(.bottom, 6)
                .transition(.opacity)
            }
        }
        .buttonStyle(TravelPress())
        .background {
            LinearGradient(colors: [Color(hex: 0x102C53),
                                    Color(hex: contrast == .increased ? 0x123154 : 0x144581)],
                           startPoint: .leading, endPoint: .trailing)
        }
        .clipShape(RoundedRectangle(cornerRadius: 24))
        .overlay { RoundedRectangle(cornerRadius: 24).strokeBorder(.white.opacity(0.16)) }
        .scrollTransition { [reduceMotion, expanded] content, phase in
            content.scaleEffect(reduceMotion || expanded || phase.isIdentity ? 1 : 0.975)
        }
    }
}

private struct CityLine: View {
    let trip: Trip
    let city: City
    @State private var confirmRemoval = false
    @State private var showingPhoto = false
    let show: (Trip) -> Void
    let replay: (Trip) -> Void

    var body: some View {
        HStack(spacing: 8) {
            Button { show(trip.focusing(city)) } label: {
                HStack(spacing: 10) {
                    Image(systemName: "mappin.and.ellipse").foregroundStyle(Color(hex: 0x9DDAFF))
                    VStack(alignment: .leading, spacing: 2) {
                        Text(city.name).font(.body.weight(.medium)).multilineTextAlignment(.leading)
                        if city.visited != nil {
                            Text(trip.focusing(city).stampLabel).font(.caption).foregroundStyle(.secondary)
                        }
                    }
                }
                .frame(maxWidth: .infinity, minHeight: 48, alignment: .leading)
                .contentShape(Rectangle())
            }
            .accessibilityLabel("Show \(city.name) on the globe")
            .accessibilityValue(trip.focusing(city).stampLabel)
            if city.visited != nil {
                Menu {
                    if SampleHistory.shared.canUsePhotos {
                        Button("Visit photo", systemImage: "photo") { showingPhoto = true }
                    }
                    Button("View memory", systemImage: "play.circle") { replay(trip.focusing(city)) }
                    Button("Remove city", systemImage: "trash", role: .destructive) { confirmRemoval = true }
                } label: {
                    Image(systemName: "ellipsis").frame(width: 44, height: 44)
                }
                .accessibilityLabel("Options for \(city.name)")
                .sheet(isPresented: $showingPhoto) {
                    VisitPhotoEditor(visit: trip.focusing(city))
                }
                .confirmationDialog("Remove \(city.name) and its saved photo from this journal?",
                                    isPresented: $confirmRemoval, titleVisibility: .visible) {
                    Button("Remove city", role: .destructive) {
                        _ = SampleHistory.shared.remove(trip.focusing(city))
                    }
                } message: {
                    Text("Removing the last city in a country also removes its sticker.")
                }
            }
            Button { replay(trip.focusing(city)) } label: {
                Image(systemName: "airplane")
                    .font(.headline).rotationEffect(.degrees(-35))
                    .frame(width: 44, height: 44)
                    .background(.white.opacity(0.11), in: Circle())
            }
            .accessibilityLabel("Night Flight to \(city.name)")
        }
        .padding(.vertical, 4)
        .buttonStyle(TravelPress())
    }
}
