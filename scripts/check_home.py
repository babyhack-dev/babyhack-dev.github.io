#!/usr/bin/env python3
"""Validate the staged or deployed VoiceIME page using Python's standard library."""
import argparse
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("page", nargs="?", default="index.html")
parser.add_argument("--published", action="store_true", help="also verify the local download, metadata, and checksum")
args = parser.parse_args()

class Home(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.anchors = []
        self.files = []
        self.downloads = []
    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if "id" in attr:
            assert attr["id"] not in self.ids, "Duplicate HTML id: " + attr["id"]
            self.ids.add(attr["id"])
        if tag == "a":
            href = attr["href"]
            if href.startswith("#"): self.anchors.append(href[1:])
            if "download" in attr: self.downloads.append(urlsplit(href).path)
        if tag == "img": assert "alt" in attr, "Image missing alt"
        value = attr.get("src") or attr.get("srcset") or (attr.get("href") if tag == "link" else None)
        if value and value.startswith("/"): self.files.append(value)

text = (root / args.page).read_text()
home = Home()
home.feed(text)
assert set(home.anchors) <= home.ids
assert all((root / f.lstrip("/")).is_file() for f in home.files)
v, build = re.search(r'class="release-version">v(\d+\.\d+\.\d+) \((\d+)\)', text).groups()
name = f"VoiceIME-v{v}-macOS.zip"
assert len(home.downloads) >= 2 and set(home.downloads) == {"/downloads/" + name}
assert f"cd VoiceIME-v{v}-macOS\nbash install.sh" in text
if args.published:
    from hashlib import sha256
    data = json.loads((root / "downloads/latest.json").read_text())
    path = root / "downloads" / name
    assert (data["version"], str(data["build"])) == (v, build)
    assert urlsplit(data["url"]).path == home.downloads[0]
    assert path.stat().st_size == data["size"] and sha256(path.read_bytes()).hexdigest() == data["sha256"]
print(f"Home OK: v{v} ({build}), {len(home.files)} local resources, {len(home.downloads)} download actions.")
