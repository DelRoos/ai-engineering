# Relecture expert — Leçon `0.2/reset`

- **Leçon :** `00-fondations/02-outils/06-git-sur-ton-pc/reset/lecon.mdx`
- **Date :** 2026-12-23
- **Outils exécutés :**
  - `python outils/contenu.py --lecon 0.2 reset ../ai-engineer-fabrication/00-fondations/02-outils/06-git-sur-ton-pc/reset/lecon.mdx --executer` → `RÉUSSI : 0 bloquant(s), 1 alerte(s)` (`phrases-longues` : 12 phrases > 20 mots).
  - `python outils/production/sources.py ../ai-engineer-fabrication/00-fondations/02-outils/06-git-sur-ton-pc/reset` → `RÉUSSI : 0 bloquant(s), 4 alerte(s)` (faux positifs `fait-sans-renvoi` sur les phrases commentant les blocs de sortie datés du 23 décembre 2026, exemptés par `docs/format-contenu.md` § 3.1).

## Défauts relevés

### Bloquant

Aucun défaut bloquant.

### Majeur

- [majeur] `lecon.mdx:37` (et `:41`, `:55`, `:165`, `:213`) — Omission partielle sur les effets de `--hard` — La source `doc-git-reset` (`f16` dans `sources.yaml`) indique explicitement `"Overwrite all files and directories with the version from <commit>, and may overwrite untracked files"`, alors que la leçon ne mentionne que les « fichiers suivis ». Un fichier non suivi en conflit avec un fichier suivi du commit cible peut aussi être écrasé. — Préciser que `git reset --hard` peut également écraser un fichier non suivi s'il entre en conflit avec un fichier du commit cible.
- [majeur] `docs/glossaire.md` (`audits/tableau-faits.md:102-106`) — Termes en gras absents du glossaire — Les termes `HEAD`, `working tree` et `revert` sont définis dans `<Vocabulaire>` (`lecon.mdx:223-225`) mais absents de `docs/glossaire.md`, contrairement à la règle de `docs/glossaire.md`. — Ajouter `HEAD`, `working tree` et `revert` à `docs/glossaire.md` lors de l'intégration du chapitre.

### Mineur

- [mineur] `lecon.mdx` (global) — Longueur légèrement supérieure au plafond de 1 200 à 2 000 mots (`relecteur-expert.md`, `AGENTS.md` § 5) — La leçon compte environ 2 072 mots hors blocs de code et balises (2 324 mots au total). — Alléger d'environ 80 à 150 mots, notamment en raccourcissant les phrases longues.
- [mineur] `lecon.mdx:23,25,31,41,55,61,63,137,157,163,167,173,183,191,198,204,211,212,213,215` — Phrases de plus de 20 mots (`AGENTS.md` § 5 ; alerte `phrases-longues` de `outils/contenu.py`, jusqu'à 37 mots à la ligne 167) — Plusieurs phrases dépassent le seuil de 20 mots. — Scinder les phrases concernées en phrases courtes de 20 mots au plus.
- [mineur] `lecon.mdx:41` — Formulation ambiguë dans `<Attention>` : « Si un fichier suivi n'a jamais été commité, `git reset --hard` l'écrase » — Un fichier suivi est soit déjà commité (avec des modifications non commitées), soit nouvellement indexé par `git add` (auquel cas `--hard` le supprime). — Reformuler en : « Si des modifications sur un fichier suivi (ou un nouveau fichier ajouté avec `git add`) n'ont jamais été commitées, `git reset --hard` les détruit sur le disque sans récupération possible. »
- [mineur] `lecon.mdx:21,27,33,209` — Titres de niveau `####` à l'intérieur de `<Notion>` — `docs/format-contenu.md` § 3 demande d'utiliser `###` au plus à l'intérieur d'une notion. — Remplacer ces `####` par des paragraphes en gras (ou `<Resume>` pour « À retenir » lors de l'assemblage du chapitre).
- [mineur] `assets/reset-schema.svg:2-6` — Code mort dans le SVG — Le bloc `<defs><marker id="arrow-slate" ...></defs>` est défini mais jamais utilisé ; le reste du schéma est juste, lisible et fidèle au texte. — Supprimer le `<defs>` inutilisé (facultatif).

## Faits non vérifiés

- Rendu visuel final sur la plateforme Next.js (`outils/production/visuel.py`) et cohérence des liens/prérequis avec les autres leçons du chapitre `06-git-sur-ton-pc` lors de l'assemblage.
