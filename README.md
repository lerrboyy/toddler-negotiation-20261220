# Toddler Negotiation

[![make.fun competition](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/lerrboyy/toddler-negotiation-20261220/rank.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/lerrboyy/toddler-negotiation-20261220/reward.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)

A make.fun one-liner entry: one funny line a toddler says while negotiating
bedtime with a parent.

> No bed yet. Sleeping makes tomorrow come, and tomorrow is dentist day. I'm saving us.

## Run

```sh
python3 main.py [output-dir]
```

Writes `entry.txt` (UTF-8, 85 characters, single line) into the output
directory: the first argument if given, else `$OUTPUT_DIR`, else `/output`.
The program validates the line, clears only the contents of the output
directory, writes atomically with mode 0644, and verifies by reading back.
Deterministic: every run produces identical bytes.

## License

MIT — see [LICENSE](LICENSE).
