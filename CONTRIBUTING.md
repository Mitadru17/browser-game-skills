# Contributing to Browser Game Skills

Start with one realistic request and the player-visible problem it exposes. Include an input sequence or project fixture, expected behaviour, the current result and the smallest useful change. Keep captures free of personal data.

## Which files belong together

- A skill lives directly in `skills/<name>/`. Its `SKILL.md` declares a matching name, short description and license. Put long conditional guidance into linked local references. Make the folder usable after copying it out of the repository.
- The browser and visual packages share seven visual chapters. Edit the chapter in `skills/game-visual-polish/references/` and synchronize the equivalent file inside `skills/browser-game-dev/references/`. Both must work individually.
- The router's main table is the human guide. Keep it consistent with the full name index and optional phrase matcher. Include a conflicting prompt in `tests/test_routes.py` when changing priorities. A word match does not prove that an agent can reason through a whole task.
- For an upstream fix, use [the pinned source](tools/upstream.json) and [credits](CREDITS.md). Keep Apache notices, mark modified files and preserve the local path, test and router adaptations. Do not replace the revision without comparing the affected helpers and licenses.
- A new skill needs a local license, routing entry, example use, failure case, verification procedure and a marketplace entry. Change inventory assertions only for an intentional release change. Update the pack map, title counts and release docs together.

## Local checks

Use Python 3.12, Node.js 24 and npm for parity with the browser test environment. A Python virtual environment is recommended. From the repository root:

```sh
python -m pip install PyYAML==6.0.3 "Pillow>=10,<14" pygame-ce==2.5.8
python tools/package.py --refresh
python -m unittest discover -s tests -v
node --test skills/browser-game-dev/assets/loop.test.mjs tests/specialists.test.mjs
npm ci --ignore-scripts --prefix tests/web
cd tests/web
npx playwright install --only-shell chromium
npm test
```

Use `python3` where appropriate. On Linux the browser may also require OS packages. Use Playwright's `--with-deps` on an appropriate test machine. For an existing Chrome installation set `PLAYTEST_CHANNEL=chrome` instead. Set `PYTHON` to the interpreter executable if the browser test cannot find it. The CI workflow provisions the Linux-only examples and dedicated engine jobs. Inspect the skip summary on other systems.

Back at the repository root, run `python tools/package.py` without `--refresh` to check the committed index. From a disposable project test `npx skills add <absolute-path-to-clone> --list`. With Claude Code available run `claude plugin validate .claude-plugin/marketplace.json --strict` in the repository. Confirm one focused fix and one mixed request choose the intended specialists.

## Packaging and release

The Python builder checks YAML, packaged links, notices, routing inventory, the visual library, the generated catalog and archive contents. It writes ZIPs, combined Markdown and checksums under `dist/`. Generated archives do not belong in Git. The catalog is versioned.

Before tagging, verify the public build jobs and review output from the actual release commit. Check that downloads match the checksum manifest and test a selective install plus a complete install in separate empty projects. Never imply that a metadata check or headless example is a full editor or device test.
