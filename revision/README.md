## Second cuts

Use the original source for each video. The portrait source lasts 179.93 seconds and the landscape source lasts 208.14 seconds. From the repository root, with Pillow, FFmpeg, libass and Noto Naskh Arabic installed, run these commands with fresh output paths.

```sh
python revision/render.py stories "$STORIES_SOURCE" /tmp/Stories-V2.mp4
python revision/check.py stories "$STORIES_SOURCE" /tmp/Stories-V2.mp4
python revision/render.py education "$EDUCATION_SOURCE" /tmp/Education-V2.mp4
python revision/check.py education "$EDUCATION_SOURCE" /tmp/Education-V2.mp4
```

Each txt line gives a start time in seconds and a concise Urdu caption until the next line. A dash clears the caption. Each icons line gives start, end, illustration name and placement (L or R in landscape, T in portrait). Keep cues ordered and nonoverlapping. The renderer uses the original audio stream. Review the JPG sheets and transitions before following Private video downloads in the root README with new, unused slugs. Never reuse these timing files for a different source.
