# Relecture expert : leçon 2.6 `doctest` (27 décembre 2026)

**Verdict : aucun bloquant, 2 importants, 9 mineurs.** Aucun fichier du dépôt n'a été modifié.

Fichier relu : `fabrication/00-fondations/03-qualite/02-des-tests-utiles/doctest/lecon.mdx`

J'ai extrait le code du MDX et je l'ai rejoué dans l'ordre de la leçon. Environnement : Python 3.14.8, pytest 9.0.3, dossier neuf `/private/tmp/claude-501/s/905996829603/scratchpad/ch2/exp-doctest/`. Toutes les sorties montrées sont conformes, sauf le chemin et la durée.

## Important

**1. [important] lecon.mdx:260 : le conseil sur le README mène à un échec dans le cas courant.**
- **Défaut :** un README Markdown place son code entre des clôtures de trois accents graves. La clôture fermante est collée sous le résultat, donc doctest la prend pour du texte attendu.
- **Preuve :** j'ai lancé un README qui contient un bloc `python` avec `>>> compute_fee(20_000)` puis `220`, et cet exemple est juste. Il échoue : `Expected:` montre `220` puis la clôture, `Got:` montre `220`, et le bilan dit `1 of   2`. Le même README sans clôture réussit. Le relevé 18 garde seulement la sortie, pas le README essayé : il ne montre pas ce cas.
- **Texte proposé :** « Il est aussi possible de vérifier un fichier de texte, comme un README, avec `python -m doctest README.md`[^python-doctest]. Dans un bloc de code Markdown, laisse une ligne vide avant la ligne qui ferme le bloc. Sinon, doctest la prend pour du texte attendu. »
- **Autre choix :** supprimer la phrase. Le périmètre n'en autorise qu'une sur ce sujet.

**2. [important] lecon.mdx:258 : « une docstring est un test » est faux tel quel, et la phrase est en gras.**
- **Défaut :** une docstring sans exemple n'est pas un test. L'élève peut le constater, car `fees.py` a deux docstrings (fichier et fonction) et un seul point.
- **Preuve :** la sortie de la leçon donne `fees.py .` et `collected 5 items`. `clients.py` a trois docstrings et deux points.
- **Condition perdue dans la phrase suivante :** la source dit « **By default**, pytest would report only the first failure » (f18). L'option `--doctest-continue-on-failure` change ce comportement.
- **Texte proposé :** « Pour pytest, **une docstring avec des exemples compte pour un seul test**. En cas d'échec, il ne montre par défaut que le premier exemple faux de chaque docstring[^pytest-doctest]. »

## Mineur

**3. [mineur] lecon.mdx:291-293 : le symptôme de `>>` n'est pas toujours le silence.**
- **Preuve :** si `>>` suit un exemple correct, sans ligne vide, il se colle au résultat précédent. L'exemple d'avant échoue alors, avec `Expected: 2`, `>> 1 + 1`, `3`. Le silence et `0 tests` n'apparaissent que si le fichier n'a aucun autre exemple reconnu. Or `fees.py` en a trois.
- **Texte proposé (l. 291) :** « Avec `-v`, tu lis `0 tests`, ou un nombre plus petit que prévu. »
- **Texte proposé (l. 293, après « `>>` au lieu de `>>>` ») :** « Placé juste sous un autre exemple, `>>` se colle à son résultat, et c'est cet exemple-là qui échoue. »

**4. [mineur] lecon.mdx:295 : « finit par `lacks blank after >>>` » est inexact.**
- **Preuve :** la dernière ligne relevée est `ValueError: line 3 of the docstring for nospace lacks blank after >>>: '>>>1 + 1'`. Le message continue après `>>>`.
- **Texte proposé :** « …s'arrête sur une longue trace. Sa dernière ligne contient `lacks blank after >>>` (« il manque un espace après `>>>` »). » Cela coupe aussi une phrase de plus de 20 mots.

**5. [mineur] lecon.mdx:141 : la condition de f16 est perdue.**
- **Preuve :** la source dit « **If value is not None**, this function prints repr(value) ». La solution du mini-exercice 1 (l. 343, l'import qui « n'affiche rien ») et le cas B (`print`) reposent sur l'absence d'affichage. J'ai vérifié : `>>> None` sans résultat attendu réussit.
- **Texte proposé :** « En mode interactif, Python affiche le `repr()` du résultat, sauf si c'est `None`[^python-sys]. »

**6. [mineur] lecon.mdx:141 : « Un `assert` compare deux valeurs avec `==` » est trop général.**
- **Preuve :** `assert` vérifie qu'une expression est vraie. C'est `==` qui compare.
- **Texte proposé :** « Dans `assert a == b`, Python compare deux valeurs. »

**7. [mineur] lecon.mdx:56 : la fin du texte attendu est incomplète.**
- **Défaut :** dans le premier fichier de la leçon, `232` n'est suivi ni d'un `>>>` ni d'une ligne vide. C'est la docstring qui se termine.
- **Texte proposé :** « Celui-ci s'arrête au prochain `>>>`, à la première ligne vide ou à la fin de la docstring[^python-doctest]. »

**8. [mineur] lecon.mdx:61 : « refuse un seul caractère de différence » a une exception par défaut.**
- **Preuve :** la page citée indique, sous `DONT_ACCEPT_TRUE_FOR_1`, que `1` attendu accepte `True`, et `0` accepte `False`. J'ai exécuté `>>> 1 == 1` avec `1` attendu : silence.
- **Correction :** la phrase suit la citation f5 et reste acceptable pour une débutante. Note l'exception au journal, et évite toute question de QCM qui en dépend.

**9. [mineur] lecon.mdx:50 ou 240 : rien ne dit que doctest exécute vraiment le code.**
- **Défaut :** la commande importe le fichier et lance les exemples pour de bon. `--doctest-modules` fait de même pour les fichiers Python du dossier. Un exemple qui supprime un fichier le supprime donc.
- **Texte proposé (après l'étape 2, sans renvoi) :** « Il l'exécute pour de vrai : ne montre jamais un exemple qui supprime un fichier ou envoie un message. »

**10. [mineur] Longueur : environ 1 860 mots selon mon comptage (texte alternatif et code exclus).**
- **Défaut :** le plafond du chapitre est de 1 900 mots. Les ajouts 1, 3 et 9 le dépasseraient.
- **Correction :** coupe par exemple la dernière phrase de l. 191, ou les deux phrases de l. 220 sur `ELLIPSIS`.

**11. [mineur] Glossaire : « doctest » est en gras (l. 50) mais absent de `docs/glossaire.md`.**
- L'entrée proposée au journal est juste. Ajoute-la à l'assemblage.

## Contrôles sans défaut

- **Exemple 1 :** `line 14`, `232` contre `231`, `1 of   2`, puis code de sortie 1 et ensuite 0.
- **Option `-v` :** bilan de 2 puis 3 exemples. `montant refusé` échoue bien.
- **Ordre de l'ensemble :** sur 40 lancements de `clients.py`, 22 donnent un échec et 18 en donnent deux. « Un ou deux échecs » et « passe parfois, et échoue parfois » sont donc vrais dans tous les cas. L'ordre des deux extraits est celui de doctest. Après correction, 20 lancements sur 20 sont silencieux avec le code 0.
- **pytest :** `2 passed`, puis `collected 5 items` et `5 passed`. Deux exemples faux dans une docstring : un seul `Expected` affiché.
- **Mini-exercice 1 :** A, C et D échouent, B réussit, `3 of   5 in quiz`.
- **Mini-exercice 2 :** `3 passed`. Avec `//`, les résultats sont `220` et `115`.
- **Autres pièges :** la phrase collée, `<BLANKLINE>` et un fichier nommé `doctest.py` (silence même avec `-v`) se comportent comme annoncé. `0.3 / 3` donne bien `0.09999999999999999`.
- **Versions :** `1 items` est exact avec Python 3.9.6. Cette version écrit aussi `3 passed and 0 failed.`, ce qui ne contredit pas la leçon. Python 3.13.15 affiche les mêmes bilans que 3.14.
- **Sources :** j'ai relu f1 à f6, f8 à f13 et f15 à f18 dans les pages gardées : citations exactes. f7 et f14 y sont aussi. Il ne manque que les nuances des points 2 et 5. `sources.py` ne signale aucun bloquant.
- **MDX :** les bloquants de `contenu.py` que j'ai vus viennent du cadre absent (front matter, sections), ce qui est normal pour une leçon seule. Je n'ai lu que la fin du rapport, soit 13 bloquants sur 17.
- **Schéma :** juste, lisible, et accordé aux quatre étapes du texte.
- **Périmètre :** aucun empiètement sur les autres leçons. `ELLIPSIS` et la configuration restent dans les limites fixées.
- **Sécurité et licences :** pas de commande dangereuse, de secret ni de recopie visible.

## Non vérifié

- Le comportement sous Ubuntu (WSL) et Windows : tout a été exécuté sous macOS.
- Python 3.10 à 3.12 : non installés ici. Je ne peux pas dire à partir de quelle version `1 items` devient `1 item`.
- L'affichage en couleurs dans un vrai terminal.
- Le rendu de la leçon sur la plateforme : j'ai seulement regardé le SVG converti en image.
- Les pages en ligne d'aujourd'hui : j'ai utilisé les copies de `fabrication/pages/`.
- La prononciation « dok-test ».
