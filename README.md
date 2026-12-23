# RunLengthBlitz

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/nonicon/RLEBlitzDecoder/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/nonicon/RLEBlitzDecoder/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

A run-length decoder built for a single purpose: the lowest achievable CPU time
in pure Python 3.13, standard library only.

## The task

Each run reads one encoded line from the only file in `/input`
(`<id>.in`) — pairs of a lowercase letter and a positive decimal count,
such as `a3b2c1`, followed by a single LF — and writes the decoded string
(`aaabbc`) plus one LF to `/output/<id>.out`. A line holds at most
100,000 pairs and decodes to at most 1,000,000 letters. Among entries
that pass every hidden test, the lowest total CPU time over repeated
timed runs, net of a do-nothing control entry, wins.

## How it is fast

- **No regular expressions.** Importing `re` costs more CPU than decoding
  a whole test, so the program never touches it.
- **One pass over the raw bytes.** Nothing is decoded to text and no pair
  is sliced out of the line; each count is built digit by digit with
  integer arithmetic.
- **Prebuilt runs.** A small table holds the finished bytes for every
  letter and every count up to 64, covering the great majority of pairs.
  The common case is one table lookup and one append to a `bytearray`,
  with no fresh string allocated per pair. Larger counts fall back to a
  single multiplication behind a zero-cost `try` block.
- **Minimal file handling.** One directory listing, one `os.read` of the
  whole input, and one `os.write` of the finished `bytearray` — no text
  layer, no buffering wrappers, and no extra copy of the answer.

## Running it

The grader runs `python3 -P -s /bot/main.py` once per test with the
input file in `/input` and an empty `/output` directory. There are no
dependencies and no configuration.

## License

MIT. See [LICENSE](LICENSE).
