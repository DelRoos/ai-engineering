# Tableau des faits — memoire-programme

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Un Ko vaut 1 000 octets, et un Mo 1 000 000 d'octets. | `linux-units` | f11 | Thus, today, MB = 1000000 B and MiB = 1048576 B. | 75% |
| 2 | Cette fonction a une limite : elle compte l'objet seul, sans les objets vers lesquels il renvoie. | `python-sys` | f9 | accounted for, not the memory consumption of objects it refers to. | 67% |
| | |  | f10 | Return the size of an object in bytes. | 11% |
| 3 | Il suit la mémoire que Python réserve pendant que ton code tourne. | `python-tracemalloc` | f1 | The tracemalloc module is a debug tool to trace memory blocks allocated by | 43% |
| | |  | f6 | Take a snapshot of traces of memory blocks allocated by Python. | 29% |
| 4 | ### La mémoire actuelle et le pic renvoie deux nombres, en octets : - la mémoire **actuelle** : ce qui est gardé à cet instant ; - le **pic de mémoire** (*peak*) : la plus grande valeur atteinte depuis le début du suivi. | `python-tracemalloc` | f2 | tracemalloc module as a tuple: (current: int, peak: int). | 24% |
| | |  | f3 | Set the peak size of memory blocks traced by the tracemalloc module to the current size. | 18% |
| 5 | Il fait en général 128 Ko avec Python 3.14, et souvent 4 ou 8 Ko avec Python 3.12. | `python-open-314` | f12 | On most systems, the buffer will typically be 128 kilobytes long. | 80% |
| 6 | Il fait en général 128 Ko avec Python 3.14, et souvent 4 ou 8 Ko avec Python 3.12. | `python-open-312` | f13 | the buffer will typically be 4096 or 8192 bytes long. | 60% |
| 7 | Pour le savoir, prend une photo (*snapshot*) de la mémoire gardée à cet instant. | `python-tracemalloc` | f6 | Take a snapshot of traces of memory blocks allocated by Python. | 50% |
| | |  | f7 | The snapshot does not include memory blocks allocated before the | 25% |
| 8 | Par défaut, WSL 2 ne lui donne que la moitié de la RAM. | `wsl-config` | f14 | 50 % de la mémoire totale sur Windows | 50% |
| 9 | Pour estimer la RAM encore disponible, lance cette commande et lis la colonne : Le suivi a aussi un coût. | `linux-free` | f15 | Estimation of how much memory is available for starting new | 18% |
| 10 | La deuxième fonction ne le bat pas, donc il affiche encore celui de la première. | `python-tracemalloc` | f4 | second_peak would still be the peak from the | 38% |
| | |  | f1 | The tracemalloc module is a debug tool to trace memory blocks allocated by | 0% |

## Termes en gras absents du glossaire

- petit
- octets
- références
- actuelle
- pic de mémoire
- pire
- avant
- Tout dans une liste.
- Une ligne à la fois.
- façon dont le pic évolue
- combien
- encore gardé
- A ne passe pas.
- B passe.
- C passe
- transfert

## Sorties de commande sans date de relevé

- aucune
