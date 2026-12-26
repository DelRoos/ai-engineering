# Exercice 0.2-ex32 — Enquêter dans l'historique : qui, quand, et ce qu'il y avait avant

Rédigé le 26 décembre 2026 (Claude Code, sous-agent). Dossier :
`00-fondations/02-outils/exercices/32-enqueter-dans-l-historique/`. Leçons entraînées : `blame`,
`git-log-avance`. Objectif : O4. Difficulté : 2.

## Fonctions

| Fonction | Commande Git (un seul appel) | Retour |
| --- | --- | --- |
| `who_wrote_line(repo_dir, path, line_number, ignore_whitespace=False)` | `git blame --porcelain -L n,n [-w] -- path` | `{"commit": hash complet, "author": nom de l'auteur, "summary": titre}` ; `ValueError` si le hash vaut 40 zéros (ligne pas encore dans un commit) |
| `commits_touching_text(repo_dir, text, path=None)` | `git log -S text --format=%H [-- path]` | liste des hash complets, du plus récent au plus ancien ; `[]` si rien |
| `file_at_commit(repo_dir, commit, path)` | `git show commit:path` | contenu, sans le saut de ligne final (`_run_git` enlève les blancs) ; `ValueError` si `commit` ou `path` est vide, avant Git |

`_run_git` est donné dans le starter, comme dans ex27 à ex29.

## Choix

- **`--porcelain` est introduit par l'énoncé**, pas par la leçon `blame` (qui enseigne la sortie
  normale, `-L`, `-w`, le `^` et « Not Committed Yet »). La sortie normale se découpe mal
  (nom d'auteur de longueur variable, `^` collé au hash, 8 caractères). L'énoncé montre une sortie
  `--porcelain` réelle (dépôt `kara-blame` reconstruit avec les dates de la leçon, Git 2.54) et dit
  quelles lignes lire. Même démarche que ex29 avec son tableau de commandes utiles. `%H` est
  présenté à côté de `%h` (la leçon n'a que `%h`).
- **Auteur et committer différents dans les tests** : le dépôt a pour identité Koffi (committer),
  et la moitié des commits ont `--author` Aïcha. Une lecture de la ligne `committer` échoue.
- **Pas de contrôle de `line_number < 1` ni de `text` vide dans la solution** : Git refuse déjà
  (`-L invalid line number: 0`, `-S requires a non-empty argument`, relevé le 26 décembre 2026,
  Git 2.54), et `_run_git` lève `ValueError`. Un contrôle Python serait un mutant équivalent.
  L'énoncé dit à Awa de laisser passer l'erreur de `_run_git`.
- **Contrôle des chaînes vides dans `file_at_commit`, gardé** : il n'est pas équivalent.
  `git show :tarifs.md` lit la staging area et `git show <commit>:` liste la racine, sans erreur.
- **Pas de vérification du dossier `.git`** : l'énoncé ne la demande pas ; un dossier hors dépôt
  fait échouer Git (testé). Donc pas de test de sous-dossier.
- Dates des commits fixées par `GIT_AUTHOR_DATE` / `GIT_COMMITTER_DATE` dans les tests seulement.

## Scène (construite une fois par session, copiée pour chaque test)

`kara-enquete`, six commits du 1er au 18 décembre 2026 :
c1 Koffi (tarifs.md : titre, « Savon noir : 700 FCFA », beurre ; contact.md) ;
c2 Aïcha (ligne de l'huile sans espace avant « : » ; pages/livraison.md, Sokodé) ;
c3 Koffi (seulement l'espace avant les deux-points) ; c4 Aïcha (700 → 750 FCFA sur la ligne du
savon) ; c5 Koffi (Kpalimé, 700 FCFA, dans pages/livraison.md) ; c6 Aïcha (« 700 FCFA » dans le
message seulement). Valeurs toutes différentes de l'énoncé (catalogue.md, 800 FCFA, Atakpamé).

## Ce que chaque test attrape (21 tests)

| Test | Erreur attrapée |
| --- | --- |
| `test_blame_ligne_changee_par_aicha` | lecture de `committer` au lieu de `author` ; hash court ; `-L` décalé ; `summary` oublié ou mal découpé |
| `test_blame_ligne_du_premier_commit` | `^` gardé (sortie normale au lieu de `--porcelain`) |
| `test_blame_premiere_ligne_du_fichier` | numérotation à partir de 0 |
| `test_blame_sans_w_garde_le_commit_des_espaces` | `-w` ajouté tout le temps |
| `test_blame_avec_w_remonte_au_vrai_changement` | `-w` oublié |
| `test_blame_fichier_dans_un_sous_dossier` | chemin mal passé |
| `test_blame_ligne_modifiee_sans_commit` | 40 zéros non refusés ; fichier restauré ; refus de tout le fichier au lieu de la seule ligne |
| `test_blame_refuse_une_ligne_ou_un_fichier_inexistants` | `ValueError` attendue : ligne 9, ligne 0, fichier inconnu, fichier non suivi |
| `test_blame_refuse_un_dossier_hors_depot` | dossier hors dépôt |
| `test_texte_ajoute_et_retire_dans_tout_le_depot` | `--grep` au lieu de `-S` ; `%h` ; `--reverse` ; liste vide |
| `test_texte_present_avant_et_apres_le_commit` | `-G` au lieu de `-S` |
| `test_texte_d_un_seul_commit` | réponse figée |
| `test_texte_limite_a_un_fichier` | `path` ignoré |
| `test_texte_introuvable_donne_une_liste_vide` | exception au lieu de `[]` ; chemin sans `--` (Git refuse un fichier inconnu) |
| `test_texte_vide_refuse` | (refus de Git, voir « Choix ») |
| `test_fichier_tel_qu_il_etait` | lecture du disque ; `git show commit path` avec une espace (diff au lieu du fichier) ; dossier de travail modifié |
| `test_fichier_d_un_sous_dossier_avec_hash_court` | hash court refusé ; mauvais commit |
| `test_fichier_du_dernier_commit_et_non_du_disque` | lecture du disque ; restauration du fichier |
| `test_fichier_absent_de_ce_commit` | `ValueError` attendue |
| `test_commit_inconnu` | `ValueError` attendue |
| `test_commit_ou_chemin_vide` | contrôle des chaînes vides oublié (l'un ou l'autre) |

## Mutants essayés à la main (21, tous tués)

`-w` retiré ; `-w` toujours ; `-S` → `-G` ; `-S` → `--grep` ; `%H` → `%h` ; `--` retiré de
`git log` ; contrôle des 40 zéros retiré ; `author ` → `committer ` ; `show commit path` ;
contrôle des chaînes vides retiré, ou réduit à l'une des deux ; `--reverse` ajouté ; ligne
`n - 1` ; `return []` ; hash coupé à 8 caractères ; `author` non découpé ; `summary` non lu ;
`path` ignoré.

Mutant équivalent connu : retirer `--` de `git blame` (Git accepte le chemin seul quand le fichier
existe, et refuse de toute façon un fichier inconnu). Remplacer `-L n,n` par `-L n` (de la ligne n
à la fin) est aussi équivalent : la première ligne de la sortie reste celle de la ligne n.

## Appels à Git et durée

- Scène : 16 appels (init, 2 config, 6 × add + commit, 1 rev-list), une seule fois par session.
- Tests : 28 appels au total (13 pour `who_wrote_line`, 8 pour `commits_touching_text`, 7 pour
  `file_at_commit`, en comptant les `git status` de vérification). Total : 44 appels.
- Solution : 21 passed en 9,6 s à 15,4 s sur la machine de contrôle (chargée par d'autres agents ;
  la construction de la scène prend 4 à 6 s, soit 0,25 à 0,37 s par appel).

## Contrôles lancés

- `CHECK_TARGET=solution pytest tests -q -p no:cacheprovider --durations=5` : 21 passed.
- `python outils/check.py 00-fondations/02-outils/exercices/32-enqueter-dans-l-historique` (starter) :
  21 failed, chaque fois sur le `NotImplementedError` « À toi de jouer », message de check.py clair.
- `ruff check solution starter tests` : All checks passed.
- Les exemples de l'énoncé ont été exécutés avec la solution sur le dépôt `kara-blame` reconstruit.
- Phrases de l'énoncé et des indices : 20 mots au plus (hors tableaux et blocs de code), vérifié
  par un petit script.
- `check.py --production` non lancé (laissé à l'intégrateur).

## Doutes

- `--porcelain` et `%H` ne sont pas dans les leçons : ils sont expliqués dans l'énoncé, avec une
  sortie réelle. À confirmer par l'intégrateur ou la relecture élève.
- Le module 0.1 n'enseigne pas `.removeprefix()` (grep sur ses cours) : l'indice 3 parle donc
  d'une tranche, et la solution de référence découpe aussi par tranche (`line[len("author ") :]`).
- La durée de la solution dépend beaucoup de la charge de la machine (9,6 s au mieux,
  15,4 s au dernier passage, machine chargée) : à remesurer machine au repos.

## Contrôle de production par l'intégrateur — 2026-12-26

`check.py --production --details`, lancé seul, charge ≈ 2,3 : 0 bloquant, 0 alerte. Solution au vert en
5,3 s, 40 Mo au plus. Mutants détectés : 31/32 (97 %). Le survivant (`text=True → False`) est équivalent :
`encoding="utf-8"` met déjà `subprocess.run` en mode texte.
