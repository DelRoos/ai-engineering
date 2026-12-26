# Tableau des faits — github-pages

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | GitHub en offre un, gratuit, pour tout dépôt public. | `gh-pages-presentation` | f1 | GitHub Pages is a static site hosting service that takes HTML, CSS, and JavaScript files straight from a repository on GitHub, optionally runs the files through a build process, and publishes a website. | 33% |
| | |  | f2 | GitHub Pages is available in public repositories with GitHub Free and GitHub Free for organizations | 33% |
| 2 | Il prend les fichiers d'un dépôt et les publie en site statique. | `gh-pages-presentation` | f1 | GitHub Pages is a static site hosting service that takes HTML, CSS, and JavaScript files straight from a repository on GitHub, optionally runs the files through a build process, and publishes a website. | 100% |
| | |  | f3 | Must be stored in a repository named <owner>.github.io, where <owner> is the personal or organization account name | 29% |
| 3 | GitHub Pages n'exécute pas Python pour les visiteurs. | `gh-pages-creer` | f15 | GitHub Pages does not support server-side languages such as PHP, Ruby, or Python. | 80% |
| | |  | f7 | GitHub Pages sites are publicly available on the internet, even if the repository for the site is private (if your plan or organization allows it). | 40% |
| 4 | Le dossier est soit la racine du dépôt, notée , soit . | `gh-pages-source` | f22 | the source folder can either be the root of the repository (/) on the source branch or a /docs folder on the source branch. | 40% |
| | |  | f23 | Whenever changes are pushed to the source branch, the changes in the source folder will be published to your GitHub Pages site. | 20% |
| 5 | Avec , tous les fichiers statiques que tu pousses peuvent se retrouver en ligne. | `gh-pages-creer` | f20 | GitHub Pages publishes any static files that you push to your repository. | 43% |
| | |  | f7 | GitHub Pages sites are publicly available on the internet, even if the repository for the site is private (if your plan or organization allows it). | 0% |
| 6 | Ensuite, chaque push sur cette branche publie les changements du dossier. | `gh-pages-source` | f23 | Whenever changes are pushed to the source branch, the changes in the source folder will be published to your GitHub Pages site. | 86% |
| | |  | f22 | the source folder can either be the root of the repository (/) on the source branch or a /docs folder on the source branch. | 29% |
| 7 | C'est un workflow GitHub Actions qui fait ce travail. | `gh-pages-creer` | f11 | Your GitHub Pages site is built and deployed with a GitHub Actions workflow. | 50% |
| | |  | f7 | GitHub Pages sites are publicly available on the internet, even if the repository for the site is private (if your plan or organization allows it). | 17% |
| 8 | Il utilise Jekyll, un programme qui lit des fichiers Markdown ou HTML et en fait un site complet. | `gh-pages-jekyll` | f39 | Jekyll takes Markdown and HTML files and creates a complete static website based on your choice of layouts. | 60% |
| | |  | f40 | GitHub Pages uses plugins that are enabled by default and cannot be disabled: | 10% |
| 9 | Un fichier devient ainsi la page . | `gh-pages-creer` | f17 | you create a new file called /about/contact-us.md on the gh-pages branch, the file will be available at https://<user>.github.io/<repository>/about/contact-us.html | 50% |
| | |  | f9 | GitHub Pages will look for an index.html, index.md, or README.md file as the entry file for your site. | 25% |
| 10 | Pour un site qui demande un autre outil que Jekyll, on écrit son propre workflow de publication. | `gh-pages-source` | f30 | If you want to use a build process other than Jekyll or you do not want a dedicated branch to hold your compiled static files, we recommend that you write a GitHub Actions workflow to publish your site. | 56% |
| | |  | f21 | If you do not need any control over the build process for your site, we recommend that you publish your site when changes are pushed to a specific branch. | 22% |
| 11 | Ce fichier doit se trouver au premier niveau du dossier source, pas dans un sous-dossier. | `gh-pages-creer` | f10 | If your publishing source is a branch and folder, the entry file must be at the top level of the source folder on the source branch. | 75% |
| | |  | f9 | GitHub Pages will look for an index.html, index.md, or README.md file as the entry file for your site. | 12% |
| 12 | Le sert d'accueil seulement si le site n'a pas de fichier index. | `jekyll-readme-index` | f47 | If you have a readme file, and your site doesn't otherwise have an index file, this plugin instructs Jekyll to use the readme as the site's index. | 86% |
| 13 | ### Prédire l'adresse de chaque page L'adresse d'un site de projet a toujours la même forme : Le nom du dépôt en fait partie : retiens-le, il explique beaucoup de pannes. | `gh-pages-presentation` | f4 | http(s)://<owner>.github.io/<repositoryname> | 22% |
| | |  | f5 | When a GitHub Pages site is visited, the visitor's IP address is logged and stored for security purposes, regardless of whether the visitor has signed into GitHub or not. | 22% |
| 14 | Ensuite, les pages gardent l'organisation de tes dossiers. | `gh-pages-creer` | f16 | Each file will be available on your site in the same directory structure as your publishing source. | 40% |
| | |  | f7 | GitHub Pages sites are publicly available on the internet, even if the repository for the site is private (if your plan or organization allows it). | 20% |
| 15 | Un dépôt nommé , en minuscules, donne le site de ton compte. | `gh-pages-creer` | f18 | If your user or organization name contains uppercase letters, you must lowercase the letters. | 50% |
| | |  | f51 | If the account that owns the repository uses GitHub Free or GitHub Free for organizations, the repository must be public. | 50% |
| 16 | Son adresse est alors , sans nom de dépôt. | `gh-pages-presentation` | f1 | GitHub Pages is a static site hosting service that takes HTML, CSS, and JavaScript files straight from a repository on GitHub, optionally runs the files through a build process, and publishes a website. | 25% |
| | |  | f3 | Must be stored in a repository named <owner>.github.io, where <owner> is the personal or organization account name | 25% |
| 17 | Avec un compte gratuit, le dépôt du site doit être public. | `gh-pages-creer` | f51 | If the account that owns the repository uses GitHub Free or GitHub Free for organizations, the repository must be public. | 100% |
| | |  | f7 | GitHub Pages sites are publicly available on the internet, even if the repository for the site is private (if your plan or organization allows it). | 43% |
| 18 | Active GitHub Pages sur la page du dépôt : 1. | `gh-pages-source` | f23 | Whenever changes are pushed to the source branch, the changes in the source folder will be published to your GitHub Pages site. | 40% |
| | |  | f24 | Under your repository name, click Settings. If you cannot see the "Settings" tab, select the dropdown menu, then click Settings. | 20% |
| 19 | (Interface décrite d'après la documentation de GitHub, décembre 2026.) La publication peut prendre jusqu'à 10 minutes après un push. | `gh-pages-creer` | f13 | It can take up to 10 minutes for changes to your site to publish after you push the changes to GitHub. | 57% |
| | |  | f20 | GitHub Pages publishes any static files that you push to your repository. | 14% |
| 20 | Sous « GitHub Pages », le bouton « Visit site » ouvre ton site. | `gh-pages-creer` | f12 | To see your published site, under "GitHub Pages," click Visit site. | 71% |
| | |  | f7 | GitHub Pages sites are publicly available on the internet, even if the repository for the site is private (if your plan or organization allows it). | 43% |
| 21 | L'onglet « Actions » du dépôt montre l'exécution du workflow. | `gh-runs` | f45 | Under your repository name, click Actions. | 67% |
| 22 | L'onglet « Actions » du dépôt montre l'exécution du workflow. | `gh-pages-erreurs-build` | f42 | To find potential build errors, you can check the workflow run for your GitHub Pages site by reviewing your repository's workflow runs. | 33% |
| | |  | f41 | If the build fails, you'll receive an email at your primary email address. | 0% |
| 23 | Si la construction échoue, GitHub t'envoie aussi un e-mail. | `gh-pages-erreurs-build` | f41 | If the build fails, you'll receive an email at your primary email address. | 67% |
| | |  | f42 | To find potential build errors, you can check the workflow run for your GitHub Pages site by reviewing your repository's workflow runs. | 33% |
| 24 | Pendant la construction, GitHub Pages remplace par dans les liens relatifs. | `jekyll-relative-links` | f46 | While that would render as a valid link on GitHub.com, it would not be a valid link on Pages. Instead, this plugin converts that link to: | 57% |
| 25 | Ce réglage est toujours actif. | `gh-pages-jekyll` | f39 | Jekyll takes Markdown and HTML files and creates a complete static website based on your choice of layouts. | 0% |
| | |  | f40 | GitHub Pages uses plugins that are enabled by default and cannot be disabled: | 0% |
| 26 | Mais si le lien commence par , il repart du sommet du serveur. | `mdn-url` | f48 | If the path part of the URL starts with the / character, the browser will fetch that resource from the top root of the server, without reference to the context given by the current document. | 67% |
| | |  | f49 | Because the browser already has the document's own URL, it can use this information to fill in the missing parts of any URL available inside that document. | 17% |
| 27 | La fonction reçoit l'adresse d'une page et un lien, puis renvoie l'adresse complète. | `python-urljoin` | f50 | Construct a full (“absolute”) URL by combining a “base URL” (base) with | 33% |
| 28 | Un site GitHub Pages est lisible par tout Internet. | `gh-pages-creer` | f7 | GitHub Pages sites are publicly available on the internet, even if the repository for the site is private (if your plan or organization allows it). | 67% |
| | |  | f9 | GitHub Pages will look for an index.html, index.md, or README.md file as the entry file for your site. | 50% |
| 29 | GitHub enregistre aussi l'adresse IP des visiteurs, pour la sécurité. | `gh-pages-presentation` | f5 | When a GitHub Pages site is visited, the visitor's IP address is logged and stored for security purposes, regardless of whether the visitor has signed into GitHub or not. | 50% |
| | |  | f4 | http(s)://<owner>.github.io/<repositoryname> | 33% |
| 30 | N'y fais jamais envoyer un mot de passe ou un numéro de carte. | `gh-pages-limites` | f32 | GitHub Pages sites shouldn't be used for sensitive transactions like sending passwords or credit card numbers. | 38% |
| | |  | f31 | GitHub Pages is not intended for or allowed to be used as a free web-hosting service to run your online business, e-commerce site, or any other website that is primarily directed at either facilitating commercial transa… | 0% |
| 31 | Son trafic doit rester sous 100 Go par mois, une limite que GitHub applique avec souplesse. | `gh-pages-limites` | f34 | GitHub Pages sites have a soft bandwidth limit of 100 GB per month. | 50% |
| | |  | f32 | GitHub Pages sites shouldn't be used for sensitive transactions like sending passwords or credit card numbers. | 20% |
| 32 | Un nouveau commit poussé sur la branche source peut remettre le site en ligne. | `gh-pages-retirer` | f54 | Commit to your publishing source to create a new deployment. | 33% |
| | |  | f43 | When you unpublish your site, your current deployment is removed and the site will no longer be available. Any existing repository settings or content will not be affected. | 11% |
| 33 | Vérifie que l'adresse e-mail de ton compte est confirmée. | `gh-pages-creer` | f19 | make sure someone with admin permissions and a verified email address has pushed to the publishing source. | 20% |
| | |  | f51 | If the account that owns the repository uses GitHub Free or GitHub Free for organizations, the repository must be public. | 20% |
| 34 | Son nom est en minuscules, car ne marche pas. | `gh-pages-404` | f35 | The name of the index.html file is case sensitive. For example, Index.html will not work. | 50% |
| | |  | f36 | The entry file must be at the top level of your chosen publishing source. | 0% |
| 35 | GitHub a peut-être une panne : regarde sa [page d'état (anglais)](https://www.githubstatus.com/). | `gh-pages-404` | f37 | If you see a 404 error while building a GitHub Pages site, first check GitHub's Status page for any active incidents. | 25% |
| | |  | f38 | The branch you are using to publish your site must be the main or default branch. | 8% |

## Termes en gras absents du glossaire

- site statique
- GitHub Pages

## Sorties de commande sans date de relevé

- aucune
