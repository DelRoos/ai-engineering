"""Exercice : annoter un profil d'agriculteur avec des types simples et avancés.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/50-annoter-profil-agriculteur
"""


def build_farmer_profile(
    name: str,
    crops: list[str],
    /,
    *,
    phone: str | None = None,
) -> dict[str, object]:
    """Construit la fiche typée d'un producteur agricole.

    Args:
        name: nom du producteur (positionnel uniquement, non vide).
        crops: liste non vide des cultures pratiquées (positionnel uniquement).
        phone: numéro de téléphone optionnel (nommé uniquement).

    Returns:
        Dictionnaire contenant 'name', 'crops' et 'phone'.

    Raises:
        ValueError: si name est vide ou si crops est vide.
    """
    # Contrôles fournis. Garde ces lignes.
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("Le nom du producteur ne peut pas être vide.")
    if not crops:
        raise ValueError("La liste des cultures ne peut pas être vide.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : renvoie le dictionnaire avec name, list(crops) et phone.")


def summarize_harvests(harvests: dict[str, list[float]]) -> dict[str, float]:
    """Calcule le poids total récolté (en kg) par culture.

    Args:
        harvests: dictionnaire associant chaque culture à une liste non vide de poids (>= 0).

    Returns:
        Dictionnaire associant chaque culture à son total arrondi à 2 décimales.

    Raises:
        ValueError: si une liste de poids est vide ou contient un poids négatif.
    """
    raise NotImplementedError("À toi de jouer : additionne et arrondis les poids pour chaque culture.")


def find_farmer_phone(
    profiles: list[dict[str, object]],
    target_name: str,
) -> str | None:
    """Recherche le numéro de téléphone d'un producteur par son nom.

    Args:
        profiles: liste de fiches de producteurs.
        target_name: nom recherché.

    Returns:
        Le numéro de téléphone (str) s'il existe, ou None sinon.
    """
    raise NotImplementedError("À toi de jouer : cherche target_name dans profiles et renvoie phone ou None.")
