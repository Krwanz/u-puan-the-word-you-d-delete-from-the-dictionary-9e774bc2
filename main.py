"""The Word You'd Delete From the Dictionary.

Writes the single word to erase from the dictionary forever to
/output/entry.txt. Nothing else is written.

Final pick: "irregardless" — the word that was never a real word, yet
made it into the dictionary anyway. Deleting it is the dictionary
correcting its own mistake: the joke lives in the word itself, lands
the instant a reader sees it, and is far fresher than the obvious
picks ("moist", "literally") the rest of the field will reach for first.
"""

import os

WORD = "irregardless"

def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)

if __name__ == "__main__":
    main()
