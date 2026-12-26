#include <metal_stdlib>
#include <SwiftUI/SwiftUI_Metal.h>
using namespace metal;

// Sample the original artwork, including transparent pixels outside its bounds.
static half4 decal(SwiftUI::Layer layer, float2 p, float2 size) {
    if (any(p < 0.0f) || any(p >= size)) return half4(0);
    return layer.sample(p);
}

// Invert a cylindrical roll. At most two points on the sticker project to a
// pixel. Sample the front and then composite the turned paper above it.
[[ stitchable ]] half4 vinylCurl(float2 p, SwiftUI::Layer layer,
                                float2 size, float depth, float radius, float2 n) {
    if (depth < 0.5f) return layer.sample(p);

    float x = dot(p - size * 0.5f, n) - depth;
    if (x > radius) return half4(0);
    // The cylinder, its reflected flap and soft shadow occupy one narrow
    // strip. Skip the reverse and shadow samples on the rest of the artwork.
    if (x < -3.0f * radius) return layer.sample(p);

    float arc = radius * asin(clamp(x / radius, 0.0f, 1.0f));
    float frontX = x < 0 ? x : arc;
    float backX = M_PI_F * radius - frontX;
    half4 front = decal(layer, p + n * (frontX - x), size);
    float2 uv = p + n * (backX - x);
    half mask = decal(layer, uv, size).a;
    half shadow = 0;
    for (int j = 1; j <= 5; ++j) {
        float2 shift = n * (float(j) * 0.24f) + float2(0, 0.16f);
        shadow += decal(layer, uv - shift * radius, size).a;
    }
    front.rgb *= 1.0h - shadow * 0.078h;

    float bend = saturate(x / radius);
    half shine = half(smoothstep(-1.75f, 0.97f, x / radius));
    front.rgb = mix(front.rgb, half3(front.a), shine * 0.48h);

    // A faint globe print stays in paper coordinates as the sticker unrolls.
    float2 sheet = uv / max(size.x * 0.15f, 8.0f);
    sheet.x += 0.5f * fmod(floor(sheet.y), 2.0f);
    float2 g = fract(sheet) - 0.5f;
    float r = length(g);
    float lines = min(abs(r - 0.30f), min(abs(g.y), abs(length(g * float2(2, 1)) - 0.3f)));
    half ink = half((1.0f - smoothstep(0.01f, 0.05f, lines)) * (1.0f - smoothstep(0.30f, 0.34f, r)));
    half3 paper = mix(half3(0.97h, 0.96h, 0.94h), half3(0.70h, 0.74h, 0.85h), ink);
    paper *= half(1.0f - bend * bend * 0.46f);
    half sheen = half(1.0f - smoothstep(0.0f, 0.78f, abs(x / radius + 0.36f)));
    paper = mix(paper, half3(1.0h), sheen * 0.32h);
    half gloss = half(smoothstep(0.82f, 1.0f, bend));
    paper = mix(paper, half3(1.0h), gloss * 0.8h);
    return half4(paper, 1.0h) * mask + front * (1.0h - mask);
}
