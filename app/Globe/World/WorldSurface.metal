#include <metal_stdlib>
#include <RealityKit/RealityKit.h>
using namespace metal;

// All terrain shares a single atlas. The globe is centred on the world origin,
// so its normalized world position is also its smooth, camera-relative normal.
[[visible]]
void worldSurface(realitykit::surface_parameters params) {
    constexpr sampler atlas(coord::normalized, address::clamp_to_edge, filter::linear, mip_filter::linear);
    float2 uv = params.geometry().uv0();
    half3 land = params.textures().custom().sample(atlas, uv).rgb;
    float3 n = normalize(params.geometry().world_position());
    float3 lamp = normalize(float3(-0.55, 0.62, 0.72));
    float light = saturate(dot(n, lamp));
    float rim = pow(1.0 - saturate(n.z), 3.0);
    float3 rgb = float3(land) * (0.46 + 0.61 * light);
    rgb += float3(0.16, 0.48, 1.0) * rim * (0.18 + 1.1 * light);
    rgb += float3(0.11, 0.15, 0.22) * pow(light, 20.0);
    params.surface().set_emissive_color(half3(rgb));
}
