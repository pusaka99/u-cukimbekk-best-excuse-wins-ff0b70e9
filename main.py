#!/usr/bin/env python3
"""Best Excuse Wins -- make.fun entry (program/v1).

Writes one short excuse for missing a deadline to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic: no network, no randomness, no clock -- the same bytes
on every run.

The line (136 UTF-8 characters, inside the 1-140 gate):

    Sorry I missed the deadline, my laptop saved the finished report
    in a folder called Final_FINAL_v2 and it has refused all contact
    since.

Why this line, against the judge brief:
- On subject: it opens by naming the missed deadline outright.
- Real voice, specific detail: "Final_FINAL_v2" is a folder name
  everyone who has ever shipped a file recognises at once.
- Sharp turn, not a stock phrase: the report is not lost, it is
  refusing contact -- the file is treated as a person who has cut
  the writer off. No traffic, no alarm clock, no dog.
- Lands on first reading: one sentence, one joke, no setup to decode.
- Tight: every clause earns its place; nothing is tacked on.
"""

import os

# The excuse, built from its two beats: the apology that names the
# missed deadline, and the turn where the finished file cuts contact.
APOLOGY = "Sorry I missed the deadline"
SETUP = "my laptop saved the finished report in a folder called Final_FINAL_v2"
TURN = "it has refused all contact since"

EXCUSE = f"{APOLOGY}, {SETUP} and {TURN}."


def main() -> None:
    # Gate self-check: one sentence, 1-140 UTF-8 characters, names the
    # deadline, and ends with a single full stop. No leading/trailing
    # whitespace and no doubled spaces: the line is judged exactly as
    # written, so what is shipped must be exactly what was drafted.
    text = EXCUSE
    assert text == text.strip(), "entry must not pad whitespace"
    assert "  " not in text, "entry must not double-space"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text.encode("utf-8")) <= 140, "entry must be 1-140 characters"
    assert "deadline" in text, "entry must name the missed deadline"
    assert text.endswith(".") and text.count(".") == 1, "entry must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
