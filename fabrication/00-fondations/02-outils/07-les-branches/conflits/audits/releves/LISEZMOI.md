# Relevés de la leçon `conflits` — 25 décembre 2026

- Git 2.54.0 sous macOS, `LC_ALL=C`, dossier personnel simulé (`HOME` temporaire, affiché `/home/awa`).
- Identité Git du dépôt d'essai : Aïcha Diallo <aicha@example.com> (`run-bloc.sh`). Le dépôt des cas `voisines` et `message` est créé par `setup-voisines-et-message.sh` (Aïcha Diallo sur `main`, Koffi Mensah <koffi@example.com> sur la branche). Aucune sortie montrée n'affiche de nom.
- `bloc-depart.sh` : le bloc de départ de la leçon, exécuté tel quel par `run-bloc.sh` (seule adaptation : `sed -i` devient `sed -i ''`, sed BSD de macOS).
- Chaque commande montrée est relevée dans un pseudo-terminal : `script -q /dev/null bash -c "git --no-pager -c color.ui=never …"`, `\r` et `^D` retirés.
- `releve-principal.txt` : exemples 1, 2, 3 et erreur « Committing is not possible ».
- `releve-oubli.txt` : `git add` accepte un fichier avec marqueurs ; `git diff --staged --check`.
- `releve-espaces.txt` : `git diff --check` sur espaces en fin de ligne et fins de ligne CRLF ; le commit passe quand même.
- `releve-voisines.txt` : deux lignes qui se touchent → conflit ; une ligne inchangée entre elles → fusion sans conflit.
- `releve-message.txt` : message préparé par `git commit` sans `-m` (`Merge branch 'ajout-pot'`).
