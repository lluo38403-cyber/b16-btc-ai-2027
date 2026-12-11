"""Bitcoin and AI in 2027 — one-line entry for make.fun.

The brief asks for a one-line prediction about Bitcoin and AI by
the end of 2027. The entry below imagines the milestone everyone
argues about — an AI agent holding its own Bitcoin and spending it
without asking a human — arriving quietly, while the public debate
stays exactly where it is: people still call Bitcoin a bubble and
still buy it anyway. The punchline is the contradiction, not the
technology.

The script only validates the line and writes it to entry.txt.
It makes no network calls, so the prediction is filed exactly
as written above — no API, no wallet, no bubble involved.
"""

import os

ENTRY = """By the end of 2027, an AI agent will hold Bitcoin in its own wallet and spend it without asking a human first — while everyone still calls Bitcoin a bubble and buys it anyway."""

LIMIT = 200


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry must be 1-{LIMIT} characters, got {len(text)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"Characters: {len(text)}")
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
