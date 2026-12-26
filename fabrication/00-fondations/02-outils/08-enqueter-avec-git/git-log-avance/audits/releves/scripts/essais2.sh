source <dossier-temporaire>/outils/commun.sh
cd ~/kara-git-log-avance
echo "=== STAT"
r 'git log --oneline --stat --author="Aïcha"'
r 'git log --oneline --stat --follow -- catalogue.md'
echo "=== P"
r 'git log -p -S "800 FCFA" -- catalogue.md'
r 'git log --oneline -p -G "Savon"'
r 'git log -p -1 -- catalogue.md'
echo "=== SHOW"
r 'git show ecd5a8d:catalogue.md'
r 'git show 94c0b44:catalogue.md'
r 'git show 94c0b44:produits.md'
r 'git show b529f84:contact.md'
r 'git show 3163e8a:contact.md'
r 'git show 7a7b783 catalogue.md'
r 'git show 7a7b783:catalogue.md'
r 'git status -s'
