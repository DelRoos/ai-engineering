# Journal de production — `0.2/alias-config`

## Plan

- **Décisions** :
  - Couvrir toutes les notions demandées : `alias`, `unalias`, durée de vie en mémoire du shell, `~/.bashrc`, `source ~/.bashrc` (et `. ~/.bashrc`), pièges (écraser une commande existante + `type` + `\commande`, guillemets simples vs doubles, `~/.bashrc` vs `~/.profile` / `~/.bash_profile` et `~/.zshrc` sur macOS).
  - Utiliser le fil rouge de Koffi et Aïcha à Lomé sur le site de la coopérative de karité de Kara.
  - Utiliser `type` (sourcé dans `Bash-Builtins.html`) pour montrer comment vérifier qu'un nom n'écrase pas une commande existante avant de créer un alias.
- **Écarté** :
  - Les fonctions shell avec arguments : seulement mentionnées brièvement comme alternative quand un alias ne suffit pas (car les fonctions shell sont vues au chapitre 4 `fonctions-shell`).
  - L'édition avec `nano` en détail : on mentionne qu'on peut ajouter une ligne avec `echo '...' >> ~/.bashrc` ou un éditeur comme VS Code (`nano` est une leçon ultérieure du chapitre 3).
- **Doutes** :
  - Aucun doute sur les faits bash/zsh, tous vérifiés dans le manuel officiel GNU Bash et la documentation Apple Support.

## Rédaction

- **Décisions** :
  - Fil rouge : Koffi et Aïcha à Lomé sur le site de la coopérative de karité de Kara, avec `tk` (`python3 -m pytest -v`) et le dossier `/tmp/karite_a` / `/tmp/karite_b`.
  - Analogie de l'ardoise sur le comptoir vs le cahier de consignes dans le tiroir, avec la limite sur la mise à jour (`source ~/.bashrc`).
  - Schéma SVG en 2 lignes (alias temporaire en mémoire vs alias permanent dans `~/.bashrc` rechargé par `source` ou à l'ouverture).
  - Corrections post-relecture expert (`audits/relecture-1-expert.md`) : ajout de `f19` et `f20` dans `sources.yaml`, reformulation de `~/.bash_profile` selon `f11`, passage des emphases en italique, exemple d'erreur sur `tk` avec les 3 lignes exactes, uniformisation des notes avec `(anglais)`.
- **Écarté** :
  - Syntaxe détaillée des fonctions shell (chapitre 4) et édition dans `nano` (leçon ultérieure du chapitre 3).
- **Doutes** :
  - Aucun.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Lorsque tu valides une ligne dans **bash**… » | f1 |
| « Pour créer un alias, tu utilises la commande interne `alias`… » | f3 |
| « Ensuite, un nom d'alias ne peut pas contenir de slash… » | f19 |
| « Pour voir tous les alias actifs… » | f3 |
| « Pour supprimer un alias devenu inutile… » | f4 |
| « En revanche, un alias ne sait pas insérer d'arguments… » | f6 |
| « De plus, bash lit la ligne entière avant de l'exécuter… » | f8 |
| « Note aussi que dans un script shell (mode non interactif)… » | f7 |
| « À chaque fois que bash démarre comme shell interactif classique… » | f9 |
| « La commande `source` (et son équivalent plus court `. ~/.bashrc`… » | f12, f13 |
| « Si tu crées un alias nommé `ls='ls -F'`… » | f5 |
| « Avant de choisir un nom court, vérifie s'il est libre avec `type -t nom`… » | f14 |
| « Si un alias masque une commande, place un antislash devant son nom… » | f20 |
| « Les guillemets simples conservent la valeur littérale… » | f15 |
| « À l'inverse, dans des guillemets doubles, le signe `$`… » | f16 |
| « Sous Linux ou WSL, bash distingue deux modes de démarrage… » | f9, f10 |
| « En pratique, `~/.bash_profile` contient typiquement… » | f11 |
| « Enfin, si tu travailles sur un Mac récent… » | f17, f18 |
