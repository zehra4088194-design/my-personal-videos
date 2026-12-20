# Do Kahaniyan · illustrated edit

This is the editable recipe for the full-length vertical film. The input is the creator's original Copy of final-1.mp4 (2160 × 3840, 30 fps, 5398 frames). Use the original to avoid burning in the previous overlays twice. Media is outside Git.

Source SHA-256 `e93b2211de4b75a0a2b1684b5ef35e9c3e55364a6a651b5305bb0da9b5be1b93`

## Rebuild

Use Python 3.12, FFmpeg with libass and libx264, DejaVu Sans, Liberation Serif and Noto Naskh Arabic. Run from the checkout. In the current cloud environment the existing interpreter is ../video-env/bin/python. On a fresh machine use the following setup.

```bash
python3.12 -m venv .venv
export PYTHON="$PWD/.venv/bin/python"
"$PYTHON" -m pip install -r requirements.txt
```

Set SOURCE to the input path and OUTPUT to an unused .mp4 path. Run one export per checkout. The output is 1080 × 1920 H.264 CRF 17 with stereo AAC at 192 kbps. Existing outputs are protected.

```bash
export PYTHON=${PYTHON:-../video-env/bin/python}
"$PYTHON" verify.py
./export.sh "$SOURCE" "$OUTPUT"
"$PYTHON" verify.py "$SOURCE" "$OUTPUT"
```

The first check exercises animation timing and motion. The second checks streams, duration and audio correlation and writes a nine-frame JPG next to the MP4. Review that image and the transitions before delivery.

## Files

* project.py holds frame count and review points for this cut.
* cues.json lists start seconds, end seconds, illustration name and vertical placement for each cue.
* icons.py draws all 15 illustrations with Pillow at double resolution and streams transparent frames to FFmpeg. No external graphic downloads are required.
* design.py creates Urdu and English titles in motion.ass and synthesized accents in notes.wav. The checked-in ASS is a generated reference. Edit the generator and regenerate.
* export.sh sets the overlay positions, color space, compression and audio mix.
* drive.py is optional. With an authorized Google Drive rclone remote, run `"$PYTHON" drive.py "$OUTPUT" mydrive:` using the actual remote name. It targets the root, refuses changed existing files, checks byte count and MD5, and prints the Drive URL. It never alters sharing settings. Access follows the destination's permissions.
