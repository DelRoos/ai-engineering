# Journal de fabrication — `0.3/tester-fichiers`

## Recherche — 27 décembre 2026

### Décisions
- Page centrale : « How to use temporary directories and files in tests » (pytest 9.0.x, licence MIT).
- Python 3.14 pour `csv`, les exceptions et `open` : c'est la version des relevés. La page `/3/` de `open` décrit déjà la version 3.15, où l'encodage par défaut change.
- Une recherche en anglais et une en français.

### Écarté
- Les pages `latest`, 6.2 à 8.x de pytest : autre version.
- Tutoriels en français et billets de blog, vus seulement dans les résultats, non lus.

### Doutes
- aucun.

## Extraction — 27 décembre 2026

### Décisions
- 10 faits, citations recopiées du texte gardé par `lire_page.py`.

### Écarté
- `--basetemp`, `tmp_path_retention_count`, `tmp_path_retention_policy`, `tmp_path_factory`, `tmpdir` : inutiles à ce stade.

### Doutes
- aucun.

## Plan — 27 décembre 2026

### Décisions
- Le premier défaut est le chemin écrit dans la fonction : il est corrigé avant de présenter `tmp_path`.
- `fees.py` n'est pas redonné : aucun fichier de la leçon ne l'importe.

### Écarté
- `monkeypatch.chdir` (leçon 2.4), fichier entièrement vide, séparateur `;`, colonne absente (`KeyError`) : essayés, mais ils alourdissaient l'exemple 3.

### Doutes
- aucun.

## Rédaction — 27 décembre 2026

### Décisions
- Relevés : macOS, Python 3.14.8, pytest 9.0.3, `COLUMNS=80`, `NO_COLOR=1`, `PYTHONDONTWRITEBYTECODE=1`. Rien n'a été relevé sous Ubuntu.
- Pour obtenir `pytest-of-awa`, les relevés ont été faits avec `LOGNAME=awa` et un dossier temporaire à part (`PYTEST_DEBUG_TEMPROOT`), remplacé ensuite par `/tmp`. Dans `audits/releves/`, `platform darwin` reste.
- Toute la leçon a été rejouée dans l'ordre depuis le texte de `lecon.mdx`, dans un dossier neuf : relevés 01 à 16. Les numéros `pytest-0` à `pytest-3` viennent de cet ordre.
- `read_transfers` est écrite avec une boucle, et non la compréhension des essais de l'intégrateur : une ligne par étape.
- `outils/contenu.py` a été ouvert seulement pour lire le nombre de mots mesuré : 1 536. Rien n'a été changé dans la leçon à cause de cette lecture.
- Arrêter la lecture sur un montant illisible est une règle décidée par Mireille (fil rouge).

### Écarté
- Montrer que l'oubli de `encoding` casse le test : sous Linux et macOS en UTF-8, on ne le verrait pas. La leçon casse donc le code avec `cp1252`, ce qui se voit partout.

### Doutes
- `/tmp/pytest-of-<utilisateur>` sous Ubuntu vient de la doc (f4) et de l'usage de `/tmp`, pas d'un relevé sous Ubuntu.
- `ls` affiche une colonne dans le relevé ; dans un terminal, il peut tout mettre sur une ligne. La leçon le dit.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Il prend la première ligne du fichier comme noms de colonnes… » | f6 |
| « `write_summary` attend un objet `Path`… » | lecture du code ; module 0.1, `pathlib` |
| « Dans la leçon 1.6, tu as créé un fichier… » | leçon 1.6 |
| « Elle donne au test un dossier temporaire, différent pour chaque test » | f1 |
| « C'est un objet `Path` de `pathlib` » | f2 |
| « `day.csv` n'est pas dans ton dossier » | relevé 01-ls-dossier |
| « pytest donne la valeur de `tmp_path` » | relevé 03 |
| « Le fichier est toujours là, même après l'échec » | relevé 03-cat-summary |
| « Le numéro augmente à chaque lancement qui utilise `tmp_path`… » | f5 ; relevés 04-ls-tmp et 14 |
| « Sur Mac, le début du chemin peut être différent… » | f12 |
| « `write_text` ouvre le fichier en mode texte » | f11 |
| « le bilan doit annoncer 0 transfert et 0 FCFA » | relevé 15 |
| « pytest garde les dossiers des trois derniers lancements » | f3 |
| « `pytest-current` est un raccourci vers le plus récent » | relevé (`ls -l`, essai du 27 décembre 2026) |
| « le fichier n'existe pas : `FileNotFoundError` » | f7 ; relevé 05 |
| « un montant est illisible : `ValueError` » | relevé 05 |
| « Seul le test de l'accent est rouge » | relevé 06 |
| « Avec Python 3.14, `open` sans `encoding`… » | f10 |
| « Le test pourrait alors réussir sur ton PC et échouer sur un autre » | déduction de f10 |
| « `UnicodeDecodeError`, qui est une sorte de `ValueError` » | f8, f9 |
| « Sans `match`, le test serait vert, alors que le montant… » | relevés 12 et 13 |
| « Ce chemin relatif part du dossier où tu as lancé pytest » | module 0.1, `pathlib` ; relevé 10 |
| « Le fichier tombe dans ton dossier de travail et y reste » | relevés 11 |
| « S'il y avait un vrai `summary.txt`, il est écrasé » | module 0.1, `pathlib` |
| Mini-exercice 1 : les trois réussissent | relevé 07 |
| Mini-exercice 2 : `1 passed`, puis rouge avec `"w"` | relevés 08 et 09 |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| `tmp_path` (la) | A | *temporary path* | Fixture fournie par pytest qui donne à chaque test un dossier temporaire neuf, sous la forme d'un objet `pathlib.Path` | « tèmp pass » | 0.3 |

## Corrections (relecture 1) — 27 décembre 2026

### Appliquées
- **1** : le `match` est justifié par le cas vraiment essayé (Aïcha, `sept mille`, `cp1252` ; relevés 12 et 13).
- **2** : `write_text` relié au mode texte (f11, page pathlib 3.14), puis à `open`.
- **3** : le numéro augmente aux lancements qui utilisent `tmp_path` (relevé 14).
- **4** : geste complet pour `cat`, et avertissement sur le dossier de l'exemple.
- **5** : c'est le shell qui remplace `$USER` ; une phrase pour Mac (f12). « Peut être » différent : le chemin par défaut sur Mac n'est pas relevé.
- **6** : « par défaut » pour `DictReader`.
- **7** : numéros retirés du schéma ; les flèches donnent l'ordre.
- **8** : la valeur par défaut est discutée dans la solution, car la consigne aurait donné la réponse. Oubli du chemin : relevé 16.
- **9** : imports et commande donnés pour vérifier le mini-exercice 1 (relevé 07).
- **10** : cas limite de `write_summary` ajouté en une phrase (relevé 15).

### Laissé à l'intégrateur
- **11** : entrée `tmp_path` du glossaire.

### Refusé
- Rien.

## Corrections après la relecture élève (27 décembre 2026)

Passages corrigés par la session principale, d'après `../relecture-eleve-chapitre-2.md`. Version précédente : `brouillons/avant-awa.mdx`.
