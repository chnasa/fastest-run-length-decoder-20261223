"""Fastest run-length decoder.

The input is one line of letter/count pairs (a3b2c1) in the only file
under /input; the decoded string plus one LF goes to the matching file
under /output.

Method: two C-level bytes.translate passes split the line into its
letters and its count tokens, then a chained map looks each pair up in
a per-letter run cache (counts 1-13 preseeded, larger counts computed
once and cached). No per-byte Python loop on large inputs, no heavy
imports, raw file descriptors, and os._exit to skip interpreter
shutdown work that the timer would otherwise count.
"""

import os

name = os.listdir("/input")[0]
fd = os.open("/input/" + name, os.O_RDONLY)
data = os.read(fd, 1048576)
os.close(fd)

if len(data) < 4096:
    # Small input: a plain byte loop beats building the run cache.
    out = []
    letter = 0
    count = 0
    for byte in data:
        if byte > 96:
            if count:
                out.append(bytes([letter]) * count)
            letter = byte
            count = 0
        elif byte > 47:
            count = count * 10 + byte - 48
    if count:
        out.append(bytes([letter]) * count)
    result = b"".join(out) + b"\n"
else:
    class Row(dict):
        """Run cache for one letter, keyed by the count token bytes."""

        __slots__ = ("letter",)

        def __missing__(self, token):
            run = bytes([self.letter]) * int(token)
            self[token] = run
            return run

    tokens = data.translate(
        bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
    ).split()
    letters = data.translate(None, b"0123456789\n")
    preseed = [b"1", b"2", b"3", b"4", b"5", b"6", b"7",
               b"8", b"9", b"10", b"11", b"12", b"13"]
    table = [None] * 97
    for code in range(97, 123):
        letter = bytes([code])
        row = Row(zip(preseed, [letter * n for n in range(1, 14)]))
        row.letter = code
        table.append(row)
    result = b"".join(
        map(dict.__getitem__, map(table.__getitem__, letters), tokens)
    ) + b"\n"

fd = os.open(
    "/output/" + name[:-3] + ".out",
    os.O_WRONLY | os.O_CREAT | os.O_TRUNC,
    0o644,
)
view = memoryview(result)
while view:
    view = view[os.write(fd, view):]
os.close(fd)
os._exit(0)
