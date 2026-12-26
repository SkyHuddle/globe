import SwiftUI

/// Check the production projection, animation and sticker layout types offscreen.
@main
struct InteractionChecks {
    static func main() throws {
        let data = try Data(contentsOf: URL(fileURLWithPath: "app/Globe/Resources/Trips.json"))
        let trips = try JSONDecoder().decode([Trip].self, from: data)
        let cities = trips.flatMap(\.cities)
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

    private static func checkOrbit(_ city: City, size: CGSize) {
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
