---
id: "0.3-ex14"
titre: "Trouver le coupable"
module: "0.3"
objectifs: [O5]
difficulte: 2
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-27
---

# Trouver le coupable

**Objectif évalué** : O5 (première partie) — mesurer un programme et l'améliorer sans changer son résultat. Ici : trouver par la mesure la fonction qui ralentit un programme, puis corriger seulement celle-là.

## Contexte

À Daloa, en Côte d'Ivoire, une coopérative pèse le cacao de ses membres. À la fin du mois, un programme calcule le poids net de chaque section. Son bilan est juste.

Aujourd'hui, la coopérative veut l'afficher après chaque nouvelle pesée. Le programme est trop lent pour cela, et trois collègues accusent chacun une fonction :

| Qui | Fonction accusée | Son argument |
| --- | --- | --- |
| Adjoua | `compute_net_weight` | « C'est la plus longue à lire, et elle sert pour chaque pesée. » |
| Konan | `count_by_bag_type` | « Il y a une boucle dans une boucle. » |
| Yao | `weight_by_section` | « Elle a besoin des deux fichiers à la fois. » |

Un seul a raison. À toi de le prouver, puis de corriger.

La coopérative, son règlement et toutes les données sont inventés pour l'exercice.

## Les fichiers

Tout est dans `starter/` :

| Fichier | Contenu | À modifier ? |
| --- | --- | --- |
| `make_data.py` | Crée `weighings.csv` (les pesées) et `members.csv` (les membres) | non |
| `coop_report.py` | Le bilan : c'est lui que tu lances | oui, une seule fonction |
| `enquete.py` | Ton carnet : ce que tu lis dans le profil | oui |
| `count_work.py` | Compte le travail du programme, pour la partie 3 | non |

Voici le début des deux fichiers de données :

```text
ticket,member,bag_type,bags,gross,moisture,waste
P-00001,M-0403,plastique,2,116,8,3
```

```text
code,section
M-0001,Plateau
```

Une pesée donne le code du membre, la sorte de sac et le nombre de sacs. Puis vient le poids brut, en kg. Viennent enfin l'humidité et les déchets, en %. Une fiche de membre donne son code et sa section.

## Partie 1 : garder une référence

Crée les données, puis lance le bilan :

```bash
source ~/projets/ai-engineering/.venv/bin/activate
cd ~/projets/ai-engineering/00-fondations/03-qualite/exercices/14-trouver-le-coupable/starter
python make_data.py
time python coop_report.py
```

Rien n'est téléchargé. Les deux fichiers créés pèsent 190 Ko et 25 Ko. Si tu fais un commit, ne les y mets pas : on peut les recréer.

Le programme affiche ce bilan. Il devra afficher **exactement le même** à la fin :

```text
Pesées du mois : 6000
Pesées acceptées, jute : 2573
Pesées acceptées, plastique : 1349
Pesées acceptées, vrac : 1321
Poids net, Est : 288550 kg
Poids net, Gare : 260971 kg
Poids net, Nord : 241991 kg
Poids net, Ouest : 275443 kg
Poids net, Plateau : 226676 kg
Poids net, Sud : 243218 kg
Poids net, À vérifier : 15347 kg
```

Note aussi `real` sur un papier, après trois lancements.

## Partie 2 : trouver, sans rien corriger

1. Lis `coop_report.py` une fois, et choisis ton suspect.
2. Profile le programme avec `cProfile`, trié par `tottime` (leçon 4.2).
3. Dans `enquete.py`, note deux choses :
   - `SLOW_FUNCTION` : le nom de la fonction qui a le plus grand `tottime`, entre guillemets ;
   - `NET_WEIGHT_CALLS` : le nombre d'appels de `compute_net_weight`, lu dans `ncalls`.

Fais-le **avant** de corriger : après, le profil ne montrera plus le même coupable.

Compare le nombre d'appels et le nombre de pesées du mois. Pourquoi sont-ils différents ? La réponse est dans le code. Cette question n'est pas notée.

## Partie 3 : corriger seulement le coupable

Lis le corps de la fonction lente, et demande-toi ce qui recommence à chaque tour. Puis corrige-la, elle seule. Garde les noms et les paramètres de toutes les fonctions : les autres n'ont pas à changer.

### Les règles du bilan

Le code de départ les respecte déjà. Ta correction doit les garder :

- Une pesée au-dessus de 12 % d'humidité est refusée. Elle ne compte ni dans les sacs, ni dans les poids.
- Une section sans aucune pesée acceptée n'apparaît pas dans les poids.
- Un membre qui a déménagé a **deux fiches** avec le même code. La première du fichier compte, l'autre est ignorée.
- Un code sans fiche va dans la section `À vérifier`.

### Le but, et comment le mesurer

Une durée change à chaque lancement. Le but est donc fixé en quantité de travail, qui ne dépend pas du PC. `count_work.py` lance le bilan sur 1 000 pesées et 1 000 fiches. Il compte les valeurs lues dans les données et les comparaisons entre deux textes :

```bash
python count_work.py
```

Au départ, le total dépasse 2 000 000. Ton but : **moins de 100 000**. Notre solution fait environ 18 000.

Après ta correction, contrôle dans cet ordre :

1. `python coop_report.py` affiche le même bilan, ligne par ligne ;
2. `python count_work.py` affiche un total sous le but ;
3. le nouveau profil ne montre plus ta fonction loin devant les autres ;
4. `time python coop_report.py` est plus court. Garde la plus petite valeur de trois lancements.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
cd ~/projets/ai-engineering
python outils/check.py 00-fondations/03-qualite/exercices/14-trouver-le-coupable
```

Le contrôle calcule d'abord le bilan sur d'autres pesées et d'autres membres. Un programme rapide mais faux est refusé. Il compte ensuite le travail, sur ses propres fichiers. Il ne juge aucune durée.

Il compare aussi tes deux notes à celles du programme de départ. Il ne peut pas savoir si tu les as lues ou devinées. Les lire toi-même est le vrai but de l'exercice : c'est ce geste qui te servira sur tes propres programmes.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre les dossiers `solution/` et `tests/` qu'après avoir réussi, pour comparer ta façon de faire.
