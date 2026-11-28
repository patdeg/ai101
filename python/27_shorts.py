#!/usr/bin/env python3
################################################################################
# Example 27: The YouTube Short - pick the bite, crop vertical, zoom, music
################################################################################
#
# Lesson 5 of the creator series. A Short is NOT a small copy of the long
# video. Someone swiping decides in about a second, has never heard of your
# show, and holds the phone upright. So:
#
#   1. PICK THE BITE  a run of turns that makes sense to a stranger: it starts
#                     with a fact, a number or a question, never "But..." or
#                     "That...", and never the greeting or the goodbye
#   2. CROP VERTICAL  9:16 out of a 16:9 picture, centred on the busy part
#   3. ZOOM           a slow push-in so the frame is alive
#   4. MUSIC UNDER    quiet music made by this script (your own work, so no
#                     copyright claim), about 18 dB under the voice. No music
#                     at all on a sensitive topic (a death, self-harm, assault).
#   5. A HOOK         one short line of text on top, true to the words
#
# Who runs what: 100% offline, teen alone. Needs lessons 24-26 first.
#
# Usage:
#   python3 27_shorts.py           # build out/short.mp4
#   python3 27_shorts.py --hook "Solar roofs: \$1.2M bet"   # write your own hook
#   python3 27_shorts.py --check   # offline self-test (no ffmpeg needed)
#
################################################################################

import importlib
import json
import math
import os
import re
import sys
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'creator'))
import kit  # noqa: E402
long_video = importlib.import_module('26_long_video')   # reuse lesson 26's captions + WAV writer

W, H = 720, 1280           # vertical. YouTube's own spec is "square or vertical"


def first_sentence(text):
    """Split after . ? ! followed by a space, so '$1.2 million' stays whole."""
    return re.split(r'(?<=[.?!])\s', text)[0]


WEAK_STARTS = {'and', 'but', 'so', 'that', 'this', 'it', 'they', 'he', 'she', 'next', 'not'}


# Step 1: Score every possible bite. This is a RECIPE, not magic: read it and
# argue with it (exercise 1).
def score(bite_turns, start, end, first_turn, last_turn, total_turns):
    opening = first_sentence(bite_turns[0]['text'])
    first_word = opening.split()[0].lower().strip(',')
    points = 0
    points += 2 if any(ch.isdigit() for ch in opening) else 0    # numbers grab attention
    points += 2 if '?' in bite_turns[0]['text'] else 0                  # so do questions
    points -= 5 if first_word in WEAK_STARTS else 0                     # needs earlier context
    points -= 10 if first_turn == 1 or last_turn == total_turns else 0  # greeting or goodbye
    points -= abs((end - start) - 30) / 10                              # about 30 s holds best (judgement)
    return points


def pick_bite(turns, timings, shortest=15, longest=58):
    candidates = []
    for a in range(len(turns)):
        for b in range(a, len(turns)):
            start, end = timings[a]['start'], timings[b]['end']
            if shortest <= end - start <= longest:
                s = score(turns[a:b + 1], start, end, a + 1, b + 1, len(turns))
                candidates.append((s, a + 1, b + 1, start, end))
    return sorted(candidates, reverse=True)


# Step 2: Where is the "busy" part of a picture? Count how much each column
# changes from one pixel to the next. Flat sky = 0, a drawing or a face = a lot.
def busiest_column(path):
    if not path.endswith('.ppm'):
        return 0.5                                   # shortcut: photos get a centre crop
    w, h, px = kit.read_ppm(path)
    busy = [sum(abs(px[(y * w + x) * 3] - px[((y + 4) * w + x) * 3]) for y in range(0, h - 4, 4))
            for x in range(w)]
    window = w * 9 // 32                             # a 9:16 slice of a 16:9 picture
    best = max(range(w - window), key=lambda x: sum(busy[x:x + window]))
    return (best + window / 2) / w


# Step 3: Music made from numbers: four soft chords, a classic pop progression.
def chords(seconds, rate=16000):
    progression = [(220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (261.6, 329.6, 392.0), (196.0, 246.9, 293.7)]
    samples = []
    for i in range(int(seconds * rate)):
        t = i / rate
        notes = progression[int(t / 2) % 4]          # a new chord every 2 seconds
        swell = 0.5 - 0.5 * math.cos(2 * math.pi * (t % 2) / 2)   # each chord swells in and out
        samples.append(0.15 * swell * sum(math.sin(2 * math.pi * f * t) for f in notes))
    return samples


def self_test():
    turns = [{'text': 'Welcome.'}, {'text': 'But that is odd.'}, {'text': 'It costs 5 dollars?'}, {'text': 'Bye.'}]
    timings = [{'start': i * 20.0, 'end': i * 20.0 + 19} for i in range(4)]
    best = pick_bite(turns, timings)[0]
    assert best[1:3] == (3, 3), best              # the turn with a number and a question
    assert len(chords(1.0)) == 16000
    assert kit.sensitive_topics('a report about suicide prevention') == ['suicide or self-harm']
    print('Self-test passed: bite picking, music and the sensitive-topic rule work offline.')


if __name__ == '__main__':
    if '--check' in sys.argv:
        self_test()
        sys.exit(0)

    turns = kit.load_turns()
    kit.need(os.path.join(kit.OUT, 'timings.json'), 26)
    with open(os.path.join(kit.OUT, 'timings.json')) as f:
        timings = json.load(f)
    if len(timings) != len(turns):
        sys.exit(f'Error: timings.json has {len(timings)} turns but script.txt has {len(turns)}. '
                 'The script changed: run lesson 26 again.')
    with open(os.path.join(kit.PICTURES, 'pictures.json'), encoding='utf-8') as f:
        picture_of = {p['turn']: p['file'] for p in json.load(f)}

    print('========================================')
    print('Best bites (score, turns, seconds)')
    print('========================================')
    candidates = pick_bite(turns, timings)
    if not candidates:
        sys.exit('No run of turns is 15-58 seconds long. Write more, or shorter, turns.')
    for s, a, b, start, end in candidates[:3]:
        print(f'{s:5.1f}  turns {a}-{b}  {end - start:4.1f}s  "{turns[a - 1]["text"][:50]}"')
    _, a, b, start, end = candidates[0]
    bite = turns[a - 1:b]
    length = end - start

    # Step 4: Safety rules for the bite.
    topics = kit.sensitive_topics(' '.join(t['text'] for t in bite))
    music = not topics                                # music would feel like decoration on a tragedy
    if '--hook' in sys.argv:                          # your own words beat any automatic cut
        rest = sys.argv[sys.argv.index('--hook') + 1:]
        if not rest:
            sys.exit('Write the hook after --hook, in quotes: --hook "Solar roofs: a $1.2M bet"')
        hook = rest[0]
    else:
        hook = first_sentence(bite[0]['text'])
        cut = hook.rfind(' ', 0, 37)                  # last space before the limit (-1 if none)
        hook = hook if len(hook) <= 40 else hook[:cut if cut > 0 else 37] + '...'
    if kit.sensitive_topics(hook):
        sys.exit('The hook names a sensitive topic. Titles and on-screen hooks are judged hardest: rewrite it.')
    with open(os.path.join(kit.OUT, 'hook.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(textwrap.wrap(hook, 22)))   # 2 short lines fit a phone; a file needs no escaping

    # Step 5: Captions for the bite only, with times shifted to start at 0.
    shifted = [(timings[n - 1]['start'] - start, timings[n - 1]['end'] - start) for n in range(a, b + 1)]
    with open(os.path.join(kit.OUT, 'short.srt'), 'w', encoding='utf-8') as f:
        f.write(long_video.captions(bite, shifted, max_chars=40))

    # Step 6: One vertical, zooming clip per turn of the bite.
    fps = 25
    with open(os.path.join(kit.OUT, 'short_segments.txt'), 'w') as listing:
        for n, (s0, s1) in zip(range(a, b + 1), shifted):
            nxt = shifted[n - a + 1][0] if n < b else length
            frames = max(1, round((nxt - s0) * fps))
            picture = os.path.join('pictures', picture_of.get(n, picture_of[1]))
            x = busiest_column(os.path.join(kit.OUT, picture))
            # scale the picture to the Short's height, then cut a 720-wide slice around x
            kit.ffmpeg('-i', picture, '-vf',
                       f"scale=-2:{H},crop={W}:{H}:'min(max(iw*{x:.3f}-{W // 2},0),iw-{W})':0,"
                       f"zoompan=z='min(zoom+0.0008,1.25)':d={frames}:x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2'"
                       f":s={W}x{H}:fps={fps}",
                       '-frames:v', str(frames), '-c:v', 'libx264', '-preset', 'ultrafast',
                       '-pix_fmt', 'yuv420p', f'sseg{n:02}.mp4')
            listing.write(f"file 'sseg{n:02}.mp4'\n")

    # Step 7: Audio. Cut the bite out of the episode; put music 18 dB under it.
    # 18 dB quieter = multiply by 10 ** (-18 / 20) = 0.126
    audio_in = ['-ss', f'{start:.3f}', '-t', f'{length:.3f}', '-i', 'episode.wav']
    if music:
        long_video.save_wav(os.path.join(kit.OUT, 'music.wav'), chords(length))
        audio_in += ['-i', 'music.wav']
        mix = '[1:a]volume=1.0[v];[2:a]volume=0.126[m];[v][m]amix=inputs=2:duration=first:normalize=0[a]'
    else:
        mix = '[1:a]anull[a]'
    style = "force_style='Fontsize=16,MarginV=70'"
    # expansion=none: a '%' in the hook is drawn as '%', not read as a drawtext code
    video = (f"[0:v]subtitles=short.srt:{style},"
             f"drawtext=textfile=hook.txt:expansion=none:fontsize=44:fontcolor=white:box=1:boxcolor=black@0.7:"
             f"boxborderw=20:x=(w-tw)/2:y=140[v]")
    kit.ffmpeg('-f', 'concat', '-i', 'short_segments.txt', *audio_in,
               '-filter_complex', f'{video};{mix}', '-map', '[v]', '-map', '[a]',
               '-c:v', 'libx264', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p',
               '-c:a', 'aac', '-shortest', 'short.mp4')
    for n in range(a, b + 1):
        os.remove(os.path.join(kit.OUT, f'sseg{n:02}.mp4'))

    print('')
    print(f'Chosen: turns {a}-{b}, {length:.1f} s.  Hook: "{hook}"')
    print('Music: ' + ('own chords, 18 dB under the voice' if music else f'NONE (topic: {", ".join(topics)})'))
    print(f'Short: {os.path.join(kit.OUT, "short.mp4")}')
