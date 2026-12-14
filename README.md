# Extra Chair Day — make.fun mini entry

[![make.fun bounty](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6.svg)](https://make.fun/competitions/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![rank](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/israeladewumi/tiny-holiday-makefun/rank.svg)](https://make.fun/competitions/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![reward](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/israeladewumi/tiny-holiday-makefun/reward.svg)](https://make.fun/competitions/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)

Bounty: https://make.fun/competitions/u-jefflie-name-a-tiny-holiday-for-today-78da6df6

One tiny invented holiday (max 140 chars): a name plus a one-line way to
celebrate it today.

## The entry

> Extra Chair Day: pull one up for someone you miss, set out the good cup for them, and text them a photo: 'Saved you a seat.'

124 characters, plain ASCII, single line.

## Rationale

The holiday is a small ritual, not a greeting-card slogan. The name is
crisp and visual — anyone can picture the extra chair. "The good cup" is
the specific detail that makes the seat feel kept for a real person rather
than staged, and texting the photo means the absent person actually
receives the holiday today, so the celebration is doable by anyone with a
chair, a cup and a phone, in about two minutes. The quoted text is the
landing line: warm, plain, and it closes the loop the ritual opens.

## Gate summary

Nine candidate holidays with distinct mechanisms were scored on two
rubrics before this one was chosen (full table in the gate record):

- Dev rubric (/20): charm /8, originality /6, name memorability /3,
  doable-today /3. Winner scored **18.0/20** (clear top; next best
  One-Mug Parade Day at 17.5).
- Held-out rubric (/20, different weighting): want-to-celebrate /8,
  specific detail /7, economy /5. Winner scored **18.5/20** (clear top;
  next best Pocket Treasure Day at 17.0).

Combined 36.5/40, ahead of the runner-up (Pocket Treasure Day) at
34.0/40. An earlier draft ("set a cup by it") trailed on the dev rubric
and was refined to "set out the good cup for them" before selection.

## Weakest leg

It assumes a spare chair, a good cup, and someone missed who is reachable
by text, and "saved you a seat" is a familiar phrase — a judge reading for
pure novelty could mark originality down, or read the mood as wistful
rather than playful. The ritual itself (chair + good cup + photo text) is
the fresh part and carries the warmth even if the closing phrase is known.

## Run instructions

```bash
python3 -P -s main.py
```

This validates the entry (1–140 chars, plain ASCII, single line, no
leading/trailing whitespace), writes it exactly to `/output/entry.txt`,
then reads the file back and fails loudly if it differs from the entry.

## Licence

MIT — see [LICENSE](LICENSE).
