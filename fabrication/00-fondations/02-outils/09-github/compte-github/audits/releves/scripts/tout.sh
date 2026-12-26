D=$(cd "$(dirname "$0")/.." && pwd)
rm -rf "$D/home-koffi/kara-compte-github" "$D/home-aicha/kara-compte-github" "$D/home-aicha/kara-compte-github-2"
echo "### git --version"; git --version
echo "### EX1"; bash "$D/scripts/ex1.sh" 2>&1
echo "### EX2"; bash "$D/scripts/ex2.sh" 2>&1
echo "### MINI2"; bash "$D/scripts/mini2.sh" 2>&1
rm -rf "$D/home-koffi-err"
echo "### ERR2"; bash "$D/scripts/err2.sh" 2>&1
