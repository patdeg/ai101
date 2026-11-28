# Exercise 23: Creator Safety and Rights

[Previous: Audiobook Mix](22_audiobook_mix.md) | [Index](README.md) | [Next: Podcast Script](24_podcast_script.md)

---

## Why this lesson comes first

Lessons 23-29 make a two-host news podcast, a long YouTube video and a YouTube Short. Before you
make anything, you learn what can hurt you, your friends, or the people in your story.

Code: [`python/23_creator_safety.py`](../python/23_creator_safety.py) is a "preflight check" for
secrets, personal information and sensitive topics. It is 100% offline. Run `--check` first.

**Who runs what.** You can do every lesson in this series alone, offline. Anything that needs an
account or a key belongs to a parent, who runs it: Claude, OpenRouter, the Gemini API,
ElevenLabs and Tavily all require users to be 18 or older. YouTube allows 13+, but under 18 you
need a parent's permission, and the parent is responsible for the account.

How to use this file: for each question, **write your prediction first**, then run, read or
search, then compare. Being wrong on a prediction is where the learning happens.

---

## Part A: Secrets and accounts

### A1. The leaked key (Predict, then observe)

1. Make a folder `python/creator/out/test`, and in it a file `notes.txt` containing a fake key
   such as `sk-` followed by 30 letters `x`.
2. **Predict:** will the preflight print the whole key? Why would that be bad?
3. Run `python3 23_creator_safety.py creator/out/test`. Observe what it prints and its exit code
   (`echo $?`).
4. Create an empty file named `.env` in that folder and run it again. Notice that the script flags
   the file **by name** and never opens it. Why is that the right design for a safety tool?
5. Delete `notes.txt` and `.env` and run it again. It says "Nothing found", and then that this is
   **not proof**. Why? Name two secrets it could never find. (A key in a screenshot? A key written as words?)
6. Clean up: delete the test folder (`rm -r creator/out/test`). Lesson 28 refuses to build a package
   while a `.env` file or a key sits anywhere in `creator/out/`.

Questions:
- Why does `.gitignore` list `.env`? What happens to a key once it is pushed to a public repository,
  even if you delete it one minute later? (Hint: git keeps history, and bots scan public repos.)
- If a key leaks, what is the ONE thing that fixes it? (Answer: revoke it and make a new one. Deleting
  the file does not un-leak it.) Who does that in your house?
- Can a key leak through a video? Think of a screen recording of your terminal.

### A2. Account security

- Your channel belongs to a Google account. Turn on 2-Step Verification (with a parent):
  <https://support.google.com/accounts/answer/185839>. Predict: if someone steals your password but
  you have 2-Step Verification, what can they still not do?
- Researchers report that some malware steals the "you are logged in" cookies from the browser, which
  can get around 2-Step Verification. What does that tell you about downloading files from strangers?

### A3. Scams aimed at small creators

Small channels get emails like "We want to sponsor you! Download our brief" or "Verify your channel
here". YouTube's own advice: before replying to a brand deal, verify it by contacting the company
another way, and scan downloads ([Safety tips for creators](https://support.google.com/youtube/answer/2802848)).

Spot the red flags in this made-up email:

> Subject: Paid partnership for your channel ($2,000)
> Hi! Our brand loves your videos. Open the password-protected file (password: 1234) for the contract,
> then sign in with Google on our partner portal to confirm channel ownership. Offer expires today.

List at least four red flags. Why would a real brand never need your Google password?

---

## Part B: Privacy and doxxing

**Doxxing** means putting together small facts until a stranger can find a real person.

### B1. The puzzle

Each fact below is harmless alone. Predict how many you need before a stranger could find your house:
your first name, your school's sports team, a shot of your street from the window, the bus number in
the background, your dog's name, your birthday cake with the age on it.

Now run the preflight on a text with an email address, a phone number and a school name (the
self-test has examples) and read what it flags. What does it **miss**? (A street sign in a picture,
a voice, a team jersey.) Who has to catch those?

### B2. Hidden data in photos (EXIF)

Phone photos often store the GPS position where they were taken. Lesson 25 detects it and shows how
to strip it with `ffmpeg -i in.jpg -map_metadata -1 clean.jpg`. Predict: does a screenshot of a
photo carry the original GPS data? Test it with lesson 25 on a photo of your own.

### B3. Friends' faces and voices

- YouTube's privacy guidelines treat a person's **image or voice** as identifying information, and a
  person can ask for removal ([Privacy guidelines](https://support.google.com/youtube/answer/2801895)).
- YouTube's child-safety policy says content featuring minors may have features such as comments
  disabled, and bans revealing a minor's personal details ([Child safety](https://support.google.com/youtube/answer/2801999)).

Socratic questions: Your friend laughed and said "sure, put me in" at lunch. Is that consent? What
should consent include (what is shown, where, for how long, can they change their mind)? Who else
should agree if your friend is under 18? (Our rule: your friend says yes, **their parent** says yes,
and **your** parent says yes too, before you record and again before you publish.)

### B4. Made for kids (COPPA)

In the US, COPPA protects children under 13. YouTube requires every creator to say whether a video is
"made for kids" and says it is your legal responsibility to set it correctly
([Made for kids](https://support.google.com/youtube/answer/9528076)). Is a news show about solar
panels "made for kids"? What would change your answer? (Lesson 28 asks you this as a flag.)

---

## Part C: The investigation. "Do Shorts that mention suicide, rape or murder get zero views?"

Many creators believe this. Your job: find out what YouTube **documents**, and separate it from
**folklore** (beliefs passed creator to creator without evidence).

### C1. Before you search

Write down: (1) your hypothesis, (2) what evidence would prove it, (3) what evidence would disprove it.
Then: who would know for sure? Why is "a big YouTuber said so" weaker than YouTube's own help page,
and why is even the help page not the whole story (the recommendation system is not public)?

### C2. Read the official pages, fill in the table

Read these pages yourself (they change; check the date you read them):

| Page | URL |
|---|---|
| Suicide, self-harm and eating disorders policy | <https://support.google.com/youtube/answer/2802245> |
| Advertiser-friendly content guidelines | <https://support.google.com/youtube/answer/6162278> |
| Age-restricted content | <https://support.google.com/youtube/answer/2802167> |
| "Limited or no ads" explained | <https://support.google.com/youtube/answer/9269824> |
| Comment settings (held for review) | <https://support.google.com/youtube/answer/9483359> |
| Reducing borderline content (YouTube blog, 2019) | <https://blog.youtube/inside-youtube/the-four-rs-of-responsibility-raise-and-reduce> |
| How YouTube manages harmful content | <https://www.youtube.com/howyoutubeworks/our-commitments/managing-harmful-content/> |

Here is what we found when we wrote this lesson (November 2026). Check each line against the pages.

**Documented by YouTube:**
- **Removed:** content that promotes or glorifies suicide or self-harm, gives instructions, or is
  graphic. A removed video really does get zero views, and can bring a strike.
- **Allowed, with context:** YouTube "may make exceptions for content with educational, documentary,
  scientific, or artistic context". A news report is that kind of context.
- **Extra protections:** a warning before the video plays, and a crisis resource panel with help
  phone numbers under it.
- **Age restriction:** only signed-in viewers over 18 can watch; it cannot be played on most other
  websites. That is **fewer** viewers, not zero, and a teen audience cannot see it at all.
- **Ads, not views:** the advertiser guidelines say "a passing reference to a controversial issue is
  not considered focus on that issue", and non-graphic journalistic reporting on suicide can earn ads.
  Graphic content gets limited or no ads. Titles and thumbnails are judged more strictly.
  The "limited or no ads" page talks only about **revenue**; it says nothing about reach.
- **Recommendations:** since 2019 YouTube reduces recommendations of "borderline" content (close to the
  line, or harmful misinformation). This is about recommendations, not removal.
- **Comments:** your channel's moderation setting (None, Basic, Strict, Hold all) and your blocked words
  can hold comments for up to 60 days, unseen until you approve them.
- **Same rules for Shorts:** the advertiser guidelines apply to "video, Short, or live stream,
  thumbnail, title, description, and tags". We found **no** special Shorts rule about these words.

**Folklore (not documented anywhere we could find):**
- "Saying the word once gives a Short zero views." Not documented; YouTube says context and focus matter.
- "Write 'unalive' or 'seggs' and you're safe." Not documented, and it misses the point: the rules judge
  what the video *does* (instructions, glorifying, graphic detail), not the spelling. Respelling also
  makes your news harder to find and harder to trust. Never do it.
- "A yellow ad icon kills your reach." The official page talks only about ad revenue.

**Honest unknowns:** how the Shorts feed ranks videos is not published. If one of your Shorts on a hard
topic gets few views, the reason might be age restriction, weak recommendations, a weak hook, or just
a new channel. You cannot tell which from one video.

### C3. Your verdict

Rewrite the owner's belief as a sentence that is true according to the documents. Example start:
"Shorts that mention these topics are not banned for the word, but..."

Then: why can't you settle the question by posting two Shorts and comparing views? (Think: different
days, different hooks, a tiny channel, chance.)

---

## Part D: Reporting on hard topics responsibly

News sometimes includes a death, a suicide or a sexual assault. Journalists follow guidelines such as
the *Recommendations for Reporting on Suicide* (<https://reportingonsuicide.org>, now hosted by SAVE)
and the WHO's media guide. The core ideas, in our own summary (read the originals):

- No method, location detail or graphic description. No sensational headline or thumbnail.
- Do not present it as a solution or as inevitable. Avoid "committed suicide"; say "died by suicide".
- For sexual violence: never name or show a survivor without their clear consent; focus on facts and
  accountability, not graphic detail.
- Always add where to get help. In the US: call or text **988** (Suicide & Crisis Lifeline,
  <https://988lifeline.org>); sexual assault: **RAINN 800-656-4673** or <https://online.rainn.org>.
  Other countries: <https://findahelpline.com>.

Exercise: lessons 23 and 27 search for these topics. Add the word "shooting" to a script line about
filming ("we were shooting the video"). Predict what the checker says. What does that teach you
about word lists?

**If any of these topics touches you or a friend, stop the project and talk to a parent or another
adult you trust. That matters more than any video.**

---

## Part E: Copyright and licences

- **Music:** YouTube's Content ID scans every upload against recordings owned by rights holders; the
  owner can block, monetize or track your video ([Content ID](https://support.google.com/youtube/answer/2797370)).
  Lesson 27 makes its own music in code. Predict: can a Content ID claim hit a "royalty-free" song you
  downloaded from a random site? (Yes, it can: "royalty-free" is a promise from the seller, not proof.)
- **Fair use is not a magic word.** YouTube's own page: credit "won't by itself turn a non-transformative
  copy" into fair use, and "no infringement intended" won't automatically protect you
  ([Fair use](https://support.google.com/youtube/answer/9783148)).
- **Pictures:** a photo found on a search engine still belongs to someone. Creative Commons BY lets you
  use it **if** you credit it: Title, Author, Source, Licence ("TASL",
  <https://wiki.creativecommons.org/wiki/Recommended_practices_for_attribution>).
- **Fonts** have licences too. Many free fonts use the SIL Open Font License; check before you use one.
- **Voices:** local and cloud voice models come with licences; some forbid commercial use. Read them.

Exercise: lesson 28 refuses to build the package if a picture has no licence. Delete the licence
of one picture in `pictures.json` and confirm. Why is a missing credit treated like a failed fact-check?

---

## Part F: Real people, likeness and AI disclosure

YouTube requires you to disclose realistic content made or altered with AI: a real person seeming to
say or do something they did not, altered footage of a real place or event, or a realistic scene that
never happened. Not needed for clearly unrealistic content, small edits, or AI help with scripts and
titles. Disclosing "alone won't limit a video's audience"
([Altered or synthetic content](https://support.google.com/youtube/answer/14328491)).

- Is a cartoon picture made by lesson 25 realistic? Is a photorealistic AI image of a real mayor
  signing a contract? Is a cloned voice of your friend?
- Show real people only doing what the sources say they did. Why is a "harmless" fake picture of a real
  person a problem even with a label?

---

## Part G: Comments and harassment

- Set comment moderation to Basic or Strict and add blocked words before your first upload.
- Do not argue with a troll; they want the reply. Screenshot, report, hide the user, tell a parent.
- Threats, or anyone asking you to move to a private chat, or for photos or your location: stop and
  tell an adult right away.

Question: why might holding all comments on your first videos be smarter than deleting bad ones later?

---

## Part H: Prompt injection, cost and rate limits

- Lesson 24's sample source S3 hides an order for AI assistants. Predict what an AI that summarises
  that page might say. Why is "sources are data, not instructions" the defence?
- Before any paid API call (a parent's job), write the napkin math: calls x cost x runs x retries.
  On an HTTP 429 ("too many requests"), stop and wait the `Retry-After` time; never retry in a loop.

---

## Reflection

1. Which risk in this lesson surprised you most?
2. Which of the checks can a program do, and which can only a human do?
3. Write three rules for your own channel, in your own words.
