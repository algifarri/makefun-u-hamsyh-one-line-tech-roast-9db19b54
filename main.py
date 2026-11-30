#!/usr/bin/env python3
"""One-Line Tech Roast — make.fun entry.

Writes one line roasting AI hallucination to /output/entry.txt.
Deterministic, standard library only.
"""

import os

LINE = "I asked the AI for a source and it cited a paper it wrote in its sleep."
# The line is 71 characters, well inside the competition's 160-character cap.
# Target: AI confidently hallucinating fake citations — a specific,
# recognisable failure, with the snap landing on "in its sleep".


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
