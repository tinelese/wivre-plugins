"""Check the signed snapshot without loading or executing plugin code."""
import base64
import datetime as dt
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
from zipfile import ZipFile

PIN = "cabc95ed1df3b3d60fc384da8f814fa208024ef1b7649c88cff577408183f7ad"
BASE = "https://raw.githubusercontent.com/tinelese/wivre-plugins/main/"


def decode(path):
    raw = Path(path).read_bytes().strip()
    return base64.b64decode(raw + b"=" * (-len(raw) % 4), validate=True)


def check():
    key = decode("registry.pub")
    if hashlib.sha256(key).hexdigest() != PIN:
        raise ValueError("Unexpected signing key")
    with tempfile.TemporaryDirectory() as work:
        pub, sig = Path(work, "key.der"), Path(work, "signature")
        pub.write_bytes(bytes.fromhex("302a300506032b6570032100") + key)
        sig.write_bytes(decode("registry.json.sig"))
        subprocess.run(["openssl", "pkeyutl", "-verify", "-pubin", "-keyform", "DER",
                        "-inkey", pub, "-rawin", "-in", "registry.json", "-sigfile", sig], check=True)
    data = json.loads(Path("registry.json").read_bytes())
    now = dt.datetime.now(dt.timezone.utc)
    expires = dt.datetime.fromisoformat(data["expires"])
    if data["schemaVersion"] != 1 or not dt.datetime.fromisoformat(data["generatedAt"]) <= now < expires:
        raise ValueError("Invalid registry version or lifetime")
    if expires - now < dt.timedelta(days=30):
        print("::warning::Renew the catalog before", expires.isoformat())
    packages = set()
    for item in data["plugins"]:
        for entry in item["versions"]:
            ident, version = item["id"], entry["version"]
            name = f"{ident}-{version}.axplugin"
            if Path(name).name != name or name in packages or entry["url"] != BASE + name:
                raise ValueError(f"Incorrect or duplicate path for {name}")
            packages.add(name)
            if hashlib.sha256(Path(name).read_bytes()).hexdigest() != entry["sha256"]:
                raise ValueError(f"Checksum mismatch for {name}")
            root = Path("plugins", ident, version)
            manifest = json.loads((root / "manifest.json").read_bytes())
            if (manifest["id"], manifest["version"], manifest["axonhubVersion"]) != (ident, version, entry["axonhubVersion"]):
                raise ValueError(f"Metadata mismatch for {name}")
            files = {str(p.relative_to(root)): p for p in root.rglob("*") if p.is_file() and p.name != "README.md"}
            with ZipFile(name) as package:
                if sorted(files) != sorted(package.namelist()):
                    raise ValueError(f"File list mismatch for {name}")
                for path, source in files.items():
                    if source.is_symlink() or package.read(path) != source.read_bytes():
                        raise ValueError(f"Source mismatch for {name} / {path}")
            print(name, entry["sha256"])
    if not packages or packages != {p.name for p in Path(".").glob("*.axplugin")}:
        raise ValueError("Missing or unindexed archives")


if __name__ == "__main__":
    check()
