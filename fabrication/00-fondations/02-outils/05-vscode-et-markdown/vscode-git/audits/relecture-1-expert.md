# Relecture expert — `0.2/vscode-git`

Relecture effectuée selon `.claude/agents/relecteur-expert.md` sur `lecon.mdx`, `assets/vscode-git-schema.svg`, `sources.yaml`, `plan.yaml`, `journal.md` et `audits/tableau-faits.md`.

## Bloquants

Aucun bloquant détecté.

- Exactitude technique vérifiée sur la documentation officielle VS Code (`vscode-scm-overview`, `vscode-scm-quickstart`, `vscode-scm-staging`) et les sorties `git status -s` / `git diff`.
- Aucun assistant de code IA mentionné (`AGENTS.md` § 6 respecté).
- Mise en garde explicite sur `Discard Changes` (`<Attention>`).
- Rappel clair dès l'introduction (`lecon.mdx:11`) et dans *À retenir* (`lecon.mdx:214`) que VS Code pilote `git` en coulisses et que les concepts complets de Git arrivent aux chapitres 6 à 9.
- Volume de prose conforme : 1 585 mots hors code, balises, notes et `<Vocabulaire>` (cible : 1 200 à 2 000 mots).

## Majeurs

- [majeur] `lecon.mdx:152-177` — La leçon ne contient que 2 encadrés `<Erreur>` alors que le guide pédagogique et `outils/contenu.py` en attendent au moins 3 — Exécution de `python outils/contenu.py` (`! alerte erreurs-frequentes [lecon.mdx] : 2 <Erreur> (3 au moins attendues)`) et `docs/guide-pedagogique.md` § 1.5 (« Liste les 3 à 6 erreurs que fait vraiment un débutant sur ce sujet ») — Ajouter un 3e encadré `<Erreur>` courant chez un débutant (par exemple : cliquer sur `Commit` alors que `Staged Changes` est vide ou sans message de commit, ou ouverture de `Initialize Repository` dans un dossier parent/enfant mal ciblé).
- [majeur] `assets/vscode-git-schema.svg:1-56` — Le texte du schéma est trop petit une fois réduit à 360 px de large — `assets/vscode-git-schema.svg` déclare `viewBox="0 0 720 340"` avec `font-size` entre `13` et `16` ; à 360 px de largeur (facteur 0,5), le texte affiché mesure `6,5` à `8 px`, en dessous du seuil de `docs/guide-pedagogique.md` § 1.7 (« texte de 14 px au moins une fois réduit, peu d'éléments ») — Agrandir les polices (ou réduire le `viewBox` autour de `400–440 px` de large en réorganisant les blocs verticalement) afin d'obtenir au moins `14 px` effectifs sur un écran de `360 px`.
- [majeur] `lecon.mdx:38` — Condition imprécise sur le seuil de 900 pixels pour le `diff` côte à côte — La leçon indique « Si ta fenêtre mesure au moins 900 pixels, VS Code ouvre la vue côte à côte », alors que `vscode-scm-staging` (`pages/2f39e0a369def2b8.txt`, L1252 et L1266) précise que le seuil de 900 pixels (`diffEditor.renderSideBySideInlineBreakpoint`) s'applique à la largeur de l'éditeur de diff, pas à l'ensemble de la fenêtre VS Code (qui inclut la barre latérale Source Control) — Remplacer « Si ta fenêtre mesure au moins 900 pixels » par « Si la zone d'édition mesure au moins 900 pixels de large ».

## Mineurs

- [mineur] `lecon.mdx:214` — Une phrase dépasse 20 mots (22 mots) dans la section *À retenir* — Exécution de `python outils/contenu.py` (`! alerte phrases-longues [lecon.mdx] : 1 phrase(s) de plus de 20 mots`), règle `AGENTS.md` § 5 et `docs/guide-pedagogique.md` § 2 — Scinder en deux phrases courtes : « VS Code lance `git` en coulisses sur le même dépôt que le terminal. Les détails de Git arrivent aux chapitres 6 à 9[^vscode-scm-overview]. »
- [mineur] `lecon.mdx:90,103` — Faux positif de `outils/production/sources.py` sur les dates de relevé de sortie (« Sortie relevée le 23 décembre 2026 : ») — Exécution de `python outils/production/sources.py` (`! alerte fait-sans-renvoi : phrase datée ou chiffrée sans renvoi`), alors que `docs/format-contenu.md` § 3.1 dispense les sorties de commandes exécutées d'un renvoi — Conserver en l'état (conforme à `format-contenu.md` § 3.1) et noter ce faux positif attendu si besoin.
- [mineur] `lecon.mdx:62` — Nuance absente sur le sort des fichiers non suivis (`U`) lors de `Discard Changes` — La leçon écrit « Sur un fichier non suivi (`U`), il efface le fichier », tandis que `vscode-scm-staging` (`pages/2f39e0a369def2b8.txt`, L1209-1211) précise que les fichiers non suivis peuvent être envoyés à la Corbeille lorsque `git.discardUntrackedChangesToTrash` est actif (contrairement aux fichiers suivis qui ne passent jamais par la Corbeille) — Préciser éventuellement « il supprime le fichier (ou l'envoie à la Corbeille selon le réglage) ».
- [mineur] `lecon.mdx:222-234` — Termes du `<Vocabulaire>` absents de `docs/glossaire.md` — Vérification dans `docs/glossaire.md` : `badge`, `Source Control`, `staging area` et `untracked` ne figurent pas encore dans `docs/glossaire.md` (`commit`, `dépôt` et `diff` y sont déjà) — Ajouter ces 4 termes dans `docs/glossaire.md` au moment de l'assemblage du chapitre.
- [mineur] `lecon.mdx:17` — Raccourci `Ctrl+Shift+G` présenté uniquement pour Windows et Linux — `vscode-scm-staging` (`pages/2f39e0a369def2b8.txt`, L1037) indique `⌃⇧G (Windows, Linux Ctrl+Shift+G)` — Mentionner éventuellement `⌃⇧G` sur macOS pour être exhaustif.

## Faits non vérifiés

- Rendu visuel réel du SVG `assets/vscode-git-schema.svg` dans la plateforme Next.js (`plateforme/`) sur un écran de 360 px de large (analysé uniquement à partir des attributs `viewBox` et `font-size` du fichier SVG).
- Comportement visuel en direct de l'interface de la dernière version de VS Code (vérifié uniquement par confrontation aux pages de documentation officielle Microsoft archivées dans `ai-engineer-fabrication/pages/` le 23 décembre 2026).
