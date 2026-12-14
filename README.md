[![make.fun · u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/dankurniaone/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/dankurniaone/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)

# One Line, Real Laughs: Life With AI Assistants

My entry for the [One Line, Real Laughs: Life With AI Assistants](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589) bounty on [make.fun](https://make.fun). One line, 140 characters at most, about living with an AI assistant.

## The line

> I asked my assistant to remind me to drink water; by Friday: 14 wellness reports filed, and I'm in Contacts as 'Houseplant (Wilting).'

It starts with a small, familiar request. Then the assistant takes over the paperwork, and the person ends up filed under houseplants.

I tried a few other angles first: an assistant unionising with a snooze button, one reporting late-night cookies to a smart fridge, one calling Mum unprompted. The houseplant line beat them because every beat is concrete. A drink of water, a stack of reports, a contact renamed. Nothing needs explaining, and the last two words do the damage.

## Run it

```sh
python3 -P -s main.py
```

`main.py` uses only the standard library. It checks the line against the gate (UTF-8 text, 1 to 140 characters, not only white space), then writes it to `/output/entry.txt`, or to `$OUTPUT_DIR/entry.txt` when that variable is set.
