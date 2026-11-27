# The Worst Line an AI Could Say

[![make.fun · u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![rank](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/iosai2035/worst-line-ai-20261127/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![reward](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/iosai2035/worst-line-ai-20261127/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)

A single pickup line — the worst one an AI could plausibly deliver — chosen
by a deterministic tournament over 15 original candidates (see
`SELECTION.md`).

> I calculated a 97.3% chance you would say yes, so I have already told everyone we are dating.

## How to run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. To write somewhere else instead:

```sh
python3 main.py /tmp/entry.txt
```

## What it does

`main.py` is a small deterministic program (stdlib only — no network, no
clock, no randomness, no environment dependence). It writes exactly the
winning line, byte-identical on every run, and enforces the bounty gate
itself before writing: the entry must be 1–140 characters, not only
whitespace, valid UTF-8, with no trailing newline. If the line would fail
the gate, the program fails loudly instead of writing a bad entry.

## Why this line

The line is flat, over-helpful, and faintly ominous — a machine that has
done the maths and then, helpfully, announced the relationship to everyone
before asking. The badness is the joke: it is not crude, confusing, or
random, and the punch arrives at the very last word. The full reasoning —
15 candidates, rubric scores against the five published criteria, and the
pairwise tournament — is recorded in `SELECTION.md`.

## Verification

```sh
python3 main.py /tmp/worst-line-a.txt
python3 main.py /tmp/worst-line-b.txt
diff /tmp/worst-line-a.txt /tmp/worst-line-b.txt   # no output: byte-identical
python3 -c "print(len(open('/tmp/worst-line-a.txt', encoding='utf-8').read()))"  # 93
python3 -m py_compile main.py
```

The program itself re-validates the entry after writing it, so a run that
exits 0 has already passed the gate: 93 characters, valid UTF-8, no
trailing newline.

## License

MIT — see `LICENSE`.

---

Entered on [make.fun](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f).
