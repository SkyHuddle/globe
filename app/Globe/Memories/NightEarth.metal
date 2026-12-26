#include <metal_stdlib>
using namespace metal;

// Inverse of the orthographic projection in FlightCamera. The map and its
// route share a single screen-space radius, even on short, wide displays.
[[ stitchable ]] half4 nightEarth(float2 point, half4 source, float2 size,
                                  float3 camera, texture2d<half> atlas) {
    float2 p = (point - size * 0.5f) * float2(1, -1) / camera.z;
    float d = dot(p, p);
    // A short falloff outside the limb preserves the silhouette on wider
    // routes. Measure the halo in screen points at every camera scale.
    if (d >= 1.f) {
        float distance = (sqrt(d) - 1.f) * camera.z;
        float halo = 0.38f * exp(-distance / 7.f) * float(source.a);
        return half4(half3(0.09h, 0.38h, 0.83h) * half(halo), half(halo));
    }
    float z = sqrt(1.f - d);
    float s = sin(camera.x), c = cos(camera.x);
    float lat = asin(clamp(p.y*c + z*s, -1.f, 1.f));
    float lon = camera.y + atan2(p.x, z*c - p.y*s);
    float2 uv = float2(0.5f + lon / (2.f * M_PI_F), 0.5f - lat / M_PI_F);
    constexpr sampler mapSampler(coord::normalized, s_address::repeat,
                                  t_address::clamp_to_edge, filter::linear);
    float3 ink = float3(atlas.sample(mapSampler, uv).rgb);

    // Keep the vivid travel inks luminous as the slate and water recede.
    float sea = (1.f - smoothstep(.13f, .32f, ink.r)) * smoothstep(.1f, .3f, ink.b - ink.g);
    float chroma = max(max(ink.r, ink.g), ink.b) - min(min(ink.r, ink.g), ink.b);
    float slate = 1.f - smoothstep(.15f, .39f, chroma);
    float light = saturate(dot(float3(p, z), normalize(float3(-.61f, .74f, .83f))));
    float3 rgb = mix(ink * float3(.72f, .76f, .89f), ink * float3(.17f, .29f, .46f),
                     max(sea, slate));
    rgb += pow(1.f - z, 3.f) * (.36f + .64f * light) * float3(.27f, .72f, 1.f);
    rgb += light * float3(.01f, .05f, .12f);
    float alpha = (1.f - .62f * smoothstep(.989f, 1.f, d)) * float(source.a);
    return half4(half3(rgb * alpha), half(alpha));
}
