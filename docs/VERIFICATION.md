# What v2.0 checks

Use the [check workflow](../.github/workflows/check.yml) and its [run history](https://github.com/Mitadru17/browser-game-skills/actions/workflows/check.yml) for the exact commit and result. The following describes the v2 release tests and where the evidence stops.

| Layer | Test | Limit |
|---|---|---|
| Packaging | Parse metadata, compare directory names, attribution, local links, 100 entries, router index and marketplace paths. Reopen the skill ZIPs, 20 packs and the individual library. | Cannot establish game quality or how a particular model reasons. |
| Installation | In a clean Windows project, install the collection and enumerate the skill names with Codex, Claude Code and Antigravity CLI. Validate the Claude marketplace manifest separately. | Command discovery does not establish cloud account sync, marketplace account installation or execution of 100 separate AI sessions. |
| Selection | [Route tests](../tests/test_routes.py) cover 29 positive prompts and an unrelated request. A separate review exercised two ambiguous tasks involving a streamed road and a rainy scene. | The optional matcher is intentionally partial. The written router uses the actual project. |
| JavaScript | Five loop and action tests plus 15 specialist examples. Cases include late packets, collision windows, camera framing and activation after a stale request. | Pure models, independent of the actual game's physics engine. |
| Browser | 24 Playwright tests including Phaser, PixiJS, Three.js, browser replay, failures, video capture and both original examples. Local Chrome and Linux Chromium runs use desktop and emulated touch. | No physical phone, Safari or sustained thermal benchmark. |
| Python | Regression tests for asset helpers, project structure, gameplay examples, checkers and workflows. CI provisions Pillow, pygame-ce, .NET and LÖVE. | The general job skips tests whose runtime is installed in a dedicated job. Check the individual jobs before interpreting counts. |
| Godot | Dedicated 4.8 and 4.7.2 headless jobs. The .NET example runs under 4.8 Mono. | Sample projects and examples, separate from any user's game. |
| Defold | Dedicated Java 25 and Bob 1.14.2 job builds and launches a headless example. Checks player, wave and level markers. | No mobile distribution build. |
| Other targets | Skill and package validation plus relevant fixture checks, including Unity project and build report tools. | Full Unity, Unreal, Roblox Studio, Bevy and Ebitengine game builds, multiplayer services and storefront releases are not certified here. |

## Reproduce

Follow [CONTRIBUTING.md](../CONTRIBUTING.md). Use a fresh project for installation and keep earlier personal copies separate. Open both [example games](../examples/) offline, trigger a failure, pause and resume during play, then retry and win. For visual inspection compare the controls at a narrow width. Use a real phone before making claims about device latency.

## Failure checks matter

An animation can keep changing while input is broken. The browser suite includes a deliberately unresponsive canvas and verifies the expected failure. It also checks missing network resources, a stale replay and invalid targets. An installation count is reported separately from these behavioural assertions.
