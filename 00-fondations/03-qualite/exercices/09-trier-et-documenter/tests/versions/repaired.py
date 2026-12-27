"""duration.py sans le bug connu : les durées avec des heures sont acceptées."""


def parse_duration(text):
    """Transforme « minutes:secondes » ou « heures:minutes:secondes » en secondes."""
    total = 0
    for part in text.split(":"):
        total = total * 60 + int(part)
    return total


def format_duration(seconds):
    """Écrit un nombre de secondes sous la forme « minutes:secondes »."""
    return f"{seconds // 60}:{seconds % 60:02d}"
