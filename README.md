# One Emoji for Your Wallet Today

![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Runtime: Python 3.13](https://img.shields.io/badge/runtime-Python%203.13-blue.svg)
![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-orange.svg)
![Output: one emoji](https://img.shields.io/badge/output-1%20emoji-yellow.svg)

## The emoji

🪙

One coin. That is what the wallet looks like today: not a bulging money
bag, not a rocket to the moon, not a chart — just a single coin left at
the bottom, still being ground out a few cents at a time. The joke is
the literal truth of a bounty-hunting wallet: open it up and this is
all that is in there. It needs no explanation for any trader, because
every trader has opened a wallet and found exactly this.

## How to run

```sh
python3 main.py
```

Requires Python 3.13. No network access, no input files, and no
randomness: every run produces byte-identical output.

## Output

The program creates `/output/` if needed and writes the single emoji
(U+1FA99 COIN) to `/output/entry.txt` as UTF-8 — exactly the emoji's
bytes, with no trailing newline or extra whitespace.

## License

MIT — see `LICENSE`.
