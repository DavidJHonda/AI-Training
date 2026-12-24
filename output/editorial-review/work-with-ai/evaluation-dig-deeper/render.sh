set -e
cd "$(dirname "$0")"
R=$(cd ../../../.. && pwd)
P="$R/.video-venv/bin/python"
"$P" film.py
"$P" qa.py
"$P" "$R/scripts/video/transition_guard.py" evaluation-matters.mp4 --outdir transitions --boundary 336:fit --boundary 549:misses --boundary 751:hold --boundary 785:questions --boundary 1035:steps --boundary 1749:review --boundary 1837:read --boundary 2076:understand --boundary 2413:validate --boundary 2736:recap --boundary 3067:deeper --boundary 3269:task --boundary 3500:balance --boundary 3793:checks --boundary 3966:sources --boundary 4382:challenge --boundary 4828:tickets --boundary 5118:move --boundary 5258:use --boundary 5414:fix --boundary 5631:walk --boundary 5857:closing --boundary 6127:outro
