# Erreur 2 : --amend sans --reset-author (HOME = home-koffi-err)
D=$(cd "$(dirname "$0")/.." && pwd)
. "$D/scripts/commun.sh"
export HOME="$D/home-koffi-err"
mkdir -p "$HOME"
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
echo "Horaires du marché de Kara : samedi" > horaires.md
git add horaires.md
git commit -m "Horaires du marché"
git config --global user.email "ID+koffi-kara-exemple@users.noreply.github.com"
git status
git commit --amend --no-edit
git log --format="%h %an <%ae> %s"
git commit --amend --reset-author --no-edit
git log --format="%h %an <%ae> %s"
