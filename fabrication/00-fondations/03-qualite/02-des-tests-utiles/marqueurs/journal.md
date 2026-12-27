# Journal de fabrication — `0.3/marqueurs`

## Recherche — 27 décembre 2026

### Décisions
- Documentation de pytest 9.0.x : guides « mark » et « skipping », « Managing pytest's output » (option `-r`), API Reference (`-m`, `strict_markers`), Configuration (`pytest.toml`). `pathlib` de Python 3.14 pour `Path` et le système.
- Article de Paul Ganssle (CC BY) : `xfail` constate un échec, pas sa cause. L'idée de la faute de frappe cachée par `xfail` vient de lui ; l'exemple est le nôtre, relevé.

### Écarté
- `example/markers.html` : lue. Les faits utiles sont déjà dans les autres pages.
- Tutoriels tiers trouvés par la recherche : sources secondaires, non lues.
- Paul Ganssle déconseille presque toujours un `skip` sans condition. La leçon garde `skip` pour un cas étroit : le résultat attendu n'est pas encore décidé.

### Doutes
- La doc 9.0.x donne, pour TOML, `addopts = ["--strict-markers"]` dans un guide et `strict_markers = true` dans la référence. La seconde forme est relevée : elle marche avec pytest 9.0.3.

## Plan — 27 décembre 2026

### Décisions
- Un module `desk.py` porte les trois premiers marqueurs. Son bug (« 20 000 » avec une espace) est réel et réparable en une ligne, donc Awa voit tout le cycle : `x`, `X`, `F`, marqueur retiré.
- Test Windows : `Path` ne sépare pas `\` sous Ubuntu, donc le test y serait vraiment rouge. Ce n'est pas un faux exemple.
- Test long : 499 501 montants, propriété « jamais 1 FCFA de trop », liée au fil rouge. Il dure moins d'une seconde aux relevés ; la leçon le dit.

### Écarté
- `run=False`, `pytest.skip()` dans le test, `importorskip`, `pytestmark`, `marks=` dans `pytest.param` : hors niveau ou faute de place.
- `strict_xfail` et `strict` dans `pytest.toml` : renvoyés à la leçon 2.7.

### Doutes
- aucun

## Rédaction — 27 décembre 2026

### Décisions
- Relevés avec Python 3.14.8 et pytest 9.0.3, `COLUMNS=80`, `NO_COLOR=1`, `PYTHONDONTWRITEBYTECODE=1`, sous macOS. Un script extrait les blocs de la leçon, rejoue les gestes dans l'ordre dans un dossier neuf et vérifie que chaque ligne des blocs `text` existe dans un relevé, durées mises à part.
- Dans `audits/releves/`, le dossier est remplacé par `/home/awa/frais-marqueurs` et la plateforme par `linux`. L'avertissement de l'exemple 3 est coupé à la fin (`…`).
- L'en-tête des relevés a une ligne `plugins: cov-7.1.0`. La leçon ne la montre pas : Awa ne l'a que si elle a fait la leçon 2.1.
- Ouvert `outils/contenu.py` pour savoir comment les mots sont comptés. Conclusion : la mesure exclut le code, les notes et le texte alternatif ; rien n'a été adapté au contrôle.

### Écarté
- Tableau des lettres : le schéma et l'exemple 1 les donnent déjà.

### Doutes
- `test_windows_path` n'a pas été lancé sous Windows. La leçon n'affirme pas sa réussite là-bas.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « pytest fournit plusieurs marqueurs tout prêts » | f1 |
| « `skip` … pytest ne lance pas le test » ; « `skipif` … » | f2, f3 |
| « `xfail` … s'attend à le voir échouer » ; « exécuté à chaque fois » | f4, f5, f6 |
| « Seul, il n'a aucun effet » (`slow`) | relevé `10-tout.txt` |
| « `Path` suit les règles du système où il tourne » | f20 |
| « `int` le refuse avec une `ValueError` » | relevé `16-exo2-avant.txt` et cours 0.1 |
| « Par défaut, pytest ne les montre pas » | f8, relevé `02-sans-ra.txt` |
| « L'option `-r` ajoute un résumé, et la lettre `a`… » | f10, f9 |
| « Pour un `skipif` comme celui-ci, pytest signale une erreur… » | relevé `15-skipif-sans-reason.txt` |
| « `XPASS`, une réussite inattendue » ; « ne rend pas le lancement rouge » | f7, f11, relevé `03-xpass.txt` |
| « L'option `strict=True` change cela » | f12, relevé `04-strict.txt` |
| « Si le test échoue avec une autre exception… » | f13, relevé `05-faute-raises.txt` |
| « `-m` regarde les marqueurs » | f17 |
| « il affiche un avertissement » | f14, relevé `08-avertissement.txt` |
| « Ce nom est accepté depuis pytest 9.0 » | f19 |
| « Sans elle, `slow` reste inconnu » (`[pytest]`) | relevé `13-sans-section.txt` |
| « une description facultative après les deux-points » | f15 |
| « transforme un marqueur non déclaré en erreur » | f16, relevé `12-slwo.txt` |
| « Avec `True`, pytest s'arrête sur `Invalid value` » | relevé `14-True.txt` |
| « Par convention, ce fichier se place à la racine du dépôt » | f18 |
| « le test long prend moins d'une seconde » | relevé `19-duree.txt` (`--durations=1`) |
| « `xfail` constate que le test échoue, pas forcément pourquoi » | f21, relevé `06-faute-sans-raises.txt` |
| « Avec `-m slwo`, pytest écarte tous les tests » ; « Avec `-m "not slwo"`, c'est l'inverse » | relevés `11-m-slwo.txt`, `11b-m-not-slwo.txt` |
| « `sys.platform` vaut `"win32"`… et `"linux"` sous Linux » | f22 |
| « même si ton PC est sous Windows » (WSL) | cours 0.1, chapitre 18 |
| « La cause est souvent un bug connu, ou une fonction pas encore écrite » | f5 |
| « Si elle manque, pytest n'a pas lu ton fichier » | relevé `20-mauvais-nom.txt` |
| Résultats du mini-exercice 2 | relevés `16-…`, `17-…`, `18-…` |
| Grille, bug de l'espace, décisions de l'équipe | fictif, code exécuté |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| marqueur (de test) (le) | B | *marker*, *mark* | Étiquette `@pytest.mark.nom` posée au-dessus d'un test, qui dit à pytest comment le traiter ou sert à le choisir avec `-m`. À ne pas confondre avec un marqueur de conflit de Git | — | 0.3 |
| `skip` | A | sauter un test | Marqueur de pytest qui empêche de lancer un test ; `skipif` le fait seulement si une condition est vraie | « skip » | 0.3 |
| `xfail` | A | échec attendu (*expected failure*) | Marqueur de pytest pour un test qui doit échouer pour l'instant, par exemple à cause d'un bug connu ; le test est lancé quand même | « ex-féïl » | 0.3 |

## Corrections (relecture 1) — 27 décembre 2026

### Appliqué
- **Point 1** : diagnostic corrigé dans l'erreur `'slwo' not found`. Le fichier non lu mène à l'avertissement, pas à cette erreur (relevés `20-mauvais-nom.txt` et `13-sans-section.txt`).
- **Point 2** : deux signes de la réparation, `X` et `xpassed`.
- **Point 3** : durée du test long remesurée avec `--durations=1` : 0,80 à 0,95 s sur une machine chargée par d'autres agents ; le relecteur a obtenu 0,36 à 0,64 s, et le premier jet environ 0,2 s d'écart entre deux lancements. La leçon dit « moins d'une seconde », vrai dans tous les cas, au lieu de la demi-seconde proposée.
- **Point 4** : durées recopiées par script depuis les relevés gardés.
- **Point 5** : module `sys` présenté, cas de WSL ajouté, page `library/sys.html` de Python 3.14 lue et citée (f22).
- **Points 6 à 10** : « les tests lents tournent aussi » ; `-m "not slwo"` (relevé `11b-m-not-slwo.txt`) ; raison limitée à `skip`, `skipif` et `xfail` ; `xfail` pour une fonction pas encore écrite ; état de départ du mini-exercice 2.
- **Point 11** : « espace refusée » dans le code et les sorties. Tous les relevés ont été refaits, dans l'ordre de la leçon.

### Refusé
- Rien. Le point 12 (glossaire) revient à l'intégrateur.
