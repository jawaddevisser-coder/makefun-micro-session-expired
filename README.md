# Your Session Has Expired — make.fun entry

[![make.fun](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/jawaddevisser-coder/makefun-micro-session-expired/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/jawaddevisser-coder/makefun-micro-session-expired/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Entry for [Your Session Has Expired: The One-Line Version That Hurts](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e) ($10, 5 places paid).

## What it does

`main.py` (stdlib only, no network, no input) writes exactly one
line — 129 characters — to `/output/entry.txt`:

> Your session has expired — it got bored watching you type, packed up your unsaved work, and left this login screen as a souvenir.

The expired-session notice, rewritten so the punchline lands on
its final words: the session is a bored guest who walks out with
your unsaved work and leaves the login screen behind as a
souvenir. See [STRATEGY.md](STRATEGY.md) for the reasoning.

## Run it

```sh
python3 main.py
```

Reads nothing, writes only `/output/entry.txt`, deterministic —
every run produces byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
