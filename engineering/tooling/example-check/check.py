#!/usr/bin/env python3
"""Checks that an Example app shows every public feature and still matches Base.

usage: check.py --platform ios|android|rn|flutter --root <folder with the Syzygy repos>
exit code: 0 = complete, 1 = something is missing, 2 = the check could not run
"""
import argparse
import json
import re
import sys
from pathlib import Path

LAYERS = {
    "foundation": "Foundation",
    "core": "Core",
    "services": "Services",
    "ui": "UI Libraries",
    "ai": "AI",
}
TITLES_FILE = Path(__file__).with_name("titles.json")
SHOWCASE = {
    "ios": "SyzygyExample/Showcase",
    "android": "app/src/main/java/com/syzygyhub/example/showcase",
    "rn": "src/showcase",
    "flutter": "lib/showcase",
}
EXTENSIONS = {"ios": {".swift"}, "android": {".kt"}, "rn": {".ts", ".tsx"}, "flutter": {".dart"}}
RENAMES = [
    ("SyzygyBase", "SyzygyExample"),
    ("syzygy-base", "syzygy-example"),
    ("syzygy_base", "syzygy_example"),
    ("syzygyhub.base", "syzygyhub.example"),
    ("syzygyhub/base", "syzygyhub/example"),
    ("Syzygy Base", "Syzygy Example"),
]
# One pass, so a comment marker inside a string (such as "https://") is not taken for a comment.
TOKENS = re.compile(
    r'"""(?:.|\n)*?"""'
    r"|'''(?:.|\n)*?'''"
    r"|/\*(?:.|\n)*?\*/"
    r"|//[^\n]*"
    r'|"(?:\\.|[^"\\\n])*"'
    r"|'(?:\\.|[^'\\\n])*'"
)


class CannotRun(Exception):
    pass


def repo(root, folder, platform, name):
    path = root / folder / platform / "src" / f"syzygy-{name}-{platform}"
    if not path.is_dir():
        raise CannotRun(f"missing repo: {path}")
    return path


def sources(folder, platform):
    return [f for f in sorted(folder.rglob("*")) if f.is_file() and f.suffix in EXTENSIONS[platform]]


def code_only(text):
    """The text without comments and plain strings. Code inside interpolated strings is kept."""

    def replace(match):
        token = match.group(0)
        if token.startswith(("//", "/*")):
            return " "
        inside = re.findall(r"\\\(([^\n]*?)\)|\$\{([^}\n]*)\}", token)
        return " " + " ".join(a or b for a, b in inside) + " "

    return TOKENS.sub(replace, text)


def ios_names(path):
    pattern = re.compile(
        r"^(?:@\w+(?:\([^)]*\))? +)*(?:public|open) (?:(?:final|indirect|nonisolated) )*"
        r"(?:struct|class|enum|protocol|actor|typealias|func) (\w+)",
        re.M,
    )
    return {n for f in sources(path / "Sources", "ios") for n in pattern.findall(f.read_text())}


def android_names(path):
    pattern = re.compile(
        r"^(?:public )?(?:(?:data|sealed|enum|open|abstract|value|annotation|fun|inline|suspend|infix|operator|const) )*"
        r"(?:class|interface|object|typealias|val|fun) (?:<[^>]+(?:<[^>]*>)?[^>]*> )?(?:[\w<>?, *]+\.)?(\w+)",
        re.M,
    )
    names = set()
    for main in path.rglob("src/main"):
        if "build" not in main.parts:
            for f in sources(main, "android"):
                names |= set(pattern.findall(f.read_text()))
    return names


def rn_names(path):
    package = json.loads((path / "package.json").read_text())
    exports = package.get("exports") or {".": {}}
    names, seen = set(), set()

    def resolve(base, target):
        spot = (base / target).resolve()
        for option in (spot.with_name(spot.name + ".ts"), spot.with_name(spot.name + ".tsx"), spot / "index.ts", spot / "index.tsx"):
            if option.is_file():
                return option
        raise CannotRun(f"cannot find {target} from {base}")

    def visit(file):
        if file in seen:
            return
        seen.add(file)
        text = file.read_text()
        text = re.sub(r"/\*(?:.|\n)*?\*/|^\s*//[^\n]*", " ", text, flags=re.M)
        names.update(
            re.findall(
                r"^export (?:declare |abstract |async |default )*(?:class|function|const|interface|type|enum) (\w+)", text, re.M
            )
        )
        for body in re.findall(r"^export (?:type )?\{([^}]*)\}", text, re.M):
            for item in body.split(","):
                word = item.replace("type ", "").strip()
                if word:
                    names.add(word.split(" as ")[-1].strip())
        for target in re.findall(r"^export (?:type )?\* from ['\"](\.[^'\"]+)['\"]", text, re.M):
            visit(resolve(file.parent, target))

    for key in exports:
        if key.endswith("package.json"):
            continue
        entry = "index" if key == "." else key[2:]
        visit(resolve(path / "src", "./" + entry))
    return names


def flutter_names(path):
    pattern = re.compile(
        r"^(?:(?:abstract|base|final|sealed|interface|mixin) )*(?:class|mixin|enum|extension type|extension|typedef) (\w+)", re.M
    )
    functions = re.compile(r"^(?!return|typedef|import|export|part)\w[\w<>?, ]* (?:get )?([a-z]\w*)(?:<[^>\n]*>)?(?:\(| =>)", re.M)
    names, seen = set(), {}

    def own(file):
        if file in seen:
            return seen[file]
        seen[file] = set()
        text = file.read_text()
        code = re.sub(r"^\s*//[^\n]*", "", text, flags=re.M)
        found = {n for n in pattern.findall(code) + functions.findall(code) if not n.startswith("_") and n != "on"}
        for part in re.findall(r"^part ['\"]([^'\"]+)['\"];", code, re.M):
            found |= own((file.parent / part).resolve())
        for target, rest in re.findall(r"^export\s+['\"]([^'\"]+)['\"]([^;]*);", code, re.M):
            if ":" in target:
                continue
            inner = own((file.parent / target).resolve())
            show = re.search(r"show ([\w\s,]+?)(?:hide|$)", rest)
            hide = re.search(r"hide ([\w\s,]+?)(?:show|$)", rest)
            split = lambda m: {w.strip() for w in m.group(1).split(",")}
            found |= (inner & split(show)) if show else inner - (split(hide) if hide else set())
        seen[file] = found
        return found

    for file in (path / "lib").glob("*.dart"):
        names |= own(file.resolve())
    return names


NAMES = {"ios": ios_names, "android": android_names, "rn": rn_names, "flutter": flutter_names}


def layer_folder(showcase, layer):
    for child in showcase.iterdir():
        if child.is_dir() and child.name.lower() == layer:
            return child
    return None


def renamed(text):
    """The text with Example's name in place of Base's, and its imports in one order: the name decides their order."""
    for old, new in RENAMES:
        text = text.replace(old, new)
    lines = text.split("\n")
    spots = [i for i, line in enumerate(lines) if line.startswith("import ")]
    for spot, line in zip(spots, sorted(lines[i] for i in spots)):
        lines[spot] = line
    return "\n".join(lines)


def check(platform, root):
    example, base = repo(root, "Example", platform, "example"), repo(root, "Base", platform, "base")
    showcase = example / SHOWCASE[platform]
    coverage_file = example / "showcase-coverage.json"
    if not showcase.is_dir() or not coverage_file.is_file():
        raise CannotRun(f"missing {showcase} or {coverage_file}")
    coverage = json.loads(coverage_file.read_text())
    problems, excused = [], {}
    for item in coverage.get("notShown", []):
        if len(item.get("reason", "").strip()) < 10:
            problems.append(f"no reason given for: {', '.join(item.get('names', []))}")
        for name in item.get("names", []):
            excused[name] = item.get("reason", "")

    used = set()
    for file in sources(showcase, platform):
        used |= set(re.findall(r"\w+", code_only(file.read_text())))

    everything, valid = 0, set()
    for layer, folder in LAYERS.items():
        names = NAMES[platform](repo(root, folder, platform, layer))
        if not names:
            raise CannotRun(f"found no public names in {layer}")
        everything += len(names)
        for name in sorted(names):
            valid.add(f"{layer}.{name}")
            if name not in used and f"{layer}.{name}" not in excused:
                problems.append(f"{layer}: {name} is not shown and has no reason")

    for layer, titles in json.loads(TITLES_FILE.read_text()).items():
        folder = layer_folder(showcase, layer)
        text = "\n".join(f.read_text() for f in sources(folder, platform)) if folder else ""
        for title in titles:
            valid.add(f"title:{layer}/{title}")
            if f'"{title}"' not in text and f"'{title}'" not in text and f"title:{layer}/{title}" not in excused:
                problems.append(f'{layer}: no entry titled "{title}"')

    problems += [f"notShown names something that does not exist: {n}" for n in excused if n not in valid]

    shared = coverage.get("sharedWithBase", [])
    if not shared:
        problems.append("sharedWithBase is empty")
    for name in shared:
        mine, theirs = example / name, base / name
        for old, new in RENAMES:
            if not theirs.is_file():
                theirs = base / name.replace(new, old)
        if not mine.is_file() or not theirs.is_file():
            problems.append(f"shared file is missing: {name}")
        elif renamed(theirs.read_text()) != renamed(mine.read_text()):
            problems.append(f"differs from Base: {name}")
    return problems, everything, len(excused), len(shared)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--platform", required=True, choices=sorted(SHOWCASE))
    parser.add_argument("--root", required=True, type=Path)
    args = parser.parse_args()
    try:
        problems, names, excused, shared = check(args.platform, args.root.resolve())
    except (CannotRun, OSError, ValueError) as error:
        print(f"could not run: {error}")
        return 2
    for problem in problems:
        print(f"MISSING  {problem}")
    print(f"{args.platform}: {names} public names, {excused} with a reason, {shared} files shared with Base, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
