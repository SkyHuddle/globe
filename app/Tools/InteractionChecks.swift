import SwiftUI

/// Check the production projection, animation and sticker layout types offscreen.
@main
struct InteractionChecks {
    static func main() async throws {
        let data = try Data(contentsOf: URL(fileURLWithPath: "app/Globe/Resources/Trips.json"))
        let trips = try JSONDecoder().decode([Trip].self, from: data)
        try checkJournal(trips)
        await checkArrival(trips.first { $0.id == "JP" }!)
        let catalogue = SampleHistory.catalogue(from: trips)
        let cities = catalogue.flatMap(\.cities)
        precondition(cities.count == 171)
        precondition(Set(OrbitInk.codes) == Set(catalogue.map(\.id)))
        var full = Journal()
        let today = VisitDay(.now)
        for country in catalogue {
            for city in country.cities {
                precondition(full.add(country.focusing(city), day: today))
            }
        }
        precondition(full.isValid && full.waiting.count == 20 && full.sequence(from: catalogue).count == 171)
        let origin = trips.last!.city
        precondition(origin.name == "New York")
        for trip in trips {
            for city in trip.cities {
                let choice = trip.focusing(city)
                precondition(choice.city == city && choice.cities.count == trip.cities.count)
                precondition(Set(choice.cities) == Set(trip.cities))
            }
        }
        let viewports: [CGSize] = [.init(width: 320, height: 455), .init(width: 390, height: 667),
                                   .init(width: 430, height: 745), .init(width: 690, height: 292)]
        for size in viewports {
            for city in cities {
                checkOrbit(city, size: size)
                checkRoute(from: origin, to: city, size: size)
            }
            checkRoute(from: City("W", 13, -179.99), to: City("E", 13, 179.99), size: size)
            for tray: CGFloat in [62, 94] {
                let book = PassportLayout(size: size, paperHeight: tray)
                precondition(!book.page.intersects(book.tray))
                precondition(book.progress(.zero) == 0)
                precondition(book.progress(.init(width: 0, height: -book.source.height)) == 1)
                for index in 0..<20 {
                    let center = book.center(index)
                    precondition(book.page.contains(center))
                    let w = book.width * 1.055, h = book.width * 617 / 526
                    let stamp = CGRect(x: center.x - w/2, y: center.y - h/2, width: w, height: h)
                    precondition(book.page.contains(stamp) && w <= book.cell.width && h <= book.cell.height)
                }
            }
        }
        print("Passed city selection, orbit, flight, date line and passport checks across \(viewports.count) sizes")
    }

    private static func checkArrival(_ japan: Trip) async {
        let director = ArrivalDirector()
        var openings = 0
        director.start(japan)
        precondition(director.destination == japan)
        director.arrived()
        director.choreograph(reduced: false) { openings += 1 }
        let interrupted = director.journey
        director.cancel()
        await interrupted?.value
        precondition(openings == 0 && director.phase == .idle && director.destination == nil)
        director.start(japan)
        director.arrived()
        director.choreograph(reduced: false) { openings += 1 }
        let skipped = director.journey
        director.skipToBook()
        await skipped?.value
        precondition(openings == 0 && director.phase == .book && !director.inTransit)
        director.start(japan)
        director.arrived()
        director.choreograph(reduced: true) { openings += 1 }
        await director.journey?.value
        precondition(openings == 1 && director.phase == .book && !director.inTransit)
        director.start(japan)
        director.arrived()
        director.choreograph(reduced: false) {
            precondition(director.inTransit && director.destination == japan)
            openings += 1
        }
        await director.journey?.value
        precondition(openings == 2 && director.phase == .book && !director.inTransit)
        precondition(director.destination == japan)
        director.cancel()
        precondition(director.destination == nil)
        print("Verified arrival, interruption, direct placement and Reduce Motion")
    }

    private static func checkJournal(_ trips: [Trip]) throws {
        let japan = trips.first { $0.id == "JP" }!
        let tokyo = japan.focusing(japan.city)
        let kyoto = japan.focusing(japan.cities.first { $0.name == "Kyoto" }!)
        let portugal = trips.first { $0.id == "PT" }!
        let spring = VisitDay(Date(timeIntervalSince1970: 1_745_100_000))
        let winter = VisitDay(Date(timeIntervalSince1970: 1_767_700_000))
        precondition(winter.year > spring.year)
        func day(_ y: Int, _ m: Int, _ d: Int) throws -> VisitDay {
            let raw = try JSONEncoder().encode(["year": y, "month": m, "day": d])
            return try JSONDecoder().decode(VisitDay.self, from: raw)
        }
        let leapDay = try day(2024, 2, 29)
        precondition(leapDay.isValid)
        var book = Journal()
        for invalid in try [day(2025, 2, 29), day(1900, 2, 29), day(Int.max, 1, 1), day(2024, 6, 31)] {
            precondition(!invalid.isValid && !book.add(tokyo, day: invalid))
        }
        precondition(book.isValid && book.entries.isEmpty && OrbitInk.mask([]) == 0)
        precondition(book.add(tokyo, day: spring))
        precondition(!book.add(tokyo, day: winter))
        precondition(book.waiting == ["JP"] && book.placed.isEmpty)
        let folder = FileManager.default.temporaryDirectory.appending(path: UUID().uuidString)
        defer { try? FileManager.default.removeItem(at: folder) }
        let file = folder.appending(path: "Journal-v1.json")
        try book.write(to: file)
        let resumed = try Journal.read(from: file, catalog: trips)
        let before = try Data(contentsOf: file)
        do {
            _ = try Journal.read(from: file, catalog: [])
            preconditionFailure("Missing city was silently accepted")
        } catch CocoaError.fileReadCorruptFile {}
        let after = try Data(contentsOf: file)
        precondition(before == after)
        precondition(resumed == book && resumed.isValid)
        var replaced = resumed
        let original = resumed.sequence(from: trips)[0].photoID
        precondition(original == book.sequence(from: trips)[0].photoID)
        replaced.remove(tokyo)
        precondition(replaced.add(tokyo, day: spring) && replaced.sequence(from: trips)[0].photoID != original)
        book.place(true, code: "JP")
        book.place(true, code: "JP")
        precondition(book.add(kyoto, day: winter))
        precondition(book.waiting.isEmpty && book.placed == ["JP"])
        precondition(book.add(portugal, day: winter))
        let individual = book.sequence(from: trips)
        let countries = Journal.countries(in: individual)
        precondition(individual.count == 3 && countries.count == 2)
        let newest = countries.first { $0.id == "JP" }!
        precondition(newest.city.id == kyoto.city.id && newest.year == winter.year)
        precondition(newest.focusing(newest.cities.last!).year == spring.year)
        let recap = MemoryYear(year: winter.year, itinerary: individual, personal: true)
        precondition(recap.cityCount == 2 && recap.countryCount == 2)
        let sample = MemoryYear(year: 2025, itinerary: trips, personal: false)
        precondition(sample.countryCount == 2 && sample.cityCount == 24)
        precondition(OrbitInk.mask(trips) == (1 << 20) - 1)
        let ink = OrbitInk.mask(countries)
        precondition(ink.nonzeroBitCount == 2)
        precondition(OrbitInk.parameters(mask: ink, target: "JP", progress: 0, zoom: 5).y > 0)
        precondition(OrbitInk.parameters(mask: ink, target: "JP", progress: 1, zoom: 5).y == 0)
        book.place(false, code: "JP")
        precondition(book.waiting == ["JP", "PT"])
        book.remove(tokyo)
        precondition(book.waiting.first == "JP")
        book.remove(kyoto)
        precondition(book.waiting == ["PT"] && book.isValid)
        for count in 1...20 {
            for trip in trips {
                let page = PassportLayout(size: CGSize(width: 375, height: 580),
                                          paperHeight: 62, count: count, index: count - 1, code: trip.id)
                precondition(page.page.contains(page.target) && page.width > 0)
                precondition(page.width * page.cut.aspect < page.cell.height && page.cut.travel > 0)
            }
        }
        let photo = URL(fileURLWithPath: "app/Globe/Resources/Orbit.jpg")
        let converted = try VisitPhotoStore.thumbnail(from: photo)
        precondition(converted.starts(with: [0xFF, 0xD8]) && converted.count > 1024)
        print("Verified journal restore, deduplication, years, placement, all vinyl shapes, geography and image conversion")
    }

    private static func checkOrbit(_ city: City, size: CGSize) {
        let restored = GlobePose.home(facing: city).project(city, in: size)
        precondition(restored.alpha == 1 && hypot(restored.point.x-size.width/2, restored.point.y-size.height/2) < 1e-6)
        let home = GlobePose()
        let goal = GlobePose(latitude: city.latitude, longitude: city.longitude, zoom: 5)
        let move = OrbitFlight(start: home, end: goal, coast: false)
        let end = move.value(at: move.began.addingTimeInterval(move.duration + 0.01))
        let p = end.project(city, in: size)
        precondition(p.alpha == 1 && hypot(p.point.x-size.width/2, p.point.y-size.height/2) < 1e-6)
        let anchored = home.project(city, in: size)
        guard anchored.alpha > 0.99 else { return }
        let anchor = UnitPoint(x: anchored.point.x / size.width, y: anchored.point.y / size.height)
        let closer = OrbitLens.pinch(from: home, scale: 2, anchor: anchor, size: size)
        let after = closer.project(city, in: size)
        precondition(hypot(anchored.point.x-after.point.x, anchored.point.y-after.point.y) < 1e-5)
    }

    private static func checkRoute(from a: City, to b: City, size: CGSize) {
        let camera = FlightCamera(origin: a, destination: b, size: size)
        for (stop, t) in [(a, CGFloat(0)), (b, CGFloat(1))] {
            let point = camera.point(stop)!
            let plane = camera.trace(at: t).tip
            precondition(hypot(point.x-plane.x, point.y-plane.y) < 1e-6)
            precondition(CGRect(origin: .zero, size: size).contains(plane))
        }
        for i in 0...50 {
            let point = camera.trace(at: CGFloat(i) / 50)
            precondition(point.angle.isFinite && CGRect(origin: .zero, size: size).contains(point.tip))
        }
    }
}
