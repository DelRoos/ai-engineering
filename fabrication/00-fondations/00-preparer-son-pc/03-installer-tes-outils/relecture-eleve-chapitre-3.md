# Relecture élève — Module 0.0, chapitre 3 (`03-installer-tes-outils.mdx`)

**Persona** : Awa, 19 ans, Bafoussam, bac scientifique, aucune expérience en code avant cette formation. PC portable Core i3, 8 Go de RAM, sans carte graphique, Windows 10 avec WSL, forfait mobile de 2 Go par semaine.  
**Connaissances préalables** : chapitres 1 et 2 du module 0.0 uniquement.  
**Vérifications effectuées sur le PC (lecture seule, sans `sudo` ni installation)** : `wsl -l -v` (`Ubuntu`, version `2`), `python3 --version` (`Python 3.14.4`), `python3 -m ensurepip --version` (`pip 25.1.1`), `git --version` (`git version 2.53.0`), `which code`. Les sorties relevées dans le cours correspondent bien à celles d'Ubuntu dans WSL 2.

---

## Points relevés (0 bloquant, 5 gênants, 12 confort)

### Bloquant

Aucun point bloquant : avec un peu de patience et une connexion Wi-Fi hors forfait, j'arrive au bout du chapitre sans abandonner.

### Gênant

- [gênant] 03-installer-tes-outils.mdx:318 — « clique sur le menu système, en haut à gauche de la fenêtre » et « Ce réglage vaut pour chaque raccourci séparément » : sous Windows 10, rien ne s'appelle « menu système » à l'écran, je vois seulement une petite icône orange d'Ubuntu dans le coin en haut à gauche de la barre de titre ; de plus, dans le même paragraphe, « raccourci » désigne d'abord un raccourci clavier (`Ctrl+Maj+C`), puis un raccourci du menu Démarrer (« si tu lances Ubuntu par `wsl` dans PowerShell, refais-le »), ce qui m'a embrouillée — dire « clique sur la petite icône Ubuntu tout en haut à gauche de la barre de titre (ou fais un clic droit sur la barre en haut de la fenêtre) » et remplacer « chaque raccourci » par « chaque façon d'ouvrir Ubuntu (icône Ubuntu ou commande `wsl` dans PowerShell) ».
- [gênant] 03-installer-tes-outils.mdx:324 — `explorer.exe .` utilise le point `.` avant qu'il soit expliqué, et lance un `.exe` Windows depuis Ubuntu : au chapitre 2, j'ai vu `..`, `/` et `~`, mais jamais `.` tout seul (il n'est expliqué qu'à la leçon 5, ligne 840) ; de plus, j'ai appris au chapitre 2 qu'un `.exe` est un programme Windows, donc je ne comprends pas tout de suite pourquoi on le tape dans Ubuntu — ajouter dès la ligne 324 : « Le point `.` désigne le dossier actuel, et Ubuntu sait aussi lancer des programmes Windows comme `explorer.exe`. »
- [gênant] 03-installer-tes-outils.mdx:651,701-703 — « GitHub » utilisé sans avoir jamais été expliqué ni distingué de Git : aux chapitres 1 et 2, je n'ai appris que ce qu'est **Git** (« GitHub Discussions » a seulement été cité au chapitre 1) ; ici, on me parle d'« envoyer sur GitHub », de « projets publics sur GitHub », de « compte GitHub » et d'« adresse noreply », si bien que je ne sais pas si GitHub est un site séparé de Git ni si je dois créer un compte ou une deuxième adresse e-mail dès maintenant — ajouter une phrase la première fois (ligne 651) : « GitHub est le site en ligne où tu publieras plus tard tes projets Git ; tu créeras ton compte dans un prochain module. »
- [gênant] 03-installer-tes-outils.mdx:828,853 — « l'extension Python » sans préciser l'éditeur (Microsoft) et risque d'installation dans la mauvaise fenêtre VS Code : pour WSL (ligne 826), le cours précise bien « de Microsoft », mais pas pour Python alors que la recherche « Python » affiche de nombreuses extensions ; de plus, j'ai ouvert VS Code côté Windows à la ligne 826 avant de lancer `code .` dans Ubuntu à la ligne 837, donc j'ai deux fenêtres VS Code ouvertes et je peux installer Python dans la mauvaise — préciser « l'extension **Python** de **Microsoft** » et conseiller de fermer la première fenêtre VS Code (côté Windows) avant de taper `code .` dans Ubuntu.
- [gênant] 03-installer-tes-outils.mdx:871 — Exemple 1 : « Awa crée le fichier `bonjour.py` dans `essai` » sans montrer comment créer un fichier dans VS Code : je n'ai jamais utilisé VS Code avant cette leçon ; si je passe par le menu *File > New Text File* puis `Ctrl+S` dans `WSL: Ubuntu`, VS Code ouvre une barre de saisie en haut (`/home/awa/essai/`) au lieu de la fenêtre Windows habituelle, ce qui déroute — expliquer en deux lignes comment cliquer sur l'icône « New File… » (page avec un `+`) à côté de `ESSAI` dans le panneau de gauche, taper `bonjour.py` puis appuyer sur `Entrée`.

### Confort

- [confort] 03-installer-tes-outils.mdx:110,125,130,477 — `MB` et `kB` dans les sorties de terminal vs `Mo` et `Ko` dans le texte : au chapitre 1 je n'ai vu que `Mo` et `Go`, donc voir `35.7 MB`, `323 kB/s` ou `2610 kB` dans les sorties d'apt puis `35,7 Mo`, `322 Ko par seconde` et `2,6 Mo` dans le texte peut faire hésiter — préciser la première fois que `MB` et `kB` sont les abréviations anglaises de `Mo` et `Ko`.
- [confort] 03-installer-tes-outils.mdx:138-149 — Le paquet WSL (368 Mo) manque dans le tableau du budget : si j'additionne les lignes du tableau, j'obtiens ~1,2 Go et je me demande d'où viennent les `1,6 Go` annoncés dans les prérequis (ligne 25) avant de lire la phrase sous le tableau — mettre « Paquet WSL (`wsl --install`) | 368 Mo | Installer WSL » directement dans le tableau, avec une ligne « Total sous Windows | ~1,6 Go ».
- [confort] 03-installer-tes-outils.mdx:175 — `sudo apt install` et `python3-venv` apparaissent dans une erreur de la leçon 1 avant d'être enseignés à la leçon 3 : à la leçon 1, seules `apt update` et `apt upgrade` ont été présentées — ajouter « (commande d'installation vue à la leçon 3) ».
- [confort] 03-installer-tes-outils.mdx:239 — « Une option hors connexion existe : télécharger les fichiers officiels ailleurs et les copier sur clé USB » : si je ne peux pas déplacer mon PC jusqu'au Wi-Fi, on ne me dit ni quels fichiers prendre ni comment les installer depuis la clé — donner une courte indication (nom du paquet ou titre de la section sur la page Microsoft) ou ne pas créer cette attente ici.
- [confort] 03-installer-tes-outils.mdx:299 — « efface le `y`, tape `n`, puis `Entrée` » sur `(Y/n)?` : à la leçon 1 (`[Y/n]`, ligne 130), il fallait simplement taper `n` sans rien effacer ; ici je risque d'appuyer sur Retour arrière dans le vide si aucun `y` n'est prérempli — écrire « si un `y` est déjà saisi, efface-le ; sinon tape simplement `n`, puis `Entrée` ».
- [confort] 03-installer-tes-outils.mdx:316 — `wsl -l -v` donné sans expliquer les options `-l` et `-v` ni montrer la sortie attendue (`NAME`, `STATE`, `VERSION`, `Stopped`, `2`) — ajouter une phrase courte pour dire que `-l` liste les distributions et `-v` affiche la version de WSL (qui doit être `2`).
- [confort] 03-installer-tes-outils.mdx:374,378 — Mini-exercice `wsl-1` : la solution indique qu'un compte Windows non-administrateur demande le mot de passe d'un administrateur Windows à l'étape 1, alors que la leçon (ligne 255) disait seulement « Si Windows demande ton accord, accepte » — le mentionner brièvement à la ligne 255 pour ne pas piéger dans le mini-exercice.
- [confort] 03-installer-tes-outils.mdx:421,504 — Sigle `LTS` utilisé sans définition (`26.04 LTS`, `24.04 LTS`, `22.04 LTS`, « d'une version LTS à la suivante ») — définir `LTS` (*Long Term Support*, version suivie longtemps) à la première apparition (ligne 421).
- [confort] 03-installer-tes-outils.mdx:568 — Coquille dans le mini-exercice `installer-python-1` : « Que doit faire l'autre ? » au singulier alors que deux personnes (Kofi avec `3.10.6` et Salif avec `3.9.6`) ne peuvent pas suivre la formation telles quelles — corriger en « Que doivent faire les autres ? ».
- [confort] 03-installer-tes-outils.mdx:812 — Sur `code.visualstudio.com`, préciser comment reconnaître le « User setup » : selon l'endroit où l'on clique, on voit un gros bouton « Download for Windows » ou un tableau avec *User Installer* / *System Installer* et *x64* / *Arm64* — préciser de prendre la version **x64** (*User Installer*).
- [confort] 03-installer-tes-outils.mdx:840,853 — Boîte « Do you trust the authors of the files in this folder? » non mentionnée lors du premier `code .` : quand VS Code ouvre un nouveau dossier pour la première fois, ce message d'avertissement surprend une débutante — prévenir qu'il suffit de cliquer sur « Yes, I trust the authors » puisque c'est ton propre dossier.
- [confort] 03-installer-tes-outils.mdx:810,822,851 — Deux versions de VS Code citées dans la même leçon (`1.148` et `1.142`) : même si les relevés sont datés, ce mélange peut faire croire à une erreur de frappe — uniformiser sur une seule version ou préciser en un mot pourquoi deux numéros apparaissent.

---

## Mini-exercices : réussis et ratés

J'ai fait chaque mini-exercice avant de lire sa solution :

- **Réussis (10/10)** :
  - `mettre-a-jour-systeme-1` : réussi (ordre `sudo apt update` puis `sudo apt upgrade` ; c'est `apt upgrade` qui télécharge et installe).
  - `mettre-a-jour-systeme-2` : réussi (ne pas coller un PPA inconnu avec `sudo`, source non vérifiée par Canonical).
  - `wsl-1` : réussi sur l'ordre et sur les mots de passe Linux (`wsl --install`, redémarrer, créer nom/mot de passe, `sudo apt update`), avec une petite hésitation à l'étape 1 parce que la leçon ne parlait pas du mot de passe d'un administrateur Windows pour un compte standard.
  - `wsl-2` : réussi (`/mnt/c/Users/awa` est le dossier Windows vu depuis Ubuntu ; `cd ~` pour aller dans `/home/awa`, plus rapide).
  - `installer-python-1` : réussi (Fatou `3.12` et Aïcha `3.14` conviennent ; Kofi `3.10` passe d'Ubuntu `22.04` à `24.04` après sauvegarde ; Salif `3.9` installe Python `3.14` depuis python.org sur Mac), malgré la coquille « l'autre » au singulier dans l'énoncé.
  - `installer-python-2` : réussi (`python3 --version`, `sudo apt update`, `sudo apt install python3-venv`, `python3 -m ensurepip --version`).
  - `installer-git-1` : réussi (`git config --global user.name "Fatou Diallo"`, `git config --global user.email fatou.projets@example.com`, `git config --global --list`).
  - `installer-git-2` : réussi (Git accepte le commit en inventant une adresse locale et affiche seulement un avertissement).
  - `installer-vscode-1` : réussi (fenêtre VS Code et extension WSL côté Windows ; serveur VS Code, extension Python, Python et `bonjour.py` côté Ubuntu).
  - `installer-vscode-2` : réussi (`mkdir ~/marche`, `cd ~/marche`, `code .`, et vérification de `WSL: Ubuntu` dans la barre d'état en bas à gauche).
- **Ratés (0/10)** : aucun.

---

## Ce que je sais faire maintenant

Je sais désormais estimer la taille de mes téléchargements pour protéger mon forfait, installer WSL et Ubuntu sous Windows 10, mettre Ubuntu à jour avec `sudo apt update` et `sudo apt upgrade`, vérifier Python 3.11+ avec `python3-venv`, vérifier et configurer Git avec mon nom et mon e-mail, puis installer VS Code côté Windows, couper son IA intégrée et le relier à mon dossier Ubuntu avec `code .` pour exécuter un premier programme Python.
