#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
update.py — 刷新 repos.json 里的动态字段（stars / forks / pushed_at / archived 等）。

数据源优先级：
  1. 本机 `gh` CLI（已登录，走认证额度）
  2. 环境变量 GITHUB_TOKEN / GH_TOKEN + REST API
  3. 都没有 -> 跳过刷新，直接退出 0（CI 里请务必配 token）

用法：
    python3 scripts/update.py
    python3 scripts/update.py --dry-run
    python3 scripts/update.py --only stargazers_count,forks_count
"""
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

HUB = Path(__file__).resolve().parents[1]
REPOS_JSON = HUB / "repos.json"
STALE_DAYS = 730

FIELDS = {
    "stars": "stargazers_count",
    "forks": "forks_count",
    "language": "language",
    "homepage": "homepage",
    "pushed_at": "pushed_at",
    "created_at": "created_at",
    "archived": "archived",
    "fork": "fork",
    "size_kb": "size",
    "description": "description",
}


def read_json(p: Path):
    return json.loads(p.read_text(encoding="utf-8-sig", errors="replace"))


def write_json(p: Path, data):
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def have_gh() -> bool:
    try:
        r = subprocess.run(["gh", "auth", "status"], capture_output=True, timeout=20)
        return r.returncode == 0
    except Exception:
        return False


def fetch_gh(full_name: str):
    r = subprocess.run(
        ["gh", "api", f"repos/{full_name}"],
        capture_output=True, timeout=60,
        env={**os.environ, "GH_PROMPT_DISABLED": "1", "GH_NO_UPDATE_NOTIFIER": "1"},
    )
    if r.returncode != 0:
        return None
    try:
        return json.loads(r.stdout.decode("utf-8", "replace"))
    except Exception:
        return None


def fetch_http(full_name: str, token: str):
    req = urllib.request.Request(
        f"https://api.github.com/repos/{full_name}",
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "User-Agent": "awesome-ai-reverse-engineering-updater",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8", "replace"))
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as e:
        print(f"  ! {full_name}: {e}", file=sys.stderr)
        return None


def main() -> int:
    dry = "--dry-run" in sys.argv
    only = None
    for i, a in enumerate(sys.argv):
        if a == "--only" and i + 1 < len(sys.argv):
            only = {x.strip() for x in sys.argv[i + 1].split(",") if x.strip()}

    if not REPOS_JSON.exists():
        print(f"ERROR: {REPOS_JSON} not found", file=sys.stderr)
        return 1

    rows = read_json(REPOS_JSON)
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    use_gh = have_gh()
    if not use_gh and not token:
        print("skip: no gh cli and no GITHUB_TOKEN -> nothing refreshed")
        return 0

    now = datetime.now(timezone.utc)
    changed = 0
    failed = []
    for idx, r in enumerate(rows, 1):
        fn = r.get("full_name")
        if not fn:
            continue
        d = fetch_gh(fn) if use_gh else fetch_http(fn, token)
        if not d:
            failed.append(fn)
            continue
        before = {k: r.get(k) for k in FIELDS}
        for key, api_key in FIELDS.items():
            if only and key not in only:
                continue
            if api_key == "size":
                r["size_kb"] = int(d.get("size") or 0)
            elif api_key == "archived":
                r["archived"] = bool(d.get("archived"))
            elif api_key == "fork":
                r["fork"] = bool(d.get("fork"))
            elif api_key in ("stargazers_count", "forks_count"):
                r[key] = int(d.get(api_key) or 0)
            else:
                r[key] = d.get(api_key) or ""
        # license / topics
        lic = (d.get("license") or {}).get("spdx_id")
        if lic:
            r["license"] = lic
        if d.get("topics"):
            r["topics"] = d["topics"]

        # flags: archived / stale
        flags = [f for f in (r.get("flags") or "").split(",") if f and f != "candidate"]
        if r.get("archived") and "archived" not in flags:
            flags.append("archived")
        if not r.get("archived") and "archived" in flags:
            flags.remove("archived")
        pushed = r.get("pushed_at") or ""
        if pushed:
            try:
                dt = datetime.fromisoformat(pushed.replace("Z", "+00:00"))
                if now - dt > timedelta(days=STALE_DAYS) and "stale" not in flags:
                    flags.append("stale")
                if now - dt <= timedelta(days=STALE_DAYS) and "stale" in flags:
                    flags.remove("stale")
            except Exception:
                pass
        r["flags"] = ",".join(flags)

        after = {k: r.get(k) for k in FIELDS}
        if before != after:
            changed += 1
        if idx % 20 == 0:
            print(f"  ... {idx}/{len(rows)}")
        time.sleep(0.12)

    if dry:
        print(f"dry-run: would update {changed} repos, failed {len(failed)}")
        return 0

    write_json(REPOS_JSON, rows)
    print(f"updated {changed}/{len(rows)} repos, failed {len(failed)}")
    if failed:
        print("failed: " + ", ".join(failed[:20]), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())