---
id: "0.3-ex05"
titre: "Bilan : tester et corriger les frais d'un collègue"
module: "0.3"
objectifs: [O1]
difficulte: 1
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-27
---

# Bilan : tester et corriger les frais d'un collègue

**Objectif évalué** : O1 — écrire des tests pytest qui couvrent les cas normaux, les cas limites et les erreurs.

## Contexte

Le service de Mireille ouvre un guichet à Garoua, avec une nouvelle grille de frais. Son collègue Hamidou a écrit le calcul dans `fees.py`. Il l'a essayé avec 5 000 et 25 000 FCFA : les deux résultats étaient justes.

Le guichet ouvre lundi. Mireille te confie le fichier. Il contient **deux bugs**. À toi de les trouver avec des tests, puis de les corriger, avant qu'un client ne paie trop.

## La règle

Cette grille est inventée pour l'exercice. Elle est différente de celle du cours. Les montants sont des nombres entiers de FCFA.

- Un transfert va de 1 000 à 400 000 FCFA, ces deux montants inclus. Les autres sont refusés.
- Jusqu'à 10 000 FCFA inclus, les frais sont un forfait, c'est-à-dire un prix fixe : 100 FCFA.
- Au-dessus de 10 000 FCFA, les frais sont de 1,5 % du montant, arrondis au FCFA supérieur.
- Les frais ne dépassent jamais 3 000 FCFA : c'est le plafond.

La règle a toujours raison. Si `fees.py` donne autre chose, c'est `fees.py` qui est faux.

## Ce que tu dois faire

Tu travailles dans le dossier `starter/`. Il contient deux fichiers :

- `fees.py` : le code de Hamidou. Tu le corrigeras à l'étape 4, pas avant.
- `test_fees.py` : deux tests à écrire. Garde leurs noms.

La fonction `compute_fee(amount)` reçoit un montant et renvoie les frais. Si le montant est interdit, elle lève une `ValueError`, avec un message qui commence par « montant hors limites ».

### 1. Choisir les cas sur papier

N'ouvre pas encore `fees.py`. Avec la règle seule, prépare neuf cas :

| Cas à trouver | Nombre | Où les chercher |
| --- | --- | --- |
| Cas normaux | 3 | un au forfait, un à 1,5 %, un où le plafond joue ; chacun loin des bords |
| Cas limites acceptés | 4 | le premier et le dernier montant acceptés ; les deux voisins du bord entre forfait et 1,5 % |
| Cas refusés | 2 | juste avant le premier montant accepté, et juste après le dernier |

Écris chaque montant avec son résultat attendu, calculé à la main. Tu n'as pas à chercher le montant exact où le plafond commence. Prends un montant assez grand pour que 1,5 % dépasse nettement 3 000 FCFA.

### 2. Écrire les deux tests

Ouvre ton terminal Ubuntu, active l'environnement, puis va dans `starter/` :

```bash
source ~/projets/ai-engineering/.venv/bin/activate
cd ~/projets/ai-engineering/00-fondations/03-qualite/exercices/05-bilan-tester-les-frais/starter
code .
python -m pytest
```

Les deux tests échouent avec `NotImplementedError` : ils ne sont pas encore écrits. La dernière ligne ressemble à celle-ci (sortie relevée le 27 décembre 2026, la durée change) :

```text
============================== 2 failed in 0.19s ===============================
```

Dans `test_fees.py`, écris d'abord tes deux imports : `pytest`, et la fonction `compute_fee` du fichier `fees.py`. N'importe rien d'autre de `fees.py`. Puis écris les tests avec `parametrize`, une ligne par montant :

| Test | Ce qu'il vérifie |
| --- | --- |
| `test_fee` | Chacun de tes sept montants acceptés donne les bons frais. |
| `test_amount_out_of_limits` | Chacun de tes deux montants interdits est refusé avec une `ValueError`. |

### 3. Lire les échecs

Relance `python -m pytest -v`. Tu dois voir neuf résultats, un par cas. Certains sont rouges : c'est le but, tes tests ont trouvé les bugs.

Pour chaque échec, note le montant, les frais obtenus et les frais attendus. Refais ton calcul à la main. S'il est juste, le bug est dans `fees.py`. Un même bug peut faire échouer plusieurs cas : cherche ce que ces cas ont en commun.

### 4. Corriger `fees.py`

Ouvre maintenant `fees.py`. Corrige **un bug à la fois** : change le moins de lignes possible, enregistre, relance tous les tests. Au moins un échec doit disparaître, et aucun nouveau ne doit apparaître. Passe ensuite au second bug.

Ne change jamais un résultat attendu juste pour obtenir du vert. Garde aussi le nom de la fonction et le message de la `ValueError`.

À la fin, tu dois lire `9 passed`, ou plus si tu as ajouté des cas.

## Vérifier ton travail

Reviens à la racine du dépôt, puis lance le contrôle :

```bash
cd ~/projets/ai-engineering
python outils/check.py 00-fondations/03-qualite/exercices/05-bilan-tester-les-frais
```

Il attend d'abord que tes deux tests soient écrits. Ensuite, il juge deux choses :

- **tes tests** : ils réussissent avec un `fees.py` juste, et chacun des neuf cas échoue avec un `fees.py` où tout est faux ;
- **ta correction** : ton `fees.py` donne les bons frais pour d'autres montants que les tiens, et refuse toujours les montants interdits.

Lis le premier message : il dit s'il faut revoir un test ou `fees.py`.

## Pour toi, avant de finir

Hamidou avait essayé deux montants, et les deux étaient justes. Pourquoi n'a-t-il rien vu ? Réponds en une phrase, sur papier. Cette question n'est pas notée.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre les dossiers `solution/` et `tests/` qu'après avoir réussi, pour comparer ta façon de faire.
