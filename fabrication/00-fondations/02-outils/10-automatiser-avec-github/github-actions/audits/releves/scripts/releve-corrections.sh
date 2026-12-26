D=<dossier-temporaire>
export HOME=$D/home2 GIT_CONFIG_GLOBAL=$D/gitconfig GIT_CONFIG_NOSYSTEM=1 LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8 TZ=Africa/Lome
r() { echo "$ $*"; eval "$@"; }
git --version; date; mkdir -p ~; cd ~; N=essai-$$; git init -q --bare -b main $N.git; git init -q -b main $N; cd $N
git config user.name "Koffi Mensah"; git config user.email koffi@example.com
echo "# Coopérative de karité de Kara" > index.md; echo "Beurre de karité : 2 500 FCFA le pot" > catalogue.md
git add .; git commit -qm "Pages du site de la coopérative"; git remote add origin ../$N.git; git push -q -u origin main
echo "=== M1 : deux push, deux commits"
r mv index.md accueil.md
r git add index.md accueil.md
r 'git commit -m "Renomme la page d'"'"'accueil"'
r git push; echo "sur le dépôt distant :"; git ls-tree --name-only origin/main
r git revert --no-edit HEAD
r git push; echo "sur le dépôt distant :"; git ls-tree --name-only origin/main; r git status
echo "=== m9 : README"
echo "# Site de la coopérative de Kara" > README.md
r git add README.md; r 'git commit -m "README avec le badge"'; r git push
echo "=== m7 : fichier non enregistré dans un commit"
echo "Marché : samedi" > horaires.md
r cat horaires.md; echo "code $?"; r git status -s; git clone -q ../$N.git ../$N-clone; cd ../$N-clone; r cat horaires.md; cat horaires.md 2>/dev/null; echo "code $?"
echo "=== m8"; echo "Beurre : 12 500 FCFA" | grep "2 500 FCFA"; echo "code $?"
