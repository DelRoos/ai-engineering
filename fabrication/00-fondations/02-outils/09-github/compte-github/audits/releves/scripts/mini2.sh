# Mini-exercice 2 : Aïcha, nouveau dépôt (HOME = home-aicha, après ex2.sh)
D=$(cd "$(dirname "$0")/.." && pwd)
. "$D/scripts/commun.sh"
export HOME="$D/home-aicha"
set -x
cd ~
git init -b main kara-compte-github-2
cd kara-compte-github-2
echo "# Contact de la coopérative" > contact.md
git add contact.md
git commit -m "Page contact"
git log -1 --format="%ae"
git config --list --show-origin | grep user.email
