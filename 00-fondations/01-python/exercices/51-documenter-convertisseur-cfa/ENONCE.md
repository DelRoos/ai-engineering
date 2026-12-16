---
id: "0.1-ex51"
titre: "Documenter et écrire un convertisseur FCFA"
module: "0.1"
objectifs: [O4]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Documenter et écrire un convertisseur FCFA

**Objectif évalué** : O4 (documenter des fonctions avec des docstrings complètes `Args:`, `Returns:`, `Raises:`).

## Contexte

À Cotonou, Nadia prépare une petite bibliothèque de gestion de budget en FCFA (XOF et XAF) pour son équipe. Elle doit implémenter trois fonctions et rédiger pour chacune une docstring complète afin que ses collègues puissent consulter l'aide avec `help()`.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py`. Pour chacune des trois fonctions, **complète le code** (en conservant les contrôles fournis) **et rédige une docstring** contenant un résumé ainsi que les sections `Args:`, `Returns:` et `Raises:` :

### 1. `convert_xof_to_eur`

```python
def convert_xof_to_eur(amount_xof: int, *, rate: float = 655.957) -> float:
```

- Convertit `amount_xof` en euros en divisant par `rate`, arrondi à 2 décimales (`round(..., 2)`).

### 2. `allocate_budget`

```python
def allocate_budget(total_xof: int, ratios: dict[str, float]) -> dict[str, int]:
```

- Renvoie un dictionnaire `{poste: round(total_xof * ratio)}` pour chaque poste de `ratios`.

### 3. `format_fcfa`

```python
def format_fcfa(amount: int, currency: str = "XOF") -> str:
```

- Formate `amount` avec un espace comme séparateur de milliers, suivi d'un espace et de `currency.strip()` (exemple : `15000` -> `"15 000 XOF"`).

## Exemples

```python
>>> convert_xof_to_eur(655957)
1000.0
>>> allocate_budget(10000, {"loyer": 0.6, "stock": 0.4})
{'loyer': 6000, 'stock': 4000}
>>> format_fcfa(15000)
'15 000 XOF'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/51-documenter-convertisseur-cfa
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
