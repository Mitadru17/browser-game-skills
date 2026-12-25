# Interface, access and sound

## Design the screen around play

Start from a player decision. In a timed rescue, a player needs direction, urgency and remaining capacity. Show a stable goal marker, legible countdown and clear capacity cue. Put a decorative score or lore summary on a quieter screen. In a puzzle, reserve room for undo and a short rule reminder. Keep important actions reachable without obscuring the board.

- Establish an art-specific type scale, palette, border language, icon shapes and spacing. Keep the most important HUD items anchored. Reserve width for changing digits, long names and localization. Use tabular numerals where moving digits distract. Make buttons visibly respond to focus, hover, press, disabled state and activation.
- Boot with a meaningful scene, useful loading state or a clear start action. Give a first-use instruction near its target and retire it on success. Show how to pause and resume. Explain a loss through the actual cause, preserve the result and offer a predictable retry. Prevent the final gameplay tap from activating a newly opened menu.
- Use the actual container size. Handle rotation, dynamic browser bars, keyboard appearance, fullscreen exit, safe-area insets and changes in display density. Avoid stretching aspect ratio. Choose between letterboxing, additional scenery or reflow based on fairness. Keep simulation coordinates independent.
- Scope `touch-action` to the interactive surface. Preserve normal scrolling and zoom on surrounding content. Provide generous hit regions and separation, for example trial sizes of 44–48 CSS pixels for frequent actions. Test simultaneous movement and action, thumb reach, left-handed layout and finger occlusion. Avoid mandatory hover, tiny edge controls or gesture-only menus.
- Use real HTML controls for menus and settings when practical. Give labels and visible keyboard focus. Move focus into a pause dialog, restore it on dismissal, and keep paused actions from reaching gameplay. Canvas games need accessible instructions and equivalent semantic actions where feasible. For a board game expose row, column, contents, available moves and current turn. Announce meaningful changes rather than every score tick.
- Provide cues beyond hue or sound. Combine shapes, labels, directional indicators, patterns and captions. Check bright and dark backgrounds, reduced motion, larger text, keyboard-only operation and muted play. Respect system motion preferences where available, allow game-specific overrides and avoid rapid high-contrast flashes. Preserve gameplay information when removing shake or time effects.

## Connect sound to gameplay

1. Initialize or resume browser audio from an intentional user gesture. Handle blocked playback and rejected promises. Show a usable muted path. Use a shared context or engine mixer. Model master, music, effects and UI buses only as needed. Persist chosen mute and level settings.
2. Trigger cues from confirmed events. A pickup plays once per collected item, a footstep on contact and a motor loop follows continuous motion. Limit overlapping voices by priority. Ramp gain at starts and stops, reserve headroom and duck background layers for critical cues. Keep warnings audible during repeated hits.
3. Decode short, frequent sounds ahead of their first use. Stream long audio if appropriate. Reuse buffers, create a fresh one-shot source for each playback and detach completed nodes. Make a missing sound nonfatal. Use supplied or cleared assets and record provenance. Honour silent briefs.
4. Use the audio timeline for precise scheduling. For rhythm games relate input timestamps to the audio clock with a measured offset. Compare against scheduled beat times, handle device latency calibration and resynchronize after context suspension. Avoid using animation frames as the beat clock.
5. On pause, hide, restart or scene exit, stop or suspend the intended buses and remove old loops. Keep intentional menu audio independent. On return, restore the player's mute choice and handle a required resume gesture. Check a second run for doubled playback.

See [Web Audio best practices](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Best_practices) for browser gesture and control considerations.

## Acceptance route

Start with sound blocked. Play one encounter, dismiss a hint, pause with the keyboard, navigate settings, mute, resume, switch tabs while holding movement, return and restart using touch. Check that focus, held actions, audio loops, score and button states agree. Repeat with reduced motion. Use actual hardware for claims about latency and thumb comfort.
