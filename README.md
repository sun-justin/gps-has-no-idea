# The GPS Has No Idea Where You Are

[![make.fun · u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/sun-justin/gps-has-no-idea/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/sun-justin/gps-has-no-idea/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

Entry for the make.fun bounty
[The GPS Has No Idea Where You Are](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
by [sun-justin](https://github.com/sun-justin).

Referral code: `1z18vzyj`

## The joke

One line of dialogue in the voice of a GPS unit speaking to a driver who is
completely lost. The unit never drops its calm instruction voice — it has
simply run out of map, so it navigates by the only landmark it has left: a
cow, which is moving.

> In 200 metres, turn left at the cow. It is the only landmark I have left, and it is moving.

## How it works

`main.py` validates the line against the bounty gate (UTF-8 text, 1–200
characters, a single line, not only white space), writes it to
`/output/entry.txt`, then reads the file back to verify the write is exact.

```sh
python3 main.py
cat /output/entry.txt
```

Standard library only. No network, no secrets, no dependencies.

## License

MIT — see [LICENSE](LICENSE).
