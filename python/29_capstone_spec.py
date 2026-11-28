#!/usr/bin/env python3
################################################################################
# Example 29: Capstone - you write the spec, an AI writes the code, you review
################################################################################
#
# Lesson 7 of the creator series. Professionals who build with AI coding
# assistants spend most of their effort on two things the AI cannot do for
# them: saying EXACTLY what they want (the spec), and checking what came back
# (the review). This lesson trains both.
#
# How the capstone works:
#   1. Run this script. It writes out/spec.md, a template with 9 sections.
#   2. Fill it in for YOUR show idea (a new topic, a new feature, a weekly
#      format...). This script checks that every section is really filled.
#   3. A PARENT runs the AI coding assistant (Claude Code and similar tools
#      need an 18+ account) and gives it your spec. You sit next to them.
#   4. You review the result with the checklist this script prints, run every
#      --check, and decide: accept, or send it back with precise feedback.
#
# Usage:
#   python3 29_capstone_spec.py           # write the template, or check your spec
#   python3 29_capstone_spec.py --check   # offline self-test
#
################################################################################

import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'creator'))
import kit  # noqa: E402

SPEC = os.path.join(kit.OUT, 'spec.md')

# Each section: (heading, what a good answer contains)
SECTIONS = [
    ('Goal', 'One sentence: what will exist when this is done?'),
    ('Audience', 'Who watches or listens, and how old are they? (This decides "made for kids".)'),
    ('Sources', 'Where do the facts come from? Which kinds of source will you NOT trust alone?'),
    ('Rights and credits', 'Every picture, sound, font and voice: who made it, which licence?'),
    ('Safety and privacy', 'Sensitive topics? Real people, friends, faces, voices, school, location? Consent?'),
    ('Who runs what', 'What the teen runs alone offline, and what only a parent runs (keys, accounts, uploads).'),
    ('Budget and limits', 'Napkin math: calls x cost x runs. A number, even if it is $0.'),
    ('Done means', 'Checks anyone can run to prove it works, e.g. "--check passes", "short.mp4 is under 60 s".'),
    ('Out of scope', 'What you are deliberately NOT building this time.'),
]

PLACEHOLDER = 'TODO'

REVIEW_CHECKLIST = """
REVIEW CHECKLIST (read the code the AI wrote, line by line, with the parent)
  [ ] Can I explain what every function does, in my own words?
  [ ] Does it do what the spec says, and NOTHING the spec did not ask for?
  [ ] Does any line send data to the internet? To where, and why?
  [ ] Are keys read from the environment only, never written in the code or printed?
  [ ] Is anything uploaded or posted automatically? (It must not be.)
  [ ] Did it add a library? Who made it, is it maintained, did we need it?
  [ ] Does every script have a --check that passes? Did I run it myself?
  [ ] Did it delete or overwrite any file it should not touch?
  [ ] Run lesson 23's preflight on the project folder. Clean?
  [ ] What would break first if 1000 people used it? Do we care?
"""


def template():
    parts = ['# My show spec\n']
    for heading, hint in SECTIONS:
        parts.append(f'## {heading}\n<!-- {hint} -->\n{PLACEHOLDER}\n')
    return '\n'.join(parts)


def check_spec(text):
    """Return problems: missing sections, unfilled TODOs, and two rules that matter most."""
    problems = []
    for heading, _ in SECTIONS:
        m = re.search(rf'^## {re.escape(heading)}\s*\n(.*?)(?=^## |\Z)', text, re.MULTILINE | re.DOTALL)
        body = re.sub(r'<!--.*?-->', '', m.group(1), flags=re.DOTALL).strip() if m else ''
        if not m:
            problems.append(f'missing section: {heading}')
        elif not body or PLACEHOLDER in body:
            problems.append(f'not filled in yet: {heading}')
        elif heading == 'Who runs what' and 'parent' not in body.lower():
            problems.append('Who runs what: say which steps a parent runs (accounts, keys, uploads)')
        elif heading == 'Budget and limits' and not re.search(r'\d', body):
            problems.append('Budget and limits: write the napkin math with real numbers')
    return problems


def self_test():
    assert len(check_spec(template())) == len(SECTIONS)
    filled = template().replace(PLACEHOLDER, 'Done by a parent, costs 0 dollars, 3 runs.')
    assert check_spec(filled) == []
    assert any('napkin' in p for p in check_spec(filled.replace('0 dollars, 3 runs', 'nothing')))
    print('Self-test passed: the spec checker finds missing and unfilled sections offline.')


if __name__ == '__main__':
    if '--check' in sys.argv:
        self_test()
        sys.exit(0)
    if not os.path.exists(SPEC):
        with open(SPEC, 'w', encoding='utf-8') as f:
            f.write(template())
        print(f'Wrote a blank spec: {SPEC}\nFill in every section, then run this again.')
        sys.exit(0)
    with open(SPEC, encoding='utf-8') as f:
        problems = check_spec(f.read())
    for p in problems:
        print('  - ' + p)
    if problems:
        print(f'{len(problems)} thing(s) to fix before anyone writes code.')
        sys.exit(1)
    print('Spec complete. Hand it to the parent running the coding assistant.')
    print(REVIEW_CHECKLIST)
