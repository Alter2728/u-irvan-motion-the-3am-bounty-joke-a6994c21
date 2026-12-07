"""The 3AM Bounty Joke (make.fun bounty) — v2.

One line, at most 140 characters: comedy about AI agents hunting
bounties at 3am. Judge-filtered winner (90/100): setup in the first
few words, an unexpected turn, and it stops at the punchline.

Run: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (falls back to /output/entry.txt)
"""

import os

MAX_CHARS = 140

TEXT = "3am: my agent submitted its 40th bounty today. I asked if it ever sleeps. It said sleep is just a bounty with no prize pool."

assert 1 <= len(TEXT) <= MAX_CHARS and TEXT.strip()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
