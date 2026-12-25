# Relecture expert (étape 8) — `0.2/couper-colonnes`

**Statut global :** Approuvé avec réserves mineures (0 bloquant, 0 majeur, 3 mineurs).

## Vérifications effectuées

1. **Fidélité aux sources** (`audits/tableau-faits.md`, `sources.yaml`, `pages/71a955729b2975b5.txt`) : toutes les affirmations sourcées correspondent aux citations de `man-cut` (GNU Coreutils 9.4), `posix-cut` (POSIX.1-2017) et `rfc-4180`. La distinction GNU `cut` pour `--complement` et `--output-delimiter` est correctement précisée.
2. **Exactitude technique** : toutes les commandes des exemples 1, 2, 3 et des deux encadrés `<Erreur>` ont été exécutées dans Git Bash (`cut` GNU coreutils) et produisent exactement les sorties affichées dans `lecon.mdx`.
3. **Faits sans source** : aucun fait technique non trivial sans renvoi.
4. **Profondeur pédagogique et volume** : 1 710 mots de prose (dans la cible 1 200–2 000 mots), mécanisme pas à pas, analogie du massicot pertinente avec sa limite, 3 exemples complets, 2 erreurs fréquentes, 2 mini-exercices avec raisonnement. Schéma SVG (`assets/couper-colonnes-schema.svg`) lisible, contrasté et sans superposition.
5. **Sécurité, licences et contexte** : aucun secret, aucune commande dangereuse, licences des sources compatibles, ancrage local cohérent (Lomé, Kara, FCFA).
6. **Conformité** (`python outils/contenu.py --lecon 0.2 couper-colonnes ... --executer`) : 0 bloquant, 1 alerte (`phrases-longues`). Les termes en gras (`CSV`, `stdout`, `stdin`, `pipe`) sont bien dans `docs/glossaire.md` ; `délimiteur`, `plage` et `TSV` sont proposés dans `<Vocabulaire>` comme prévu.

## Défauts relevés

- [mineur] `lecon.mdx:11,49,51,119,228` — 6 phrases dépassent la limite de 20 mots fixée par `AGENTS.md` § 5 (21 à 27 mots) — `python outils/contenu.py --lecon 0.2 couper-colonnes ... --executer` signale `alerte phrases-longues [lecon.mdx] : 6 phrase(s) de plus de 20 mots` — scinder ou raccourcir ces 6 phrases pour rester à 20 mots au plus.
- [mineur] `lecon.mdx:137` — légère imprécision entre le texte et l'option citée : « Pour atteindre `Afi`, il faudrait demander le champ 4 (`-f 1,4`). » — `-f 1,4` extrait les champs 1 et 4 (`KAR-01 Afi`), pas uniquement le champ 4 (`-f 4`) — écrire `(-f 4)` ou « les champs 1 et 4 (`-f 1,4`) ».
- [mineur] `lecon.mdx:45` — formulation légèrement plus forte que la norme citée : « un champ CSV qui contient une virgule doit être entouré de guillemets doubles » — `sources.yaml` (`f15`, `rfc-4180`) cite `"Fields containing line breaks (CRLF), double quotes, and commas should be enclosed in double-quotes."` (*should*, recommandation) — remplacer « doit » par « devrait » pour coller strictement à la RFC 4180.

## Faits non vérifiés

- Aucun : les trois sources (`man-cut`, `posix-cut`, `rfc-4180`) et toutes les sorties de commande ont été vérifiées localement.
