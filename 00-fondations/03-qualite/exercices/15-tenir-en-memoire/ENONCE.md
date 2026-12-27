---
id: "0.3-ex15"
titre: "Tenir en mémoire"
module: "0.3"
objectifs: [O5]
difficulte: 2
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-27
---

# Tenir en mémoire

**Objectif évalué** : O5 (première partie) — mesurer un programme et l'améliorer sans changer son résultat. Ici : garder en mémoire seulement ce qui sert, et le prouver par une mesure.

## Contexte

Au Burkina Faso, Aminata prépare des bilans de pluie pour des agriculteurs. Dix stations envoient un relevé par jour. Le programme de son collègue Issouf donne les bons résultats sur une année.

Aminata veut maintenant traiter des dizaines d'années, sur un vieux PC. Le programme garde tous les relevés en mémoire : tôt ou tard, ça ne tiendra plus. Elle te demande le **même bilan**, sans tout garder.

Les stations portent des noms de vraies villes, mais tous les relevés sont inventés pour l'exercice.

## Les fichiers

Tout est dans `starter/` :

| Fichier | Contenu | À modifier ? |
| --- | --- | --- |
| `make_rain.py` | Crée les deux fichiers de relevés | non |
| `measure.py` | Affiche les résultats et les pics de mémoire | non |
| `findings.py` | Tes mesures du programme de départ | oui |
| `rain_report.py` | Les fonctions du bilan | oui |

Un fichier de relevés est un CSV à trois colonnes. La pluie, `rain`, est en millimètres :

```text
date,station,rain
2025-06-14,Dori,12
2025-06-14,Gaoua,panne
2025-06-15,Dori,0
2025-06-15,Gaoua,27
```

Aucune valeur ne contient de virgule.

## Partie 1 : mesurer avant de changer

Crée les données, puis lance la mesure :

```bash
source ~/projets/ai-engineering/.venv/bin/activate
cd ~/projets/ai-engineering/00-fondations/03-qualite/exercices/15-tenir-en-memoire/starter
python make_rain.py
python measure.py
```

La première commande écrit `rain_1_year.csv` (83 Ko) et `rain_5_years.csv` (413 Ko). Si tu fais un commit, n'y mets pas ces deux fichiers : on peut les recréer.

Pour chaque fichier, lis le pic de `total_by_station`. Note les deux nombres dans `findings.py`, en Mo, tels qu'ils sont affichés. Fais-le **avant** de toucher à `rain_report.py`.

Garde aussi la sortie complète sous les yeux : les résultats te serviront de référence.

## Partie 2 : ne garder que l'utile

Réécris `rain_report.py`. Voici le but :

- les résultats restent exactement les mêmes ;
- avec cinq fois plus de relevés, le pic de chaque fonction **ne grandit plus**.

Deux fonctions sont contrôlées. Garde leur nom et leurs paramètres :

| Fonction | Ce qu'elle renvoie |
| --- | --- |
| `total_by_station(path)` | Un dictionnaire : la pluie totale de chaque station, en mm |
| `wettest_day(path, station)` | Le tuple `(date, pluie)` du jour le plus pluvieux de cette station |

Tu peux changer, renommer ou supprimer `read_readings`. Tu peux lire avec `csv.DictReader` ou ligne par ligne.

### Les règles du bilan

Le code de départ les respecte déjà. Le tien doit les garder :

- Un relevé est valable si sa pluie est un nombre entier écrit seulement avec des chiffres. `0` est valable : il n'a pas plu.
- Les autres relevés sont ignorés : `panne`, une case vide, `-5`.
- Une station sans aucun relevé valable n'apparaît pas dans les totaux.
- En cas d'égalité, `wettest_day` renvoie le premier jour dans l'ordre du fichier. Si tous les relevés valables sont à `0`, c'est donc le premier d'entre eux.
- `wettest_day` renvoie `None` si la station est absente, ou si elle n'a aucun relevé valable.
- Un fichier vide, ou avec l'en-tête seul, donne `{}` et `None`, sans erreur.

Avec les quatre relevés montrés plus haut :

```python
>>> total_by_station("exemple.csv")
{'Dori': 12, 'Gaoua': 27}
>>> wettest_day("exemple.csv", "Gaoua")
('2025-06-15', 27)
```

### Mesurer après

Relance `python measure.py`. Compare d'abord les résultats, puis les pics des deux fichiers. Avec notre solution, les deux pics sont égaux : environ 0,05 Mo avec Python 3.12, et 0,18 Mo avec Python 3.14 (relevé du 27 décembre 2026).

Ces pics changent avec la version de Python. Tu n'as donc pas à les noter.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
cd ~/projets/ai-engineering
python outils/check.py 00-fondations/03-qualite/exercices/15-tenir-en-memoire
```

Le contrôle fabrique ses propres fichiers. Il vérifie d'abord les résultats, puis il compare le pic sur deux tailles, 12 000 et 60 000 relevés. Il ne juge ni la valeur exacte du pic, ni la durée.

Pour tes deux mesures, il accepte une plage assez large. Il ne peut pas prouver que tu as lancé `measure.py` : c'est pour toi que tu mesures.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre les dossiers `solution/` et `tests/` qu'après avoir réussi, pour comparer ta façon de faire.
