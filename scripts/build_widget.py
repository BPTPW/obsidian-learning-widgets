#!/usr/bin/env python3
"""Print a self-contained Markdown block for one bundled example."""
import argparse
from pathlib import Path
import re

ASSETS = Path(__file__).resolve().parent.parent / "assets"
HTML_FENCES = ("html-preview", "html", "html-block")


def read_example(example):
    source = (ASSETS / "examples" / f"{example}.html").read_text(encoding="utf-8")
    markup, marker, tail = source.partition("\n<script>\n")
    if not marker or not tail.rstrip().endswith("</script>"):
        raise ValueError("Expected one trailing <script> with a root initializer.")
    initializer = tail.rstrip().removesuffix("</script>").strip()
    return markup, initializer


def build(example, renderer):
    css = (ASSETS / "widgets.css").read_text(encoding="utf-8").strip()
    markup, initializer = read_example(example)
    if renderer == "dataviewjs":
        payload = f"<style>\n{css}\n</style>\n{markup}"
        escaped = payload.replace("\\", "\\\\").replace("`", "\`").replace("${", "\${")
        source = (
            "{\n"
            "  const host = dv.container;\n"
            "  const mount = host.ownerDocument.createElement('div');\n"
            f"  mount.innerHTML = `\n{escaped}\n`;\n"
            "  host.append(mount);\n"
            f"  ({initializer})(mount.querySelector('.olw-widget'));\n"
            "}\n"
        )
    else:
        source = (
            f"<style>\n{css}\n</style>\n{markup}\n<script>\n"
            f"({initializer})(document.querySelector('.olw-widget'));\n"
            "</script>\n"
        )
    longest = max((len(match) for match in re.findall(r"`+", source)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}{renderer}\n{source}{fence}\n"


def main():
    examples = sorted(path.stem for path in (ASSETS / "examples").glob("*.html"))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("example", choices=examples)
    parser.add_argument("--renderer", required=True, choices=("dataviewjs", *HTML_FENCES))
    args = parser.parse_args()
    print(build(args.example, args.renderer), end="")


if __name__ == "__main__":
    main()
