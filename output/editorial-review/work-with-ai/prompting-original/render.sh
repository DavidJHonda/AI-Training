set -e
cd "$(dirname "$0")"
R=$(cd ../../../.. && pwd)
P="$R/.video-venv/bin/python"
"$P" film.py
"$P" qa.py
"$P" "$R/scripts/video/transition_guard.py" prompting-matters.mp4 --outdir transitions --boundary 402:chat --boundary 714:prompt --boundary 1092:situation --boundary 1386:essay --boundary 1523:gear --boundary 1826:material --boundary 2046:sources --boundary 2216:monitor --boundary 2353:draft --boundary 2656:answer --boundary 2862:tone --boundary 3011:photo --boundary 3245:caption --boundary 3606:job --boundary 3927:stack --boundary 4225:rocket --boundary 4564:fact --boundary 4692:essay --boundary 4941:project --boundary 5164:close --boundary 5366:outro
