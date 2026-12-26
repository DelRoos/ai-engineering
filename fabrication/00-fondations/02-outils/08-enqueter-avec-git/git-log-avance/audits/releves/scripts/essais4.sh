source <dossier-temporaire>/outils/commun.sh
cd ~/kara-git-log-avance-2
echo "=== MINI 2 (dépôt sans dates, comme chez Awa)"
r 'git log --since="1 day ago" --format="%h %as %an : %s" -- contact.md'
r 'git show 8e050e1:contact.md'
r 'git log --oneline --author="Koffi" --grep="prix"'
