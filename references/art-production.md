# Art production

## Method choice
Choose authored frame animation for strong pose variation/pixel art; layered skeletons for reusable modular motion; 3D mesh/rig for camera freedom; procedural motion for controlled secondary response. Do not select a skeleton simply because generation produced layers. Source/image models assist concept and texture work; they do not guarantee topology, rigging, loop continuity or ready-to-import clips.

## Canonical art brief
Record role, silhouette, proportions (landmark ratios), palette swatches, line thickness at target scale, material response, lighting direction, camera, world/pixel units and negative constraints. Attach actual references, not filenames alone. Approve one master before views, parts or clips. Reference sheets: front, three-quarter, side, rear, expression/hand details and equipment attachments. Turnarounds need visual coherence, not just labels. Separate left/right asymmetry deliberately.

## Production outputs
Characters and equipment: master + views + key poses; occluded surfaces painted for cutouts. Environments/backgrounds: gameplay planes, parallax bounds, modular dimensions and collision guide. Tilesets: neighbor rules, corner transitions, seamless edges and collision metadata. UI/icons: target pixel grid, states and export scale. VFX: event meaning, blend mode, frame timing and lifecycle. Promotional artwork: separate composition/crop variants; never substitute marketing render for gameplay evidence.

## Raster gates
RGBA export must have genuine transparency; translucent water/smoke needs soft alpha. Inspect on dark, light and checkerboard backgrounds. Watch edge halos, palette contamination, clipped extremities and baked shadows. Keep common canvas/pivot across frames; if trimming, store source rect and offset. `assets.py atlas` intentionally uses fixed cells and edge extrusion only; output is GDS metadata, not a native Unity or Spine asset. Use Aseprite/libGDX or installed project tooling for advanced packing rather than recreating them. Validate importer conversion at target engine scale.

## Tools and review
Generate only with a tool actually available in the current host. Pin external versions when adopted. Do not download or run random upstream setup scripts. Inspect a small output before scaling a paid batch. Contact sheets and HTML previews help frame review but do not establish gameplay quality. Reuse good frames and rework failing ones rather than regenerating the entire identity.
