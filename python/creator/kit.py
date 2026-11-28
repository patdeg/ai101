"""Shared helpers for the creator series (lessons 23-29).

Every lesson imports this small file so the lessons themselves stay short.
Read it once; it has no secrets and makes no network calls.

Everything the lessons make goes to python/creator/out/ (gitignored), so you
can delete that folder at any time and start again.
"""

import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
SCRIPT = os.path.join(OUT, 'script.txt')
SOURCES = os.path.join(OUT, 'sources')
PICTURES = os.path.join(OUT, 'pictures')
os.makedirs(OUT, exist_ok=True)


# ---------------------------------------------------------------------------
# The script format used by every lesson:
#   HOST: words the first voice says [S1]
#   GUEST: words the second voice says [S2]
# [S1] means "this line is backed by source S1". Lines starting with # are notes.
# ---------------------------------------------------------------------------
def parse_script(text):
    """Return a list of turns: {'speaker': 'host'|'guest', 'text', 'cites'}."""
    turns = []
    for line in text.splitlines():
        m = re.match(r'\s*(HOST|GUEST)\s*:\s*(.+)', line, re.IGNORECASE)
        if m:
            spoken = m.group(2)
            cites = re.findall(r'\[(S\d+)\]', spoken)
            spoken = re.sub(r'\s*\[S\d+\]', '', spoken).strip()   # tags are never read aloud
            turns.append({'speaker': m.group(1).lower(), 'text': spoken, 'cites': cites})
    return turns


def need(path, lesson):
    """Stop with a friendly message if an earlier lesson's output is missing."""
    if not os.path.exists(path):
        sys.exit(f'Error: {os.path.relpath(path, HERE)} is missing. Run lesson {lesson} first.')


def load_turns():
    need(SCRIPT, 24)
    with open(SCRIPT, encoding='utf-8') as f:
        turns = parse_script(f.read())
    if not turns:
        sys.exit('Error: out/script.txt has no HOST: or GUEST: lines. Every spoken line starts with one.')
    for n, turn in enumerate(turns, 1):
        if not turn['text']:
            sys.exit(f'Error: turn {n} of out/script.txt has a speaker but no words. Write the line or delete it.')
    return turns


# ---------------------------------------------------------------------------
# ffmpeg: one helper so every lesson runs it the same way.
# ---------------------------------------------------------------------------
def ffmpeg(*args, cwd=OUT):
    if not shutil.which('ffmpeg'):
        sys.exit('Error: ffmpeg is not installed (https://ffmpeg.org/download.html).')
    cmd = ['ffmpeg', '-y', '-v', 'error', *args]
    result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if result.returncode != 0:
        hint = TEXT_HELP if re.search(r'font|No such filter', result.stderr, re.IGNORECASE) else ''
        sys.exit('ffmpeg failed:\n' + result.stderr[-2000:] + hint)


# On-screen text (captions, hooks, thumbnails) needs an ffmpeg built with
# libfreetype (drawtext), fontconfig (finding a font) and libass (subtitles).
TEXT_HELP = ('\nOn-screen text needs an ffmpeg built with libfreetype, fontconfig and libass. '
             'Check with: ffmpeg -filters | grep -E "drawtext|subtitles" (both must be listed).')



def seconds_of(path):
    """Length of an audio or video file, asked from ffprobe (comes with ffmpeg)."""
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                          '-of', 'csv=p=0', path], capture_output=True, text=True)
    return float(out.stdout.strip())


# ---------------------------------------------------------------------------
# Pictures without any library: a PPM file is a tiny text header plus raw
# red-green-blue bytes. ffmpeg reads it like any other image.
# ---------------------------------------------------------------------------
def write_ppm(path, width, height, pixels):
    with open(path, 'wb') as f:
        f.write(f'P6 {width} {height} 255\n'.encode())
        f.write(bytes(pixels))


def read_ppm(path):
    """Read back a PPM written by write_ppm (one-line header only)."""
    with open(path, 'rb') as f:
        header, pixels = f.read().split(b'\n', 1)
    _, w, h, _ = header.split()
    return int(w), int(h), pixels


# ---------------------------------------------------------------------------
# Sensitive topics. Finding one of these words does NOT mean "forbidden".
# It means: slow down, follow responsible-reporting practice (lesson 23),
# and add where to get help. Never respell the word to sneak past a filter;
# platforms judge the context and detail, and so should you.
# ---------------------------------------------------------------------------
SENSITIVE = {
    'suicide or self-harm': r'\b(suicid\w*|self[- ]harm\w*|kill(ed|s|ing)? (him|her|them|my|your)sel(f|ves)|'
                            r'(took|take|takes|taking) (his|her|their|my|your) own li(fe|ves))\b',
    'sexual violence': r'\b(rape[ds]?|raping|rapists?|sexual(ly)? (assault\w*|abuse\w*|violence))\b',  # not "rapeseed"
    'killing or violent death': r'\b(murder\w*|homicide\w*|shooting|shot dead|stabb\w*|killed|killings?)\b',
}

HELP_LINES = (
    'If this topic affects you: in the US call or text 988 (Suicide & Crisis Lifeline, 988lifeline.org); '
    'for sexual assault, RAINN 800-656-4673 or online.rainn.org. Elsewhere: findahelpline.com. '
    'Talk to a parent or a trusted adult.'
)


def sensitive_topics(text):
    """Names of the sensitive topics a text touches (empty list if none)."""
    return [name for name, pattern in SENSITIVE.items() if re.search(pattern, text, re.IGNORECASE)]
