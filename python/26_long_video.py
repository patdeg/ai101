#!/usr/bin/env python3
################################################################################
# Example 26: The Long Video - voices, timings, captions, ffmpeg
################################################################################
#
# Lesson 4 of the creator series. A video is three tracks on one clock:
#
#   AUDIO     the two voices, one turn after another
#   PICTURES  one picture per turn, slowly zooming (so the screen is not frozen)
#   CAPTIONS  the words on screen at the moment they are said
#
# The key idea is TIMINGS: once you know when each turn starts and ends, the
# pictures and captions just follow the clock.
#
# Where do the voices come from? In this order:
#   1. out/voice/turn01.wav, turn02.wav ...   YOUR recordings (best lesson!).
#      Only your own voice, or a friend who said yes, with their parent's
#      yes AND yours too (lesson 23, Part B).
#   2. --espeak    the free, offline espeak-ng speech program, if installed
#   3. otherwise   a "hum" placeholder: one tone per word, low for HOST,
#                  high for GUEST. Not speech, but the timing is real.
#   Parent only: a cloud text-to-speech voice (lessons 15, 16, 19; 18+ accounts).
#
# Usage:
#   python3 26_long_video.py            # build out/long.mp4 + out/captions.srt
#   python3 26_long_video.py --burn     # also draw the captions into the picture
#   python3 26_long_video.py --espeak   # use espeak-ng for the voices
#   python3 26_long_video.py --check    # offline self-test (no ffmpeg needed)
#
################################################################################

import json
import math
import os
import shutil
import subprocess
import sys
import textwrap
import wave

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'creator'))
import kit  # noqa: E402

RATE = 16000        # samples per second: plenty for speech, small files
GAP = 0.3           # silence between turns, in seconds
VOICE_DIR = os.path.join(kit.OUT, 'voice')


# Step 1: The placeholder voice. Each word is a short buzzing tone whose
# length grows with the word's length, so long words take longer, like speech.
def hum(text, speaker):
    base = 120 if speaker == 'host' else 210          # low voice, high voice
    samples = []
    for n, word in enumerate(text.split()):
        length = 0.12 + 0.045 * len(word)             # seconds for this word
        pitch = base * (1 + 0.08 * math.sin(n))       # a little melody, like talking
        count = int(length * RATE)
        for i in range(count):
            envelope = math.sin(math.pi * i / count)  # fade in and out: no clicks
            t = i / RATE
            samples.append(0.3 * envelope * (math.sin(2 * math.pi * pitch * t)
                                              + 0.5 * math.sin(4 * math.pi * pitch * t)))
        pause = 0.35 if word[-1] in '.?!,' else 0.06  # breathe at punctuation
        samples += [0.0] * int(pause * RATE)
    return samples


def save_wav(path, samples):
    with wave.open(path, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b''.join(int(max(-1, min(1, s)) * 32767).to_bytes(2, 'little', signed=True)
                               for s in samples))


def voice_for(n, turn, use_espeak):
    """Return the WAV file for turn n, making a placeholder if needed."""
    mine = os.path.join(VOICE_DIR, f'turn{n:02}.wav')
    if os.path.exists(mine):
        return mine                                   # your recording always wins
    auto = os.path.join(VOICE_DIR, f'auto_turn{n:02}.wav')
    if use_espeak:
        voice = 'en+m3' if turn['speaker'] == 'host' else 'en+f3'
        # '--' ends the options: a line starting with '-' is read aloud, never taken as an option
        subprocess.run(['espeak-ng', '-v', voice, '-s', '160', '-w', auto, '--', turn['text']], check=True)
    else:
        save_wav(auto, hum(turn['text'], turn['speaker']))
    return auto


# Step 2: Captions. An SRT file is plain text: number, time range, words.
def stamp(t):
    ms = round(t * 1000)
    return f'{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}'


def captions(turns, timings, max_chars=84):
    """Split each turn into short cues (2 lines of 42 characters at most).
    Each cue gets a share of the turn's time equal to its share of the letters."""
    cues = []
    for turn, (start, end) in zip(turns, timings):
        pieces = math.ceil(len(turn['text']) / max_chars)        # how many cues this turn needs
        width = min(max_chars, len(turn['text']) // pieces + 12)  # near-equal cues: no lonely last word
        chunks = textwrap.wrap(turn['text'], width)
        letters = sum(len(c) for c in chunks)
        t = start
        for chunk in chunks:
            length = (end - start) * len(chunk) / letters
            cues.append((t, t + length, '\n'.join(textwrap.wrap(chunk, 42))))
            t += length
    return '\n'.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{text}\n' for i, (a, b, text) in enumerate(cues, 1))


def self_test():
    turns = [{'speaker': 'host', 'text': 'Hello there.'}, {'speaker': 'guest', 'text': 'word ' * 40}]
    srt = captions(turns, [(0.0, 1.0), (1.3, 11.3)])
    assert srt.startswith('1\n00:00:00,000 --> 00:00:01,000\nHello there.')
    assert all(len(line) <= 42 for line in srt.splitlines())
    assert stamp(3725.5) == '01:02:05,500'
    assert len(hum('one two', 'host')) > 0.3 * RATE
    print('Self-test passed: placeholder voice, timestamps and caption splitting work offline.')


if __name__ == '__main__':
    if '--check' in sys.argv:
        self_test()
        sys.exit(0)
    use_espeak = '--espeak' in sys.argv
    if use_espeak and not shutil.which('espeak-ng'):
        sys.exit('espeak-ng is not installed. Drop --espeak to use the placeholder voice.')

    turns = kit.load_turns()
    kit.need(os.path.join(kit.PICTURES, 'pictures.json'), 25)
    with open(os.path.join(kit.PICTURES, 'pictures.json'), encoding='utf-8') as f:
        picture_of = {p['turn']: p['file'] for p in json.load(f)}
    os.makedirs(VOICE_DIR, exist_ok=True)

    # Step 3: Voices, and the CLOCK: start and end time of every turn.
    files, timings, t = [], [], 0.0
    for n, turn in enumerate(turns, 1):
        path = voice_for(n, turn, use_espeak)
        length = kit.seconds_of(path)
        files.append(path)
        timings.append((t, t + length))
        t += length + GAP
    with open(os.path.join(kit.OUT, 'timings.json'), 'w') as f:
        json.dump([{'turn': n, 'speaker': tr['speaker'], 'start': round(a, 3), 'end': round(b, 3)}
                   for n, (tr, (a, b)) in enumerate(zip(turns, timings), 1)], f, indent=2)

    # Step 4: One audio file: each turn followed by a short silence (ffmpeg "apad").
    inputs = sum((['-i', p] for p in files), [])
    chain = ''.join(f'[{i}:a]aresample={RATE},apad=pad_dur={GAP}[a{i}];' for i in range(len(files)))
    chain += ''.join(f'[a{i}]' for i in range(len(files))) + f'concat=n={len(files)}:v=0:a=1[out]'
    kit.ffmpeg(*inputs, '-filter_complex', chain, '-map', '[out]', 'episode.wav')

    with open(os.path.join(kit.OUT, 'captions.srt'), 'w', encoding='utf-8') as f:
        f.write(captions(turns, timings))

    # Step 5: One short video clip per turn: the picture with a slow push-in.
    # zoompan makes `d` frames from one picture, zooming a tiny bit each frame.
    fps = 25
    with open(os.path.join(kit.OUT, 'segments.txt'), 'w') as listing:
        for n, (start, end) in enumerate(timings, 1):
            frames = max(1, round((end - start + GAP) * fps))
            kit.ffmpeg('-i', os.path.join('pictures', picture_of.get(n, picture_of[1])),
                       '-vf', f"scale=1280:-2,zoompan=z='min(zoom+0.0006,1.2)':d={frames}"
                              f":x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':s=1280x720:fps={fps}",
                       '-frames:v', str(frames), '-c:v', 'libx264', '-preset', 'ultrafast',
                       '-pix_fmt', 'yuv420p', f'seg{n:02}.mp4')
            listing.write(f"file 'seg{n:02}.mp4'\n")

    # Step 6: Glue the clips together and add the audio. Optionally burn captions.
    video_filter = ['-vf', 'subtitles=captions.srt', '-preset', 'ultrafast'] if '--burn' in sys.argv else ['-c:v', 'copy']
    kit.ffmpeg('-f', 'concat', '-i', 'segments.txt', '-i', 'episode.wav', *video_filter,
               '-c:a', 'aac', '-b:a', '128k', '-shortest', 'long.mp4')
    for n in range(1, len(turns) + 1):
        os.remove(os.path.join(kit.OUT, f'seg{n:02}.mp4'))

    total = timings[-1][1]
    words = sum(len(tr['text'].split()) for tr in turns)
    print('========================================')
    print('Long video')
    print('========================================')
    for n, ((a, b), tr) in enumerate(zip(timings, turns), 1):
        print(f'{a:6.1f} {b:6.1f}  {tr["speaker"]:5}  {tr["text"][:50]}')
    print(f'\n{total:.1f} s, {words / total * 60:.0f} words per minute')
    print(f'Video:    {os.path.join(kit.OUT, "long.mp4")}')
    print(f'Captions: {os.path.join(kit.OUT, "captions.srt")}  (upload this file with the video)')
