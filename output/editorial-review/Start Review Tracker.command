#!/bin/zsh
# Keep the review server independent of a Codex session, on the original notes origin.
cd -- "${0:A:h}" || exit 1
tracker='http://127.0.0.1:18974/output/editorial-review/index.html'
if curl --noproxy '*' --silent --fail --head --max-time 3 "$tracker" >/dev/null; then
  echo "The tracker is already running. Reload your existing review tab."
  echo "$tracker"
  exit 0
fi
echo "Keep this window open while reviewing. Press Control-C to stop the tracker."
echo "Reload the original review tab to use the same browser notes."
echo "$tracker"
exec python3 serve-review.py
