source "$(dirname "$0")/env.sh"
export HOME=$D/home-awa
mkdir -p $HOME $D/github/ton-pseudo
git init -q --bare -b main $D/github/ton-pseudo/kara-github.git && echo "bare ok"
awa() { git config user.name "Awa Exemple"; git config user.email awa@example.com; }
r cd \~
r git init -q -b main kara-github
r cd kara-github
awa
r 'echo "# Coopérative de karité de Kara" > README.md'
r 'echo "Beurre brut : 2 500 FCFA/kg" > catalogue.md'
r git add README.md catalogue.md
r git commit -q -m '"Site de la coopérative de Kara"'
echo "=== MINI2"
r cd \~/kara-github
r git remote add origin git@github.com:ton-pseudo/kara-github.git
r git remote -v
r git push -u origin main
r cd \~
r git clone git@github.com:ton-pseudo/kara-github.git kara-github-aicha
r cd kara-github-aicha
awa
r 'echo "L’équipe de la coopérative de Kara" > equipe.md'
r git add equipe.md
r git commit -m '"Page de l’équipe"'
r git push
r cd \~/kara-github
r git pull
r ls
