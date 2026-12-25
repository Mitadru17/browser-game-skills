![A pixel-art courier jumps between pine-covered cliffs at sunset](docs/courier.svg)

# Browser Game Skills

[![Check skills](https://github.com/Mitadru17/browser-game-skills/actions/workflows/check.yml/badge.svg)](https://github.com/Mitadru17/browser-game-skills/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-35bfa4)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-SKILL.md-7955ba)](https://agentskills.io/specification)
[![Download](https://img.shields.io/badge/download-v1.0.0-e57553)](https://github.com/Mitadru17/browser-game-skills/releases/tag/v1.0.0)

Two portable skills for AI coding agents that build and improve browser games. Give your agent a game idea, an existing project or a screenshot. The skills guide it through decisions like **why a jump feels late**, **why tyres look like chrome**, and **how to check whether a prettier scene still runs smoothly**.

```sh
npx skills add Mitadru17/browser-game-skills
```

[Choose a skill](#choose-a-skill) · [Installation](#installation) · [Try a prompt](#try-a-prompt) · [Field guide](#field-guide) · [Troubleshooting](#troubleshooting) · [Contribute](CONTRIBUTING.md)

## Choose a skill

| Skill | Start here when… | Includes |
| --- | --- | --- |
| [`browser-game-dev`](skills/browser-game-dev/SKILL.md) | You want to build a game, fix controls, design a level, improve performance or test a release. | 13 chapters, the full visual library, an optional fixed-step clock and input buffer, and five tests. |
| [`game-visual-polish`](skills/game-visual-polish/SKILL.md) | You already have a scene and want a focused art or rendering pass while preserving gameplay. | Six chapters, 60 techniques, diagnostic examples, quality tiers and a comparison protocol. |

**If you only want one, choose `browser-game-dev`.** It contains all six visual chapters. The smaller skill gives visual work its own command and can be used independently.

Both packages use the [Agent Skills format](https://agentskills.io/specification). Each `SKILL.md` directs the agent to the relevant chapters. The packages contain instructions and optional examples. They do not add a game engine, start a server, require an API key or install a runtime into your project.

## Installation

### With the Skills CLI

From your project directory, use [Node.js and npm](https://nodejs.org/) with the [Skills CLI](https://github.com/vercel-labs/skills). The first command displays the available skills. The second starts the interactive installer.

```sh
npx skills add Mitadru17/browser-game-skills --list
npx skills add https://github.com/Mitadru17/browser-game-skills
```

Pick a skill, the client you use and the installation scope. To install a specific skill directly, choose one of these examples.

```sh
# Full browser development guide for Codex in this project
npx skills add Mitadru17/browser-game-skills --skill browser-game-dev -a codex -p

# Visual guide for Claude Code across your projects
npx skills add Mitadru17/browser-game-skills --skill game-visual-polish -a claude-code -g
```

For other clients, including Cursor and OpenCode, see the CLI's [supported agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). Inspect the destination before replacing a locally modified skill. Use one installation route per client to avoid duplicate entries.

### Manual installation or a pinned download

Download [browser-game-dev.zip](https://github.com/Mitadru17/browser-game-skills/releases/download/v1.0.0/browser-game-dev.zip) or [game-visual-polish.zip](https://github.com/Mitadru17/browser-game-skills/releases/download/v1.0.0/game-visual-polish.zip). Extract the skill folder into **one** location below. You can also copy it directly from [skills/](skills/).

| Client | Personal | Current project | Example invocation |
| --- | --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `.agents/skills/` | `$browser-game-dev` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` | `/browser-game-dev` |
| [Antigravity](https://antigravity.google/docs/skills/) | `~/.gemini/config/skills/` | `.agents/skills/` | `/browser-game-dev` in the App or CLI |

Here `~` means your home directory, such as `%USERPROFILE%` on Windows. For a project install in Codex or Antigravity the structure should look like this:

```text
my-game/
└── .agents/
    └── skills/
        └── browser-game-dev/
            ├── SKILL.md
            ├── LICENSE
            ├── agents/
            ├── assets/
            └── references/
```

Start a fresh session if the skill list is cached. Substitute `game-visual-polish` in any of the direct invocation examples to run a visual review. The GitHub **Source code** ZIP contains the whole repository. If you download it, copy the individual folders inside `skills/`.

### Claude Code plugin marketplace

As an alternative to direct installation, register this repository as a [Claude Code marketplace](https://code.claude.com/docs/en/discover-plugins) and install the bundled plugin.

```text
/plugin marketplace add Mitadru17/browser-game-skills
/plugin install browser-game-skills@mitadru-game-skills
```

Plugin skills use a namespace. Look for `/browser-game-skills:browser-game-dev` and `/browser-game-skills:game-visual-polish` in the slash menu. The marketplace definition is [here](.claude-plugin/marketplace.json).

### Plain chat, uploads and other assistants

Attach [the single-file Markdown guide](https://github.com/Mitadru17/browser-game-skills/releases/download/v1.0.0/Browser-Game-Dev-Universal.md) and ask the assistant to use the relevant chapter. For a smaller context, paste one `SKILL.md` and the linked sections you need. A client with ZIP-based skill imports may accept the individual release archives. A local install does not automatically sync to a hosted account.

A text-only assistant can review code or suggest changes. Playing a build, collecting frame times and comparing captures require access to a runtime and suitable tools.

## Try a prompt

Use the command prefix for your client or ask for the skill by name. Give the agent a concrete outcome, constraints it should preserve and a way to demonstrate success.

### Build a playable game

> Use browser-game-dev to build a night courier game in Canvas 2D. Spend light to dash between illuminated islands. Give me a safe route and a risky shortcut, keyboard and touch controls, a best time and instant retry. Keep it playable offline. Test a win, a loss and a second run.

A useful result includes a launch path, the controls, one complete encounter, and evidence that the second attempt starts cleanly. A mockup alone cannot demonstrate the timing or the restart.

### Fix a bug in an existing game

> Use browser-game-dev on this repository. Jump sometimes disappears at 144 Hz. After I switch tabs the character keeps moving. Preserve the existing physics and bindings. Reproduce each failure, add regression checks, and tell me which checks ran in a browser.

A useful investigation distinguishes the display refresh rate from the simulation rate. It checks a tap that starts and ends between ticks, a held key during focus loss, and whether a single action fires twice during catch-up.

### Polish an existing 3D scene

> Use game-visual-polish on my rainy Three.js racing scene. The tyres look like chrome and the headlights smear when I pan. Keep the low-poly style and handling. Make cones visible at braking distance. Compare the same corner before and after, including the lowest quality setting.

A useful diagnosis separates material channels, glow and temporal history. It checks whether tyres share a material with the rims before changing it. The comparison should use the same camera, seed, render scale and route.

### Review a screenshot

> Use game-visual-polish to rank the three biggest readability problems in this screenshot. For each, separate visible evidence from a possible engine cause. Suggest one reversible test and a low-cost fallback.

## Field guide

### Gameplay and engineering

| Chapter | Decisions it helps with |
| --- | --- |
| [Design, levels and enemy AI](skills/browser-game-dev/references/design.md) | First playable encounter, movement envelopes, procedural solvability, attack telegraphs and upgrade breakpoints |
| [Runtime architecture](skills/browser-game-dev/references/runtime.md) | Canvas, SVG, Phaser, PixiJS, Three.js, Babylon.js or an engine export, state ownership, clocks and cleanup |
| [Controls and motion](skills/browser-game-dev/references/motion.md) | Mapping a pointer through letterboxing, coyote time, jump buffering, collision sweeps, camera damping and animation |
| [Interface and sound](skills/browser-game-dev/references/interface.md) | Touch controls, accessible menus, muted play, reduced motion, audio startup and overlapping voices |
| [Loading, saves and release](skills/browser-game-dev/references/delivery.md) | Asset budgets, save migrations, offline updates, graphics loss and hosting paths |
| [Multiplayer](skills/browser-game-dev/references/multiplayer.md) | Authority, prediction, interpolation, reconnects and duplicate rewards |
| [Playtesting](skills/browser-game-dev/references/playtest.md) | Reproducible failures, state snapshots, real input, release checks and test evidence |

### Art and rendering

| Chapter | Decisions it helps with |
| --- | --- |
| [Art direction and 2D](skills/game-visual-polish/references/art-direction.md) | Silhouettes, value grouping, palette constraints, atlas bleeding, pixel scaling and parallax |
| [01–20 · Surfaces](skills/game-visual-polish/references/surfaces.md) | PBR, roughness, UVs, microdetail, triplanar mapping, decals, sheen and transmission |
| [21–40 · Lighting and depth](skills/game-visual-polish/references/light-depth.md) | Environment light, shadow quality, AO, reflections, fog, water, caustics and weather |
| [41–60 · Motion and finish](skills/game-visual-polish/references/finish.md) | Impact cues, trails, temporal stability, bloom, exposure, tone mapping and grading |
| [Renderer integration](skills/game-visual-polish/references/renderers.md) | Three.js and glTF integration, post-processing order, engine differences and export checks |
| [Measurement](skills/game-visual-polish/references/measurement.md) | Comparable captures, frame-time percentiles, memory estimates, bottlenecks and quality tiers |

The techniques are a menu. A pixel-art platformer may need accurate camera snapping and readable hazards. Adding film grain or depth of field could make it harder to play.

## Worked example · tune a jump

Suppose the player should rise **72 pixels** in **0.30 seconds**. With positive Y pointing down and constant acceleration, the [motion chapter](skills/browser-game-dev/references/motion.md) starts from the desired arc.

| Quantity | Calculation | Initial value |
| --- | --- | --- |
| Gravity | `2 × height / time²` | 1,600 px/s² |
| Launch velocity | `−2 × height / time` | −480 px/s |
| Flight time to the same elevation | `2 × time` | 0.60 s |
| Horizontal reach at 200 px/s | `speed × flight time` | 120 px |

That 120 px is an idealized reach. Measure the real trajectory under the game's integrator, check early release and leave a landing margin. Use the measurement when spacing the first gap.

## Optional JavaScript examples

[`loop.mjs`](skills/browser-game-dev/assets/loop.mjs) contains a bounded local simulation clock and an action buffer. The buffer retains a quick tap across a frame with no simulation update. Multiple bindings can hold the same action. Repeated presses of one action within a tick are coalesced. A rhythm game may need a timestamped event queue instead.

If your engine already owns the clock, adapt the ideas to its update callback. Adding a second loop can double the simulation speed. The helper deliberately drops excess ticks after a long stall, which makes it unsuitable as the sole clock for an authoritative network match.

From a clone, run the [tests](skills/browser-game-dev/assets/loop.test.mjs) using a recent Node.js release. No package installation is required.

```sh
git clone https://github.com/Mitadru17/browser-game-skills.git
cd browser-game-skills
node --test skills/browser-game-dev/assets/loop.test.mjs
```

The tests exercise simulated refresh rates from 30 to 144 Hz, stalled frames, reset behaviour, quick taps, multiple bindings and invalid options. They verify the helper. Real device performance and game feel still need a playtest.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| The agent cannot find the skill | Look for a doubled directory such as `browser-game-dev/browser-game-dev/SKILL.md`. Check personal vs project scope, then open a new session. |
| The command appears twice | Check whether both the direct folder and a plugin are installed. Keep the route you prefer. |
| The command works but chapters are missing | Copy the entire skill folder including `references/`, or use the combined Markdown file. |
| A hosted assistant cannot see a local skill | Upload a release artifact or add the skill to the project visible to that service. |
| The agent reports FPS with no runtime | Ask for the device, resolution, route and sample count. Treat performance as unmeasured until those are available. |
| You want to update or uninstall | For CLI installs, inspect `npx skills list` and `npx skills check` before using `npx skills update` or `npx skills remove`. Match the original scope. For manual copies, preserve local edits and replace or remove only the named folder. |

## Project information

- [Releases and downloads](https://github.com/Mitadru17/browser-game-skills/releases) include individual ZIPs, combined Markdown and SHA-256 checksums.
- [Contributing](CONTRIBUTING.md) explains how to keep both copies of the visual library in sync, run checks and package a release.
- [Report a problem](https://github.com/Mitadru17/browser-game-skills/issues/new) with the client, engine version, smallest reproducer and observed behaviour. Remove secrets and private project data.
- [Changelog](CHANGELOG.md) records published changes. See [SECURITY.md](SECURITY.md) for handling sensitive reports.

## License

[MIT](LICENSE) © 2026 [Mitadru17](https://github.com/Mitadru17). You can use, modify and redistribute these skills, including commercially, while retaining the copyright and permission notice. Games, third-party engines and assets you bring to a project have their own licensing terms.
