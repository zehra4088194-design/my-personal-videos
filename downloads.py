"""Stage selected final cuts and serve them through the owner's HTTP preview."""
import argparse
import os
import re
import shutil
import tempfile
from pathlib import Path

from flask import Flask, abort, render_template_string, send_file

ROOT = Path("/workspace/shared/final-videos")
app = Flask(__name__, static_folder=None)
PAGE = """<!doctype html><meta name="viewport" content="width=device-width">
<title>Final videos</title><style>
body{background:#092035;color:white;font:18px system-ui;margin:10vh auto;width:min(92%,540px)}
a{display:block;background:#ffce75;color:#092035;border-radius:12px;margin:20px 0;
padding:20px;font-weight:bold;overflow-wrap:anywhere}small{display:block;margin-top:6px}
</style><h1>Final videos</h1>
{% for name,size in videos %}<a href="./{{name}}" download="{{name}}.mp4">↓ {{name}}
<small>MP4 · {{size}} MiB</small></a>{% else %}No videos yet.{% endfor %}"""


def valid(name):
    return re.fullmatch(r"[a-z0-9][a-z0-9-]{0,79}", name)


def stage(name, source):
    if not valid(name) or source.suffix.lower() != ".mp4" or not source.stat().st_size:
        raise SystemExit("Use a short lowercase slug and a completed MP4.")
    ROOT.mkdir(parents=True, exist_ok=True, mode=0o700)
    dest = ROOT / (name + ".mp4")
    if dest.exists():
        raise SystemExit("Name already used. Choose a new slug for a new version.")
    with tempfile.NamedTemporaryFile(dir=ROOT) as tmp:
        with source.open("rb") as video:
            shutil.copyfileobj(video, tmp, 1024 * 1024)
        tmp.flush()
        os.link(tmp.name, dest)
    print("/" + name)


@app.get("/")
def index():
    videos = [(p.stem, round(p.stat().st_size / 1048576, 1))
              for p in sorted(ROOT.glob("*.mp4"))
              if valid(p.stem) and not p.is_symlink() and p.is_file()]
    return render_template_string(PAGE, videos=videos)


@app.get("/<name>")
def download(name):
    path = ROOT / (name + ".mp4")
    if not valid(name) or path.is_symlink() or not path.is_file():
        abort(404)
    return send_file(path, as_attachment=True, conditional=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(required=True, dest="command")
    add = commands.add_parser("add")
    add.add_argument("slug")
    add.add_argument("source", type=Path)
    commands.add_parser("serve")
    args = parser.parse_args()
    if args.command == "add":
        stage(args.slug, args.source)
    else:
        app.run(host="0.0.0.0", port=3000)
