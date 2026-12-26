# Exemple 1 : Koffi (HOME = home-koffi)
D=$(cd "$(dirname "$0")/.." && pwd)
. "$D/scripts/commun.sh"
export HOME="$D/home-koffi"
cat > "$HOME/.gitconfig" <<'CFG'
[user]
	name = Koffi Mensah
	email = koffi@example.com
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
echo "# Coopérative de karité de Kara" > README.md
git add README.md
git commit -m "Page d'accueil de la coopérative"
git log --format="%h %an <%ae> %s"
git config --global user.email "ID+koffi-kara-exemple@users.noreply.github.com"
git config --global user.email
git log --format="%h %an <%ae> %s"
git status
git commit --amend --reset-author --no-edit
git log --format="%h %an <%ae> %s"
