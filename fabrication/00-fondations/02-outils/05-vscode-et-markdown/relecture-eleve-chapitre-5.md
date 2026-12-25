# Relecture élève (Awa) — Chapitre 5 : VS Code et Markdown

- **Fichier relu** : `00-fondations/02-outils/cours/05-vscode-et-markdown.mdx`
- **Persona** : Awa, 19 ans, Bafoussam, Windows 10 + WSL, clavier AZERTY, 8 Go de RAM, forfait mobile 2 Go/semaine
- **Date** : 2026-12-23
- **Images vérifiées** : `vscode-schema.svg`, `vscode-extensions-schema.svg`, `vscode-git-schema.svg`, `markdown-schema.svg`, `markdown-avance-schema.svg` et `logo-kara.svg` présentes dans `00-fondations/02-outils/assets/`.

## 1. Points relevés par gravité (avant corrections)

- **[bloquant]** : aucun.
- **[gênant]** `05-vscode-et-markdown.mdx:82` — Le raccourci `Ctrl+\` pour diviser l'éditeur ne fonctionne pas directement sur clavier AZERTY Windows (`\` demande `AltGr+8`). → *Corrigé* : mentionné la limite AZERTY et mis en avant l'icône *Split Editor* et `View: Split Editor` dans la Command Palette.
- **[gênant]** `05-vscode-et-markdown.mdx:366` — `code --uninstall-extension editeur.extension-lourde` ressemble à une vraie commande à copier-coller. → *Corrigé* : précisé que `editeur.extension-lourde` est un nom fictif à remplacer par un identifiant de `code --list-extensions`.
- **[gênant]** `05-vscode-et-markdown.mdx:479` — Les mots **dépôt** (*repository*) et **commits** (ligne 483) sont mis en gras sans définition immédiate avant les chapitres 6 à 9. → *Corrigé* : définition courte ajoutée entre parenthèses à la première apparition.
- **[gênant]** `05-vscode-et-markdown.mdx:990` — Termes Git/GitHub non encore vus (« pousses » l. 542, « branche » et « clone » l. 990, « issue » et « pull request » l. 1034). → *Corrigé* : brève parenthèse explicative et renvoi aux chapitres 7 et 9 ajoutés.
- **[confort]** `05-vscode-et-markdown.mdx:92` — ``Ctrl+Shift+` `` pose le même souci sur AZERTY. → *Corrigé* : rappel du bouton `+` dans le panneau du terminal intégré.
- **[confort]** `05-vscode-et-markdown.mdx:254` — « snippets », « environnements virtuels » (l. 257) et « JSON » (l. 270) non glosés sur place. → *Corrigé* : courte parenthèse ajoutée pour chacun.
- **[confort]** `05-vscode-et-markdown.mdx:289` — Hésitation entre `Shift+Alt+F` (Windows) et `Ctrl+Shift+I` (Linux) sous Windows avec WSL. → *Corrigé* : précisé « sous Windows (y compris avec WSL) ».
- **[confort]** `05-vscode-et-markdown.mdx:1038` — `\` appelé « barre oblique inverse » (l. 739) puis « antislash » (l. 1038). → *Corrigé* : précisé « l'antislash `\` (la barre oblique inverse) ».

## 2. Bilan des mini-exercices

- `vscode-1` : réussi
- `vscode-2` : réussi
- `vscode-extensions-1` : réussi
- `vscode-extensions-2` : réussi
- `vscode-git-1` : réussi
- `vscode-git-2` : réussi
- `markdown-1` : réussi
- `markdown-2` : réussi
- `markdown-avance-1` : réussi
- `markdown-avance-2` : réussi

Total : **10/10 mini-exercices réussis**.

## 3. Bilan final

> Je sais maintenant ouvrir un dossier projet dans VS Code avec `code .`, naviguer et diviser mes fichiers avec le terminal intégré, garder un éditeur léger côté WSL avec Python et Ruff configurés dans `.vscode/settings.json`, relire et commiter mes changements dans Source Control, et rédiger un `README.md` complet en Markdown/GFM avec titres, tableaux, images accessibles, blocs de code et listes de tâches.
