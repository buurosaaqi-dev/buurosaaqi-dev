#!/usr/bin/env python3
"""Regenerate the profile stats block from the GitHub API (accurate, upstream-aware)."""
import json, os, re, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path

USER = "buurosaaqi-dev"
TOKEN = os.environ.get("GITHUB_TOKEN", "")

def api(path):
    req = urllib.request.Request("https://api.github.com" + path, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "profile-stats-updater",
        **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}),
    })
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

prs = api("/search/issues?" + urllib.parse.urlencode(
    {"q": f"is:pr author:{USER}", "per_page": 100}))["items"]
repos = api("/search/repositories?" + urllib.parse.urlencode(
    {"q": f"user:{USER} fork:true", "per_page": 100}))["items"]

merged = [p for p in prs if p.get("pull_request", {}).get("merged_at")]
def owner(p): return p["repository_url"].split("/repos/")[1].split("/")[0]
upstream_merged = [p for p in merged if owner(p) != USER]
open_prs = [p for p in prs if p["state"] == "open"]
decided_upstream = [p for p in prs if owner(p) != USER and p["state"] == "closed"]
rate = round(100 * len(upstream_merged) / len(decided_upstream)) if decided_upstream else 0
projects = sorted({p["repository_url"].split("/repos/")[1] for p in upstream_merged})
stars = sum(r["stargazers_count"] for r in repos)
today = datetime.now(timezone.utc).strftime("%d %B %Y")

block = f"""<!-- STATS:START -->
| Metric | Value |
| --- | --- |
| Merged upstream PRs | **{len(upstream_merged)}** |
| Upstream projects contributed to | **{len(projects)}** ({", ".join(f"`{p}`" for p in projects)}) |
| Upstream merge rate | **{rate}%** |
| Total PRs authored | **{len(prs)}** ({len(merged)} merged · {len(open_prs)} open) |
| Total stars earned | **{stars}** |

<sub>Auto-updated daily by GitHub Actions · Last updated: {today}</sub>
<!-- STATS:END -->"""

readme = Path("README.md")
text = readme.read_text()
new = re.sub(r"<!-- STATS:START -->.*?<!-- STATS:END -->", block, text, flags=re.S)
if new == text and "<!-- STATS:START -->" not in text:
    raise SystemExit("STATS markers not found in README.md")
readme.write_text(new)
print(f"upstream_merged={len(upstream_merged)} projects={len(projects)} rate={rate}% total_prs={len(prs)} stars={stars}")
