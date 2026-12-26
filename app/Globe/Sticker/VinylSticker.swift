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

    var animatableData: CGFloat {
        get { curl }
        set { curl = newValue }
    }

    var body: some View {
        GeometryReader { geometry in
            let size = geometry.size
            // Keep the roll on the sun above the lettering. The furthest
            // opaque edge is 0.567 widths from the centre on this diagonal.
            let length = 0.218 * sqrt(max(0, curl)) * size.width
            let depth = 0.567 * size.width - length
            let radius = max(0.5, length * 0.2)
            let sticker = Image("Vinyl-AU")
            if curl < 0.01 {
                sticker.resizable()
            } else if method == .shader {
                let shader = ShaderLibrary.vinylCurl(
                    .float2(size), .float(Float(depth)), .float(Float(radius))
                )
                sticker.resizable().layerEffect(shader, maxSampleOffset: size)
            } else {
                Canvas { context, bounds in
                    let artwork = context.resolve(sticker)
                    let rect = CGRect(origin: .zero, size: bounds)
                    let origin = CGPoint(x: bounds.width / 2 + 0.8660254 * depth,
                                         y: bounds.height / 2 - 0.5 * depth)
                    let span = bounds.width + bounds.height

                    // Work in coordinates normal to the diagonal crease.
                    context.translateBy(x: origin.x, y: origin.y)
                    context.rotate(by: .degrees(-30))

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
                        piece.rotate(by: .degrees(30))
                        piece.translateBy(x: -origin.x, y: -origin.y)
                        var texture = artwork
                        if rear { texture.shading = .color(Color(hex: 0xF7F5F0)) }
                        piece.draw(texture, in: rect)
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
                }
            }
        }
    }
}
