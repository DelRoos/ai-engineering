# Relecture élève : suppression locale de la branche après le squash, deux cas.
# État reconstruit (non montré) à partir de la fin de tout2.sh : branche locale
# page-points-de-vente remise sur 732cdae avec son suivi, main d'Aïcha remis sur origin/main,
# branche du fork recréée. « Delete branch » de GitHub = suppression de la branche dans le dépôt nu.
source "$(dirname "$0")/env.sh"
FORK=$GH/aicha-kara-exemple/site-karite.git
export HOME=$D/home-aicha; cd ~/site-karite
SHA=$(git rev-parse 732cdae)
git update-ref refs/heads/page-points-de-vente $SHA 2>/dev/null || git branch page-points-de-vente $SHA
git -C $FORK update-ref refs/heads/page-points-de-vente $SHA
git update-ref refs/remotes/origin/page-points-de-vente $SHA
git switch -q page-points-de-vente
git branch -q -u origin/page-points-de-vente
git update-ref refs/heads/main $(git rev-parse origin/main)
echo "=== état de départ (non montré)"; git status -sb | head -1; git log --oneline -1 main
for cas in A B C; do
  rm -rf $D/supp-$cas $D/gh-$cas; cp -R $D/home-aicha $D/supp-$cas; cp -R $D/github $D/gh-$cas
  git -C $D/gh-$cas/aicha-kara-exemple/site-karite.git update-ref -d refs/heads/page-points-de-vente
done
export GHROOT=$D/gh-C HOME=$D/supp-C; cd ~/site-karite
echo "=== CAS C : -D sans git switch main"
r git status
r git branch -D page-points-de-vente
export GHROOT=$D/gh-A HOME=$D/supp-A; cd ~/site-karite
echo "=== CAS A : Delete branch sur GitHub, sans fetch"
r git switch main
r git branch -d page-points-de-vente
export GHROOT=$D/gh-B HOME=$D/supp-B; cd ~/site-karite
echo "=== CAS B : avec git fetch --prune"
r git switch main
r git fetch --prune
r git branch -d page-points-de-vente
r git status
r git branch -D page-points-de-vente
