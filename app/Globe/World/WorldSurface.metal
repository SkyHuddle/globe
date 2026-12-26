#include <metal_stdlib>
#include <RealityKit/RealityKit.h>
using namespace metal;

// The atlas is read in linear light. Keep cool slate and the coloured inks
// distinct at dusk. The broad sky reflection falls mostly on blue water.
[[visible]]
void worldSurface(realitykit::surface_parameters params) {
    constexpr sampler atlas(coord::normalized, address::clamp_to_edge, filter::linear, mip_filter::linear);
    float2 uv = params.geometry().uv0();
    float3 ink = float3(params.textures().custom().sample(atlas, uv).rgb);
    float3 n = normalize(params.geometry().world_position());
    float lamp = dot(n, normalize(float3(-0.61, 0.74, 0.83)));
    float water = smoothstep(0.07, 0.18, ink.b - max(ink.g, ink.r)) *
                  (1.0 - smoothstep(0.025, 0.14, ink.r));
    float lit = saturate(lamp);
    float diffuse = 0.43 + 0.62 * smoothstep(-0.39, 1.0, lamp);
    float3 rgb = ink * diffuse;
    float gleam = pow(lit, 10.0) * mix(0.28, 1.0, water);
    rgb += float3(0.039, 0.12, 0.25) * gleam;

    // The true silhouette lies at z = 1 / 12 for our perspective camera.
    float edge = saturate((1.0 - n.z) * (12.0 / 11.0));
    float air = edge * edge * edge * (0.10 + 0.9 * lit);
    rgb += float3(0.12, 0.45, 0.98) * air;
    rgb += float3(0.27, 0.65, 0.95) * pow(edge, 12.0) * lit;
    params.surface().set_emissive_color(half3(rgb));
}
