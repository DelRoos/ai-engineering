---
id: "0.1-ex13"
titre: "Ticket de caisse avec les f-strings"
module: "0.1"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Ticket de caisse avec les f-strings

**Objectif évalué** : O1 — mettre en forme nombres et textes avec les f-strings (`:,.0f`, `:.2f`, alignement, `\n`).

## Contexte

Fatou veut imprimer des tickets propres et alignés pour ses clients à Sandaga. Les grands montants doivent afficher un séparateur de milliers pour être lus d'un coup d'œil, et les colonnes doivent rester bien alignées.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Pour transmettre une réponse au test, écris `return` suivi de la valeur, par exemple `return size` pour une taille. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `format_amount_fcfa`

```python
def format_amount_fcfa(amount: float) -> str:
```

- Formate `amount` avec un séparateur de milliers (virgule) et 0 décimale (`:,.0f`), suivi d'un espace et de `"FCFA"`.

### 2. `format_receipt`

```python
def format_receipt(product: str, quantity: int, unit_price: float) -> str:
```

- Si `quantity < 0` ou `unit_price < 0`, lève une erreur `ValueError`.
- Calcule `total = quantity * unit_price`.
- Renvoie une chaîne de **3 lignes** séparées par `\n` (sans retour à la ligne final) :
  - Ligne 1 : `Produit : <product> | Qté : <quantity>` avec `product` aligné à gauche sur 12 caractères (`:<12`) et `quantity` aligné à droite sur 3 caractères (`:>3`).
  - Ligne 2 : `Prix u. : <unit_price> FCFA` avec `unit_price` affiché avec exactement 2 décimales (`:.2f`).
  - Ligne 3 : `Total   : <total> FCFA` avec `total` formaté avec séparateur de milliers et 0 décimale (`:,.0f`).

## Exemples

```python
>>> format_amount_fcfa(12500)
'12,500 FCFA'
>>> print(format_receipt("Beignets", 5, 100.0))
Produit : Beignets     | Qté :   5
Prix u. : 100.00 FCFA
Total   : 500 FCFA
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/13-ticket-fstring
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
