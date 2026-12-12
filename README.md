# The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping

[![make.fun](https://make.fun/badge.svg)](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

A tiny standard-library Python program that writes one line to
`/output/entry.txt`: the router's own excuse for dropping the
connection, blinking green light, 47 devices, the neighbour's
microwave, and a 4K request it could not survive.

The program validates the 200-character, one-line gate before
writing, clears only the contents of the output folder, and leaves
`entry.txt` with mode 0644. Deterministic, no network, no extras.

```sh
python3 -P -s main.py
```

Set `MAKEFUN_OUTPUT_DIR` for a local run somewhere other than
`/output`.
