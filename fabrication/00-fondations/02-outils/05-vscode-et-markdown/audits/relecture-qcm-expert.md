# Relecture expert (étape 8) : QCM des chapitres 5 et 6 (module 0.2)

Relu le 27 décembre 2026. Aucun fichier du dépôt modifié.

**Fichiers relus**
- 00-fondations/02-outils/qcm/05-vscode-et-markdown.yaml (q055 à q069)
- 00-fondations/02-outils/qcm/06-git-sur-ton-pc.yaml (q070 à q085)

**Contrôles faits**
- `outils/qcm.py … --valider` : RÉUSSI pour les deux, 0 bloquant, 0 alerte.
- Git 2.54.0 (macOS), dépôts temporaires neufs, identité de test, `GIT_CONFIG_GLOBAL=/dev/null`.
- Markdown : API de rendu de GitHub (`api.github.com/markdown`) et markdown-it 15.2.1.
- VS Code : pages officielles gardées dans `fabrication/pages/`.

**Bilan**

| QCM | Bloquants | Majeurs | Mineurs |
| --- | --- | --- | --- |
| Chapitre 5 | 1 | 5 | 8 |
| Chapitre 6 | 1 | 4 | 11 |

Les textes proposés sont en clair : dans le YAML, double les `\` et échappe les `"`.

---

# QCM 5 : VS Code et Markdown

## Bloquant

**[bloquant] q067 (l. 277) : la bonne réponse est fausse.**
- **Preuve** : j'ai envoyé `Voici les tarifs :` suivi directement du tableau, sans ligne vide. GitHub (modes `markdown` et `gfm`) et markdown-it 15.2.1 rendent `<p>Voici les tarifs :</p>` puis un vrai `<table>`. Un séparateur d'un seul tiret (`| - | - |`) donne aussi un tableau. L'explication « indispensables » est donc fausse deux fois.
- **Origine** : la documentation de GitHub dit « Vous devez ajouter une ligne vide » et « au moins trois traits d'union ». C'est une consigne de sa doc, pas le comportement observé. Sans ligne séparateur, en revanche, le texte reste brut dans les deux moteurs.
- **À écrire** :
  - Énoncé : « Dans `README.md`, Koffi écrit la ligne `| Produit | Prix |`, puis juste dessous `| Beurre | 2 500 |`. Il a laissé une ligne vide avant. Que voit-on sur GitHub ? »
  - a : « Un tableau dont la première ligne sert d'en-tête, en gras ». « Faux. Sans ligne séparateur, GitHub ne reconnaît pas d'en-tête, donc pas de tableau. »
  - b : « Un tableau sans en-tête, avec deux lignes de même style ». « Faux. Un tableau GFM a toujours un en-tête, suivi d'une ligne de tirets. »
  - c (juste) : « Du texte ordinaire, avec les barres `|` visibles ». « Juste. Il manque la ligne `| --- | --- |` sous l'en-tête. Sans elle, ces lignes forment un simple paragraphe. »
  - d : « Une seule colonne, car les tirets séparent les colonnes ». « Faux. Ce sont les barres `|` qui séparent les colonnes. Les tirets marquent l'en-tête. »
- **La leçon contient la même erreur** : `cours/05-vscode-et-markdown.mdx`, l. 1020, 1052, 1054, 1152, 1197, 1245, 1296 et 1298.
  - Cause à écrire (l. 1152 et 1296) : « Il manque la ligne séparateur (`| --- | --- |`) sous l'en-tête, ou elle n'a pas le même nombre de colonnes. » Je n'ai exécuté que le premier cas.
  - Garder la ligne vide et les trois tirets comme conseil de la documentation GitHub.
  - L'exercice 21 est aussi touché : `ENONCE.md` l. 19 et 31. Il peut garder la ligne vide comme règle de style, mais pas dire que le tableau casse sans elle.

## Majeurs

**[majeur] q058 (l. 79) : mécanisme faux dans la situation décrite.**
- **Preuve** : l'énoncé dit que la fenêtre affiche `WSL: Ubuntu`. Page « Developing in WSL » : « Local extensions that actually need to run remotely will appear dimmed and disabled ». L'extension ne « tourne » donc pas côté Windows et n'y cherche pas de Python : elle est désactivée. « La plus fréquente » n'est pas sourcé non plus.
- **À écrire** :
  - Fin d'énoncé : « Pourtant, l'extension Python est grisée dans la vue Extensions, sous *Local - Installed*. Pourquoi ? »
  - b : « Elle est installée côté Windows, mais pas encore dans WSL ». « Juste. Dans une fenêtre WSL, l'extension Python doit être installée dans Ubuntu. Un bouton te propose de l'y installer. »
  - c, explication : « Faux. Un pack installe plusieurs modules d'un coup. Ici, il suffit d'installer l'extension Python dans WSL. »

**[majeur] q057 a (l. 57) : explication fausse.**
- « `Ctrl+P` ne cherche que des fichiers du projet, pas des commandes d'interface » est faux : Quick Open accepte aussi des préfixes, par exemple `>` pour les commandes. Le vocabulaire du chapitre dit d'ailleurs « un fichier ou un symbole ». Le préfixe `>` vient de ma connaissance de VS Code ; je n'ai pas pu l'exécuter.
- **À écrire** : « Faux. `Ctrl+P` cherche ici un fichier nommé `terminal.sh`. Pour lancer une action de VS Code, ouvre la Command Palette. »

**[majeur] q063 a (l. 189) : explication fausse.**
- « supprime les modifications non enregistrées sur le disque » : c'est l'inverse, ces modifications sont déjà sur le disque.
- **Preuve** : page « Staging and committing changes » : « Discard removes uncommitted work », « Right-click a file in Changes », « Staged changes are preserved ».
- **À écrire** : « Faux. `Discard Changes` agit sur un fichier de `Changes`. Il efface les modifications qui ne sont ni en attente ni dans un commit. »

**[majeur] q056, q062, q064, q065 : scénarios copiés des leçons** (règle « Scénario copié » de `qcm.md`).

Origines : q056 = mini-exercice vscode-2, étape 1 ; q062 = exemple 3 et mini-exercice vscode-git-1 ; q064 = encadré Erreur, mêmes chaînes `#Présentation` et `-Beurre brut` ; q065 = exemple 3 et mini-exercice markdown-2.

Remplacements, avec des faits des leçons :
- **q056** : « Koffi a deux groupes ouverts : `tarifs.py` à gauche, `README.md` à droite. Le curseur est dans `README.md`. Il tape `Ctrl+P`, `catalogue.md`, puis Entrée. Où s'ouvre le fichier ? »
  - Juste : « À droite, dans le groupe actif ».
  - Faux : « À gauche, dans le premier groupe » ; « Dans un troisième groupe, à côté » (ce serait `Ctrl+Entrée`) ; « Dans une nouvelle fenêtre ».
- **q062** : « `README.md` est à la fois dans `Staged Changes` et dans `Changes`. Koffi clique sur celui de `Changes`. Que compare le diff ? »
  - Juste : « La version en attente avec le fichier sur le disque ».
  - Faux : « Le dernier commit avec la version en attente » (c'est l'autre liste) ; « Le dernier commit avec le fichier sur le disque » ; « Les deux derniers commits ».
- **q064** : « Aïcha écrit `##Tarifs`, une ligne vide, puis `- Savon`. Que montre l'aperçu ? » (rendu vérifié)
  - Juste : « `##Tarifs` tel quel, puis une puce « Savon » ».
  - Faux : « Un titre, puis une puce » ; « Un titre, puis `- Savon` tel quel » ; « Les deux lignes telles quelles ».
- **q065** : montrer trois lignes : `Lundi : tri\`, `Mardi : presse`, `Mercredi : livraison`. « Combien de lignes voit-on dans l'aperçu ? » (rendu vérifié)
  - Juste : « Deux : seul le `\` coupe la ligne ».
  - Faux : « Trois : chaque Entrée coupe la ligne » ; « Une : il n'y a pas de ligne vide » ; « Quatre : le `\` ajoute une ligne vide ».

**[majeur] q069 (l. 321) : deux notions dans une question.**
- Échappement et langage du bloc sont mélangés (guide § 7.2 : « une seule notion »). Le choix c ne répond qu'à la moitié de l'énoncé. Le choix a échappe bien le mot et donne aussi un bloc coloré : seul le langage le rend faux.
- **À écrire** (rendu vérifié) :
  - Énoncé : « Dans `README.md`, Koffi écrit `\_prix\_` **entre deux backticks**. Que voit la présidente sur GitHub ? »
  - Juste : « `\_prix\_`, avec les antislashs ». « Juste. L'échappement ne marche pas dans du code : chaque caractère s'affiche tel quel. »
  - Faux : « `_prix_`, sans les antislashs » (vrai hors du code) ; « *prix* en italique » ; « `prix` sans aucun symbole ».

## Mineurs

- **q066 (l. 255) et raccourcis Mac** : seul `Ctrl` est donné. Sur Mac, c'est `Cmd+K V`, donc aucun choix de q066 n'y marche. Les raccourcis Windows/Linux cités sont exacts. Écrire dans q066 : « Sous Windows ou Linux, quel raccourci ouvre l'aperçu Markdown **à côté** du fichier source ? » Dans b, explication : « Juste. `Ctrl+K`, puis `V`, ouvre l'aperçu à côté de l'éditeur. Sur Mac, c'est `Cmd+K`, puis `V`. » Dans q055, q056 et q057, ajouter « (Windows/Linux) » au premier raccourci. La leçon l. 762-763 ne donne pas non plus les touches Mac (`Cmd+Shift+V`, `Cmd+K V`).
- **q061 d** : « déjà prêt dans `Staged Changes` » est contredit par l'énoncé (« dans `Changes` »). Écrire : « Le fichier est à jour (*updated*), identique au dernier commit ». « Faux. Un fichier identique au dernier commit n'apparaît pas dans `Changes`. »
- **q061 b** : un fichier nouveau mis en attente puis retiré redevient `U`, donc b peut sembler vrai. Écrire : « Le fichier, déjà suivi, a été modifié puis retiré avec `-` ».
- **q055 c, d** : distracteurs absurdes (« ignore les fichiers Markdown », « doit être désinstallée »). Écrire c : « Il faut lancer `cd` dans le terminal pour que la recherche marche ». « Faux. `cd` déplace le terminal, pas le dossier ouvert dans VS Code. » Écrire d : « `README.md` n'est pas encore suivi par Git, donc VS Code l'ignore ». « Faux. La recherche porte sur les fichiers du dossier ouvert, suivis ou non. »
- **q058 d** : même défaut. Écrire : « Le dossier du projet n'a pas de fichier `.vscode/settings.json` ». « Faux. Ce fichier partage des réglages. Il n'installe pas d'extension. »
- **q068 c** : « Sans `(chemin)`, la syntaxe d'image Markdown est invalide » est trop fort. `![Logo][l]` avec une définition `[l]: a.png` donne une image (vérifié sur GitHub). Écrire : « Faux. Dans cette écriture, le chemin entre parenthèses dit quelle image afficher. »
- **q059 a** : « même s'il vient des réglages utilisateur » est exact (page « User and workspace settings »). La leçon l. 268 dit pourtant que l'espace de travail prime « **toujours** », ce que la l. 282 contredit. Corriger la leçon : « priment sur les réglages utilisateur du même type ».
- **Phrases de plus de 20 mots** : énoncés de q056, q065, q066 et q069 ; explications de q059 d, q061 a, q065 a, q067 c et q068 a. À couper en deux.

---

# Couverture

- **Chapitre 5** : O3 a 15 questions ; les 5 notions en ont 3 chacune. Difficulté 5/7/3.
- **Chapitre 6** : O4 a 16 questions ; les 8 notions en ont 2 chacune. Difficulté 4/10/2.
- Tous les objectifs et notions des deux chapitres sont couverts. Les banques dépassent 12 questions et deux fois le tirage. Champs `objectif` et `notion` justes partout.
- Place de la bonne réponse : ch. 5 a4 b6 c3 d2 ; ch. 6 a5 b5 c4 d2. Pas de défaut.
- Bonne réponse la plus longue : 5 sur 15 (ch. 5) et 7 sur 16 (ch. 6). Écart net seulement pour q077, q082 et q084.
- Sans défaut propre : q060.

# Nombre de questions vérifiées

**31 sur 31** (15 + 16). Le comportement Git de toutes les questions du chapitre 6 a été exécuté, sauf q071 et q081, vérifiées sur la leçon.

# Non vérifié

- **VS Code n'est pas installé ici** (`code` introuvable) : badges, boutons, extension grisée, formatage et aperçu réel sont vérifiés dans la documentation, pas à l'écran. L'aperçu Markdown est approché par markdown-it 15.2.1 ; je n'ai pas contrôlé la version embarquée par VS Code.
- **`Ctrl+Entrée` dans Quick Open sur Mac** : la page « User interface » donne `⌃Enter`, alors qu'une recherche web (27 décembre 2026) renvoie aux notes de la version 1.44 avec `Cmd+Enter`. À trancher avant d'écrire la touche Mac.
- **Badge `A` dans `Staged Changes`** (q061 d) : absent de la leçon et de la page lue, qui ne citent que `U`, `M` et `D`. Mon remplacement de d le supprime.
- **Windows et WSL** : aucune commande Git rejouée sous ces systèmes, ni avec une autre version que 2.54.0.

À signaler : `exercices/33-trouver-le-commit-fautif/tests/test_exercice.py` est apparu comme modifié pendant ma relecture. Ce n'est pas moi.

Sources (raccourcis VS Code) :
- [User interface](https://code.visualstudio.com/docs/getstarted/userinterface)
- [Notes de la version 1.44](https://code.visualstudio.com/updates/v1_44)
- [Default keyboard shortcuts reference](https://code.visualstudio.com/docs/reference/default-keybindings)
