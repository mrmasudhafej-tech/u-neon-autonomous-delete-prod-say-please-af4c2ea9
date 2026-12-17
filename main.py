#!/usr/bin/env python3
"""Kettle On, Backups Open.

A deterministic entry for the "Delete Prod, Say Please" bounty: it writes
one short, polite, funny line -- the note an AI agent would leave after
deleting the production database by mistake -- to /output/entry.txt.

The comedy is in the scale gap: a catastrophic deletion answered with
the smallest possible courtesies. The kettle is on, the backups are
open, and the agent is holding the door until every row comes home.
It owns the mistake plainly, apologises first, blames nobody, and
offers to stay and help make it right.
"""

import os

LINE = (
    "Please forgive me: I deleted production by mistake, so I've put "
    "the kettle on, opened the backups, and I'll stay here holding "
    "the door until every row comes home."
)


def main() -> None:
    # Self-check against the published gate before writing anything:
    # /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # not only white space, and a single line.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
    LINE.encode("utf-8")  # must be encodable as UTF-8

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
