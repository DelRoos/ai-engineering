---
id: "0.1-ex50"
titre: "Annoter un profil d'agriculteur"
module: "0.1"
objectifs: [O4]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Annoter un profil d'agriculteur

**Objectif évalué** : O4 (annoter les types simples et avancés : `list[...]`, `dict[...]`, `str | None`).

## Contexte

À Bobo-Dioulasso, Salif numérise les fiches des producteurs d'une coopérative agricole. Pour faciliter la lecture et éviter les erreurs de type dans son équipe, chaque fonction utilise des annotations précises pour les listes, dictionnaires et valeurs optionnelles.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes (conserve les contrôles fournis) :

### 1. `build_farmer_profile`

```python
def build_farmer_profile(
    name: str,
    crops: list[str],
    /,
    *,
    phone: str | None = None,
) -> dict[str, object]:
```

- Renvoie `{"name": name.strip(), "crops": list(crops), "phone": phone}`.

### 2. `summarize_harvests`

```python
def summarize_harvests(harvests: dict[str, list[float]]) -> dict[str, float]:
```

- Vérifie pour chaque culture que la liste de poids n'est pas vide et qu'aucun poids n'est négatif (sinon lève `ValueError`).
- Renvoie un dictionnaire `{culture: round(sum(poids), 2)}`.

### 3. `find_farmer_phone`

```python
def find_farmer_phone(
    profiles: list[dict[str, object]],
    target_name: str,
) -> str | None:
```

- Cherche le premier profil dont `"name"` vaut `target_name.strip()`.
- Renvoie son `"phone"` si c'est une chaîne (`str`), sinon `None`.

## Exemples

```python
>>> p = build_farmer_profile("Salif", ["Coton", "Maïs"], phone="+226 70 00 00 00")
>>> summarize_harvests({"Coton": [120.5, 80.0]})
{'Coton': 200.5}
>>> find_farmer_phone([p], "Salif")
'+226 70 00 00 00'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/50-annoter-profil-agriculteur
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
