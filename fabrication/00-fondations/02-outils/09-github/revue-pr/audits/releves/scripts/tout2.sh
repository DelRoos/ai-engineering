# Relevé v2 (relecture 1) : messages à l'impératif, dépôt de départ aligné sur 9.3/9.5.
source "$(dirname "$0")/env.sh"
set -u
rm -rf $D/github $D/home-koffi $D/home-aicha $D/serveur $D/err1 $D/github-err1
mkdir -p $GH/koffi-kara-exemple $GH/aicha-kara-exemple $D/home-koffi $D/home-aicha $D/serveur
echo "=== SETUP (non montré)"
git init -q --bare -b main $GH/koffi-kara-exemple/site-karite.git
export HOME=$D/home-koffi; cd ~
git clone -q git@github.com:koffi-kara-exemple/site-karite.git site-karite 2>&1
cd site-karite; koffi
echo "# Coopérative de karité de Kara" > README.md
echo "Bienvenue sur le site de la coopérative de karité de Kara." > index.md
git add README.md index.md && git commit -q -m "Site de la coopérative de Kara"
echo "Beurre brut : 2 500 FCFA/kg" > catalogue.md
git add catalogue.md && git commit -q -m "Ajout du catalogue"
echo "Marché de Kara : samedi, de 7 h à 13 h" > horaires.md
git add horaires.md && git commit -q -m "Horaires du marché"
git push -q origin main 2>&1
git clone -q --bare $GH/koffi-kara-exemple/site-karite.git $GH/aicha-kara-exemple/site-karite.git
export HOME=$D/home-aicha; cd ~
git clone -q git@github.com:aicha-kara-exemple/site-karite.git site-karite 2>&1
cd site-karite; aicha
git switch -q -c page-points-de-vente
echo "# Points de vente" > points-de-vente.md
echo "" >> points-de-vente.md
echo "- Marché de Kara : le samedi, de 7 h à 13 h" >> points-de-vente.md
echo "- Boutique de Lomé : du lundi au vendredi" >> points-de-vente.md
git add points-de-vente.md && git commit -q -m "Ajoute la page des points de vente"
git push -q -u origin page-points-de-vente 2>&1
echo "=== DIFF"
r git diff main...page-points-de-vente
echo "=== Koffi avance main (non montré)"
export HOME=$D/home-koffi; cd ~/site-karite
echo "Savon au karité : 800 FCFA" >> catalogue.md
git commit -q -am "Ajoute le savon au catalogue"
git push -q origin main 2>&1
echo "=== Commit suggestion (simulé)"
cd $D/serveur
git clone -q git@github.com:aicha-kara-exemple/site-karite.git sugg 2>&1
cd sugg; aicha; git switch -q page-points-de-vente
sed -i '' 's/du lundi au vendredi/du lundi au vendredi, de 8 h à 17 h/' points-de-vente.md
git commit -q -am "Ajoute les horaires de la boutique de Lomé"
git push -q origin page-points-de-vente 2>&1
SUGG=$(git rev-parse HEAD)
echo "=== ERR1"
cp -R $D/home-aicha $D/err1
export HOME=$D/err1; cd ~/site-karite
r git switch page-points-de-vente
sed -i '' 's/de 7 h à 13 h/de 6 h à 13 h/' points-de-vente.md
r git add points-de-vente.md
r git commit -m "\"Corrige l'ouverture du marché : 6 h\""
r git push
cp -R $D/github $D/github-err1
export GHROOT=$D/github-err1
echo "=== ERR1-suite"
r git pull
r GIT_EDITOR=true git pull --no-rebase
r cat points-de-vente.md
printf '# Points de vente\n\n- Marché de Kara : le samedi, de 6 h à 13 h\n- Boutique de Lomé : du lundi au vendredi, de 8 h à 17 h\n' > points-de-vente.md
echo '$ (contenu final écrit dans l éditeur, sans marqueurs)'
r git diff --check
r git add points-de-vente.md
r GIT_EDITOR=true git commit
r git push
r git log --oneline --graph -5
unset GHROOT
echo "=== EX2"
export HOME=$D/home-aicha; cd ~/site-karite
r cd \~/site-karite
r git switch page-points-de-vente
r git status
r git pull
r cat points-de-vente.md
sed -i '' 's/de 7 h à 13 h/de 6 h à 13 h/' points-de-vente.md
echo '$ (modification de points-de-vente.md dans l éditeur)'
r git add points-de-vente.md
r git commit -m "\"Corrige l'ouverture du marché : 6 h\""
r git push
r git log --oneline -3
for m in merge squash rebase; do
  echo "=== FUSION $m (simulée)"
  cp -R $GH/koffi-kara-exemple/site-karite.git $D/serveur/origin-$m.git
  cd $D/serveur; rm -rf w-$m; git clone -q origin-$m.git w-$m 2>&1; cd w-$m; koffi
  git fetch -q $GH/aicha-kara-exemple/site-karite.git page-points-de-vente
  case $m in
    merge) git merge -q --no-ff -m "Fusionne la page des points de vente" FETCH_HEAD ;;
    squash) git merge -q --squash FETCH_HEAD >/dev/null; git commit -q -m "Ajoute la page des points de vente" ;;
    rebase) git switch -q -c tmp FETCH_HEAD; git rebase -q main; git switch -q main; git merge -q --ff-only tmp ;;
  esac
  git push -q origin main 2>&1
  rm -rf $D/serveur/k-$m; cp -R $D/home-koffi/site-karite $D/serveur/k-$m
  cd $D/serveur/k-$m; git remote set-url origin $D/serveur/origin-$m.git
  echo "=== POST-$m : Koffi"
  r git pull -q
  r git log --oneline --graph -6
done
echo "=== SUPPRESSION après squash (Aïcha)"
export HOME=$D/home-aicha; cd ~/site-karite
r git push origin --delete page-points-de-vente
r git switch main
r git status
r git branch -d page-points-de-vente
echo "=== (non montré) main d'Aïcha mis à jour avec le main fusionné par squash, puis -d de nouveau"
git fetch -q $D/serveur/origin-squash.git main && git merge -q --ff-only FETCH_HEAD && git log --oneline -1
r git branch -d page-points-de-vente
r git branch -D page-points-de-vente
