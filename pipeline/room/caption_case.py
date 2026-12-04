# ============================================================
# CAPTION CASE (his note on business v3, 2026-12-02: "I" must be a capital, "AI" must stay "AI")
# What : lower-cases a caption word for the calm style but keeps what must keep its capitals:
#        the pronoun I (I, I'm, I've, I'll, I'd), AI, and any word the project lists as a proper name.
# Use  : from caption_case import style;  text = style("I've")  ->  "I've";  style("AI") -> "AI";  style("The") -> "the"
# Never: never changes the spelling of a word, only its case.
# ============================================================
import re
KEEP = {"AI", "OpenAI", "ChatGPT", "StellaXafe", "Claude", "Python", "Nigeria", "Lagos", "TikTok", "YouTube", "WhatsApp", "Gmail"}
_KEEP_L = {k.lower(): k for k in KEEP}
def style(word):
    out = []
    for w in word.split():
        core = re.sub(r"^[^\w]+|[^\w]+$", "", w)
        low = w.lower()
        if re.fullmatch(r"i('(m|ve|ll|d))?", core.lower()): out.append(re.sub(r"^i", "I", low, count=1))
        elif core.lower() in _KEEP_L: out.append(low.replace(core.lower(), _KEEP_L[core.lower()], 1))
        elif core.lower() == "stellaxafe.com": out.append(low)
        else: out.append(low)
    return " ".join(out)
