set -e
cd "$(dirname "$0")"
R=$(cd ../../../.. && pwd)
P="$R/.video-venv/bin/python"
"$P" film.py
"$P" qa.py
"$P" "$R/scripts/video/transition_guard.py" evaluation-matters.mp4 --outdir transitions --boundary 336:fit --boundary 549:misses --boundary 751:hold --boundary 785:questions --boundary 1035:steps --boundary 1724:review --boundary 1812:read --boundary 2051:understand --boundary 2388:validate --boundary 2711:recap --boundary 3042:deeper --boundary 3244:task --boundary 3475:balance --boundary 3768:checks --boundary 3941:sources --boundary 4357:challenge --boundary 4803:tickets --boundary 5093:move --boundary 5233:use --boundary 5389:fix --boundary 5606:walk --boundary 5832:closing --boundary 6102:outro
