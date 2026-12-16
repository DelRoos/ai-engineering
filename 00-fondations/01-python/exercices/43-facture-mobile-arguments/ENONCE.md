---
id: "0.1-ex43"
titre: "Facturation mobile money et arguments"
module: "0.1"
objectifs: [O4]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Facturation mobile money et arguments

**Objectif évalué** : O4 (utiliser des valeurs par défaut et passer des arguments nommés entre fonctions).

## Contexte

À Abidjan, Yao tient un kiosque de transfert mobile money. La plupart de ses clients envoient des sommes en `XOF` avec le tarif standard (`1,5 %`, minimum `100` FCFA), mais certains transferts sont urgents, utilisent une autre devise (`XAF`) ou bénéficient d'un taux négocié.

## Ce que tu dois faire

Le cadre `def` fournit les variables et les valeurs par défaut. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les.

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `compute_commission`

```python
def compute_commission(amount: int, rate: float = 0.015, min_fee: int = 100) -> int:
```

- Calcule `round(amount * rate)` et renvoie au moins `min_fee` (`max(min_fee, ...)`).

### 2. `build_transfer_label`

```python
def build_transfer_label(
    sender: str,
    receiver: str,
    currency: str = "XOF",
    urgent: bool = False,
) -> str:
```

- Construit la chaîne `f"{sender} -> {receiver} ({currency})"`.
- Si `urgent` vaut `True`, ajoute `"[URGENT] "` devant.

### 3. `total_with_fees`

```python
def total_with_fees(
    amounts: list[int],
    rate: float = 0.015,
    min_fee: int = 100,
) -> int:
```

- Pour chaque montant de `amounts`, additionne `amount` et `compute_commission(amount, rate=rate, min_fee=min_fee)`.
- Renvoie le total (et `0` si `amounts` est vide).

## Exemples

```python
>>> compute_commission(20000)
300
>>> compute_commission(2000, min_fee=150)
150
>>> build_transfer_label("Yao", "Aminata", urgent=True)
'[URGENT] Yao -> Aminata (XOF)'
>>> total_with_fees([2000, 20000])
22400
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/43-facture-mobile-arguments
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
