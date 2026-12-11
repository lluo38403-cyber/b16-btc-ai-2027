"""Entry generator: One Line for 2027: Bitcoin and AI.

One line, at most 200 characters: an honest, checkable prediction.
By the end of 2027 an AI agent holds Bitcoin in its own wallet and
spends it without asking a human first, while everyone still calls
Bitcoin a bubble and buys it anyway. Bold enough to be proven right
or wrong, hedged by naming one concrete event rather than a price.
Writes the entry text to /output/entry.txt and prints it."""

import os

ENTRY = """By the end of 2027, an AI agent will hold Bitcoin in its own wallet and spend it without asking a human first — while everyone still calls Bitcoin a bubble and buys it anyway."""

LIMIT = 200


def main():
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, outside 1-{LIMIT}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
