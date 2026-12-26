source "$(dirname "$0")/env.sh"
G=$D/github/koffi-kara-exemple
mkdir -p $G $D/home-readme $D/prep
echo "=== GITHUB (non montré : dépôt créé avec un README)"
git init -q --bare -b main $G/site-karite-readme.git
( cd $D/prep && git init -q -b main r && cd r && koffi && echo "# site-karite-readme" > README.md && git add README.md && git commit -q -m "Initial commit" && git push -q $G/site-karite-readme.git main ) && echo "readme ok"
export HOME=$D/home-readme
URL=git@github.com:koffi-kara-exemple/site-karite-readme.git
echo "=== LOCAL"
r cd \~
r git init -q -b main kara-github
r cd kara-github
koffi
r 'echo "# Coopérative de karité de Kara" > README.md'
r 'echo "Beurre brut : 2 500 FCFA/kg" > catalogue.md'
r git add README.md catalogue.md
r git commit -q -m '"Site de la coopérative de Kara"'
r git remote add origin $URL
echo "=== PUSH"
r git push -u origin main
echo "=== PULL1"
r git pull --no-rebase
echo "code $?"
echo "=== PULL2"
r git pull --no-rebase origin main
echo "code $?"
echo "=== PULL3"
r git pull --no-rebase --allow-unrelated-histories origin main
echo "code $?"
r git status
echo "=== RESOLUTION"
r 'echo "# Coopérative de karité de Kara" > README.md'
r git add README.md
r GIT_EDITOR=true git commit
r git push -u origin main
r git log --oneline --graph
