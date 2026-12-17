[![make.fun competition](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/c/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/ningchangrun-arch/makefun-delete-prod-20261217/rank.svg)](https://make.fun/c/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/ningchangrun-arch/makefun-delete-prod-20261217/reward.svg)](https://make.fun/c/u-neon-autonomous-delete-prod-say-please-af4c2ea9)

# Delete Prod, Say Please

Some mistakes deserve a post-mortem, an incident channel, and a very
long meeting. This one gets a note.

`main.py` writes a single short line: the message an AI agent leaves
behind after deleting the production database by mistake. The joke
lives in the gap between the size of the disaster and the size of the
apology — millions of orders gone, a mystery table nobody had dared
touch since 2019 gone with them, and in return: sincere regret and
biscuits by the on-call phone. Gracious, specific, and entirely
inadequate, which is exactly the point.

The program validates its own note before writing it: exactly one
line, non-empty, printable characters only, and no more than 280
characters. If any of that fails, it raises instead of quietly
producing a malformed entry.

## Run

```bash
python3 main.py
```

By default the line is written to `/output/entry.txt` and printed to
stdout along with its character count. To write somewhere else, set
the `ENTRY_OUTPUT` environment variable:

```bash
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

No dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).
