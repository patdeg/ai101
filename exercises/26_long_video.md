# Exercise 26: The Long Video

[Previous: Pictures](25_pictures.md) | [Index](README.md) | [Next: Shorts](27_shorts.md)

---

## What You Learned

- A video is three tracks on one clock: audio, pictures, captions
- **Timings** (start and end of each turn) drive everything else
- An SRT caption file is plain text: number, time range, words
- ffmpeg can zoom a still picture (`zoompan`), glue clips (`concat`) and draw captions (`subtitles`)

Code: [`python/26_long_video.py`](../python/26_long_video.py). Offline. Needs ffmpeg.
Words drawn on the picture (`--burn` here, the hook in 27, the thumbnail in 28) need an ffmpeg built with
libfreetype, fontconfig and libass: `ffmpeg -filters | grep -E "drawtext|subtitles"` must list both.
Output: `creator/out/long.mp4`, `episode.wav`, `timings.json`, `captions.srt`.

**Voices:** your own recordings (`creator/out/voice/turn01.wav`, ...) win; otherwise the free offline
`espeak-ng` with `--espeak` if you installed it; otherwise a "hum" placeholder. Cloud voices
(lessons 15, 16, 19) need a parent's 18+ account.

---

## Exercise 1: Read the clock (Understand)

Run it and read the printed table. **Predict** the total length before you look: about how many words
per minute does the placeholder speak? Then compare with `timings.json`.

## Exercise 2: Captions (Analyze)

Open `captions.srt` in a text editor. Change `max_chars` to 30 and run again. More cues or fewer? Which
is easier to read on a phone? Why do we upload `captions.srt` with the video instead of only burning
the words into the picture (`--burn`)? (Think: people who turn captions off, translation, search.)

## Exercise 3: Your own voice (Apply)

Record turn 1 yourself (any recorder app; convert with `ffmpeg -i rec.m4a -ac 1 creator/out/voice/turn01.wav`).
Run again. **Predict:** do the captions for turn 1 still line up? Why? Record a friend for the GUEST only
if your friend says yes, their parent says yes, and your parent says yes too (lesson 23, Part B).

## Exercise 4: Zoom speed (Apply)

Change `zoom+0.0006` to `zoom+0.003`. Watch it. When does motion help, and when does it make people feel
sick or distract from the words?

## Exercise 5: Pauses (Create)

Change `GAP` from 0.3 to 0.0, then 1.0. Listen. Real podcasts sometimes overlap speakers slightly. How
would you make the GUEST start 0.2 seconds *before* the HOST finishes? (Lesson 22's mixer did this.)

---

## Reflection

1. Why build the timings first and the pictures and captions second?
2. What would you have to change if one turn's audio was recorded again and became longer?
