source "$(dirname "$0")/env.sh"
cd ~/kara-reflog
koffi
echo "=== ERR2a"
r git status
r 'echo "Pommade : 1 500 FCFA" >> catalogue.md'
r git add catalogue.md
r git commit -m '"Ajout de la pommade"'
r git reset --hard HEAD~1
r git reflog -2
echo "=== ERR2b"
r 'echo "Contact : bureau de la coopérative, Kara" > contact.md'
r git add contact.md
r git commit -m '"Page contact"'
r git branch recup HEAD@{1}
r git log --oneline -1 recup
r git reflog -3
echo "=== ERR2c"
P=$(git rev-parse --short HEAD@{2})
r git branch -d recup
r git branch recup $P
r git log --oneline -1 recup
echo "=== ERR2d"
export GIT_EDITOR=true
r git merge recup
r git log --oneline --graph -4
