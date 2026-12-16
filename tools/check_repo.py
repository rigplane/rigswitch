"""Check the public RigSwitch tree using Python's standard library."""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
import posixpath
import re
import struct
import subprocess
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "SHA256SUMS"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT).decode()


def require(condition, detail):
    if not condition:
        raise SystemExit(detail)


def links(files):
    count = 0
    headings = {}
    for name in files:
        if not name.endswith(".md"):
            continue
        body = (ROOT / name).read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)\s]+)\)", body):
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            path = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(url.path))) if url.path else name
            if path not in files:
                index = posixpath.normpath(posixpath.join(path, "README.md"))
                if index in files:
                    path = index
                elif not url.fragment and any(f.startswith(path + "/") for f in files):
                    count += 1
                    continue
            require(path in files, f"{name}: unresolved link {link}")
            if url.fragment and path.endswith(".md"):
                if path not in headings:
                    text = (ROOT / path).read_text(encoding="utf-8")
                    headings[path] = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                                      for h in re.findall(r"^#+ +(.+)$", text, re.M)}
                require(unquote(url.fragment) in headings[path], f"{name}: unresolved anchor {link}")
            count += 1
    return count


def plates(files):
    meshes = {}
    for name in files:
        if name.endswith(".stl"):
            key = Path(name).stem
            require(key not in meshes, f"Duplicate STL name {key}")
            data = (ROOT / name).read_bytes()
            faces = struct.unpack_from("<I", data, 80)[0]
            require(faces > 0 and len(data) == 84 + faces * 50, f"Invalid binary STL {name}")
            meshes[key] = faces
    count = 0
    for name in files:
        if not name.endswith(".3mf"):
            continue
        with ZipFile(ROOT / name) as archive:
            require(archive.testzip() is None, f"Damaged archive {name}")
            root = ET.fromstring(archive.read("3D/3dmodel.model"))
        require(root.get("unit") == "millimeter", f"Check units in {name}")
        objects = {o.get("id"): o for o in root.findall(".//{*}object")}
        build = root.findall(".//{*}build/{*}item")
        require(build and {i.get("objectid") for i in build} == set(objects), f"Invalid plate {name}")
        for obj in objects.values():
            part = obj.get("name")
            require(part in meshes, f"{name}: missing STL for {part}")
            require(len(obj.findall(".//{*}triangle")) == meshes[part], f"{name}: face count differs for {part}")
        parts = Counter(objects[i.get("objectid")].get("name") for i in build)
        print(name, ", ".join(f"{item} x{n}" for item, n in parts.items()))
        count += 1
    return count, len(meshes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--update", action="store_true", help="refresh checksums after staging changes")
    args = parser.parse_args()
    files = git("ls-files", "-z").rstrip("\0").split("\0")
    if args.update:
        require(not git("diff", "--name-only", "--", ".", ":!SHA256SUMS"),
                "Stage your changes before regenerating checksums.")
    for name in files:
        require(not name.lower().endswith(("secrets.yaml", ".local.yaml", ".bin", ".gcode", ".gcode.3mf")),
                f"Private or machine-specific file: {name}")
    refs = links(files)
    sets, parts = plates(files)
    lines = [f"{sha256((ROOT / f).read_bytes()).hexdigest()}  {f}\n" for f in files if f != MANIFEST]
    expected = "".join(lines).encode()
    if args.update:
        (ROOT / MANIFEST).write_bytes(expected)
    require((ROOT / MANIFEST).read_bytes() == expected, "SHA256SUMS mismatch. Check changes before --update.")
    print(f"OK: {refs} local references, {sets} plates, {parts} meshes, {len(lines)} checksums")


if __name__ == "__main__":
    main()
