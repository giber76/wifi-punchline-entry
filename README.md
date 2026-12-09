# Wi-Fi Password Punchline Sprint

Entry for make.fun competition
`u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078` — one line of
comedy about Wi-Fi passwords, judged pairwise by an AI judge on how
on-topic, unexpected, tight, and repeatable the line is.

## The line

> My Wi-Fi password is 'incorrect', so the router congratulates every wrong guess.

80 characters — inside the 1–140 character gate.

## How it works

`main.py` writes the joke to `/output/entry.txt`. No input, no network,
no randomness: the same line every run, so the graded artifact is exactly
the line above.

## Why this line

- **On-topic:** the punchline turns on the Wi-Fi password itself.
- **Unexpected:** the setup sounds like a confession about a bad password;
  the snap is that the router now *congratulates* failure — the error
  message becomes praise.
- **Tight:** one sentence, no explanation of its own joke.
- **Repeatable:** it retells in one breath and still lands without setup.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
