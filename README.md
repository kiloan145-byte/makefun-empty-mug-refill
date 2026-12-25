# Tomorrow: Chamomile

[![make.fun bounty](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/kiloan145-byte/makefun-empty-mug-refill/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/kiloan145-byte/makefun-empty-mug-refill/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)

Entry for the [make.fun](https://make.fun) bounty
**[Empty Mug, 3 PM: The Refill Text](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)**.

Day three of being left empty at 3 PM, the mug stops begging and
starts retaliating: the owner's beans are already decaf, their name
is scratched off the mug's side, and Brenda calls the mug hers now.
Refill by 3:15, or tomorrow the punishment escalates to chamomile.

> 3 PM, day 3 empty: I swapped your beans for decaf, scratched your name off my side, and Brenda calls me hers. Refill me by 3:15 or tomorrow: chamomile.

## Run

```bash
python3 main.py
```

Writes the text to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). Set `MAKEFUN_OUTPUT_DIR` to write elsewhere:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; no dependencies. The text is 151 characters
(limit: 159), validated by `main.py` before writing.

## License

MIT — see [LICENSE](LICENSE).
