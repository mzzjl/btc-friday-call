"""Write the Bitcoin Friday price call for the make.fun bounty."""

import os

LINE = (
    "Friday, Dec 18: $44,850 — the ETF bid is fading, with $268M out Monday "
    "after Thu-Fri redemptions stripped the relief rally of flow support."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
