#!/bin/zsh
# Rebuild every image in art/ from these sources (Playwright + Chrome; fonts in fonts/, all OFL).
# Set PLAYWRIGHT_CORE to any playwright-core install if the default path is missing.
cd "${0:A:h}"
node shot.cjs icon.svg ../icon.png 512 512 t
cp icon.svg ../icon.svg
node shot.cjs 'art.html#hero' ../banner-light.png 2560 1280
node shot.cjs 'art.html#hero-dark' ../banner-dark.png 2560 1280
node shot.cjs 'art.html#social' ../social-preview.png 1280 640
node shot.cjs 'art.html#dir' ../filament-directory.jpg 2560 1440
for f in ../*.png ../*.jpg; do echo "$f $(magick identify -format '%wx%h %b' $f)"; done
python3 -I brown_scan.py ../banner-*.png ../icon.png ../social-preview.png ../filament-directory.jpg
