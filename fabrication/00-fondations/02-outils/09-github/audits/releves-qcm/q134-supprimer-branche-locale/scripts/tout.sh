# Copie de branches-distantes/audits/releves/scripts/tout.sh (leçon 9.4) pour le QCM q134.
# Changements : page-produits -> page-produits, produits.md -> produits.md, message « Page des produits » ;
# copies ERR1, ERR2, MINI1, MINI2 retirées ; à la fin, les trois façons de supprimer la branche locale.
source "$(dirname "$0")/env.sh"
K=\~/kara-branches-distantes
copie() { rm -rf "$HOME/$1"; cp -R "$HOME/kara-branches-distantes" "$HOME/$1"; for d in koffi aicha; do git -C "$HOME/$1/$d" remote set-url origin "$HOME/$1/github.git"; done; }
echo "=== SETUP"
r cd \~
r mkdir kara-branches-distantes
r cd kara-branches-distantes
r git init --bare -b main github.git
r git init -b main koffi
r cd koffi
koffi
r 'echo "# Coopérative de karité de Kara" > README.md'
r git add README.md
r git commit -m '"Accueil du site de la coopérative"'
r git remote add origin \~/kara-branches-distantes/github.git
r git push -u origin main
r cd ..
r git clone github.git aicha
cd aicha; aicha; cd ..
echo "=== EX1a (Aicha pousse)"
r cd \~/kara-branches-distantes/aicha
r 'echo "Marché de Kara : samedi, de 7 h à 13 h" > horaires.md'
r git add horaires.md
r git commit -m '"Horaires du marché"'
r git push
echo "=== EX1b (Koffi)"
r cd \~/kara-branches-distantes/koffi
r git status
r git fetch
r git status
r git log --oneline main..origin/main
r cat horaires.md
r git merge origin/main
r cat horaires.md
echo "=== EX2a (Aicha branche)"
r cd \~/kara-branches-distantes/aicha
r git switch -c page-produits
r 'echo "Beurre de karité, savon et pommade" > produits.md'
r git add produits.md
r git commit -m '"Page des produits"'
r git push -u origin page-produits
echo "=== EX2b (Koffi)"
r cd \~/kara-branches-distantes/koffi
r git fetch
r git branch -r
r git switch page-produits
r git branch -vv
echo "=== EX3a (Aicha fusionne et supprime)"
r cd \~/kara-branches-distantes/aicha
r git switch main
r git merge page-produits
r git push
r git status
r git fetch
r git log --oneline origin/main..origin/page-produits
r git push origin --delete page-produits
r git branch -d page-produits
r git branch -a
echo "=== EX3b (Koffi nettoie, QCM q134)"
r cd \~/kara-branches-distantes/koffi
r git fetch --prune
r git branch -vv
echo "=== Q134 essai 1 : supprimer tout de suite"
r git branch -d page-produits
echo "=== Q134 essai 2 : supprimer la branche distante"
r git push origin --delete page-produits
echo "=== Q134 essai 3 : main, puis supprimer"
r git switch main
r git branch -d page-produits
echo "=== Q134 essai 4 : main, pull, puis supprimer"
r git pull
r git branch -d page-produits
r git branch -a
echo "=== FIN"
r git --version
