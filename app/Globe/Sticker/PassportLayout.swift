import SwiftUI

/// Measured from the supplied cutouts. The signed side and the two support
/// distances locate a usable tip as the diagonal turns from 30 to 43 degrees.
/// Travel is the maximum width of paper to roll, in units of sticker width.
nonisolated struct VinylCut: Equatable {
    let aspect: CGFloat
    let side: CGFloat
    let near: CGFloat
    let far: CGFloat
    let travel: CGFloat
    let slopes: ClosedRange<CGFloat>

    func direction(_ heading: CGFloat) -> CGFloat {
        slopes.lowerBound + min(1, max(0, heading)) * (slopes.upperBound - slopes.lowerBound)
    }

    init(_ code: String) {
        let cut: (CGFloat, CGFloat, CGFloat, CGFloat, CGFloat)
        switch code {
        case "AU": cut = (617/526,  1, 0.570, 0.583, 0.093)
        case "BR": cut = (298/261, -1, 0.432, 0.469, 0.083)
        case "BS": cut = (295/261, -1, 0.509, 0.551, 0.090)
        case "CA": cut = (302/261,  1, 0.596, 0.600, 0.089)
        case "CO": cut = (315/261, -1, 0.547, 0.549, 0.094)
        case "CR": cut = (302/261,  1, 0.606, 0.636, 0.121)
        case "DE": cut = (296/260, -1, 0.412, 0.434, 0.063)
        case "ES": cut = (297/260, -1, 0.423, 0.384, 0.067)
        case "FR": cut = (320/261,  1, 0.437, 0.465, 0.078)
        case "GB": cut = (345/261, -1, 0.524, 0.548, 0.111)
        case "GR": cut = (295/261, -1, 0.540, 0.550, 0.108)
        case "IS": cut = (314/261,  1, 0.536, 0.569, 0.104)
        case "IT": cut = (276/261, -1, 0.547, 0.560, 0.094)
        case "JP": cut = (297/261, -1, 0.576, 0.570, 0.103)
        case "MA": cut = (295/262, -1, 0.667, 0.699, 0.106)
        case "MX": cut = (307/261, -1, 0.481, 0.494, 0.085)
        case "NL": cut = (291/261,  1, 0.451, 0.445, 0.086)
        case "PE": cut = (324/260,  1, 0.527, 0.517, 0.102)
        case "PT": cut = (290/261, -1, 0.614, 0.616, 0.111)
        case "US": cut = (303/261, -1, 0.531, 0.563, 0.084)
        default:   cut = (1, 1, 0.5, 0.5, 0)
        }
        aspect = cut.0
        side = cut.1
        near = cut.2
        far = cut.3
        travel = cut.4
        // The shallower diagonal would run through these three names.
        // Australia needs the opposite limit to protect the kangaroo's ear.
        switch code {
        case "BR", "DE", "ES": slopes = 0.62...1
        case "AU": slopes = 0...0.4
        default: slopes = 0...1
        }
    }
}

/// Grid, gesture, liner and export share one coordinate system.
nonisolated struct PassportLayout: Equatable {
    let page: CGRect
    let tray: CGRect
    let source: CGRect
    let header: CGFloat
    let columns: Int
    let rows: Int
    let cell: CGSize
    let count: Int
    let index: Int
    let footer: CGFloat
    let cut: VinylCut

    var target: CGPoint { center(index) }
    var origin: CGPoint { CGPoint(x: source.midX, y: source.midY) }
    var width: CGFloat { stickerWidth(cut) }
    var single: Bool { count == 1 && footer > 0 }

    func stickerWidth(_ shape: VinylCut) -> CGFloat {
        min(cell.width * (single ? 0.65 : 0.88), cell.height * 0.89 / shape.aspect)
    }

    init(size: CGSize, paperHeight: CGFloat, count: Int = 20, index: Int = 19, code: String = "AU") {
        self.count = count
        self.index = max(0, min(index, count - 1))
        cut = VinylCut(code)
        let wide = size.width > size.height * 1.25
        let width = max(1, min(size.width - 36, wide ? 650 : 470))
        let trayHeight = max(54, min(paperHeight, max(62, size.height * 0.17)))
        let trayWidth = min(440, width)
        tray = CGRect(x: (size.width - trayWidth) / 2, y: size.height - trayHeight,
                      width: trayWidth, height: trayHeight)
        let stickerWidth = min(62, trayHeight * 1.10 / cut.aspect, trayWidth * 0.165)
        let stickerHeight = stickerWidth * cut.aspect
        source = CGRect(x: tray.minX + 11, y: tray.midY - stickerHeight / 2,
                        width: stickerWidth, height: stickerHeight)
        let height = max(1, min(width * 1.57, tray.minY - 23))
        page = CGRect(x: (size.width - width) / 2, y: (tray.minY - height - 9) / 2,
                      width: width, height: height)
        header = min(61, max(36, height * 0.095))
        footer = count == 1 && height > 248 ? min(height * 0.25, 130) : 0
        let capacity = wide ? (height < 202 ? 10 : 7) : (height < width * 1.16 ? 5 : 4)
        if count < 2 { columns = 1 }
        else if wide { columns = min(capacity, max(2, (count + 1) / 2, min(4, count))) }
        else if count <= 6 { columns = 2 }
        else if count <= 12 { columns = 3 }
        else { columns = capacity }
        rows = max(1, (count + columns - 1) / columns)
        cell = CGSize(width: max(1, width - 18) / CGFloat(columns),
                      height: max(1, height - header - footer - 14) / CGFloat(rows))
    }

    func center(_ index: Int) -> CGPoint {
        let row = index / columns
        let items = min(columns, max(1, count - row * columns))
        let inset = CGFloat(columns - items) / 2
        return CGPoint(x: page.minX + 9 + cell.width * (inset + CGFloat(index % columns) + 0.5),
                       y: page.minY + header + 3 + cell.height * (CGFloat(row) + 0.5))
    }

    func progress(_ drag: CGSize) -> CGFloat {
        min(1, hypot(drag.width, drag.height) / source.height)
    }

    func canPlace(_ drag: DragGesture.Value) -> Bool {
        page.contains(drag.location) && progress(drag.translation) >= 0.8
    }
}
