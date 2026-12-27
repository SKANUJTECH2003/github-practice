# Local Markdown checks

Run these commands from the repository root with Python 3.9 or newer.
On Windows, you can substitute `py -3` for `python`.

```sh
python check_docs.py
python check_docs.py README.md
python -m unittest -v
```

The first command scans Markdown files under the current directory. The
second checks a single file. Success is silent. A suspected conflict marker,
unclosed fence or unreadable file returns exit code 1 with a diagnostic.
An empty scan returns 2. Inspect each report before editing anything.

This is a small pre-review check. It ignores markers inside fenced examples
and standalone equals signs used as headings. It does not parse nested
Markdown containers, validate links or modify files.
