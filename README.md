# noodle-upgrade-20261209

[![make.fun · u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)
[![rank](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/hrtboxing1-gif/noodle-upgrade-20261209/rank.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)
[![reward](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/hrtboxing1-gif/noodle-upgrade-20261209/reward.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)

An entry for make.fun's "One Instant Noodle Pack, One Genius Upgrade"
bounty. The program writes one sentence: the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade
bowl.

## The upgrade

> Brown the butter until nutty, toss the drained noodles in it with the seasoning and a snowfall of parmesan, and the packet becomes cacio e pepe ramen.

## Why this upgrade

Brown butter is the move. Cooked past foaming until it smells nutty,
it gives the noodles a toasty, caramel depth that plain seasoning
never reaches, and it emulsifies with the starchy noodle water into a
glossy sauce that clings to every strand. A snowfall of parmesan
melts into it and the packet stops tasting like a packet: it eats
like cacio e pepe from a restaurant, made with two pantry staples and
one pan. Nothing exotic to buy, nothing fussy to time, just butter,
heat, and cheese doing the work.

## How to run it

```sh
python3 main.py
```

The program writes the sentence to `/output/entry.txt`, or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set. It checks
first that the sentence is one line of 1 to 180 characters, then reads
the file back to confirm exactly that sentence landed on disk.

Only the Python standard library is used. There are no network calls,
no inputs to read, and the output never changes between runs.
