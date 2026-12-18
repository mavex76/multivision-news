#!/bin/zsh
# Eseguito dal Mac ogni 4 ore: aggiorna le dirette YouTube e pubblica il file su GitHub Pages
export PATH=/opt/homebrew/bin:/usr/bin:/bin
cd "$(dirname "$0")" || exit 1
git pull -q --rebase
/usr/bin/python3 aggiorna_yt.py
git add yt.json
git commit -q -m "Aggiorna dirette YouTube dal Mac" && git push -q
exit 0
