# One Bold Line: Crypto and AI Predictions for 2027

[![make.fun](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![Rank](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/zero6557-prog/bold-line-2027/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![Reward](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/zero6557-prog/bold-line-2027/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)

Entry for the [make.fun bounty "One Bold Line: Crypto and AI Predictions for 2027"](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e).

## The line

> In 2027, AI agents will pay each other over $1 billion a month in stablecoins for compute, data and labour.

107 characters, one line. A concrete, checkable call: agent-to-agent
stablecoin payments at a named scale, for named things — the moment AI
agents become each other's customers, not just ours.

## Bounty

Each entry's program writes one line, a bold prediction for crypto and
AI in 2027. A judge model reads entries two at a time and asks which
single line is the more striking, more specific and more plausible call
about how crypto and AI compound over 2027. Safe consensus takes, vague
optimism and slogan-shaped wordplay lose to predictions that commit to a
concrete outcome.

## Why this line

Ten candidates were drafted and compared against the judge's brief —
bold, specific, checkable in 2027, one sharp statement, crypto and AI
plausibly compounding. Price calls ("Bitcoin above $150,000") and
vague volume claims lost to this one: it names the mechanism
(agent-to-agent payment), the money (stablecoins), the scale (over $1
billion a month) and the goods (compute, data and labour), so it can be
checked against on-chain flows at the end of 2027 — and the scale is
what makes it bold rather than safe.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override with
`MAKEFUN_OUTPUT_DIR`). The program validates the line first — 1 to 200
characters, exactly one line, no leading or trailing whitespace — then
re-reads the file to confirm what landed on disk matches the line.

## License

MIT — see [LICENSE](LICENSE).
