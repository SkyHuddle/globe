import Foundation
import Observation

nonisolated struct City: Decodable, Hashable, Identifiable {
    let name: String
    let latitude: Double
    let longitude: Double
    let region: String?

    var id: String { name }

    init(_ name: String, _ latitude: Double, _ longitude: Double, region: String? = nil) {
        self.name = name
        self.latitude = latitude
        self.longitude = longitude
        self.region = region
    }
}

nonisolated struct Trip: Decodable, Hashable, Identifiable {
    let id: String
    let country: String
    let year: Int
    let month: Int
    var cities: [City]

    private static let months: [String] = DateFormatter().monthSymbols
    var dateLabel: String { "\(Self.months[month - 1]) \(year)" }
    var city: City { cities[0] }
    var artwork: String { "Vinyl-" + id }

    func focusing(_ city: City) -> Trip {
        var result = self
        result.cities = [city] + cities.filter { $0 != city }
        return result
    }

    @MainActor static var cityCount: Int { SampleHistory.shared.cityCount }
    @MainActor static var stateCount: Int { SampleHistory.shared.stateCodes.count }
    @MainActor static var samples: [Trip] { SampleHistory.shared.trips }
}

// A deliberately ephemeral itinerary. These are illustrations, not user records.
@Observable
final class SampleHistory {
    static let shared = SampleHistory()
    private(set) var trips: [Trip]
    private(set) var cityCount: Int
    private(set) var stateCodes: Set<String>

    private init() {
        guard let url = Bundle.main.url(forResource: "Trips", withExtension: "json"),
              let data = try? Data(contentsOf: url),
              let samples = try? JSONDecoder().decode([Trip].self, from: data),
              samples.allSatisfy({ !$0.cities.isEmpty && (1...12).contains($0.month) }) else {
            preconditionFailure("Missing or invalid sample itinerary")
        }
        trips = samples
        let cities = samples.flatMap(\.cities)
        cityCount = cities.count
        stateCodes = Set(cities.compactMap(\.region)).subtracting(["US-DC"])
    }

    // Expand the existing sample trips without suggesting that a new
    // country has been unlocked. The map and yearly memories read this list.
    private let options = [
        ("PT", City("Braga", 41.55, -8.42)),
        ("JP", City("Yokosuka", 35.28, 139.67)),
        ("AU", City("Melbourne", -37.81, 144.96)),
        ("FR", City("Avignon", 43.95, 4.81)),
        ("US", City("Honolulu", 21.31, -157.86, region: "US-HI")),
        ("ES", City("Córdoba", 37.89, -4.77))
    ]

    var suggestions: [Trip] {
        options.compactMap { code, city in
            guard let trip = trips.first(where: { $0.id == code }),
                  !trip.cities.contains(city) else { return nil }
            return trip.focusing(city)
        }
    }

    func append(_ suggestion: Trip) {
        guard let index = trips.firstIndex(where: { $0.id == suggestion.id }),
              !trips[index].cities.contains(suggestion.city) else { return }
        trips[index].cities.append(suggestion.city)
        cityCount += 1
        if let state = suggestion.city.region, state != "US-DC" { stateCodes.insert(state) }
    }
}
