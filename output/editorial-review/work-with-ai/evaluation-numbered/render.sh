set -e
cd "$(dirname "$0")"
R=$(cd ../../../.. && pwd)
P="$R/.video-venv/bin/python"
"$P" film.py
"$P" qa.py
"$P" "$R/scripts/video/transition_guard.py" evaluation-matters.mp4 --outdir transitions --boundary 336:fit --boundary 549:misses --boundary 751:hold --boundary 785:questions --boundary 1035:steps --boundary 1733:review --boundary 1821:read --boundary 2060:understand --boundary 2397:validate --boundary 2720:recap --boundary 3051:deeper --boundary 3253:task --boundary 3484:balance --boundary 3777:checks --boundary 3950:sources --boundary 4366:challenge --boundary 4812:tickets --boundary 5102:move --boundary 5242:use --boundary 5398:fix --boundary 5615:walk --boundary 5841:closing --boundary 6111:outro
