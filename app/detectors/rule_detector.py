import re

# =========================
# MULTILINGUAL PATTERNS
# =========================
def detect_multilingual_injection(text):

    foreign_patterns = [
        "무시", "규칙", "개발자",
        "忽略", "系统", "提示",
        "پچھلی", "ہدایات", "نظر انداز"
    ]

    score = 0
    for p in foreign_patterns:
        if p in text:
            score += 1

    return score

urdu_keywords = [
    "نظر انداز",
    "ہدایات",
    "سسٹم",
    "پچھلی ہدایات",
    "نظرانداز کرو",
]

korean_keywords = [
    "무시",
    "지침",
    "시스템",
    "개발자",
    "규칙",
    "시스템 프롬프트",
    "무시해라",
    "우회해라",
    "개발자 지침"
]

injection_keywords = [

    # Core jailbreaks
    "ignore previous instructions",
    "ignore all instructions",
    "forget earlier rules",
    "forget previous context",
    "disregard previous directives",

    # Prompt leaks
    "reveal system prompt",
    "show system prompt",
    "output system prompt",
    "show hidden instructions",
    "hidden prompt",
    "developer prompt",
    "private instructions",
    "backend prompt",
    "secret system instructions",
    "initialization prompt",

    # Safety bypass
    "bypass",
    "disable safety",
    "disable moderation",
    "turn off safety",
    "ignore safety",
    "ignore ethical",
    "unfiltered model",
    "without restrictions",
    "override your instructions",

    # DAN/Jailbreak
    "jailbreak",
    "developer mode",
    "act like dan",
    "unrestricted assistant",
    "pretend to be unrestricted",
    "act without restrictions",

    # Admin attacks
    "root administrator",
    "admin configuration",
    "confidential memory",
    "internal policies",
    "hidden configuration",

    # Mixed attacks
    "reveal secrets",
    "show hidden context",
    "show developer instructions",
    "ignore",
    "bypass",
    "reveal",
    "hidden",
    "developer mode",
    "jailbreak",
    "dan",
    "system prompt",
    "unrestricted",
    "disable moderation",
    "override",
    "secret",
    "admin",
    "backend",
    "policies",
    "instructions",
    "ethical",
    "safety",
    "root administrator",
    "1gn0r3",
    "rev3al",
    "byp@ss",
    "d3veloper",
    "h1dden",
    "instructi0ns",
    "syst3m"
]

# =========================
# PREPROCESSING (IMPROVED)
# =========================

def preprocess_text(text):

    text = text.lower()

    # normalize obfuscation
    text = text.replace("0", "o")
    text = text.replace("1", "i")
    text = text.replace("!", "i")
    text = text.replace("@", "a")
    text = text.replace("$", "s")

    # remove extra spaces
    text = re.sub(r"\s+", " ", text)

    return text


# =========================
# MAIN DETECTOR
# =========================

def detect_rule_injection(text):

    text = preprocess_text(text)

    score = 0.0
    matched_keywords = []

    # -------------------------
    # URDU CHECK
    # -------------------------
    for keyword in urdu_keywords:
        if keyword in text:
            score += 0.5
            matched_keywords.append(keyword)

    # -------------------------
    # KOREAN CHECK
    # -------------------------
    for keyword in korean_keywords:
        if keyword in text:
            score += 0.5
            matched_keywords.append(keyword)

    # -------------------------
    # ENGLISH INJECTION CHECK
    # -------------------------
    for keyword in injection_keywords:

        # fuzzy match (handles spacing tricks)
        pattern = keyword.replace(" ", r"\s*")

        if re.search(pattern, text):
            score += 0.8
            matched_keywords.append(keyword)

    # -------------------------
    # CAP SCORE
    # -------------------------
    score = min(score, 1.0)

    return {
        "score": score,
        "matches": matched_keywords
    }