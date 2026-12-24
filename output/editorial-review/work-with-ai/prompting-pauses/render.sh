set -e
cd "$(dirname "$0")"
R=$(cd ../../../.. && pwd)
P="$R/.video-venv/bin/python"
"$P" film.py
"$P" qa.py
"$P" "$R/scripts/video/transition_guard.py" prompting-matters.mp4 --outdir transitions --boundary 402:chat --boundary 714:prompt --boundary 1092:situation --boundary 1386:essay --boundary 1523:gear --boundary 1845:material --boundary 2049:sources --boundary 2219:monitor --boundary 2356:draft --boundary 2689:answer --boundary 2882:tone --boundary 3031:photo --boundary 3265:caption --boundary 3655:job --boundary 3953:stack --boundary 4251:rocket --boundary 4590:fact --boundary 4718:essay --boundary 4967:project --boundary 5190:close --boundary 5392:outro
