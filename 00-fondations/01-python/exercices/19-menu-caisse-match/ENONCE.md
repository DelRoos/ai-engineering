---
id: "0.1-ex19"
titre: "Menu de caisse avec match / case"
module: "0.1"
objectifs: [O2]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Menu de caisse avec match / case

**Objectif évalué** : O2 — aiguiller vers plusieurs cas avec `match`, `case`, le motif `|` et le cas par défaut `case _`.

## Contexte

Sur sa caisse au marché de Sandaga, Fatou veut calculer rapidement les frais de paiement (espèces, Wave, Orange Money, carte) et afficher le libellé d'un sachet de beignets à partir d'un code court (`S`, `M` ou `L`).

## Ce que tu dois faire

Ajoute les branches `case` avant le cas par défaut fourni. Dans la seconde fonction, remplace la ligne `raise NotImplementedError(...)`. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes en utilisant `match` et `case` :

### 1. `get_payment_fee`

```python
def get_payment_fee(method: str) -> int:
```

- Nettoie `method` avec `.strip().lower()`.
- Avec `match`, renvoie les frais correspondants :
  - `"especes"` ou `"espèces"` → `0`
  - `"wave"` → `100`
  - `"orange_money"` ou `"om"` → `150`
  - `"carte"` → `300`
  - tout autre cas → garde le `case _:` fourni

### 2. `describe_beignet_pack`

```python
def describe_beignet_pack(pack_code: str) -> str:
```

- Nettoie `pack_code` avec `.strip().upper()`.
- Avec `match`, renvoie :
  - `"S"` → `"Petit sachet (5 beignets) — 500 FCFA"`
  - `"M"` → `"Sachet moyen (12 beignets) — 1000 FCFA"`
  - `"L"` → `"Grand sachet (25 beignets) — 2000 FCFA"`
  - tout autre cas (`case _:`) → `"Format inconnu"`

## Exemples

```python
>>> get_payment_fee("wave")
100
>>> get_payment_fee("om")
150
>>> get_payment_fee("cheque")
ValueError: Moyen de paiement inconnu : 'cheque'
>>> describe_beignet_pack("m")
'Sachet moyen (12 beignets) — 1000 FCFA'
>>> describe_beignet_pack("XL")
'Format inconnu'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/19-menu-caisse-match
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
