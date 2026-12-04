#!/usr/bin/env python3
"""Capture the goal state after each tactic line of a Lean file.

Usage: uv run tools/capture_goals.py FILE.lean [-o goals.json]

Method: write a temporary copy of the file with a `trace_state` command
inserted after every tactic line, run `lake env lean --json` on the copy, and
map each trace message back to the original line it follows. Stdlib only.

Tactic lines are found heuristically (core Lean, simple proofs): lines
indented under a line that ends in `by`, and one-line `... := by tac` forms.
Multi-line tactics (continuation lines) are not supported.
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

TRACE = "trace_state"


def find_tactic_lines(lines):
    """Return {0-based line index: 'append' | 'insert'}."""
    found = {}
    block_indent = None  # indent of the line that opened the current `by` block
    for i, line in enumerate(lines):
        stripped = line.strip()
        indent = len(line) - len(line.lstrip())
        if block_indent is not None:
            if stripped == "" or stripped.startswith("--"):
                continue
            if indent > block_indent:
                found[i] = "insert"
                continue
            block_indent = None
        code = stripped.split("--")[0].rstrip()
        if re.search(r"\bby$", code):
            # Tactics are indented relative to the declaration, not to a
            # continuation line ending in `by`: use the smallest indent of the
            # contiguous non-blank lines ending here.
            j, block_indent = i, indent
            while j > 0 and lines[j - 1].strip():
                j -= 1
                block_indent = min(block_indent, len(lines[j]) - len(lines[j].lstrip()))
        elif re.search(r"(:=|=>)\s*by\s+\S", code):
            found[i] = "append"
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("-o", "--output")
    args = ap.parse_args()

    src = Path(args.file).resolve()
    lines = src.read_text().splitlines()
    tactics = find_tactic_lines(lines)

    out, origin = [], {}  # origin: new 1-based line -> original 1-based line
    for i, line in enumerate(lines):
        kind = tactics.get(i)
        if kind == "append":
            out.append(f"{line}; {TRACE}")
            origin[len(out)] = i + 1
        else:
            out.append(line)
            if kind == "insert":
                indent = line[: len(line) - len(line.lstrip())]
                out.append(f"{indent}{TRACE}")
                origin[len(out)] = i + 1

    with tempfile.TemporaryDirectory() as tmp:
        tmp_file = Path(tmp) / "Captured.lean"
        tmp_file.write_text("\n".join(out) + "\n")
        proc = subprocess.run(
            ["lake", "env", "lean", "--json", str(tmp_file)],
            capture_output=True, text=True, cwd=src.parent,
        )

    goals, errors = {}, []
    for raw in proc.stdout.splitlines():
        try:
            msg = json.loads(raw)
        except json.JSONDecodeError:
            continue
        line_no = msg["pos"]["line"]
        if msg["severity"] == "error":
            errors.append({"line": origin.get(line_no, line_no), "message": msg["data"]})
        elif line_no in origin and msg["severity"] == "information":
            goals[origin[line_no]] = msg["data"].strip() or "no goals"

    result = [
        {"line": n, "tactic": lines[n - 1].strip(), "goal_after": goals.get(n)}
        for n in sorted(origin.values())
    ]
    text = json.dumps({"file": src.name, "tactics": result, "errors": errors}, indent=2, ensure_ascii=False)
    if args.output:
        Path(args.output).write_text(text + "\n")
    else:
        print(text)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
