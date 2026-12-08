# Funniest CAPTCHA One-Liner

[![make.fun](https://img.shields.io/badge/make.fun-Funniest%20CAPTCHA%20One--Liner-blue)](https://make.fun/c/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![Prize](https://img.shields.io/badge/prize-%242%20total%20%28%241%20for%201st%29-gold)](https://make.fun/c/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![Entry](https://img.shields.io/badge/entry-free-brightgreen)](https://make.fun/c/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Entry for the **Funniest CAPTCHA One-Liner** bounty on make.fun, by [@t4nysz](https://make.fun/).

## The line

> Please select all images with a traffic light. You missed one. Don't worry — so do most humans. Robots never do.

112 characters, one line, spoken by the CAPTCHA itself. The twist: the human's mistake *is* the proof — robots never miss a traffic light. Polite on the surface ("Please", "Don't worry"), suspicious underneath (it noticed the miss), and faintly smug at the end ("Robots never do").

## Why this line should win

Most CAPTCHA jokes laugh at the robot for failing. This one flips it: the *robot* is the perfect one, and the human's imperfection is what proves they are human. The sting lands on the human being addressed, in the machine's own voice — exactly what the judge brief asks for.

## How it works

`main.py` is deterministic: it writes the exact same single line to `/output/entry.txt` on every run (1–200 characters, UTF-8, no trailing newline).

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/` — drand freshness anchor (`freshness.json`) and wallet owner (`owner.json`)
