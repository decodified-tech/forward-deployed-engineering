"""Check local links and course navigation without a network connection."""
import re
from pathlib import Path
from xml.etree import ElementTree

for page in Path(".").glob("*.md"):
    content = page.read_text(encoding="utf-8")
    assert content.count("```") % 2 == 0, page
    for url in re.findall(r"\]\(([^)]+)\)", content):
        if not url.startswith("https://"):
            assert Path(url).is_file(), (page, url)
for i in range(19):
    assert f"({i:02}.md)" in Path("README.md").read_text(encoding="utf-8")
ElementTree.parse("parcels.svg")
print("Local links, lesson index and SVG passed")
