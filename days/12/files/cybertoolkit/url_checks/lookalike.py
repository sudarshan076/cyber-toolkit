import re

BRANDS = (
    "paypal", "google", "facebook", "instagram", "microsoft", "apple", "amazon",
    "netflix", "whatsapp", "github", "linkedin",
)
DIGIT_SWAPS = str.maketrans("0135", "oles")
SECOND_LEVEL = {"com", "co", "org", "net", "gov", "edu", "ac"}


def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, char_a in enumerate(a, 1):
        previous, row[0] = row[0], i
        for j, char_b in enumerate(b, 1):
            previous, row[j] = row[j], min(
                row[j] + 1, row[j - 1] + 1, previous + (char_a != char_b)
            )
    return row[-1]


def main_name(host):
    """'www.google.com.np' -> 'google'. An estimate, not the full public suffix list."""
    labels = host.split(".")
    if len(labels) >= 3 and len(labels[-1]) == 2 and labels[-2] in SECOND_LEVEL:
        return labels[-3]
    return labels[-2] if len(labels) >= 2 else labels[0]


def imitates(word, brand):
    if word == brand or word.translate(DIGIT_SWAPS) == brand:
        return True
    return len(brand) >= 6 and edit_distance(word, brand) == 1


def check(parts):
    host = parts.hostname
    name = main_name(host)
    if name in BRANDS:
        return []
    words = [word for word in re.split(r"[.-]", host) if word]
    for brand in BRANDS:
        if any(imitates(word, brand) for word in words):
            return [(40, f"looks like {brand} but is a different site")]
    return []
