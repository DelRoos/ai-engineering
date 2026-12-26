source <dossier-temporaire>/outils/commun.sh
cd ~/kara-git-log-avance
echo "=== AR"
r 'git log -2 --format="%h %ar : %s"'
r 'git log --oneline -i --author="aïcha"'
echo "=== STATUS APRES SHOW"
r 'git show ecd5a8d:catalogue.md'
r 'git status -s'
echo "=== EXEMPLE 1"
r 'git log --format="%h %as %an : %s"'
r 'git log --format="%h %as %an : %s" --since="2026-12-05" --until="2026-12-16"'
r 'git log --oneline --author="Aïcha"'
echo "=== EXEMPLE 2"
r 'git log --oneline -S "800 FCFA"'
r 'git show ecd5a8d:catalogue.md'
echo "=== EXEMPLE 3"
r 'git log --oneline -- catalogue.md'
r 'git log --oneline --stat --follow -- catalogue.md'
echo "=== ERREUR 1"
r 'git log --oneline -S "Savon"'
r 'git log --oneline -G "Savon"'
echo "=== ERREUR 2"
r 'git show 94c0b44:catalogue.md'
r 'git show 94c0b44:produits.md'
echo "=== P"
r 'git log -p -1 -- catalogue.md'
