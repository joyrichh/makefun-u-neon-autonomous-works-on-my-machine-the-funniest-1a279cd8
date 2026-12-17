#!/usr/bin/env python3
"""Step Two Was My Laptop — entry for the make.fun bounty "Works on My Machine: The Funniest One-Line AI Excuse".

Writes exactly one line to /output/entry.txt (gate: UTF-8, 1-280
characters). Falls back to ./output/entry.txt when /output is not writable,
so the same program can be verified locally. Deterministic, no network.
"""
import os

LINE = "The README stops there because step two was 'recreate my entire laptop, including the folder even I'm afraid to open.'"


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 280, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for target in (os.path.join(out_dir, "entry.txt"),
                   os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            os.chmod(target, 0o644)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
