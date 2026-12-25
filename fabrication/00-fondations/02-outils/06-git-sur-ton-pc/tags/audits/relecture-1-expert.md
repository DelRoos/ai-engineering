# Relecture expert — `0.2/tags`

- **Fichier relu :** `00-fondations/02-outils/06-git-sur-ton-pc/tags/lecon.mdx`
- **Contrôles automatiques :**
  - `python outils/contenu.py --lecon 0.2 tags ...\lecon.mdx --executer` : **RÉUSSI** (0 bloquant, 1 alerte : 6 phrases de plus de 20 mots).
  - `python outils/production/sources.py ...\tags` : **RÉUSSI** (0 bloquant, 3 alertes `fait-sans-renvoi` sur les mentions de date de relevé des sorties console).
  - **Longueur de prose** (hors blocs de code et notes de bas de page) : **1 359 mots** (1 255 mots hors `<Vocabulaire>` et texte alternatif de l'image), dans la cible de 1 200 à 2 000 mots (`docs/guide-pedagogique.md` § 2).
  - **Exécution réelle des commandes Git** (dépôt temporaire, le 23 décembre 2026) : toutes les commandes et sorties des exemples 1 et 2 et de l'erreur 1 sont exactes.

---

## Bloquants

Aucun défaut bloquant.

---

## Majeurs

- [majeur] `lecon.mdx:121` (et `lecon.mdx:111`) — **Identifiant de commit `28130b8` non reproductible tel quel par l'apprenant** — Dans l'Exemple 2, la commande `git tag -a v0.1.0 28130b8 -m "Prototype initial"` utilise un identifiant SHA-1 spécifique à l'exécution de l'auteur. Si l'apprenant exécute l'Exemple 1 puis l'Exemple 2 sur son PC, son premier commit aura un hash différent (car l'horodatage change le SHA-1) et la commande échouera avec `fatal: Failed to resolve '28130b8' as a valid ref.` (vérifié en exécutant les deux exemples dans un dépôt temporaire) — **Correction attendue :** afficher `git log --oneline` avant la commande ou préciser explicitement de remplacer `28130b8` par l'identifiant du premier commit affiché sur sa machine.

- [majeur] `sources.yaml:71-74` (`f11`) et `lecon.mdx:36` — **Citation source insuffisante pour prouver l'étiquetage d'un ancien commit** — La phrase `Tu peux étiqueter un ancien commit en ajoutant son identifiant en fin de commande : git tag -a v0.1.0 28130b8 -m "Prototype initial"[^git-tag-doc]` renvoie à `f11`, dont la citation dans `sources.yaml` est `"Add a tag reference in refs/tags/, unless -d/-l/-v is given to delete, list or verify tags."`. Cette citation ne mentionne pas le paramètre `[<commit> | <object>]` ni l'étiquetage d'un ancien commit — **Correction attendue :** remplacer la citation de `f11` dans `sources.yaml` par l'extrait exact de `git-tag` (synopsis ou description de `<commit>` / `<object>`) ou de Pro Git (« Étiquetage a posteriori ») qui prouve cette syntaxe.

- [majeur] `lecon.mdx:17` — **Détail d'implémentation non présent dans les citations de `sources.yaml`** — La phrase `Git enregistre uniquement l'empreinte du commit ciblé dans un fichier, sans aucune information supplémentaire[^pro-git-tags].` précise « l'empreinte du commit » et « dans un fichier », alors que le fait `f5` de `sources.yaml` indique seulement : `"Une étiquette légère ressemble beaucoup à une branche qui ne change pas, c’est juste un pointeur sur un commit spécifique."` — **Correction attendue :** soit ajouter dans `sources.yaml` la citation exacte de Pro Git mentionnant le stockage dans un fichier (la somme de contrôle du commit), soit reformuler pour rester strictement fidèle à `f5`.

- [majeur] `lecon.mdx:5,11,17,19` et `docs/glossaire.md` — **Termes en gras absents du glossaire** — Les termes `tag`, `release`, `tag léger` et `tag annoté` sont mis en gras comme termes techniques dans la leçon mais ne figurent pas encore dans `docs/glossaire.md` (confirmé par `audits/tableau-faits.md` et la recherche dans `docs/glossaire.md`). De plus, `tag léger` et `tag annoté` ne sont pas repris dans l'encadré `<Vocabulaire>` — **Correction attendue :** intégrer `tag` et `release` (et, si souhaité, `tag léger` / `tag annoté`) dans `docs/glossaire.md` (catégorie A pour `tag` et `release`), et harmoniser l'encadré `<Vocabulaire>` en conséquence.

---

## Mineurs

- [mineur] `lecon.mdx:60,105,111,185,208` — **6 phrases dépassent 20 mots** — `outils/contenu.py` signale 6 phrases entre 21 et 27 mots (`docs/guide-pedagogique.md` § 2 limite à 20 mots par phrase) — **Correction attendue :** scinder ces 6 phrases en phrases plus courtes.

- [mineur] `assets/tags-schema.svg:35-43` — **Taille de police trop petite sur écran mobile (360 px)** — Les textes du SVG utilisent `font-size` 18, 20 et 22 sur un `viewBox` de 600 px de large. Réduit à 360 px (facteur 0,6), le texte mesure entre 10,8 px et 13,2 px, sous le minimum de 14 px exigé par `docs/guide-pedagogique.md` § 1.7 — **Correction attendue :** passer les tailles de police du SVG à 24 px minimum (idéalement 24 à 26 px) pour garantir au moins 14 px à 360 px de large.

- [mineur] `assets/tags-schema.svg:18-19` — **Sens des flèches sur la ligne de commits non précisé** — Le schéma dessine `c1 -> c2 -> c3` (ordre chronologique), alors que dans Git les pointeurs parents vont de `c3` vers `c2` puis `c1`. Sans légende « temps » ou « ancien -> récent », un lecteur attentif pourrait confondre avec les pointeurs internes de Git — **Correction attendue :** ajouter une mention discrète du sens chronologique (ou préciser « ordre chronologique » dans le `<desc>` / sous les commits).

- [mineur] `lecon.mdx:11` — **Imprécision provisoire sur `release`** — `Tu obtiens un point de repère stable pour chaque **release** (publication officielle d'une version)[^git-tag-doc].` généralise aux tags en général, alors que `f7` (`git-tag-doc`) réserve les *annotated tags* aux releases et les *lightweight tags* aux usages privés/temporaires (même si la distinction est expliquée juste après) — **Correction attendue :** préciser dès cette phrase qu'il s'agit surtout du tag annoté, ou nuancer.

- [mineur] `lecon.mdx:19` — **Sigle « GPG » non défini** — `avec une signature GPG possible` introduit « GPG » sans explication pour un débutant de l'étape 0 (`docs/guide-pedagogique.md` § 3) — **Correction attendue :** écrire « une signature cryptographique (GPG) » pour que le sens soit immédiat.

- [mineur] `lecon.mdx:23,34,40` — **Renvois incomplets ou absents dans `sources.yaml`** — Ligne 23 cite `[^pro-git-tags]` pour la recommandation du tag annoté en publication officielle alors que seul `f7` (`git-tag-doc`) l'exprime dans `sources.yaml` ; ligne 34 cite `[^pro-git-tags]` pour `git show` sur un tag léger alors qu'aucun fait de `sources.yaml` ne couvre ce cas ; ligne 40 affirme sans renvoi que `git tag -d` ne modifie et ne supprime aucun commit — **Correction attendue :** compléter les faits correspondants dans `sources.yaml` ou ajuster les renvois.

- [mineur] `lecon.mdx:111,131` — **Incohérence mineure d'auteur dans l'Exemple 2** — L'introduction de l'Exemple 2 indique « Aïcha ajoute une page de contact », mais la sortie de `git show` affiche `Author: Koffi Mensah <koffi@kara-karite.tg>` (hérité de la configuration de l'Exemple 1) — **Correction attendue :** soit dire « Koffi ajoute une page de contact », soit préciser qu'Aïcha travaille sur le poste déjà configuré de Koffi.

---

## Faits non vérifiés

- **Ouverture effective d'un éditeur de texte (`nano` ou `vi`) sans `-m`** (`lecon.mdx:21,171`) : non exécuté en mode interactif dans le dépôt temporaire, mais confirmé par la source `f8` (`pro-git-tags`) et le comportement standard documenté de `git tag -a`.
- **Rendu visuel final sur la plateforme Next.js** (`plateforme/`) : hors périmètre de cette relecture unitaire de `lecon.mdx` (`visuel.py` porte sur le module complet une fois assemblé).
