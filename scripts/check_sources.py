"""Looks for newer versions of the voices in sources.json.

A source has changed when a model, code or data file differs between the commit in use and the newest one; texts,
pictures and audio samples do not count. Prints a Markdown report, or nothing when all sources are the same.
Exit code 1 when a source could not be read."""
import json
import os
import sys
import urllib.parse
import urllib.request
from pathlib import Path

IGNORED = (".md", ".txt", ".png", ".jpg", ".jpeg", ".gif", ".svg", ".wav", ".mp3", ".flac", ".ogg", ".gitattributes", ".gitignore")


def get(url, token=None):
    headers = {"User-Agent": "calliope-voices"}
    if token:
        headers["Authorization"] = "Bearer " + token
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
        link = r.headers.get("Link") or ""
        return json.load(r), link.split("<")[1].split(">")[0] if 'rel="next"' in link else None


def hugging_face(repo, commit):
    head = get(f"https://huggingface.co/api/models/{repo}")[0]["sha"]

    def files(rev):
        out, url = {}, f"https://huggingface.co/api/models/{repo}/tree/{rev}?recursive=true"
        while url:
            page, url = get(url)
            out.update({f["path"]: f["oid"] for f in page if f["type"] == "file"})
        return out
    return head, files, f"https://huggingface.co/{repo}/commits/main"


def github(repo, commit):
    token = os.environ.get("GITHUB_TOKEN")
    api = f"https://api.github.com/repos/{repo}"
    head = get(f"{api}/commits/HEAD", token)[0]["sha"]

    def files(rev):
        tree = get(f"{api}/git/trees/{rev}?recursive=1", token)[0]
        if tree["truncated"]:
            raise ValueError("file list is not complete")
        return {f["path"]: f["sha"] for f in tree["tree"] if f["type"] == "blob"}
    return head, files, f"https://github.com/{repo}/compare/{commit}...{head}"


failed = False
for source in json.loads((Path(__file__).parent.parent / "sources.json").read_text(encoding="utf-8")):
    repo, commit = source["repo"], source["commit"]
    try:
        head, files, link = github(repo[7:], commit) if repo.startswith("github:") else hugging_face(repo, commit)
        if head == commit:
            continue
        old, new = files(commit), files(head)
    except Exception as e:
        failed = True
        print(f"{repo}: {e}", file=sys.stderr)
        continue
    changed = sorted(f for f in old.keys() | new.keys() if old.get(f) != new.get(f) and not f.lower().endswith(IGNORED))
    if changed:
        print(f"### {source['language']}: [{repo}]({link})\n\nIn use: `{commit[:8]}`, newest: `{head[:8]}`\n")
        for f in changed[:20]:
            print(f"- {'new' if f not in old else 'removed' if f not in new else 'changed'}: `{f.replace('`', '')}`")
        if len(changed) > 20:
            print(f"- and {len(changed) - 20} more")
        print()
sys.exit(failed)
