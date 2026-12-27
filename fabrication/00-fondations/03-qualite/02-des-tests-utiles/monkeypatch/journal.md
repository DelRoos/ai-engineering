# Journal de fabrication — `0.3/monkeypatch`

## Recherche — 27 décembre 2026

### Décisions
- Quatre pages lues avec `lire_page.py` : pytest 9.0.x « How to monkeypatch/mock modules and environments », Python 3.14 « unittest.mock » (partie « Where to patch ») et « datetime », Martin Fowler « Test Double » (tous droits réservés : résumé, sans traduction en entier).
- Une recherche en français et une en anglais. Aucune page officielle de pytest en français n'est apparue.

### Écarté
- Billets de blog, forums et freezegun, vus seulement dans les résultats : non lus. freezegun serait une installation de plus.

### Doutes
- aucun.

## Extraction — 27 décembre 2026

### Décisions
- 14 faits, citations recopiées du texte gardé dans `fabrication/pages/`.

### Écarté
- `setitem`, `chdir`, `syspath_prepend`, `context`, les classes de remplacement (`MockResponse`).

### Doutes
- Aucune page lue ne dit que `date.today` ne peut pas être remplacé : la leçon s'appuie sur le message relevé.

## Plan — 27 décembre 2026

### Décisions
- Une seule idée d'abord : le jour change le résultat. L'échange de noms vient ensuite, puis les pièges.
- Deux encadrés d'erreur : mauvais module, valeur au lieu d'une fonction. La faute de nom tient en une phrase, `date.today` en un court paragraphe.

### Écarté
- `unittest.mock` : une phrase.

### Doutes
- aucun.

## Rédaction — 27 décembre 2026

### Décisions
- Relevés : macOS, Python 3.14.8, pytest 9.0.3, `COLUMNS=80`, `NO_COLOR=1`, `PYTHONDONTWRITEBYTECODE=1`, le dimanche 27 décembre 2026. Les fichiers sont tirés du texte de la leçon et rejoués dans l'ordre, dans un dossier neuf.
- Dans `audits/releves/`, le dossier temporaire est remplacé par `/home/awa/frais-monkeypatch`, le chemin de la bibliothèque par `…/lib`, et le contenu de `environ` par `{…}` ; `platform darwin` y reste. Aucun chemin n'est montré dans la leçon.
- Exemple 1 : la sortie rouge vient d'un vrai dimanche. La leçon dit qu'un autre jour le test est vert : c'est une déduction du code, pas un relevé.
- `test_kiosk.py` utilise une date passée (20 décembre 2026) : le test est donc rouge quel que soit le jour où la lectrice le lance. Avec lundi ou dimanche, il aurait été vert certains jours, et le piège serait passé inaperçu.
- « dépendance » est déjà au glossaire avec le sens de paquet : la leçon dit que le sens est plus large ici.
- Le glossaire proposé écrit « mock » en premier (catégorie A), avec « double de test » comme équivalent français, et la leçon signale le sens strict.
- `input` est ajouté après mesure (1 523 mots avant l'ajout), car la leçon 2.3 le laisse à celle-ci. La mise en garde de la doc sur `open` et `compile` est donnée.

### Écarté
- Montrer le rapport entier de l'exemple 2 cassé : lignes `where` avec des adresses mémoire.
- Supprimer la ligne `fee = fee // 2` dans le mini-exercice 1 : le `if` serait vide et Python s'arrêterait sur une erreur de syntaxe. Le bug est `fee // 1`.

### Doutes
- Rien n'a été relevé sous Ubuntu ni un autre jour que le dimanche. Aucune différence n'est attendue dans les extraits montrés.
- La prononciation donnée au glossaire est une approximation de l'auteur.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « La méthode `weekday()` donne le numéro du jour… » | f11 |
| « Renvoie la date du jour, lue sur le PC » (docstring) | f12 |
| « Voici un extrait relevé… un dimanche » | relevé 01 |
| « Les autres jours, il est vert » | déduction du code |
| « On appelle double de test tout ce qui remplace… » | f3 |
| « Certains auteurs réservent *mock*… » | f4 |
| « Dans la doc de pytest… le mot s'emploie plus largement » | f5 |
| « Il faut l'écrire avant l'appel que tu testes » | f1 |
| « pytest annule le changement quand le test est fini » | f2 ; relevé 09 (même si le test est rouge) |
| « rien ne remettrait la vraie fonction » | relevé 08 |
| « `setattr` reçoit trois choses… » | relevé 02 |
| « `date` est un type fourni par Python… » | relevé 06 (message) |
| « `setenv` donne une valeur, `delenv` retire la variable » | f9 ; relevés 10 et 11 |
| « `raising=False` veut dire… », `KeyError: 'AGENCY'` | f10 ; relevé 12 |
| « `python -m pytest test_ask.py` affiche `1 passed`… » | relevé 13 |
| « La doc le déconseille, car cela peut casser pytest… » | f14 |
| « `builtins` est le module où Python range ses fonctions intégrées » | nom accepté par le relevé 13 ; module 0.1 (portée *built-in*) |
| « `from promo import get_today` crée un deuxième nom… » | f7 ; relevé 14 |
| « remplace le nom là où il est utilisé… » | f6 ; relevé 15 |
| « `import promo`, puis `promo.get_today()` : vise `promo` » | f8 |
| « `'datetime.date' object is not callable` » | relevé 04 |
| « `has no attribute 'get_todai'` » | relevé 05 |
| « un module entier pour créer des mocks, `unittest.mock` » | f13 |
| Mini-exercice 1 : vert malgré tout ; `assert 220 == 110` | relevés 03 et 07 |
| Mini-exercice 2 : `4 passed` ; deux cas rouges avec `clock` | relevés 16 et 17 ; « deux sur quatre à toute heure » est une déduction |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| mock (le) | A | double de test, *test double* | Remplaçant d'un vrai morceau du programme, utilisé seulement pendant un test, qui donne une réponse choisie. Au sens strict, un mock vérifie aussi les appels reçus | « mok » | 0.3 |
| `monkeypatch` | A | — | Fixture fournie par pytest qui remplace une fonction, un attribut ou une variable d'environnement pendant un test, puis annule le changement | « monn-ki-patch » | 0.3 |

## Corrections après relecture expert — 2026-12-27

Faites par l'intégrateur : points 1 et 3 à 8 appliqués, aucun refus. Le point 2 (glossaire) est traité à l'assemblage.
