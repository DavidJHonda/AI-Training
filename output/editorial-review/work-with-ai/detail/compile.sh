set -e
clang++ -O3 -std=c++17 -ffast-math -I ../../../../output/work-with-ai-animated -framework CoreText -framework CoreGraphics -framework CoreFoundation reel.cpp -o reel
