. "$(dirname "$0")/env.sh"
echo "### ERR2"
cd ~/site-karite
echo "Tarifs 2027 : à venir" > tarifs.md
git add tarifs.md; git commit -q -m "Tarifs 2027"
cd $S/pc-koffi/site-karite
echo "Marché de Kara : samedi, de 7 h à 14 h" > horaires.md
git add horaires.md; git commit -q -m "Horaires du marché jusqu’à 14 h"
git push -q origin main 2>&1
cd ~/site-karite
r git fetch upstream
echo "$ git merge --ff-only upstream/main"; git merge --ff-only upstream/main; c=$?; echo "$ echo \$?"; echo $c
r git log --oneline upstream/main..main
r git status
r git branch page-tarifs
r git reset --hard upstream/main
r git push origin main
r git log --oneline -1 page-tarifs
r git log --oneline -2
