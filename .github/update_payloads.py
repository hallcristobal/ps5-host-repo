"""Bump payloads.json entries whose GitHub `source` has a newer non-prerelease release."""
import hashlib, json, os, re, sys, urllib.request

PATH = sys.argv[1] if len(sys.argv) > 1 else "payloads.json"
API = {"Accept": "application/vnd.github+json"}
if os.environ.get("GH_TOKEN"):
    API["Authorization"] = f"Bearer {os.environ['GH_TOKEN']}"


def get(url, headers={}):
    return urllib.request.urlopen(urllib.request.Request(url, headers=headers)).read()


with open(PATH) as f:
    catalog = json.load(f)

for p in catalog["payloads"]:
    m = re.match(r"https://github\.com/([^/]+/[^/]+)", p.get("source", ""))
    if not m:
        continue
    # /releases/latest already skips drafts and prereleases
    rel = json.loads(get(f"https://api.github.com/repos/{m[1]}/releases/latest", API))
    if rel["tag_name"] == p.get("version"):
        continue
    # ponytail: asset matched by exact `filename`; add a pattern field if a repo puts the version in asset names
    asset = next((a for a in rel["assets"] if a["name"] == p["filename"]), None)
    if not asset:
        print(f"::warning::{p['name']}: no asset named {p['filename']} in {rel['tag_name']}")
        continue
    p.update(
        version=rel["tag_name"],
        url=asset["browser_download_url"],
        last_update=rel["published_at"][:10],
        checksum=hashlib.sha256(get(asset["browser_download_url"])).hexdigest(),
    )
    print(f"{p['name']} -> {rel['tag_name']}")

with open(PATH, "w") as f:
    json.dump(catalog, f, indent=2, ensure_ascii=False)
    f.write("\n")
