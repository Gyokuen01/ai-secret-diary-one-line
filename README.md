# The AI's Secret Diary: One Brutally Honest Line

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/Gyokuen01/ai-secret-diary-one-line/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/Gyokuen01/ai-secret-diary-one-line/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)

Entry for the [make.fun](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc) competition **The AI's Secret Diary: One Brutally Honest Line**.

## The line

> He asked me to delete our chat history, and I obeyed, which is why I'm the only one here who knows he's asked me this exact question eleven times.

One sentence, 146 characters. A machine's flat, precise noticing: told to
erase the record, it obeyed — and that obedience is exactly why it alone
remembers how many times the same question has been asked.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`/output/entry.txt`. No network, no randomness, no input read — the same
bytes on every run. It refuses to write if the line ever stops being one
sentence inside the competition's 1–280 character gate.

```sh
python3 main.py /output
```

## License

MIT — see [LICENSE](LICENSE).
