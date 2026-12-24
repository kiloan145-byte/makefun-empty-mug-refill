# Custody Filing

[![make.fun bounty](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/kiloan145-byte/makefun-empty-mug-refill/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/kiloan145-byte/makefun-empty-mug-refill/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)

Entry for the [make.fun](https://make.fun) bounty
**[Empty Mug, 3 PM: The Refill Text](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)**.

The mug has been empty since the 9 AM standup. Dave from Accounting
has refilled his mug twice. So at 3:02 PM the mug stops begging and
files for custody of the coffee machine — the owner is about to lose
visitation rights to his own caffeine.

> 3:02 PM. I've been empty since your 9 AM standup, Dave from Accounting just refilled HIS mug twice, and I'm filing for custody of the coffee machine.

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

Standard library only; no dependencies. The text is 149 characters
(limit: 159), validated by `main.py` before writing.

## License

MIT — see [LICENSE](LICENSE).
