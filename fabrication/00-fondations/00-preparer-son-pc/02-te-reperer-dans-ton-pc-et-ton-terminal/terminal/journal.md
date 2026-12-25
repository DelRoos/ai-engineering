# Journal — 0.0/terminal (Claude, 30 novembre 2026)

## Recherche et extraction — 2026-11-30

### Décisions
- Microsoft Learn (fr) : démarrer Windows PowerShell, aperçu de PowerShell, about_Prompts, whoami. Apple (fr) : ouvrir ou quitter Terminal. Documentation Ubuntu (version actuelle du tutoriel « command line for beginners »).
- Message d'erreur français de PowerShell : Le Crabe Info (blog-expert), seule page lue qui le reproduit mot pour mot. Message Linux : Red Hat (blog-expert).
- Sorties relevées le 30 novembre 2026 sur le PC de rédaction (Windows 10, PowerShell 5.1, en anglais) : `whoami` (format `nompc\utilisateur`), message anglais pour `whoamy`, invite `PS C:\…>`, dossier de départ du raccourci du menu Démarrer (`%HOMEDRIVE%%HOMEPATH%`).

### Écarté
- Forums Apple et EaseUS pour « zsh: command not found » : forums ou fermes de contenu. La leçon ne donne pas le message exact sur Mac.
- `whoami` sur Mac : aucune page lue ne le documente ; la leçon fait lire le nom dans l'invite (Apple, f7, f8).

### Doutes
- Le message français est cité pour `wmic` et adapté à `whoamy` : la leçon le dit (« ici adapté »).
- Le nom du PC dans la sortie relevée est remplacé (`desktop-k4p2r7q`) : annoncé dans la leçon.

## Plan — 2026-11-30

### Décisions
- Un sujet : le tour de parole du terminal (invite, commande + Entrée, recherche du programme, sortie ou erreur, nouvelle invite).
- Analogie du guichet de mobile money, avec sa limite (le shell ne devine pas).
- Homonymes traités : « interpréteur » (Python / shell) et *prompt* (shell / LLM du module 3).
- Règle de la formation : jamais PowerShell en administrateur ; PowerShell et non « Invite de commandes ».

### Écarté
- Copier-coller, historique, `Ctrl+C`, `clear` : leçon `terminal-bases`. `pwd`, `ls`, `cd` : leçon `naviguer`.

### Doutes
- aucun.

## Rédaction — 2026-11-30

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Sur Mac, chaque fenêtre de Terminal fait tourner un shell » | f6 |
| « PowerShell contient lui aussi un shell, et un langage » | f3 |
| « Le shell cherche un programme de ce nom… Sinon, il te le dit » | f21 |
| « ouvre le menu Démarrer, tape Windows PowerShell » | f1 |
| « Le menu propose aussi Exécuter en tant qu'administrateur » | f2 ; « n'utilise pas cette option » : règle de la formation |
| « Mac : icône de Spotlight… Terminal » ; « /Applications/Utilitaires » | f9, f10 |
| « Linux : Ctrl+Alt+T » | f12 |
| « Invite de commandes… accepte aussi des commandes » | f20 |
| « l'ordinateur est prêt à recevoir une commande… l'invite (prompt) » | f14 |
| « PS C:\> » | f4 |
| « Le raccourci… s'ouvre dans ton dossier personnel » | relevé du 30 novembre 2026 (raccourci `%HOMEDRIVE%%HOMEPATH%`) |
| « Mac : nom d'utilisateur, ordinateur, dossier, symbole » ; « michael@MacBook-Pro ~ % » | f7, f8 |
| « Ubuntu : nom d'utilisateur, ordinateur, dossier ; ~ » | f17 |
| « Clique d'abord dans la fenêtre » ; « puis Entrée » | f13 |
| « Sous Linux, il regarde dans une liste de dossiers » | f21 |
| « La sortie… s'affiche en général… nouvelle invite » ; « Si l'invite revient aussitôt… » | f15 |
| « whoami… rappelle ton nom d'utilisateur » | f18 |
| « Sous Windows… le domaine et le nom d'utilisateur » | f5 |
| « Sous Linux, PWD au lieu de pwd… » | f16 |
| Sortie `whoami` PowerShell | relevé du 30 novembre 2026, noms remplacés (annoncé) |
| Échange `whoami` sous Ubuntu | f18 (exemple de la documentation) |
| Message « Le terme «whoamy» n'est pas reconnu… » | f19 (adapté de `wmic`, annoncé) |
| « The term 'whoamy' is not recognized » | relevé du 30 novembre 2026 |
| « Sous Linux, Command not found » | f21 |
| « Soit le nom est mal écrit, soit le programme n'existe pas » | f19 (message et cas de `wmic` retiré) |
| « sur Mac, tape exit puis Entrée » | f11 |

## Corrections après la relecture 1 (expert) — 2026-11-30

1 bloquant, 3 majeurs, 12 mineurs (`audits/relecture-1-expert.md`).

- Bloquant appliqué : la casse. PowerShell accepte `WHOAMI` (relevé) ; seule la règle Linux (f16) est donnée comme règle ; l'habitude des minuscules est justifiée par le chapitre 3.
- Majeurs appliqués : « command not found » au lieu de « Command not found » cité comme contenu exact ; bloc d'erreur PowerShell complet relevé (7 lignes) et lecture guidée (premières lignes utiles, vagues sous le mot fautif) ; « souvent, pas toujours » pour le nom du dossier personnel.
- Mineurs appliqués : exemple Ubuntu depuis `/etc` (fidèle à la page) ; « dossiers qui rangent les programmes » ; casse et domaine définis ; « étape 3 » au lieu de « module 3 » (aussi dans le glossaire, entrée `invite`) ; « dans ce chapitre » ; « Invite de commandes » distinguée de l'invite ; lanceur Ubuntu (bouton des activités) ; solution du mini-exercice 2 pour Mac et Windows en anglais ; puce d'« À retenir ».
- Non appliqué : repérer une fenêtre ouverte en administrateur (titre « Administrateur : ») et entrées ISE / (x86) : aucune page lue ; message exact d'Ubuntu (`Command '…' not found, did you mean`) et de zsh : non relevés, la leçon reste au niveau « erreur de type command not found ».
