---
id: "0.3-ex11"
titre: "Remonter à la cause"
module: "0.3"
objectifs: [O3]
difficulte: 1
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-27
---

# Remonter à la cause

**Objectif évalué** : O3 — trouver et corriger un bug avec méthode.

## Contexte

À Thiès, au Sénégal, une petite compagnie de bus vend des billets pour quatre villes. Chaque soir, Coumba lance un programme. Il lit les ventes du jour, puis affiche la recette et le nombre de voyageurs par ville.

Ce soir, le programme plante. Coumba a pourtant compté la caisse : 29 300 FCFA. À toi de réparer le programme. Il contient **trois bugs**, et le premier cache les autres.

## La règle

Cette règle et ces prix sont inventés pour l'exercice.

- Un enfant occupe une place : il paie le même prix qu'un adulte.
- Une vente annulée ne compte pas, ni dans la recette, ni dans les voyageurs.
- Une vente payée de 0 billet est une erreur de saisie : le programme doit s'arrêter avec une `ValueError`.
- Une ville sans tarif doit aussi arrêter le programme.

Les prix sont écrits dans `fares.py`, et ils sont justes.

## Les fichiers

Tu travailles dans le dossier `starter/`.

| Fichier | Son rôle |
| --- | --- |
| `sales.csv` | Les ventes du jour. Ce fichier est juste : ne le modifie pas |
| `sales_file.py` | Lit les ventes, puis retire celles qui sont annulées |
| `fares.py` | Calcule le prix des billets |
| `day_report.py` | Appelle les deux autres et affiche le bilan. C'est lui qu'on lance |
| `enquete.py` | Ton carnet : deux nombres à noter pendant l'enquête |

Garde les noms des fonctions, et ce que `build_report` renvoie : un dictionnaire avec les clés `"total"` et `"travellers"`.

## Le bilan attendu

À la fin, `python day_report.py` doit afficher :

```text
Recette : 29300 FCFA
Voyageurs pour Dakar : 6
Voyageurs pour Mbour : 4
Voyageurs pour Tivaouane : 15
Voyageurs pour Touba : 4
```

## Ce que tu dois faire

Ouvre ton terminal Ubuntu, active l'environnement, puis va dans `starter/` :

```bash
source ~/projets/ai-engineering/.venv/bin/activate
cd ~/projets/ai-engineering/00-fondations/03-qualite/exercices/11-remonter-a-la-cause/starter
code .
python day_report.py
```

Lis les trois fichiers Python une fois. Puis suis les pannes **dans l'ordre**, une à la fois.

Pour arrêter le programme et lire ses variables, choisis ton outil : le débogueur de VS Code (leçon 3.2) ou pdb (leçon 3.3). Les deux conviennent. Dans VS Code, tout Python 3.11 ou plus récent convient : le programme n'a besoin d'aucune bibliothèque à installer.

### Panne 1 : une `KeyError`

1. Lis la dernière ligne du message, et regarde la valeur **caractère par caractère**.
2. L'endroit où le programme casse est-il faux, ou a-t-il reçu une mauvaise valeur ?
3. Remonte jusqu'à l'endroit où cette valeur naît, et corrige là.
4. Relance. Une autre erreur apparaît : c'est la panne 2.

### Panne 2 : une `ValueError`

**Ne corrige rien tout de suite.** Une fois corrigée, la panne ne te montrera plus ses valeurs.

1. Arrête le programme au moment où il plante :
   - avec VS Code, pose un point d'arrêt sur la dernière ligne de code que montre le traceback. Reviens ensuite sur `day_report.py`, puis tape `F5` ;
   - avec pdb, lance `python -m pdb -c continue day_report.py`.
2. Remonte d'un étage, vers la fonction qui appelle : un clic dans CALL STACK, ou `u` dans pdb. Regarde `sale`, la vente en cours.
3. Dans `enquete.py`, note le nombre d'enfants de cette vente dans `CHILDREN_AT_CRASH`.
4. Compare cette vente et la règle, puis corrige la cause.
5. Relance. Le programme ne plante plus.

### Panne 3 : une recette fausse, sans message

Le programme affiche maintenant 37 300 FCFA, au lieu de 29 300. **Là encore, lis avant de corriger.**

Dans `build_report`, les ventes font un trajet en quatre étapes : lire, retirer les annulées, calculer les prix, additionner. Contrôle d'abord au milieu.

1. Dans `sales.csv`, compte à la main les ventes payées. C'est le nombre que tu attends.
2. Arrête le programme juste **après** la ligne `paid = remove_cancelled(sales)`. Lis `len(paid)`, et note ce nombre dans `PAID_COUNT`, même s'il est faux. Surtout s'il est faux.
3. Le bug est-il avant ou après ce point ? Contrôle une autre frontière si tu hésites encore.
4. Corrige la cause, puis relance. Tu dois lire le bilan attendu.

Pour finir, efface tes `print` de contrôle et tes `breakpoint()`.

## Vérifier ton travail

Reviens à la racine du dépôt, puis lance la vérification :

```bash
cd ~/projets/ai-engineering
python outils/check.py 00-fondations/03-qualite/exercices/11-remonter-a-la-cause
```

Tu peux la lancer après chaque panne. Elle suit le même ordre que toi, et montre **un seul problème à la fois**. Le mot `skipped` compte les étapes qui attendent.

Elle essaie ton programme avec **d'autres fichiers de ventes**. Une réparation qui marche seulement avec `sales.csv`, ou qui cache l'erreur, est donc refusée.

Elle compare aussi tes deux nombres à ceux du programme de départ. Elle ne peut pas savoir avec quel outil tu les as lus, ni si tu les as devinés. Les lire toi-même est le vrai but de l'exercice : c'est ce geste qui te servira sur tes propres programmes.

Tu as corrigé trop vite, sans noter la valeur ? Annule ta correction avec `Ctrl+Z`, enregistre, lis la valeur, puis corrige de nouveau.

## Pour toi, avant de finir

Pour chaque bug, note deux endroits : celui où l'erreur se voit, et celui où elle naît. Lequel des trois fichiers Python n'avait aucun bug ? Cette question n'est pas notée.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre les dossiers `solution/` et `tests/` qu'après avoir réussi, pour comparer ta façon de faire.
