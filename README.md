![A courier jumps over the last gap before sunset](docs/courier.svg)

# Browser Game Skills · v2.0

[![Check skills](https://github.com/Mitadru17/browser-game-skills/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/Mitadru17/browser-game-skills/actions/workflows/check.yml)
[![100 skills](https://img.shields.io/badge/skills-100-674499)](docs/CATALOG.md)
[![Release](https://img.shields.io/badge/download-v2.0.0-d76542)](https://github.com/Mitadru17/browser-game-skills/releases/tag/v2.0.0)
[![Licenses](https://img.shields.io/badge/licenses-MIT%20%2B%20Apache--2.0-168573)](CREDITS.md)

**100 agent skills for building, testing and polishing games.** Start with a playable browser prototype, fix a single engine bug, or take a finished scene through a visual review. The collection covers 12 engines and frameworks, nine genre guides and 125 visual techniques.

```sh
npx skills add Mitadru17/browser-game-skills
```

[Browse all 100](docs/CATALOG.md) · [Choose a pack](#download-packs) · [Try the games](#two-playable-examples) · [Use the router](#how-routing-works) · [Test coverage](docs/VERIFICATION.md) · [Credits](CREDITS.md)

**Built with the work of [Abhishek Barali](https://github.com/AbhishekBarali) and the [awesome-gamedev-agent-skills contributors](https://github.com/gamedev-skills/awesome-gamedev-agent-skills).** This release combines their 82 specialists and adapted router with 17 skills from this project. Their material remains under Apache 2.0. The original Browser Game Skills material is MIT-licensed.

## Where to begin

| You want to… | Start with | What the agent should deliver |
|---|---|---|
| Start from a rough idea or choose the right specialist | [game-dev-router](skills/game-dev-router/SKILL.md) | A small selection based on the actual project and requested outcome |
| Build an HTML game | [browser-game-dev](skills/browser-game-dev/SKILL.md) | Controls, rules, a complete playable encounter, recovery and checks |
| Fix a flat or plastic-looking scene | [game-visual-polish](skills/game-visual-polish/SKILL.md) | A diagnosis, scoped changes, comparable views and performance tradeoffs |
| Improve a rough prototype over several passes | [game-loop](skills/game-loop/SKILL.md) | Playable milestones and a replay of the delivered version |
| Prove a browser game works | [web-game-playtest](skills/web-game-playtest/SKILL.md) | Real inputs, state assertions and capture evidence |
| Reproduce, fix and replay a regression | [game-autonomous-playtest](skills/game-autonomous-playtest/SKILL.md) | A bounded repair cycle and a record of what actually passed |

Both original skill names work in v2. If you only need the browser guide, it includes the entire visual library and runs independently. For complex projects, install a pack and call the router. Each skill uses [SKILL.md](https://agentskills.io/specification) with optional references or tools. The instructions do not automatically install engines or grant tool permissions.

## Installation

### Skills CLI

Use a terminal with [Node.js and npm](https://nodejs.org/) and Git. Run from the intended project. Preview the list, then choose an install command. The [Skills CLI](https://github.com/vercel-labs/skills) also accepts the complete GitHub URL.

```sh
npx skills add Mitadru17/browser-game-skills --list
npx skills add https://github.com/Mitadru17/browser-game-skills
```

**Install the browser essentials** in the current project for Codex.

```sh
npx skills add Mitadru17/browser-game-skills --skill browser-game-dev game-visual-polish game-dev-router web-game-playtest -a codex -p
```

**Install a single skill** across local Claude Code projects.

```sh
npx skills add Mitadru17/browser-game-skills --skill game-vehicle-physics -a claude-code -g
```

**Install all 100** in the current project for Codex and Claude Code. Omit any client you do not use. Use double quotes around the wildcard on Windows.

```sh
npx skills add Mitadru17/browser-game-skills --skill "*" -a codex claude-code -p --copy
```

Use [the CLI agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) for additional clients. Review destinations and preserve local changes before replacing an existing install. Project copies can be committed to a shared repository if appropriate.

### Manual installation

Extract the chosen ZIP. Put each desired skill directory directly inside **one** skills location. A correct path ends with `skills/game-dev-router/SKILL.md`. Keep licenses, scripts, references and assets with their skill. A GitHub source archive has an extra repository folder. Copy the children of its `skills/` directory.

| Client | Personal | Project | Direct command |
|---|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `.agents/skills/` | `$game-dev-router` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` | `/game-dev-router` |
| [Antigravity](https://antigravity.google/docs/skills/) | `~/.gemini/config/skills/` | `.agents/skills/` | `/game-dev-router` in the App or CLI |

On Windows, `~` is your user home, usually `%USERPROFILE%`. Restart the session if its skill list is cached. For a client that only accepts attachments use the [single-file browser edition](https://github.com/Mitadru17/browser-game-skills/releases/download/v2.0.0/Browser-Game-Dev-Universal.md). It combines the browser and visual chapters with their examples. For other topics attach the matching skill and its linked resources. Hosted accounts have separate storage from local clients.

### Claude Code marketplace

As an alternative to direct installation, register this repository through [Claude Code's plugin interface](https://code.claude.com/docs/en/discover-plugins).

```text
/plugin marketplace add Mitadru17/browser-game-skills
/plugin install browser-game-skills@mitadru-game-skills
```

The bundled plugin uses namespaced commands such as `/browser-game-skills:game-dev-router`. Choose a single installation route per client to avoid duplicate commands. See the [marketplace manifest](.claude-plugin/marketplace.json).

## Download packs

All links below pin [v2.0.0](https://github.com/Mitadru17/browser-game-skills/releases/tag/v2.0.0). Packs extract into individual skill folders. Each focused pack includes the router. It works with the skills actually available.

| Download | Contents |
|---|---|
| [Complete collection](https://github.com/Mitadru17/browser-game-skills/releases/download/v2.0.0/pack-complete.zip) | All 100 folders ready to extract |
| [Browser pack](https://github.com/Mitadru17/browser-game-skills/releases/download/v2.0.0/pack-browser.zip) | 20 skills covering browser engines, UI, performance, gameplay and tests |
| [Visual pack](https://github.com/Mitadru17/browser-game-skills/releases/download/v2.0.0/pack-visual.zip) | 15 skills covering art direction, assets, lighting, VFX, camera and review |
| [Individual ZIP library](https://github.com/Mitadru17/browser-game-skills/releases/download/v2.0.0/individual-skills.zip) | 100 separate ZIPs for selective extraction or compatible upload tools |
| [Browser guide](https://github.com/Mitadru17/browser-game-skills/releases/download/v2.0.0/browser-game-dev.zip) · [Visual guide](https://github.com/Mitadru17/browser-game-skills/releases/download/v2.0.0/game-visual-polish.zip) · [Router](https://github.com/Mitadru17/browser-game-skills/releases/download/v2.0.0/game-dev-router.zip) | Standalone entry points |
| [Engine and topic packs](docs/PACKS.md) | Godot, Unity, Unreal, Roblox, web engines, genre guides, workflows and more |
| [Checksums](https://github.com/Mitadru17/browser-game-skills/releases/download/v2.0.0/SHA256SUMS.txt) | SHA-256 for downloads and the individual ZIPs inside the library |

## How routing works

The router reads the task and detects the engine from the project. It selects one lead and opens a companion when its expertise is needed. It preserves an existing engine and version. The optional Python phrase matcher covers frequent overlaps and can return an empty suggestion. It has no model or filesystem access. The written routing guide covers the full inventory.

| Request | Suggested route | Evidence to ask for |
|---|---|---|
| “My car falls through the road at a chunk boundary when I drift back.” | `game-open-world` before changing tyre grip | Replay with both neighbouring collision meshes resident |
| “My Phaser jump fires twice.” | Identify physics backend, then `phaser-arcade-physics` if applicable and `input-systems` for press timing | One action per press through a landing and a retry |
| “My character slides on a moving platform.” | Engine animation skill plus `game-animation-systems` | Foot drift measured relative to the support |
| “My rainy racer looks inconsistent.” | `game-art-director` then `game-visual-polish` | Same corner, fixed camera and readable hazards |
| “I want a roguelike deckbuilder.” | `game-loop`, `card-game` and `roguelike` as needed | Reproducible seed, legal card transitions and a fresh second run |

For automatic use in a project, a short optional instruction is enough:

> For game development, start with game-dev-router. Use only the specialists the current task needs. Preserve the existing engine, target hardware and gameplay constraints. Distinguish observed tests from proposed checks.

## Two playable examples

[Download both HTML games](https://github.com/Mitadru17/browser-game-skills/releases/download/v2.0.0/playable-examples.zip), extract and open either file in a browser. Both are self-contained, use Canvas and work offline. The perspective track uses a small software projection function. No build step or art downloads are required.

| [Last Light](examples/last-light.html) | [Signal Pass](examples/signal-pass.html) |
|---|---|
| ![Courier approaching a gap in front of a sunset](docs/last-light.png) | ![Cyan car approaching a golden gate on a perspective track](docs/signal-pass.png) |
| Start with Space or tap. Jump just before the gap and reach the flag. | Use the arrows or tap either half. Drive left, right, then centre through three gates. |

Try asking an agent to tune the jump without changing the gap, or give the car a smoother lane change while keeping all gates reachable. The [replay tests](tests/web/courier.test.mjs) use the public controls, pause, lose, retry, resize and win with both keyboard and emulated touch.

## What the 100 skills cover

| Area | Count | Examples |
|---|---:|---|
| Project originals | 17 | Two original browser guides and 15 new specialist workflows |
| Router | 1 | Engine detection, focused task selection and fallbacks |
| Engine skills | 51 | Godot 16, Unity 9, Unreal 6, Ebitengine 1, web 7, Roblox 8, Bevy, pygame, LÖVE and Defold 1 each |
| Disciplines | 16 | Assets, design, AI, level generation, dialogue, saves, sound, shaders, controls and profiling |
| Genres | 9 | Platformer, roguelike, RPG, shooter, tower defense, card game, visual novel, survival crafting and puzzle |
| Workflows | 6 | Game Loop, rapid prototype, game jam, documentation, Steam and itch.io preparation |

The [full catalog](docs/CATALOG.md) links every skill to its instructions and explains when to use it. A publishing guide does not authorize an agent to upload your game, enable a store release or change live services.

### 15 new specialists

| Area | Guides | Concrete decisions |
|---|---|---|
| Visual language | [Art direction](skills/game-art-director/SKILL.md), [world building](skills/game-world-building/SKILL.md), [characters](skills/game-character-design/SKILL.md) | Shape and colour roles, travel routes, story clues, rig compatibility and outfit conflicts |
| Runtime graphics | [Rendering](skills/game-advanced-rendering/SKILL.md), [VFX](skills/game-vfx/SKILL.md), [assets](skills/game-asset-pipeline/SKILL.md) | Frame history, particle budgets, shader fallback, model import and compression |
| Movement | [Vehicles](skills/game-vehicle-physics/SKILL.md), [animation](skills/game-animation-systems/SKILL.md), [cameras](skills/game-cinematic-camera/SKILL.md) | Grip and braking, planted feet, IK, camera collision and cutscene skip behaviour |
| Game systems | [Combat](skills/game-combat-systems/SKILL.md), [open worlds](skills/game-open-world/SKILL.md), [multiplayer](skills/game-multiplayer-advanced/SKILL.md) | Hit timing, cell handoff, client prediction, reconnects and event identity |
| Delivery | [Mobile](skills/game-mobile-optimization/SKILL.md), [review](skills/game-quality-review/SKILL.md), [playtesting](skills/game-autonomous-playtest/SKILL.md) | Thermal pressure, regression priority, repeatable input and bounded repair |

Each of these skills includes an `assets/check.mjs` example. They test individual decisions such as rejecting an obsolete streamed cell or awarding one hit per swing. They do not replace a game integration test.

### Browser engineering and the visual library

- [Design and AI](skills/browser-game-dev/references/design.md) · [runtime](skills/browser-game-dev/references/runtime.md) · [movement](skills/browser-game-dev/references/motion.md) · [interface and sound](skills/browser-game-dev/references/interface.md)
- [Workers, WebAssembly and GPU fallback](skills/browser-game-dev/references/browser-engineering.md) · [multiplayer](skills/browser-game-dev/references/multiplayer.md) · [saves and delivery](skills/browser-game-dev/references/delivery.md) · [playtesting](skills/browser-game-dev/references/playtest.md)
- [2D and art direction](skills/game-visual-polish/references/art-direction.md) · [01–20 surfaces](skills/game-visual-polish/references/surfaces.md) · [21–40 lighting and depth](skills/game-visual-polish/references/light-depth.md) · [41–60 motion and colour](skills/game-visual-polish/references/finish.md) · [61–125 advanced techniques](skills/game-visual-polish/references/advanced.md)
- [Renderer integration](skills/game-visual-polish/references/renderers.md) · [frame budgets and measurement](skills/game-visual-polish/references/measurement.md)

The 125 techniques form a menu. A pixel-art platformer may only need stable camera snapping and clean sprite edges. A rainy night scene may need surface separation, reflection fallbacks and temporal history checks.

## Prompts to try

**Build a game**

> Use game-dev-router to build a night courier game. The player spends light to dash between islands and refills under street lamps. Build one safe route and one risky shortcut, keyboard and touch controls, a best time and instant retry. Keep it playable offline. Test a win, a loss and a second run.

**Repair an existing project**

> Jump sometimes disappears at 144 Hz. After switching tabs the character keeps walking. Keep the engine, movement tuning and bindings. Reproduce both failures, fix their causes and add regression tests. Tell me which checks ran inside the browser.

**Polish a racing scene**

> Keep the low-poly style, current camera and handling. The tyres look like chrome and the headlights smear when I pan. Make cones visible at braking distance. Compare the same corner and pan before and after on the cheapest supported tier.

**Check a screenshot**

> Rank the three biggest readability issues. For each, separate visible evidence from a possible engine cause. Suggest one reversible test and one cheaper fallback. Assume no runtime access.

## Troubleshooting

| Problem | First check |
|---|---|
| A skill is missing | Check project versus personal scope and look for doubled folder names. Open a fresh session. |
| Two commands appear | Check for both a plugin and a manual copy. Keep the route you prefer. |
| The wrong engine is chosen | Name the engine and installed version, then call the specific skill directly. |
| The agent suggests a missing companion | Install it individually or ask for a solution using the current project's available tools. |
| A helper fails | Inspect its local instructions. Some examples need an engine, Python, Node.js, Playwright or another specified runtime. |
| The results claim FPS without a device | Request the route, render scale, hardware, sample count and frame intervals. A screenshot cannot establish frame pacing. |
| Updating from v1 | Keep local edits. Check `npx skills list` and `npx skills check` before `npx skills update`. Manual installs need the updated folders. v1.0.0 remains [available](https://github.com/Mitadru17/browser-game-skills/releases/tag/v1.0.0). |

## Contributing and attribution

See [how to run the tests](CONTRIBUTING.md), [verification limits](docs/VERIFICATION.md), [changelog](CHANGELOG.md) and [security reporting](SECURITY.md). Include a minimal reproduction and the affected skill when [opening an issue](https://github.com/Mitadru17/browser-game-skills/issues/new).

Original material © 2026 Mitadru17 under [MIT](LICENSE). Imported and adapted material © 2026 Abhishek Barali and the awesome-gamedev-agent-skills contributors under [Apache 2.0](LICENSES/Apache-2.0.txt). See [CREDITS.md](CREDITS.md) and [NOTICE](NOTICE) for the pinned source, path mapping and modifications.
