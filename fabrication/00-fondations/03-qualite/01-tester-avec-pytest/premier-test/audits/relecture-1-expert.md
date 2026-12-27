# Relecture expert : 0.3/premier-test (27 décembre 2026)

**Verdict : aucun bloquant, 3 majeurs, 10 mineurs.** La leçon peut continuer après correction des majeurs.

Leçon relue : `fabrication/00-fondations/03-qualite/01-tester-avec-pytest/premier-test/lecon.mdx`

## Bloquants

Aucun.

## Majeurs

- **[majeur] lecon.mdx:268 : le symptôme du `.venv` non activé n'est pas celui qu'Awa verra.**
  - Preuve : la leçon annonce `No module named pytest`. Le module 0.0 (`00-fondations/00-preparer-son-pc/cours/03-installer-tes-outils.mdx:428-445`) montre que, sous Ubuntu hors `.venv`, `python` répond `Command 'python' not found, did you mean: command 'python3'…`. `No module named pytest` n'apparaît que si elle tape `python3 -m pytest`, ou si `python` désigne un autre Python. C'est le défaut 13 de `redaction.md`.
  - Le risque : elle suit la suggestion d'Ubuntu (`python3`), puis tombe sur la seconde erreur.
  - La règle commune 7 contient la même erreur. Il faut la corriger et vérifier les autres leçons du chapitre.
  - Correction : « Si le terminal répond `Command 'python' not found` ou `No module named pytest`, ton `.venv` n'est pas activé. N'installe rien : relance la commande `source` du début. »

- **[majeur] lecon.mdx:184 : « Lancé sans pytest, un `assert` faux et sans message affiche seulement `AssertionError` » est faux tel quel.**
  - Preuve : Python affiche toute la trace. Mon rejeu et le relevé `audits/releves/2c-python-seul.txt` montrent le fichier, la ligne, `assert fee == 231`, les `^^^^`, puis `AssertionError`. Le module 0.1 (`14-les-erreurs.mdx:2093`) dit aussi que « le traceback affiche la ligne de code en cause ».
  - Ce qui manque sans pytest, c'est la **valeur** 232, pas la ligne.
  - Correction : « Lancé sans pytest, un `assert` faux montre la ligne en cause, puis `AssertionError`. Il ne dit pas que `fee` valait 232. »

- **[majeur] lecon.mdx:3 et 167 : la leçon contredit la précédente (défaut 27).**
  - Preuve : `pourquoi-tester/lecon.mdx:5` et `:165` racontent le même cas (21 000 FCFA, 232 au lieu de 231) avec **Salif**. Ici, c'est « une cliente » anonyme. Le commentaire du test (l. 130), répété dans la sortie (l. 151), dit aussi « la cliente ».
  - Correction : reprendre Salif, ou « un client », aux lignes 3, 130, 151 et 167. Aligner aussi `probleme_de_depart` dans `plan.yaml`. Les commentaires du code et de la sortie doivent rester identiques.

## Mineurs

- **[mineur] lecon.mdx:226 : le nombre 50 006 tombe de nulle part.** Il vient de 4 546 × 11, ce que seul le journal explique. Correction : « Pour 4 546 FCFA, `4_546 * 11` donne 50 006, soit 50,006 FCFA de frais. Avec l'ajout : 51 005, puis 51. » Le calcul est juste (exécuté).

- **[mineur] lecon.mdx:81-92 : une sortie dite « relevée » a été adaptée.**
  - `platform linux` et `/home/awa/…` remplacent les vraies valeurs, relevées sur macOS. La règle commune 3 l'autorise et le journal le dit, mais la lectrice ne le sait pas (défaut 11).
  - Correction : « Sortie relevée le 27 décembre 2026 (système et dossier adaptés à un PC Ubuntu) ».
  - La ligne 103 devrait aussi citer le système parmi ce qui peut changer.

- **[mineur] lecon.mdx:40 et 75-79 : le terminal à utiliser n'est pas précisé après `code .`.** Si Awa ouvre le terminal intégré de VS Code dans `~/frais-premier-test`, le `.venv` peut ne pas y être actif. Correction : « Reviens dans le terminal Ubuntu où tu as activé `.venv`, puis lance ».

- **[mineur] lecon.mdx:246-254 : deux causes courantes d'un test manquant sont absentes.**
  - Le fichier n'est pas enregistré.
  - Deux fonctions portent le même nom : la seconde remplace la première. Je l'ai exécuté : deux `test_a`, la première avec `assert False`, donnent `1 passed`. C'est le même vert trompeur que celui décrit, et il arrive facilement en copiant un test.
  - Correction : ajouter une phrase pour chaque cause.

- **[mineur] lecon.mdx:17 : rien ne relie cet usage de `assert` à la règle du module 0.1.** Celui-ci dit de réserver `assert` aux invariants internes et rappelle que `-O` le supprime. Awa peut croire à une contradiction. Correction : « Dans un test, `assert` est à sa place : il vérifie ton code, pas une donnée venue de l'extérieur. »

- **[mineur] lecon.mdx:125 et 161 : le numéro 16 dépend des lignes vides.** Je retrouve bien `:16` avec deux lignes vides entre les tests, mais la leçon ne demande pas ces deux lignes. Correction : « Laisse deux lignes vides entre les deux tests », ou dire que le numéro peut varier.

- **[mineur] lecon.mdx:268 : `__pycache__` n'est pas mentionné.** Sans `PYTHONDONTWRITEBYTECODE`, un lancement crée aussi ce dossier, visible dans VS Code (vérifié). C'est là que pytest garde la copie dont parle la ligne 184 (`test_x.cpython-314-pytest-9.0.3.pyc`). Correction : « deux dossiers apparaissent, `.pytest_cache` et `__pycache__` ; tu peux les ignorer ». La note mélange aussi deux sujets sans rapport : la couper en deux paragraphes.

- **[mineur] lecon.mdx:26 : une condition de la source est perdue.** Elle dit « functions or methods **outside of class** ». La règle est juste pour cette leçon. Au choix : ajouter « (hors d'une classe) », ou noter au journal que l'omission est voulue.

- **[mineur] docs/glossaire.md : `arrange-act-assert` et `rapport de test` n'y sont pas (défaut 17).** Les propositions du journal sont correctes, à intégrer à l'assemblage. La définition de `assert` dans `<Vocabulaire>` (l. 365) omet aussi « interne » et « ignorée avec l'option `-O` », présents dans le glossaire. Les autres termes en gras signalés par le tableau sont de la mise en relief ou des extraits de sortie, sans défaut.

- **[mineur] assets/premier-test-schema.svg : la légende est elliptique.** « Pointillés : encore F, on corrige » est aussi décentrée par rapport aux cadres. Correction : « Pointillés : si F, corrige encore ». Le reste est bon : numéros, noms et sens des flèches concordent avec le texte et l'`alt`, le texte fait 16 px au moins, 4 cadres, et la couleur ne porte jamais seule le sens.

## Ce que j'ai vérifié

**Rejeu dans un dossier neuf** (Python 3.14.8, pytest 9.0.3). Toutes les sorties concordent, hors durées, système et chemin :

| Étape | Résultat |
| --- | --- |
| Exemple 1 | 1 réussi |
| Exemple 2 | `.F`, `assert 232 == 231`, `:16`, 1 échec et 1 réussi |
| Appel direct dans l'`assert` | ligne `where 232 = compute_fee(21000)` |
| Exemple 3 | `231.00000000000003`, puis 2 réussis |
| Fichier `fees_check.py` | `collected 0 items`, `no tests ran` |
| Fonction mal nommée | `collected 1 item`, `1 passed` |
| Mini-exercice 1 | `collected 2 items`, puis 3 tests après les renommages proposés |
| Mini-exercice 2 | `assert 9890 == 10110`, puis `collected 3 items`, `3 passed` |

- **Calcul corrigé** : comparé au calcul exact (fractions) pour tous les montants de 1 à 500 000, sans aucun écart.
- **Sources** : les passages cités sont dans les pages lues de la version 9.0.x. Aucun renvoi ne dit plus que sa source, sauf la nuance de la ligne 26. « Prépare une copie » (l. 184) est confirmé par la section « Assertion rewriting caches files on disk » de la même page.
- **`pluggy`** : bien une dépendance de pytest 9.0.3 (`pluggy<2,>=1.5`).
- **Contrôles** : `contenu.py --lecon 0.3 premier-test --executer` donne 0 bloquant et 0 alerte. `sources.py` donne 0 bloquant et 16 alertes ; celles que j'ai lues portent sur des chiffres du fil rouge ou des dates de relevé, donc sans défaut.
- **Mini-exercices** : une seule réponse défendable au premier ; le second fait écrire et corriger du code.
- **Profondeur, sécurité, licences** : le mécanisme est expliqué et le périmètre du chapitre est respecté. Je n'ai vu ni commande dangereuse, ni téléchargement, ni recopie. La grille est bien dite inventée.

## Ce que je n'ai pas pu vérifier

- Les sorties sous Ubuntu (WSL) : tout a été rejoué sous macOS. Le message `Command 'python' not found` vient du relevé du module 0.0, pas d'un essai de ma part.
- Le comportement du terminal intégré de VS Code sous WSL (activation ou non du `.venv`).
- L'affichage de la leçon et du schéma dans la plateforme, en fond clair et sombre : j'ai seulement rendu le SVG sur fond blanc.
