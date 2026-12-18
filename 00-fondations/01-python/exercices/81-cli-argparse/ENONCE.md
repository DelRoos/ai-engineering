---
id: "0.1-ex81"
titre: "Outil en ligne de commande avec argparse"
module: "0.1"
objectifs: [O7]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Outil en ligne de commande avec `argparse`

**Objectif évalué** : O7 (construire une interface en ligne de commande structurée avec `argparse`).

## Contexte

Au marché de Sandaga à Dakar, Ibrahima veut remplacer la lecture manuelle de `sys.argv` par une véritable interface en ligne de commande avec `argparse`. Son outil doit accepter un fichier de ventes, un seuil minimal, une devise autorisée et un drapeau d'affichage détaillé.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions :

1. `build_parser() -> argparse.ArgumentParser` :
   - Crée un `ArgumentParser` avec une `description` non vide.
   - Ajoute un argument positionnel `input_file`.
   - Ajoute une option `--min-amount` de type `int` avec `default=0`.
   - Ajoute une option `--currency` avec `default="FCFA"` et `choices=["FCFA", "XOF", "XAF"]`.
   - Ajoute un drapeau `--verbose` avec `action="store_true"`.
2. `parse_args(argv: list[str] | None = None) -> dict[str, object]` :
   - Utilise `build_parser().parse_args(argv)`.
   - Lève `ValueError` si `min_amount < 0`.
   - Renvoie `{"input_file": ..., "min_amount": ..., "currency": ..., "verbose": ...}`.
3. `format_command_summary(config: dict[str, object]) -> str` :
   - Renvoie `"Analyse de <input_file> (seuil : <min_amount> <currency>, mode <mode>)"`, où `<mode>` vaut `"détaillé"` si `verbose` est vrai, et `"simple"` sinon.

## Exemples

```python
>>> cfg = parse_args(["sandaga.csv", "--min-amount", "500", "--verbose"])
>>> cfg
{'input_file': 'sandaga.csv', 'min_amount': 500, 'currency': 'FCFA', 'verbose': True}
>>> format_command_summary(cfg)
'Analyse de sandaga.csv (seuil : 500 FCFA, mode détaillé)'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/81-cli-argparse
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
