source "$(dirname "$0")/env.sh"
set -u
rm -rf $D/github $D/home-koffi $D/home-aicha $D/serveur $D/err1
mkdir -p $GH/koffi-kara-exemple $GH/aicha-kara-exemple $D/home-koffi $D/home-aicha $D/serveur
echo "=== SETUP (non montré)"
git init -q --bare -b main $GH/koffi-kara-exemple/site-karite.git
export HOME=$D/home-koffi; cd ~
git clone -q git@github.com:koffi-kara-exemple/site-karite.git site-karite 2>&1
cd site-karite; koffi
echo "# Coopérative de karité de Kara" > README.md
printf 'Beurre brut : 2 500 FCFA/kg\nSavon au karité : 800 FCFA\n' > catalogue.md
git add README.md catalogue.md && git commit -q -m "Site de la coopérative de Kara"
git push -q origin main 2>&1
git clone -q --bare $GH/koffi-kara-exemple/site-karite.git $GH/aicha-kara-exemple/site-karite.git
export HOME=$D/home-aicha; cd ~
git clone -q git@github.com:aicha-kara-exemple/site-karite.git site-karite 2>&1
cd site-karite; aicha
git switch -q -c page-points-de-vente
printf '# Points de vente\n\n- Marché de Kara : le samedi, de 7 h à 13 h\n- Boutique de Lomé : du lundi au vendredi\n' > points-de-vente.md
git add points-de-vente.md && git commit -q -m "Ajout de la page des points de vente"
git push -q -u origin page-points-de-vente 2>&1
echo "=== DIFF (ce que montre Files changed, Pro Git : git diff main...branche)"
r git diff main...page-points-de-vente
echo "=== Koffi avance main pendant ce temps (non montré)"
export HOME=$D/home-koffi; cd ~/site-karite
sed -i '' 's/800 FCFA/850 FCFA/' catalogue.md
git commit -q -am "Prix du savon : 850 FCFA"
git push -q origin main 2>&1
echo "=== Commit suggestion sur GitHub (simulé : commit poussé depuis un autre clone du fork)"
cd $D/serveur
git clone -q git@github.com:aicha-kara-exemple/site-karite.git sugg 2>&1
cd sugg; aicha; git switch -q page-points-de-vente
sed -i '' 's/du lundi au vendredi/du lundi au vendredi, de 8 h à 17 h/' points-de-vente.md
git commit -q -am "Horaires de la boutique de Lomé"
git push -q origin page-points-de-vente 2>&1
echo "=== ERR1 : Aïcha oublie git pull (copie de son clone)"
cp -R $D/home-aicha $D/err1
export HOME=$D/err1; cd ~/site-karite
r git switch page-points-de-vente
sed -i '' 's/de 7 h à 13 h/de 6 h à 13 h/' points-de-vente.md
r git add points-de-vente.md
r git commit -m '"Ouverture du marché à 6 h"'
r git push
echo "=== EX2 : réponse d'Aïcha"
export HOME=$D/home-aicha; cd ~/site-karite
r cd \~/site-karite
r git switch page-points-de-vente
r git status
r git pull
r cat points-de-vente.md
sed -i '' 's/de 7 h à 13 h/de 6 h à 13 h/' points-de-vente.md
echo '$ (modification de points-de-vente.md dans l éditeur)'
r git add points-de-vente.md
r git commit -m '"Ouverture du marché à 6 h"'
r git push
r git log --oneline -3
for m in merge squash rebase; do
  echo "=== FUSION $m (simulée sur un serveur)"
  cp -R $GH/koffi-kara-exemple/site-karite.git $D/serveur/origin-$m.git
  cd $D/serveur; rm -rf w-$m; git clone -q origin-$m.git w-$m 2>&1; cd w-$m; koffi
  git fetch -q $GH/aicha-kara-exemple/site-karite.git page-points-de-vente
  case $m in
    merge) git merge -q --no-ff -m "Fusion de la page des points de vente" FETCH_HEAD ;;
    squash) git merge -q --squash FETCH_HEAD >/dev/null; git commit -q -m "Ajout de la page des points de vente" ;;
    rebase) git switch -q -c tmp FETCH_HEAD; git rebase -q main; git switch -q main; git merge -q --ff-only tmp ;;
  esac
  git push -q origin main 2>&1
  rm -rf $D/serveur/k-$m; cp -R $D/home-koffi/site-karite $D/serveur/k-$m
  cd $D/serveur/k-$m; git remote set-url origin $D/serveur/origin-$m.git
  echo "=== POST-$m : Koffi"
  r git pull -q
  r git log --oneline --graph -6
done
