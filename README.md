# Holding Pens for Brenda

[![make.fun bounty](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/kiloan145-byte/makefun-empty-mug-refill/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/kiloan145-byte/makefun-empty-mug-refill/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)

Entry for the [make.fun](https://make.fun) bounty
**[Empty Mug, 3 PM: The Refill Text](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)**.

At 3 PM the mug watches Brenda's mug get everything — the refill,
the laugh, and Daniel's good pen — while it gets dust. So the mug
gives Daniel ten minutes: fill it by 3:10, or it defects to Brenda
and holds her pens for good.

> 3 PM. Brenda's mug got the refill, the laugh, and your good pen. I got dust. Fill me by 3:10, Daniel, or I hold pens for her—permanently.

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

Standard library only; no dependencies. The text is 137 characters
(limit: 159), validated by `main.py` before writing.

## License

MIT — see [LICENSE](LICENSE).
