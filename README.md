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

## Private video downloads

Run from the repository after reviewing each final MP4. Pick a unique lowercase slug with letters, digits and hyphens. For example, with OUTPUT set to the completed file, run

```bash
export PYTHON=${PYTHON:-../video-env/bin/python}
"$PYTHON" downloads.py add lesson-01 "$OUTPUT"
```

The command copies the final cut into /workspace/shared/final-videos and prints its route. Existing names are protected. Use a new name for revisions. The page picks up additions immediately. Stage only approved final exports. The original routes are /education and /stories.

1. Check the current Cloud environment_status portals for HTTP port 3000. Reuse the running downloads.py server. If it is stopped and the port is free, run the following from this checkout as a background service.

```bash
if [ -f /run/codex/preview.py ]; then
  /usr/bin/python3 -IS /run/codex/preview.py start 3000 "$(realpath "$PYTHON")" downloads.py serve
else
  "$PYTHON" downloads.py serve
fi
```

2. Verify the index and each route on the machine's non-loopback address. Confirm HTTP 200, attachment filename and matching Content-Length. Use the current authenticated HTTP portal URL as the index and append the printed slug with one slash for each link.
3. If port 3000 is missing, ask the owner to add it under HTTP Previews and apply it to this chat. If listed without a URL, refresh status. Never invent a host. Restart the service after wake if needed. The platform authenticates the preview, so avoid exposing this server publicly. Links depend on the active Cloud environment and staged files. Git stores the workflow only.
