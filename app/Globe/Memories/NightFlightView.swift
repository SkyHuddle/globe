import SwiftUI

struct NightFlightView: View {
    @Environment(\.dismiss) private var dismiss
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @State private var current: Trip
    @State private var playing = false
    @State private var take = 0

    init(trip: Trip) {
        _current = State(initialValue: trip)
    }

    private var years: [Int] {
        Set(Trip.samples.map(\.year)).sorted()
    }

    private var memories: [Trip] {
        Trip.samples.filter { $0.year == current.year }.reversed()
    }

    private func select(_ next: Trip) {
        playing = false
        show(next)
    }

    private func show(_ next: Trip) {
        withAnimation(reduceMotion ? nil : .easeInOut(duration: 0.4)) {
            current = next
            take += 1
        }
    }

    private func step(_ increment: Int) {
        // The list is newest first. Step across year boundaries too.
        let trips = Trip.samples
        guard let index = trips.firstIndex(where: { $0.id == current.id }) else { return }
        select(trips[(index - increment + trips.count) % trips.count])
    }

    var body: some View {
        GeometryReader { geometry in
            if geometry.size.width > geometry.size.height {
                HStack(spacing: 0) {
                    VStack(spacing: 14) {
                        heading
                        controls
                    }
                    .frame(width: geometry.size.width * 0.46)
                    route
                }
            } else {
                VStack(spacing: 0) {
                    heading
                    route
                    controls
                }
            }
        }
        .padding(.vertical, 8)
        .background(Color(hex: 0x060E24).ignoresSafeArea())
        .foregroundStyle(.white)
        .task(id: playing) {
            guard playing else { return }
            let itinerary = memories
            do {
                for visit in itinerary {
                    try Task.checkCancellation()
                    show(visit)
                    try await Task.sleep(for: .seconds(3.8))
                }
                playing = false
            } catch { /* Manual navigation or dismissal interrupted playback. */ }
        }
    }

    private var heading: some View {
        VStack(alignment: .leading, spacing: 1) {
            HStack {
                Text("TRIP MEMORY")
                    .font(.caption.bold()).tracking(2)
                    .foregroundStyle(Color(hex: 0xA5DCFF))
                Spacer()
                Button { dismiss() } label: {
                    Image(systemName: "xmark").font(.body.bold())
                        .frame(width: 44, height: 44)
                        .background(.white.opacity(0.10), in: Circle())
                }
                .accessibilityLabel("Close trip memories")
            }
            HStack(spacing: 8) {
                VStack(alignment: .leading, spacing: 7) {
                    Text(current.city.name)
                        .font(.system(.largeTitle, design: .rounded, weight: .heavy))
                        .tracking(-1)
                        .lineLimit(1).minimumScaleFactor(0.52)
                    Text("\(current.country)  ·  \(current.dateLabel)")
                        .font(.subheadline.weight(.medium))
                        .foregroundStyle(Color(hex: 0xC2D6F4))
                        .fixedSize(horizontal: false, vertical: true)
                }
                Spacer(minLength: 0)
                Image(current.artwork)
                    .resizable().scaledToFit()
                    .frame(width: 82, height: 82)
                    .rotationEffect(.degrees(7))
                    .shadow(color: .black.opacity(0.4), radius: 8, y: 5)
                    .accessibilityHidden(true)
            }
            .id(current.id)
        }
        .padding(.horizontal, 22)
    }

    private var route: some View {
        let departure = current.id == "US" ? "PT" : "US"
        let origin = Trip.samples.first { $0.id == departure }?.city ?? current.city
        return MemoryMap(origin: origin, destination: current.city)
            .id(take)
            .contentShape(Rectangle())
            .gesture(DragGesture(minimumDistance: 32).onEnded { value in
                let drag = value.translation
                guard abs(drag.width) > abs(drag.height) else { return }
                step(drag.width < 0 ? 1 : -1)
            })
            .accessibilityElement(children: .ignore)
            .accessibilityLabel("Flight from \(origin.name) to \(current.city.name)")
            .accessibilityAdjustableAction { direction in
                step(direction == .increment ? 1 : -1)
            }
    }

    private var controls: some View {
        VStack(spacing: 13) {
            HStack(spacing: 5) {
                ForEach(memories) { visit in
                    Capsule()
                        .fill(visit.id == current.id ? Color(hex: 0x9FDFFF) : .white.opacity(0.22))
                        .frame(height: 3)
                }
            }
            .accessibilityHidden(true)
            HStack(spacing: 0) {
                ForEach(years, id: \.self) { year in
                    let selected = current.year == year
                    Button {
                        if let next = Trip.samples.first(where: { $0.year == year }) { select(next) }
                    } label: {
                        Text(String(year))
                            .font(.headline.monospacedDigit())
                            .lineLimit(1).minimumScaleFactor(0.7)
                            .foregroundStyle(selected ? .white : Color(hex: 0xACBFDE))
                            .frame(maxWidth: .infinity, minHeight: 44)
                            .background(.white.opacity(selected ? 0.15 : 0), in: Capsule())
                    }
                    .accessibilityAddTraits(selected ? .isSelected : [])
                }
            }
            .padding(4)
            .background(.white.opacity(0.06), in: Capsule())
            HStack(spacing: 12) {
                stepButton(previous: true)
                Button { playing.toggle() } label: {
                    Label(playing ? "Stop" : "Play \(String(current.year))",
                          systemImage: playing ? "stop.fill" : "play.fill")
                        .font(.headline)
                        .lineLimit(1).minimumScaleFactor(0.75)
                        .frame(maxWidth: .infinity, minHeight: 52)
                        .foregroundStyle(Color(hex: 0x081730))
                        .background(Color(hex: 0xBCEAFF), in: Capsule())
                }
                stepButton(previous: false)
            }
        }
        .buttonStyle(.plain)
        .padding(.horizontal, 20)
    }

    private func stepButton(previous: Bool) -> some View {
        Button { step(previous ? -1 : 1) } label: {
            Image(systemName: previous ? "chevron.left" : "chevron.right")
                .font(.headline)
                .frame(width: 52, height: 52)
                .background(.white.opacity(0.1), in: Circle())
        }
        .accessibilityLabel(previous ? "Previous memory" : "Next memory")
    }
}
