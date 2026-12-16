"""Solution de référence : annoter un profil d'agriculteur avec des types simples et avancés.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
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
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("Le nom du producteur ne peut pas être vide.")
    if not crops:
        raise ValueError("La liste des cultures ne peut pas être vide.")
    return {
        "name": cleaned_name,
        "crops": list(crops),
        "phone": phone,
    }


def summarize_harvests(harvests: dict[str, list[float]]) -> dict[str, float]:
    """Calcule le poids total récolté (en kg) par culture.

    Args:
        harvests: dictionnaire associant chaque culture à une liste non vide de poids (>= 0).

    Returns:
        Dictionnaire associant chaque culture à son total arrondi à 2 décimales.

    Raises:
        ValueError: si une liste de poids est vide ou contient un poids négatif.
    """
    summary: dict[str, float] = {}
    for crop, weights in harvests.items():
        if not weights:
            raise ValueError(f"La liste des récoltes pour '{crop}' ne peut pas être vide.")
        for weight in weights:
            if weight < 0:
                raise ValueError(f"Un poids négatif a été trouvé pour '{crop}'.")
        summary[crop] = round(sum(weights), 2)
    return summary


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
    cleaned_target = target_name.strip()
    result: str | None = None
    for profile in profiles:
        if profile.get("name") == cleaned_target:
            phone = profile.get("phone")
            if isinstance(phone, str):
                result = phone
            break
    return result
