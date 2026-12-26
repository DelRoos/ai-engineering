# Exemple 2 : Aïcha (HOME = home-aicha), réglage local oublié
D=$(cd "$(dirname "$0")/.." && pwd)
. "$D/scripts/commun.sh"
export HOME="$D/home-aicha"
cat > "$HOME/.gitconfig" <<'CFG'
[user]
	name = Aïcha Diallo
	email = aicha@example.com
[init]
	defaultBranch = main
[color]
	ui = never
[core]
	pager = cat
CFG
set -x
cd ~
git init -b main kara-compte-github
cd kara-compte-github
git config user.email "aicha@example.com"
echo "# Coopérative de karité de Kara" > README.md
git add README.md
git commit -m "Page d'accueil de la coopérative"
git config --global user.email "ID+aicha-kara-exemple@users.noreply.github.com"
git config user.email
git config --list --show-origin | grep user.email
git config unset --local user.email
git config user.email
git config --list --show-origin | grep user.email
git status
git commit --amend --reset-author --no-edit
git log --format="%h %an <%ae> %s"
