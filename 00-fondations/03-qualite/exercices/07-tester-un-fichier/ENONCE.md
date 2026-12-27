---
id: "0.3-ex07"
titre: "Tester un fichier et un affichage"
module: "0.3"
objectifs: [O1]
difficulte: 1
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-27
---

# Tester un fichier et un affichage

**Objectif évalué** : O1 — écrire des tests pytest qui couvrent les cas normaux, les cas limites et les erreurs.

## Contexte

Dans un quartier de Zinder, au Niger, un forage donne de l'eau à plusieurs familles. Balkissa le gère. Chaque relevé du compteur est noté dans un fichier, avec le nom de la personne qui l'a lu. Un petit programme, `readings.py`, lit ce fichier, écrit un bilan et signale une fuite possible.

Le code est juste aujourd'hui. Balkissa veut des tests qui la préviennent si quelqu'un le casse demain. Ces tests ne doivent jamais toucher à ses vrais fichiers. Les règles et les nombres sont inventés pour l'exercice.

## Le code à tester

Le fichier des relevés est un CSV à deux colonnes : `reader` (la personne) et `meter` (le compteur, en m3, un nombre entier). Le compteur ne revient jamais à zéro. Par exemple :

```text
reader,meter
Mariama,870
Souleymane,884
Mariama,901
```

`readings.py` contient trois fonctions :

| Fonction | Ce qu'elle fait |
| --- | --- |
| `read_readings(path)` | Lit le fichier et renvoie une liste de dictionnaires, un par relevé. Le compteur devient un nombre. S'il est illisible, elle lève une `ValueError`. |
| `write_report(path, readings)` | Écrit le bilan dans un fichier. Elle ne renvoie rien. |
| `show_alert(volume)` | Affiche un message pour le volume pompé en un jour. Elle ne renvoie rien. |

Pour l'exemple, `read_readings` renvoie cette liste :

```python
[
    {"reader": "Mariama", "meter": 870},
    {"reader": "Souleymane", "meter": 884},
    {"reader": "Mariama", "meter": 901},
]
```

Avec cette liste, `write_report` écrit deux lignes, chacune terminée par `\n`. L'eau pompée est le dernier compteur moins le premier, ici 901 − 870 :

```text
Relevés : 3
Eau pompée : 31 m3
```

`show_alert` choisit son message et sa sortie :

| Volume | Message affiché | Sortie |
| --- | --- | --- |
| 40 m3 ou moins, par exemple 25 | `Normal : 25 m3 pompés` | normale (`stdout`) |
| plus de 40 m3, par exemple 52 | `ALERTE : 52 m3 pompés, cherche une fuite` | erreur (`stderr`) |

## Ce que tu dois faire

Tu travailles dans le dossier `starter/`. Lis `readings.py` **sans le modifier**. Puis complète `test_readings.py`, en gardant les noms des cinq tests.

Ouvre ton terminal Ubuntu, active l'environnement et va dans `starter/` :

```bash
source ~/projets/ai-engineering/.venv/bin/activate
cd ~/projets/ai-engineering/00-fondations/03-qualite/exercices/07-tester-un-fichier/starter
code .
python -m pytest
```

Les cinq tests échouent avec `NotImplementedError` : c'est normal, ils ne sont pas encore écrits. La dernière ligne ressemble à celle-ci (sortie relevée le 27 décembre 2026, la durée change) :

```text
============================== 5 failed in 0.66s ===============================
```

1. En haut de `test_readings.py`, écris tes imports : `pytest`, puis les trois fonctions de `readings`.
2. Pour chaque test, ajoute entre les parenthèses la fixture dont tu as besoin. Remplace ensuite la ligne `raise NotImplementedError(...)` par ton test :

| Test | Ce qu'il doit vérifier |
| --- | --- |
| `test_read_readings` | La liste renvoyée est la bonne : tous les relevés, les noms et les compteurs. Au moins un nom a un accent. |
| `test_unreadable_meter` | Un fichier où un compteur n'est pas un nombre provoque une `ValueError`. |
| `test_write_report` | Le fichier écrit contient le bon nombre de relevés **et** la bonne quantité d'eau pompée. |
| `test_normal_volume` | Pour un volume normal, le message et son nombre sont sur `stdout`. Rien n'est sur `stderr`. |
| `test_alert` | Pour un volume trop grand, le message et son nombre sont sur `stderr`. Rien n'est sur `stdout`. |

Trois règles :

- Choisis tes propres noms et tes propres nombres, et calcule les résultats attendus à la main.
- Chaque fichier lu ou écrit par tes tests est dans `tmp_path`.
- Écris `encoding="utf-8"` chaque fois que ton test écrit ou lit un fichier.

Écris un test, enregistre, relance, puis passe au suivant. À la fin, tu dois lire `5 passed`. Lance aussi `ls` : tes tests ne doivent avoir laissé ni CSV ni bilan dans `starter/`. Un dossier `__pycache__` est normal : Python le crée tout seul.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
cd ~/projets/ai-engineering
python outils/check.py 00-fondations/03-qualite/exercices/07-tester-un-fichier
```

Le contrôle lance tes tests quatre fois :

- sur le code juste : ils doivent tous réussir, et ne donner aux fonctions que des chemins dans `tmp_path` ;
- sur trois versions fausses de `readings.py` : chaque test doit échouer quand la fonction qu'il surveille se trompe.

Le message « reste vert alors que… » veut dire que ton test n'a pas vu une erreur. La suite du message dit laquelle.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre les dossiers `solution/` et `tests/` qu'après avoir réussi, pour comparer ta façon de faire.
