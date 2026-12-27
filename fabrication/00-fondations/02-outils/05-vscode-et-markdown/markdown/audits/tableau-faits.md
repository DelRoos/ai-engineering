# Tableau des faits — markdown

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Ce langage met en forme du texte brut tout en restant facile à lire tel quel. | `daring-fireball` | f1 | Markdown is a text-to-HTML conversion tool for web writers. Markdown allows you to write using an easy-to-read, easy-to-write plain text format, then convert it to structurally valid HTML. | 36% |
| | |  | f2 | The idea is that a Markdown-formatted document should be publishable as-is, as plain text, without looking like it’s been marked up with tags or formatting instructions. | 36% |
| 2 | Ce langage met en forme du texte brut tout en restant facile à lire tel quel. | `github-about-markdown` | f4 | Markdown est un langage facile à lire et à écrire pour mettre en forme du texte brut. | 55% |
| | |  | f3 | GitHub combine une syntaxe pour la mise en forme du texte appelé GitHub Flavored Markdown avec quelques fonctionnalités d’écriture uniques. | 18% |
| 3 | Tu écris dans un fichier texte normal avec l'extension . | `vscode-markdown` | f22 | The Outline view is a separate section in the bottom of the File Explorer. When expanded, it shows the symbol tree of the currently active editor. For Markdown files, the symbol tree is the Markdown file's header hierar… | 20% |
| | |  | f19 | VS Code supports Markdown files out of the box. You just start writing Markdown text, save the file with the .md extension and then you can toggle the visualization of the editor between the code and the preview of the … | 0% |
| 4 | Sans logiciel spécial, le fichier reste lisible au terminal avec ou . | `daring-fireball` | f1 | Markdown is a text-to-HTML conversion tool for web writers. Markdown allows you to write using an easy-to-read, easy-to-write plain text format, then convert it to structurally valid HTML. | 0% |
| | |  | f2 | The idea is that a Markdown-formatted document should be publishable as-is, as plain text, without looking like it’s been marked up with tags or formatting instructions. | 0% |
| 5 | Il convertit ton texte brut en **HTML** (le langage qui structure les pages web). | `daring-fireball` | f1 | Markdown is a text-to-HTML conversion tool for web writers. Markdown allows you to write using an easy-to-read, easy-to-write plain text format, then convert it to structurally valid HTML. | 50% |
| | |  | f2 | The idea is that a Markdown-formatted document should be publishable as-is, as plain text, without looking like it’s been marked up with tags or formatting instructions. | 25% |
| 6 | GitHub utilise la variante GitHub Flavored Markdown (GFM) pour afficher le texte et le code. | `github-about-markdown` | f3 | GitHub combine une syntaxe pour la mise en forme du texte appelé GitHub Flavored Markdown avec quelques fonctionnalités d’écriture uniques. | 89% |
| | |  | f4 | Markdown est un langage facile à lire et à écrire pour mettre en forme du texte brut. | 22% |
| 7 | En Markdown, place un à six dièses ( ) au début de la ligne, suivis d'un espace. | `github-basic-syntax` | f17 | Lors de l’affichage d’un fichier Markdown, vous pouvez cliquer sur Code en haut du fichier pour désactiver le rendu Markdown et afficher la source du fichier à la place. | 33% |
| | |  | f14 | Pour commander votre liste, faites précéder chaque ligne d’un nombre. | 22% |
| 8 | Plus tu ajoutes de , plus le niveau hiérarchique descend et plus le titre rapetisse : - crée un titre de niveau 1 (le nom du projet dans ). | `github-basic-syntax` | f5 | Pour créer un titre, ajoutez un à six # symboles avant le texte de votre titre. Le nombre d’utilisations # détermine le niveau hiérarchique et la taille de police du titre. | 33% |
| | |  | f9 | Vous pouvez créer un paragraphe en laissant une ligne vide entre les lignes de texte. | 11% |
| 9 | Avec deux titres ou plus, GitHub génère un sommaire via l'icône « Plan » en haut du fichier. | `github-basic-syntax` | f6 | Lorsque vous utilisez deux en-têtes ou plus, GitHub génère automatiquement une table des matières auxquelles vous pouvez accéder en cliquant sur l’icône de menu « Plan » dans l’en-tête de fichier. | 70% |
| | |  | f17 | Lors de l’affichage d’un fichier Markdown, vous pouvez cliquer sur Code en haut du fichier pour désactiver le rendu Markdown et afficher la source du fichier à la place. | 30% |
| 10 | Dans VS Code, la vue *Outline* (Plan) affiche l'arbre des titres en bas de l'explorateur. | `vscode-markdown` | f22 | The Outline view is a separate section in the bottom of the File Explorer. When expanded, it shows the symbol tree of the currently active editor. For Markdown files, the symbol tree is the Markdown file's header hierar… | 78% |
| | |  | f19 | VS Code supports Markdown files out of the box. You just start writing Markdown text, save the file with the .md extension and then you can toggle the visualization of the editor between the code and the preview of the … | 11% |
| 11 | Pour séparer deux grandes parties, place trois tirets ( ) seuls sur une ligne. | `commonmark-help` | f18 | Horizontal rule: --- | 33% |
| 12 | Tu peux aussi écrire trois astérisques ( ). | `commonmark-help` | f18 | Horizontal rule: --- | 40% |
| 13 | À l'affichage, ces symboles tracent une ligne horizontale. | `commonmark-help` | f18 | Horizontal rule: --- | 40% |
| 14 | Dans un fichier , appuyer une fois sur ne crée pas de saut de ligne. | `github-basic-syntax` | f10 | Toutefois, si vous écrivez dans un fichier .md, l’exemple ci-dessus s’affiche sur une ligne sans saut de ligne. | 50% |
| | |  | f11 | Incluez deux espaces à la fin de la première ligne. | 50% |
| 15 | Pour créer un nouveau paragraphe, laisse une ligne vide entre deux blocs de texte. | `github-basic-syntax` | f9 | Vous pouvez créer un paragraphe en laissant une ligne vide entre les lignes de texte. | 60% |
| | |  | f11 | Incluez deux espaces à la fin de la première ligne. | 30% |
| 16 | Pour passer à la ligne sans changer de paragraphe (comme dans une adresse), deux options existent : - Ajoute deux espaces à la fin de la première ligne avant d'appuyer sur . | `github-basic-syntax` | f11 | Incluez deux espaces à la fin de la première ligne. | 53% |
| | |  | f12 | Incluez une barre oblique inverse à la fin de la première ligne. | 20% |
| 17 | - Ou termine la première ligne par une barre oblique inverse ( ) avant le retour à la ligne. | `github-basic-syntax` | f12 | Incluez une barre oblique inverse à la fin de la première ligne. | 62% |
| | |  | f10 | Toutefois, si vous écrivez dans un fichier .md, l’exemple ci-dessus s’affiche sur une ligne sans saut de ligne. | 25% |
| 18 | ### Mettre en valeur le texte : gras et italique Pour mettre un mot en valeur, entoure-le d'astérisques ( ) ou de tirets bas ( ) : - Deux astérisques ( ) ou deux tirets bas ( ) affichent le texte en gras. | `github-basic-syntax` | f8 | Italique * * ou _ _ Command+I (Mac) ou Ctrl+I (Windows/Linux) _This text is italicized_ | 23% |
| | |  | f7 | **This is bold text** | 15% |
| 19 | - Un seul astérisque ( ) ou un seul tiret bas ( ) affiche le texte en *italique*. | `github-basic-syntax` | f8 | Italique * * ou _ _ Command+I (Mac) ou Ctrl+I (Windows/Linux) _This text is italicized_ | 71% |
| | |  | f5 | Pour créer un titre, ajoutez un à six # symboles avant le texte de votre titre. Le nombre d’utilisations # détermine le niveau hiérarchique et la taille de police du titre. | 14% |
| 20 | Commence chaque ligne par , ou , suivi d'un espace. | `github-basic-syntax` | f14 | Pour commander votre liste, faites précéder chaque ligne d’un nombre. | 67% |
| | |  | f13 | Vous pouvez créer une liste non triée en précédant une ou plusieurs lignes de texte avec -, *ou +. | 33% |
| 21 | Commence chaque ligne par un nombre, un point et un espace ( , ). | `github-basic-syntax` | f14 | Pour commander votre liste, faites précéder chaque ligne d’un nombre. | 67% |
| | |  | f13 | Vous pouvez créer une liste non triée en précédant une ou plusieurs lignes de texte avec -, *ou +. | 33% |
| 22 | Tu peux imbriquer une sous-liste en décalant ses lignes avec des espaces sous le texte parent. | `github-basic-syntax` | f13 | Vous pouvez créer une liste non triée en précédant une ou plusieurs lignes de texte avec -, *ou +. | 33% |
| | |  | f9 | Vous pouvez créer un paragraphe en laissant une ligne vide entre les lignes de texte. | 22% |
| 23 | Pour mettre en avant une citation ou une remarque, place suivi d'un espace devant la ligne. | `github-basic-syntax` | f14 | Pour commander votre liste, faites précéder chaque ligne d’un nombre. | 30% |
| | |  | f16 | Vous pouvez citer du texte avec un >. | 20% |
| 24 | Le texte s'affiche en retrait avec une barre verticale à gauche. | `github-basic-syntax` | f16 | Vous pouvez citer du texte avec un >. | 100% |
| | |  | f5 | Pour créer un titre, ajoutez un à six # symboles avant le texte de votre titre. Le nombre d’utilisations # détermine le niveau hiérarchique et la taille de police du titre. | 17% |
| 25 | ### Prévisualiser dans VS Code et lire sur GitHub VS Code gère les fichiers directement, sans aucune extension à installer. | `vscode-markdown` | f19 | VS Code supports Markdown files out of the box. You just start writing Markdown text, save the file with the .md extension and then you can toggle the visualization of the editor between the code and the preview of the … | 30% |
| | |  | f21 | VS Code automatically synchronizes the Markdown editor and the preview panes. | 10% |
| 26 | Tu rédiges ton texte, puis tu vérifies le rendu avec un raccourci : - sous Windows et Linux ( sur macOS) bascule l'onglet entre le code Markdown et la prévisualisation. | `vscode-markdown` | f19 | VS Code supports Markdown files out of the box. You just start writing Markdown text, save the file with the .md extension and then you can toggle the visualization of the editor between the code and the preview of the … | 44% |
| | |  | f21 | VS Code automatically synchronizes the Markdown editor and the preview panes. | 25% |
| 27 | - , puis , sous Windows et Linux ( , puis , sur macOS) ouvre la prévisualisation côte à côte avec l'éditeur. | `vscode-markdown` | f20 | You can view the preview side-by-side (⌘K V (Windows, Linux Ctrl+K V)) with the file you are editing and see changes reflected in real-time as you edit. | 67% |
| | |  | f19 | VS Code supports Markdown files out of the box. You just start writing Markdown text, save the file with the .md extension and then you can toggle the visualization of the editor between the code and the preview of the … | 33% |
| 28 | En mode côte à côte, chaque modification apparaît en temps réel. | `vscode-markdown` | f20 | You can view the preview side-by-side (⌘K V (Windows, Linux Ctrl+K V)) with the file you are editing and see changes reflected in real-time as you edit. | 43% |
| | |  | f19 | VS Code supports Markdown files out of the box. You just start writing Markdown text, save the file with the .md extension and then you can toggle the visualization of the editor between the code and the preview of the … | 0% |
| 29 | Quand tu fais défiler l'éditeur, la prévisualisation suit le même mouvement. | `vscode-markdown` | f20 | You can view the preview side-by-side (⌘K V (Windows, Linux Ctrl+K V)) with the file you are editing and see changes reflected in real-time as you edit. | 25% |
| | |  | f21 | VS Code automatically synchronizes the Markdown editor and the preview panes. | 25% |
| 30 | Sur GitHub, le s'affiche mis en forme ; le bouton en haut affiche la source brute. | `github-basic-syntax` | f17 | Lors de l’affichage d’un fichier Markdown, vous pouvez cliquer sur Code en haut du fichier pour désactiver le rendu Markdown et afficher la source du fichier à la place. | 56% |
| | |  | f6 | Lorsque vous utilisez deux en-têtes ou plus, GitHub génère automatiquement une table des matières auxquelles vous pouvez accéder en cliquant sur l’icône de menu « Plan » dans l’en-tête de fichier. | 11% |
| 31 | Rendu conforme aux règles CommonMark et GitHub Flavored Markdown (vérifié le 23 décembre 2026) : Chaque disparaît pour laisser place à un titre proportionnel. | `commonmark-help` | f18 | Horizontal rule: --- | 0% |
| 32 | Rendu conforme aux règles CommonMark et GitHub Flavored Markdown (vérifié le 23 décembre 2026) : Chaque disparaît pour laisser place à un titre proportionnel. | `github-about-markdown` | f3 | GitHub combine une syntaxe pour la mise en forme du texte appelé GitHub Flavored Markdown avec quelques fonctionnalités d’écriture uniques. | 19% |
| | |  | f4 | Markdown est un langage facile à lire et à écrire pour mettre en forme du texte brut. | 6% |
| 33 | Rendu conforme aux règles CommonMark et GitHub Flavored Markdown (vérifié le 23 décembre 2026) : Le retrait de trois espaces sous aligne les puces sous « Trier », ce qui forme une sous-liste. | `commonmark-help` | f18 | Horizontal rule: --- | 5% |
| 34 | Rendu conforme aux règles CommonMark et GitHub Flavored Markdown (vérifié le 23 décembre 2026) : Le retrait de trois espaces sous aligne les puces sous « Trier », ce qui forme une sous-liste. | `github-about-markdown` | f3 | GitHub combine une syntaxe pour la mise en forme du texte appelé GitHub Flavored Markdown avec quelques fonctionnalités d’écriture uniques. | 21% |
| | |  | f4 | Markdown est un langage facile à lire et à écrire pour mettre en forme du texte brut. | 11% |
| 35 | Rendu conforme aux règles CommonMark et GitHub Flavored Markdown (vérifié le 23 décembre 2026) : Dans le premier bloc, le retour à la ligne simple est collé sur une ligne. | `commonmark-help` | f18 | Horizontal rule: --- | 6% |
| 36 | Rendu conforme aux règles CommonMark et GitHub Flavored Markdown (vérifié le 23 décembre 2026) : Dans le premier bloc, le retour à la ligne simple est collé sur une ligne. | `github-about-markdown` | f3 | GitHub combine une syntaxe pour la mise en forme du texte appelé GitHub Flavored Markdown avec quelques fonctionnalités d’écriture uniques. | 19% |
| | |  | f4 | Markdown est un langage facile à lire et à écrire pour mettre en forme du texte brut. | 6% |
| 37 | **Cause :** Il manque l'espace obligatoire entre le symbole ( ou ) et le texte. | `github-basic-syntax` | f9 | Vous pouvez créer un paragraphe en laissant une ligne vide entre les lignes de texte. | 29% |
| | |  | f5 | Pour créer un titre, ajoutez un à six # symboles avant le texte de votre titre. Le nombre d’utilisations # détermine le niveau hiérarchique et la taille de police du titre. | 14% |
| 38 | **Cause :** Dans un fichier , un simple retour à la ligne ne coupe pas la ligne à l'affichage. | `github-basic-syntax` | f10 | Toutefois, si vous écrivez dans un fichier .md, l’exemple ci-dessus s’affiche sur une ligne sans saut de ligne. | 57% |
| | |  | f11 | Incluez deux espaces à la fin de la première ligne. | 29% |
| 39 | **Correction :** Laisse une ligne vide pour créer deux paragraphes. | `github-basic-syntax` | f9 | Vous pouvez créer un paragraphe en laissant une ligne vide entre les lignes de texte. | 43% |
| | |  | f10 | Toutefois, si vous écrivez dans un fichier .md, l’exemple ci-dessus s’affiche sur une ligne sans saut de ligne. | 29% |
| 40 | Pour rester dans le même paragraphe, ajoute deux espaces ou en fin de ligne. | `github-basic-syntax` | f11 | Incluez deux espaces à la fin de la première ligne. | 75% |
| | |  | f9 | Vous pouvez créer un paragraphe en laissant une ligne vide entre les lignes de texte. | 25% |
| 41 | #### À retenir - **Markdown** est un format texte brut ( ) lisible au terminal et converti en **HTML** sur GitHub ou VS Code. | `daring-fireball` | f1 | Markdown is a text-to-HTML conversion tool for web writers. Markdown allows you to write using an easy-to-read, easy-to-write plain text format, then convert it to structurally valid HTML. | 45% |
| | |  | f2 | The idea is that a Markdown-formatted document should be publishable as-is, as plain text, without looking like it’s been marked up with tags or formatting instructions. | 27% |
| 42 | #### À retenir - **Markdown** est un format texte brut ( ) lisible au terminal et converti en **HTML** sur GitHub ou VS Code. | `github-about-markdown` | f3 | GitHub combine une syntaxe pour la mise en forme du texte appelé GitHub Flavored Markdown avec quelques fonctionnalités d’écriture uniques. | 36% |
| | |  | f4 | Markdown est un langage facile à lire et à écrire pour mettre en forme du texte brut. | 27% |
| 43 | - Les titres vont de à avec un espace obligatoire ; trace un séparateur. | `github-basic-syntax` | f5 | Pour créer un titre, ajoutez un à six # symboles avant le texte de votre titre. Le nombre d’utilisations # détermine le niveau hiérarchique et la taille de police du titre. | 17% |
| | |  | f6 | Lorsque vous utilisez deux en-têtes ou plus, GitHub génère automatiquement une table des matières auxquelles vous pouvez accéder en cliquant sur l’icône de menu « Plan » dans l’en-tête de fichier. | 17% |
| 44 | - Les titres vont de à avec un espace obligatoire ; trace un séparateur. | `commonmark-help` | f18 | Horizontal rule: --- | 0% |
| 45 | - Une ligne vide sépare deux paragraphes ; deux espaces ou en fin de ligne forcent un saut de ligne. | `github-basic-syntax` | f11 | Incluez deux espaces à la fin de la première ligne. | 56% |
| | |  | f10 | Toutefois, si vous écrivez dans un fichier .md, l’exemple ci-dessus s’affiche sur une ligne sans saut de ligne. | 33% |
| 46 | - , , (puces), (numéros) et (citation) structurent le texte. | `github-basic-syntax` | f13 | Vous pouvez créer une liste non triée en précédant une ou plusieurs lignes de texte avec -, *ou +. | 40% |
| | |  | f16 | Vous pouvez citer du texte avec un >. | 40% |
| 47 | - Dans VS Code, ouvre la prévisualisation et l'affiche côte à côte. | `vscode-markdown` | f20 | You can view the preview side-by-side (⌘K V (Windows, Linux Ctrl+K V)) with the file you are editing and see changes reflected in real-time as you edit. | 60% |
| | |  | f19 | VS Code supports Markdown files out of the box. You just start writing Markdown text, save the file with the .md extension and then you can toggle the visualization of the editor between the code and the preview of the … | 40% |

## Termes en gras absents du glossaire

- gras
- coopérative de Kara
- Beurre brut

## Sorties de commande sans date de relevé

- aucune
