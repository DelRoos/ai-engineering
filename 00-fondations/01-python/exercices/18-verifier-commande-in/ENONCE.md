---
id: "0.1-ex18"
titre: "Vérifier une zone et un code promo avec in"
module: "0.1"
objectifs: [O2]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Vérifier une zone et un code promo avec in

**Objectif évalué** : O2 — tester l'appartenance avec `in` sur une collection et sur une chaîne de caractères.

## Contexte

Pour ses livraisons de beignets à Dakar, Ibrahima vérifie d'abord si le quartier du client fait partie des cinq zones desservies depuis Sandaga. Il contrôle ensuite les codes promotionnels saisis lors des commandes.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `is_delivery_zone`

```python
def is_delivery_zone(district: str) -> bool:
```

- Nettoie `district` avec `.strip().lower()`.
- Renvoie `True` si le nom nettoyé appartient à `DELIVERY_ZONES` (`("sandaga", "plateau", "médina", "ouakam", "parcelles")`), et `False` sinon.

### 2. `check_promo_code`

```python
def check_promo_code(code: str) -> str:
```

- Nettoie `code` avec `.strip().upper()`.
- Si `"VIP"` est présent dans le code nettoyé **et** que sa longueur est d'au moins `6` caractères, renvoie `"remise 20%"`.
- Sinon, si `"DAKAR"` **ou** `"TABASKI"` est présent dans le code nettoyé, renvoie `"remise 10%"`.
- Sinon, renvoie `"aucune remise"`.

## Exemples

```python
>>> is_delivery_zone("  Sandaga ")
True
>>> is_delivery_zone("Pikine")
False
>>> check_promo_code("vip2026")
'remise 20%'
>>> check_promo_code("VIP01")
'aucune remise'
>>> check_promo_code("dakar10")
'remise 10%'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/18-verifier-commande-in
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
