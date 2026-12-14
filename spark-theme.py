#!/usr/bin/env python3
"""Turn dsh-tui into "Spark Harness". Run again after updating dsh-tui."""
import json, re, shutil, sys
from pathlib import Path

BUNDLE = Path.home() / ".dsh/profiles/dsh-tui/node_modules/@deepseek-harness-tui/dsh-tui/lib/bundle"


def star():
    """A 40x26 pixel four-point star with two small sparks."""
    grid = [["."] * 40 for _ in range(26)]

    def draw(cx, cy, rx, ry, layers):
        for y in range(26):
            for x in range(40):
                d = (abs(x + .5 - cx) / rx) ** .62 + (abs(y + .5 - cy) / ry) ** .62
                for limit, colour in layers:
                    if d <= limit:
                        grid[y][x] = colour
                        break

    draw(18, 14, 15, 12, [(.55, "W"), (.82, "Y"), (1.05, "O")])
    draw(33, 5, 5, 5, [(.7, "Y"), (1.1, "O")])
    draw(5, 22, 4, 4, [(1.1, "Y")])
    return ["".join(row) for row in grid]


def edit(name, old, new, changes):
    path = BUNDLE / name
    text = changes.get(path) or path.read_text()
    if new in text and old not in text:
        changes[path] = text
        return
    if old not in text:
        sys.exit(f"Not found in {name}: {old!r}. Nothing was changed.")
    changes[path] = text.replace(old, new)


def main():
    changes = {}
    art = "chunks/chunk-KCCG2RJD.js"
    path = BUNDLE / art
    text = path.read_text()
    head, rest = text.split("var WHALE_FRAMES = [", 1)
    frames, tail = rest.split("\n];", 1)
    frames = re.sub(r"rows: \[.*?\]", lambda _: "rows: " + json.dumps(star()), frames, flags=re.S)
    changes[path] = head + "var WHALE_FRAMES = [" + frames + "\n];" + tail
    if "O: [255, 138, 40]" not in changes[path]:
        edit(art, "  Z: [128, 128, 128]\n", "  Z: [128, 128, 128],\n  Y: [255, 214, 64],\n  O: [255, 138, 40]\n", changes)

    edit("chunks/chunk-U7DTL7FC.js", 'deepseek: Object.freeze({ top: "DEEPSEEK", bottom: "HARNESS", plain: "DeepSeek Harness" })',
         'deepseek: Object.freeze({ top: "SPARK", bottom: "HARNESS", plain: "Spark Harness" })', changes)
    edit("chunks/chunk-ZZA7RZOI.js", 'var TOP_WORD = "DEEPSEEK";', 'var TOP_WORD = "SPARK";', changes)
    edit("chunks/chunk-WB3MH6PD.js", "Explore the uncharted!", "Let's build something!", changes)
    plugin = "dsh-adapter/plugin.js"
    edit(plugin, 'var EGG_TOP = "DEEPSEEK";', 'var EGG_TOP = "SPARK";', changes)
    edit(plugin, "\\u{1F40B} ${title}", "\\u26A1 ${title}", changes)
    edit(plugin, '"\\u2726 dsh-TUI"', '"\\u2726 Spark"', changes)
    # Always show the header picture above, not the other whale mascots.
    edit(plugin, 'return id === "deepy" || id === "whaleGirl" ? id : void 0;', "return void 0;", changes)

    for path, text in changes.items():
        backup = path.with_suffix(path.suffix + ".orig")
        if not backup.exists():
            shutil.copy2(path, backup)
        path.write_text(text)
    print("Spark Harness applied.")


main()
