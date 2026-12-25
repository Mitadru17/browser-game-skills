# Contributing

A useful contribution helps an agent make a better game decision or catch a failure. Start with an example prompt, the behaviour you saw, and what would make the answer or implementation better. Use a minimal project or a small original snippet when possible.

## Where to edit

- For gameplay, input, browser delivery or testing, edit the relevant chapter in `skills/browser-game-dev/references/`.
- For a visual chapter, edit `skills/game-visual-polish/references/` and copy the changed file into `skills/browser-game-dev/references/` with the same name. Both packages must work after being downloaded separately.
- Each chapter or asset needs a direct relative link from its package's `SKILL.md`. Keep the entry point short enough to scan and put detailed procedures in the chapters.
- For a new rendering technique, include a symptom, a reversible intervention, a way to evaluate the change in motion and a fallback where relevant. Update the numbering, documentation and packaging check if the total changes.
- For runtime changes, add a regression test that fails without the change. State any assumptions about clock units, browser APIs and device support.

## Local checks

From the repository root, use Python 3.10+ and Node.js 20+.

```sh
python tools/package.py
node --test skills/browser-game-dev/assets/loop.test.mjs
```

On systems where the executable is named `python3`, substitute that name. The packaging check uses only the Python standard library. It validates the repository's simple metadata layout, local links, shared chapters, marketplace paths, numbered techniques and license copies. It then builds and reopens each ZIP, assembles the single-file Markdown guide and writes checksums under `dist/`. Build artifacts stay out of Git.

With the relevant clients installed, you can also test discovery from the repository root:

```sh
npx skills add . --list
claude plugin validate .claude-plugin/marketplace.json --strict
```

## Review a change

Try one relevant prompt from the README in a fresh project. For a visual fix, include matched captures or explain why only static review was possible. For an installation problem, include the client version, installation scope and actual directory layout. Remove private paths, credentials and proprietary files. Keep pull requests focused. By contributing, you agree to distribute the contribution under the repository's MIT license.

## Maintainer release checklist

Update the marketplace version, changelog and pinned README links together. Run the checks from a clean checkout. Tag the tested commit. Attach both skill ZIPs, the universal Markdown file and `SHA256SUMS.txt` to a GitHub release. Verify anonymous download and test an install from the public URL in an empty project before announcing it.
