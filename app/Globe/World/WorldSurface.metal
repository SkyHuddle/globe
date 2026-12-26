#include <metal_stdlib>
#include <RealityKit/RealityKit.h>
using namespace metal;

// v9 continent inks, converted from sRGB to linear light. One-based IDs
// match OrbitInk.codes and Tools/geo/orbit_land.py.
static float3 continent(uint id) {
    if (id <= 5) return float3(1.0, 0.144, 0.102);
    if (id <= 8) return float3(0.034, 0.638, 0.212);
    if (id <= 17) return float3(1.0, 0.558, 0.047);
    if (id == 18) return float3(1.0, 0.323, 0.047);
    if (id == 19) return float3(0.328, 0.262, 1.0);
    return float3(1.0, 0.195, 0.479);
}

[[visible]]
void worldSurface(realitykit::surface_parameters params) {
    constexpr sampler atlas(coord::normalized, address::clamp_to_edge, filter::linear, mip_filter::linear);
    constexpr sampler lookup(coord::normalized, address::clamp_to_edge, filter::nearest);
    float2 uv = params.geometry().uv0();
    float3 ink = float3(params.textures().base_color().sample(atlas, uv).rgb);
    float3 n = normalize(params.geometry().world_position());
    float4 state = params.uniforms().custom_parameter();
    float outline = 0.0;
    float front = 0.0;
    if (state.x > 0.0) {
        // Never average IDs across a border or in mip levels. Linear sampling
        // is appropriate for the other two channels (coverage and edge).
        auto ids = params.textures().custom();
        uint id = uint(round(float(ids.sample(lookup, uv, level(0.0f)).r) * (255.0 / 8.0)));
        if (id > 0u && id <= 20u && (uint(state.x) & (1u << (id - 1u))) != 0u) {
            float2 coverage = float2(ids.sample(atlas, uv, level(0.0f)).gb);
            float wash = 1.0;
            if (id == uint(state.y)) {
                // The camera is locked to the arrival city during this pass.
                // Chord length is monotonic in great-circle distance and
                // remains continuous at the date line and around the poles.
                float distance = length(n - float3(0.0, 0.0, 1.0));
                wash = 1.0 - smoothstep(state.z - state.w, state.z + state.w, distance);
                front = 4.0 * wash * (1.0 - wash) * coverage.x;
            }
            float relief = clamp(1.0 + (ink.g - 0.216) * 0.52, 0.85, 1.13);
            ink = mix(ink, continent(id) * relief, wash * coverage.x);
            outline = coverage.y * wash;
        }
    }

    float lamp = dot(n, normalize(float3(-0.61, 0.74, 0.83)));
    float lit = saturate(lamp);
    float water = smoothstep(0.07, 0.18, ink.b - max(ink.g, ink.r)) *
                  (1.0 - smoothstep(0.025, 0.14, ink.r));
    float diffuse = 0.48 + 0.60 * smoothstep(-0.39, 1.0, lamp);
    float3 rgb = ink * diffuse;
    float gleam = pow(lit, 9.0) * mix(0.24, 1.0, water);
    rgb += float3(0.039, 0.12, 0.25) * gleam;
    rgb += float3(0.012, 0.030, 0.055) * water * lit;
    rgb = mix(rgb, float3(0.88, 0.94, 1.0), outline * 0.76);
    rgb += front * float3(0.45, 0.51, 0.53);

    // The true silhouette lies at z = 1 / 12 for our perspective camera.
    float edge = saturate((1.0 - n.z) * (12.0 / 11.0));
    float air = edge * edge * edge * (0.10 + 0.9 * lit);
    rgb += float3(0.12, 0.45, 0.98) * air;
    rgb += float3(0.27, 0.65, 0.95) * pow(edge, 12.0) * lit;
    params.surface().set_emissive_color(half3(rgb));
}
