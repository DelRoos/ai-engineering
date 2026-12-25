# Tableau des faits — cloner-depot

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Sur GitHub, les fichiers d'un projet vivent dans un **dépôt** (*repository*) distant. | `github-cloner-depot` | f5 | Lorsque vous créez un référentiel sur GitHub, il existe en tant que référentiel distant. Vous pouvez cloner votre dépôt pour créer une copie locale sur votre ordinateur et effectuer une synchronisation entre les deux em… | 38% |
| | |  | f12 | Au-dessus de la liste de fichiers, cliquez sur Code. | 38% |
| 2 | Au contraire, **cloner** (*clone*) un dépôt veut dire en faire une copie complète sur ton ordinateur. | `github-cloner-depot` | f5 | Lorsque vous créez un référentiel sur GitHub, il existe en tant que référentiel distant. Vous pouvez cloner votre dépôt pour créer une copie locale sur votre ordinateur et effectuer une synchronisation entre les deux em… | 40% |
| | |  | f7 | Remplacez le répertoire de travail actuel par l’emplacement où vous voulez mettre le répertoire cloné. | 30% |
| 3 | La commande télécharge toutes les versions de tous les fichiers du projet. | `progit-demarrer` | f1 | Toutes les versions de tous les fichiers pour l’historique du projet sont téléchargées quand vous lancez git clone. | 86% |
| | |  | f3 | Ceci crée un répertoire nommé libgit2, initialise un répertoire .git à l’intérieur, récupère toutes les données de ce dépôt, et extrait une copie de travail de la dernière version. | 29% |
| 4 | Elle garde aussi le lien vers le dépôt d'origine sur GitHub. | `github-cloner-depot` | f5 | Lorsque vous créez un référentiel sur GitHub, il existe en tant que référentiel distant. Vous pouvez cloner votre dépôt pour créer une copie locale sur votre ordinateur et effectuer une synchronisation entre les deux em… | 29% |
| | |  | f12 | Au-dessus de la liste de fichiers, cliquez sur Code. | 29% |
| 5 | ### Ce que fait étape par étape La commande s'écrit suivi de l'adresse (l'URL) du dépôt. | `progit-demarrer` | f2 | Vous clonez un dépôt avec git clone [url]. | 25% |
| | |  | f4 | Si vous souhaitez cloner le dépôt dans un répertoire nommé différemment, vous pouvez spécifier le nom dans une option supplémentaire de la ligne de commande | 25% |
| 6 | Git gère plusieurs façons de communiquer sur le réseau, appelées protocoles, dont HTTPS et SSH. | `git-doc-clone` | f8 | Git supports ssh, git, http, and https protocols | 36% |
| | |  | f9 | Cloning into an existing directory is only allowed if the directory is empty. | 0% |
| 7 | C'est le plus simple, et il ne demande aucun compte GitHub. | `github-cloner-depot` | f5 | Lorsque vous créez un référentiel sur GitHub, il existe en tant que référentiel distant. Vous pouvez cloner votre dépôt pour créer une copie locale sur votre ordinateur et effectuer une synchronisation entre les deux em… | 17% |
| | |  | f12 | Au-dessus de la liste de fichiers, cliquez sur Code. | 17% |
| 8 | Sur GitHub, ouvre la page du dépôt, clique sur le bouton **Code**, puis copie l'adresse sous **HTTPS**. | `github-cloner-depot` | f12 | Au-dessus de la liste de fichiers, cliquez sur Code. | 75% |
| | |  | f5 | Lorsque vous créez un référentiel sur GitHub, il existe en tant que référentiel distant. Vous pouvez cloner votre dépôt pour créer une copie locale sur votre ordinateur et effectuer une synchronisation entre les deux em… | 25% |
| 9 | Pour éviter toute faute de frappe, colle-la toujours depuis la page au lieu de la taper à la main. | `github-erreurs-clonage` | f11 | Pour éviter cette erreur, lors du clonage, copiez et collez toujours l'URL de clone à partir de la page du dépôt. | 45% |
| | |  | f10 | Si vous voyez cette erreur lors du clonage d’un référentiel, cela signifie que le référentiel n’existe pas ou que vous n’avez pas l’autorisation d’y accéder. | 18% |
| 10 | Quand tu lances , Git fait quatre choses automatiquement : 1. | `progit-demarrer` | f1 | Toutes les versions de tous les fichiers pour l’historique du projet sont téléchargées quand vous lancez git clone. | 29% |
| | |  | f2 | Vous clonez un dépôt avec git clone [url]. | 14% |
| 11 | Il crée un nouveau dossier portant le nom du dépôt dans ton dossier de travail actuel. | `progit-demarrer` | f3 | Ceci crée un répertoire nommé libgit2, initialise un répertoire .git à l’intérieur, récupère toutes les données de ce dépôt, et extrait une copie de travail de la dernière version. | 75% |
| | |  | f4 | Si vous souhaitez cloner le dépôt dans un répertoire nommé différemment, vous pouvez spécifier le nom dans une option supplémentaire de la ligne de commande | 38% |
| 12 | Il crée à l'intérieur un sous-dossier caché nommé , qui contient les données de Git et l'historique. | `progit-demarrer` | f3 | Ceci crée un répertoire nommé libgit2, initialise un répertoire .git à l’intérieur, récupère toutes les données de ce dépôt, et extrait une copie de travail de la dernière version. | 70% |
| | |  | f1 | Toutes les versions de tous les fichiers pour l’historique du projet sont téléchargées quand vous lancez git clone. | 20% |
| 13 | Il télécharge tout l'historique du projet depuis GitHub. | `progit-demarrer` | f1 | Toutes les versions de tous les fichiers pour l’historique du projet sont téléchargées quand vous lancez git clone. | 50% |
| | |  | f3 | Ceci crée un répertoire nommé libgit2, initialise un répertoire .git à l’intérieur, récupère toutes les données de ce dépôt, et extrait une copie de travail de la dernière version. | 17% |
| 14 | Il extrait dans le dossier une copie de travail propre de la dernière version des fichiers. | `progit-demarrer` | f3 | Ceci crée un répertoire nommé libgit2, initialise un répertoire .git à l’intérieur, récupère toutes les données de ce dépôt, et extrait une copie de travail de la dernière version. | 75% |
| | |  | f1 | Toutes les versions de tous les fichiers pour l’historique du projet sont téléchargées quand vous lancez git clone. | 12% |
| 15 | Si tu veux que le dossier créé porte un autre nom, ajoute ce nom à la fin de la commande. | `progit-demarrer` | f4 | Si vous souhaitez cloner le dépôt dans un répertoire nommé différemment, vous pouvez spécifier le nom dans une option supplémentaire de la ligne de commande | 56% |
| | |  | f3 | Ceci crée un répertoire nommé libgit2, initialise un répertoire .git à l’intérieur, récupère toutes les données de ce dépôt, et extrait une copie de travail de la dernière version. | 22% |
| 16 | Avant de taper , place-toi avec dans le dossier où tu veux ranger le projet. | `github-cloner-depot` | f7 | Remplacez le répertoire de travail actuel par l’emplacement où vous voulez mettre le répertoire cloné. | 38% |
| | |  | f6 | Vous pouvez cloner votre référentiel existant ou cloner le référentiel existant d’une autre personne pour contribuer à un projet. | 12% |
| 17 | Tu n'as besoin ni de compte GitHub, ni de mot de passe, car le dépôt est public. | `github-cloner-depot` | f5 | Lorsque vous créez un référentiel sur GitHub, il existe en tant que référentiel distant. Vous pouvez cloner votre dépôt pour créer une copie locale sur votre ordinateur et effectuer une synchronisation entre les deux em… | 22% |
| | |  | f6 | Vous pouvez cloner votre référentiel existant ou cloner le référentiel existant d’une autre personne pour contribuer à un projet. | 22% |
| 18 | Ce sous-dossier prouve que ton dossier est un vrai dépôt Git, et non un simple dossier copié. | `progit-demarrer` | f3 | Ceci crée un répertoire nommé libgit2, initialise un répertoire .git à l’intérieur, récupère toutes les données de ce dépôt, et extrait une copie de travail de la dernière version. | 44% |
| | |  | f2 | Vous clonez un dépôt avec git clone [url]. | 22% |
| 19 | Il ajoute ce nom à la fin de , puis vérifie le lien distant avec (relevé le 3 décembre 2026) : Le dossier s'appelle , mais pointe toujours vers le dépôt officiel de la formation. | `progit-demarrer` | f4 | Si vous souhaitez cloner le dépôt dans un répertoire nommé différemment, vous pouvez spécifier le nom dans une option supplémentaire de la ligne de commande | 21% |
| | |  | f3 | Ceci crée un répertoire nommé libgit2, initialise un répertoire .git à l’intérieur, récupère toutes les données de ce dépôt, et extrait une copie de travail de la dernière version. | 16% |
| 20 | **Symptôme** : tu lances , et Git s'arrête aussitôt avec ce message (relevé le 3 décembre 2026) : **Cause** : un dossier du même nom existe déjà à cet endroit et contient des fichiers. | `git-doc-clone` | f9 | Cloning into an existing directory is only allowed if the directory is empty. | 16% |
| | |  | f8 | Git supports ssh, git, http, and https protocols | 5% |
| 21 | Sinon, ajoute un autre nom de dossier à la fin de la commande . | `progit-demarrer` | f4 | Si vous souhaitez cloner le dépôt dans un répertoire nommé différemment, vous pouvez spécifier le nom dans une option supplémentaire de la ligne de commande | 71% |
| | |  | f3 | Ceci crée un répertoire nommé libgit2, initialise un répertoire .git à l’intérieur, récupère toutes les données de ce dépôt, et extrait une copie de travail de la dernière version. | 29% |
| 22 | **Symptôme** : Git refuse de cloner et affiche ou (relevé le 3 décembre 2026). | `github-erreurs-clonage` | f10 | Si vous voyez cette erreur lors du clonage d’un référentiel, cela signifie que le référentiel n’existe pas ou que vous n’avez pas l’autorisation d’y accéder. | 0% |
| | |  | f11 | Pour éviter cette erreur, lors du clonage, copiez et collez toujours l'URL de clone à partir de la page du dépôt. | 0% |
| 23 | **Cause** : l'URL contient une faute de frappe, ou le dépôt est privé sans droit d'accès. | `github-erreurs-clonage` | f10 | Si vous voyez cette erreur lors du clonage d’un référentiel, cela signifie que le référentiel n’existe pas ou que vous n’avez pas l’autorisation d’y accéder. | 67% |
| | |  | f11 | Pour éviter cette erreur, lors du clonage, copiez et collez toujours l'URL de clone à partir de la page du dépôt. | 33% |
| 24 | Copie l'URL HTTPS exacte depuis la page GitHub, puis colle-la après . | `github-erreurs-clonage` | f11 | Pour éviter cette erreur, lors du clonage, copiez et collez toujours l'URL de clone à partir de la page du dépôt. | 30% |
| | |  | f10 | Si vous voyez cette erreur lors du clonage d’un référentiel, cela signifie que le référentiel n’existe pas ou que vous n’avez pas l’autorisation d’y accéder. | 10% |

## Termes en gras absents du glossaire

- Code
- HTTPS
- Sous Windows avec WSL
- jamais
- Sur Mac et sous Linux

## Sorties de commande sans date de relevé

- aucune
