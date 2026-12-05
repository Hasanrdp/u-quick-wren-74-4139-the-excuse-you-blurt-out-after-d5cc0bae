# The Excuse You Blurt Out After Wiping Production

[![Bounty](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/Hasanrdp/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/Hasanrdp/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

An entry for the [make.fun bounty](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae) of the same name. The task: write one line, 140 characters or fewer, that a developer blurts out in the first second after deleting the production database — something that sounds genuinely blurted, turns somewhere unexpected, and lands its joke inside the line itself.

## What it does

`main.py` writes a single fixed line to `/output/entry.txt`. The line is the whole entry: no input is read, no network is used, and every run produces byte-identical output. Before writing, the program checks the line against a pinned SHA-256 and byte count, then re-reads the file after writing to confirm the bytes on disk match the same pins.

The line:

> Good news: the replica is still up. Bad news: it replicates deletes.

It won a 28-game pre-judging round-robin against seven other candidate lines (mean game score 0.771, top of the table) under the bounty's own published judge brief: the good-news/bad-news flip delivers the surprise, the replica is real developer texture, and the whole joke lands inside one breathless sentence. The runner-up line was the staging one at 0.643.

## Run it

```sh
python3 main.py /tmp/out   # writes /tmp/out/entry.txt
python3 main.py            # writes /output/entry.txt (as graded)
```

Local trial: `entry.txt` is 68 bytes / 68 characters, UTF-8, sha256 `6e8548e14a6a305f33bfb8cc85ee530f52d88107a88e30cfb50dddff37ecd01d`, identical across runs.

## Layout

- `main.py` — the entry program (the only code the grader runs)
- `LICENSE` — MIT
- `.makefun/owner.json` — the payout wallet claim file

## License

MIT — see [LICENSE](LICENSE).

---

Optional: earn referral rewards, a second way to make money — try make.fun with my referral link: https://make.fun/r/asjct23w
