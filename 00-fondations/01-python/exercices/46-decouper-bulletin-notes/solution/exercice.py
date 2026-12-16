"""Solution de référence : découper le calcul d'un bulletin scolaire en petites fonctions.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def compute_average(grades: list[float]) -> float:
    """Calcule la moyenne d'une liste de notes sur 20, arrondie à 2 décimales.

    Args:
        grades: liste non vide de notes comprises entre 0 et 20.

    Returns:
        Moyenne arrondie à 2 décimales.

    Raises:
        ValueError: si grades est vide ou contient une note hors de [0, 20].
    """
    if not grades:
        raise ValueError("La liste des notes ne peut pas être vide.")
    for grade in grades:
        if grade < 0 or grade > 20:
            raise ValueError("Chaque note doit être comprise entre 0 et 20.")

    return round(sum(grades) / len(grades), 2)


def determine_mention(average: float) -> str:
    """Détermine la mention associée à une moyenne sur 20.

    Args:
        average: moyenne comprise entre 0 et 20.

    Returns:
        Mention ('Très bien', 'Bien', 'Assez bien', 'Passable' ou 'Insuffisant').

    Raises:
        ValueError: si average est hors de [0, 20].
    """
    if average < 0 or average > 20:
        raise ValueError("La moyenne doit être comprise entre 0 et 20.")

    if average >= 16:
        return "Très bien"
    if average >= 14:
        return "Bien"
    if average >= 12:
        return "Assez bien"
    if average >= 10:
        return "Passable"
    return "Insuffisant"


def is_admitted(average: float, passing_grade: float = 10.0) -> bool:
    """Indique si l'élève est admis au vu de sa moyenne.

    Args:
        average: moyenne de l'élève.
        passing_grade: seuil d'admission (par défaut 10.0).

    Returns:
        True si average >= passing_grade, False sinon.
    """
    return average >= passing_grade


def build_report_card(
    student_name: str,
    grades: list[float],
    passing_grade: float = 10.0,
) -> dict[str, object]:
    """Assemble le bulletin complet en réutilisant les petites fonctions.

    Args:
        student_name: nom de l'élève.
        grades: liste non vide de notes sur 20.
        passing_grade: seuil d'admission (par défaut 10.0).

    Returns:
        Dictionnaire avec les clés 'student', 'average', 'mention' et 'admitted'.
    """
    # Chaque étape est déléguée à une fonction dédiée et testable séparément
    average = compute_average(grades)
    mention = determine_mention(average)
    admitted = is_admitted(average, passing_grade=passing_grade)
    return {
        "student": student_name,
        "average": average,
        "mention": mention,
        "admitted": admitted,
    }
