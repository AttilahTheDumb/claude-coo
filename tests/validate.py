"""Check the local marketplace package, skill entry points and bundled links."""
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

root = Path(__file__).resolve().parents[1]
market = json.loads((root / ".claude-plugin/marketplace.json").read_text())
for item in market["plugins"]:
    source = (root / item["source"]).resolve()
    assert source == root or root in source.parents
    plugin = json.loads((source / ".claude-plugin/plugin.json").read_text())
    assert item["name"] == plugin["name"]
    assert re.fullmatch(r"\d+\.\d+\.\d+", plugin["version"])
    skills = sorted((source / "skills").iterdir())
    assert skills
    for folder in skills:
        entry = (folder / "SKILL.md").read_text()
        header, body = entry.split("---\n", 2)[1:]
        assert f"name: {folder.name}" in header.splitlines(), folder
        assert re.search(r"^description: \S", header, re.M) and body.strip(), folder
for doc in root.rglob("*.md"):
    for link in re.findall(r"\[[^\]]*\]\(([^) ]+)\)", doc.read_text()):
        url = urlsplit(link)
        if not url.scheme and url.path:
            assert (doc.parent / unquote(url.path)).exists(), (doc, link)
ledger = (root / "examples/emberline/DECISIONS.md").read_text()
for review in (root / "examples/emberline/weekly").glob("*.md"):
    for decision in set(re.findall(r"\bFD-\d+\b", review.read_text())):
        assert decision in ledger, (review, decision)
print(f"Verified marketplace, {len(skills)} skill entry points, local links and example decisions")
