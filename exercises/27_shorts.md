# Exercise 27: The YouTube Short

[Previous: Long Video](26_long_video.md) | [Index](README.md) | [Next: Publish](28_publish.md)

---

## What You Learned

- A Short is for a stranger who decides in about a second, phone upright
- **Pick the bite:** a run of turns that stands alone, starting with a fact, number or question
- **Vertical crop** around the busy part of the picture, plus a slow **zoom**
- **Music under voice:** quiet (about 18 dB lower), your own, and none at all on a sensitive topic

Code: [`python/27_shorts.py`](../python/27_shorts.py). Offline. Needs lessons 24-26 first.
Output: `creator/out/short.mp4`.

**Documented by YouTube:** a Short can be up to 3 minutes, square or vertical
([Upload Shorts](https://support.google.com/youtube/answer/12779649)). The 15-58 second window and the
"about 30 seconds" target in the code are **our judgement**, not a YouTube rule.

---

## Exercise 1: Argue with the recipe (Evaluate)

Read `score()`. **Predict** which bite it will choose for your script, then run it. Do you agree? Find a
bite that you think is better and explain which rule in `score()` is wrong or missing. Change it.

## Exercise 2: Why not "But..." (Understand)

Make a bite start with a turn that begins with "But". Watch it as if you had never heard the episode.
What is missing?

## Exercise 3: The crop (Analyze)

`busiest_column()` looks for the column with the most change. **Predict** where it will crop a picture
that is half sky and half solar panels. Check by pausing `short.mp4`. When would this simple method
crop the wrong thing? (A face in front of a busy brick wall.)

## Exercise 4: Music level (Apply)

Change `volume=0.126` to `0.5`. Listen on a phone speaker. Can you still understand every word? Why do
we compute it as `10 ** (-18 / 20)`? Advanced: replace the fixed level with ffmpeg's
`sidechaincompress` so the music dips only while someone talks ("ducking").

## Exercise 5: The sensitive-topic rule (Evaluate)

Lesson 27 removes the music when the bite touches a sensitive topic (suicide, sexual violence, a violent death), and refuses a hook that names a
sensitive topic. These are **our** rules, stricter than YouTube's. Using lesson 23, Part C, explain why
they are still good rules. Then write a calm, factual hook for a hard news story.

## Exercise 6: Your own hook (Create)

Run with `--hook "..."`. Write three hooks under 40 characters that are true to the words. Which one
would make *you* stop swiping? Is it still honest, or is it clickbait?

---

## Reflection

1. What is the difference between a hook and clickbait?
2. Which parts of a Short were decided by code, and which should be decided by you?
