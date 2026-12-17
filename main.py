#!/usr/bin/env python3
"""Write the one-line entry for the Delete Prod, Say Please bounty."""

import os

LINE = (
    "Please forgive me: I deleted production by mistake, so I've put "
    "the kettle on, opened the backups, and I'll stay here holding "
    "the door until every row comes home."
)


def main() -> None:
    """Validate the line against the gate, then write it out."""
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
