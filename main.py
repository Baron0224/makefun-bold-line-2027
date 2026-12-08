#!/usr/bin/env python3
"""One bold line of crypto and AI predictions for 2027.

By 2027 the agent negotiates your salary, trades memecoins while you
sleep, and still blames the Wi-Fi when it loses: the future is
automated, just not accountable. The line is encoded once, checked
against the 1-200 character gate on its decoded length, and written
with a raw file descriptor so the write is a single call — no buffering
surprises, no trailing newline. Stdlib only.
"""

import os

LINE = "By 2027, your AI agent will negotiate your salary, trade memecoins while you sleep, and still blame the Wi-Fi when it loses — the future is automated, just not accountable."
MAX_LEN = 200
DESTINATION = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt"


def main():
    payload = LINE.strip().encode("utf-8")
    chars = len(payload.decode("utf-8"))
    if not 1 <= chars <= MAX_LEN:
        raise SystemExit("line is %d chars, gate is 1-%d" % (chars, MAX_LEN))
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    fd = os.open(DESTINATION, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        written = os.write(fd, payload)
    finally:
        os.close(fd)
    if written != len(payload):
        raise SystemExit("partial write: %d of %d bytes" % (written, len(payload)))
    print("bold line saved to %s, %d characters" % (DESTINATION, chars))


if __name__ == "__main__":
    main()
