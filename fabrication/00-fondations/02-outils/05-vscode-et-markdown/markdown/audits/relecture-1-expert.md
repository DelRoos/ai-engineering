# Relecture expert — `0.2/markdown`

**Leçon relue :** `00-fondations/02-outils/05-vscode-et-markdown/markdown/lecon.mdx`
**Outils exécutés :**
- `python outils/contenu.py --lecon 0.2 markdown ../ai-engineer-fabrication/00-fondations/02-outils/05-vscode-et-markdown/markdown/lecon.mdx` → `0 bloquant(s), 0 alerte(s)`
- `python outils/production/sources.py ../ai-engineer-fabrication/00-fondations/02-outils/05-vscode-et-markdown/markdown/` → `0 bloquant(s), 0 alerte(s)`
- Comptage prose (hors blocs de code et balises) : **1 672 mots** (dans la cible 1 200 – 2 000 mots).

## Constats

- [majeur] `lecon.mdx:5` (et lignes 9, 13, 261, 273-274) — Les termes techniques **Markdown** et **HTML**, mis en gras dans la leçon et présents dans `<Vocabulaire>`, sont absents de `docs/glossaire.md` — `audits/tableau-faits.md` (section « Termes en gras absents du glossaire ») et recherche dans `docs/glossaire.md` ; `docs/glossaire.md` (§ « Contribuer au glossaire ») demande d'ajouter tout terme technique manquant en même temps que le cours — Ajouter les entrées **HTML** (catégorie A, module `0.2`) et **Markdown** (catégorie A, module `0.2`) dans `docs/glossaire.md` lors de l'intégration de la leçon.
- [mineur] `lecon.mdx:19` et `lecon.mdx:181` — Les phrases affirmant que l'espace après `#` ou `-` est obligatoire renvoient à `[^github-basic-syntax]`, alors que cette page montre l'espace dans ses exemples sans énoncer explicitement la règle « espace obligatoire » — Lecture de la page en cache `pages/d88635d09a841b02.txt` (`github-basic-syntax`), où l'espace obligatoire est mentionné explicitement pour les listes de tâches (`- [ ]`), mais seulement illustré pour `#` et `-` (la règle formelle vient de la spécification CommonMark) — Laisser tel quel si jugé suffisant via l'illustration, ou ajouter un renvoi vers la spécification CommonMark (`https://spec.commonmark.org/0.31.2/`) si l'on veut sourcer strictement l'obligation syntaxique.
- [mineur] `lecon.mdx:202` et `lecon.mdx:213` — Légère ambiguïté entre la consigne du mini-exercice 1 (`` `: récolte de saison` en italique ``) et la solution (`- **Beurre brut** : *récolte de saison*`, où `:` est hors de l'italique) — Lecture directe de `lecon.mdx:202` et `lecon.mdx:213` — Écrire dans la consigne : `` `Beurre brut` en gras suivi de ` : ` puis `récolte de saison` en italique ``.

## Vérifications complémentaires réussies

- **Fidélité aux sources :** Tous les faits vérifiables (rôle de Markdown, conversion HTML, GFM, titres `#` à `######`, plan GitHub et vue *Outline* de VS Code, séparateurs `---` et `***`, paragraphes et sauts de ligne forcés par deux espaces ou `\`, gras/italique, listes à puces/numérotées/imbriquées, citations `>`, raccourcis `Ctrl+Shift+V` et `Ctrl+K V`, défilement synchronisé, bouton `Code` sur GitHub) correspondent aux citations dans `sources.yaml` et aux pages en cache (`daring-fireball`, `github-about-markdown`, `github-basic-syntax`, `commonmark-help`, `vscode-markdown`).
- **Exactitude technique :** Syntaxe CommonMark/GFM exacte dans les 3 exemples, les 2 erreurs fréquentes et les 2 mini-exercices (y compris les deux espaces finaux conservés à `lecon.mdx:154` et le retrait de 3 espaces sous `1. ` à `lecon.mdx:122-123`).
- **Schéma SVG (`assets/markdown-schema.svg`) :** Lisible, contrastes suffisants, aucun chevauchement de texte, `role="img"` et `aria-label` présents, cohérent avec le texte.
- **Conformité :** Aucun assistant IA mentionné (étape 0 respectée), tutoiement, contexte local cohérent (Lomé, Kara), aucun piège MDX.

## Faits non vérifiés

- Rendu visuel réel sur la plateforme Next.js (non demandé / hors périmètre de cette relecture fichier).
