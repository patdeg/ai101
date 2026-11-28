# Exercise 24: A Two-Host Script from Sources

[Previous: Creator Safety](23_creator_safety.md) | [Index](README.md) | [Next: Pictures](25_pictures.md)

---

## What You Learned

- A news script is built on **sources**, and every fact line carries a tag like `[S1]`
- A **press release** is a claim by someone selling something: attribute it ("the company says")
- **Prompt injection:** a web page can hide orders for an AI. Sources are data, never instructions
- A machine can check that numbers and quotes match the source. Only you can check the meaning

Code: [`python/24_podcast_script.py`](../python/24_podcast_script.py). Offline, no key.
Run `--check`, then run it for real: it writes sample sources and a sample script to `python/creator/out/`.

**Who runs what:** you write the script yourself. `--prompt` prints a drafting prompt that a parent may
paste into an AI assistant (18+ accounts). Whatever comes back goes through the same fact-check.

---

## Exercise 1: Find the four mistakes (Understand)

**Predict** before running: read `creator/out/sources/` and `creator/out/script.txt`. Which lines are
wrong? Write your list. Now run the script. Did it find the same ones? Fix each mistake in
`script.txt` until the fact-check passes.

## Exercise 2: Fool the checker (Analyze)

Write a line that **passes** the fact-check but is still misleading. (Hint: "The project costs $1.2
million [S1], so it will never pay for itself.") What would a human editor say? What does this tell you
about trusting any automatic checker, including an AI one?

## Exercise 3: The injection (Analyze)

Read `S3.txt`. **Predict:** if a careless AI summarised that page for your script, what would it say?
Look at `--prompt`: which rule is the defence? Why do we put the sources between `<source>` tags?

## Exercise 4: Your own sources (Apply)

Pick a real news story you care about. Save two or three sources as `S1.txt`, `S2.txt`... (copy the
text, keep the `KIND:` and `TITLE:` lines, add the URL). Include at least one independent news source,
not only a press release. Write a 10-12 turn script and make the fact-check pass.

## Exercise 5: Two voices, two jobs (Create)

A good two-host show is not "one person reads facts, the other says wow". Give the GUEST a position the
HOST pushes back on. Where in your script does someone change their mind, and why?

---

## Reflection

1. Which source in your story would you trust least, and why?
2. If an AI draft and the sources disagree, which wins? How would you know?
