# Journal de fabrication — `0.3/capsys`

## Recherche — 27 décembre 2026

### Décisions
- Pages retenues : le guide de pytest sur la capture et la référence, en version 9.0.x (celle de la formation) ; la page des fonctions natives de Python 3.14 pour `print`.
- Le guide couvre presque toutes les questions : capture par défaut, `-s`, `readouterr`, `capfd`.

### Écarté
- Blogs et anciennes versions de la doc trouvés par la recherche (dev.to, Linux Journal, pytest 6.2 et 7.2) : non lus.
- `reference/fixtures.html` et `library/sys.html` : ouvertes, rien de plus que les pages retenues.
- Aucune source en français assez précise n'est apparue dans la recherche.

### Doutes
- Aucune page lue ne conseille de séparer le texte et son affichage : la leçon le donne comme un conseil, sans renvoi, et le montre par l'exécution.

## Plan — 27 décembre 2026

### Décisions
- Partir du test ordinaire qui compare `None` : son rapport montre déjà `Captured stdout call`, donc la capture existe avant `capsys`.
- Exemple 2 : casser `file=sys.stderr` prouve que `captured.out == ""` sert à quelque chose.
- Exemple 3 : `format_fee` renvoie le texte, `show_fee` l'affiche.

### Écarté
- `capsys.disabled()`, `capteesys`, `capsysbinary`, `--show-capture` : inutiles pour une première leçon.
- `input()` et les dates (leçon 2.4), logging (chapitre 3).

### Doutes
- Aucun.

## Rédaction — 27 décembre 2026

### Décisions
- Relevés du 27 décembre 2026, Python 3.14.8, pytest 9.0.3, macOS, `COLUMNS=80`, `NO_COLOR=1`, `PYTHONDONTWRITEBYTECODE=1`. Dans `audits/releves/`, `platform` et `rootdir` sont remplacés par `linux` et `/home/awa/frais-capsys`, et le chemin de Python par `python`. La leçon ne montre aucune de ces lignes.
- Les fichiers titrés et les blocs du mini-exercice 1 ont été extraits du MDX et relancés dans un dossier neuf (relevés 12 à 14). Les fichiers des exemples, seuls, donnent le relevé 11.
- Les relevés 06 et 07 viennent de `test_newline.py` et `test_twice.py`, que la leçon ne fait pas créer.
- Le premier essai (`None`) et le test des deux clients sont à lire, pour que le compte de l'exemple 3 (4 tests) reste juste chez Awa.
- Les relevés 08 à 10 et 04b sont des essais non montrés ; 04b et 15 appuient le passage sur `-s`.

### Écarté
- `"220" not in second.out` dans le test des deux clients : trop de choses à la fois.
- `.strip()` pour éviter le `\n` : il cacherait un saut de ligne en trop.

### Doutes
- La prononciation proposée pour `capsys` est une approximation de l'auteur.
- L'origine du nom (*capture* et `sys`) n'est écrite sur aucune page lue. La leçon la donne donc comme un moyen de retenir le nom, sans l'affirmer.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « elle renvoie donc `None` » | relevé 01 ; déjà enseigné (0.1) |
| « pendant chaque test, pytest capture `stdout` et `stderr` » | f1 |
| « Si le test échoue, il le joint en général au rapport » | f2 ; relevé 01 |
| « S'il réussit, tu ne vois rien » | relevé 02 |
| « une fixture fournie par pytest », « une capture réservée à ce test » | f4, f14 ; relevé 17 |
| « Tu reçois un objet avec deux textes » | f5, f6 |
| « `print` en ajoute un à la fin de chaque appel » | f9 |
| « Le `-` marque la ligne que le test attendait » | relevé 03 |
| « tu lis `2 passed` » | relevé 04 |
| « sans `file`, `print` écrit sur `sys.stdout` » | f10 ; relevé 05 |
| « `readouterr()` donne ce qui a été affiché jusqu'ici » | f7 ; relevés 07 et 14 |
| « La lecture vide la capture » | f13 |
| « Une lecture emporte les deux flux » | relevé 16 |
| « le rapport rouge n'avait pas de partie `Captured stdout call` » | relevé 03 (et 12, bloc D, pour le cas contraire) |
| « `4 passed` » (exemple 3) | relevé 11 |
| « L'option `-s` arrête cette capture » | f3 ; relevé 15 |
| « Elle reste active, même avec `-s` » | f12, f14 ; relevés 04b et 15 |
| « Demande plutôt `capfd` » | f11 ; relevé 17 |
| « Le `+` tout seul… désigne un caractère invisible en trop » | relevé 06 |
| « `assert 'Frais : 220 FCFA' in ''` » | relevé 07 |
| Réponses du mini-exercice 1 | relevé 12 |
| Réponse du mini-exercice 2 | relevé 13 |
| Préparation, `.venv` | règle de la formation |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| `capsys` | A | — | Fixture fournie par pytest qui donne au test le texte affiché sur `stdout` et `stderr`, à lire avec `capsys.readouterr()` | « kap-sis » | 0.3 |

## Corrections (relecture 1) — 27 décembre 2026

Version d'avant : `brouillons/v1.mdx`. Rapport : `audits/relecture-1-expert.md`.

- **1** : `capsys` ouvre une capture réservée au test (f14 ajouté), au lieu de donner accès à la capture générale. Phrase sur `-s` et plan alignés. Relevé 17 : le texte d'un autre programme est vide pour `capsys`, lu par `capfd`.
- **2** : l'erreur « seconde lecture » cherche `Frais : 220 FCFA`, comme le conseille la leçon. Titre changé, relevé 07 refait.
- **3** : glossaire, laissé à l'intégrateur.
- **4** : « La lecture vide la capture » s'appuie sur f13, ajouté.
- **5** : lire `.out` puis `.err` en deux appels donne aussi un texte vide (relevé 16).
- **6** : `capfd` présenté comme une autre fixture. « Son texte » est devenu « le texte de ce programme », pour éviter un « son » ambigu.
- **7, 8, 10, 11** : appliqués.
- **9** : l'écran d'Awa est nommé, en deux phrases courtes au lieu d'une.
- Refusé : rien.
