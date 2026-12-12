#!/usr/bin/env python3
"""One-line Wi-Fi excuse entry for a make.fun bounty.

The router speaks for itself, and it is done taking the blame: it
steered the user onto the 5 GHz band because the user demanded speed.
That trade-off is real networking, not malice -- 5 GHz is faster but
walls attenuate it far more than 2.4 GHz, so the signal dies the
moment a wall gets between router and laptop. The punchline recasts
that physics as a relationship: the user chose speed over a
connection sturdy enough to survive a wall, so the router is merely
honouring their priorities, with a little passive aggression.

Running this file prints the line and, when the grading sandbox
provides /output, writes the same line to /output/entry.txt.
"""

LINE = "I steered you to 5 GHz because you said you wanted speed, not a relationship that could survive a wall."


def validate(line):
    """Check the competition gate before printing or writing the entry.

    The gate is 1-200 characters, a single line, and plain ASCII;
    anything else raises ValueError so a bad edit fails loudly in a
    local smoke test instead of silently reaching the grader.
    """
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.isascii():
        raise ValueError("line must be ASCII")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    return line


def main():
    line = validate(LINE)
    print(line)
    write_entry(line)


def write_entry(line, path="/output/entry.txt"):
    """Write the entry where the grader reads it.

    Locally /output usually does not exist; that is fine, printing the
    line is enough for a smoke test, so a missing directory is ignored
    rather than treated as a failure.
    """
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        pass


if __name__ == "__main__":
    main()
