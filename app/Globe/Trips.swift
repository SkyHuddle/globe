import Foundation
import Observation

// Store the calendar day as entered. A timezone change must never move a stamp.
nonisolated struct VisitDay: Codable, Hashable {
    let year: Int
    let month: Int
    let day: Int

    init(_ date: Date) {
        var calendar = Calendar(identifier: .gregorian)
        calendar.timeZone = .current
        let parts = calendar.dateComponents([.year, .month, .day], from: date)
        year = parts.year!
        month = parts.month!
        day = parts.day!
    }
    var isValid: Bool {
        guard (1...9999).contains(year), (1...12).contains(month) else { return false }
        let leap = year.isMultiple(of: 4) && (!year.isMultiple(of: 100) || year.isMultiple(of: 400))
        let lengths = [31, leap ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        return (1...lengths[month - 1]).contains(day)
    }

    var key: Int { (year * 100 + month) * 100 + day }
}

nonisolated struct City: Codable, Hashable, Identifiable {
    let name: String
    let latitude: Double
    let longitude: Double
    let region: String?
    var visited: VisitDay?
    var attachment: UUID?
    var id: String { name }

    init(_ name: String, _ latitude: Double, _ longitude: Double, region: String? = nil) {
        self.name = name
        self.latitude = latitude
        self.longitude = longitude
        self.region = region
    }
}

nonisolated struct Trip: Codable, Hashable, Identifiable {
    let id: String
    let country: String
    var year: Int
    var month: Int
    var cities: [City]

    private static let months: [String] = DateFormatter().monthSymbols
    private static let shortMonths: [String] = DateFormatter().shortMonthSymbols
    var dateLabel: String { "\(Self.months[month - 1]) \(year)" }
    var stampLabel: String {
        let day = city.visited.map { String($0.day) + " " } ?? ""
        return "\(day)\(Self.shortMonths[month - 1]) \(year)"
    }
    var city: City { cities[0] }
    var artwork: String { "Vinyl-" + id }
    var visitID: String { id + "/" + city.name }

    // A fresh visit after deletion must never reopen an orphaned copy.
    // Older journals used the city key and remain readable.
    var photoID: String { city.attachment?.uuidString ?? visitID }

    func focusing(_ city: City) -> Trip {
        var result = self
        result.cities = [city] + cities.filter { $0.id != city.id }
        if let date = city.visited {
            result.year = date.year
            result.month = date.month
        }
        return result
    }

    func recording(on day: VisitDay, attachment: UUID? = nil) -> Trip {
        var stop = city
        stop.visited = day
        stop.attachment = attachment
        return Trip(id: id, country: country, year: day.year, month: day.month, cities: [stop])
    }

    @MainActor static var cityCount: Int { SampleHistory.shared.cityCount }
    @MainActor static var stateCount: Int { SampleHistory.shared.stateCodes.count }
    @MainActor static var samples: [Trip] { SampleHistory.shared.trips }
    @MainActor static var catalog: [Trip] { SampleHistory.shared.catalog }
    @MainActor static var visits: [Trip] { SampleHistory.shared.visits }
}

/// Each entry references a known city. Persist no duplicated coordinates or artwork.
/// Collection order is independent of the visit date, including for backdated trips.
nonisolated struct Journal: Codable, Equatable {
    struct Entry: Codable, Equatable {
        let code: String
        let name: String
        let day: VisitDay
        let attachment: UUID?
    }
    private(set) var entries: [Entry] = []
    private(set) var placed: [String] = []
    private(set) var waiting: [String] = []

    var isValid: Bool {
        let codes = Set(entries.map(\.code))
        let queue = placed + waiting
        let attachments = entries.compactMap(\.attachment)
        return Set(queue) == codes && queue.count == codes.count
            && Set(entries.map { $0.code + "/" + $0.name }).count == entries.count
            && Set(attachments).count == attachments.count
            && entries.allSatisfy { $0.day.isValid }
    }

    static func read(from file: URL, catalog: [Trip]) throws -> Journal {
        let book = try JSONDecoder().decode(Journal.self, from: Data(contentsOf: file))
        guard book.isValid, book.sequence(from: catalog).count == book.entries.count else {
            throw CocoaError(.fileReadCorruptFile)
        }
        return book
    }

    func write(to file: URL) throws {
        guard isValid else { throw CocoaError(.fileWriteUnknown) }
        let directory = file.deletingLastPathComponent()
        try FileManager.default.createDirectory(at: directory, withIntermediateDirectories: true)
        let data = try JSONEncoder().encode(self)
        #if os(iOS)
        try data.write(to: file, options: [.atomic, .completeFileProtection])
        #else
        try data.write(to: file, options: .atomic)
        #endif
    }

    mutating func add(_ choice: Trip, day: VisitDay) -> Bool {
        guard day.isValid, !entries.contains(where: { $0.code == choice.id && $0.name == choice.city.name }) else { return false }
        if !entries.contains(where: { $0.code == choice.id }) { waiting.insert(choice.id, at: 0) }
        entries.insert(Entry(code: choice.id, name: choice.city.name, day: day, attachment: UUID()), at: 0)
        return true
    }

    mutating func place(_ value: Bool, code: String) {
        if value && waiting.contains(code) {
            waiting.removeAll { $0 == code }
            placed.append(code)
        } else if !value && placed.contains(code) {
            placed.removeAll { $0 == code }
            waiting.insert(code, at: 0)
        }
    }

    mutating func remove(_ visit: Trip) {
        entries.removeAll { $0.code == visit.id && $0.name == visit.city.name }
        if !entries.contains(where: { $0.code == visit.id }) {
            waiting.removeAll { $0 == visit.id }
            placed.removeAll { $0 == visit.id }
        }
    }

    func sequence(from catalog: [Trip]) -> [Trip] {
        entries.compactMap { entry -> Trip? in
            guard let country = catalog.first(where: { $0.id == entry.code }),
                  let city = country.cities.first(where: { $0.name == entry.name }) else { return nil }
            return country.focusing(city).recording(on: entry.day, attachment: entry.attachment)
        }.sorted { ($0.city.visited?.key ?? 0) > ($1.city.visited?.key ?? 0) }
    }

    static func countries(in visits: [Trip]) -> [Trip] {
        var results = [Trip]()
        for visit in visits {
            if let i = results.firstIndex(where: { $0.id == visit.id }) {
                results[i].cities.append(visit.city)
            } else { results.append(visit) }
        }
        return results
    }
}

@Observable
final class SampleHistory {
    static let shared = SampleHistory()
    let catalog: [Trip]
    private(set) var trips = [Trip]()
    private(set) var visits = [Trip]()
    private(set) var cityCount = 0
    private(set) var stateCodes = Set<String>()
    private(set) var isPersonal = true
    private(set) var collected = [Trip]()
    private(set) var pending = [Trip]()
    var problem: String?
    private(set) var removed = 0
    private var personal = Journal()
    private var demo: [Trip]
    private var demoPlaced: [String]
    private var demoWaiting = ["AU"]
    private var unavailable = false
    private var preview = false
    var canUsePhotos: Bool { isPersonal && !preview && !unavailable }
    private let file = URL.applicationSupportDirectory.appending(path: "Journal-v1.json")

    private init() {
        guard let url = Bundle.main.url(forResource: "Trips", withExtension: "json"),
              let data = try? Data(contentsOf: url),
              let samples = try? JSONDecoder().decode([Trip].self, from: data),
              samples.allSatisfy({ !$0.cities.isEmpty && (1...12).contains($0.month) }) else {
            preconditionFailure("Missing or invalid offline catalogue")
        }
        catalog = Self.catalogue(from: samples)
        demo = samples
        demoPlaced = ["MX", "IS", "PT", "PE", "FR", "CR", "US", "MA", "CA", "GR",
                      "JP", "BR", "ES", "GB", "BS", "DE", "IT", "CO", "NL"]
        let defaults = UserDefaults.standard
        isPersonal = !defaults.bool(forKey: "browseSample")
        #if targetEnvironment(simulator)
        preview = defaults.bool(forKey: "previewArrival") || defaults.bool(forKey: "previewPersonal")
        if preview { isPersonal = true }
        else if defaults.bool(forKey: "sampleBook") { isPersonal = false }
        if defaults.bool(forKey: "stickerPlaced") { demoPlaced.append("AU"); demoWaiting = [] }
        #endif
        if !preview {
            do {
                let book = try Journal.read(from: file, catalog: catalog)
                personal = book
                if isPersonal {
                    try? VisitPhotoStore.prune(keeping: Set(book.sequence(from: catalog).map(\.photoID)))
                }
            } catch CocoaError.fileReadNoSuchFile {
                // Only a genuinely missing journal is an empty first launch.
            } catch {
                unavailable = true
                problem = "Couldn’t read your journal. Your original file is untouched. Try again after unlocking the phone."
            }
        }
        refresh()
    }

    private func refresh() {
        visits = isPersonal ? personal.sequence(from: catalog) : demo
        trips = isPersonal ? Journal.countries(in: visits) : demo
        let cities = trips.flatMap(\.cities)
        cityCount = cities.count
        stateCodes = Set(cities.compactMap(\.region)).subtracting(["US-DC"])
        // The first recorded arrival in a country owns the stamp. A later stop
        // updates the map without changing the original souvenir.
        let arrivals = visits.reversed().reduce(into: [String: Trip]()) { result, visit in
            if result[visit.id] == nil { result[visit.id] = visit }
        }
        collected = (isPersonal ? personal.placed : demoPlaced).compactMap { arrivals[$0] }
        pending = (isPersonal ? personal.waiting : demoWaiting).compactMap { arrivals[$0] }
    }

    private func save(_ next: Journal) -> Bool {
        guard !unavailable, next.isValid else {
            problem = "Saving is paused to protect the existing journal."
            return false
        }
        do {
            if !preview { try next.write(to: file) }
            personal = next
            refresh()
            return true
        } catch {
            problem = "Can’t save the change on this device. Check available storage and try again."
            return false
        }
    }

    func switchBook() {
        isPersonal.toggle()
        if !preview { UserDefaults.standard.set(!isPersonal, forKey: "browseSample") }
        refresh()
    }

    @discardableResult func record(_ choice: Trip, date: Date) -> Bool {
        var next = personal
        guard isPersonal, next.add(choice, day: VisitDay(date)) else { return false }
        return save(next)
    }

    @discardableResult func remove(_ choice: Trip) -> Bool {
        var next = personal
        guard isPersonal, let savedVisit = visits.first(where: { $0.visitID == choice.visitID }) else { return false }
        next.remove(savedVisit)
        guard save(next) else { return false }
        removed += 1
        if !preview {
            do { try VisitPhotoStore.remove(visitID: savedVisit.photoID) }
            catch { problem = "The city was removed but its local photo copy could not be deleted." }
        }
        return true
    }

    func setPlaced(_ value: Bool, for trip: Trip) {
        if isPersonal {
            var next = personal
            next.place(value, code: trip.id)
            _ = save(next)
        } else {
            if value && demoWaiting.contains(trip.id) {
                demoWaiting.removeAll { $0 == trip.id }
                demoPlaced.append(trip.id)
            } else if !value && demoPlaced.contains(trip.id) {
                demoPlaced.removeAll { $0 == trip.id }
                demoWaiting.insert(trip.id, at: 0)
            }
            refresh()
        }
    }

    static func catalogue(from samples: [Trip]) -> [Trip] {
        samples.map { country in
            var country = country
            country.cities += options.filter { $0.0 == country.id }.map { $0.1 }
            return country
        }
    }

    private static let options = [
        ("PT", City("Braga", 41.55, -8.42)),
        ("JP", City("Yokosuka", 35.28, 139.67)),
        ("AU", City("Melbourne", -37.81, 144.96)),
        ("FR", City("Avignon", 43.95, 4.81)),
        ("US", City("Honolulu", 21.31, -157.86, region: "US-HI")),
        ("ES", City("Córdoba", 37.89, -4.77))
    ]

    var suggestions: [Trip] {
        Self.options.compactMap { code, city in
            guard let trip = demo.first(where: { $0.id == code }),
                  !trip.cities.contains(city) else { return nil }
            return trip.focusing(city)
        }
    }

    func append(_ suggestion: Trip) {
        guard !isPersonal, let index = demo.firstIndex(where: { $0.id == suggestion.id }),
              !demo[index].cities.contains(suggestion.city) else { return }
        demo[index].cities.append(suggestion.city)
        refresh()
    }
}
