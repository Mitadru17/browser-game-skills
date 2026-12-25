# Authors and licenses

Browser Game Skills v2.0 is a collection maintained by [Mitadru17](https://github.com/Mitadru17). The original browser and visual guides, 15 new specialists, two playable examples, illustration, original tests, release tooling and documentation are under the [MIT license](LICENSE). The visual library grew from a user-supplied outline. Third-party names and linked engines remain the property of their respective holders.

## Apache 2.0 components

This release integrates [awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/2edd54a2af7234030770e862b155057df79988be) by [Abhishek Barali](https://github.com/AbhishekBarali) and contributors. Copyright 2026 Abhishek Barali and the awesome-gamedev-agent-skills contributors. The upstream project is independent. No endorsement is implied.

- [Source revision and complete path mapping](tools/upstream.json) identify the 82 specialist folders and the router. For group G and name N, the original path is `skills/G/N/` and this project uses `skills/N/`. The original `router/` is now `skills/game-dev-router/`.
- Retain the [Apache License, Version 2.0](LICENSES/Apache-2.0.txt) and the [original attribution](NOTICE). Each imported folder carries its own LICENSE, NOTICE and ORIGIN.md so a standalone copy retains this information.
- Changes include flattened paths, explicit license fields, renamed router references, expanded routing decisions and a local shortlist script. The orchestration changes inside the adapted router are distributed with it under Apache 2.0. Engine-specific documentation and runnable examples remain credited to upstream.
- The regression suites in `tests/test_*.py` other than `test_routes.py`, the Phaser, playtest and renderer tests in `tests/web/`, their local PNG fixture, npm test manifests and the CI workflow derive from the same Apache-licensed revision. We adapted paths, jobs and dependencies for this collection. The optional third-party runtimes used by tests have separate licenses.

The MIT license at the repository root covers original material only. Keep the relevant notices when redistributing a subset or a mixed pack. Skills provide tooling and guidance. They do not grant rights to third-party game content.
