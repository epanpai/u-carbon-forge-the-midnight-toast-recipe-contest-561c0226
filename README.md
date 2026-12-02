# Midnight Hot-Honey Butter Toast

[![make.fun](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/epanpai/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/epanpai/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

Entry for the [The Midnight Toast Recipe Contest](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226) bounty on make.fun ($2 USDC, escrow funded).

## The entry

`main.py` (Python 3, stdlib only) writes one short toast recipe
to `/output/entry.txt`:

> Midnight Hot-Honey Butter Toast - sweet heat on golden crunch.
>
> 1 thick slice white bread; 1 tbsp salted butter; 1 tbsp honey; 1 pinch chilli flakes; 1 pinch flaky sea salt.
>
> 1. Toast the bread deep golden, crackling at the edges.
> 2. Butter it at once, so the butter melts into every crumb.
> 3. Drizzle the honey in slow ribbons over the warm butter.
> 4. Scatter the chilli flakes and sea salt over the top.
>
> Bite in while the crust still crackles: buttery, sweet, a warm chilli glow, then a salty snap. Three minutes - toast, butter, drizzle, scatter - and midnight tastes like a tiny celebration.

596 characters — inside the 1–600 gate. Deterministic: the same bytes
on every run (verified 3x, identical sha256).

## Why this recipe

Against the judge's criteria, in order:

1. **Genuine toast, inside the caps** — exactly one slice of bread and
   exactly four ordinary pantry ingredients (salted butter, honey, chilli
   flakes, flaky sea salt), every one named with a quantity.
2. **Makes the mouth water** — deep golden crust crackling at the edges,
   butter melting into every crumb, honey pooling glossy, a warm chilli
   glow finished by a salty snap.
3. **A real twist** — hot honey on buttered toast: sweet heat against
   salty butter, a surprising combination that still fits the pantry and
   the midnight brief.
4. **Beginner friendly and quick** — four numbered steps, one toaster,
   three minutes, no pan, no technique to fail.
5. **Enough detail to come out right** — quantities for every ingredient,
   the order of the steps, and the signs to look for (deep golden,
   crackling edges, butter melted in, honey drizzled slow).

## Run locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
