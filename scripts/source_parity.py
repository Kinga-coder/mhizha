"""Compare a private archive to the immutable PR #2 tree without extraction."""
import argparse
import csv
import hashlib
import io
import json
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


EXPECTED = "4cd66816bc447ea1c073ccc6de49c52e38b1147d9a741b8fc5304fee85ae0fdd"


def match_register(old, new):
    a, b = json.loads(old), json.loads(new)
    for obj in (a, b):
        rows = obj["criteria"]
        if len(rows) != 295 or len({r["id"] for r in rows}) != 295:
            return False
        obj["criteria"] = sorted(rows, key=lambda r: r["id"])
    return a == b


def match_catalogue(old, new):
    source = list(csv.reader(io.StringIO(old.decode())))
    actual = list(csv.reader(io.StringIO(new.decode())))
    return (len(source) == 192 and len(actual) == 194
            and actual[2][0] == "index"
            and [r[0] for r in actual[3:]] == list(map(str, range(191)))
            and [r[1:] for r in actual[2:]] == source)


def analyse(stream, imported, current, documented, prefix=""):
    digest = hashlib.sha256()
    for chunk in iter(lambda: stream.read(1024**2), b""):
        digest.update(chunk)
    print("SHA-256", digest.hexdigest(), file=sys.stderr)
    if digest.hexdigest() != EXPECTED or stream.tell() != 450969:
        raise ValueError("founder ZIP checksum or size mismatch")
    stream.seek(0)
    source = read_archive(stream, prefix)
    print("242 ZIP entries read with CRC checks", file=sys.stderr)
    with ZipFile(stream) as archive:
        for name, old, new, status in compare(source, current, documented):
            original = archive.read(prefix + name)
            detail = "exact" if status == "unchanged" else "review required"
            if status == "unexplained change":
                if original.endswith(b"\n") and blob(original[:-1]) == imported.get(name):
                    detail = "one final LF removed on import"
                    if documented.get(name) == (imported[name], new):
                        status = "documented amendment"
                        detail += " then recorded edits"
                elif name == "FEATURE_REGISTER.json":
                    candidate = subprocess.check_output(["git", "show", BASE + ":" + name],
                                                        cwd=ROOT)
                    if match_register(original, candidate) and name in documented:
                        status = "documented amendment"
                        detail = "register recovery; identical by ID"
                elif name == "CURRICULUM_REGISTER.csv":
                    candidate = subprocess.check_output(["git", "show", BASE + ":" + name],
                                                        cwd=ROOT)
                    if match_catalogue(original, candidate):
                        detail = "export wrapper and index; identical data cells"
            yield name, old, new, status, detail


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
    writer = csv.writer(sys.stdout, lineterminator="\n")
    header = ["path", "source_blob", "pr2_blob", "classification"]
    if args.archive:
        if args.prefix and not args.prefix.endswith("/"):
            parser.error("prefix must end in /")
        with args.archive.open("rb") as stream:
            rows = list(analyse(stream, historical, current, documented, args.prefix))
        header.append("detail")
    else:
        print("Git history only. No ZIP verified.", file=sys.stderr)
        rows = compare(historical, current, documented)
    writer.writerow(header)
    unresolved = False
    for row in rows:
        writer.writerow(row)
        unresolved |= row[3] in {"missing file", "unexplained change"}
    return int(unresolved)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (BadZipFile, ValueError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"FAIL source parity: {error}")
