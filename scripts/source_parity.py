"""Compare a private archive to the immutable PR #2 tree without extraction."""
import argparse
import csv
import hashlib
from pathlib import Path
import subprocess
import sys
import stat

from authority import HISTORY_SHA256
from zipfile import ZipFile, BadZipFile

ROOT = Path(__file__).resolve().parents[1]
BASE = "c1e96e4c21805daaa5b9940b5f95a96917e2909d"
IMPORT = "7ac02b39453e17a8589357843005147d5a1c16f1"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT).decode()


def tree(ref):
    files = {}
    for record in git("ls-tree", "-rz", ref).split("\0"):
        if record:
            attrs, name = record.split("\t", 1)
            mode, kind, digest = attrs.split()
            if kind == "blob" and mode.startswith("100"):
                files[name] = digest
    return files


def blob(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def read_archive(path, prefix=""):
    result = {}
    with ZipFile(path) as archive:
        entries = archive.infolist()
        if len(entries) != 242 or sum(e.file_size for e in entries) > 256 * 1024**2:
            raise ValueError("expected 242 entries within 256 MiB inspection limit")
        for entry in entries:
            name = entry.filename
            if (not name.startswith(prefix) or entry.is_dir() or entry.flag_bits & 1
                    or stat.S_IFMT(entry.external_attr >> 16) not in (0, stat.S_IFREG)):
                raise ValueError("unexpected prefix, directory, encrypted entry or symlink")
            key = name[len(prefix):]
            if (key in result or "\\" in key or ":" in key
                    or set(key.split("/")) & {"", ".", ".."}):
                raise ValueError("duplicate or unsafe path")
            result[key] = blob(archive.read(entry))  # reads through CRC check
    return result


def compare(source, current, documented):
    for name, old in sorted(source.items()):
        new = current.get(name, "")
        if not new:
            status = "missing file"
        elif new == old:
            status = "unchanged"
        elif documented.get(name) == (old, new):
            status = "documented amendment"
        else:
            status = "unexplained change"
        yield name, old, new, status


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, nargs="?")
    parser.add_argument("--prefix", default="")
    args = parser.parse_args()
    current = tree(BASE)
    historical = tree(IMPORT)
    ledger = ROOT / "GIT_HISTORY.csv"
    if hashlib.sha256(ledger.read_bytes()).hexdigest() != HISTORY_SHA256:
        raise ValueError("historical blob ledger changed")
    with ledger.open() as stream:
        documented = {r["path"]: (r["import_blob"], r["pr2_blob"])
                      for r in csv.DictReader(stream) if r["commits"]}
    source = historical
    if args.archive:
        if args.prefix and not args.prefix.endswith("/"):
            parser.error("prefix must end in /")
        with args.archive.open("rb") as stream:
            digest = hashlib.sha256()
            for chunk in iter(lambda: stream.read(1024**2), b""):
                digest.update(chunk)
            print("SHA-256", digest.hexdigest(), file=sys.stderr)
            stream.seek(0)
            source = read_archive(stream, args.prefix)
        print("242 ZIP entries read with CRC checks", file=sys.stderr)
    else:
        print("Git history only. No ZIP verified.", file=sys.stderr)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["path", "source_blob", "pr2_blob", "classification"])
    unresolved = False
    for row in compare(source, current, documented):
        writer.writerow(row)
        unresolved |= row[-1] in {"missing file", "unexplained change"}
    return int(unresolved)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (BadZipFile, ValueError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"FAIL source parity: {error}")
