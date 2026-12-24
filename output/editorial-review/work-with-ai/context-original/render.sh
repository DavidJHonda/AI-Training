set -e
cd "$(dirname "$0")"
R=$(cd ../../../.. && pwd)
P="$R/.video-venv/bin/python"
"$P" film.py
"$P" qa.py
"$P" "$R/scripts/video/transition_guard.py" context-matters.mp4 --outdir transitions --boundary 386:cars --boundary 1590:earlier --boundary 1991:question --boundary 2114:memory --boundary 2261:limit --boundary 2417:tray --boundary 2421:five --boundary 2465:sources --boundary 3004:personalization --boundary 3227:code --boundary 3475:saved --boundary 3741:pickup --boundary 3931:projects --boundary 4195:summer --boundary 4390:reuse --boundary 4512:missing --boundary 4740:laptop --boundary 4985:another --boundary 5268:check --boundary 5389:long --boundary 5985:fresh --boundary 6126:closing --boundary 6359:outro
