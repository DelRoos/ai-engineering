source "$(dirname "$0")/env.sh"
export HOME=$D/home
URL=git@github.com:koffi-kara-exemple/site-karite.git
echo "=== ERR2 (nom du dépôt mal tapé)"
r cd \~
r git init -b main kara-github-faute2
r cd kara-github-faute2
koffi
r 'echo "# Essai" > README.md'
r git add README.md
r git commit -q -m '"Essai"'
r git remote add origin git@github.com:koffi-kara-exemple/site-karitte.git
r git remote add origin $URL
r git remote set-url origin $URL
r git remote -v
