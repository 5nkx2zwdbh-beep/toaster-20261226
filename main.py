#!/usr/bin/env python3
"""Make.fun contest entry: a toaster excusing burning breakfast black.

This entry uses a petty, self-righteous first-person toaster voice that
reframes charred breakfast not as a malfunction, but as a deliberate favor.
Rather than relying on generic "you turned me up too high" or "enjoy your
charcoal" jokes, it weaves all three concrete grudges into one causal chain:
the reckless setting dial ("6"), the owner's distracted phone-scrolling habit,
and the chronically neglected crumb tray ("since Easter").

By saving the comedic turn for the back half, the sentence opens like a blunt
kitchen accusation and pivots into an absurdly polite alibi. Grounding the
grudge in specific domestic details beats vague anthropomorphism because every
reader immediately recognizes both the unemptied tray and the unattended pop-up.
"""

import os
from pathlib import Path

# Revision: tightened "left/toast/just matched/haven't cleaned" to
# "cranked/brioche/color-matched/you've ignored" to cut filler and sharpen the petty punchline.
LINE = (
    "You cranked my dial to 6 and walked off to scroll, so I didn't burn your "
    "brioche black; I color-matched it to the crumb tray you've ignored "
    "since Easter."
)


def check_line(line: str) -> None:
    """Validate contest constraints on the single-line entry."""
    assert line.strip(), "Line must not be empty"
    assert "\n" not in line and "\r" not in line, "Line must be a single line"
    assert len(line) <= 160, f"Line exceeds 160 characters: {len(line)}"
    assert not (
        line.startswith('"') and line.endswith('"')
    ), "Do not wrap the whole line in quotes"
    assert "crumb tray" in line.lower(), "Expected keyword 'crumb tray'"
    assert "dial" in line.lower(), "Expected keyword 'dial'"


def main() -> None:
    """Validate LINE and write it to entry.txt in the target output folder."""
    check_line(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
