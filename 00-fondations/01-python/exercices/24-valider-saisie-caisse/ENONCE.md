---
id: "0.1-ex24"
titre: "Valider la saisie en caisse"
module: "0.1"
objectifs: [O2]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Valider la saisie en caisse

**Objectif évalué** : O2 — redemander une saisie utilisateur en boucle tant qu'elle n'est pas valide.

## Contexte

Au marché de Sandaga, Ibrahima saisit la quantité de beignets commandée et indique s'il faut enregistrer une nouvelle vente. Pour éviter que le programme ne plante sur une faute de frappe, il redemande tant que la saisie est invalide (sans jamais utiliser `eval()`).

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `ask_positive_quantity`

```python
def ask_positive_quantity(max_quantity: int = 50) -> int:
```

- Si `max_quantity < 1`, lève une `ValueError`.
- Dans une boucle `while True:`, appelle `input(f"Quantité (1 à {max_quantity}) : ")` et supprime les espaces autour avec `.strip()`.
- Vérifie avec `.isdigit()` que la saisie ne contient que des chiffres, convertis-la avec `int(...)`, puis vérifie que `1 <= quantity <= max_quantity`.
- Si c'est valide, renvoie la quantité. Sinon, affiche un message d'erreur avec `print(...)` et redemande.

### 2. `ask_yes_no`

```python
def ask_yes_no(prompt: str = "Continuer (o/n) ? ") -> str:
```

- Dans une boucle `while True:`, appelle `input(prompt)`, nettoie avec `.strip().lower()`.
- Si la réponse vaut `"o"` ou `"n"`, renvoie cette lettre.
- Sinon, affiche un message d'erreur avec `print(...)` et redemande.

## Exemples

```text
Quantité (1 à 20) : abc
Saisie invalide : entre un entier entre 1 et 20.
Quantité (1 à 20) : 0
Saisie invalide : entre un entier entre 1 et 20.
Quantité (1 à 20) : 12
-> renvoie 12

Continuer (o/n) ? oui
Réponds par 'o' ou 'n'.
Continuer (o/n) ? O
-> renvoie 'o'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/24-valider-saisie-caisse
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
