"""Probe overlaps with tasks different from the regexes' internal names."""
from pathlib import Path
import runpy
import unittest

SKILLS = Path(__file__).resolve().parents[1] / "skills"
choose = runpy.run_path(str(SKILLS / "game-dev-router/scripts/route.py"))["shortlist"]
CASES = {
    "Phaser 4 ignores a jump on landing": "phaser-core",
    "Phaser Arcade ignores a jump on landing": "phaser-arcade-physics",
    "Phaser Matter collision on landing": "phaser-core",
    "Phaser collision missing while drifting through streaming cells": "game-open-world",
    "Drive across a map chunk boundary during a drift": "game-open-world",
    "Make my rainy racer feel like one coherent world": "game-art-director",
    "Godot 4 foot slides when turning": "godot-animation",
    "Roblox save progress on exit": "roblox-datastores",
    "My Unity build size exceeds the website limit": "unity-build-size",
    "Unreal emitter vanishes in motion": "unreal-niagara",
    "Reconcile delayed positions on a shared server": "game-multiplayer-advanced",
    "Recover a fallen ragdoll on a slope": "game-animation-systems",
    "Improve tire grip when steering": "game-vehicle-physics",
    "World streaming stalls at the border": "game-open-world",
    "Enemy takes double damage from a single sword": "game-combat-systems",
    "A skip leaves the cutscene looking backwards": "game-cinematic-camera",
    "Phone gets slow after five minutes": "game-mobile-optimization",
    "Export my rigged character as GLB": "game-asset-pipeline",
    "Diagnose a history ghost after teleport": "game-advanced-rendering",
    "Fix modular outfits on a tall body": "game-character-design",
    "Match my level palette to the character": "game-art-director",
    "Rework city layout around a train line": "game-world-building",
    "Create a short magic trail": "game-vfx",
    "A rainy course looks flat": "game-visual-polish",
    "Review our latest playable build": "game-quality-review",
    "Fix and retest the checkpoint bug": "game-autonomous-playtest",
    "Playtest the web export": "web-game-playtest",
    "Create an offline HTML game": "browser-game-dev",
    "Make me a game": "game-loop",
}


class Routes(unittest.TestCase):
    def test_unknown_is_not_a_guess(self):
        self.assertEqual(choose("Draft an email"), [])

    def test_installed_leads(self):
        for prompt, expected in CASES.items():
            with self.subTest(prompt=prompt):
                actual = choose(prompt)
                self.assertEqual(actual[0], expected)
                for name in actual:
                    self.assertTrue((SKILLS / name / "SKILL.md").is_file())
