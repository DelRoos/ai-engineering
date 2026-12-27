# Journal de fabrication — `0.3/fixtures-parametrize`

## Recherche — 27 décembre 2026

### Décisions
- Trois pages de la documentation de pytest 9.0.x (version de la formation), déjà dans `fabrication/pages/` : « How to use fixtures », « About fixtures », « Fixtures reference ». Licence MIT.
- Une recherche en anglais et une en français ont été faites. Aucune page de la documentation de pytest en français n'a été trouvée.

### Écarté
- Le cours OpenClassrooms « Utilisez les fixtures » (en français) et des billets de blog : vus seulement dans les résultats, non lus ; la documentation officielle couvre toutes les questions.
- Les pages `stable`, `latest`, 6.2 à 8.x : autre version.

### Doutes
- aucun.

## Extraction — 27 décembre 2026

### Décisions
- 12 faits, citations recopiées du texte gardé par `lire_page.py`.

### Écarté
- `autouse`, `addfinalizer`, les cinq valeurs de `scope`.

### Doutes
- aucun.

## Plan — 27 décembre 2026

### Décisions
- Malgré l'identifiant, la leçon ne traite que les fixtures (règles communes du chapitre).
- Le besoin vient d'un vrai échec : le même test est rouge avec les autres et vert seul.
- `yield` est montré avec un fichier, car une liste n'a pas besoin de nettoyage.

### Écarté
- `conftest.py` et `scope` (leçon 7), `tmp_path` (chapitre 2, annoncé sans le nommer), `parametrize` (leçon 8).
- Copier la liste globale dans la fixture avec `.copy()` : la copie est superficielle, ce serait un second sujet.

### Doutes
- aucun.

## Rédaction — 27 décembre 2026

### Décisions
- Relevés : macOS, Python 3.14.8, pytest 9.0.3, `COLUMNS=80`, `NO_COLOR=1`, `PYTHONDONTWRITEBYTECODE=1`. Rien n'a été relevé sous Ubuntu.
- Les extraits de la leçon commencent après l'en-tête. Dans `audits/releves/`, le chemin du dossier temporaire est remplacé par `/home/awa/frais-fixtures-parametrize` ; `platform darwin` y reste.
- Tous les blocs titrés ont été rejoués dans l'ordre, dans un dossier neuf, depuis le texte de la leçon : `13-rejeu-de-la-lecon.txt`.
- Mini-exercice 1 : les nombres 4 et 2 ont été comptés avec un `print` dans chaque fixture ; le cinquième test a été lancé (`len(transfers) == 2`, même objet).
- Dans l'extrait `fixture 'transfer' not found`, la liste des fixtures est coupée par `[…]` et la leçon le dit.
- « Un bon test donne le même résultat seul ou avec les autres » est écrit comme une règle de la formation.

### Écarté
- `-s` pour montrer l'ordre des fixtures : option absente de la leçon 3.
- Un exemple avec une base de données : pas encore enseignée.

### Doutes
- Rien n'a été relevé sous Ubuntu : `code .`, le message de `mkdir` et la présence de `__pycache__` ne sont pas vérifiés sur ce système. Aucune différence n'est attendue dans les extraits.
- La prononciation « fix-tcheur » est une approximation de l'auteur.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « pytest est déjà installé… » | règle de la formation |
| « `transfers[:] = …` remplace le contenu de la liste… » | module 0.1, `slicing` ; relevé 01 |
| « pytest a changé l'ordre d'affichage » | relevé 01 |
| « Le même test, sur le même code, réussit » | relevé 02 |
| « Elle s'occupe de l'étape *arrange* du test » | f1 |
| « Il signale à pytest que cette fonction est une fixture » | f2 |
| « Voici ce que fait pytest… » (4 étapes) | f3, f4 |
| « par défaut, pytest recommence ces étapes pour chaque test… » | f5, f6 |
| « une fixture n'est pas un test » | relevé 03 (`collected 2 items`) |
| « Une fixture demande une autre fixture comme un test… » | f7 |
| « La fixture demandée passe toujours avant… » | f8 |
| « Pendant un même test, pytest n'exécute chaque fixture qu'une fois… » | f9 ; relevé 13 |
| « Voici comment pytest profite de cette pause… » (3 étapes) | f10, f11 |
| « Le test est rouge, mais le fichier a quand même disparu » | relevés 09 (sortie et `ls`) |
| « `write_text` écrase un fichier… » | module 0.1, `pathlib` |
| « Ici, le test n'a même pas pu commencer » | f12 ; relevé 05 |
| « Dans la progression, `E` signifie *error*… » ; `at setup`, `at teardown` | relevés 05, 14, 16 |
| « `path.unlink()` supprime le fichier » | f13 |
| « Si la fixture s'arrête sur une erreur avant le `yield`… » | f14 ; relevé 15 |
| « `Command 'python' not found` ou `No module named pytest` » | règle commune 7 (module 0.0, chapitre 3) |
| « `transfers` désigne alors la fixture elle-même… » | relevé 06 |
| « pytest refuse cet appel… » | relevé 07 |
| Mini-exercice 1 : 4, 2 et 2 | relevé 13 |
| Mini-exercice 2 : 77 au lieu de 407, puis `2 passed` | relevés 10 et 11 |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| fixture (la) | A | — | Fonction décorée par `@pytest.fixture` qui prépare ce dont un test a besoin, et que le test demande par le nom d'un paramètre | « fix-tcheur » | 0.3 |

## Corrections (relecture 1) — 27 décembre 2026

### Appliquées
- **`E` et « rien sur ton code »** (majeur) : phrase fausse retirée. La leçon distingue le `E` de la progression et le `E` des lignes de détail, puis `ERROR at setup` et `ERROR at teardown`. Les deux cas ont été rejoués (relevés 14 et 16). La ligne `.E..` est ajoutée à l'extrait.
- **Préparation du dossier** (majeur) : nom à changer dans `mkdir` et `cd`, fichiers à créer dans le dossier et à enregistrer, même terminal, messages si `.venv` n'est pas activé. « Enregistre » ajouté aux relances.
- **« par défaut »** ajouté à l'analogie, à cause des fixtures `autouse`.
- **Panne avant le `yield`** : limite ajoutée (f14, relevé 15).
- **`unlink`** : expliqué et sourcé (f13, doc Python 3.14). La mention de la corbeille est retirée, faute de source.
- **Schéma** : cases opaques, textes foncés, « 3 transferts » ; les noms des deux tests sont donnés dans le texte.
- **Vocabulaire** : « décorateur » retiré.
- **Doutes** : absence de relevé sous Ubuntu reportée.

### Laissé à l'intégrateur
- Entrée « fixture » du glossaire commun : la ligne est dans « Glossaire proposé ».

### Refusé
- Rien.
