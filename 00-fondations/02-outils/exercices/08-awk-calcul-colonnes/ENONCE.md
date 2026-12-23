---
id: "0.2-ex08"
titre: "Calculer sur des colonnes avec awk, tr, head et tail"
module: "0.2"
objectifs: [O2]
difficulte: 1
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-23
---

# Calculer sur des colonnes avec awk, tr, head et tail

**Objectif évalué** : O2 (normaliser des caractères avec `tr`, extraire début/fin/tranches avec `head` et `tail`, filtrer et additionner des colonnes avec `awk`).

## Contexte

La présidente de la coopérative de Kara demande à Koffi et Aïcha le total des ventes dépassant 5 000 FCFA dans `ventes.csv`, après avoir nettoyé les espaces superflus et sauté la ligne d'en-tête.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `tr_transform(text, set1="", set2="", delete=False, squeeze=False)`

Simule `tr` sur `text` :

- Si `delete=True`, supprime tous les caractères présents dans `set1` (`tr -d`).
- Sinon, si `set1` et `set2` sont non vides, remplace chaque caractère de `set1` par celui au même rang dans `set2` (en répétant le dernier caractère de `set2` si `set2` est plus courte que `set1`).
- Si `squeeze=True`, compresse les suites de caractères identiques consécutifs appartenant au jeu cible (`set2` si remplacement, sinon `set1`).
- Lève `ValueError` si les arguments sont insuffisants.

### 2. `head_tail(lines, mode, n)`

Simule `head` et `tail` selon `mode` :

- `"head"` (`head -n n`) : les `n` premières lignes (`n >= 0`).
- `"head_drop_last"` (`head -n -n`) : toutes les lignes sauf les `n` dernières (`n >= 0`).
- `"tail"` (`tail -n n`) : les `n` dernières lignes (`n >= 0`).
- `"tail_from"` (`tail -n +n`) : à partir de la ligne `n` (1-indexée, `n >= 1`).
- Lève `ValueError` si `mode` est inconnu ou `n` invalide.

### 3. `awk_filter_and_sum(lines, delimiter=";", min_amount=0.0, amount_col=3, label_col=1, skip_header=True)`

Simule `awk -F';' 'NR > 1 && $3 > min_amount { s += $3; print $1, $3 } END { print s }'` :

- Lève `ValueError` si `amount_col < 1`, `label_col < 1` ou une ligne n'a pas assez de colonnes.
- Si `skip_header=True`, saute la ligne 1 (`NR == 1`).
- Découpe avec `line.split(delimiter)` (ou `line.split()` si `delimiter == ""`).
- Garde les lignes où `float(parts[amount_col - 1]) > min_amount`, formate `f"{label} {montant_brut}"` et additionne les montants dans `total`.
- Renvoie `(lignes_retenues, total)`.

## Exemples

```python
>>> tr_transform("KAR-01   Afi", set1=" ", squeeze=True)
'KAR-01 Afi'
>>> head_tail(["entete", "a", "b"], "tail_from", 2)
['a', 'b']
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/08-awk-calcul-colonnes
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
