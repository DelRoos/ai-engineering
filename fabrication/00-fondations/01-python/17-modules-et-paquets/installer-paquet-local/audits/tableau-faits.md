# Tableau des faits — installer-paquet-local

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | En Python moderne, cette fiche s'appelle un **pyproject.toml** (fichier de configuration standardisé du projet). | `pypa-pyproject` | f1 | pyproject.toml is a configuration file used by packaging tools, as well as other tools such as linters, type checkers, etc. | 50% |
| | |  | f8 | This lets you declare the minimum version of Python that you support | 20% |
| 2 | Les outils de packaging, les linters et les type checkers lisent ce fichier. | `pypa-pyproject` | f1 | pyproject.toml is a configuration file used by packaging tools, as well as other tools such as linters, type checkers, etc. | 86% |
| | |  | f2 | The [build-system] table is strongly recommended. It allows you to declare which build backend you use and which other dependencies are needed to build your project. | 0% |
| 3 | Pour un paquet installable, deux tables sont essentielles : et . | `pypa-pyproject` | f9 | To install a command as part of your package, declare it in the [project.scripts] table. | 20% |
| | |  | f1 | pyproject.toml is a configuration file used by packaging tools, as well as other tools such as linters, type checkers, etc. | 0% |
| 4 | La table est fortement recommandée. | `pypa-pyproject` | f2 | The [build-system] table is strongly recommended. It allows you to declare which build backend you use and which other dependencies are needed to build your project. | 100% |
| | |  | f3 | The [project] table is the format that most build backends use to specify your project’s basic metadata, such as the dependencies, your name, etc. | 33% |
| 5 | Elle indique le moteur qui construit le paquet ( ) et les dépendances de construction ( ). | `pypa-pyproject` | f4 | The [build-system] table contains a build-backend key, which specifies the build backend to be used. It also contains a requires key, which is a list of dependencies needed to build the project | 50% |
| | |  | f2 | The [build-system] table is strongly recommended. It allows you to declare which build backend you use and which other dependencies are needed to build your project. | 33% |
| 6 | La table regroupe les métadonnées de base du projet. | `pypa-pyproject` | f3 | The [project] table is the format that most build backends use to specify your project’s basic metadata, such as the dependencies, your name, etc. | 80% |
| | |  | f2 | The [build-system] table is strongly recommended. It allows you to declare which build backend you use and which other dependencies are needed to build your project. | 40% |
| 7 | Ce champ est obligatoire et ne peut pas être dynamique. | `pypa-pyproject` | f5 | Put the name of your project on PyPI. This field is required and is the only field that cannot be marked as dynamic. | 100% |
| | |  | f7 | This field is required, although it is often marked as dynamic | 60% |
| 8 | Il accepte lettres ASCII, chiffres, , et , sans séparateur au début ou à la fin. | `pypa-pyproject` | f6 | The project name must consist of ASCII letters, digits, underscores “_”, hyphens “-” and periods “.”. It must not start or end with an underscore, hyphen or period. | 57% |
| | |  | f1 | pyproject.toml is a configuration file used by packaging tools, as well as other tools such as linters, type checkers, etc. | 0% |
| 9 | Ce champ est obligatoire, sauf s'il est déclaré dynamique. | `pypa-pyproject` | f7 | This field is required, although it is often marked as dynamic | 83% |
| | |  | f5 | Put the name of your project on PyPI. This field is required and is the only field that cannot be marked as dynamic. | 50% |
| 10 | - : la version minimale de Python acceptée, par exemple . | `pypa-pyproject` | f8 | This lets you declare the minimum version of Python that you support | 60% |
| | |  | f3 | The [project] table is the format that most build backends use to specify your project’s basic metadata, such as the dependencies, your name, etc. | 20% |
| 11 | La table sert enfin à déclarer des commandes terminal. | `pypa-pyproject` | f3 | The [project] table is the format that most build backends use to specify your project’s basic metadata, such as the dependencies, your name, etc. | 50% |
| | |  | f2 | The [build-system] table is strongly recommended. It allows you to declare which build backend you use and which other dependencies are needed to build your project. | 33% |
| 12 | Deux organisations existent : la structure à plat et le **src layout** (structure avec dossier source séparé). | `pypa-src-layout` | f11 | The “src layout” deviates from the flat layout by moving the code that is intended to be importable (i.e. import awesome_package, also known as import packages) into a subdirectory. This subdirectory is typically named … | 30% |
| | |  | f14 | The src layout helps avoid this by keeping import packages in a directory separate from the root directory of the project, ensuring that the installed copy is used. | 30% |
| 13 | Dans une structure à plat (souvent appelée *flat layout*), ton package Python vit directement à la racine du projet. | `pypa-src-layout` | f10 | The “flat layout” refers to organising a project’s files in a folder or repository, such that the various configuration files and import packages are all in the top-level directory. | 33% |
| | |  | f12 | The src layout requires installation of the project to be able to run its code, and the flat layout does not. | 25% |
| 14 | Il côtoie alors et . | `pypa-src-layout` | f10 | The “flat layout” refers to organising a project’s files in a folder or repository, such that the various configuration files and import packages are all in the top-level directory. | 0% |
| | |  | f11 | The “src layout” deviates from the flat layout by moving the code that is intended to be importable (i.e. import awesome_package, also known as import packages) into a subdirectory. This subdirectory is typically named … | 0% |
| 15 | Par défaut, Python place le dossier courant (ou celui du script) au début de . | `pypa-src-layout` | f14 | The src layout helps avoid this by keeping import packages in a directory separate from the root directory of the project, ensuring that the installed copy is used. | 38% |
| | |  | f11 | The “src layout” deviates from the flat layout by moving the code that is intended to be importable (i.e. import awesome_package, also known as import packages) into a subdirectory. This subdirectory is typically named … | 12% |
| 16 | Il peut donc importer ta copie locale au lieu du paquet installé. | `pypa-src-layout` | f13 | The src layout helps prevent accidental usage of the in-development copy of the code. | 62% |
| | |  | f12 | The src layout requires installation of the project to be able to run its code, and the flat layout does not. | 12% |
| 17 | De plus, en mode développement, des fichiers de la racine comme risquent d'être exposés sur le chemin d'import. | `pypa-src-layout` | f15 | The src layout helps enforce that an editable installation is only able to import files that were meant to be importable. | 30% |
| | |  | f10 | The “flat layout” refers to organising a project’s files in a folder or repository, such that the various configuration files and import packages are all in the top-level directory. | 20% |
| 18 | Dans un **src layout**, tu places le code importable dans un sous-dossier nommé . | `pypa-src-layout` | f11 | The “src layout” deviates from the flat layout by moving the code that is intended to be importable (i.e. import awesome_package, also known as import packages) into a subdirectory. This subdirectory is typically named … | 88% |
| | |  | f12 | The src layout requires installation of the project to be able to run its code, and the flat layout does not. | 38% |
| 19 | Dans , tu crées le dossier de ton package Python avec un fichier (même vide). | `pypa-packaging-projects` | f17 | Creating the file __init__.py is recommended because the existence of an __init__.py file allows users to import the directory as a regular package, even if (as is the case in this tutorial) __init__.py is empty. | 71% |
| | |  | f16 | The directory containing the Python files should match the project name, with any hyphens replaced by underscores. This simplifies the configuration and is more obvious to users who install the package. | 43% |
| 20 | Ce fichier permet à Python de reconnaître le dossier comme un package régulier. | `pypa-packaging-projects` | f17 | Creating the file __init__.py is recommended because the existence of an __init__.py file allows users to import the directory as a regular package, even if (as is the case in this tutorial) __init__.py is empty. | 50% |
| | |  | f16 | The directory containing the Python files should match the project name, with any hyphens replaced by underscores. This simplifies the configuration and is more obvious to users who install the package. | 38% |
| 21 | Par convention, le nom du dossier devrait correspondre au nom du projet, avec des tirets bas ( ) au lieu des tirets ( ), ce qui simplifie la configuration. | `pypa-packaging-projects` | f16 | The directory containing the Python files should match the project name, with any hyphens replaced by underscores. This simplifies the configuration and is more obvious to users who install the package. | 64% |
| | |  | f17 | Creating the file __init__.py is recommended because the existence of an __init__.py file allows users to import the directory as a regular package, even if (as is the case in this tutorial) __init__.py is empty. | 9% |
| 22 | Avec le , Python ne peut plus importer ton code par hasard depuis la racine. | `pypa-src-layout` | f10 | The “flat layout” refers to organising a project’s files in a folder or repository, such that the various configuration files and import packages are all in the top-level directory. | 29% |
| | |  | f12 | The src layout requires installation of the project to be able to run its code, and the flat layout does not. | 29% |
| 23 | Tu es obligé d'installer le paquet pour l'importer. | `pypa-src-layout` | f12 | The src layout requires installation of the project to be able to run its code, and the flat layout does not. | 25% |
| | |  | f13 | The src layout helps prevent accidental usage of the in-development copy of the code. | 25% |
| 24 | Tu testes donc toujours le paquet réellement installé, et seuls les fichiers de sont importables. | `pypa-src-layout` | f10 | The “flat layout” refers to organising a project’s files in a folder or repository, such that the various configuration files and import packages are all in the top-level directory. | 22% |
| | |  | f13 | The src layout helps prevent accidental usage of the in-development copy of the code. | 22% |
| 25 | ### Installation classique ou mode développement ( ) Tu peux installer un projet local avec depuis la racine du dossier (où vit ). | `pip-local-installs` | f18 | You can install local projects by specifying the project path to pip: | 50% |
| | |  | f19 | Editable installs allow you to install your project without copying any files. Instead, the files in the development directory are added to Python’s import path. This approach is well suited for development and is also … | 42% |
| 26 | Deux méthodes existent. | `pip-local-installs` | f18 | You can install local projects by specifying the project path to pip: | 0% |
| | |  | f19 | Editable installs allow you to install your project without copying any files. Instead, the files in the development directory are added to Python’s import path. This approach is well suited for development and is also … | 0% |
| 27 | La première méthode est l'installation classique : (le point désigne le dossier courant). | `pip-local-installs` | f18 | You can install local projects by specifying the project path to pip: | 25% |
| | |  | f19 | Editable installs allow you to install your project without copying any files. Instead, the files in the development directory are added to Python’s import path. This approach is well suited for development and is also … | 25% |
| 28 | Cette méthode convient aux tests en intégration continue (CI) et au déploiement. | `pip-local-installs` | f22 | This is what should be used in CI system and for deployments, since it most closely mirrors how a package would get installed if you build a distribution and installed from it | 33% |
| | |  | f18 | You can install local projects by specifying the project path to pip: | 0% |
| 29 | La seconde méthode est l'**editable install** (installation en mode développement) : . | `pip-local-installs` | f19 | Editable installs allow you to install your project without copying any files. Instead, the files in the development directory are added to Python’s import path. This approach is well suited for development and is also … | 71% |
| | |  | f20 | With an editable install, you only need to perform a re-installation if you change the project metadata (eg: version, what scripts need to be generated etc). | 71% |
| 30 | Au lieu de copier les fichiers, relie directement ton dossier au chemin d'import de Python. | `pip-local-installs` | f19 | Editable installs allow you to install your project without copying any files. Instead, the files in the development directory are added to Python’s import path. This approach is well suited for development and is also … | 78% |
| | |  | f18 | You can install local projects by specifying the project path to pip: | 22% |
| 31 | Concrètement, le moteur de construction génère un fichier de configuration de chemin, que installe dans . | `pypa-src-layout` | f10 | The “flat layout” refers to organising a project’s files in a folder or repository, such that the various configuration files and import packages are all in the top-level directory. | 12% |
| | |  | f14 | The src layout helps avoid this by keeping import packages in a directory separate from the root directory of the project, ensuring that the installed copy is used. | 12% |
| 32 | En mode développement, tu ne relances pas après chaque modification de code Python. | `pip-local-installs` | f19 | Editable installs allow you to install your project without copying any files. Instead, the files in the development directory are added to Python’s import path. This approach is well suited for development and is also … | 38% |
| | |  | f20 | With an editable install, you only need to perform a re-installation if you change the project metadata (eg: version, what scripts need to be generated etc). | 25% |
| 33 | En revanche, tu dois la relancer si les métadonnées de changent. | `pip-local-installs` | f20 | With an editable install, you only need to perform a re-installation if you change the project metadata (eg: version, what scripts need to be generated etc). | 60% |
| | |  | f18 | You can install local projects by specifying the project path to pip: | 0% |
| 34 | C'est le cas pour la version, les dépendances ou les scripts dans . | `pip-local-installs` | f20 | With an editable install, you only need to perform a re-installation if you change the project metadata (eg: version, what scripts need to be generated etc). | 60% |
| | |  | f18 | You can install local projects by specifying the project path to pip: | 0% |
| 35 | Note aussi que des écarts peuvent exister entre installation classique et éditable selon le moteur de construction. | `pip-local-installs` | f21 | It is possible to see behaviour differences between regular installs vs editable installs. These differences depend on the build-backend, and you should check the build-backend documentation for the details. | 50% |
| | |  | f18 | You can install local projects by specifying the project path to pip: | 17% |
| 36 | Pense donc à tester aussi l'installation classique avant de distribuer un paquet. | `pip-local-installs` | f21 | It is possible to see behaviour differences between regular installs vs editable installs. These differences depend on the build-backend, and you should check the build-backend documentation for the details. | 67% |
| | |  | f22 | This is what should be used in CI system and for deployments, since it most closely mirrors how a package would get installed if you build a distribution and installed from it | 22% |
| 37 | Sur Windows natif sans WSL, active l'environnement avec sous PowerShell (ou sous Invite de commandes) et lance . | `pip-local-installs` | f18 | You can install local projects by specifying the project path to pip: | 0% |
| | |  | f19 | Editable installs allow you to install your project without copying any files. Instead, the files in the development directory are added to Python’s import path. This approach is well suited for development and is also … | 0% |

## Termes en gras absents du glossaire

- pyproject.toml
- src layout
- editable install

## Sorties de commande sans date de relevé

- lecon.mdx:107
