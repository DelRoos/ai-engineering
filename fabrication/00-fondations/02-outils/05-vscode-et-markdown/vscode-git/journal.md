# Journal de production — `0.2/vscode-git`

## Plan

- **Décisions** : centrer la leçon sur l'utilisation quotidienne de Git via la vue **Source Control** (`Ctrl+Shift+G`) de VS Code sur le fil rouge de Koffi et Aïcha (site de la coopérative de karité de Kara). Couvrir exactement les notions demandées : vue Source Control, badges `M` (modifié) et `U` (non suivi, plus mention rapide de `D`), vue `diff` côte à côte, mettre en attente (`Stage Changes` `+` et retour avec `-`), annuler une modification (`Discard Changes` avec mise en garde), rédiger un message de commit. Rappeler explicitement dès le début et à la fin que VS Code lance `git` en coulisses sur le même dépôt que le terminal, et que les concepts Git complets arrivent aux chapitres 6 à 9.
- **Écarté** : les fonctionnalités avancées de VS Code Source Control (staging partiel ligne par ligne, branches, stash, rebase, `git revert`, publication GitHub) qui relèvent des chapitres 6 à 9, ainsi que toute mention d'assistant de code IA (interdit à l'étape 0 par `AGENTS.md` § 6).
- **Doutes** : aucun bloc Python dans cette leçon ; les commandes `git --version`, `git status -s` et `git diff` de l'exemple 1 ont été exécutées sur un dépôt temporaire réel le 23 décembre 2026.

## Rédaction

- **Structure** : Problème (fil rouge Koffi & Aïcha à Lomé/Kara) -> VS Code pilote `git` en coulisses (et rappel chapitres 6–9) -> Vue Source Control (`Ctrl+Shift+G`), `Changes` / `Staged Changes` et badges `M`, `U`, `D` -> Vue `diff` côte à côte et marge de l'éditeur -> Mise en attente (`+` / `-`) -> Annuler avec `Discard Changes` (`<Attention>`) -> Message de commit et validation -> Analogie du colis de karité à Kara -> Schéma SVG (`assets/vscode-git-schema.svg`) -> 3 exemples progressifs -> 2 erreurs fréquentes -> 2 mini-exercices avec solutions -> À retenir -> `<Vocabulaire>`.
- **Nouveaux termes proposés pour `docs/glossaire.md`** : `Source Control` (A), `staging area` (A), `untracked` (A). (Note : `badge`, `commit`, `dépôt`, `diff` sont déjà dans le glossaire ou courants, `badge` mérite vérification).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « VS Code intègre la gestion de version avec **Git** sans quitter l'éditeur » | f1 |
| « Il lance simplement le programme `git` déjà installé sur ton ordinateur » | f3 |
| « L'éditeur et le terminal utilisent le même **dépôt** (*repository*) » | f2 |
| « Aucun import ni synchronisation n'est nécessaire entre les deux » | f2 |
| « Si ton dossier n'a pas encore de dépôt, VS Code propose un bouton **Initialize Repository** » | f20 |
| « D'abord, `git` doit être installé et accessible dans le terminal » | f3 |
| « Ensuite, tu dois configurer ton nom (`user.name`) et ton adresse (`user.email`) » | f4 |
| « Appuie sur `Ctrl+Shift+G` sous Windows et Linux pour ouvrir le panneau Git » | f6 |
| « Son icône affiche un **badge** numérique avec le nombre de fichiers modifiés » | f9 |
| « **Changes** liste les fichiers modifiés, ajoutés ou supprimés qui ne sont pas prêts pour le commit » | f7 |
| « **Staged Changes** liste les fichiers sélectionnés pour le prochain **commit** » | f6 |
| « Sauvegarder (`Ctrl+S`), mettre en attente et commiter sont trois actions distinctes » | f5 |
| « `M` (*modified*) : ce fichier suivi a été modifié depuis le dernier commit ou la mise en attente » | f8 |
| « `U` (*untracked*, **non suivi**) : ce nouveau fichier n'a encore jamais été enregistré dans Git » | f8 |
| « `D` (*deleted*) : ce fichier suivi a été supprimé du dossier » | f8 |
| « Dans Source Control, clique sur un fichier pour ouvrir l'éditeur de **diff** » | f14 |
| « L'ancienne version s'affiche à gauche, et ta nouvelle version à droite » | f13 |
| « Dans l'éditeur normal, la marge près des numéros de ligne te renseigne aussi » | f15 |
| « Survole le fichier dans `Changes` et clique sur `+` (*Stage Changes*) » | f11 |
| « Survole-le dans `Staged Changes` et clique sur `-` (*Unstage Changes*) » | f12 |
| « Fais un clic droit sur le fichier dans `Changes`, choisis `Discard Changes` et confirme » | f16 |
| « `Discard Changes` supprime définitivement tes modifications non enregistrées » | f17 |
| « Saisis ensuite ton **message de commit** dans le champ tout en haut de Source Control » | f18 |
| « Un bon message explique ce qui change et pourquoi » | f19 |
| « Cliquez enfin sur **Commit** » | f18 |
| « Dans VS Code, un fichier mis dans `Staged Changes` reste modifiable dans l'éditeur » | f10 |
