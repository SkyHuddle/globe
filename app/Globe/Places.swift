import SwiftUI

struct TripList: View {
    let show: (Trip) -> Void
    let replay: (Trip) -> Void
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.colorSchemeContrast) private var contrast
    @State private var query = ""
    @State private var searching = false
    @FocusState private var focused: Bool

    private var trips: [Trip] {
        let term = query.trimmingCharacters(in: .whitespacesAndNewlines)
        if term.isEmpty { return Trip.samples }
        return Trip.samples.compactMap { trip in
            if trip.country.localizedStandardContains(term) { return trip }
            guard let city = trip.cities.first(where: { $0.name.localizedStandardContains(term) }) else { return nil }
            return trip.focusing(city)
        }
    }

    var body: some View {
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 13) {
                HStack {
                    Text("Places").font(.largeTitle.bold()).tracking(-1)
                    Spacer()
                    Button {
                        withAnimation(reduceMotion ? nil : .snappy) {
                            searching.toggle()
                            if !searching { query = "" }
                        }
                        focused = searching
                    } label: {
                        Image(systemName: searching ? "xmark" : "magnifyingglass")
                            .font(.headline).frame(width: 44, height: 44)
                    }
                    .glassEffect(.regular, in: Circle())
                    .accessibilityLabel(searching ? "Close search" : "Search places")
                }
                if searching {
                    TextField("Find a country or city", text: $query)
                        .autocorrectionDisabled().focused($focused)
                        .padding(14).background(.white.opacity(0.12), in: Capsule())
                } else {
                    let count = Trip.samples.reduce(0) { $0 + $1.cities.count }
                    Text("\(Trip.samples.count) countries  ·  \(count) cities")
                        .font(.subheadline.weight(.medium)).foregroundStyle(.secondary)
                        .contentTransition(.numericText())
                        .padding(.bottom, 6)
                }
                if trips.isEmpty {
                    ContentUnavailableView.search(text: query)
                }
                ForEach(trips) { trip in
                    TripRow(trip: trip, show: { show(trip) }, replay: { replay(trip) })
                }
                Text("Blue Marble: Next Generation by Reto Stöckli, NASA Earth Observatory\nBoundaries by Natural Earth")
                    .font(.footnote).foregroundStyle(.secondary).padding(.vertical)
            }
            .frame(maxWidth: 620)
            .padding(.horizontal, 18).padding(.top, 16)
            .frame(maxWidth: .infinity)
        }
        .scrollDismissesKeyboard(.interactively)
        .background {
            LinearGradient(colors: [Color(hex: contrast == .increased ? 0x070E1E : 0x11294F),
                                    Color(hex: 0x070E1E)],
                           startPoint: .top, endPoint: .center).ignoresSafeArea()
        }
    }
}

private struct TripRow: View {
    let trip: Trip
    let show: () -> Void
    let replay: () -> Void
    @Environment(\.dynamicTypeSize) private var typeSize
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    var body: some View {
        HStack(spacing: 4) {
            Button(action: show) {
                HStack(spacing: 12) {
                    if !typeSize.isAccessibilitySize {
                        Image(trip.artwork).resizable().scaledToFit()
                            .frame(width: 70, height: 74)
                            .rotationEffect(.degrees(-5))
                            .shadow(color: .black.opacity(0.38), radius: 3, y: 4)
                            .accessibilityHidden(true)
                    }
                    VStack(alignment: .leading, spacing: 6) {
                        Text(trip.country)
                            .font(.title2.bold()).tracking(-0.65)
                        let count = trip.cities.count
                        Text("\(count == 1 ? "1 city" : "\(count) cities")  ·  \(trip.dateLabel)")
                            .font(.subheadline).foregroundStyle(.secondary)
                    }
                    .frame(maxWidth: .infinity, alignment: .leading)
                }
                .contentShape(Rectangle())
            }
            .accessibilityHint("Show \(trip.city.name) on the globe")
            Button(action: replay) {
                Image(systemName: "airplane")
                    .font(.headline).rotationEffect(.degrees(-35))
                    .frame(width: 44, height: 44)
                    .background(.white.opacity(0.1), in: Circle())
            }
            .accessibilityLabel("Night Flight to \(trip.city.name)")
        }
        .buttonStyle(.plain)
        .padding(.horizontal, 14).padding(.vertical, 11)
        .background(Color(hex: 0x152644), in: RoundedRectangle(cornerRadius: 26))
        .overlay { RoundedRectangle(cornerRadius: 26).strokeBorder(.white.opacity(0.19)) }
        .scrollTransition { [reduceMotion] content, phase in
            content.scaleEffect(reduceMotion || phase.isIdentity ? 1 : 0.96)
        }
    }
}

struct AddSamplePlace: View {
    let select: (Trip) -> Void
    @Environment(\.dismiss) private var dismiss

    var body: some View {
        NavigationStack {
            List {
                Section {
                    ForEach(SampleHistory.shared.suggestions) { trip in
                        Button { select(trip) } label: {
                            HStack(spacing: 14) {
                                Image(trip.artwork).resizable().scaledToFit()
                                    .frame(width: 52, height: 55)
                                    .accessibilityHidden(true)
                                VStack(alignment: .leading, spacing: 4) {
                                    Text(trip.city.name).font(.headline)
                                    Text(trip.country).font(.subheadline).foregroundStyle(.secondary)
                                }
                                Spacer()
                                Image(systemName: "plus.circle.fill").font(.title2)
                            }
                        }
                        .listRowBackground(Color(hex: 0x192D4F))
                    }
                } header: {
                    Text("Add to a sample trip for this session")
                }
                if SampleHistory.shared.suggestions.isEmpty {
                    Label("All sample cities added", systemImage: "checkmark.circle")
                }
            }
            .navigationTitle("Add a place")
            .scrollContentBackground(.hidden)
            .background(Color(hex: 0x0B1830))
            .toolbar {
                ToolbarItem(placement: .cancellationAction) {
                    Button("Cancel") { dismiss() }
                }
            }
        }
        .presentationDetents([.medium, .large])
        .presentationDragIndicator(.visible)
    }
}
