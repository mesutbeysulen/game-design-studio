# Coordinated feedback

Build an event matrix: event → priority → visual onset/peak/end → audio cue → haptic pattern → camera response → reduced-effects alternative. Every effect must clarify information, improve response or express reward. Set a shared budget for simultaneous cues.

Hit stop should freeze the intended presentation layers without corrupting server clocks, input capture or UI. Camera shake uses bounded amplitude/duration, avoids lasting offsets and can be disabled. Screen flash, chromatic aberration and motion blur require conservative defaults and accessibility controls. Transitions must not swallow valid input or create focus traps.

Audio: retain source rights/stems, test loop seam, clicks, mix headroom, voice limits and pause/resume. Measure actual output, not just file metadata. Music, effects and voice controls remain independent where appropriate.

Haptics: use the existing platform API and documented device capability. Distinguish event patterns through timing and strength; avoid a pattern for every frame or repeated overlap. Handle app backgrounding and engine resets. Test on physical devices; emulators cannot validate tactile quality. No universal millisecond/intensity prescription applies across hardware.

VFX: preview against bright/dark backgrounds and crowded gameplay. Measure overdraw and GPU frame time; bound emission/lifetime. Predicted impacts must be reversible and confirmed cues deduplicated. Pool/reset emitter state correctly. If audio/haptic/generation tools are absent, provide the event specification and name the blocked production step.
