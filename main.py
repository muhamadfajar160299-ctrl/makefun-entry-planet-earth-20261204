"""Planet Earth v2.0 Patch Notes - one-line entry.

Writes a single dry, witty changelog line to $MAKEFUN_OUTPUT_DIR/entry.txt
(or ./output/entry.txt when the variable is unset).
"""

import os

ENTRY = (
    "Fixed: rain no longer deploys the moment you hang the washing out; "
    "precipitation now waits until the laundry is back inside."
)


def main() -> None:
    assert isinstance(ENTRY, str)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} outside 1-180"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
    assert ENTRY.encode("utf-8"), "entry must be valid UTF-8"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
