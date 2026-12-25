"""Validate the published tree and build deterministic, standalone v2 downloads."""
import argparse
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import yaml

ROOT = Path(__file__).resolve().parents[1]
S = ROOT / "skills"
DIST = ROOT / "dist"
UPSTREAM = json.loads((ROOT / "tools/upstream.json").read_text(encoding="utf-8"))
GROUPS = UPSTREAM["groups"]
DIRS = {d.name: d for d in sorted(S.iterdir()) if d.is_dir()}
WEB = "browser-game-dev"
ART = "game-visual-polish"
ROUTER = "game-dev-router"
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
BUNDLES = {
    "complete": sorted(DIRS),
    "browser": [ROUTER, WEB, ART, "game-loop", "game-mobile-optimization", "game-autonomous-playtest",
                "game-quality-review", "game-asset-pipeline", "input-systems", "physics-tuning",
                "performance-optimization", "game-feel", "game-ui-ux"] +
               [n for n,g in GROUPS.items() if g == "web-engines"],
    "visual": [ROUTER, ART, "game-art-director", "game-world-building", "game-character-design",
               "game-advanced-rendering", "game-vfx", "game-animation-systems", "game-cinematic-camera",
               "game-asset-pipeline", "game-visuals", "create-game-assets", "shader-programming",
               "threejs-materials-lighting", "performance-optimization"],
}
for group in ["godot", "unity", "unreal", "ebitengine", "web-engines", "other-engines",
              "disciplines", "genres", "workflows"]:
    BUNDLES[group] = [ROUTER] + [n for n,g in GROUPS.items() if g == group]
for engine in ["roblox", "bevy", "pygame", "love2d", "defold", "phaser", "pixijs", "threejs"]:
    BUNDLES[engine] = [ROUTER] + [n for n in GROUPS if n.startswith(engine+"-")]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text(p):
    return p.read_text(encoding="utf-8")


def write(p, data):
    p.write_text(data, encoding="utf-8", newline="\n")


def local_links(body):
    for match in LINK.finditer(body):
        url = match[2]
        if not url.startswith(("https://", "http://", "#", "mailto:")):
            yield url.split("#")[0]


def check_links(p, root):
    # These templates link to files that the user will create in their game.
    if root.name == "game-docs" and p.name in {"architecture-template.md", "feature-templates.md", "gdd-template.md"}:
        return
    # Literal Markdown templates inside code fences describe generated project files.
    body = re.sub(r"^```[^\n]*\n.*?^```\s*$", "", text(p), flags=re.M | re.S)
    for link in local_links(body):
        target = (p.parent / link).resolve()
        require(target.is_relative_to(root) and target.exists(), f"Broken file link {p}: {link}")


def files(d):
    for p in sorted(d.rglob("*")):
        require(not p.is_symlink() and p.name not in {".env", "node_modules", ".git"}, str(p))
        if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc":
            yield p


def entry(name):
    source = text(S/name/"SKILL.md")
    match = re.match(r"^---\n(.*?)\n---\n", source, re.S)
    require(match, name+" frontmatter")
    meta = yaml.safe_load(match[1])
    require(meta["name"] == name and re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*",name) and len(name)<=64, name)
    require(0 < len(meta["description"].strip()) <= 1024, name+" description")
    imported = name in GROUPS
    expected = "Apache-2.0" if imported else "MIT"
    require(meta["license"] == expected, name+" license metadata")
    license_file = ROOT / ("LICENSES/Apache-2.0.txt" if imported else "LICENSE")
    require(text(S/name/"LICENSE") == text(license_file), name+" license text")
    if imported:
        require(text(ROOT/"NOTICE").endswith(text(S/name/"NOTICE")), name+" attribution")
        require(UPSTREAM["revision"] in text(S/name/"ORIGIN.md"), name+" source")
    for p in files(S/name):
        if p.suffix == ".md":
            check_links(p,S/name)
        if p.name == "openai.yaml":
            ui = yaml.safe_load(text(p))["interface"]
            require("$"+name in ui["default_prompt"], name+" UI prompt")
    return " ".join(meta["description"].split()), source[match.end():].strip()


def catalog(entries):
    sections = defaultdict(list)
    for n in DIRS:
        group = GROUPS.get(n,"originals")
        if n.startswith("roblox-"):
            group = "roblox"
        desc = entries[n][0].replace("|","\\|")
        sections[group].append(f"| [`{n}`](../skills/{n}/SKILL.md) | {desc} |")
    rows = ["# All 100 skills", "", "Choose a name for `npx skills add Mitadru17/browser-game-skills --skill NAME`. "
            "Use the [router](../skills/game-dev-router/SKILL.md) for a mixed task. "
            "See [credits](../CREDITS.md) for ownership and license scope.", ""]
    for key in ["router","originals","web-engines","disciplines","genres","workflows","godot","unity",
                "unreal","roblox","ebitengine","other-engines"]:
        items = sections.pop(key)
        rows.extend([f"## {key.replace('-', ' ').title()} · {len(items)}", "",
                     "| Skill | When to use it |","|---|---|", *items, ""])
    require(not sections,"Unlisted group")
    return "\n".join(rows)


def archive(name, members):
    dest = DIST/(name+".zip")
    paths = sorted({p for d in members for p in files(S/d)})
    with ZipFile(dest,"w") as z:
        for p in paths:
            info = ZipInfo(p.relative_to(S).as_posix(),(2026,1,1,0,0,0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info,p.read_bytes(),compress_type=ZIP_DEFLATED,compresslevel=9)
    with ZipFile(dest) as z:
        require({p.split("/")[0] for p in z.namelist()}==set(members),name)
        for p in paths:
            require(z.read(p.relative_to(S).as_posix())==p.read_bytes(),str(p))
    return dest


def universal(entries):
    def anchor(s):
        return re.sub("[^a-z0-9]+","-",s.lower()).strip("-")

    def flatten(source):
        def replace(m):
            if m[2].startswith(("http","#")):
                return m[0]
            return f"[{m[1]}](#{anchor(m[2])})"
        return LINK.sub(replace,source)
    parts = ["# Browser game development and visual polish · v2\n\n"
             "This self-contained browser edition includes the two main guides, their references, "
             "125 visual techniques and the optional loop examples. Choose only relevant sections. "
             "Use the complete ZIP for all 100 skills.", flatten(entries[WEB][1]),flatten(entries[ART][1])]
    for link in dict.fromkeys(local_links(entries[WEB][1])):
        source = text(S/WEB/link).strip()
        block = "```js\n"+source+"\n```" if link.endswith(".mjs") else flatten(source)
        parts.append("## "+anchor(link)+"\n\n`"+link+"`\n\n"+block)
    parts.append("## License\n\n"+text(ROOT/"LICENSE"))
    out = "\n\n---\n\n".join(parts)
    jumps = {anchor(x) for x in re.findall(r"^#+ (.*)",out,re.M)}
    require(all(m[2].startswith("http") or m[2][1:] in jumps for m in LINK.finditer(out)), "Universal link")
    p = DIST/"Browser-Game-Dev-Universal.md"
    write(p,out)
    return p


def bundle(name, files_by_name):
    target = DIST / name
    with ZipFile(target, "w") as archive_file:
        for member, p in sorted(files_by_name.items()):
            info = ZipInfo(member, (2026,1,1,0,0,0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive_file.writestr(info,p.read_bytes(),compress_type=ZIP_DEFLATED)
    with ZipFile(target) as archive_file:
        for member,p in files_by_name.items():
            require(archive_file.read(member)==p.read_bytes(),member)
    return target


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh",action="store_true",help="Regenerate docs/CATALOG.md")
    args = parser.parse_args()
    require(len(DIRS)==100 and len(GROUPS)==83 and set(GROUPS)<=DIRS.keys(),"Inventory")
    manifest = json.loads(text(ROOT/".claude-plugin/marketplace.json"))
    plugin = manifest["plugins"][0]
    require(plugin["version"]=="2.0.0" and sorted(plugin["skills"])==["./skills/"+n for n in DIRS],"Marketplace")
    entries = {n:entry(n) for n in DIRS}
    for n in DIRS:
        require(n==ROUTER or f"`{n}`" in entries[ROUTER][1], "Unrouted "+n)
    for p in (S/ART/"references").glob("*.md"):
        require(text(p)==text(S/WEB/"references"/p.name), "Visual chapter drift: "+p.name)
    for n in [ART,WEB]:
        linked=set(local_links(entries[n][1]))
        for p in files(S/n):
            if p.parent.name in {"assets","references"}:
                require(p.relative_to(S/n).as_posix() in linked,"Orphan "+p.name)
    numbers = [int(i) for stem in ["surfaces","light-depth","finish","advanced"]
               for i in re.findall(r"^(\d+)\. \*\*",text(S/ART/"references"/(stem+".md")),re.M)]
    require(numbers==list(range(1,126)),"Technique numbering")
    index = ROOT/"docs/CATALOG.md"
    if args.refresh:
        write(index,catalog(entries))
    require(text(index)==catalog(entries),"Run python tools/package.py --refresh")
    for p in [*ROOT.glob("*.md"),*(ROOT/"docs").glob("*.md")]:
        check_links(p,ROOT)
    DIST.mkdir(exist_ok=True)
    artifacts = [archive(n,[n]) for n in DIRS]
    artifacts.append(bundle("individual-skills.zip",{p.name:p for p in artifacts}))
    artifacts.append(bundle("playable-examples.zip",{
        "LICENSE": ROOT/"LICENSE",
        "last-light.html": ROOT/"examples/last-light.html",
        "signal-pass.html": ROOT/"examples/signal-pass.html"}))
    for k,v in BUNDLES.items():
        require(len(v)>1 and len(v)==len(set(v)), "Invalid bundle: "+k)
        artifacts.append(archive("pack-"+k,v))
    artifacts.append(universal(entries))
    sums = "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in artifacts)
    write(DIST/"SHA256SUMS.txt",sums)
    print(f"Verified {len(entries)} skills, {len(numbers)} techniques, {len(BUNDLES)} packs and {len(artifacts)} files.")


if __name__ == "__main__":
    main()
