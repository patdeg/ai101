#!/usr/bin/env python3
################################################################################
# Example 23: Creator Safety and Rights - the preflight check
################################################################################
#
# First lesson of the creator series (23-29). Together they make a two-host
# AI news podcast, a long YouTube video and a YouTube Short:
#
#   23 safety and rights (this one)   24 script + fact-check   25 pictures
#   26 long video   27 Shorts   28 publish package   29 capstone (your own spec)
#
# Before you make anything, learn what can go wrong. This script is a
# "preflight check", like a pilot's checklist: it scans a folder (by default
# python/creator/out/, where your script and media live) for four kinds of trouble:
#
#   1. SECRETS   API keys and .env files that must never reach git or a video
#   2. PRIVACY   emails, phone numbers, addresses, school names (doxxing risk)
#   3. SENSITIVE topics (suicide, sexual violence, killing) that need care
#   4. (lesson 28 adds RIGHTS: every picture and sound needs a licence)
#
# A checker like this only catches patterns it knows. A clean result is NOT
# proof that something is safe. YOU are the real check.
# The exercise file (exercises/23_creator_safety.md) is the main lesson: a
# Socratic investigation of what YouTube actually documents.
#
# Who runs what: this lesson is 100% offline. No account, no key, no adult
# needed. (Accounts and keys for AI services belong to a parent: Claude,
# OpenRouter, Gemini, ElevenLabs and Tavily all require users to be 18+.)
#
# Usage:
#   python3 23_creator_safety.py            # scan python/creator/out/
#   python3 23_creator_safety.py some/dir   # scan another folder
#   python3 23_creator_safety.py --check    # offline self-test
#
################################################################################

import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'creator'))
import kit  # noqa: E402  (our shared helpers: python/creator/kit.py)

# Step 1: What a leaked key looks like. Real keys are long random strings with
# a known prefix. We never print a full key, only the first few characters.
KEY_PATTERNS = {
    'OpenRouter / OpenAI / Stripe style key': r'\bsk[-_][A-Za-z0-9_-]{20,}',
    'GitHub token': r'\bgh[pousr]_[A-Za-z0-9]{30,}',
    'AWS access key': r'\bAKIA[0-9A-Z]{16}\b',
    'Google API key': r'\bAIza[0-9A-Za-z_-]{30,}',
    'Groq key': r'\bgsk_[A-Za-z0-9]{20,}',
    'Tavily key': r'\btvly-[A-Za-z0-9_-]{16,}',
    'private key file': r'-----BEGIN [A-Z ]*PRIVATE KEY-----',
}

# Files that hold secrets by design. We flag them by NAME and never open them:
# a safety tool should not read your passwords either.
SECRET_FILE_NAMES = re.compile(r'^(.*\.env|\.env\..*|\.envrc|\.npmrc|secrets?\..*|credentials\.json|client_secret.*\.json|'
                               r'.*\.pem|.*-key\.json|id_rsa|id_ed25519)$')

# Step 2: Personal information. Any one of these can lead a stranger to a door.
PERSONAL = {
    'email address': r'\b[\w.+-]+@[\w-]+\.[\w.]+\b',
    'phone number': r'(\+\d{1,2}[ .-]?)?(\(\d{3}\)|\b\d{3})[ .-]?\d{3}[ .-]?\d{4}\b',
    'street address': r'(?i)\b\d{1,5} [a-z]+ (street|st|avenue|ave|road|rd|lane|ln|drive|dr|way|court|ct)\b',
    'school name': r'\b[A-Z][a-z]+ (High|Middle|Elementary)( School)?\b',
    'age': r"(?i)\b(i'?m|i am|aged?) \d{1,2}\b|\b\d{1,2}[- ]years?[- ]old\b",
}


def mask(secret):
    return secret[:6] + '...' + f'({len(secret)} chars)'


def scan_text(text):
    """Return (kind, what) findings for one piece of text."""
    found = []
    for kind, pattern in KEY_PATTERNS.items():
        found += [('SECRET', f'{kind}: {mask(m.group(0))}') for m in re.finditer(pattern, text)]
    for kind, pattern in PERSONAL.items():
        found += [('PRIVACY', f'{kind}: {m.group(0)}') for m in re.finditer(pattern, text)]
    found += [('SENSITIVE', topic) for topic in kit.sensitive_topics(text)]
    return found


def scan_folder(folder):
    """Return (findings, skipped): skipped files were NOT read, so NOT checked."""
    findings, skipped = [], []
    for root, dirs, files in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in ('.git', 'node_modules', '.venv', 'venv')]
        for name in files:
            path = os.path.join(root, name)
            if SECRET_FILE_NAMES.match(name):
                findings.append(('SECRET FILE', path))       # flagged, never opened
                continue
            try:
                if os.path.getsize(path) > 2_000_000:
                    raise ValueError('over 2 MB')
                with open(path, encoding='utf-8') as f:
                    text = f.read()
            except (ValueError, OSError):                   # UnicodeDecodeError is a ValueError
                skipped.append(path)                        # video, picture, or not UTF-8 text
                continue
            findings += [(kind, f'{path}: {what}') for kind, what in scan_text(text)]
    return findings, skipped


def git_ignores_env(folder):
    """Ask git itself: would a .env file in this folder be ignored?"""
    result = subprocess.run(['git', 'check-ignore', '-q', os.path.join(folder, '.env')],
                            capture_output=True)
    return {0: True, 1: False}.get(result.returncode)   # None = not a git repo


def self_test():
    # Fake keys built at run time, so this file never contains a key-shaped string.
    fake_key = 'sk-' + 'or-' + 'x' * 30
    text = (f'my key is {fake_key}\nmail me at kid@example.com or 555-123-4567\n'
            'I go to Lincoln High School, 42 Oak Street.\nThe report covers a suicide.\n')
    kinds = sorted(k for k, _ in scan_text(text))
    assert kinds.count('SECRET') == 1, kinds
    assert kinds.count('PRIVACY') == 4, kinds
    assert kinds.count('SENSITIVE') == 1, kinds
    assert fake_key not in str(scan_text(text)), 'a full key must never be printed'
    for key in ('sk_' + 'live_' + 'x' * 24, 'gh' + 'p_' + 'x' * 36, 'AK' + 'IA' + 'X' * 16):
        assert [k for k, _ in scan_text(key)] == ['SECRET'], key
    for private in ('call 5551234567', 'I go to Westview High', 'we live at 42 oak street', "I'm 99", '99 years old'):
        assert [k for k, _ in scan_text(private)] == ['PRIVACY'], private
    for hard in ('a story about sexual violence', 'he took his own life', 'a man was shot dead',
                 'A student was killed', 'the rapist was jailed'):
        assert [k for k, _ in scan_text(hard)] == ['SENSITIVE'], hard
    assert scan_text('We talked about solar panels on 3 roofs and a field of rapeseed.') == []
    assert scan_text('The board voted 5 to 2. It costs $1.2 million and saves $90,000.') == []
    for name in ('.env', '.env.local', 'prod.env', '.envrc', 'secrets.h', 'secrets.json', '.npmrc',
                 'client_secret_123.apps.json'):
        assert SECRET_FILE_NAMES.match(name), name
    assert not SECRET_FILE_NAMES.match('script.txt')
    print('Self-test passed: secrets, privacy and sensitive-topic checks work offline.')


if __name__ == '__main__':
    if '--check' in sys.argv:
        self_test()
        sys.exit(0)

    folder = sys.argv[1] if len(sys.argv) > 1 else kit.OUT
    if not os.path.isdir(folder):
        sys.exit(f'Error: there is no folder {folder}. Nothing was checked.')
    print('========================================')
    print(f'Preflight check: {folder}')
    print('========================================')

    findings, skipped = scan_folder(folder)
    for kind, what in findings:
        print(f'[{kind}] {what}')
    if skipped:
        print(f'[NOT CHECKED] {len(skipped)} file(s) are pictures, sound, video or too big to read, '
              f'e.g. {skipped[0]}. Look at those yourself (a key can hide in a screen recording).')
    if not findings:
        print('Nothing found. That is NOT proof it is safe: this only finds patterns it knows. Read it yourself.')

    ignored = git_ignores_env(folder)
    if ignored is False:
        print('[SECRET] git would NOT ignore a .env file here. Add ".env" to .gitignore now.')
    elif ignored:
        print('OK: git ignores .env files in this folder.')

    if any(k == 'SENSITIVE' for k, _ in findings):
        print('')
        print('Sensitive topic found. That is allowed in news, with care (see exercises/23):')
        print('  - no method or graphic detail, no sensational title or thumbnail')
        print('  - talk about the facts and about help, not about the act')
        print('  - add help information to the description:')
        print('    ' + kit.HELP_LINES)

    # Secrets are the one finding that must stop you: exit code 1 lets other scripts notice.
    sys.exit(1 if any(k.startswith('SECRET') for k, _ in findings) or ignored is False else 0)
