# Relecture expert : leçon 2.5 `marqueurs` (27 décembre 2026)

Fichier relu : `fabrication/00-fondations/03-qualite/02-des-tests-utiles/marqueurs/lecon.mdx`

**Verdict** : aucun bloquant, 3 importants, 9 mineurs. La leçon est techniquement solide.

J'ai extrait les blocs de la leçon par script et rejoué les gestes dans l'ordre, dans un dossier neuf (Python 3.14.8, pytest 9.0.3). Les lettres, bilans et messages montrés sortent à l'identique, sauf les durées et le chemin adapté. La sortie complète est dans `/private/tmp/claude-501/s/905996829603/scratchpad/ch2/exp-marqueurs/out.txt`. Je n'ai modifié aucun fichier du dépôt.

## Bloquant

Aucun.

## Important

**1. [important] lecon.mdx:312 : diagnostic impossible dans l'erreur `'slwo' not found`.**
- La leçon dit : « Si le nom est juste et déjà déclaré, cherche la ligne `configfile: pytest.toml` : sans elle, pytest n'a pas lu ton fichier. »
- Or `strict_markers` est écrit dans ce même fichier. Si pytest ne l'a pas lu, le mode strict est éteint et ce message ne peut pas apparaître.
- Preuve : avec `pytest.toml` renommé en `pytest.tml` et `@pytest.mark.slwo`, j'obtiens `2 passed, 1 warning`, code 0, avec `PytestUnknownMarkWarning`. Il n'y a aucune erreur.
- Awa chercherait donc une cause qui ne peut pas être la sienne (défauts 22 et 26).
- Texte proposé : « **Correction :** corrige le nom au-dessus du test, ou dans la liste `markers` si c'est là qu'il est mal écrit. Si le marqueur est nouveau, ajoute-le à la liste. Et si tu lis encore l'avertissement `PytestUnknownMarkWarning` au lieu de cette erreur ? Cherche la ligne `configfile: pytest.toml`. Sans elle, pytest n'a pas lu ton fichier : vérifie son nom et son dossier. Si elle est là, vérifie la ligne `[pytest]`. »
- La dernière phrase est prouvée aussi : sans `[pytest]`, `configfile: pytest.toml` s'affiche et l'avertissement revient.

**2. [important] lecon.mdx:149 : « Seul le `X` majuscule signale la réparation » est contredit par la sortie juste au-dessus.**
- L'extrait (ligne 146) affiche aussi `1 xpassed` au lieu de `1 xfailed` (défauts 15 et 30).
- Texte proposé : « Deux signes discrets signalent la réparation : le `X` majuscule et le mot `xpassed`. Rien n'est rouge. »

**3. [important] lecon.mdx:278 (et le journal) : « le test long prend environ 0,2 seconde » ne correspond pas aux relevés cités.**
- `audits/releves/10-tout.txt` donne `4 passed, 2 skipped in 0.59s` et `09-not-slow.txt` donne `0.06s`, soit environ 0,5 s d'écart. `08-avertissement.txt` donne 0,45 s.
- Mes mesures avec `--durations=1` : 0,47 ; 0,42 ; 0,40 ; 0,36 s, et 0,64 s quand la machine était chargée. Je n'ai jamais obtenu 0,2 s.
- Texte proposé : « Sur le PC du relevé, le test long prend environ une demi-seconde ; sur le tien, peut-être plus. » Corrige aussi le journal (Plan, puis table des affirmations).

## Mineur

**4. [mineur] lecon.mdx:114, 146, 262 : durées différentes des relevés archivés.** La leçon affiche 0,05, 0,03 et 0,04 s. Les fichiers `01-ra`, `03-xpass` et `09-not-slow` donnent 0,07, 0,04 et 0,06 s. Le reste des lignes est identique. Recopie les durées des relevés gardés (défaut 11).

**5. [mineur] lecon.mdx:94 : le cas d'Awa manque.** Elle a un PC Windows, mais travaille dans WSL. « `sys.platform` vaut `"win32"` sous Windows » peut lui faire croire que le test va tourner chez elle. `import sys` n'est pas présenté non plus.
- Texte proposé : « Le module `sys` renseigne sur Python et son système. `sys.platform` vaut `"win32"` quand Python tourne directement sous Windows. Dans ton terminal Ubuntu, il vaut `"linux"`, même si ton PC est sous Windows. La condition est donc vraie, et pytest saute le test. »

**6. [mineur] lecon.mdx:278 : « lance `python -m pytest` sans `-m` : tout tourne » est trop fort.** Les deux tests sautés ne tournent pas (relevé : `4 passed, 2 skipped`).
- Texte proposé : « … sans `-m` : les tests lents tournent aussi. »

**7. [mineur] lecon.mdx:314 : la faute de frappe la plus probable n'est pas citée.** La leçon enseigne `-m "not slow"`, mais ne montre que `-m slwo`. Avec `-m "not slwo"`, l'effet est inverse : tous les tests tournent, le lent compris, sans la mention `deselected`. Je l'ai exécuté : 7 tests lancés sur 7.
- Texte proposé, à ajouter : « Avec `-m "not slwo"`, c'est l'inverse : tout tourne, même le test lent. »

**8. [mineur] lecon.mdx:380 et 320 : « Un marqueur a toujours une raison » est faux pour `slow`.** Dans la leçon, `slow` ne porte aucune `reason`.
- Ligne 380 : « Un `skip`, un `skipif` ou un `xfail` a toujours sa raison écrite, et ne sert jamais à cacher un test rouge. »
- Ligne 320 : « Pour `skip`, `skipif` et `xfail`, donne la raison que tu écrirais. »

**9. [mineur] lecon.mdx:325 et 332 : le cas 4 demande un usage non enseigné.** La leçon présente `xfail` seulement pour un bug connu, alors que le cas 4 porte sur un comportement pas encore programmé. Le fait f5 le prouve déjà (« a feature not yet implemented, or a bug not yet fixed »), mais aucune phrase ne l'utilise.
- Texte proposé, ligne 34 : « … s'attend à le voir échouer, à cause d'un bug connu ou d'une fonction pas encore écrite[^pytest-skipping]. »

**10. [mineur] lecon.mdx:339 : l'état de départ du mini-exercice 2 est incomplet.** Les bilans de la solution (`2 passed, 2 skipped, 1 xfailed`) supposent que l'ancien marqueur `xfail` a été retiré. S'il est resté avec `strict=True`, Awa verra un `F` de plus.
- Texte proposé : « Pars des fichiers de la leçon, avec `parse_amount` réparé et l'ancien marqueur `xfail` supprimé. »

**11. [mineur] lecon.mdx:88, 113, 155, 168 : accord.** « espace refusé », mais « une espace » à la ligne 95. Le féminin est celui du module 0.1. Écris « espace refusée » dans le code **et** dans les sorties, puis refais les relevés.

**12. [mineur] Glossaire.** `marqueur`, `skip` et `xfail` sont absents de `docs/glossaire.md`. Les trois entrées proposées au journal sont justes, et leurs catégories (B, A, A) suivent les règles communes. Il reste à les ajouter avec la leçon. La distinction avec « marqueur de conflit » est utile : garde-la.

## Ce qui est vérifié et correct

- **Citations** : les faits f1 à f3 et f6 à f21 se retrouvent dans les pages 9.0.x, `/3.14/` et l'article de Ganssle (CC BY confirmé). J'ai lu f4 et f5 dans la page aussi. Aucune phrase renvoyée ne dépasse sa citation.
- **Tableau des faits** : les proximités faibles (lignes 2, 5, 6, 9) sont des reformulations fidèles.
- **`pytest.toml`** :
  - Le contenu est valide et reconnu (`configfile: pytest.toml`), et l'avertissement disparaît.
  - `True` donne `Invalid value (at line 5, column 18)`, code 4.
  - `strict_markers = true` marche bien en TOML. Le doute du journal est levé pour pytest 9.0.3.
- **Autres comportements** :
  - `skip` sans raison est accepté (`unconditional skip`).
  - `skipif` avec un booléen et sans `reason` donne une erreur.
  - `xfail` strict sans `raises`, avec `parse_amout`, reste `x`, code 0.
- **Test long** : 499 501 montants. Il détecte bien 1 FCFA de trop : avec `+ 1000` au lieu de `+ 999`, il échoue.
- **Mini-exercice 2** : `.ss.x`, puis `F` avec `[XPASS(strict)]`, puis `3 passed, 2 skipped`.
- **`fees.py`** : identique au chapitre 1.
- **Prérequis** : raw strings et `.stem` sont déjà vus en 0.1.
- **Schéma** : juste, conforme au texte alternatif et lisible (environ 15 px à 360 px de large).
- **Périmètres** : pas d'empiètement. La leçon 2.7 reprend `pytest.toml` et `-ra` sans contradiction.
- **Sécurité et licences** : rien à signaler.
- **MDX** : `contenu.py` ne signale que le front matter et les sections du cadre absents (normal pour une leçon seule), plus une alerte « 2 `<Erreur>` ».
- **Longueur** : environ 1 880 mots selon mon comptage approximatif. La marge est faible sous le plafond de 1 900 : compense les ajouts 1, 5, 7 et 9.

## Ce que je n'ai pas pu vérifier

- Le comportement sous Ubuntu/WSL : tout a été rejoué sous macOS. La valeur `"linux"` proposée au point 5 vient de ma connaissance de Python, pas d'un relevé ni d'une page lue : ajoute une source.
- `test_windows_path` sous un vrai Windows. J'ai seulement vérifié que `PureWindowsPath(r"C:\caisse\2026-12-27.csv").stem` donne `2026-12-27`.
- Le rendu dans la plateforme, notamment les backticks dans le titre de `<Erreur>` ligne 302. D'autres leçons publiées ont déjà des titres semblables.
- Le bas du schéma (case « écarté ») : mon aperçu était coupé, je l'ai lu dans le code SVG.
- La durée du test long sur un Core i3.
