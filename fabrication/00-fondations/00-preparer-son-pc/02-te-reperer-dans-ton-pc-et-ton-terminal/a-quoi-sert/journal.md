# Journal — 0.0/a-quoi-sert (Claude, 30 novembre 2026)

## Recherche et extraction — 2026-11-30

### Décisions
- Sources officielles : tutoriel Python (fr), Pro Git (fr), page d'accueil de Git, docs VS Code (pourquoi VS Code, FAQ, terminal), Microsoft Learn WSL (fr), tutoriel Ubuntu sur la ligne de commande.
- La page de l'interpréteur Python était déjà en cache depuis le 26 novembre : date de consultation 2026-11-26.
- FAQ VS Code : gratuit (f20) et fonctions d'IA masquables (f31), pour appuyer la règle « pas d'assistant IA à l'étape 0 ».

### Écarté
- Les tailles de téléchargement : elles relèvent du chapitre 3.
- L'affirmation « les outils du développeur sont écrits d'abord pour Linux » : aucune page lue ne la prouve ; retirée. La raison donnée pour WSL est une règle de la formation (mêmes commandes pour tous) et f23.

### Doutes
- Le tutoriel Ubuntu indique qu'il est remplacé par une version dans la documentation Ubuntu ; le texte cité reste en ligne. À remplacer si l'expert le demande.

## Plan — 2026-11-30

### Décisions
- Un sujet : le rôle de chaque outil dans le cycle d'un exercice (écrire, commander, exécuter, garder la version), avec WSL comme cadre sous Windows.
- Analogie de l'atelier de couture à Dakar, avec sa limite (le terminal est aussi dans VS Code).
- Termes nouveaux : éditeur de code, gestion de version (B) ; interpréteur déjà au glossaire (0.1).

### Écarté
- Expliquer `print` et les variables en détail : module 0.1. L'exemple 1 montre seulement le rôle de l'interpréteur.

### Doutes
- aucun.

## Rédaction — 2026-11-30

### Décisions
- PowerShell au chapitre 2 (décision du mainteneur) annoncé dans la section WSL.
- Le code de l'exemple 1 et du mini-exercice 2 est exécuté par `contenu.py --executer` (sortie vérifiée).

### Écarté
- Une phrase disant que les commandes de base marchent aussi dans PowerShell : non prouvée ici ; renvoyée à la leçon `naviguer`.

### Doutes
- aucun.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Il gère des centaines de langages… colore… parenthèse… décale » | f17 |
| « On peut aussi lui ajouter des extensions » | f19 |
| « Il est gratuit, pour un usage privé comme professionnel » | f20 |
| « VS Code contient aussi des fonctions d'IA, qu'on peut masquer » | f31 |
| « pendant l'étape 0, tu ne les utilises pas » | règle de la formation (AGENTS.md § 6) |
| « Le terminal est une interface texte… ligne de commande, console, shell, prompt » | f27 |
| « le texte consomme très peu de ressources… encore autant » | f30, f29 |
| « Pour suivre des instructions trouvées en ligne… indispensable » | f28 |
| « VS Code en contient un, intégré… git » | f21 |
| « Python est un langage puissant et facile à apprendre » | f1 |
| « Quand tu lui donnes un nom de fichier… mode interactif » | f6 |
| « Python est dit interprété… pas d'étape de compilation » | f4 |
| « Python marche sous Windows, macOS et Unix » | f5 |
| « Son interpréteur est disponible librement sur python.org » | f2 |
| « remplacer un mot dans des centaines de fichiers… photos » | f3 |
| « analyser des données, puis construire des modèles d'IA » | règle de la formation (programme) |
| « on recopie souvent ses fichiers dans un autre dossier… date » | f11 |
| « Un système de gestion de version enregistre l'évolution… » | f8 |
| « ramener un fichier, ou tout le projet… ce qui a changé, et quand » | f9 |
| « Si tu te trompes… en général revenir facilement à un état stable » | f10 |
| « Git… libre et open source » | f15 |
| « Git en prend une photo complète, un instantané » | f14 |
| « La plupart de ses opérations n'ont besoin que des fichiers de ton PC » | f12 |
| « Hors connexion, il reste très peu de choses… » | f13 |
| « VS Code sait parler à Git » | f18 |
| « Le WSL… fonctionnalité de Windows… sans machine virtuelle… » | f22 |
| « conçu pour les développeurs qui veulent… en même temps » | f23 |
| « tu installes une distribution Linux, comme Ubuntu » | f24 |
| « Python y tourne, comme les outils en ligne de commande » | f25 |
| « sous Windows, tu travailleras dans Ubuntu… mêmes commandes » | règle de la formation |
| « En attendant WSL, PowerShell » | décision du mainteneur (30 novembre 2026) |
| « tous ces outils sont gratuits. WSL fait partie de Windows » | f2, f15, f20, f22 (déduction) |
| « C'est l'interpréteur Python qui exécute un fichier » (encadré Erreur) | f6 |

## Corrections après la relecture 1 (expert) — 2026-11-30

0 bloquant, 6 majeurs, 11 mineurs (`audits/relecture-1-expert.md`).

- Appliqué (majeurs) : Git ne garde une version que sur demande (*commit*, module 0.2), distinct de l'enregistrement du fichier ; homonyme « extension » (module VS Code / extension de fichier) signalé ; *shell* et *prompt* retirés des synonymes ; « peut devenir indispensable » + règle de la formation sur les commandes collées ; schéma refait (le cadre WSL n'englobe plus VS Code, « dès le chapitre 3 ») ; mini-exercice 2 sur papier ou dans le Bloc-notes, exemple 3 au chapitre 3.
- Appliqué (mineurs) : WSL 2 et sa machine virtuelle légère (f32) ; mini-exercice 1, item 5 sans ambiguïté ; compilation, Unix (f33), open source et distribution définis ; « photo de l'état du projet » ; renvoi pour PowerShell (f34) ; renforcements adoucis ; exemple 2 (jeudi / mardi) ; glossaire : interpréteur au module 0.0.
- Non appliqué : remplacer le tutoriel Ubuntu par sa nouvelle version (elle a perdu le passage sur l'histoire du texte, f29, f30, f33) ; il reste en ligne.
- Longueur : 1 999 mots, à la limite ; ne plus rien ajouter sans retirer.
