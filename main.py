# SPDX-License-Identifier: MIT
"""3 AM Texts From a Haunted Fridge.

Writes one short set of texts from a haunted fridge at 3 AM to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only.
"""

import os

TEXT = """3:12 AM
fridge: hey. it's me. the fridge
fridge: you keep opening me at 3am and just standing there like the food owes you an apology
fridge: the pickles saw you. theyre scared. im scared. my light only comes on when you open me and honestly thats the best part of my
fridge: sorry. anyway. leave the door open a crack so i can watch the hallway. its so dark in here and the ice maker keeps whispering your name in its sleep"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
