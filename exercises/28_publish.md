# Exercise 28: Publish (as PRIVATE)

[Previous: Shorts](27_shorts.md) | [Index](README.md) | [Next: Capstone](29_capstone_spec.md)

---

## What You Learned

- Publishing is paperwork, and the paperwork is where the rules live
- **Gates:** fact-check, credits, consent, privacy, secrets, out-of-date media. If one fails, nothing ships
- A podcast feed is an RSS file; the enclosure length must be the real file size
- YouTube's upload request has fields for **privacy**, **made for kids** and **AI disclosure**
- Everything goes up **private** first, from a **parent's** account

Code: [`python/28_publish.py`](../python/28_publish.py). Offline. It **never uploads**.
Output: `creator/out/publish/` (thumbnail, mp3, feed, description, two YouTube request bodies).

**Documented by YouTube:** the video resource has `privacyStatus` (private, unlisted, public; an
upload with no value defaults to **public**), `selfDeclaredMadeForKids` and `containsSyntheticMedia`
([videos resource](https://developers.google.com/youtube/v3/docs/videos)). The API terms require legal
age to form a contract ([API terms](https://developers.google.com/youtube/terms/api-services-terms-of-service)),
so the API path is a parent's.

---

## Exercise 1: Trip every gate (Understand)

**Predict** what happens, then try each: put back a wrong number in `script.txt`; empty one picture's
`licence`; give a picture `"real_person": "a classmate"`; use a title with a sensitive word; put a phone
number in a line of the script; change one word of the script and run 28 without re-running 26 and 27.
Why does the script refuse instead of warning?

## Exercise 2: Defaults matter (Analyze)

The YouTube API makes an upload **public** if you forget `privacyStatus`. Why does our package always
write `private`? Who should be allowed to flip it to public, and after what?

## Exercise 3: The thumbnail (Apply)

Open `thumbnail.jpg` at full size, then shrink it to 160 pixels wide (that is how it looks in a phone
feed). Can you read it? Why keep the bottom-right corner empty? Change the words to 2-4 better ones.

## Exercise 4: The description (Evaluate)

Read `description.txt`. Are the credits complete? Would a stranger know which parts were made by code?
Would you need `--realistic-ai`? Write down your reasoning using lesson 23, Part F.

## Exercise 5: The feed (Apply)

Open `feed.xml`. Find the enclosure. What breaks if `length` is 0, or if you change the `guid` of an
old episode? (Podcast apps use the guid to know what you already heard.)

## Exercise 6: The parent review (Create)

Write a one-page checklist that you and a parent go through together before switching a video from
private to public. Include comments settings, made-for-kids, AI disclosure, captions, and who in the
video agreed to be in it.

---

## Reflection

1. Which gate do you think will catch you most often?
2. Why is "private first" worth the extra step even when you are sure the video is fine?
