"""Last Words at One Percent — make.fun entry.

A phone battery's last words at 1%, one line of plain text. The program
writes that line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output) and
verifies the written bytes round-trip exactly.
"""

import hashlib
import os
import sys

LAST_WORDS = (
    "1%. I played your 3 a.m. voice memo to your crush over the car "
    "speakers. Your Bluetooth was on. So was I."
)

LIMIT = 200


def die(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def check(text):
    if text == "" or text.strip() == "":
        die("line is empty or only whitespace")
    if "\n" in text or "\r" in text:
        die("line must be exactly one line")
    if text != text.strip():
        die("line has leading or trailing whitespace")
    if len(text) > LIMIT:
        die("line is %d characters, over the %d limit" % (len(text), LIMIT))
    text.encode("utf-8")


def main():
    check(LAST_WORDS)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    data = LAST_WORDS.encode("utf-8")
    with open(path, "wb") as out:
        out.write(data)
    with open(path, "rb") as handle:
        saved = handle.read()
    if saved != data:
        die("read-back bytes differ from the line")
    if b"\n" in saved or b"\r" in saved:
        die("written entry contains a newline")
    if saved.decode("utf-8") != LAST_WORDS:
        die("read-back text differs from the line")
    print(
        "wrote %d characters, sha256 %s"
        % (len(LAST_WORDS), hashlib.sha256(data).hexdigest())
    )


if __name__ == "__main__":
    main()
