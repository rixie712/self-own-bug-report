"""Self-Incriminating Bug Lines entry, revised after team review.

The reporter must be obviously at fault in one breath: three discard
clicks plus typing DELETE leaves nobody else to blame.
"""

import os

LINE = (
    "BUG: App deleted my unsaved work after I clicked 'Discard changes' "
    "three times and typed DELETE to confirm."
)


def main() -> None:
    # Guard edit in the submit session: keep the three clicks and the
    # typed DELETE, which are what make the reporter obviously at fault.
    assert LINE == LINE.strip() and "three times" in LINE and "DELETE" in LINE
    assert "\n" not in LINE and len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
