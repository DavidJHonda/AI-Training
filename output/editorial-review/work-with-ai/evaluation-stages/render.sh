set -e
cd "$(dirname "$0")"
R=$(cd ../../../.. && pwd)
P="$R/.video-venv/bin/python"
"$P" film.py
"$P" qa.py
"$P" "$R/scripts/video/transition_guard.py" evaluation-matters.mp4 --outdir transitions --boundary 336:fit --boundary 549:misses --boundary 751:hold --boundary 785:questions --boundary 1035:steps --boundary 1676:review --boundary 1764:read --boundary 2003:understand --boundary 2340:validate --boundary 2663:recap --boundary 2994:deeper --boundary 3196:task --boundary 3427:balance --boundary 3720:checks --boundary 3893:sources --boundary 4309:challenge --boundary 4755:tickets --boundary 5045:move --boundary 5185:use --boundary 5341:fix --boundary 5558:walk --boundary 5784:closing --boundary 6054:outro
