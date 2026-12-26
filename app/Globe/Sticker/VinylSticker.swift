import SwiftUI

enum PeelMethod: String, CaseIterable {
    case shader = "Shader"
    case mesh = "Mesh"
}

/// The two renderers share the same cylinder and artwork. The shader samples
/// backwards from the screen. The mesh projects the original sheet forwards.
struct VinylSticker: View, Animatable {
    let method: PeelMethod
    let artwork: String
    let cut: VinylCut
    let finish: VinylFinish
    var light: CGFloat
    var curl: CGFloat
    var heading: CGFloat

    var animatableData: AnimatablePair<CGFloat, AnimatablePair<CGFloat, CGFloat>> {
        get { AnimatablePair(curl, AnimatablePair(heading, light)) }
        set {
            curl = newValue.first
            heading = newValue.second.first
            light = newValue.second.second
        }
    }

    var body: some View {
        GeometryReader { geometry in
            let size = geometry.size
            let fraction = min(1, max(0, heading))
            let slope = (30 + 13 * fraction) * CGFloat.pi / 180
            let angle = cut.side > 0 ? -slope : slope - .pi
            let normal = CGPoint(x: cos(angle), y: sin(angle))
            let edge = cut.near + (cut.far - cut.near) * fraction
            let amount: CGFloat = sqrt(max(0, min(1, curl)))
            let length = cut.travel * amount * size.width
            let depth = edge * size.width - length
            let radius = max(0.5, length * 0.224)
            let sticker = Image(artwork)
            let facePrint = VinylPrint(artwork: artwork, finish: finish, light: light)
            if curl < 0.01 {
                facePrint
            } else if method == .shader {
                let shader = ShaderLibrary.vinylCurl(
                    .float2(size), .float(Float(depth)), .float(Float(radius)), .float2(normal)
                )
                facePrint.layerEffect(shader, maxSampleOffset: size)
            } else {
                Canvas { context, bounds in
                    let artwork = context.resolve(sticker)
                    let face = context.resolveSymbol(id: 0)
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
                        if let symbol = (rear ? back : face) {
                            piece.draw(symbol, at: .zero, anchor: .topLeading)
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
                    facePrint.frame(width: size.width, height: size.height).tag(0)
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
