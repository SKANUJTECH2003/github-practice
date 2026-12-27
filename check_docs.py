"""Check UTF-8 Markdown for unresolved Git conflicts and unclosed code fences.

Run python check_docs.py from the repository root or supply Markdown paths.
Only top-level backtick and tilde fences are supported. Examples inside
fenced blocks may contain literal conflict markers.
"""
import re
import sys
from pathlib import Path

OPEN = re.compile(r" {0,3}(`{3,}|~{3,})(.*)")
MARKER = re.compile(r"^(?:<{7,}|>{7,}|={7,}|[|]{7,})(?:\s|$)")


def problems(text):
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        if fence:
            if re.fullmatch(r" {0,3}" + fence[0] + "{" + str(len(fence)) + r",}[ \t]*", line):
                fence = None
            continue
        match = OPEN.fullmatch(line)
        if match and not (match[1][0] == "`" and "`" in match[2]):
            fence = match[1]
            start = number
        elif MARKER.match(line) and not line.startswith("="):
            # A standalone row of equals signs is also a valid Markdown heading.
            yield number, "possible Git conflict marker"
    if fence:
        yield start, "unclosed code fence"


def main(paths):
    if not paths:
        print("No Markdown files found", file=sys.stderr)
        return 2
    failed = False
    for path in paths:
        try:
            text = path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as error:
            print(f"{path}: {error}", file=sys.stderr)
            failed = True
            continue
        for number, message in problems(text):
            print(f"{path}:{number}: {message}", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    files = [Path(p) for p in sys.argv[1:]] or sorted(
        p for p in Path(".").rglob("*.md") if ".git" not in p.parts
    )
    sys.exit(main(files))
