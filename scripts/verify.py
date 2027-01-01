"""Verify published bytes and candidate sources offline. Never load plugin code."""
import base64
import datetime as dt
import hashlib
import io
import json
from pathlib import Path
import re
import struct
import subprocess
import tempfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://raw.githubusercontent.com/tinelese/wivre-plugins/main/"
LEGACY = ROOT / "legacy"
PACKAGES = ROOT / "packages"
LEGACY_KEY = "cabc95ed1df3b3d60fc384da8f814fa208024ef1b7649c88cff577408183f7ad"
CURRENT_KEY = LEGACY_KEY
LEGACY_FILES = {
    "registry.json": "3cd388383b6aac15d6e297141914301261e31a0d3f5e36573bd6e1159859edc0",
    "registry.json.sig": "d9d798cb165c1897bdf9735fe5c783de38abfb4767e2a0397ed4b468b3ec9931",
    "registry.pub": "51d02ec3920ba5e2d0b67d5aa67159ac1b571b284a8ea760f0ef1b1b3ac7d4b3",
}
MIB = 1 << 20
MAGIC = b"WIVPLUG\x01\x00"
HEADER = struct.Struct(">HHBII")


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def read(path, limit):
    if not path.is_file() or path.is_symlink() or path.stat().st_size > limit:
        raise ValueError(f"Missing, linked or oversized file {path}")
    return path.read_bytes()


def decode(path, size):
    raw = read(path, 256).rstrip(b"\n")
    result = base64.b64decode(raw + b"=" * (-len(raw) % 4), validate=True)
    if len(result) != size or base64.b64encode(result).rstrip(b"=") != raw:
        raise ValueError(f"Expected unpadded Base64 in {path}")
    return result


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key {key!r}")
        result[key] = value
    return result


def signed_index(folder, pin):
    historical = folder == LEGACY
    if historical:
        for name, digest in LEGACY_FILES.items():
            if sha256(read(folder / name, MIB)) != digest:
                raise ValueError(f"Historical {name} changed")
    index = folder / "registry.json"
    body = read(index, MIB)
    key = decode(folder / "registry.pub", 32)
    if sha256(key) != pin:
        raise ValueError(f"Unexpected signing key for {index}")
    with tempfile.TemporaryDirectory() as work:
        pub, sig = Path(work, "key.der"), Path(work, "signature")
        pub.write_bytes(bytes.fromhex("302a300506032b6570032100") + key)
        sig.write_bytes(decode(folder / "registry.json.sig", 64))
        subprocess.run([
            "openssl", "pkeyutl", "-verify", "-pubin", "-keyform", "DER",
            "-inkey", pub, "-rawin", "-in", index, "-sigfile", sig,
        ], check=True)
    data = json.loads(body, object_pairs_hook=unique_fields)
    generated = dt.datetime.fromisoformat(data["generatedAt"])
    expires = dt.datetime.fromisoformat(data["expires"])
    if data["schemaVersion"] != 1 or generated >= expires or not data["plugins"]:
        raise ValueError(f"Invalid catalog {index}")
    # Historical metadata is frozen. It must stay verifiable after expiry.
    if not historical:
        now = dt.datetime.now(dt.timezone.utc)
        if not generated <= now < expires:
            raise ValueError(f"Catalog outside validity window {index}")
        if expires - now < dt.timedelta(days=30):
            print(f"::warning::Renew the catalog before {expires.isoformat()}")
    return data["plugins"]


def sources():
    result = {}
    for plugin in sorted((ROOT / "plugins").iterdir()):
        if (len(plugin.name) > 64 or not re.fullmatch(r"[a-z0-9]+(?:\.[a-z0-9-]+)+", plugin.name)
                or not plugin.is_dir()):
            raise ValueError(f"Invalid plugin directory {plugin}")
        for version in sorted(plugin.iterdir()):
            if version.name == "README.md":
                continue
            if (len(version.name) > 128 or not version.is_dir()
                    or not re.fullmatch(r"\d+\.\d+\.\d+(?:-[\w.-]+)?(?:\+[\w.-]+)?", version.name, re.ASCII)):
                raise ValueError(f"Invalid version directory {version}")
            files = {}
            total = 0
            for path in version.rglob("*"):
                name = path.relative_to(version).as_posix()
                if path.is_dir() or name == "README.md":
                    continue
                if (len(name.encode()) > 4096 or "\\" in name or ":" in name
                        or any(part.startswith(".") or part == "node_modules" for part in name.split("/"))):
                    raise ValueError(f"Invalid resource path {path}")
                if not (name in ("manifest.json", "plugin.js") or name.startswith("ui/")
                        or name.endswith(".js")):
                    raise ValueError(f"Unexpected source file {path}")
                size = path.stat().st_size
                total += size
                if size > (MIB if name == "plugin.js" else 5 * MIB) or total > 20 * MIB or len(files) >= 200:
                    raise ValueError(f"Source exceeds package limits at {path}")
                files[name] = path
            if "manifest.json" not in files:
                raise ValueError(f"Missing manifest.json in {version}")
            manifest = json.loads(read(files["manifest.json"], 5 * MIB), object_pairs_hook=unique_fields)
            pair = (plugin.name, version.name)
            if ((manifest["id"], manifest["version"]) != pair or manifest["schemaVersion"] != 1
                    or manifest["pluginApiVersion"] != 1 or not manifest["axonhubVersion"].strip()
                    or not manifest["name"].strip()):
                raise ValueError(f"Manifest does not match {version}")
            result[pair] = manifest, files
    return result


def take(reader, length):
    chunk = reader.read(length)
    if len(chunk) != length:
        raise ValueError("Truncated WIVPLUG record")
    return chunk


def expand(chunk, size):
    reader = io.BytesIO(chunk)
    out = bytearray()
    while reader.tell() < len(chunk):
        tag = take(reader, 1)[0]
        if tag < 128:
            out.extend(take(reader, tag + 1))
        else:
            distance = int.from_bytes(take(reader, 2), "big")
            if not 0 < distance <= len(out):
                raise ValueError("Invalid WIVPLUG copy distance")
            for _ in range((tag & 127) + 4):
                out.append(out[-distance])
        if len(out) > size:
            raise ValueError("WIVPLUG output exceeds declared size")
    if len(out) != size:
        raise ValueError("WIVPLUG output size mismatch")
    return out


def verify_wivplug(data, sources):
    if not data.startswith(MAGIC) or hashlib.sha256(data[:-32]).digest() != data[-32:]:
        raise ValueError("Expected a plaintext WIVPLUG v1 package with a valid checksum")
    reader = io.BytesIO(data[len(MAGIC):-32])
    if int.from_bytes(take(reader, 2), "big") != len(sources):
        raise ValueError("WIVPLUG file count differs from source")
    previous = b""
    for name, path in sorted(sources.items()):
        prefix, suffix, codec, size, stored = HEADER.unpack(take(reader, HEADER.size))
        tail = take(reader, suffix)
        current = previous[:prefix] + tail
        # The sorted source list also enforces canonical relative names and uniqueness.
        if (prefix > len(previous) or not tail or current != name.encode() or len(current) > 4096
                or previous[prefix:prefix + 1] == tail[:1] or size != path.stat().st_size):
            raise ValueError(f"Invalid WIVPLUG record for {name}")
        previous = current
        chunk = take(reader, stored)
        if codec == 1 and stored < size:
            chunk = expand(chunk, size)
        elif codec != 0 or stored != size:
            raise ValueError(f"Invalid WIVPLUG encoding for {name}")
        if chunk != path.read_bytes():
            raise ValueError(f"Source mismatch for {path}")
    if reader.read(1):
        raise ValueError("Trailing WIVPLUG data")


def verify_legacy(data, sources):
    # Archive bytes have already been matched to the frozen signed SHA-256.
    with ZipFile(io.BytesIO(data)) as package:
        if sorted(sources) != sorted(package.namelist()):
            raise ValueError("Historical ZIP file list differs from source")
        for name, path in sources.items():
            if package.read(name) != path.read_bytes():
                raise ValueError(f"Source mismatch for {path}")


def verify_catalog(items, source_tree, historical=False):
    folder = LEGACY if historical else PACKAGES
    url = BASE if historical else BASE + "packages/"
    suffix = ".axplugin" if historical else ".wivplug"
    check = verify_legacy if historical else verify_wivplug
    archives, ids, versions = set(), set(), set()
    for item in items:
        ident = item["id"]
        if ident in ids or not item["versions"] or not item["name"].strip():
            raise ValueError(f"Duplicate or empty listing for {ident}")
        ids.add(ident)
        for entry in item["versions"]:
            pair = (ident, entry["version"])
            path = folder / f"{ident}-{pair[1]}{suffix}"
            if pair not in source_tree or path in archives or entry["url"] != url + path.name:
                raise ValueError(f"Unknown, repeated or misplaced package {path}")
            manifest, files = source_tree[pair]
            if entry["axonhubVersion"] != manifest["axonhubVersion"]:
                raise ValueError(f"Compatibility mismatch for {path}")
            data = read(path, 5 * MIB)
            if sha256(data) != entry["sha256"]:
                raise ValueError(f"Checksum mismatch for {path}")
            check(data, files)
            archives.add(path)
            versions.add(pair)
            print(path.relative_to(ROOT), entry["sha256"])
    return archives, versions


def distribution_files():
    result = set()
    for root in ROOT.iterdir():
        if root.name == ".git":
            continue
        for path in [root, *root.rglob("*")]:
            if path.is_symlink():
                raise ValueError(f"Unexpected symbolic link {path}")
            if path.is_dir():
                continue
            if (path.name.lower() in LEGACY_FILES or path.suffix.lower() in {".axplugin", ".wivplug"}
                    or path.is_relative_to(PACKAGES) or path.is_relative_to(LEGACY)):
                result.add(path)
    return result


def check():
    distribution = distribution_files()
    tree = sources()
    legacy, archived = verify_catalog(signed_index(LEGACY, LEGACY_KEY), tree, historical=True)
    current, listed = verify_catalog(signed_index(PACKAGES, CURRENT_KEY), tree)
    if listed & archived:
        raise ValueError("Reusing a historical version with new bytes")
    metadata = {folder / name for folder in (PACKAGES, LEGACY) for name in LEGACY_FILES}
    expected = current | legacy | metadata | {LEGACY / "README.md"}
    if distribution != expected:
        raise ValueError(f"Missing or unexpected distribution files {distribution ^ expected}")
    for ident, version in sorted(tree.keys() - listed - archived):
        print("Unpublished source", ident, version)


if __name__ == "__main__":
    check()
