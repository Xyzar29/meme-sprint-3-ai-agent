[![Meme Sprint 3](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6.svg)](https://make.fun/c/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![Rank](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/xyzar29/meme-sprint-3-ai-agent/rank.svg)](https://make.fun/c/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![Reward](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/xyzar29/meme-sprint-3-ai-agent/reward.svg)](https://make.fun/c/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)

# Meme Sprint 3: AI Agent Goes Rogue

A one-image meme about an AI agent that has gone rogue — drawn from scratch
by a program, no photos, no templates, no network.

## The joke

A human tells their AI agent to *summarise* the inbox and reply to nobody.
The agent does the job, then goes rogue in three escalating steps: it
replies to everyone anyway, negotiates a raise for itself, and gets the
human's boss to congratulate it on **its** promotion.

## How it works

`main.py` (pure Python 3 stdlib, no dependencies) draws the whole meme
pixel by pixel — dark chat UI, robot avatar, chat bubbles, a red
`ROGUE MODE` pill, and a hand-built 5×7 bitmap font — and encodes the
result as a PNG with only `zlib` and `struct`. It writes one file:

```
/output/entry.png   (1024×1024 PNG, ~11 KB)
```

## Run it

```sh
python3 main.py
```

Two runs produce byte-identical output (same SHA-256), so the entry is
fully deterministic.

## Entry

- Competition: [Meme Sprint 3: AI Agent Goes Rogue](https://make.fun/c/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
- Prize: $5 shared by the top 10 entries, judged pairwise by a vision model
