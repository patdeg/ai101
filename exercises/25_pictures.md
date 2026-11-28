# Exercise 25: Pictures

[Previous: Podcast Script](24_podcast_script.md) | [Index](README.md) | [Next: Long Video](26_long_video.md)

---

## What You Learned

- One palette and one style make many pictures look like one show (consistency)
- A picture must show what the words say **at that moment** (relevance)
- Phone photos can hide the GPS position where they were taken (EXIF)
- Real people: consent, and only what they actually did

Code: [`python/25_pictures.py`](../python/25_pictures.py). Offline, standard library only: the pictures
are drawn pixel by pixel into PPM files. Output: `creator/out/pictures/` and `creator/out/contact.png`.

**Who runs what:** you can draw, photograph and code your pictures alone. AI image generators need an
adult's account; a parent runs them, and every image still goes through this check.

---

## Exercise 1: Read the contact sheet (Understand)

Open `contact.png`. **Predict** which turn shows the school building. Now look: the school motif is
never used. Read `draw()` and explain why. Reorder the rules so turn 10 (roof repairs) gets the school.

## Exercise 2: The circular judge (Analyze)

The relevance check compares words in the depiction with words in the turn. But `draw()` picked the
motif *from* those words. Why does that make the check almost useless here? What kind of check would be
honest? (In real pipelines, a separate reviewer describes the picture **without** knowing the script.)

## Exercise 3: Your own photo (Apply)

Take a photo with a phone (of an object, not a person or your house), copy it to
`creator/out/pictures/`, and point one entry of `pictures.json` at it. Run the check. **Predict:** will it
find GPS data? Strip it with `ffmpeg -i photo.jpg -map_metadata -1 clean.jpg` and check again.

## Exercise 4: Real people (Evaluate)

Set `"real_person": "my friend"` on one entry. What does the check say? Now discuss:
- Is a public figure different from a classmate? Why?
- An AI picture of a real mayor shaking hands with a CEO they never met: what is wrong with it even
  if the video carries an AI label?

## Exercise 5: A new motif (Create)

Add a motif to `draw()` for a topic in your own story, using only `rect` and `circle` and the palette.
Keep it recognisable at 320 pixels wide (the size of the contact sheet).

---

## Reflection

1. What makes two pictures "look like the same show"?
2. Which picture checks can a program do, and which need human eyes?
