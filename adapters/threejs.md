# threejs adapter

Type: procedural guide; native exporter not bundled.

Detection: package.json three dependency.

Considerations: Use AnimationMixer/clip actions where present; glTF units/material/texture color spaces and skinning must survive load. Keep simulation independent of render delta.

Validation: Inspect GLTF import, mixer transitions, skinned bounds, resize and device performance in the actual browser scene.
