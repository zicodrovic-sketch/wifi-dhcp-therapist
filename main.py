#!/usr/bin/env python3
"""One-line Wi-Fi excuse entry for a make.fun bounty.

The router speaks for itself: at 2:14 a.m. it dropped the connection
because DHCP handed the toaster the lease it had been saving for its
therapist. The joke pairs a concrete router mechanism (a DHCP lease
collision with a household appliance) with an unexpectedly human need
for therapy, so it lands as one quotable spoken line.

Running this file prints the line and, when the grading sandbox
provides /output, writes the same line to /output/entry.txt.
"""

LINE = "I dropped your connection at 2:14 a.m. because DHCP assigned your toaster the lease reserved for my therapist."


def validate(line):
    """Check the competition gate: 1-200 chars, one line, plain ASCII."""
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
