#!/usr/bin/env python3
################################################################################
# Example 25: Pictures - consistent, checked, and fair to real people
################################################################################
#
# Lesson 3 of the creator series. A video needs a picture on screen for every
# moment. Three questions matter more than "does it look cool":
#
#   1. CONSISTENT  Do all pictures look like one show (same colours, same style)?
#   2. CHECKED     Does each picture show what the words say at that moment?
#                  Does any photo carry hidden GPS data (EXIF) that says where
#                  you live?
#   3. FAIR        Is a real person shown? Did they agree? Is it what they did?
#
# This script draws simple flat pictures IN CODE (no library, no AI, no
# copyright worries: you made them), one per turn, with one fixed palette.
# Then it checks out/pictures/pictures.json, which you can edit to swap in
# your own drawings or photos.
#
# Who runs what:
#   Teen, offline: everything here, plus your own photos and drawings.
#   Parent only: AI image generators (accounts are for adults; images of real
#   people need extra care, see exercises/25_pictures.md).
#
# Usage:
#   python3 25_pictures.py          # draw pictures, check them, make a contact sheet
#   python3 25_pictures.py --check  # offline self-test
#
################################################################################

import json
import os
import re
import struct
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'creator'))
import kit  # noqa: E402

W, H = 640, 360          # small on purpose: fast to draw, ffmpeg scales it up later

# Step 1: ONE palette for the whole show. This is most of "consistency".
SKY, GROUND, ACCENT, DARK, LIGHT = (205, 228, 240), (90, 140, 90), (250, 160, 40), (40, 50, 70), (250, 250, 245)


class Canvas:
    def __init__(self):
        self.px = bytearray(bytes(SKY) * (W * H))

    def rect(self, x0, y0, x1, y1, color):
        for y in range(max(0, y0), min(H, y1)):
            row = y * W * 3
            self.px[row + x0 * 3: row + x1 * 3] = bytes(color) * (x1 - x0)

    def circle(self, cx, cy, r, color):
        for y in range(max(0, cy - r), min(H, cy + r)):
            half = int((r * r - (y - cy) ** 2) ** 0.5)
            self.rect(max(0, cx - half), y, min(W, cx + half), y + 1, color)


# Step 2: A tiny "illustrator": pick a motif from the words of each turn.
def draw(text):
    c = Canvas()
    words = text.lower()
    c.rect(0, 280, W, H, GROUND)                                  # the ground, in every picture
    # Every subject stays in the middle third (x 213-427): the vertical Short keeps only that slice.
    if m := re.search(r'\w*(?:solar|panel|power|electric|sun)\w*', words):
        c.circle(320, 80, 45, ACCENT)                             # the sun
        for i in range(2):
            c.rect(230 + i * 95, 190, 315 + i * 95, 270, DARK)    # panels
            c.rect(235 + i * 95, 195, 310 + i * 95, 225, (70, 90, 130))
        motif = 'sun over a row of solar panels'
    elif m := re.search(r'\w*(?:school|roof|repair)\w*', words):
        c.rect(230, 150, 410, 280, LIGHT)                         # building
        c.rect(220, 130, 420, 150, DARK)                          # flat roof
        for i in range(3):
            c.rect(250 + i * 55, 180, 280 + i * 55, 220, DARK)    # windows
        motif = 'a school building with a flat roof'
    elif m := re.search(r'\w*(?:cost|million|save|bill|\$)\w*', words):
        for i, height in enumerate((3, 5, 8)):
            for j in range(height):
                c.rect(235 + i * 60, 270 - j * 18, 285 + i * 60, 284 - j * 18, ACCENT)
        motif = 'three growing stacks of coins'
    elif m := re.search(r'\w*(?:vote|board)\w*', words):
        c.rect(240, 120, 300, 280, ACCENT)                        # 5 votes
        c.rect(340, 224, 400, 280, DARK)                          # 2 votes
        motif = 'a bar chart of a vote, tall bar and short bar'
    else:
        m = None
        c.circle(285, 170, 45, LIGHT)                             # two speech bubbles
        c.circle(360, 150, 40, ACCENT)
        motif = 'two speech bubbles, a conversation'
    if m:
        motif += f' (the words say "{m.group(0)}")'   # record WHY this picture was chosen
    return c.px, motif


# Step 3: EXIF. Phone photos hide extra data inside the JPEG file, often the
# GPS position where the photo was taken. Here is how to find it with no library.
def has_gps(jpeg_bytes):
    if jpeg_bytes[:2] != b'\xff\xd8':
        return False
    i = 2
    while i + 4 <= len(jpeg_bytes) and jpeg_bytes[i] == 0xFF:
        marker = jpeg_bytes[i + 1]
        size = struct.unpack('>H', jpeg_bytes[i + 2:i + 4])[0]
        segment = jpeg_bytes[i + 4:i + 2 + size]
        if marker == 0xE1 and segment[:6] == b'Exif\x00\x00':
            tiff = segment[6:]
            order = '<' if tiff[:2] == b'II' else '>'              # Intel or Motorola byte order
            ifd = struct.unpack(order + 'I', tiff[4:8])[0]
            count = struct.unpack(order + 'H', tiff[ifd:ifd + 2])[0]
            for n in range(count):
                tag = struct.unpack(order + 'H', tiff[ifd + 2 + 12 * n: ifd + 4 + 12 * n])[0]
                if tag == 0x8825:                                   # 0x8825 = "GPS info is here"
                    return True
        i += 2 + size
    return False


STOP = set('the a an and or of to in on is it this that with for are was be by at as from what they'.split())


def check(plan, turns):
    """Return a list of problems with the picture plan."""
    problems = [f'turn {n} has no picture in pictures.json'
                for n in range(1, len(turns) + 1) if n not in {p['turn'] for p in plan}]
    for p in plan:
        where = f"turn {p['turn']} ({p['file']})"
        path = os.path.join(kit.PICTURES, p['file'])
        kind = p['file'].lower().rsplit('.', 1)[-1]
        if p['turn'] > len(turns):
            problems.append(f'{where}: the script has only {len(turns)} turns now. '
                            'Remove this entry, or delete out/pictures/ and run again')
            continue
        if not os.path.exists(path):
            problems.append(f'{where}: file is missing')
        elif kind in ('jpg', 'jpeg') and has_gps(open(path, 'rb').read()):
            problems.append(f'{where}: photo contains GPS location. Strip it: '
                            f'ffmpeg -i {p["file"]} -map_metadata -1 clean.jpg')
        if kind not in ('jpg', 'jpeg', 'ppm'):               # our own .ppm drawings have no metadata
            problems.append(f'{where}: GPS NOT checked for .{kind} files. To be safe, make a clean copy: '
                            f'ffmpeg -i {p["file"]} -map_metadata -1 clean.png')
        if not p.get('licence') or not p.get('made_by'):
            problems.append(f'{where}: who made it, and under what licence? (needed for credits)')
        if p.get('real_person') and not p.get('consent'):
            problems.append(f"{where}: shows {p['real_person']} with no consent recorded")
        said = set(re.findall(r'[a-z]+', turns[p['turn'] - 1]['text'].lower())) - STOP
        shown = set(re.findall(r'[a-z]+', p['depiction'].lower())) - STOP
        if not said & shown:
            problems.append(f'{where}: picture "{p["depiction"]}" shares no word with what is said. '
                            'Relevant? (a word match is a weak judge: look yourself)')
    return problems


def self_test():
    # A minimal fake JPEG: start marker, one EXIF block whose list has the GPS tag, end marker.
    tiff = b'II*\x00' + struct.pack('<I', 8) + struct.pack('<H', 1) + struct.pack('<HHII', 0x8825, 4, 1, 0)
    app1 = b'Exif\x00\x00' + tiff
    fake = b'\xff\xd8' + b'\xff\xe1' + struct.pack('>H', len(app1) + 2) + app1 + b'\xff\xd9'
    assert has_gps(fake)
    assert not has_gps(fake.replace(struct.pack('<H', 0x8825), struct.pack('<H', 0x010F)))  # camera make tag only
    px, motif = draw('Solar panels on the roof')
    assert len(px) == W * H * 3 and 'solar' in motif
    turns = [{'text': 'The board voted on solar panels'}]
    good = {'turn': 1, 'file': 'x.ppm', 'depiction': 'solar panels', 'made_by': 'me', 'licence': 'own work'}
    bad = dict(good, depiction='a cat', real_person='my friend', licence='')
    assert [p for p in check([good], turns) if 'missing' not in p] == []
    assert len([p for p in check([bad], turns) if 'missing' not in p]) == 3
    assert any('NOT checked' in p for p in check([dict(good, file='x.png')], turns))
    assert any('only 1 turns' in p for p in check([good, dict(good, turn=2)], turns))
    assert any('no picture' in p for p in check([good], turns * 2))
    print('Self-test passed: GPS detection, drawing and picture checks work offline.')


if __name__ == '__main__':
    if '--check' in sys.argv:
        self_test()
        sys.exit(0)

    turns = kit.load_turns()
    os.makedirs(kit.PICTURES, exist_ok=True)
    plan_path = os.path.join(kit.PICTURES, 'pictures.json')

    # Step 4: Draw one picture per turn, unless you already made a plan.
    if not os.path.exists(plan_path):
        plan = []
        for n, turn in enumerate(turns, 1):
            px, motif = draw(turn['text'])
            name = f'turn{n:02}.ppm'
            kit.write_ppm(os.path.join(kit.PICTURES, name), W, H, px)
            plan.append({'turn': n, 'file': name, 'depiction': motif, 'made_by': 'drawn by code (lesson 25)',
                         'licence': 'own work', 'real_person': '', 'consent': ''})
        with open(plan_path, 'w', encoding='utf-8') as f:
            json.dump(plan, f, indent=2)
        print(f'Drew {len(plan)} pictures and wrote {plan_path}')
    with open(plan_path, encoding='utf-8') as f:
        plan = json.load(f)

    # Step 5: Check the plan.
    print('========================================')
    print('Picture check')
    print('========================================')
    problems = check(plan, turns)
    for p in problems:
        print('  - ' + p)
    print(f'{len(plan)} pictures, {len(problems)} problem(s)')

    # Step 6: A contact sheet: every picture in the plan on one page, so a HUMAN can look.
    # Each picture is scaled to the same size, joined ("concat"), then laid out 4 per row ("tile").
    files = [p['file'] for p in plan if os.path.exists(os.path.join(kit.PICTURES, p['file']))]
    inputs = sum((['-i', os.path.join('pictures', f)] for f in files), [])
    grid = ''.join(f'[{i}:v]scale=320:180,setsar=1[p{i}];' for i in range(len(files)))
    grid += ''.join(f'[p{i}]' for i in range(len(files))) + f'concat=n={len(files)},tile=4x{-(-len(files) // 4)}'
    kit.ffmpeg(*inputs, '-filter_complex', grid, '-frames:v', '1', 'contact.png')
    print(f'Contact sheet: {os.path.join(kit.OUT, "contact.png")}  <- look at it. Same style? Right moments?')
