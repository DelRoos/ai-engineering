. "$(dirname "$0")/env.sh"
echo "### SYNC (Koffi pousse, puis Sync fork simulé)"
cd $S/pc-koffi/site-karite
echo "Pommade au karité : 1 200 FCFA" >> catalogue.md
git add catalogue.md; git commit -q -m "Ajout de la pommade au catalogue"
git push -q origin main 2>&1
# Sync fork (bouton Update branch) simulé : le fork avance en fast-forward
git -C $AICHA_DIR fetch -q $KOFFI_DIR main:main
cd ~/site-karite
r git switch main
r git pull --ff-only
r git log --oneline -1
