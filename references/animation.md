# Animation production

## Clip contract
For each clip specify role, method, frame rate or key times, duration, loop start/end, anticipation/contact/recovery, root motion policy, attachment points, interruption priorities and gameplay event ownership. Distinguish seconds, render frames and simulation ticks. First block strong poses and silhouettes at gameplay scale, then refine timing/spacing and arcs. Apply squash/stretch with volume intent; follow-through, overlap and secondary motion must support the main action. Exaggeration is constrained by collision readability. No single universal frame count.

## Sprite animation
Hold intentional keys; do not smooth pixel art. Compare ground line, scale, silhouette, costume and lighting across frames. Check first/last seam at several playback rates. Attack/contact events belong to simulation, not the index of an arbitrarily generated image. Use image-to-video only as a candidate source requiring curation, not as trusted frame data.

## Skeletal and 3D
Verify rest/bind pose, unit scale, handedness, bone axes, weights, joint coverage, IK limits and attachment sockets. Test extremes before clips. Bake constraints only on a copy when the target exporter cannot represent them. Keep deformation loops at elbows/knees; inspect LOD and skinned bounds. Root motion changes require gameplay ownership decisions. Physics secondary motion must reset predictably on teleport, respawn and rollback.

## Transition matrix
Exercise idle→move, move→stop, takeoff→airborne→land, any→hurt, attack→cancel, death→respawn and pause/resume as applicable. Include rapid direction change, low/high frame rate, time scaling, repeated interruptions and blend-tree edge values. Record transition pop, foot slide, shoulder collapse and attachment jumps separately from subjective appeal.

## Engine/runtime proof
Godot SpriteFrames/AnimationPlayer/AnimationTree and Skeleton2D need their real resource paths and update modes. Unity Animator and 2D Animation need installed package versions and importer settings. Blender actions need engine import checks. Spine editor/runtime/export versions and license are prerequisites; a skeleton JSON alone does not validate integration.
