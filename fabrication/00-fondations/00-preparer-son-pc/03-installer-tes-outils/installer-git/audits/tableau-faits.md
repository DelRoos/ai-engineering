# Tableau des faits — installer-git

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Sous Linux, on installe Git avec le gestionnaire de paquets de sa distribution. | `progit-installation` | f2 | Si vous voulez installer les outils basiques de Git sur Linux via un installateur binaire, vous pouvez généralement le faire au moyen de l’outil de gestion de paquet fourni avec votre distribution. | 86% |
| | |  | f13 | Notez que c’est un projet nommé Git for Windows (appelé aussi msysGit), qui est séparé de Git lui-même | 29% |
| 2 | Pour Ubuntu, c'est le paquet , dans la version prévue pour ta version d'Ubuntu. | `git-scm-linux` | f1 | For the latest stable version for your release of Debian/Ubuntu | 50% |
| 3 | **Sur Mac**, Apple fournit Git dans ses outils pour développeurs, les Xcode Command Line Tools. | `git-scm-mac` | f3 | Apple ships a binary package of Git with Xcode Command Line Tools. | 70% |
| | |  | f5 | any non-source distributions are provided by third parties, and may not be up to date with the latest source release. | 10% |
| 4 | Si Git manque, macOS te propose de l'installer. | `progit-installation` | f4 | Sur Mavericks (10.9) ou postérieur, vous pouvez simplement essayer de lancer git dans le terminal la première fois. | 40% |
| | |  | f2 | Si vous voulez installer les outils basiques de Git sur Linux via un installateur binaire, vous pouvez généralement le faire au moyen de l’outil de gestion de paquet fourni avec votre distribution. | 20% |
| 5 | Tu peux aussi lancer . | `git-scm-mac` | f3 | Apple ships a binary package of Git with Xcode Command Line Tools. | 0% |
| | |  | f5 | any non-source distributions are provided by third parties, and may not be up to date with the latest source release. | 0% |
| 6 | C'est l'application officielle de Git pour Windows, un projet séparé de Git lui-même. | `progit-installation` | f13 | Notez que c’est un projet nommé Git for Windows (appelé aussi msysGit), qui est séparé de Git lui-même | 100% |
| | |  | f2 | Si vous voulez installer les outils basiques de Git sur Linux via un installateur binaire, vous pouvez généralement le faire au moyen de l’outil de gestion de paquet fourni avec votre distribution. | 11% |
| 7 | Git les y grave, et ils y restent pour toujours. | `progit-premiere-utilisation` | f8 | Encore une fois, cette étape n’est nécessaire qu’une fois si vous passez l’option --global, parce que Git utilisera toujours cette information pour tout ce que votre utilisateur fera sur ce système. | 50% |
| | |  | f6 | La première chose à faire après l’installation de Git est de renseigner votre nom et votre adresse de courriel. | 25% |
| 8 | C'est pourquoi Pro Git, le livre de référence sur Git, en fait la première chose à régler après l'installation. | `progit-premiere-utilisation` | f6 | La première chose à faire après l’installation de Git est de renseigner votre nom et votre adresse de courriel. | 42% |
| | |  | f7 | C’est une information importante car toutes les validations dans Git utilisent cette information et elle est indélébile dans toutes les validations que vous pourrez réaliser : | 17% |
| 9 | Ils gardent l'ancienne adresse. | `github-email-commit` | f11 | Any commits you made prior to changing your commit email address are still associated with your previous email address. | 100% |
| | |  | f10 | Set an email address in Git. You can use your GitHub-provided noreply email address or any email address. | 33% |
| 10 | Grâce à elle, tu ne le fais qu'une fois. | `progit-premiere-utilisation` | f8 | Encore une fois, cette étape n’est nécessaire qu’une fois si vous passez l’option --global, parce que Git utilisera toujours cette information pour tout ce que votre utilisateur fera sur ce système. | 50% |
| | |  | f6 | La première chose à faire après l’installation de Git est de renseigner votre nom et votre adresse de courriel. | 0% |
| 11 | Quand tu enverras tes commits sur GitHub, l'adresse configurée sera visible. | `github-email-commit` | f9 | The new email address you set will be visible in any future commits you push to GitHub from the command line. | 75% |
| | |  | f10 | Set an email address in Git. You can use your GitHub-provided noreply email address or any email address. | 25% |
| 12 | GitHub accepte deux choix : une adresse « noreply » qu'il te fournit, ou n'importe quelle adresse. | `github-email-commit` | f10 | Set an email address in Git. You can use your GitHub-provided noreply email address or any email address. | 50% |
| | |  | f9 | The new email address you set will be visible in any future commits you push to GitHub from the command line. | 10% |
| 13 | Il se ravise : ses commits publics montreraient l'adresse de son employeur à tout le monde. | `github-email-commit` | f9 | The new email address you set will be visible in any future commits you push to GitHub from the command line. | 25% |
| | |  | f10 | Set an email address in Git. You can use your GitHub-provided noreply email address or any email address. | 12% |
| 14 | Et un changement plus tard ne corrigerait pas les anciens commits. | `github-email-commit` | f11 | Any commits you made prior to changing your commit email address are still associated with your previous email address. | 40% |
| | |  | f9 | The new email address you set will be visible in any future commits you push to GitHub from the command line. | 20% |

## Termes en gras absents du glossaire

- Sur Mac
- entre guillemets

## Sorties de commande sans date de relevé

- aucune
