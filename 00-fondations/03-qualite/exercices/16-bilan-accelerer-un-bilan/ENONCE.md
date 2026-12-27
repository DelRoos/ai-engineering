---
id: "0.3-ex16"
titre: "Bilan : accélérer un bilan"
module: "0.3"
objectifs: [O5]
difficulte: 2
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-27
---

# Bilan : accélérer un bilan

**Objectif évalué** : O5 (première partie) — mesurer un programme et l'améliorer sans changer son résultat. Ici : accélérer un programme pas à pas, sans changer un seul résultat.

## Contexte

À Lubumbashi, en RDC, Mujinga gère un marché de quartier. Un programme prépare le rapport du jour, vendeur par vendeur. Il est juste. Mais Mujinga veut maintenant le relancer après chaque vente, et il est trop lent.

Son collègue Kapend l'a déjà accéléré une fois. Le nouveau programme était très rapide, et un vendeur avait disparu du rapport. Mujinga est revenue à l'ancienne version. Elle te confie le travail, avec une consigne : **le rapport ne doit pas changer**.

Le marché, les ventes et les règles sont inventés pour l'exercice. Les montants sont en francs congolais (FC).

## Les fichiers

Tout est dans `starter/` :

| Fichier | Contenu | À modifier ? |
| --- | --- | --- |
| `market_report.py` | Le rapport, juste mais lent | oui |
| `test_market_report.py` | Trois tests, déjà verts | oui, pour en ajouter |
| `gain.py` | Ta réponse à la partie 4 | oui |
| `market_data.py` | Les fonctions qui lisent les deux fichiers | non |
| `make_data.py` | Crée `vendors.csv` et `sales.csv` | non |
| `count_work.py` | Compte le travail du programme | non |

`vendors.csv` contient les codes des vendeurs inscrits, un par ligne. `sales.csv` contient les ventes :

```text
vendor,product,amount
V-061,poisson,7700
V-030,poisson,600
```

## Les règles du rapport

Le programme de départ les respecte déjà. Le tien doit les garder.

`build_report(vendors_path, sales_path)` renvoie une liste de tuples `(vendeur, total, meilleur produit, au-dessus ?)` :

- **Les lignes.** Il y a une ligne par vendeur inscrit, dans l'ordre de `vendors.csv`. Un vendeur inscrit qui n'a rien vendu a aussi sa ligne : `("V-009", 0, None, False)`.
- **Le meilleur produit.** C'est celui qui a rapporté le plus à ce vendeur, toutes ses ventes additionnées. En cas d'égalité, c'est le produit que ce vendeur a vendu en premier, dans l'ordre du fichier.
- **La moyenne du marché.** C'est le total de toutes les ventes, divisé par le nombre de vendeurs inscrits. La dernière valeur du tuple est `True` si le total du vendeur est strictement plus grand que cette moyenne.
- **Les vendeurs de passage.** Leur code n'est pas dans `vendors.csv`. Ils n'ont pas de ligne, mais leurs ventes comptent dans la moyenne.
- **Aucun vendeur inscrit.** Le rapport est une liste vide.

Un montant est toujours un entier plus grand que 0. Un code n'apparaît qu'une fois dans `vendors.csv`.

Voici un petit exemple, avec deux vendeurs inscrits, `V-001` et `V-002` :

```text
vendor,product,amount
V-002,huile,4000
V-001,farine,2500
V-002,sombe,1500
V-001,farine,3000
```

La moyenne est 11 000 / 2 = 5 500 FC. Aucun des deux vendeurs ne la dépasse :

```python
>>> build_report("vendors.csv", "sales.csv")
[('V-001', 5500, 'farine', False), ('V-002', 5500, 'huile', False)]
```

## Partie 1 : te protéger

Ouvre ton terminal Ubuntu, crée les données, puis lance les tests :

```bash
source ~/projets/ai-engineering/.venv/bin/activate
cd ~/projets/ai-engineering/00-fondations/03-qualite/exercices/16-bilan-accelerer-un-bilan/starter
python make_data.py
python -m pytest
```

Tu dois lire `3 passed`. Rien n'est téléchargé : les deux fichiers créés pèsent 16 Ko en tout.

Garde ensuite le rapport complet du programme de départ :

```bash
python market_report.py > reference.txt
```

Le signe `>` range ce que le programme affiche dans un fichier, au lieu de l'écrire à l'écran. Il remplace le fichier sans prévenir : ne relance pas cette commande après avoir changé le programme, tu perdrais ta référence.

**Ces deux protections ne suffisent pas.** La comparaison des rapports ne voit que les cas présents dans ces données. Les trois tests ne vérifient pas toutes les règles, et une faute classique leur échappe. Compare la liste des règles et les tests. Si tu doutes d'une règle, ajoute un test, avec un résultat calculé à la main. Il doit être vert sur le programme de départ. Fais-le **avant** d'accélérer.

## Partie 2 : mesurer

Une durée change à chaque lancement. Le but est donc fixé en quantité de travail, qui ne dépend pas du PC. `count_work.py` compte, pour deux tailles de marché :

- le nombre de lectures de chaque fichier ;
- le nombre d'opérations : valeurs lues dans les ventes, textes comparés ou cherchés, additions et comparaisons de montants.

```bash
python count_work.py
```

Voici les deux buts :

| Ce qu'on compte | Au départ | But |
| --- | --- | --- |
| Lectures de chaque fichier, avec 80 vendeurs | 81 et 240 | 2 au plus |
| Opérations, quand le marché est 4 fois plus grand | x 15,3 | x 5 au plus |

Notre solution lit chaque fichier une fois, et ses opérations sont multipliées par 4.

Note aussi la durée du programme de départ : lance trois fois `time python market_report.py`, et garde la plus petite valeur de `real`. Elle te servira à la fin. Le contrôle ne la vérifie pas.

Cherche ensuite où passe le temps, avec `cProfile` (leçon 4.2). Quelle fonction est appelée 240 fois ? Qui l'appelle ? Pour répondre à la seconde question, lis `market_report.py`.

## Partie 3 : accélérer, une chose à la fois

Il y a plusieurs lenteurs. Tu peux changer, ajouter ou supprimer des fonctions dans `market_report.py`. Garde seulement `build_report`, avec ses deux paramètres. Lis toujours les fichiers avec `read_vendors` et `read_sales` : ce sont elles qui comptent les lectures.

Pour chaque changement, suis l'ordre de la leçon 4.5 :

1. change **une seule** chose ;
2. lance `python -m pytest` ;
3. compare le rapport complet avec celui du départ :

   ```bash
   python market_report.py > after.txt
   diff reference.txt after.txt
   ```

   La commande `diff` affiche les lignes différentes. Si elle n'affiche rien, les deux rapports sont identiques. Sinon, `<` marque une ligne de `reference.txt`, et `>` une ligne de `after.txt` ;
4. lance `python count_work.py`, et note les nombres sur une feuille ;
5. garde ou annule. Puis recommence, jusqu'à ce que les deux buts soient atteints.

Quand c'est fait, mesure de nouveau la durée, de la même façon. Compare-la à celle du départ.

Si tu fais un commit, n'y mets ni les fichiers `.csv`, ni les fichiers `.txt` : on peut les recréer.

## Partie 4 : faut-il continuer ?

Tes deux buts sont atteints. Kapend propose encore une idée : remplacer la fonction qui écrit une ligne du rapport. Elle est appelée une fois par vendeur, donc 80 fois par rapport. Les deux versions donnent le même texte. Voici ses mesures, inventées pour l'exercice :

```text
Version actuelle : 100000 loops, best of 5: 2.4 usec per loop
Version de Kapend : 500000 loops, best of 5: 900 nsec per loop
```

Combien de **millisecondes** gagne-t-on sur un rapport entier ? Note le nombre dans `gain.py`, dans `GAIN_MS`. Tu peux écrire le résultat ou le calcul.

Puis réponds sur papier : la version de Kapend est difficile à relire. La gardes-tu ? Cette question n'est pas notée.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
cd ~/projets/ai-engineering
python outils/check.py 00-fondations/03-qualite/exercices/16-bilan-accelerer-un-bilan
```

Le contrôle avance dans cet ordre :

1. les trois tests fournis sont encore là, tous tes tests sont verts, et chacun vérifie vraiment le rapport ;
2. le rapport est juste, sur d'autres marchés que les tiens. **Un programme rapide mais faux est refusé** ;
3. les deux buts sont atteints, sur deux marchés de 40 et 160 vendeurs.

Le contrôle peut afficher plusieurs messages. Commence par ceux qui parlent d'un test ou d'un rapport faux. Il ne juge aucune durée. Il ne peut pas voir si tu as changé une seule chose à la fois : cet ordre te protège, toi.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre les dossiers `solution/` et `tests/` qu'après avoir réussi, pour comparer ta façon de faire.
