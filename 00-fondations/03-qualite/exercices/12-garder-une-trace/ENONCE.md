---
id: "0.3-ex12"
titre: "Garder une trace"
module: "0.3"
objectifs: [O3]
difficulte: 1
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-27
---

# Garder une trace

**Objectif évalué** : O3 — trouver et corriger un bug avec méthode. Ici : écrire un journal utile, et savoir le lire.

## Contexte

À Lomé, une station de pompage remplit les réservoirs d'un quartier pendant la nuit. Chaque soir, le gardien de chaque réservoir envoie un relevé : le niveau d'eau, en pour cent. Vers 2 h, un programme calcule l'eau à pomper.

Ce matin, Akouvi n'a trouvé aucun résultat. Le programme s'était arrêté en pleine nuit, et ses `print` n'avaient été lus par personne. Elle te demande un programme qui va jusqu'au bout et qui laisse une trace claire.

Les règles, les réservoirs, les numéros et les codes sont inventés pour l'exercice.

## Les fichiers

Tout est dans `starter/` :

| Fichier | Contenu | À modifier ? |
| --- | --- | --- |
| `old_night.txt` | Le journal d'un autre programme, qui surveille les pompes | non |
| `findings.py` | Tes réponses sur ce journal | oui |
| `readings.csv` | Les relevés du soir : réservoir, niveau, téléphone et code du gardien | non |
| `pumping.py` | Les fonctions de calcul | oui, `plan_pumping` surtout |
| `night_run.py` | Le programme lancé la nuit | oui |

Les fonctions `read_readings` et `volume_to_pump` sont justes : ne les change pas. Garde aussi les noms des fonctions et des fichiers.

## Partie 1 : lire un journal

Ouvre `old_night.txt`. Il contient **deux** nuits. On s'intéresse seulement à la nuit du 15 au 16 novembre 2026.

Dans `findings.py`, remplace chaque `None` par ta réponse, entre guillemets :

- `PUMP_TO_WATCH` : la pompe qui marche encore, mais qu'il faut surveiller ;
- `PUMP_NOT_READ` : la pompe dont la mesure n'a pas pu être lue ;
- `TEXT_RECEIVED` : le texte que le programme a reçu à la place d'un nombre.

## Partie 2 : écrire le tien

Lance d'abord le programme de départ :

```bash
source ~/projets/ai-engineering/.venv/bin/activate
cd ~/projets/ai-engineering/00-fondations/03-qualite/exercices/12-garder-une-trace/starter
python night_run.py
```

Il s'arrête sur une `ValueError`, au troisième relevé. C'est la panne d'Akouvi. Lis aussi les lignes `reçu :` : que montrent-elles de trop ?

Remplace ensuite les `print` par des logs, et fais en sorte que le programme aille jusqu'au bout.

### Ce qu'il faut noter

À toi de choisir le niveau de chaque événement, avec les deux questions de la leçon 3.4 : une tâche a-t-elle échoué ? Sinon, quelqu'un doit-il s'en occuper ?

| Événement | Ce que le message contient | Pour t'aider à choisir |
| --- | --- | --- |
| Le traitement commence | ce que tu veux | Étape normale. C'est le premier message, écrit avant de lire le fichier |
| Un relevé est reçu, lisible ou non | le nom du réservoir | Utile seulement pour chercher un bug |
| Un réservoir est sous `LOW_LEVEL` | le nom du réservoir | Le pompage continue, mais quelqu'un doit aller voir |
| Un relevé ne peut pas être traité | le nom du réservoir, et le traceback | Ce réservoir n'est pas compté. Les autres le sont |
| Le fichier `readings.csv` est introuvable | ce que tu veux | Le programme ne peut rien faire. C'est son dernier message : il s'arrête, sans annoncer la fin normale |
| Le traitement est fini | le total, en m3 | Étape normale. C'est le dernier message |

Un relevé ne peut pas être traité si son niveau n'est pas un nombre, ou s'il n'est pas entre 0 et 100. Dans les deux cas, Python lève une `ValueError`.

Un relevé normal ne laisse que son détail. Un relevé trop bas ou illisible laisse en plus **un seul** message, au bon niveau.

### Les règles du journal

- Les messages vont dans le fichier `night.log`, à partir du niveau `INFO`. Écris `filename="night.log"`, sans dossier.
- Chaque ligne donne l'heure, le niveau, le nom du logger et le message.
- La sortie est réglée une seule fois, dans `night_run.py`. `pumping.py` crée seulement son logger.
- Il ne reste aucun `print` dans `pumping.py`.
- Le téléphone et le code du gardien ne sont écrits nulle part, même en `DEBUG`. Le nom du réservoir suffit. Si tu tiens à noter le téléphone, garde au plus ses deux derniers chiffres.

Le texte des messages est libre. Attention au signe `%` : dans un message qui contient `%s`, écris `%%` pour obtenir un seul `%`. Par exemple, `logger.info("%s : remise de 10 %%", "T-1")` écrit `T-1 : remise de 10 %`.

### Essayer

```bash
python night_run.py
cat night.log
```

Le total de la nuit doit être de 432 m3. Deux relevés n'ont pas pu être traités, et un réservoir est presque vide : les retrouves-tu dans ton journal ?

Chaque lancement écrit à la suite dans `night.log`. Pour repartir d'un fichier neuf, efface-le avec `rm night.log`.

Fais encore deux essais :

1. Règle le seuil sur `DEBUG` et relance. Le détail des relevés apparaît-il, sans téléphone ni code ? Remets ensuite `INFO`.
2. Renomme le fichier des relevés avec `mv readings.csv readings.bak`, relance, puis lis la fin de `night.log`. Remets-le avec `mv readings.bak readings.csv`.

Si tu fais un commit, n'y mets pas `night.log`.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
cd ~/projets/ai-engineering
python outils/check.py 00-fondations/03-qualite/exercices/12-garder-une-trace
```

Le contrôle copie ton code ailleurs et le lance avec d'autres relevés, dont les noms commencent par `K-`. Il le lance aussi sans `readings.csv`. Il regarde les niveaux et ce qui est noté, jamais tes phrases exactes. Ton `night.log` n'est ni lu, ni changé.

Le mot `skipped` compte les contrôles mis de côté : ils attendent que les premiers réussissent. Corrige le premier message, puis relance.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre les dossiers `solution/` et `tests/` qu'après avoir réussi, pour comparer ta façon de faire.
