# Tableau des faits — hors-ligne

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Le cache de : utile, mais insuffisant hors ligne Par défaut, garde un **cache** sur ton disque. | `pip-caching` | f1 | Pip provides an on-by-default caching, designed to reduce the amount of time spent on duplicate downloads and builds. | 22% |
| | |  | f2 | While this cache attempts to minimize network activity, it does not prevent network access altogether. | 22% |
| 2 | Il évite ainsi de retélécharger ou recompiler les mêmes packages plusieurs fois. | `pip-caching` | f1 | Pip provides an on-by-default caching, designed to reduce the amount of time spent on duplicate downloads and builds. | 0% |
| | |  | f2 | While this cache attempts to minimize network activity, it does not prevent network access altogether. | 0% |
| 3 | Tu peux voir où se trouve ce dossier avec . | `pip-caching` | f3 | You can use pip cache dir to get the cache directory that pip is currently configured to use. | 25% |
| | |  | f1 | Pip provides an on-by-default caching, designed to reduce the amount of time spent on duplicate downloads and builds. | 0% |
| 4 | Sous Linux (et dans Ubuntu sous WSL), il est rangé dans . | `pip-caching` | f1 | Pip provides an on-by-default caching, designed to reduce the amount of time spent on duplicate downloads and builds. | 0% |
| | |  | f2 | While this cache attempts to minimize network activity, it does not prevent network access altogether. | 0% |
| 5 | Sur Mac, il se trouve dans . | `pip-caching` | f1 | Pip provides an on-by-default caching, designed to reduce the amount of time spent on duplicate downloads and builds. | 0% |
| | |  | f2 | While this cache attempts to minimize network activity, it does not prevent network access altogether. | 0% |
| 6 | Ce cache réduit le trafic réseau, mais il n'empêche pas tout accès à Internet. | `pip-caching` | f2 | While this cache attempts to minimize network activity, it does not prevent network access altogether. | 89% |
| | |  | f1 | Pip provides an on-by-default caching, designed to reduce the amount of time spent on duplicate downloads and builds. | 11% |
| 7 | ### Préparer une vraie réserve hors ligne avec Pour recréer un jour **sans aucune connexion**, utilise tant que tu es sur Wi-Fi. | `pip-download` | f5 | This directory can later be passed as the value to pip install --find-links to facilitate offline or locked down package installation. | 18% |
| | |  | f4 | pip download does the same resolution and downloading as pip install, but instead of installing the dependencies, it collects the downloaded distributions into the directory provided | 0% |
| 8 | Cette commande télécharge les archives des packages dans un dossier, sans rien installer. | `pip-download` | f4 | pip download does the same resolution and downloading as pip install, but instead of installing the dependencies, it collects the downloaded distributions into the directory provided | 57% |
| | |  | f5 | This directory can later be passed as the value to pip install --find-links to facilitate offline or locked down package installation. | 43% |
| 9 | - (ou ) lui dit de chercher les archives dans . | `pip-download` | f4 | pip download does the same resolution and downloading as pip install, but instead of installing the dependencies, it collects the downloaded distributions into the directory provided | 0% |
| | |  | f5 | This directory can later be passed as the value to pip install --find-links to facilitate offline or locked down package installation. | 0% |
| 10 | - (ou ) lui dit de chercher les archives dans . | `pip-install` | f6 | If a local path or file:// URL that’s a directory, then look for archives in the directory listing. | 25% |
| 11 | Utilise le même système et la même version de Python que ton ordinateur. | `pip-download` | f4 | pip download does the same resolution and downloading as pip install, but instead of installing the dependencies, it collects the downloaded distributions into the directory provided | 0% |
| | |  | f5 | This directory can later be passed as the value to pip install --find-links to facilitate offline or locked down package installation. | 0% |
| 12 | Certains packages contiennent du code compilé pour un système précis (Linux x64, macOS ou Windows). | `pip-download` | f4 | pip download does the same resolution and downloading as pip install, but instead of installing the dependencies, it collects the downloaded distributions into the directory provided | 9% |
| | |  | f5 | This directory can later be passed as the value to pip install --find-links to facilitate offline or locked down package installation. | 9% |
| 13 | **Cause** : même avec un cache dans , contacte PyPI par défaut. | `pip-caching` | f2 | While this cache attempts to minimize network activity, it does not prevent network access altogether. | 50% |
| | |  | f1 | Pip provides an on-by-default caching, designed to reduce the amount of time spent on duplicate downloads and builds. | 33% |
| 14 | Tu pourras ensuite installer hors ligne avec . | `pip-download` | f5 | This directory can later be passed as the value to pip install --find-links to facilitate offline or locked down package installation. | 80% |
| | |  | f4 | pip download does the same resolution and downloading as pip install, but instead of installing the dependencies, it collects the downloaded distributions into the directory provided | 20% |

## Termes en gras absents du glossaire

- Sans Internet
- Avec Internet
- sans aucune connexion
- Regroupe les téléchargements sur Wi-Fi
- Ne coupe pas un téléchargement en cours
- Évite de recloner
- Ne supprime pas `.venv` inutilement
- Surveille le partage de connexion
- hors ligne

## Sorties de commande sans date de relevé

- aucune
