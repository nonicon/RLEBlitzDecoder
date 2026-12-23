"""RunLengthBlitz: the fastest run-length decoder in pure Python.

The grader runs this file once per test as ``python3 -P -s /bot/main.py``.
Each run reads the single encoded line from the only file in ``/input``
(``<id>.in``) and writes the decoded string plus one LF to
``/output/<id>.out``.  Among entries that pass every hidden test, the
lowest total CPU time over repeated timed runs, net of a do-nothing
control entry, wins -- so every choice here is about CPU time:

* No regular expressions.  Importing ``re`` costs more CPU than decoding
  a whole test; the reference entry that imports it spends most of its
  time loading the module.
* One pass over the raw bytes.  Nothing is decoded to text, no pair is
  sliced out of the line, and each count is built digit by digit with
  integer arithmetic.
* Prebuilt runs.  ``run[letter][count]`` holds the finished bytes for
  every letter and every count up to 64, which covers the great majority
  of pairs, so the common case is one table lookup and one append to a
  ``bytearray`` instead of allocating a fresh repeated string per pair.
  Larger counts fall back to a single multiplication; the ``try`` block
  costs nothing until it actually raises.
* Minimal file handling.  One directory listing, one ``os.read`` of the
  whole input, and one ``os.write`` of the finished ``bytearray`` -- no
  text layer, no buffering wrappers, no extra copy of the answer.

The input is guaranteed valid: one or more pairs of a lowercase letter
followed by a positive decimal count, then a single LF.  At most
100,000 pairs decode to at most 1,000,000 letters.
"""

from os import O_CREAT, O_RDONLY, O_TRUNC, O_WRONLY, listdir, open, read, write

def main():
    """Decode the one input file into the matching output file."""
    name = listdir("/input")[0]
    data = read(open("/input/" + name, O_RDONLY), 1 << 20)

    # run[letter][count] is the decoded run for that letter and count,
    # for counts 0 to 64.  run[0][0] is empty, which lets the first pair
    # flush through the same code path as every later pair.  A short
    # line never repays building the full table, so it gets rows of just
    # the empty run and the single letter, and every larger count takes
    # the multiplication fallback below.
    if len(data) > 4096:
        run = [[bytes((97 + letter,)) * count for count in range(65)]
               for letter in range(26)]
    else:
        run = [[b"", bytes((97 + letter,))] for letter in range(26)]

    out = bytearray()
    letter = 0
    count = 0
    for byte in data:
        if byte > 96:  # a lowercase letter starts a new pair
            try:
                out += run[letter][count]
            except IndexError:  # a count above the prebuilt table
                out += run[letter][1] * count
            letter = byte - 97
            count = 0
        elif byte > 47:  # a digit extends the current count
            count = count * 10 + byte - 48
        # The trailing LF (10) needs no action.
    try:
        out += run[letter][count]
    except IndexError:
        out += run[letter][1] * count
    out += b"\n"

    fd = open("/output/" + name[:-3] + ".out",
              O_WRONLY | O_CREAT | O_TRUNC, 0o644)
    written = write(fd, out)
    while written < len(out):  # a partial write is not expected, but be exact
        written += write(fd, memoryview(out)[written:])


main()
