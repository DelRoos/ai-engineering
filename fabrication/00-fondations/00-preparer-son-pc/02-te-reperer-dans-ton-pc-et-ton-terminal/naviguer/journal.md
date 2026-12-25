# Journal — 0.0/naviguer (Claude, 30 novembre 2026)

## Recherche et extraction — 2026-11-30

### Décisions
- Linux : documentation Ubuntu (tutoriel « command line for beginners », version actuelle) : pwd, cd, .., cd seul, racine, relatif/absolu, ~, espaces, Bureau.
- PowerShell 5.1 : pages Microsoft Learn (fr) de Set-Location, Get-Location, Get-ChildItem pour les alias cd, pwd, ls.
- Mac : deux pages Apple (fr) : `ls` en exemple ; `..`, `~/Documents`, espaces entre guillemets. Aucune page Apple lue ne documente `cd` ni `pwd` : la leçon ne l'affirme pas pour le Mac.
- Relevés du 30 novembre 2026 (Windows 10, PowerShell 5.1, en anglais), dans un dossier de test : sortie de `pwd` et `ls`, `cd ..`, `cd..`, `cd` seul (ne bouge pas), `cd ~`, `cd ~/Documents`, `cd ~\Documents`, erreurs « Cannot find path » et « A positional parameter… », `cd "Mes documents"`. Les paths sont remplacés par ceux d'Awa (annoncé).

### Écarté
- Sites tiers (iBoysoft, Geekflare, TechRepublic) pour les commandes Mac.

### Doutes
- En-têtes de `ls` et messages d'erreur dans un Windows en français : non relevés (PC en anglais) ; la leçon annonce « Windows en anglais ».

## Plan et rédaction — 2026-11-30

### Décisions
- Un sujet : se situer et se déplacer (pwd, ls, cd) ; le calcul du path par le shell (déduction des règles sources, annoncée comme telle).
- Piège propre à PowerShell 5.1 : `cd` seul ne ramène pas chez soi ; d'où la règle `cd ~` partout.
- Règle de la formation rappelée : pas d'espaces dans les noms.
- Ajout d'une section « Comment le shell trouve le dossier » : la première version faisait 1 167 mots (contrôle bloquant) et le mécanisme manquait.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Quand tu nommes un fichier sans dire où… cherche dans ce dossier » | f2 |
| « Supprimer des fichiers dans le mauvais dossier… désastreux » | f3 |
| « pwd signifie print working directory » | f1 |
| « pwd est un alias de Get-Location… renvoie le dossier actuel » | f19, f20 |
| « ls, pour list » | f17 |
| « ls est un alias de Get-ChildItem, tout comme dir » | f21 |
| « Sur Mac, Apple donne ls comme exemple » | f24 |
| « cd signifie change directory » | f4 |
| « cd est un alias de Set-Location » | f18 |
| « cd .. … l'espace est obligatoire… cd.. ne marche pas » | f7 |
| « PowerShell accepte cd.. » | relevé du 30 novembre 2026 |
| « cd ../.. » | f9 |
| « Le tilde… en partant de mon dossier personnel » | f14 |
| « Dans PowerShell aussi, cd ~ ramène au dossier personnel » | relevé du 30 novembre 2026 |
| « cd / mène à la racine » | f6 |
| « Sur Mac… .. parent, ~ dossier de départ, ~/Documents » | f25, f26 |
| « Sous Linux, cd tout seul te ramène au dossier personnel » | f8 |
| « Dans Windows PowerShell 5.1, cd tout seul ne te déplace pas » | relevé du 30 novembre 2026 |
| « path relatif… dépend du dossier où elle est » | f10 |
| « No such file or directory » | f11 |
| « tout path qui commence par / est absolu » | f12 |
| « un path qui commence par C:\ ne dépend pas du dossier actif » | f22 |
| Section « Comment le shell trouve le dossier » | déduction de f10, f12, f14, f23, illustrée par le relevé de l'exemple 2 |
| « mkdir another folder crée deux dossiers… guillemets » | f15 |
| « Apple donne le même conseil sur Mac » | f27 |
| « Les habitués… lettres, chiffres, tirets » | f16 |
| « Desktop peut s'appeler Bureau » | f13 |
| Sorties des exemples 1 à 3 | relevés du 30 novembre 2026 (paths remplacés) |

## Corrections après la relecture 1 (expert) — 2026-11-30

0 bloquant, 5 majeurs, 9 mineurs (`audits/relecture-1-expert.md`).

- Majeurs appliqués : la casse n'est plus donnée comme cause d'échec sous Windows (seulement sous Linux) ; blocs d'erreur PowerShell complets (relevés ; position adaptée à une commande tapée seule, annoncé) et lecture de la première ligne ; `Set-Location :` montré comme vrai nom derrière `cd` ; noms traduits sous Windows (`Downloads`) avec `TODO(vérifier)` sur l'affichage de l'Explorateur en français ; schéma redessiné (flèche `cd ~` par la gauche, étiquettes dégagées, légende alignée sur le texte alternatif) ; cas OneDrive (f29) : Documents vide dans le terminal → `ls ~`.
- Mineurs appliqués : « des commandes de Linux » ; `cd \` → `C:\` (relevé) ; « échapper » défini ; guillemets prouvés (f15, f28) ; renvoi sur `~` ; « dossier parent » défini ; `ls` d'Ubuntu sourcé (f30) ; colonne `Length` au lieu de la taille artificielle ; le problème de départ est conclu (Awa voit `notes.py`) ; date et titres possiblement différents en français.
- Reste : `TODO(vérifier)` sur l'affichage des noms traduits dans l'Explorateur d'un Windows en français (même question que la leçon `fichiers-dossiers`).
