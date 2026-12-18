"""Tests de l'exercice « L'affiche de l'étal de Fatou »."""

from exercice import format_stall_sign


def test_affiche_bissap(capsys):
    format_stall_sign("Bissap frais", 250, 18)
    result = capsys.readouterr().out
    expected = "Produit : Bissap frais\nPrix : 250 FCFA | Stock : 18" + "\n"
    assert result == expected, (
        f"Pour ('Bissap frais', 250, 18), attendu {expected!r}, obtenu {result!r}. "
        "Vérifie les espaces autour des deux-points, du séparateur « | » et le saut de ligne '\\n'."
    )


def test_affiche_arachides(capsys):
    format_stall_sign("Arachides grillées", 500, 40)
    result = capsys.readouterr().out
    expected = "Produit : Arachides grillées\nPrix : 500 FCFA | Stock : 40" + "\n"
    assert result == expected, (
        f"Pour ('Arachides grillées', 500, 40), attendu {expected!r}, obtenu {result!r}. "
        "Utilise les variables reçues, pas des valeurs fixes."
    )


def test_stock_epuise(capsys):
    format_stall_sign("Jus de bouye", 300, 0)
    result = capsys.readouterr().out
    expected = "Produit : Jus de bouye\nPrix : 300 FCFA | Stock : 0" + "\n"
    assert result == expected, (
        f"Quand le stock vaut 0, attendu {expected!r}, obtenu {result!r}. "
        "Un stock nul doit quand même afficher « Stock : 0 »."
    )


def test_prix_nul(capsys):
    format_stall_sign("Échantillon gingembre", 0, 5)
    result = capsys.readouterr().out
    expected = "Produit : Échantillon gingembre\nPrix : 0 FCFA | Stock : 5" + "\n"
    assert result == expected, (
        f"Quand le prix vaut 0, attendu {expected!r}, obtenu {result!r}."
    )
