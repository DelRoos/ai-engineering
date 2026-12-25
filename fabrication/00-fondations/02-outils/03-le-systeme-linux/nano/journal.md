# Journal de production — `0.2/nano`

## Plan

- **Décisions** : centrer la leçon sur `nano` pour modifier un fichier directement dans le terminal (serveur distant, configuration, messages Git) sur le fil rouge de la coopérative de karité de Kara (`config.env`, `catalogue.txt`). Expliquer clairement l'écran en 4 zones, la notation `^` = `Ctrl`, l'enregistrement (`Ctrl+O` puis `Entrée`), la sortie (`Ctrl+X`), la recherche (`Ctrl+W`), le couper/coller de ligne (`Ctrl+K`, `Ctrl+U`), et la sortie d'urgence de Vim (`Échap` puis `:q!` + `Entrée`) au cas où Git ou un autre outil l'ouvre par défaut.
- **Écarté** : les options avancées de `nano` (macros `M-:`, ancres `M-Ins`, personnalisation `.nanorc`, regex de recherche `M-R`) qui alourdiraient une leçon d'introduction.
- **Doutes** : `nano` étant un programme interactif plein écran, les captures de session `nano` dans les exemples ne peuvent pas être exécutées automatiquement par `contenu.py --executer` (commentées ou illustrées en bloc `text` daté / conforme à la documentation GNU nano 9.4 et à `nano 8.2` testé sous Git Bash le 23 décembre 2026). Les commandes non interactives (`nano --version`, `cat`, `git config`) sont vérifiées en Git Bash le 23 décembre 2026.

## Rédaction

- **Structure** : Problème (fil rouge Koffi & Aïcha à Lomé/Kara) -> Pourquoi éditer dans le terminal -> Ouvrir `nano` et les 4 zones de l'écran -> Éditeur sans mode et barre d'aide (`^` = `Ctrl`, `^G`) -> Enregistrer (`^O` + `Entrée`) et quitter (`^X`) + fichier d'urgence `.save` -> Chercher (`^W`) et couper/coller (`^K`, `^U`) -> Sortir de Vim (`Échap` puis `:q!` + `Entrée`) -> Analogie du bloc-notes et sa limite -> Schéma SVG (`assets/nano-schema.svg`) -> 3 exemples progressifs -> 2 erreurs fréquentes -> 2 mini-exercices avec solutions -> À retenir -> `<Vocabulaire>`.
- **Nouveaux termes proposés pour `docs/glossaire.md`** : `nano` (A), `buffer` (A), `Vim` (A). (`commit` est déjà dans le glossaire ou introduit en contexte Git.)

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « C'est le rôle de **nano**, un éditeur léger et accessible dès les premiers pas » | f1 |
| « lors d'un `git commit` sans message court, Git ouvre automatiquement un éditeur » | f13 |
| « Il choisit cet éditeur via la variable `GIT_EDITOR`, le réglage `core.editor`, `VISUAL` ou `EDITOR` » | f13 |
| « Tu peux aussi placer le curseur directement sur une ligne précise en ajoutant `+numero` » | f11 |
| « Une fois lancé, `nano` remplace temporairement ton invite de commande par une interface en quatre zones » | f2 |
| « La barre de titre, tout en haut, indique la version de `nano` à gauche et le nom du fichier au centre » | f3 |
| « À droite, le mot `Modified` apparaît dès que tu changes une lettre » | f3 |
| « La fenêtre d'édition, au milieu, occupe presque tout l'écran » | f2 |
| « La barre d'état, juste au-dessus du bas de l'écran, affiche les messages » | f2 |
| « Les deux lignes d'aide, tout en bas, rappellent les raccourcis clavier les plus utiles » | f4 |
| « `nano` est un éditeur sans mode (*modeless*) » | f1 |
| « Chaque lettre, chiffre ou espace que tu tapes s'écrit aussitôt dans le texte » | f1 |
| « Le symbole accent circonflexe `^` signifie toujours la touche `Ctrl` » | f5 |
| « La notation `M-` désigne quant à elle la touche `Meta` » | f5 |
| « appuie sur `Ctrl+G` (`^G`) pour ouvrir l'aide intégrée » | f6 |
| « Tu peux ensuite refermer cette aide avec `Ctrl+X` (`^X`) » | f6, f16 |
| « Pour enregistrer tes modifications sur le disque, appuie sur `Ctrl+O` (`^O`, pour *Write Out*) » | f7 |
| « Appuie sur `Entrée` pour confirmer ce nom et écrire le **buffer** sur le disque » | f7 |
| « Pour fermer l'éditeur et retrouver ton terminal, appuie sur `Ctrl+X` (`^X`) » | f16 |
| « `nano` tente de sauvegarder ton travail en cours dans un fichier d'urgence nommé `nom_du_fichier.save` » | f12 |
| « appuie sur `Ctrl+W` (*Where Is*), tape le texte recherché puis appuie sur `Entrée` » | f8 |
| « Par défaut, `nano` cherche vers l'avant, sans tenir compte de la casse » | f8 |
| « place le curseur n'importe où sur la ligne et appuie sur `Ctrl+K` » | f9 |
| « Si tu appuies plusieurs fois de suite sur `Ctrl+K` sans bouger le curseur, toutes les lignes coupées s'ajoutent » | f9 |
| « dès que tu déplaces le curseur ou tapes une autre commande, le prochain `Ctrl+K` remplace le contenu » | f9 |
| « place le curseur à l'endroit souhaité et appuie sur `Ctrl+U` pour insérer le contenu coupé » | f10 |
| « **Vim** est un éditeur modal » | f14 |
| « Il démarre en mode Normal (où les touches sont des commandes), et non en mode Insertion » | f14 |
| « Appuie une ou deux fois sur `Échap` (`Esc`) pour être sûr de revenir en mode Normal » | f14 |
| « Tape exactement `:q!` ... Appuie sur `Entrée` » | f15 |

