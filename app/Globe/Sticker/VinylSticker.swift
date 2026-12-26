import SwiftUI

enum PeelMethod: String, CaseIterable {
    case shader = "Shader"
    case mesh = "Mesh"
}

/// The two renderers share the same cylinder and artwork. The shader samples
/// backwards from the screen. The mesh projects the original sheet forwards.
struct VinylSticker: View, Animatable {
    let method: PeelMethod
    var curl: CGFloat
    var heading: CGFloat

    var animatableData: AnimatablePair<CGFloat, CGFloat> {
        get { AnimatablePair(curl, heading) }
        set {
            curl = newValue.first
            heading = newValue.second
        }
    }

    var body: some View {
        GeometryReader { geometry in
            let size = geometry.size
            // Measured against the 526 × 617 cutout. The sun's outer edge
            // projects to 0.548…0.571 widths between −20° and −30°. Keep the
            // reflected edge outside the kangaroo's muzzle, eyes and ears.
            let degrees: CGFloat = min(30, max(20, -heading))
            let angle = -degrees * .pi / 180
            let normal = CGPoint(x: cos(angle), y: sin(angle))
            let edge = 0.55 + 0.0021 * (degrees - 20)
            let depthLimit = 0.355 + 0.0045 * (degrees - 20)
            let amount: CGFloat = sqrt(max(0, min(1, curl)))
            let length = (edge - depthLimit) * amount * size.width / 1.26
            let depth = edge * size.width - length
            let radius = max(0.5, length * 0.24)
            let sticker = Image("Vinyl-AU")
            if curl < 0.01 {
                sticker.resizable()
            } else if method == .shader {
                let shader = ShaderLibrary.vinylCurl(
                    .float2(size), .float(Float(depth)), .float(Float(radius)), .float2(normal)
                )
                sticker.resizable().layerEffect(shader, maxSampleOffset: size)
            } else {
                Canvas { context, bounds in
                    let artwork = context.resolve(sticker)
                    let back = context.resolveSymbol(id: 1)
                    let rect = CGRect(origin: .zero, size: bounds)
                    let origin = CGPoint(x: bounds.width / 2 + normal.x * depth,
                                         y: bounds.height / 2 + normal.y * depth)
                    let span = bounds.width + bounds.height

                    // Work in coordinates normal to the diagonal crease.
                    context.translateBy(x: origin.x, y: origin.y)
                    context.rotate(by: .radians(Double(angle)))

                    // Draw one quad of the strip mesh. Reversing the projected
                    // endpoints flips the texture as the paper turns over.
                    func quad(_ start: CGFloat, _ end: CGFloat, _ left: CGFloat,
                              _ right: CGFloat, rear: Bool, shade: Double = 0) {
                        var piece = context
                        let clip = CGRect(x: min(left, right) - 0.25, y: -span,
                                          width: abs(right - left) + 0.5, height: 2 * span)
                        piece.clip(to: Path(clip))
                        piece.translateBy(x: left, y: 0)
                        piece.scaleBy(x: (right - left) / (end - start), y: 1)
                        piece.translateBy(x: -start, y: 0)
                        piece.rotate(by: .radians(-Double(angle)))
                        piece.translateBy(x: -origin.x, y: -origin.y)
                        var texture = artwork
                        if rear, let back {
                            piece.draw(back, at: .zero, anchor: .topLeading)
                        } else {
                            piece.draw(texture, in: rect)
                        }
                        if shade > 0 {
                            texture.shading = .color(rear ? .black : .white)
                            piece.opacity = shade
                            piece.draw(texture, in: rect)
                        }
                    }

                    quad(-span, 0, -span, 0, rear: false)
                    let steps = 20
                    for i in 0..<steps {
                        let a = CGFloat(i) * .pi / CGFloat(steps)
                        let b = CGFloat(i + 1) * .pi / CGFloat(steps)
                        let rear = i >= steps / 2
                        let shade = pow(sin(Double(a + b) / 2), 4) * (rear ? 0.25 : 0.38)
                        quad(a * radius, b * radius, sin(a) * radius, sin(b) * radius,
                             rear: rear, shade: shade)
                    }
                    let arc = CGFloat.pi * radius
                    quad(arc, span, 0, arc - span, rear: true)
                } symbols: {
                    Color(hex: 0xF7F5F0)
                        .overlay { BackingPrint().opacity(0.3) }
                        .frame(width: size.width, height: size.height)
                        .mask(sticker.resizable())
                        .tag(1)
                }
            }
        }
    }
}


/// Repeated, registered globe print on the release liner and mesh reverse.
struct BackingPrint: View {
    var body: some View {
        Canvas { context, size in
            let pitch = max(8, size.width * 0.15)
            var lines = Path()
            for row in 0...Int(size.height / pitch) {
                for col in 0...Int(size.width / pitch) {
                    let x = (CGFloat(col) + (row.isMultiple(of: 2) ? 0.5 : 0)) * pitch
                    let y = (CGFloat(row) + 0.5) * pitch
                    let r = pitch * 0.3
                    let rect = CGRect(x: x - r, y: y - r, width: 2 * r, height: 2 * r)
                    lines.addEllipse(in: rect)
                    lines.addEllipse(in: rect.insetBy(dx: r * 0.5, dy: 0))
                    lines.move(to: CGPoint(x: x - r, y: y))
                    lines.addLine(to: CGPoint(x: x + r, y: y))
                }
            }
            context.stroke(lines, with: .color(Color(hex: 0x3B589A)), lineWidth: 0.55)
        }
        .accessibilityHidden(true)
    }
}
