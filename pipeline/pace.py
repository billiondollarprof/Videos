# ============================================================
# PACE: count syllables in his words, so the edit list and the quality check measure his pace the same way
# What : syl(word) -> syllables as spoken. Letters and digits are spoken one by one ("C6" = see six = 2, "SS3" = 3).
# Why  : his note on the school vlog v2 (2026-12-03): "some places need 1.3, some can remain 1.2". The pace per
#        sentence decides the speed (edl.py) and is checked (17_quality_check.py check 12). A first counter read
#        "C6" as 1 syllable, so "I got C6 last time" looked half as fast as it was.
# Never: never let the two scripts count differently.
# ============================================================
import re

DIGIT = {"0": 2, "1": 1, "2": 1, "3": 1, "4": 1, "5": 1, "6": 1, "7": 2, "8": 1, "9": 1}
SAID_AS_WORD = {"WAEC": 2, "JAMB": 1, "NECO": 2, "UNESCO": 3}     # acronyms said as a word, not letter by letter

def syl(word):
    raw = re.sub(r"[^A-Za-z0-9]", "", word)
    if not raw: return 0
    if raw.upper() in SAID_AS_WORD and raw.isupper(): return SAID_AS_WORD[raw.upper()]
    if any(ch.isdigit() for ch in raw) or (raw.isupper() and len(raw) >= 2):
        return sum(DIGIT[ch] if ch.isdigit() else (3 if ch.upper() == "W" else 1) for ch in raw)
    w = raw.lower(); n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and n > 1 and not w.endswith(("le", "ee")): n -= 1
    return max(n, 1)
