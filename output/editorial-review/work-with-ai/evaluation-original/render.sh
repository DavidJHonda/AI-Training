set -e
cd "$(dirname "$0")"
R=$(cd ../../../.. && pwd)
P="$R/.video-venv/bin/python"
"$P" film.py
"$P" qa.py
"$P" "$R/scripts/video/transition_guard.py" evaluation-matters.mp4 --outdir transitions --boundary 336:fit --boundary 549:misses --boundary 751:hold --boundary 785:questions --boundary 1035:steps --boundary 1625:review --boundary 1686:word --boundary 1932:understand --boundary 2269:validate --boundary 2592:recap --boundary 2923:deeper --boundary 3125:task --boundary 3356:balance --boundary 3834:checks --boundary 4007:sources --boundary 4423:challenge --boundary 4869:tickets --boundary 5159:move --boundary 5299:use --boundary 5455:fix --boundary 5672:walk --boundary 5898:closing --boundary 6168:outro
