"""A tiny sample of very common passwords. Real lists hold millions."""

COMMON = frozenset(
    """123456 123456789 12345678 12345 1234567 1234567890 111111 000000 123123
    654321 password password1 qwerty qwerty123 qwertyuiop abc123 iloveyou admin
    welcome letmein monkey dragon football baseball superman batman sunshine
    princess master login shadow michael trustno1 changeme secret starwars
    whatever hello freedom""".split()
)
SWAPS = str.maketrans("@4031$5!7", "aaoelssit")


def is_common(password):
    """Also catches simple swaps such as P@ssw0rd."""
    lowered = password.lower()
    stripped = lowered.rstrip("!?.")
    return any(
        text in COMMON
        for text in (lowered, stripped, lowered.translate(SWAPS), stripped.translate(SWAPS))
    )
