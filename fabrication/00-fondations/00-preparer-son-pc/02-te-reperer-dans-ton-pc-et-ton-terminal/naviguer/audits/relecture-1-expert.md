# Relecture expert 1 — 0.0/naviguer (30 novembre 2026)

Relecteur : sous-agent `relecteur-expert`. Point de départ : `audits/tableau-faits.md`, puis texte exact des pages (`pages/e2428b8ae98c9229.txt` Ubuntu, `74f6cd1e10992fa6.txt` Microsoft nommage, `205d2ccb843e8c13.txt` et `6ccc55c1237e338b.txt` Apple).

Vérifications exécutées le 30 novembre 2026 sur Windows 10 Pro 19045, Windows PowerShell 5.1.19041.6456, culture en-US :
- `cd` seul : ne bouge pas (confirmé). `cd..` : remonte (confirmé ; c'est une fonction prédéfinie : `Get-Command cd..` donne `Function`).
- `cd ~`, `cd ~/Documents`, `cd ~\Documents` : mènent au dossier personnel et à Documents (confirmé).
- `cd ..\documents\FORMATION` réussit alors que les dossiers s'appellent `Documents\formation` : **la casse ne compte pas** dans PowerShell (l'invite garde même la casse tapée : `...\documents\FORMATION`).
- `cd /` et `cd \` mènent à `C:\` (confirmé).
- Colonne `Mode` : `d-----` pour un dossier, `-a----` pour un fichier (confirmé). Alias `pwd`, `ls`, `dir`, `cd` confirmés par `Get-Alias`.
- Messages d'erreur complets : voir M2.
- `contenu.py --lecon` : 0 bloquant, 1 alerte (phrase de 22 mots, l. 41).
- Schéma rendu avec Chrome (Playwright) à 400 × 560 : voir M4.

Bilan : 0 bloquant, 5 majeurs, 9 mineurs.

## Bloquants

Aucun. Les faits sourcés disent ce que disent les citations (lignes 1 à 26 du tableau). Les trois proximités faibles (lignes 19, 24, 26) sont couvertes par f11, f27 et f13, présents dans `sources.yaml` mais non retenus par le tableau.

## Majeurs

### M1. l. 113 — « majuscule » donnée comme cause d'échec, sans condition de système

> **Cause** : ton path relatif part du mauvais dossier, ou le nom est mal écrit (majuscule, accent, nom traduit).

- Problème : même erreur que dans `terminal`. Dans PowerShell sous Windows, une majuscule mal placée ne fait pas échouer `cd` : `cd documents` marche pour `Documents`. Awa, qui pratique dans PowerShell à ce chapitre, cherchera une faute qui n'existe pas. La leçon `fichiers-dossiers` (l. 77) le dit pourtant correctement : Windows traite `NOTES` et `notes` comme le même nom ; Linux peut les distinguer.
- Preuve : exécution ci-dessus (`cd ..\documents\FORMATION` réussit) ; page Microsoft de nommage, citée dans `fichiers-dossiers`.
- Correction : « ou le nom est mal écrit (accent, nom traduit ; sous Linux et sur Mac, aussi une majuscule) ». Garder « Recopie le nom tel quel », bonne habitude partout.

### M2. l. 92-97 et l. 105 — sorties d'erreur tronquées sans le dire, préfixe faux dans l'exemple 3

> PS C:\Users\awa> cd formation
> cd : Cannot find path 'C:\Users\awa\formation' because it does not exist.

- Problème : dans Windows PowerShell 5.1, Awa verra un bloc rouge de 5 lignes (`At line:1 char:1`, `+ cd formation`, `+ ~~~~~~~~~~~~`, `CategoryInfo`, `FullyQualifiedErrorId`). La leçon n'en montre qu'une, sans annoncer la coupe, alors que la leçon `terminal` montre « le bloc complet » et a appris à Awa à le lire. Dans l'exemple 3, le message relevé commence par `Set-Location :`, pas par `cd :` : Awa a tapé `cd` et voit un autre nom. La leçon ne l'explique pas, alors que c'est l'illustration idéale de l'alias (l. 23).
- Preuve : exécution du 30 novembre 2026 (paths raccourcis) :

```text
cd : Cannot find path '…\nav\formation' because it does not exist.
At line:1 char:1
+ cd formation
+ ~~~~~~~~~~~~
    + CategoryInfo          : ObjectNotFound: (…:String) [Set-Location], ItemNotFoundException
    + FullyQualifiedErrorId : PathNotFound,Microsoft.PowerShell.Commands.SetLocationCommand

Set-Location : A positional parameter cannot be found that accepts argument 'documents'.
At line:1 char:15
…
    + FullyQualifiedErrorId : PositionalParameterNotFound,Microsoft.PowerShell.Commands.SetLocationCommand
```

- Correction : montrer le bloc complet (path remplacé), ou écrire « première ligne du bloc rouge ; les lignes suivantes, vues dans la leçon sur le terminal, ne sont pas reproduites ». Dans l'exemple 3, citer `Set-Location : A positional parameter…` et ajouter : « Le message dit `Set-Location` : c'est le vrai nom de `cd`. »

### M3. l. 57 et l. 113 — noms traduits : seul le cas Ubuntu est donné ; le cas Windows d'Awa est l'inverse

> Autre piège : sur un système en français, certains dossiers sont traduits. Sous Ubuntu, le dossier `Desktop` peut s'appeler `Bureau`.

- Problème : Awa pratique dans PowerShell sur un Windows sans doute en français. Chez elle, c'est l'inverse d'Ubuntu : l'Explorateur affiche « Téléchargements » ou « Bureau », mais le vrai nom sur le disque reste `Downloads`, `Desktop`. Si elle transpose l'exemple Ubuntu, elle tapera `cd Bureau` ou `cd Téléchargements` et échouera. Le mini-exercice 1 utilise justement `Downloads`. La leçon `fichiers-dossiers` (l. 65) donne le vrai path `...\Downloads` avec une source Microsoft (`ms-knownfolderid-en`), mais laisse un `TODO(vérifier)` sur la traduction dans l'Explorateur.
- Preuve : vrai path `C:\Users\<nom>\Downloads` sourcé dans `fichiers-dossiers`. Le mécanisme d'affichage traduit (fichier caché `desktop.ini`, clé `LocalizedResourceName`) n'est décrit que par des sources non officielles, trouvées par recherche web le 30 novembre 2026 : [WinHelpOnline](https://www.winhelponline.com/blog/shell-folder-wrong-name/), [forum Classic Shell](https://www.classicshell.net/forum/viewtopic.php?p=19413), [generation-nt](https://www.generation-nt.com/reponses/dossier-par-defaut-entraide-40976.html). À confirmer par un relevé sur un Windows en français.
- Correction : ajouter une phrase Windows, sourcée par un relevé : « Sous Windows en français, c'est l'inverse : l'Explorateur affiche Téléchargements, mais le vrai nom est `Downloads` (leçon sur les fichiers). » Sinon `TODO(vérifier)`. Le conseil « lance `ls` et recopie le nom exact » reste la bonne réponse.

### M4. `assets/naviguer-schema.svg` — tracés qui coupent des textes et une boîte

- Problème : au rendu (400 × 560), la flèche pointillée violette `cd ~` traverse la boîte `Downloads` (sur le « s ») et barre le mot « toi » de l'étiquette « (retour chez toi) ». La flèche `cd Documents` touche la fin de l'étiquette « cd Documents » ; la flèche `cd formation` touche le « n » de « formation ». « (le parent) » finit presque contre « (retour ». Le bas de l'image (y 476 à 560) est vide. Sur un téléphone de 360 px, le schéma est réduit et ces chevauchements gênent la lecture.
- Preuve : rendu Chrome. Calcul de la courbe `M190 448 C 380 448, 380 60, 336 52` : à t = 0,5, point (351, 253), dans la boîte Downloads (x 230-380, y 200-256) ; à t = 0,3, point (313, 364), sur le texte « chez toi) » (x 250-336, y 370).
- Correction : faire passer la courbe `cd ~` à droite de `Downloads` (élargir le `viewBox`, ou déplacer `Downloads`), mettre les étiquettes `cd Documents` et `cd formation` à gauche des flèches (`text-anchor="end"`), réduire la hauteur du `viewBox` à environ 490. Aligner aussi l'étiquette et le texte alternatif : le schéma dit « (retour chez toi) », l'alt dit « (retour au dossier personnel) ».

### M5. l. 138-149 (mini-exercice 2) — cas sans verdict : Documents redirigé vers OneDrive

> `pwd` doit afficher ton dossier Documents. `ls` montre ce qu'il contient

- Problème : si la sauvegarde des dossiers par OneDrive est active (fréquent sur un PC acheté déjà installé), Windows déplace Documents dans le dossier OneDrive. `cd ~\Documents` peut alors mener à un dossier vide, et Awa ne retrouve pas ses fichiers. La leçon `pc-pas-pret` conseille de ne pas activer cette sauvegarde, mais n'aide pas celle qui l'a déjà. Aucun verdict ici.
- Preuve : Microsoft décrit le déplacement des dossiers connus (Bureau, Documents, Images) vers OneDrive : [Redirect and move Windows known folders to OneDrive](https://learn.microsoft.com/sharepoint/redirect-known-folders), consulté le 30 novembre 2026. Path exact du dossier redirigé non vérifié.
- Correction : une phrase dans l'encadré `<Erreur>` ou dans la solution : « Si ton dossier Documents est vide alors que l'Explorateur montre des fichiers, il est peut-être dans OneDrive : regarde son path dans la barre d'adresse de l'Explorateur. » `TODO(vérifier)` pour le path, ou relevé.

## Mineurs

1. **l. 5** — « Elles viennent de Linux » : non sourcé et inexact. Ces commandes viennent d'Unix, et `cd` existait déjà sous DOS (la source Ubuntu le rappelle : « unlike in DOS »). Correction : « Ce sont les commandes de Linux et du Mac, et PowerShell les accepte aussi, comme alias. »
2. **l. 29** — « Aller au sommet » : seul Linux est donné, alors qu'Awa pratique dans PowerShell. Relevé du 30 novembre 2026 : `cd \` et `cd /` mènent à `C:\`, la racine du disque en cours. Ajouter : « Dans PowerShell, `cd \` mène à `C:\` (relevé…). »
3. **l. 55** — « il faut l'échapper » : jargon non défini pour une débutante. La source le définit (« escaping is a computing term… »). Correction : « il faut l'échapper, c'est-à-dire dire au shell de la traiter comme une lettre ordinaire, par exemple… », ou retirer le mot.
4. **l. 55 / `sources.yaml` f15** — la citation de f15 ne mentionne pas les guillemets ; c'est plus loin dans la page (`pages/e2428b8ae98c9229.txt`, l. 687 : « the need to escape them with quote marks or backslashes »). Compléter la citation de f15 ou ajouter un fait.
5. **l. 41** — « Un path qui commence par `~` part toujours de ton dossier personnel : il marche lui aussi de partout » : sans renvoi, alors que la source le dit (Ubuntu, l. 493 : « one other handy shortcut which works as an absolute path »). Ajouter `[^ubuntu-ligne-commande-doc]`. Écart avec le glossaire, qui range `~` dans les paths absolus : la leçon est plus prudente, acceptable, mais à harmoniser.
6. **l. 41** — phrase de 22 mots (alerte `contenu.py`). La couper : « Sous Windows, un path peut commencer par une lettre de disque suivie de `:\`, comme `C:\`. Il ne dépend alors pas du dossier actif. »
7. **l. 19** — « Ubuntu donne seulement les noms » : non sourcé, non relevé. Ajouter un relevé ou retirer. La phrase sur Apple (« donne justement `ls` comme exemple ») n'apprend rien à Awa : remplissage léger.
8. **l. 27 et l. 86** — « dossier parent » employé sans définition explicite (ni ici ni dans `fichiers-dossiers`) ; dans le tableau de `ls`, le `a` de `-a----` n'est pas expliqué alors qu'Awa le voit sur chaque fichier. Ajouter : « le dossier parent, celui qui contient le dossier où tu es » ; « le `a` des fichiers ne te concerne pas pour l'instant ». Le fichier `budget-mars.csv` de 3 octets paraît artificiel : prendre une taille vraisemblable ou ne pas commenter la taille.
9. **l. 3 / exemple 1** — le problème d'ouverture (atteindre `notes.py`) n'est jamais conclu : l'exemple entre dans `formation` sans y lancer `ls` pour montrer `notes.py`. Ajouter ce `ls` (sortie relevée) pour fermer la boucle. Par ailleurs, la date et l'heure de `ls` s'afficheront autrement sur un Windows en français (format jour/mois, 24 h) : une demi-phrase suffit, avec `TODO(vérifier)` si non relevé (doute déjà noté dans le journal).

## Points vérifiés et justes

- Alias `pwd` → `Get-Location`, `ls` et `dir` → `Get-ChildItem`, `cd` → `Set-Location` (sources Microsoft, `Get-Alias`).
- `cd` seul ne bouge pas dans PowerShell 5.1 ; `cd..` accepté ; `cd ~`, `cd ~/Documents`, `cd ~\Documents` (exécution).
- Message `Cannot find path '…' because it does not exist.` et calcul « dossier de travail + ce que tu tapes » : conformes à l'exécution. La section « Comment le shell trouve le dossier » est bien annoncée comme déduction.
- `cd..` interdit sous Linux, `cd ../..`, `~`, `/` absolu, `No such file or directory`, `mkdir another folder`, `Bureau` : conformes à la page Ubuntu.
- Mac : `..`, `~`, `~/Documents`, espaces entre guillemets : conformes aux pages Apple ; la leçon n'affirme rien de non lu sur `cd` et `pwd` au Mac.
- Glossaire : `dossier de travail` (B, anglais entre parenthèses), `alias` (B), `path relatif/absolu` (A) correctement introduits.
- Sécurité : aucune commande destructrice ; l'avertissement « supprimer dans le mauvais dossier » est sourcé. Licences : paraphrases courtes (Ubuntu CC BY-SA 3.0 ; Apple sans recopie).
- Mini-exercice 1 : réponse unique et juste.

## Faits non vérifiés

- Messages d'erreur, en-têtes de `ls` (`Directory:`, `Mode`, `LastWriteTime`) et format de date dans un Windows PowerShell 5.1 en français (pas de Windows en français disponible).
- Affichage traduit des dossiers spéciaux (Téléchargements pour `Downloads`) dans l'Explorateur d'un Windows en français : sources non officielles seulement.
- Path exact du dossier Documents redirigé par OneDrive.
- Comportement de `cd` seul dans le zsh du Mac (non affirmé par la leçon).
