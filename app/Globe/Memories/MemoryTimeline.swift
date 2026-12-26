import SwiftUI

/// The journal reads newest first. Playback always reads the same visits
/// oldest first, including two cities in the same country and year.
struct MemoryTimeline: View {
    let years: [MemoryYear]
    let open: (Trip) -> Void
    let play: (MemoryYear) -> Void
    let recap: (MemoryYear) -> Void
    @Environment(\.dynamicTypeSize) private var type

    var body: some View {
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 24) {
                Text("Timeline")
                    .font(.largeTitle.bold()).accessibilityAddTraits(.isHeader)
                ForEach(years.reversed()) { year in
                    VStack(spacing: 10) {
                        yearHeader(year)
                        ForEach(year.visits.reversed(), id: \.visitID) { trip in
                            row(trip, last: trip.visitID == year.visits.first?.visitID)
                        }
                    }
                }
            }
            .padding(.horizontal, 22)
            .padding(.bottom, 30)
        }
    }

    private func yearHeader(_ year: MemoryYear) -> some View {
        HStack(spacing: 14) {
            Button { recap(year) } label: {
                VStack(alignment: .leading, spacing: 3) {
                    HStack {
                        Text(String(year.year)).font(.title.bold())
                        Image(systemName: "chevron.right").font(.caption.bold())
                    }
                    Text(year.totals).foregroundStyle(Color(hex: 0xBCDAF8)).font(.subheadline)
                }
                .frame(maxWidth: .infinity, minHeight: 48, alignment: .leading)
                .contentShape(Rectangle())
            }
            .accessibilityLabel("\(String(year.year)) recap, \(year.totals)")
            .accessibilityAddTraits(.isHeader)
            Button { play(year) } label: {
                Image(systemName: "play.fill")
                    .frame(minWidth: 46, minHeight: 46)
                    .glassEffect(.regular.interactive(), in: Circle())
            }
            .accessibilityLabel("Play \(String(year.year))")
        }
        .buttonStyle(.plain)
    }

    private func row(_ visit: Trip, last: Bool) -> some View {
        Button { open(visit) } label: {
            HStack(spacing: 14) {
                Image(visit.artwork)
                    .resizable().scaledToFit().frame(width: 50, height: 50)
                    .accessibilityHidden(true)
                    .background(alignment: .bottom) {
                        if !last {
                            Rectangle().fill(Color(hex: 0x6590BD))
                                .frame(width: 1, height: 18)
                                .offset(y: 21)
                        }
                    }
                VStack(alignment: .leading, spacing: 4) {
                    Text(visit.city.name).font(.headline)
                    Text("\(visit.country) · \(visit.stampLabel)")
                        .font(.subheadline).foregroundStyle(Color(hex: 0xC1D8F4))
                }
                .fixedSize(horizontal: false, vertical: true)
                Spacer(minLength: 0)
                if !type.isAccessibilitySize {
                    Image(systemName: "chevron.right").font(.caption.bold()).foregroundStyle(.secondary)
                }
            }
            .frame(minHeight: 60)
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .accessibilityLabel("\(visit.city.name), \(visit.country), \(visit.stampLabel)")
        .accessibilityHint("Opens this memory")
    }
}

/// The final frame stays until the traveller chooses where to go next.
/// Deduplicate only the illustrated countries. City visits remain distinct.
struct YearRecap: View {
    let year: MemoryYear
    let personal: Bool
    let play: () -> Void
    let open: (Trip) -> Void
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.dynamicTypeSize) private var type
    @State private var revealed = false

    var body: some View {
        GeometryReader { geometry in
            ScrollView {
                VStack(spacing: 22) {
                    Text(personal ? "YOUR YEAR" : "SAMPLE YEAR")
                        .font(.caption.bold()).tracking(2)
                        .foregroundStyle(Color(hex: 0xACDDFF))
                    Text(String(year.year))
                        .font(.system(size: 88, weight: .bold, design: .rounded))
                        .tracking(-4).lineLimit(1).minimumScaleFactor(0.55)
                        .accessibilityAddTraits(.isHeader)
                    Text(year.totals).font(.title3.bold()).multilineTextAlignment(.center)
                    stickerCollection
                    Button(action: play) {
                        Label("Play \(String(year.year))", systemImage: "play.fill")
                            .font(.headline).frame(maxWidth: .infinity, minHeight: 48)
                    }
                    .buttonStyle(.glassProminent)
                    .tint(Color(hex: 0x236BB8))
                    Text("Choose a country to revisit its first stop this year.")
                        .font(.footnote).foregroundStyle(Color(hex: 0xC1D8F4))
                        .multilineTextAlignment(.center)
                }
                .padding(24)
                .frame(maxWidth: 520)
                .frame(maxWidth: .infinity, minHeight: geometry.size.height)
            }
        }
        .background(RadialGradient(colors: [Color(hex: 0x1B477A), .clear],
                                   center: .center, startRadius: 0, endRadius: 350))
        .onAppear { revealed = true }
    }

    private var stickerCollection: some View {
        let count = year.countryCount
        let columns = type.isAccessibilitySize ? 1 : min(count, count <= 4 ? 2 : count <= 9 ? 3 : 4)
        return LazyVGrid(columns: Array(repeating: GridItem(.flexible(), spacing: 8), count: max(1, columns)), spacing: 14) {
            ForEach(Array(year.countries.enumerated()), id: \.element.id) { index, trip in
                Button { open(trip) } label: {
                    Image(trip.artwork)
                        .resizable().scaledToFit()
                        .frame(maxHeight: count == 1 ? 200 : 130)
                        .rotationEffect(.degrees(index.isMultiple(of: 2) ? -5 : 5))
                        .shadow(color: .black.opacity(0.3), radius: 9, y: 6)
                        .frame(maxWidth: .infinity, minHeight: 44)
                        .contentShape(Rectangle())
                }
                .buttonStyle(.plain)
                .accessibilityLabel("\(trip.country), \(trip.city.name), \(trip.stampLabel)")
                .opacity(reduceMotion || revealed ? 1 : 0)
                .scaleEffect(reduceMotion || revealed ? 1 : 0.86)
                .animation(reduceMotion ? nil : .easeOut(duration: 0.38).delay(Double(index) * 0.05),
                           value: revealed)
            }
        }
        .padding(.vertical, 12)
    }
}
