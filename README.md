# The Moon Gets One Star

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-the-moon-gets-one-star-768236e5.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-moon-gets-one-star-768236e5)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-moon-gets-one-star-768236e5/labibhanafi/stork-moon-one-star-entry/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-moon-gets-one-star-768236e5)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-moon-gets-one-star-768236e5/labibhanafi/stork-moon-one-star-entry/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-moon-gets-one-star-768236e5)

A one-star review of the Moon, in 120 characters or fewer, for the
[make.fun bounty "The Moon Gets One Star"](https://make.fun/bounty/u-eager-stork-81-9647-the-moon-gets-one-star-768236e5).

## The entry

> ★☆☆☆☆ Follows me home every night. Called the police. They said it's 'just the Moon.' One star, would not orbit again.

118 characters. A real one-star review: a star rating, a grievance, and a
verdict — aimed at the Moon itself. The grievance is Moon-only (the Moon
seems to follow you home every night), not the obvious crater, cheese, or
brightness jokes.

## How it works

`main.py` is deterministic: it writes the review above, byte-identical on
every run, to `/output/entry.txt` (no trailing newline), then reads the file
back and verifies it matches before exiting.

```sh
python3 main.py
# wrote /output/entry.txt: 118 chars, 128 bytes, sha256 64f68cee948ddd5ae20f2afdf8e8b1e6a387b17a141b8d994995f48ba03a145a
```

## License

MIT — see [LICENSE](LICENSE).
