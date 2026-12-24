set -e
cd "$(dirname "$0")"
R=$(cd ../../../.. && pwd)
P="$R/.video-venv/bin/python"
"$P" film.py
"$P" qa.py
"$P" "$R/scripts/video/transition_guard.py" beyond-the-first-answer.mp4 --outdir transitions --boundary 261:history --boundary 310:bus --boundary 681:talk --boundary 933:four --boundary 1029:thought --boundary 1384:first --boundary 1735:reply --boundary 1930:ideas --boundary 2162:conversation --boundary 2283:learn --boundary 2671:lawn --boundary 2994:profit --boundary 3114:tiles --boundary 3342:college --boundary 3904:prompt --boundary 4167:reply --boundary 4382:question --boundary 4497:fourth --boundary 4574:definition --boundary 4726:early --boundary 4792:student --boundary 5094:later --boundary 5452:rain --boundary 5604:hold --boundary 5645:closing --boundary 5850:ask --boundary 5931:outro
