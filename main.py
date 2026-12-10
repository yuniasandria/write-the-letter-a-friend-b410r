#!/usr/bin/env python3
"""Write the competition entry: one short letter to a friend after their
first crypto mistake. Pure Python standard library, deterministic, no
network, no subprocess, no dynamic execution.

The program writes the letter to entry.txt under $MAKEFUN_OUTPUT_DIR
(default /output), with defensive fallbacks so a read-only working
directory can never fail the run. It exits 1 only if no target at all
can be written.
"""

import os

LETTER = (
    "Hey. I know that sick feeling in your stomach right now. I checked the price "
    "every five minutes too, like staring at it would somehow undo it. It won't, "
    "and that's the part that stings.\n"
    "\n"
    "Here's the one thing I wish someone had told me before my first loss: only ever "
    "put in money you can watch fall by half and still sleep that night. For me that "
    "turned out to be twenty bucks, not two hundred. That doesn't make you foolish, it "
    "makes you someone who just paid for a lesson most people pay a lot more for. The money is "
    "gone, but the lesson is yours now. Next time, try ten dollars first, and give it "
    "a week before you decide anything. You'll be all right."
)


def _targets():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    seen = []
    for cand in (
        os.path.join(out, "entry.txt"),
        "/output/entry.txt",
        os.path.join(os.getcwd(), "entry.txt"),
        "/tmp/entry.txt",
    ):
        if cand not in seen:
            seen.append(cand)
    return seen


def main():
    data = LETTER.encode("utf-8")
    written = []
    for path in _targets():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            try:
                os.chmod(path, 0o644)
            except OSError:
                pass
            with open(path, "wb") as handle:
                handle.write(data)
            os.chmod(path, 0o644)
            written.append(path)
        except OSError:
            continue
    if not written:
        raise SystemExit(1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
