"""Optional local hint for frequent overlapping tasks. No reads, installs or writes."""
import json
import re
import sys

RULES = [
    (r"(chunk boundar|chunk seam|streaming cells|world partition|origin rebas|chunk load|world streaming)", "game-open-world"),
    (r"(coherent world|visual consistency|inconsistent art|mixed art styles)", "game-art-director"),
    (r"phaser.*matter|matter.*phaser", "phaser-core physics-tuning"),
    (r"phaser.*arcade.*(jump|colli|bounce|velocity)", "phaser-arcade-physics"),
    (r"phaser.*(jump|colli|bounce|velocity)", "phaser-core physics-tuning"),
    (r"godot.*(foot slid|root motion|animation|animationtree)", "godot-animation game-animation-systems"),
    (r"roblox.*(datastore|save progress)", "roblox-datastores"),
    (r"unity.*(build size|too large|download size)", "unity-build-size"),
    (r"unreal.*(niagara|emitter)", "unreal-niagara"),
    (r"(matchmak|reconcil|prediction|rollback net|reconnect)", "game-multiplayer-advanced"),
    (r"(\bik\b|foot slid|ragdoll|root motion|foot plant)", "game-animation-systems"),
    (r"(suspension|braking|drifting|tire grip|tyre grip|sliding car)", "game-vehicle-physics"),
    (r"(parry|melee|hit twice|double damage|combo window)", "game-combat-systems"),
    (r"(cutscene|camera rail|camera handoff|dolly shot)", "game-cinematic-camera"),
    (r"(thermal|phone.*slow|mobile.*(lag|hot|heat|latency))", "game-mobile-optimization"),
    (r"(asset pipeline|export.*(glb|gltf)|blender to|mesh compression)", "game-asset-pipeline"),
    (r"(temporal reconstruction|render graph|history ghost|screen.space gi)", "game-advanced-rendering"),
    (r"(modular outfit|character silhouette|character rig|facial pose)", "game-character-design"),
    (r"(art direction|palette|visual language)", "game-art-director"),
    (r"(village layout|environmental storytelling|city layout|world building)", "game-world-building"),
    (r"(impact effect|particle burst|magic trail|smoke effect)", "game-vfx"),
    (r"(plastic|looks flat|chrome tyres|chrome tires|lighting polish)", "game-visual-polish"),
    (r"(quality audit|review.*game|review.*build)", "game-quality-review"),
    (r"(fix and retest|repair cycle|repeat.*playtest)", "game-autonomous-playtest"),
    (r"(playtest.*(html|browser|web)|(html|browser|web).*playtest)", "web-game-playtest"),
    (r"(browser game|canvas game|offline html game)", "browser-game-dev"),
    (r"(make|build|create) (me )?a game\b", "game-loop"),
]


def shortlist(task):
    for pattern, names in RULES:
        if re.search(pattern, task.casefold()):
            return names.split()
    return []


if __name__ == "__main__":
    print(json.dumps(shortlist(" ".join(sys.argv[1:]))))
