# Journal de production — 0.2/markdown

## Plan

### Décisions
- La leçon couvre exactement les notions demandées pour `markdown` (O3) : pourquoi le Markdown (texte brut lisible partout, converti en HTML sur GitHub), titres `#` / `##` / `###`, paragraphes et retours à la ligne, mise en forme (`**gras**`, `*italique*`), listes à puces (`-`) et numérotées (`1.`), citations (`>`), séparateur (`---`), prévisualisation dans VS Code (`Ctrl+Shift+V`, et `Ctrl+K V` en complément utile).
- Les tableaux, liens, images et blocs de code sont volontairement écartés car ils font l'objet de la leçon suivante (`markdown-avance`).
- Les exemples montrent le source Markdown suivi du rendu attendu (conforme aux règles CommonMark/GFM), sans code Python à exécuter.

### Écarté
- Liens `[texte](url)`, images `![alt](url)`, tableaux et blocs de code triples : réservés à `markdown-avance`.
- Commentaires sur les assistants IA / Copilot (interdit à l'étape 0 par `AGENTS.md` § 6).

### Doutes
- Aucun doute bloquant : toutes les syntaxes et raccourcis VS Code sont vérifiés sur la documentation officielle (Daring Fireball, GitHub Docs, CommonMark, VS Code Docs).

## Rédaction

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Pour qu'il reste léger et lisible partout, les développeurs l'écrivent en Markdown… » | f2, f4 |
| « Tu écris dans un fichier texte normal, avec l'extension .md. » | f19 |
| « Même sans aucun logiciel de mise en page, le fichier reste parfaitement lisible… » | f2 |
| « Il convertit automatiquement ton texte brut en HTML… » | f1 |
| « GitHub utilise une variante nommée GitHub Flavored Markdown (GFM)… » | f3 |
| « En Markdown, tu places entre un et six symboles dièse (#) au début de la ligne… » | f5 |
| « Plus tu mets de #, plus le titre est petit et correspond à une sous-partie » | f5 |
| « Dès que ton fichier contient deux titres ou plus, GitHub génère une table des matières… » | f6 |
| « Dans VS Code, la vue Outline (Plan), en bas de l'explorateur de fichiers… » | f22 |
| « Pour marquer une pause nette entre deux grandes parties, place trois tirets (---)… » | f18 |
| « En Markdown, appuyer une seule fois sur Entrée ne crée pas de saut de ligne visible… » | f10 |
| « Pour créer un nouveau paragraphe bien séparé, tu dois laisser une ligne vide… » | f9 |
| « Ajoute deux espaces invisibles à la fin de la première ligne… » | f11 |
| « Ou termine la première ligne par une barre oblique inverse (\)… » | f12 |
| « Pour attirer l'œil sur un mot clé ou nuancer une phrase, tu entoures le texte… » | f7, f8 |
| « Commence chaque ligne par un tiret (-), un astérisque (*) ou un signe plus (+)… » | f13 |
| « Commence chaque ligne par un nombre suivi d'un point et d'un espace… » | f14 |
| « Tu peux aussi imbriquer une sous-liste sous un élément en ajoutant des espaces… » | f15 |
| « Enfin, pour mettre en avant une citation… place le symbole supérieur (>)… » | f16 |
| « VS Code reconnaît les fichiers .md sans aucune extension supplémentaire. » | f19 |
| « Appuie sur Ctrl+Shift+V (sous Windows et Linux) pour basculer… » | f19 |
| « Appuie sur Ctrl+K puis relâche et appuie sur V (Ctrl+K V)… » | f20 |
| « En mode côte à côte, chaque modification s'affiche en temps réel. » | f20 |
| « Quand tu fais défiler le texte dans l'éditeur, la prévisualisation défile en même temps. » | f21 |
| « Sur GitHub, le fichier README.md s'affiche directement mis en forme ; un clic sur Code… » | f17 |
