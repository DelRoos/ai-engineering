# Tableau des faits — structure-projet

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | On y trouve son nom, sa version, sa description, sa licence et la version de Python requise. | `packaging-projects` | f8 | name is the distribution name of your package. | 86% |
| | |  | f18 | It’s important for every Distribution Archive uploaded to the Python Package Index to include a license. | 14% |
| 2 | Juste à côté, un fichier indique les conditions d'utilisation du code. | `packaging-projects` | f18 | It’s important for every Distribution Archive uploaded to the Python Package Index to include a license. | 43% |
| | |  | f7 | Creating the file __init__.py is recommended because the existence of an __init__.py file allows users to import the directory as a regular package, even if (as is the case in this tutorial) __init__.py is empty. | 14% |
| 3 | Dans le **flat layout** (organisation à plat), la configuration et les packages importables sont posés à la racine. | `src-vs-flat` | f1 | The “flat layout” refers to organising a project’s files in a folder or repository, such that the various configuration files and import packages are all in the top-level directory. | 56% |
| | |  | f5 | The src layout helps avoid this by keeping import packages in a directory separate from the root directory of the project, ensuring that the installed copy is used. | 44% |
| 4 | Cette disposition paraît simple au début, car on peut importer le package sans rien installer. | `src-vs-flat` | f4 | This is relevant since the Python interpreter includes the current working directory as the first item on the import path. This means that if an import package exists in the current working directory with the same name … | 10% |
| | |  | f1 | The “flat layout” refers to organising a project’s files in a folder or repository, such that the various configuration files and import packages are all in the top-level directory. | 0% |
| 5 | D'abord, en mode interactif ou avec (hors option ), Python place le dossier courant en tête de . | `src-vs-flat` | f4 | This is relevant since the Python interpreter includes the current working directory as the first item on the import path. This means that if an import package exists in the current working directory with the same name … | 40% |
| | |  | f1 | The “flat layout” refers to organising a project’s files in a folder or repository, such that the various configuration files and import packages are all in the top-level directory. | 10% |
| 6 | Si tu le lances depuis la racine, il charge donc le dossier local avant le package installé. | `src-vs-flat` | f4 | This is relevant since the Python interpreter includes the current working directory as the first item on the import path. This means that if an import package exists in the current working directory with the same name … | 30% |
| | |  | f5 | The src layout helps avoid this by keeping import packages in a directory separate from the root directory of the project, ensuring that the installed copy is used. | 20% |
| 7 | Ensuite, en mode développement (**editable install**), le flat layout ajoute parfois les fichiers de la racine au chemin d'import. | `src-vs-flat` | f6 | The flat layout would add the other project files (eg: README.md, tox.ini) and packaging/tooling configuration files (eg: setup.py, noxfile.py) on the import path. | 62% |
| | |  | f3 | The src layout requires installation of the project to be able to run its code, and the flat layout does not. | 38% |
| 8 | Des imports semblent alors marcher chez toi, mais échouent après une installation normale. | `src-vs-flat` | f3 | The src layout requires installation of the project to be able to run its code, and the flat layout does not. | 18% |
| | |  | f6 | The flat layout would add the other project files (eg: README.md, tox.ini) and packaging/tooling configuration files (eg: setup.py, noxfile.py) on the import path. | 9% |
| 9 | Le **src layout** règle ces deux problèmes en déplaçant tout le code importable dans un sous-dossier . | `src-vs-flat` | f2 | The “src layout” deviates from the flat layout by moving the code that is intended to be importable (i.e. import awesome_package, also known as import packages) into a subdirectory. This subdirectory is typically named … | 55% |
| | |  | f3 | The src layout requires installation of the project to be able to run its code, and the flat layout does not. | 27% |
| 10 | On y place un fichier pour en faire un package régulier. | `packaging-projects` | f7 | Creating the file __init__.py is recommended because the existence of an __init__.py file allows users to import the directory as a regular package, even if (as is the case in this tutorial) __init__.py is empty. | 60% |
| | |  | f8 | name is the distribution name of your package. | 40% |
| 11 | Python est obligé d'utiliser le package installé. | `src-vs-flat` | f4 | This is relevant since the Python interpreter includes the current working directory as the first item on the import path. This means that if an import package exists in the current working directory with the same name … | 60% |
| | |  | f1 | The “flat layout” refers to organising a project’s files in a folder or repository, such that the various configuration files and import packages are all in the top-level directory. | 0% |
| 12 | En contrepartie, tu dois installer le projet (en général en editable install avec ) ou étendre avant de le lancer. | `src-vs-flat` | f3 | The src layout requires installation of the project to be able to run its code, and the flat layout does not. | 30% |
| | |  | f1 | The “flat layout” refers to organising a project’s files in a folder or repository, such that the various configuration files and import packages are all in the top-level directory. | 10% |
| 13 | On les place donc dans un dossier séparé, au même niveau que . | `pytest-goodpractices` | f10 | Putting tests into an extra directory outside your actual application code might be useful if you have many functional tests or for other reasons want to keep tests separate from actual application code (often a good id… | 17% |
| | |  | f9 | In those directories, search for test_*.py or *_test.py files, imported by their test package name. | 0% |
| 14 | L'outil parcourt récursivement les dossiers à la recherche de fichiers ou . | `pytest-goodpractices` | f9 | In those directories, search for test_*.py or *_test.py files, imported by their test package name. | 50% |
| | |  | f10 | Putting tests into an extra directory outside your actual application code might be useful if you have many functional tests or for other reasons want to keep tests separate from actual application code (often a good id… | 0% |
| 15 | Dans ces fichiers, il collecte les fonctions préfixées par et les méthodes des classes sans . | `pytest-goodpractices` | f9 | In those directories, search for test_*.py or *_test.py files, imported by their test package name. | 83% |
| | |  | f10 | Putting tests into an extra directory outside your actual application code might be useful if you have many functional tests or for other reasons want to keep tests separate from actual application code (often a good id… | 0% |
| 16 | Placer hors de permet de lancer contre le package installé dans . | `pytest-goodpractices` | f10 | Putting tests into an extra directory outside your actual application code might be useful if you have many functional tests or for other reasons want to keep tests separate from actual application code (often a good id… | 57% |
| | |  | f9 | In those directories, search for test_*.py or *_test.py files, imported by their test package name. | 14% |
| 17 | Tu modifies ensuite le code dans et tu relances aussitôt. | `pytest-goodpractices` | f10 | Putting tests into an extra directory outside your actual application code might be useful if you have many functional tests or for other reasons want to keep tests separate from actual application code (often a good id… | 20% |
| | |  | f9 | In those directories, search for test_*.py or *_test.py files, imported by their test package name. | 0% |
| 18 | Tu peux lancer ou configurer dans . | `pytest-goodpractices` | f10 | Putting tests into an extra directory outside your actual application code might be useful if you have many functional tests or for other reasons want to keep tests separate from actual application code (often a good id… | 33% |
| | |  | f11 | If you do not use an editable install and use the src layout as above you need to extend the Python’s search path for module files to execute the tests against the local copy directly. | 33% |
| 19 | ### Présenter dans et détailler dans Un code clair reste difficile à reprendre six mois plus tard sans explications. | `writethedocs-guide` | f14 | Your code from 6 months ago looks like code that someone else wrote. Things that were obvious six months ago are now unclear, and you now empathize with potential users who need good documentation. | 36% |
| | |  | f13 | Your project’s README is often the first time users interact with your project. Therefore, having a solid README is key. Code hosting services automatically render your README into HTML if you provide the proper extensi… | 9% |
| 20 | Les plateformes d'hébergement l'affichent automatiquement en HTML dès l'ouverture du dépôt. | `writethedocs-guide` | f13 | Your project’s README is often the first time users interact with your project. Therefore, having a solid README is key. Code hosting services automatically render your README into HTML if you provide the proper extensi… | 75% |
| | |  | f14 | Your code from 6 months ago looks like code that someone else wrote. Things that were obvious six months ago are now unclear, and you now empathize with potential users who need good documentation. | 0% |
| 21 | Il explique le problème résolu, comment l'installer, un court exemple d'utilisation et la licence. | `writethedocs-guide` | f14 | Your code from 6 months ago looks like code that someone else wrote. Things that were obvious six months ago are now unclear, and you now empathize with potential users who need good documentation. | 89% |
| | |  | f13 | Your project’s README is often the first time users interact with your project. Therefore, having a solid README is key. Code hosting services automatically render your README into HTML if you provide the proper extensi… | 0% |
| 22 | Un fichier **.gitignore** placé à la racine liste les fichiers non suivis que Git doit ignorer. | `git-gitignore` | f15 | A gitignore file specifies intentionally untracked files that Git should ignore. | 73% |
| | |  | f17 | To stop tracking a file that is currently tracked, use git rm --cached to remove the file from the index. | 36% |
| 23 | Il est lui-même suivi par Git pour que toute personne qui clone le dépôt partage ces règles. | `git-gitignore` | f15 | A gitignore file specifies intentionally untracked files that Git should ignore. | 20% |
| | |  | f17 | To stop tracking a file that is currently tracked, use git rm --cached to remove the file from the index. | 10% |
| 24 | Dans un , une ligne qui commence par est un commentaire. | `git-gitignore` | f16 | If there is a separator at the end of the pattern then the pattern will only match directories, otherwise the pattern can match both files and directories. | 67% |
| | |  | f15 | A gitignore file specifies intentionally untracked files that Git should ignore. | 0% |
| 25 | Une barre oblique à la fin d'un motif cible uniquement un dossier et son contenu. | `git-gitignore` | f16 | If there is a separator at the end of the pattern then the pattern will only match directories, otherwise the pattern can match both files and directories. | 44% |
| | |  | f15 | A gitignore file specifies intentionally untracked files that Git should ignore. | 0% |
| 26 | Attention : ne s'applique qu'aux fichiers non suivis. | `git-gitignore` | f15 | A gitignore file specifies intentionally untracked files that Git should ignore. | 50% |
| | |  | f17 | To stop tracking a file that is currently tracked, use git rm --cached to remove the file from the index. | 33% |
| 27 | Si un fichier est déjà dans Git, il reste suivi jusqu'à son retrait avec . | `git-gitignore` | f15 | A gitignore file specifies intentionally untracked files that Git should ignore. | 29% |
| | |  | f17 | To stop tracking a file that is currently tracked, use git rm --cached to remove the file from the index. | 29% |
| 28 | **Cause :** en src layout, n'est pas dans tant que le package n'est pas installé dans . | `src-vs-flat` | f2 | The “src layout” deviates from the flat layout by moving the code that is intended to be importable (i.e. import awesome_package, also known as import packages) into a subdirectory. This subdirectory is typically named … | 29% |
| | |  | f3 | The src layout requires installation of the project to be able to run its code, and the flat layout does not. | 29% |
| 29 | **Correction :** active puis installe le projet en editable install, ou ajoute au chemin de : Sans editable install, lance dans ton terminal Ubuntu. | `pytest-goodpractices` | f10 | Putting tests into an extra directory outside your actual application code might be useful if you have many functional tests or for other reasons want to keep tests separate from actual application code (often a good id… | 17% |
| | |  | f11 | If you do not use an editable install and use the src layout as above you need to extend the Python’s search path for module files to execute the tests against the local copy directly. | 17% |
| 30 | Tu peux aussi créer un fichier à la racine avec cette configuration : **Symptôme :** tu as ajouté et dans , mais signale encore des fichiers dedans. | `pytest-goodpractices` | f9 | In those directories, search for test_*.py or *_test.py files, imported by their test package name. | 8% |
| | |  | f11 | If you do not use an editable install and use the src layout as above you need to extend the Python’s search path for module files to execute the tests against the local copy directly. | 8% |
| 31 | Or n'affecte pas les fichiers déjà suivis. | `git-gitignore` | f17 | To stop tracking a file that is currently tracked, use git rm --cached to remove the file from the index. | 75% |
| | |  | f15 | A gitignore file specifies intentionally untracked files that Git should ignore. | 50% |
| 32 | **Correction :** retire de l'index Git uniquement les chemins affichés par (ici par exemple), sans les supprimer du disque, puis fais un commit : Si tu veux retirer plusieurs dossiers d'un coup sans erreur quand l'un ma… | `git-gitignore` | f17 | To stop tracking a file that is currently tracked, use git rm --cached to remove the file from the index. | 12% |
| | |  | f15 | A gitignore file specifies intentionally untracked files that Git should ignore. | 4% |

## Termes en gras absents du glossaire

- racine
- flat layout

## Sorties de commande sans date de relevé

- lecon.mdx:164
