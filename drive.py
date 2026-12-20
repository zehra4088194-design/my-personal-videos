"""Upload via a user-selected Google Drive rclone remote. Never changes ACLs."""

import hashlib, json, re, subprocess, sys
from pathlib import Path


def run(*args):
    return subprocess.check_output(["rclone", *args], text=True)


def upload(source, remote):
    src = Path(source).resolve(strict=True)
    if (
        not re.fullmatch(r"[a-zA-Z0-9_-]+:", remote)
        or remote not in run("listremotes").splitlines()
    ):
        raise SystemExit("Connect a Google Drive rclone remote first.")
    if not re.search(
        r"^" + re.escape(remote) + r"\s+drive\s*$", run("listremotes", "--long"), re.M
    ):
        raise SystemExit("Expected a Google Drive remote")
    dest = remote + src.name
    run("copyto", "--immutable", "--checksum", str(src), dest)
    obj = json.loads(run("lsjson", "--stat", "--hash", dest))
    with src.open("rb") as stream:
        checksum = hashlib.file_digest(stream, "md5").hexdigest()
    if obj["Size"] != src.stat().st_size or obj["Hashes"]["md5"] != checksum:
        raise SystemExit("Remote verification failed")
    print("https://drive.google.com/file/d/" + obj["ID"] + "/view")


if __name__ == "__main__":
    upload(*sys.argv[1:])
