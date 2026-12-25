"""Check the two portable skills and assemble release downloads with Python 3.10+."""
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
FULL = ROOT / "skills/browser-game-dev"
VISUAL = ROOT / "skills/game-visual-polish"
SKILLS = (FULL, VISUAL)
LINK = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")


def read(path):
    return path.read_text(encoding="utf-8")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def local_paths(text):
    for match in LINK.finditer(text):
        url = match[2]
        if not url.startswith(("https://", "#")):
            yield url.split("#", 1)[0]


def check_links(path, boundary):
    text = read(path)
    require(text.count("```") % 2 == 0, f"Unclosed code block in {path}")
    for link in local_paths(text):
        target = (path.parent / link).resolve()
        require(target.is_relative_to(boundary) and target.exists(),
                f"Invalid link in {path}: {link}")


def files(folder):
    result = []
    for path in sorted(folder.rglob("*")):
        require(not path.is_symlink(), f"Symlink in package: {path}")
        if path.is_file():
            require(path.name == "LICENSE" or path.suffix in {".md", ".mjs", ".yaml"},
                    f"Unexpected package file: {path}")
            result.append(path)
    return result


def check_skill(folder):
    source = read(folder / "SKILL.md")
    # The two entries use single-line, unquoted scalars only.
    match = re.match(r"^---\n(.*?)\n---\n", source, flags=re.S)
    require(match, f"Missing frontmatter in {folder.name}")
    fields = dict(line.split(": ", 1) for line in match[1].splitlines())
    require(fields["name"] == folder.name and fields["license"] == "MIT", folder.name)
    require(1 <= len(fields["description"].strip()) <= 1024, "Invalid description")
    require(read(folder / "LICENSE") == read(ROOT / "LICENSE"), "License mismatch")
    require("$" + folder.name in read(folder / "agents/openai.yaml"), "Check invocation")
    links = set(local_paths(source))
    for path in files(folder):
        if path.suffix == ".md":
            check_links(path, folder)
        if path.parent.name in {"references", "assets"}:
            require(path.relative_to(folder).as_posix() in links, f"Unlisted file: {path}")
    return source[match.end():].strip()


def package(folder):
    path = DIST / (folder.name + ".zip")
    members = {p.relative_to(folder.parent).as_posix(): p.read_bytes() for p in files(folder)}
    with ZipFile(path, "w", compression=ZIP_DEFLATED) as archive:
        for name, data in members.items():
            archive.writestr(name, data)
    with ZipFile(path) as archive:
        require(archive.testzip() is None, f"Corrupt ZIP: {path}")
        require(set(members) == set(archive.namelist()), "Missing member")
        for name, data in members.items():
            require(archive.read(name) == data, f"Archive mismatch: {name}")
    print(f"{path.name}: {len(members)} files")
    return path


def slug(text):
    return re.sub("[^a-z0-9]+", "-", text.lower()).strip("-")


def flatten(source):
    def replace(match):
        url = match[2]
        if url.startswith(("https://", "#")):
            return match[0]
        return f"[{match[1]}](#{slug(url.removeprefix('../'))})"
    return LINK.sub(replace, source)


def universal(full, visual):
    parts = [
        "# Browser game development and visual polish\n\n"
        "Use [Browser game development](#browser-game-development) for game projects "
        "or [Game visual polish](#game-visual-polish) for a scene review. "
        "Follow the relevant chapters. All referenced local files appear below. "
        "The two JavaScript sections can be saved using their displayed filenames.",
        flatten(full), flatten(visual)
    ]
    for name in dict.fromkeys(local_paths(full)):
        source = read(FULL / name).strip()
        if name.endswith(".mjs"):
            source = "```js\n" + source + "\n```"
        else:
            source = flatten(source)
        parts.append(f"## {slug(name)}\n\n`{name}`\n\n{source}")
    parts.append("## License\n\n" + read(ROOT / "LICENSE").strip())
    text = "\n\n---\n\n".join(parts) + "\n"
    anchors = {slug(title) for title in re.findall(r"^#+ (.*)", text, re.M)}
    for match in LINK.finditer(text):
        url = match[2]
        require(url.startswith("https://") or
                (url.startswith("#") and url[1:] in anchors), f"Broken jump: {url}")
    path = DIST / "Browser-Game-Dev-Universal.md"
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def main():
    for path in ROOT.glob("*.md"):
        check_links(path, ROOT)
    manifest = json.loads(read(ROOT / ".claude-plugin/marketplace.json"))
    entries = manifest["plugins"][0]["skills"]
    require({(ROOT / x).resolve() for x in entries} == set(SKILLS), "Marketplace paths")
    full, visual = [check_skill(folder) for folder in SKILLS]
    for folder, count in ((FULL, 13), (VISUAL, 6)):
        require(len(list((folder / "references").glob("*.md"))) == count, "Chapter count")
    for path in (VISUAL / "references").glob("*.md"):
        require(read(path) == read(FULL / "references" / path.name), f"Out of sync: {path}")
    numbers = []
    for chapter in ("surfaces", "light-depth", "finish"):
        source = read(VISUAL / "references" / (chapter + ".md"))
        numbers.extend(int(n) for n in re.findall(r"^(\d+)\. \*\*", source, re.M))
    require(numbers == list(range(1, 61)), "Expected techniques 01 to 60 in order")
    DIST.mkdir(exist_ok=True)
    artifacts = [package(folder) for folder in SKILLS] + [universal(full, visual)]
    checks = "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n"
                     for p in artifacts)
    (DIST / "SHA256SUMS.txt").write_text(checks, encoding="utf-8", newline="\n")
    print("Verified two skills, 13 chapters, 60 techniques and release files.")


if __name__ == "__main__":
    main()
