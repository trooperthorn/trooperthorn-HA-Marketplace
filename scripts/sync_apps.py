"""Keep the hub's app folders and README index in step with the source repositories.

Usage:
  python scripts/sync_apps.py sync     # copy each app folder at its source's latest release
                                        # (default-branch head when the repo has no release)
  python scripts/sync_apps.py check    # fail if a folder differs from its pinned commit
  python scripts/sync_apps.py readme   # regenerate the index sections of README.md

sources.json lists the apps and Marketplace repositories; sources.lock.json records the
commit each app folder was copied from. Set GITHUB_TOKEN to raise the API rate limit.
"""

from __future__ import annotations

import io
import json
import os
import re
import shutil
import sys
import tarfile
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "sources.json"
LOCK = ROOT / "sources.lock.json"
README = ROOT / "README.md"
HUB_URL = "https://github.com/trooperthorn/trooperthorn-hacs"


def _get(url: str, accept: str = "application/vnd.github+json") -> bytes:
    req = urllib.request.Request(url, headers={"Accept": accept, "User-Agent": "hub-sync"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()


def _api(path: str) -> dict:
    return json.loads(_get(f"https://api.github.com/{path}"))


def resolve(owner: str, repo: str) -> tuple[str, str]:
    """Return (ref label, commit sha): latest release tag, else default-branch head."""
    try:
        tag = _api(f"repos/{owner}/{repo}/releases/latest")["tag_name"]
    except urllib.error.HTTPError as err:
        if err.code != 404:
            raise
        branch = _api(f"repos/{owner}/{repo}")["default_branch"]
        return f"branch:{branch}", _api(f"repos/{owner}/{repo}/commits/{branch}")["sha"]
    quoted = urllib.parse.quote(tag, safe="")
    return f"release:{tag}", _api(f"repos/{owner}/{repo}/commits/{quoted}")["sha"]


def extract(owner: str, repo: str, sha: str, path: str, dest: Path) -> None:
    """Extract <path> of <repo>@<sha> into dest (which must not exist)."""
    data = _get(f"https://api.github.com/repos/{owner}/{repo}/tarball/{sha}")
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tar:
        members = tar.getmembers()
        top = members[0].name.split("/", 1)[0]
        prefix = f"{top}/{path.strip('/')}/"
        picked = []
        for m in members:
            if not m.name.startswith(prefix):
                continue
            m.name = m.name[len(prefix):]
            if m.name:
                picked.append(m)
        if not picked:
            raise SystemExit(f"{repo}@{sha[:7]}: path {path!r} not found")
        dest.mkdir(parents=True)
        tar.extractall(dest, members=picked, filter="data")


def app_config(folder: Path) -> dict:
    f = folder / "config.yaml"
    return yaml.safe_load(f.read_text("utf-8")) if f.exists() else {}


def config_slug(folder: Path) -> str | None:
    return app_config(folder).get("slug")


def config_field(folder: Path, key: str) -> str:
    return " ".join(str(app_config(folder).get(key, "")).split()).replace("|", "\\|")


def _same_tree(a: Path, b: Path) -> list[str]:
    files = lambda p: {q.relative_to(p).as_posix() for q in p.rglob("*") if q.is_file()}
    fa, fb = files(a), files(b)
    diff = sorted(fa ^ fb)
    diff += [f for f in sorted(fa & fb) if (a / f).read_bytes() != (b / f).read_bytes()]
    return diff


def cmd_sync(cfg: dict) -> int:
    owner = cfg["owner"]
    lock = json.loads(LOCK.read_text("utf-8")) if LOCK.exists() else {}
    for app in cfg["apps"]:
        ref, sha = resolve(owner, app["repo"])
        with tempfile.TemporaryDirectory() as tmp:
            staged = Path(tmp) / app["slug"]
            extract(owner, app["repo"], sha, app["path"], staged)
            found = config_slug(staged)
            if found != app["slug"]:
                raise SystemExit(f"{app['repo']}/{app['path']}: config slug {found!r} != {app['slug']!r}")
            target = ROOT / app["slug"]
            if target.exists():
                shutil.rmtree(target)
            shutil.copytree(staged, target)
        lock[app["slug"]] = {"repo": app["repo"], "path": app["path"], "ref": ref, "sha": sha}
        print(f"{app['slug']:<20} {app['repo']}@{ref} ({sha[:7]})")
    LOCK.write_text(json.dumps(lock, indent=2, sort_keys=True) + "\n", "utf-8")
    return cmd_readme(cfg)


def cmd_check(cfg: dict) -> int:
    owner, errors = cfg["owner"], []
    lock = json.loads(LOCK.read_text("utf-8"))
    slugs = [a["slug"] for a in cfg["apps"]]
    if len(set(slugs)) != len(slugs):
        errors.append("duplicate slug in sources.json")
    if set(slugs) != set(lock):
        errors.append(f"sources.json and sources.lock.json list different apps: {sorted(set(slugs) ^ set(lock))}")
    for slug in slugs:
        folder = ROOT / slug
        if config_slug(folder) != slug:
            errors.append(f"{slug}: folder missing or config slug does not match folder name")
            continue
        pin = lock.get(slug)
        if not pin:
            continue
        with tempfile.TemporaryDirectory() as tmp:
            staged = Path(tmp) / slug
            extract(owner, pin["repo"], pin["sha"], pin["path"], staged)
            diff = _same_tree(staged, folder)
        if diff:
            errors.append(f"{slug}: differs from {pin['repo']}@{pin['sha'][:7]}: {diff[:5]}")
        else:
            print(f"{slug:<20} matches {pin['repo']}@{pin['sha'][:7]}")
    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)
    return 1 if errors else 0


def _section(text: str, name: str, body: str) -> str:
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if not pattern.search(text):
        raise SystemExit(f"README.md is missing the {start} / {end} markers")
    return pattern.sub(lambda _: f"{start}\n{body}\n{end}", text)


def cmd_readme(cfg: dict) -> int:
    owner = cfg["owner"]
    lock = json.loads(LOCK.read_text("utf-8")) if LOCK.exists() else {}
    rows = ["| App | Description | Version | Source |", "| --- | --- | --- | --- |"]
    for app in cfg["apps"]:
        folder = ROOT / app["slug"]
        ref = lock.get(app["slug"], {}).get("ref", "")
        note = "" if ref.startswith("release:") else " (default branch, no release yet)"
        rows.append(
            f"| {config_field(folder, 'name')} | {config_field(folder, 'description')} "
            f"| {config_field(folder, 'version')}{note} "
            f"| [{app['repo']}](https://github.com/{owner}/{app['repo']}) |"
        )
    badge = "https://my.home-assistant.io/badges/marketplace_repository.svg"
    mp = ["| Name | Type | Add | Source |", "| --- | --- | --- | --- |"]
    for item in sorted(cfg["marketplace"], key=lambda i: (i["category"], i["name"].lower())):
        q = urllib.parse.urlencode({"owner": owner, "repository": item["repo"], "category": item["category"]})
        link = f"https://my.home-assistant.io/redirect/hacs_repository/?{q}"
        kind = "Integration" if item["category"] == "integration" else "Dashboard card"
        mp.append(
            f"| {item['name']} | {kind} | [![Add]({badge})]({link}) "
            f"| [{item['repo']}](https://github.com/{owner}/{item['repo']}) |"
        )
    text = README.read_text("utf-8")
    text = _section(text, "apps", "\n".join(rows))
    text = _section(text, "marketplace", "\n".join(mp))
    README.write_text(text, "utf-8", newline="\n")
    print("README.md index regenerated")
    return 0


def main() -> int:
    cmds = {"sync": cmd_sync, "check": cmd_check, "readme": cmd_readme}
    if len(sys.argv) != 2 or sys.argv[1] not in cmds:
        print(__doc__)
        return 2
    return cmds[sys.argv[1]](json.loads(SOURCES.read_text("utf-8")))


if __name__ == "__main__":
    sys.exit(main())
