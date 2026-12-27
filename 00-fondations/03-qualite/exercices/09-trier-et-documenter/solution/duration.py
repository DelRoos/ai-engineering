"""Durées des émissions de la radio (règles inventées pour l'exercice)."""


def parse_duration(text):
    """Transforme une durée « minutes:secondes » en nombre de secondes.

    >>> parse_duration("2:30")
    150
    """
    minutes, seconds = text.split(":")
    return int(minutes) * 60 + int(seconds)


def format_duration(seconds):
    """Écrit un nombre de secondes sous la forme « minutes:secondes ».

    >>> format_duration(245)
    '4:05'
    """
    # 02d : toujours deux chiffres, avec un zéro devant si besoin.
    return f"{seconds // 60}:{seconds % 60:02d}"
