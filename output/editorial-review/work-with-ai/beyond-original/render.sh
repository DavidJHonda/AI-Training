set -e
cd "$(dirname "$0")"
R=$(cd ../../../.. && pwd)
P="$R/.video-venv/bin/python"
"$P" film.py
"$P" qa.py
"$P" "$R/scripts/video/transition_guard.py" beyond-the-first-answer.mp4 --outdir transitions --boundary 261:history --boundary 310:bus --boundary 681:talk --boundary 933:thought --boundary 1288:first --boundary 1639:reply --boundary 1834:ideas --boundary 2066:conversation --boundary 2187:learn --boundary 2575:lawn --boundary 2898:profit --boundary 3018:tiles --boundary 3250:formula --boundary 3360:college --boundary 3922:prompt --boundary 4185:reply --boundary 4400:question --boundary 4515:iterate --boundary 4725:draft --boundary 4981:early --boundary 5047:student --boundary 5349:later --boundary 5707:rain --boundary 5869:closing --boundary 6082:outro
