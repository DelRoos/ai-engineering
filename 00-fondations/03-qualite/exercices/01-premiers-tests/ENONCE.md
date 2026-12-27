---
id: "0.3-ex01"
titre: "Écrire tes premiers tests"
module: "0.3"
objectifs: [O1]
difficulte: 1
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-27
---

# Écrire tes premiers tests

**Objectif évalué** : O1 — écrire des tests pytest qui couvrent les cas normaux, les cas limites et les erreurs. Ici, tu écris seulement trois tests simples.

## Contexte

À Douala, Clarisse organise une tontine. À chaque tour, tous les membres cotisent la même somme. L'argent réuni, la **cagnotte**, est remis à une seule personne, et le tour suivant à une autre.

Clarisse tient le cahier et relance les retards. Pour ce travail, elle garde une petite part de la cagnotte : la **retenue**. Son neveu a écrit `tontine.py` pour calculer la somme remise. Avant de s'en servir devant tout le monde, Clarisse veut des preuves. Tu vas écrire les tests.

Le code est donné, complet et juste. **Tu ne le corriges pas : tu écris seulement les tests.**

## La règle de la tontine

Cette règle est inventée pour l'exercice.

- La cagnotte est le nombre de membres multiplié par la cotisation. La personne dont c'est le tour cotise aussi.
- Si la cagnotte est inférieure à 20 000 FCFA, Clarisse ne garde rien.
- Sinon, elle garde 2 % de la cagnotte, arrondis au FCFA inférieur.
- Sa retenue ne dépasse jamais 5 000 FCFA.

La fonction à tester s'appelle `compute_payout(members, contribution)`. Elle reçoit le nombre de membres et la cotisation en FCFA. Elle renvoie la somme remise, en FCFA.

**Exemple calculé à la main.** 10 membres cotisent 3 000 FCFA chacun :

1. la cagnotte : 10 × 3 000 = 30 000 FCFA ;
2. la retenue : 2 % de 30 000 = 600 FCFA, moins que le maximum ;
3. la somme remise : 30 000 − 600 = 29 400 FCFA.

Donc `compute_payout(10, 3_000)` renvoie `29400`.

## Ce que tu dois faire

Tu travailles dans le dossier `starter/`. Il contient `tontine.py`, à lire sans le modifier, et `test_tontine.py`, à compléter.

### 1. Lance les tests avant d'écrire

Ouvre ton terminal Ubuntu. Active l'environnement, puis va dans `starter/` :

```bash
source ~/projets/ai-engineering/.venv/bin/activate
cd ~/projets/ai-engineering/00-fondations/03-qualite/exercices/01-premiers-tests/starter
python -m pytest
```

Les trois tests échouent. C'est normal. Voici un extrait de la sortie, relevée le 27 décembre 2026 :

```text
collected 3 items

test_tontine.py FFF                                                      [100%]

=================================== FAILURES ===================================
______________________________ test_usual_payout _______________________________

    def test_usual_payout():
        """Cagnotte ordinaire : l'organisatrice garde 2 %."""
>       raise NotImplementedError("À toi de jouer : écris le test de la retenue de 2 %")
E       NotImplementedError: À toi de jouer : écris le test de la retenue de 2 %
```

Lis la ligne `E`. `NotImplementedError` veut dire « pas encore écrit ». Le code de la tontine n'est pas en cause : ce test attend que tu l'écrives.

### 2. Calcule les résultats attendus

Prends une feuille. Calcule la somme remise avec la règle, **sans lancer le code**.

| Test à écrire | Ce qu'il vérifie | Membres | Cotisation | Somme remise |
| --- | --- | --- | --- | --- |
| `test_usual_payout` | Cagnotte ordinaire : la retenue est de 2 % | 12 | 5 000 | à calculer |
| `test_small_pot` | Petite cagnotte : aucune retenue | 6 | 2 500 | à calculer |
| `test_fee_cap` | Grosse cagnotte : la retenue s'arrête à 5 000 FCFA | 40 | 10 000 | à calculer |

Tu peux choisir d'autres nombres, si la cagnotte reste dans le même cas.

### 3. Écris le premier test et lance-le seul

Dans `test_tontine.py` :

1. En haut du fichier, à la place du commentaire, importe `compute_payout` depuis `tontine`.
2. Dans `test_usual_payout`, efface la ligne `raise NotImplementedError(…)`. Garde le nom de la fonction.
3. Écris ton test en trois temps : préparer, agir, vérifier.

Enregistre, puis lance ce seul test avec son node id :

```bash
python -m pytest test_tontine.py::test_usual_payout
```

Tu dois lire `1 passed`. Un `F` ? Lis la ligne `E` : le résultat obtenu est à gauche, le tien à droite. Refais ton calcul avant de changer quoi que ce soit.

### 4. Écris les deux autres tests

Fais pareil pour `test_small_pot` et `test_fee_cap`. Un `assert` d'une ligne suffit si tu le trouves clair. Lance ensuite tout le fichier :

```bash
python -m pytest
```

Tu dois lire `collected 3 items`, puis `3 passed`.

### 5. Vérifie que tes tests savent échouer

Un test toujours vert ne prouve rien. Dans `tontine.py`, écris `FEE_PERCENT = 3`, une faute volontaire, et enregistre. Lance `python -m pytest -q`. Avec les nombres du tableau, la sortie se termine ainsi (relevé du 27 décembre 2026) :

```text
FAILED test_tontine.py::test_usual_payout - assert 58200 == 58800
1 failed, 2 passed in 0.14s
```

Un seul test échoue, celui des 2 %. Les deux autres ne dépendent pas de ce nombre.

**Remets ensuite `FEE_PERCENT = 2`** et relance : `3 passed`. Si tu as changé autre chose dans `tontine.py`, cette commande le remet comme au départ :

```bash
git restore tontine.py
```

Elle efface tes changements dans ce fichier seulement. Tes tests ne bougent pas.

## Vérifier ton travail

Reviens à la racine du dépôt, puis lance la vérification :

```bash
cd ~/projets/ai-engineering
python outils/check.py 00-fondations/03-qualite/exercices/01-premiers-tests
```

Cette commande juge **tes tests**. Elle les lance d'abord sur le code juste : ils doivent tous réussir. Elle les lance ensuite sur cinq versions fausses de `tontine.py`. Pour chacune, au moins un de tes tests doit échouer. Si une version fausse passe sans être vue, le message dit quel comportement n'est pas surveillé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
