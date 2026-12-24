set -eu
out=$(mktemp -d /private/tmp/beyond-release.XXXXXXXX)
echo "$out" > "$D/build-path"
here=$PWD
export GIT_DIR="$here/.git"
git ls-files -z -- '*.html' '*.js' '*.css' 'vercel.json' 'course-assets' 'icons' 'packets' 'lessons' 'previews' 'group-exercises' 'Landing-Page/nate-and-luke-building-the-course.jpg' 'gemini-notebook/curiosity/assets' 'scripts/build-site.cjs' 'scripts/test_site_build.cjs' 'scripts/test-video-first-layout.cjs' 'scripts/verify-course-assets.py' | git checkout-index --prefix="$out/" -z --stdin
cd "$out"
export GIT_WORK_TREE="$out"
node scripts/test-video-first-layout.cjs
python3 scripts/verify-course-assets.py --migration-hashes
node scripts/build-site.cjs
node scripts/test_site_build.cjs
cmp local-captions.js "$here/local-captions.js"
for ext in mp4 en.vtt; do cmp "course-dist/course-assets/beyond-the-first-answer/beyond-the-first-answer.$ext" "$here/$D/beyond-the-first-answer.$ext"; done
