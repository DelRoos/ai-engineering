# Suite de l'erreur 1, rejouée sur une copie du « GitHub » local,
# avec la branche du fork remise à l'état d'avant l'exemple 2 (commit de la suggestion).
source "$(dirname "$0")/env.sh"
cp -R $D/github $D/github-err1
git -C $D/github-err1/aicha-kara-exemple/site-karite.git update-ref refs/heads/page-points-de-vente 1f489c6
export GHROOT=$D/github-err1
export HOME=$D/err1; cd ~/site-karite
echo "=== ERR1-suite"
r git log --oneline -2
r git pull
r GIT_EDITOR=true git pull --no-rebase
r git push
r git log --oneline --graph -4
