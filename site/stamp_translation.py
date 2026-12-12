"""Write zh_hash into English source files (see guidelines/translation.md).

    python site/stamp_translation.py course/topics/mac/01-new-mac.en.md [...]
    python site/stamp_translation.py            # stamp every .en.md whose zh_hash is pending
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build import source_hash  # noqa: E402


def chinese_source(english):
    return english.with_name(english.name[: -len(".en.md")] + ".md")


def stamp(english):
    chinese = chinese_source(english)
    if not chinese.is_file():
        raise SystemExit(f"找不到对应的中文文件：{chinese}")
    text = english.read_text(encoding="utf-8")
    match = re.match(r"(?s)^---\s*\n(.*?)\n---", text)
    if not match:
        raise SystemExit(f"{english} 缺少 frontmatter")
    value = source_hash(chinese)
    head = match.group(1)
    if re.search(r"(?m)^zh_hash:", head):
        new_head = re.sub(r"(?m)^zh_hash:.*$", f"zh_hash: {value}", head)
    else:
        new_head = head + f"\nzh_hash: {value}"
    english.write_text(text[: match.start(1)] + new_head + text[match.end(1):], encoding="utf-8")
    print(f"{english.relative_to(ROOT)}: zh_hash {value}")


def main(arguments):
    if arguments:
        targets = [Path(argument).resolve() for argument in arguments]
    else:
        targets = [
            path for path in sorted((ROOT / "course").rglob("*.en.md"))
            if re.search(r"(?m)^zh_hash:\s*pending\s*$", path.read_text(encoding="utf-8"))
        ]
    for target in targets:
        if not target.name.endswith(".en.md"):
            raise SystemExit(f"只能给英文文件写指纹：{target}")
        stamp(target)


if __name__ == "__main__":
    main(sys.argv[1:])
