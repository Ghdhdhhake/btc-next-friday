"""Bitcoin Next Friday: one number, one reason.

The call, based on the market as of Sunday, Dec 13, 2026: BTC was
trading near $48,500 after a thin weekend bounce. U.S. spot Bitcoin
ETFs had just taken in $571M for the week ending Dec 11, ending six
straight weeks of outflows -- but the flow reversed late in the week,
with $238M leaving on Thursday and Friday alone ($197.2M of it on
Friday, mostly from FBTC and IBIT). The headline says demand is back;
the last two sessions say it is already leaking again. This entry
prices the leak, not the headline.
"""

import os

CALL = (
    "$47,250 on Friday, Dec 18: ETFs leaked $238M Thu-Fri after the "
    "week's $571M inflow, so that late reversal, not the headline, "
    "sets the close."
)


def write_entry(text: str) -> str:
    """Write the call to /output/entry.txt, falling back to ./entry.txt
    when /output is not writable (local runs outside the sandbox)."""
    for directory in ("/output", "."):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> None:
    assert 1 <= len(CALL) <= 160, f"entry must be 1-160 chars, got {len(CALL)}"
    write_entry(CALL)
    print(CALL)


if __name__ == "__main__":
    main()
