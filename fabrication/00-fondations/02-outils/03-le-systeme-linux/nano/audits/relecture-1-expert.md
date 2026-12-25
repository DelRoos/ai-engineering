# Relecture expert — Leçon `0.2/nano`

Relecture effectuée selon `.claude/agents/relecteur-expert.md` (étape 8 du circuit), à partir de `audits/tableau-faits.md`, `lecon.mdx`, `sources.yaml`, `plan.yaml`, `assets/nano-schema.svg` et des pages sources dans `pages/`.

Vérification automatique exécutée : `python outils/contenu.py --lecon 0.2 nano ../ai-engineer-fabrication/00-fondations/02-outils/03-le-systeme-linux/nano/lecon.mdx --executer` → `0 bloquant(s), 0 alerte(s)` (1 742 mots hors code, balises et notes de bas de page).

## Corrections demandées

- [bloquant] `lecon.mdx:85-88` — Version de `nano` contradictoire avec la source citée et sortie simulée présentée comme relevée — La phrase affirme « Interface conforme à GNU `nano` 8.2 et à la documentation officielle[^doc-nano], relevée le 23 décembre 2026 » et l'écran affiche `GNU nano 8.2`. Or `doc-nano` (`pages/8c430dd7f2d74226.txt`, ligne 3) indique « This manual documents GNU nano, version 9.4. » et `man-nano` (`pages/1a5dd534152e369d.txt`, ligne 85) indique `Version: 7.2-2ubuntu0.2`. Aucune source citée ne mentionne `8.2`, et le bloc est marqué `ne pas exécuter`. — Aligner la version affichée sur une version réellement vérifiée (par ex. relever l'interface sur un terminal réel avec sa vraie version et date, ou harmoniser avec `doc-nano` sans inventer un relevé daté pour `8.2`).

- [majeur] `lecon.mdx:40` — Fonctionnement de `Save modified buffer?` non sourcé et techniquement imprécis sur `O` et `Entrée` — La phrase indique : « Sinon, `nano` demande en bas : `Save modified buffer?`. Appuie sur `Y` (*Yes*) ou `O` puis `Entrée` pour sauver. Appuie sur `N` (*No*) pour quitter sans enregistrer. » D'une part, ces phrases n'ont aucun renvoi vers `sources.yaml` (et `sources.yaml` ne contient aucun fait sur `Save modified buffer?`, `Y`, `O` ou `N`). D'autre part, devant l'invite anglaise `Save modified buffer?`, seule la touche `Y` valide le oui (`O` n'est actif que dans une interface traduite en français, qui affiche `Enregistrer le tampon modifié ?`), et après `Y`, `nano` demande d'abord `File Name to Write: ...` qu'il faut ensuite valider avec `Entrée` (alors que `N` quitte directement sans `Entrée`). — Sourcer ce comportement dans `sources.yaml` et préciser clairement que `Y` (ou `O` si l'interface est en français) passe à la confirmation du nom de fichier, puis `Entrée` enregistre et quitte.

- [majeur] `lecon.mdx:58` — Fait sans source sur les tildes `~` de Vim — La phrase « des tildes `~` bordent la marge gauche, et aucune aide n'apparaît en bas » ne porte aucun renvoi `[^vim-usr02]`, alors que ce comportement est bien documenté dans `vim-usr02` (`pages/030d5613f4635e02.txt`, lignes 76-85). — Ajouter `f17` dans `sources.yaml` avec la citation de `vim-usr02` et poser le renvoi `[^vim-usr02]` sur la phrase.

- [majeur] `lecon.mdx:72` — Limite de l'analogie imprécise et non sourcée (« séparé de celui de Windows ») — La phrase « De plus, `Ctrl+K` et `Ctrl+U` utilisent un presse-papiers interne, séparé de celui de Windows. » restreint le propos à Windows alors que la formation cible aussi macOS et Linux (WSL inclus), et l'affirmation n'est pas sourcée. — Remplacer « celui de Windows » par « celui de ton système (Windows, macOS ou Linux) » et rattacher au fait `f9` (`doc-nano`, cutbuffer interne).

- [majeur] `lecon.mdx:5,36,60,209-212` et `docs/glossaire.md` — Termes en gras absents du glossaire — `audits/tableau-faits.md` relève que `nano` et `buffer` manquent dans `docs/glossaire.md`, et `Vim` (en gras lignes 60, 134, 161) y manque également. `docs/glossaire.md` (ligne 12) exige d'ajouter tout nouveau terme technique manquant en même temps que le cours. — Ajouter `buffer`, `nano` et `Vim` dans `docs/glossaire.md` (avec catégorie, définition et prononciation cohérentes avec `<Vocabulaire>`).

- [mineur] `lecon.mdx:38` — Libellé exact `File Name to Write: config.env` non sourcé — `f7` (`doc-nano`) indique seulement « Writes the current buffer to disk, asking for a name. » sans citer l'invite exacte `File Name to Write:`. — Vérifier et citer la page source exacte ou présenter l'invite comme un exemple d'invite en anglais.

- [mineur] `lecon.mdx:70` — Phrase légèrement trop longue (`AGENTS.md` § 5) — « Tant que tu ne ranges pas la feuille dans le classeur (`Ctrl+O` puis `Entrée`), l'original sur le disque reste intact. » compte 22 mots (limite recommandée : 20 mots). — Scinder ou raccourcir à 20 mots au plus.

## Faits non vérifiés

- Libellé exact de l'invite `File Name to Write: ...` (ligne 38) : non présent textuellement dans les 4 fichiers sources téléchargés dans `pages/`, bien que conforme au comportement standard de GNU `nano` en anglais.
- Affichage exact de la ligne d'aide de **GNU nano 8.2** (`^T Execute`, `^/ Go To Line`, ligne 94-95) : confirmé par recherche web (23 décembre 2026) pour les versions 8.x de GNU `nano`, mais non vérifié par exécution locale d'un binaire `nano` 8.2.
