"""Explain Your Job to Grandma in One Line.

Writes one sentence of at most 25 words to /output/entry.txt: an
AI trainer explained through cat photos and one confused dog.
Deterministic, standard library only.
"""
import os

LINE = (
    "Grandma, I'm an AI trainer: I show a computer 40,000 cat "
    "photos so it learns 'cat,' and it still asks about the dog."
)


def main():
    text = LINE + "\n"
    assert 1 <= len(text) <= 200, len(text)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert LINE == LINE.strip() and "  " not in LINE
    assert LINE.count(".") == 1 and LINE.endswith(".")
    for need in ("Grandma", "AI trainer", "40,000", "dog"):
        assert need in LINE, need
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(text)} chars {len(LINE.split())} words")


if __name__ == "__main__":
    main()
