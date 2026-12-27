# Relecture expert — leçon 2.1 `couverture` (27 décembre 2026)

**Verdict : aucun bloquant. 3 importants, 8 mineurs.** Toutes les sorties montrées sont reproduites à l'identique, durées exceptées. Les 19 citations de `sources.yaml` se retrouvent mot pour mot dans `fabrication/pages/`. Aucun fichier du dépôt n'a été modifié.

Les lignes renvoient à `fabrication/00-fondations/03-qualite/02-des-tests-utiles/couverture/lecon.mdx`.

## Bloquant

Aucun.

## Important

**- [important] lecon.mdx:28 — « seule cette leçon en a besoin » est faux et contredit la leçon.**
- Preuve :
  - La ligne 278 dit que l'exercice clé demande 80 %.
  - `consignes-exercices.md` (ligne 29) fait lancer `--cov` à Awa dans 0.3-ex06.
  - La fiche relie O2 aux exercices ex06 à ex10 et ex33.
  - Risque : Awa pourrait croire pytest-cov inutile ensuite, ou le désinstaller.
- Texte proposé : « Tu ne le feras qu'une fois. Garde-le : les exercices sur la couverture et l'exercice clé du module s'en servent. Les autres leçons du chapitre s'en passent. »

**- [important] lecon.mdx:284 — le rapport HTML ne peut pas montrer ce que la phrase annonce (défaut 26).**
- Preuve :
  - À ce stade, `fees.py` est à 100 % depuis l'exemple 1. Rejoué avec `--cov=fees --cov-report=html` : aucune ligne marquée manquée dans `fees_py.html`.
  - `discount.py` est lui aussi à 100 % depuis la ligne 263.
  - La commande complète n'est pas donnée.
- Texte proposé, avec une commande rejouée (1 passed, 1 deselected ; ligne 6 marquée « partial », flèche barrée `6↛8`). `-k` est acquis depuis la leçon 1.3.

  > Le même rapport existe en page web. Ici, `-k` ne garde que le test de l'agent, pour revoir l'oubli :
  > ```bash
  > python -m pytest test_discount.py -k agent_pays_half --cov=discount --cov-branch --cov-report=html
  > ```
  > Un dossier `htmlcov` apparaît. Tape `explorer.exe .`, comme au module 0.0, puis ouvre `index.html` dans ce dossier. Clique sur `discount.py` : la ligne 6 est signalée, car un de ses chemins n'a pas été pris.

**- [important] lecon.mdx:385 et 424 — question ambiguë (défaut 18).**
- « Quel montant important reste sans test ? » a une deuxième réponse défendable : 1 FCFA, la valeur juste après le refus de 0.
- Preuve : avec `if amount <= 1:` dans `withdrawal.py`, les tests restent verts à 100 %, même avec le test de 50 000 ajouté.
- Texte proposé, ligne 385 : « 3. Relis la règle des 250 FCFA. Quel montant, écrit dans cette règle, reste sans test malgré les 100 % ? »
- Ajout facultatif, ligne 424 : « Même idée pour 1 FCFA, juste après le refus de 0. »

## Mineur

**- [mineur] lecon.mdx:211 (et 431) — « aucun des tests lancés ne l'exécute » est trop absolu.**
- Preuve : un test qui lance `fees.compute_fee(20000)` par `subprocess.run` exécute la ligne. pytest-cov répond pourtant `Module fees was never imported` et `No data to report`.
- Texte proposé, ligne 211 : « Une ligne **non couverte** est une information utile : pendant ces tests, l'outil ne l'a pas vue passer. (Un script lancé à part, comme un autre programme, n'est pas mesuré ici.) » La ligne 431 peut rester : c'est un résumé.

**- [mineur] lecon.mdx:261 — définition de `BrPart` incomplète.**
- « les lignes dont les suites n'ont pas toutes été prises » inclut à tort une ligne jamais exécutée.
- Preuve : avec un test qui importe seulement `fees`, le `if` n'est jamais atteint et on lit `Branch 2, BrPart 0, 45 %`.
- Texte proposé : « compte les lignes exécutées dont une suite au moins n'a pas été prise ».

**- [mineur] lecon.mdx:395 — solution sans raisonnement sur le 60 % ni sur l'absence de flèche.**
- La sortie relevée est `9 3 6 3 60% 7, 10, 12`. Awa vient d'apprendre `6->8` et voit `BrPart` à 3 sans aucune flèche.
- Texte proposé, à ajouter : « Le calcul : 6 lignes sur 9 et 3 branches sur 6, soit 9 sur 15. `BrPart` vaut 3, mais aucune flèche n'apparaît : chaque chemin oublié mène à une ligne déjà listée. »

**- [mineur] lecon.mdx:297 — résultat déroutant si Awa tape la commande.**
- Preuve : `python -m pytest --cov test_fees.py` donne `1 failed, 6 passed`. Le rouge vient de `test_old_fees.py`, laissé volontairement en échec, alors que l'encadré annonce « les tests sont verts ».
- Texte proposé, à ajouter : « Ici, le test rouge de `test_old_fees.py` revient donc aussi. »

**- [mineur] lecon.mdx:269 — la commande complète du seuil n'est jamais montrée**, alors que l'exercice clé l'utilise.
- Texte proposé, en bloc `bash` après la phrase : `python -m pytest test_discount.py --cov=discount --cov-branch --cov-fail-under=90`. Commande rejouée : code 1 à 90, code 0 à 80.

**- [mineur] lecon.mdx:34 et 46 — « coverage » désigne l'outil, puis la mesure (défaut 16).**
- Texte proposé, ligne 46 : « Le résultat s'appelle la **coverage** (en français : couverture de tests), comme l'outil `coverage`. »

**- [mineur] docs/glossaire.md — trois termes en gras absents (défaut 17)** : coverage, couverture des branches, pytest-cov.
- Les entrées sont prêtes dans `journal.md` et cohérentes avec les règles du chapitre (coverage en A). Il reste à les ajouter à l'assemblage.
- Ajoute à « couverture des branches » : « Rien à voir avec une branche Git », car « branche » n'existe au glossaire qu'au sens Git.

**- [mineur] sources.yaml — licence de coverage.py notée « inconnue ».**
- PyPI indique Apache-2.0 pour coverage 7.18.1 (relevé le 27 décembre 2026).
- Texte proposé : « Apache-2.0 pour le logiciel, d'après PyPI ; la page de documentation ne l'indique pas ».

## Ce que j'ai vérifié sans trouver de défaut

- **Rejeu dans l'ordre, dossier neuf** (Python 3.14.8, pytest 9.0.3, pytest-cov 7.1.0, coverage 7.18.1) :
  - `fees.py` : 89 %, ligne 12, puis 100 %. Import seul : 56 %.
  - `old_fees.py` : 100 % avec un test, puis rouge (`232 == 231`) toujours à 100 %.
  - `discount.py` : 100 %, puis 83 % et `6->8`, puis 100 %.
  - Erreurs : `--cov=fees.py`, `--cov=fee`, `--cov test_fees.py`.
  - Mini-exercice 1 : taux 11 puis 12, 2 tests verts et 100 %.
  - Mini-exercice 2 : 60 %, 100 %, puis `>=` toujours vert à 100 %.
- **`unrecognized arguments`** : reproduit en désactivant le plugin (`-p no:pytest_cov`), code 4. Pas essayé dans un Python sans pytest-cov.
- **Taille annoncée** (PyPI, 27 décembre 2026, Linux x86_64) : pytest-cov 22 876 octets et coverage 265 689 à 267 487 octets selon Python 3.11 à 3.14. Les « environ 290 Ko » sont justes. PyPI ne signale aucune vulnérabilité pour ces deux versions.
- **Citations** : les phrases sourcées ne dépassent pas leur citation, sauf `BrPart` ci-dessus. L'article de Fowler est bien daté du 17 avril 2012. Les 5 URL répondent 200.
- **Schéma** : juste, lisible, accordé au texte ; environ 14,4 px à 360 px de large ; sens porté aussi par les pointillés et le texte.
- **Conformité** : `contenu.py` ne signale que le front matter et les sections de chapitre, normal pour une leçon seule, et l'alerte de 2 `<Erreur>` au lieu de 3. Environ 1 730 mots de prose selon mon décompte. Préparation identique aux règles communes, aucun empiètement sur les autres leçons, rien de dangereux ni de secret.

## Ce que je n'ai pas pu vérifier

- L'installation elle-même (consigne : ne rien installer). J'ai seulement relu le relevé 17, fait sous macOS avec le cache de pip.
- Tout ce qui dépend d'Ubuntu sous WSL : `explorer.exe .`, l'ouverture de `index.html` depuis Windows, le texte exact de `Command 'python' not found`.
- L'affichage MDX dans la plateforme : j'ai rendu le SVG seul, sans lancer `visuel.py`.
- La prononciation proposée pour « coverage ».

Journaux du rejeu : `/private/tmp/claude-501/s/905996829603/scratchpad/ch2/exp-couverture/log1.txt` et `/private/tmp/claude-501/s/905996829603/scratchpad/ch2/exp-couverture/log2.txt`. Les essais du HTML avec `-k`, de `BrPart 0` et de `amount <= 1` ont été faits après et n'y figurent pas.
