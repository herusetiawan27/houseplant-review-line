# SPDX-License-Identifier: MIT
"""Write the houseplant's performance review to /output/entry.txt."""
import os

ENTRY = (
    "Performance review: watering arrives every second Sunday like a "
    "delayed salary, east-window sunlight is superb, and management "
    "talks to me only to apologise — 3/5, would photosynthesise again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
