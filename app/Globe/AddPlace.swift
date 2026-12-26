import SwiftUI

struct AddPlace: View {
    let save: (Trip, Date) -> Bool
    @Environment(\.dismiss) private var dismiss
    @State private var query = ""
    @State private var choice: Trip?
    @Environment(\.dynamicTypeSize) private var type
    private let history = SampleHistory.shared

    private var available: [Trip] {
        let term = query.trimmingCharacters(in: .whitespacesAndNewlines)
        let visited = Set(history.visits.map(\.visitID))
        let countries = Trip.catalog.sorted { $0.country.localizedStandardCompare($1.country) == .orderedAscending }
        return countries.flatMap { trip in
            trip.cities.compactMap { city -> Trip? in
                guard term.isEmpty || trip.country.localizedStandardContains(term)
                        || city.name.localizedStandardContains(term) else { return nil }
                let stop = trip.focusing(city)
                return visited.contains(stop.visitID) ? nil : stop
            }
        }
    }

    var body: some View {
        NavigationStack {
            Group {
                if history.isPersonal {
                    catalogue
                } else {
                    demo
                }
            }
            .navigationTitle(history.isPersonal ? "Add a place" : "Sample trips")
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .cancellationAction) {
                    Button("Cancel") { dismiss() }
                }
            }
            .navigationDestination(item: $choice) { trip in
                VisitTicket(trip: trip, save: save)
            }
        }
        .tint(.white)
        .presentationDragIndicator(.visible)
        #if targetEnvironment(simulator)
        .task {
            if UserDefaults.standard.bool(forKey: "previewPersonal") {
                choice = Trip.catalog.first { $0.id == "JP" }
            }
        }
        #endif
    }

    private var catalogue: some View {
        let matches = available
        let feature = query.isEmpty ? matches.first(where: { $0.id == "JP" }) : nil
        return VStack(spacing: 8) {
            HStack(spacing: 10) {
                Image(systemName: "magnifyingglass").foregroundStyle(.secondary)
                TextField("Find a city or country", text: $query)
                    .autocorrectionDisabled().submitLabel(.search)
                if !query.isEmpty {
                    Button { query = "" } label: {
                        Image(systemName: "xmark.circle.fill").frame(width: 44, height: 44)
                    }
                    .accessibilityLabel("Clear search")
                }
            }
            .frame(minHeight: 50)
            .padding(.horizontal, 15)
            .background(.white.opacity(0.10), in: RoundedRectangle(cornerRadius: 18))
            .padding(.horizontal, 18)
            ScrollView {
                LazyVStack(alignment: .leading, spacing: 0) {
                    if let feature {
                        Button { choice = feature } label: {
                            featureCard(feature)
                        }
                        .buttonStyle(TravelPress()).padding(.vertical, 10)
                    }
                    if query.isEmpty {
                        Text("20 illustrated countries · Choose a city once")
                            .font(.footnote.weight(.medium)).foregroundStyle(.secondary)
                            .padding(.vertical, 10)
                        if history.trips.isEmpty {
                            Button("Explore the sample journal") {
                                history.switchBook()
                                dismiss()
                            }
                            .font(.subheadline.bold())
                            .foregroundStyle(Color(hex: 0xA3DFFF))
                            .frame(minHeight: 44)
                        }
                    }
                    if matches.isEmpty {
                        ContentUnavailableView("No new cities", systemImage: "map",
                            description: Text("Try another name. Cities already in your journal are hidden."))
                    }
                    ForEach(matches.filter { $0.visitID != feature?.visitID }, id: \.visitID) { trip in
                        Button { choice = trip } label: { cityRow(trip) }
                            .buttonStyle(TravelPress())
                        Divider()
                    }
                }
                .padding(.horizontal, 20).padding(.bottom, 24)
            }
            .scrollDismissesKeyboard(.interactively)
        }
        .frame(maxWidth: 650)
        .background(Color(hex: 0x0B1830).ignoresSafeArea())
    }

    private func featureCard(_ trip: Trip) -> some View {
        HStack(spacing: 8) {
            VStack(alignment: .leading, spacing: 5) {
                Text("JAPAN").font(.caption.bold()).tracking(2)
                    .foregroundStyle(Color(hex: 0xFFD3E4))
                Text(trip.city.name).font(.largeTitle.bold()).tracking(-1)
                Label("Add a visit", systemImage: "plus.circle.fill").font(.subheadline.bold())
                    .padding(.top, 7)
            }
            .multilineTextAlignment(.leading)
            Spacer(minLength: 0)
            if !type.isAccessibilitySize {
                Image(trip.artwork).resizable().scaledToFit().frame(width: 100, height: 116)
                    .rotationEffect(.degrees(8))
                    .shadow(color: .black.opacity(0.3), radius: 6, y: 6)
                    .accessibilityHidden(true)
            }
        }
        .padding(.horizontal, 21).padding(.vertical, 15)
        .background(alignment: .trailing) {
            Image("Coast-JP").resizable().scaledToFit().frame(width: 230)
                .opacity(0.19).offset(x: 14, y: 3)
                .accessibilityHidden(true)
        }
        .background(LinearGradient(colors: [Color(hex: 0x164486), Color(hex: 0x584A93)],
                                   startPoint: .leading, endPoint: .trailing))
        .clipShape(RoundedRectangle(cornerRadius: 25))
        .overlay(RoundedRectangle(cornerRadius: 25).strokeBorder(.white.opacity(0.15)))
    }

    private func cityRow(_ trip: Trip) -> some View {
        HStack(spacing: 15) {
            Image(trip.artwork).resizable().scaledToFit().frame(width: 43, height: 48)
                .accessibilityHidden(true)
            VStack(alignment: .leading, spacing: 3) {
                Text(trip.city.name).font(.headline)
                Text(trip.country).font(.subheadline).foregroundStyle(.secondary)
            }
            .multilineTextAlignment(.leading)
            Spacer(minLength: 0)
            Image(systemName: "chevron.right").font(.footnote.bold()).foregroundStyle(.secondary)
        }
        .padding(.vertical, 9)
        .contentShape(Rectangle())
    }

    private var demo: some View {
        List {
            Section {
                Button {
                    query = ""
                    history.switchBook()
                } label: {
                    Label("Add to my journal", systemImage: "book.closed")
                        .font(.headline).frame(minHeight: 44)
                }
                .listRowBackground(Color(hex: 0x1753A2))
            } footer: { Text("Your own visits are saved separately on this device.") }
            Section {
                ForEach(history.suggestions) { trip in
                    Button { _ = save(trip, Date()) } label: { cityRow(trip) }
                        .listRowBackground(Color(hex: 0x192D4F))
                }
                if history.suggestions.isEmpty {
                    Label("All sample cities added", systemImage: "checkmark.circle")
                }
            } header: { Text("Try a city for this session") }
        }
        .scrollContentBackground(.hidden)
        .background(Color(hex: 0x0B1830))
    }
}

private struct VisitTicket: View {
    let trip: Trip
    let save: (Trip, Date) -> Bool
    @State private var date = Date()
    @State private var saving = false
    @State private var saveError: String?
    @Environment(\.dynamicTypeSize) private var type
    @Environment(\.accessibilityReduceMotion) private var reduced
    @State private var raised = false

    private var explanation: String {
        if !Trip.samples.contains(where: { $0.id == trip.id }) {
            return "Your first visit to \(trip.country) comes with a passport sticker."
        }
        if SampleHistory.shared.pending.contains(where: { $0.id == trip.id }) {
            return "Your \(trip.country) sticker is still waiting in Passport."
        }
        return "This adds \(trip.city.name) to your trip history. Your \(trip.country) sticker stays in your passport."
    }
    private let ink = Color(hex: 0x112B50)

    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 24) {
                ticket
                Text(explanation)
                    .foregroundStyle(Color(hex: 0xBDCEE4))
                    .font(.subheadline)
                    .fixedSize(horizontal: false, vertical: true)
                Button {
                    guard !saving else { return }
                    saving = true
                    if !save(trip, date) {
                        saving = false
                        saveError = SampleHistory.shared.problem ?? "This city is already in your journal."
                        SampleHistory.shared.problem = nil
                    }
                } label: {
                    Label("Save visit", systemImage: "checkmark").font(.headline)
                        .foregroundStyle(ink)
                        .padding(.vertical, 14).frame(maxWidth: .infinity, minHeight: 55)
                        .background(.white, in: Capsule())
                }
                .disabled(saving)
                .buttonStyle(TravelPress())
            }
            .padding(22).frame(maxWidth: 550)
            .frame(maxWidth: .infinity)
        }
        .background(LinearGradient(colors: [Color(hex: 0x15396D), Color(hex: 0x070E1E)],
                                   startPoint: .top, endPoint: .bottom).ignoresSafeArea())
        .alert("Couldn’t save visit", isPresented: Binding(
            get: { saveError != nil }, set: { if !$0 { saveError = nil } }
        )) { Button("OK") { saveError = nil } }
        message: { Text(saveError ?? "") }
        .navigationTitle("Your visit").navigationBarTitleDisplayMode(.inline)
        .onAppear {
            withAnimation(reduced ? nil : .spring(duration: 0.48, bounce: 0.15)) { raised = true }
        }
    }

    private var ticket: some View {
        VStack(spacing: 0) {
            HStack {
                Text("TRAVEL JOURNAL").tracking(1.6)
                Spacer()
                Text(trip.id).tracking(2)
            }
            .font(.caption.bold()).foregroundStyle(Color(hex: 0x3B5980))
            .padding(.top, 22).padding(.horizontal, 22)
            VStack(spacing: 6) {
                VinylPrint(artwork: trip.artwork, finish: VinylFinish.collection.resolved(for: trip.id),
                           light: raised ? 0.64 : 0.14)
                    .frame(width: 142, height: 142 * VinylCut(trip.id).aspect)
                    .rotationEffect(.degrees(reduced ? 0 : (raised ? -6 : -15)))
                    .scaleEffect(reduced || raised ? 1 : 0.8)
                    .shadow(color: .black.opacity(0.24), radius: 4, y: 6)
                    .padding(.vertical, 12)
                    .accessibilityHidden(true)
                Text(trip.city.name).font(.largeTitle.bold()).fontDesign(.serif)
                    .multilineTextAlignment(.center)
                Text(trip.country).font(.headline)
            }.padding(.horizontal, 12)
            TicketSeam().stroke(ink.opacity(0.32), style: StrokeStyle(lineWidth: 1, dash: [4, 4]))
                .frame(height: 16).padding(.vertical, 10)
            let layout = type.isAccessibilitySize ? AnyLayout(VStackLayout(spacing: 6)) : AnyLayout(HStackLayout())
            layout {
                Text("Visit date").font(.headline)
                if !type.isAccessibilitySize { Spacer(minLength: 0) }
                DatePicker("Visit date", selection: $date, in: ...Date(), displayedComponents: .date)
                    .datePickerStyle(.compact).labelsHidden()
                    .environment(\.colorScheme, .light)
                    .tint(Color(hex: 0x9E3D2E))
                    .frame(minHeight: 44)
            }
            .padding(.horizontal, 22).padding(.bottom, 16)
        }
        .foregroundStyle(ink)
        .background {
            RoundedRectangle(cornerRadius: 23).fill(Color(hex: 0xFFF8E9))
                .shadow(color: .black.opacity(0.21), radius: 12, y: 8)
        }
    }
}

private struct TicketSeam: Shape {
    nonisolated func path(in rect: CGRect) -> Path {
        Path { line in
            line.move(to: CGPoint(x: rect.minX, y: rect.midY))
            line.addLine(to: CGPoint(x: rect.maxX, y: rect.midY))
        }
    }
}
