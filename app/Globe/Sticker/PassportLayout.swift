import SwiftUI

/// All positions use the same coordinate system as the drag, including when
/// the book reflows to a wider page in landscape.
struct PassportLayout: Equatable {
    let page: CGRect
    let tray: CGRect
    let source: CGRect
    let header: CGFloat
    let columns: Int
    let rows: Int
    let cell: CGSize
    var target: CGPoint { center(19) }
    var origin: CGPoint { CGPoint(x: source.midX, y: source.midY) }
    var width: CGFloat { min(cell.width * 0.88, cell.height * 0.77) }

    init(size: CGSize, paperHeight: CGFloat) {
        let wide = size.width > size.height * 1.25
        let width = max(1, min(size.width - 36, wide ? 650 : 470))
        let trayHeight = max(54, min(paperHeight, max(62, size.height * 0.17)))
        let trayWidth = min(440, width)
        tray = CGRect(x: (size.width - trayWidth) / 2, y: size.height - trayHeight,
                      width: trayWidth, height: trayHeight)
        let stickerWidth = min(62, trayHeight * 0.94, trayWidth * 0.165)
        source = CGRect(x: tray.minX + 11, y: tray.midY - stickerWidth * 617 / 1052,
                        width: stickerWidth, height: stickerWidth * 617 / 526)
        let height = max(1, min(width * 1.57, tray.minY - 23))
        page = CGRect(x: (size.width - width) / 2, y: (tray.minY - height - 9) / 2,
                      width: width, height: height)
        header = min(61, max(36, height * 0.095))
        columns = wide ? (height < 202 ? 10 : 7) : (height < width * 1.16 ? 5 : 4)
        rows = (20 + columns - 1) / columns
        cell = CGSize(width: max(1, width - 18) / CGFloat(columns),
                      height: max(1, height - header - 14) / CGFloat(rows))
    }

    func center(_ index: Int) -> CGPoint {
        CGPoint(x: page.minX + 9 + cell.width * (CGFloat(index % columns) + 0.5),
                y: page.minY + header + 3 + cell.height * (CGFloat(index / columns) + 0.5))
    }

    func progress(_ drag: CGSize) -> CGFloat {
        min(1, hypot(drag.width, drag.height) / source.height)
    }

    func canPlace(_ drag: DragGesture.Value) -> Bool {
        page.contains(drag.location) && progress(drag.translation) >= 0.8
    }
}
