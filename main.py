"""Print one short excuse text for waking up two hours late."""

import os

MESSAGE = (
    "Sorry — my alarm went off, I negotiated snooze terms, and somehow "
    "signed a two-hour extension. En route now, coffee's on me."
)


def main() -> None:
    print(MESSAGE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
