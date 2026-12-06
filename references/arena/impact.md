# Game feel and impact feedback

## Terminology
Impact stack: synchronized animation, sound, VFX, camera and haptics. Hit confirm: feedback of accepted contact. Camera trauma: bounded shake intensity. Envelope: attack/decay of an effect.

## Production standards
Use feedback tiers for light, heavy, parry and KO. Separate predicted reversible feedback from irreversible confirmed outcomes. Offer motion/haptic intensity controls.

## Implementation patterns
Dispatch presentation from stable event IDs; reconcile predicted hit cues on rejection. Cap accumulated camera displacement and haptic amplitude; deduplicate re-simulated events.

## Anti-patterns
Multiple shakes for one rollback event; hitstop changing input expiry unintentionally; equal strength for all attacks.

## Practical example
Heavy hit: short local freeze, directional impulse, low-frequency impact and bounded haptic pulse. Reduced-motion mode substitutes a modest static flash.

## Automated validation
Test hit event redelivery and rollback cancellation; log simulation tick and cue start; verify event counts with sound and haptics enabled/disabled.

## Visual quality gates
Impact reads clearly without masking defender escape or next telegraph; no nausea-inducing sustained shake.

## Measurable acceptance
No duplicate confirmed cues; essential feedback remains in reduced-motion/audio-muted modes; measured event-to-cue delay meets project budget.

Project budgets require approval and measurement; numbers in examples are illustrative. Do not copy franchise art, names, move sets, audio, UI or proprietary formulas.
