# Journal de fabrication — `0.3/pdb`

## Recherche — 27 décembre 2026

### Décisions
- Trois pages citées, relues dans `fabrication/pages/` : Python 3.14 « pdb » et « sys », pytest 9.0.x « How to handle test failures ».
- La page « pdb » de Python 3.12 a été lue pour comparer : elle n'annonce aucune confirmation pour `quit`. Les différences de version citées viennent de la page 3.14 (« Changed in version »).
- Une recherche en français et une en anglais. La doc de Python existe en français pour pdb ; elle n'a pas été lue.

### Écarté
- Article de Red Hat vu dans les résultats : non lu. Nouveautés de 3.14 (`-p`, `set_trace_async`) : hors périmètre.

### Doutes
- aucun.

## Extraction — 27 décembre 2026

### Décisions
- 23 faits ; chaque citation a été cherchée par script dans le texte gardé.

### Écarté
- `ll`, `pp`, `display`, `until`, `return`, `jump`, `.pdbrc`, alias : trop de commandes pour une première leçon.

### Doutes
- aucun.

## Plan — 27 décembre 2026

### Décisions
- Une seule histoire : la caisse fausse, puis le plantage du lendemain. Chaque commande du tableau sert dans une session, sauf `d`, seulement décrite.
- Le bug est une espace dans la donnée : `p` montre les guillemets, donc l'espace. C'est ce que `print` cache.
- La variable `n` du programme sert aussi de piège (`p n`).

### Écarté
- La même ligne fautive que la leçon 3.2.

### Doutes
- Point d'arrêt conditionnel : il est au périmètre de la 3.2 pour VS Code. Ici, `b 20, n == 3` tient en une phrase.

## Rédaction — 27 décembre 2026

### Décisions
- Relevés : macOS, Python 3.14.8, pytest 9.0.3, `COLUMNS=80 NO_COLOR=1 PYTHONDONTWRITEBYTECODE=1`. Les sessions sont jouées dans un pseudo-terminal, qui affiche les touches tapées : rien n'a été recomposé. Les fichiers sont tirés du texte de la leçon et modifiés dans l'ordre de la leçon.
- Chemins : le dossier temporaire est remplacé par `/home/awa/frais-pdb`, celui de la bibliothèque par `…/lib/python3.x`. `platform darwin` reste dans les relevés, pas dans la leçon.
- Les blocs `text` des exemples 1, 2, 3 et de pytest sont comparés aux relevés par script : identiques. L'exemple 1 s'arrête avant `q`, l'exemple 2 avant `c`, l'exemple 3 commence à la dernière ligne du traceback.
- Premier jet : 1 455 mots. Ajouts : `l` et `w` joués dans une session, la valeur à prévoir avant chaque `p`, l'extrait de pytest. Le bloc du mini-exercice 2 réunit les trois réponses et le dit.
- Versions comparées : 3.14.8, 3.13.15 et 3.9.6. Différences : la flèche après `breakpoint()` (3.9 montre la ligne suivante), `q` (confirmation en 3.14, `bdb.BdbQuit` avant), la fin d'un post-mortem (3.9 relance le programme et redonne `(Pdb)`).
- 3.14 peut colorer le code dans un vrai terminal ; la leçon n'en parle pas, car les relevés sont faits sans couleur.

### Écarté
- Le début de la sortie de `w` : des lignes internes à Python, remplacées par `…` dans la leçon.
- Une variante à lire sans la taper.

### Doutes
- Rien n'a été relevé sous Ubuntu, ni sur un vrai serveur par `ssh`.
- « Sans clavier relié, il est interrompu » : simulé avec une entrée fermée (`</dev/null`), pas avec un vrai `cron`.
- La page de la doc écrit que Entrée confirme aussi `q` ; le relevé affiche `[y/n]`. La leçon demande seulement `y`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Python est livré avec un débogueur… » | f1 |
| « Quand Python arrive sur cette ligne, il s'arrête… » | f2, f3 |
| « `p` affiche une valeur, `c` continue… » | f6, f8 ; relevé 02 |
| « Avec Python 3.12… pdb s'arrête une ligne plus loin » | f19 ; relevé 3.12 n° 02 |
| « En 3.14, le code affiché peut aussi être en couleur » | page 3.14 (« Added the colorize argument ») ; non relevé |
| « Les valeurs sont les mêmes » | relevés 02 (3.14 et 3.12) |
| « Un simple `print(kind)` ne l'aurait pas montrée… » | comportement de `print`, module 0.1 |
| « Python 3.14 demande `Quit anyway? [y/n]` » | f20 ; relevé 02 |
| « Python 3.12 affiche alors un traceback… `bdb.BdbQuit` » | f20 ; relevé 3.12 n° 02 |
| « Une lettre suffit… » et le tableau | f4, f6 à f15 |
| « Entrée sur une ligne vide répète… » | f5 |
| « selon la version, Entrée ne fait rien ou te fait sauter un arrêt » | relevés 05b (3.12 et 3.14) |
| « pdb s'arrête sur la première ligne… `b 20, n == 3`… » | f10, f11 ; relevé 10 |
| « `s` est entré dans `cash_change`… » | f7 ; relevé 10 |
| « le programme finit, puis pdb le recharge… » | f17 ; relevé 10 |
| « `python cash.py` affiche `68330 FCFA` » | relevé 11 |
| « Il s'ouvre à l'endroit de l'erreur… » | f16 ; relevé 12 |
| « `-c continue` donne la première commande… » | f18 ; relevé 12 |
| « Chaque `u` remonte… `d`… `w`… » | f12, f13, f14 ; relevés 12 |
| « Python 3.12 recharge alors le programme… Python 3.14 sort tout de suite » | relevés 12 (3.12 et 3.14) |
| « `q` arrête toute la série de tests, et `c` passe à l'échec suivant » | relevés 16c et 16d |
| « il ouvre pdb à chaque test qui échoue » | f21 ; relevé 15 |
| « `kind.strip().lower()`… le test passe » | relevé 16 |
| « mets un `breakpoint()`… lance pytest normalement » | f22 ; relevé 17 |
| « Tu tapes `n`, et pdb affiche la ligne suivante » | relevé 05 |
| « sans clavier relié, il est interrompu » | relevé 06 (3.12 et 3.14) |
| « Dans un terminal resté ouvert, il attend… » | relevé de l'expert |
| « `grep -rn`… » | relevés 08 et 09 |
| « À `0`, elle rend `breakpoint()` sans effet » | f23 ; relevé 07 |
| « Ne fais jamais cela sur le programme… » | règle de la formation |
| Mini-exercice 2 | relevés 18, 19 et 20 |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| pdb | A | *Python debugger* | Débogueur livré avec Python, qui se commande au clavier dans le terminal | « pi-di-bi » | 0.3 |
| post-mortem (le) | A | débogage post-mortem | Examen d'un programme juste après son plantage, à l'endroit de l'erreur, avec les valeurs du moment | « post-mor-tèm » | 0.3 |

## Corrections — 27 décembre 2026 (relecture expert)

- I1 à I6 appliqués. I1 : le texte dit les deux effets vus (3.12 ne fait rien, 3.14 saute un arrêt). I2 : chaque « peut » sur 3.12 est remplacé par le relevé ; f20 a sa citation complète. I3 : la saisie est corrigée à la fin de l'exemple 3. I4 : la règle de la copie est dans la mise en situation, l'encadré final n'en est plus que le rappel.
- M1 à M11 appliqués. M7 : `c` et `q` ont été joués avec deux échecs, dans les deux versions. M10 : lettres du schéma en `#64748b`, image regardée. M11 : une phrase ; la couleur n'a pas été relevée.
- Aucun point refusé.
- Toute la leçon a été rejouée dans l'ordre, avec Python 3.14.8 (`audits/releves/`) et Python 3.12.16 (`audits/releves-3.12/rejeu-auteur/`). Les relevés 03, 04, 13 et 14 (3.13 et 3.9) datent du premier jet. Le bloc de l'exemple 1 reste celui de 3.14, comme dans tout le module ; ce que 3.12 affiche est annoncé avant lui.
- pdb et post-mortem ont été ajoutés au glossaire par l'intégrateur.
