"""Exercice : découper le calcul d'un bulletin scolaire en petites fonctions.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/46-decouper-bulletin-notes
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
    # Contrôles fournis. Garde ces lignes.
    if not grades:
        raise ValueError("La liste des notes ne peut pas être vide.")
    for grade in grades:
        if grade < 0 or grade > 20:
            raise ValueError("Chaque note doit être comprise entre 0 et 20.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : calcule round(sum(grades) / len(grades), 2).")


def determine_mention(average: float) -> str:
    """Détermine la mention associée à une moyenne sur 20.

    Args:
        average: moyenne comprise entre 0 et 20.

    Returns:
        Mention ('Très bien', 'Bien', 'Assez bien', 'Passable' ou 'Insuffisant').

    Raises:
        ValueError: si average est hors de [0, 20].
    """
    # Contrôle fourni. Garde ces lignes.
    if average < 0 or average > 20:
        raise ValueError("La moyenne doit être comprise entre 0 et 20.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : renvoie la mention selon le palier.")


def is_admitted(average: float, passing_grade: float = 10.0) -> bool:
    """Indique si l'élève est admis au vu de sa moyenne.

    Args:
        average: moyenne de l'élève.
        passing_grade: seuil d'admission (par défaut 10.0).

    Returns:
        True si average >= passing_grade, False sinon.
    """
    raise NotImplementedError("À toi de jouer : compare average et passing_grade.")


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
    raise NotImplementedError("À toi de jouer : appelle compute_average, determine_mention et is_admitted.")
