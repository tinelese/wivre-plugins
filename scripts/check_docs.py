"""Check translated documentation against the release without contacting a network."""
import base64
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("en", "zh-CN", "ja-JP", "ko-KR", "ru-RU", "es-ES", "fr-FR")
PAGES = ("README", "CONTRIBUTING", "docs/develop", "docs/registry")
INDEX = "https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/registry.json"
LINK = re.compile(r'(?:\]\(|href=")([^)"\s]+)')
FENCE = re.compile(r"^```(json|sh)\n(.*?)^```$", re.M | re.S)


def edition(page, locale):
    lang = locale.split("-")[0]
    if page == "README" and locale == "en":
        return ROOT / "README.md"
    if page == "CONTRIBUTING":
        return ROOT / (".github/CONTRIBUTING.md" if locale == "en" else f"docs/{lang}/contributing.md")
    return ROOT / f"docs/{lang}/{Path(page).name}.md"


def check_links(path, body):
    links = LINK.findall(body)
    for link in links:
        target = urlsplit(link)
        if target.scheme or not target.path:
            continue
        local = (path.parent / target.path).resolve()
        if not local.is_relative_to(ROOT) or not local.exists():
            raise ValueError(f"Broken link in {path} to {link}")
    return links


def check():
    key = (ROOT / "packages/registry.pub").read_text().strip()
    fingerprint = hashlib.sha256(base64.b64decode(key + "=")).hexdigest()
    index = json.loads((ROOT / "packages/registry.json").read_bytes())
    packages = {item["id"]: {entry["url"] for entry in item["versions"]} for item in index["plugins"]}
    if {p.name for p in ROOT.glob("*.md")} != {"README.md"}:
        raise ValueError("Keep translated READMEs and contributor guides with their languages")
    for page in PAGES:
        baseline = FENCE.findall(edition(page, "en").read_text())
        for number, locale in enumerate(LOCALES, start=1):
            path = edition(page, locale)
            body = path.read_text()
            links = check_links(path, body)
            for language in LOCALES:
                if language != locale and edition(page, language) not in {(path.parent / urlsplit(link).path).resolve() for link in links if not urlsplit(link).scheme}:
                    raise ValueError(f"Missing {language} switch in {path}")
            if page in {"README", "CONTRIBUTING"}:
                form = f"{number:02d}-{locale}.yml"
                if (not (ROOT / ".github/ISSUE_TEMPLATE" / form).is_file()
                        or f"https://github.com/tinelese/wivre-plugins/issues/new?template={form}" not in links):
                    raise ValueError(f"Missing {locale} issue form in {path}")
            if page == "README":
                if any(value not in body for value in (INDEX, key, fingerprint, "Beta 30", "Beta 31", "read_channels", "webhook")):
                    raise ValueError(f"Incorrect catalog address or key in {path}")
                downloads = {url for url in links if url.endswith(".wivplug")}
                if downloads - set().union(*packages.values()) or any(
                    not downloads & urls for urls in packages.values()
                ):
                    raise ValueError(f"README download links disagree with catalog in {path}")
            examples = FENCE.findall(body)
            if examples != baseline:
                raise ValueError(f"Examples differ from English edition in {path}")
            for kind, example in examples:
                if kind == "json":
                    json.loads(example)
    print(f"Checked {len(PAGES)} guides in {len(LOCALES)} languages")


if __name__ == "__main__":
    check()
