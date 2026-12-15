#!/usr/bin/env python3
"""
拾源 (Radar 2.0) Data Pipeline
- Preserves all existing blogger repos & enrichment metadata
- Fetches live GitHub Trending ("开源活水") & Overseas Geek repos/stars
- Supports --unlock-daily to automatically promote 1 new curator per day from curator_queue.json
- Global deduplication by full_name (lowercase), merging people & curators arrays
- Pure Python stdlib (zero pip deps) so it runs identically on Mac and GitHub Actions
"""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import json
import os
import re
import socket
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUEUE_PATH = ROOT / "scripts" / "curator_queue.json"
CACHE_PATH = ROOT / "scripts" / "radar_enrichment_cache.json"
DATA_PATH = ROOT / "docs" / "public" / "radar" / "data.json"


def get_github_token() -> str:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    if token:
        return token.strip()
    for gh_bin in ("/opt/homebrew/bin/gh", "gh"):
        try:
            res = subprocess.run([gh_bin, "auth", "token"], capture_output=True, text=True, timeout=5)
            if res.returncode == 0 and res.stdout.strip():
                return res.stdout.strip()
        except Exception:
            continue
    return ""


def build_opener():
    proxy_url = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy") or ""
    if not proxy_url:
        try:
            with socket.create_connection(("127.0.0.1", 7890), timeout=0.4):
                proxy_url = "http://127.0.0.1:7890"
        except OSError:
            pass
    if proxy_url:
        return urllib.request.build_opener(urllib.request.ProxyHandler({"http": proxy_url, "https": proxy_url}))
    return urllib.request.build_opener()


def gh_get(path: str, token: str, opener) -> dict | list | None:
    url = f"https://api.github.com/{path.lstrip('/')}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "PickSource-Radar-v2",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with opener.open(req, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        print(f"[warn] GitHub API {e.code} on {path}", file=sys.stderr)
        return None
    except Exception as e:
        print(f"[warn] GitHub API error on {path}: {e}", file=sys.stderr)
        return None


def detect_english_text(text: str) -> bool:
    cjk = len(re.findall(r"[\u4e00-\u9fff]", text or ""))
    latin = len(re.findall(r"[A-Za-z]", text or ""))
    return latin >= 15 and cjk < 6


def map_scene(name: str, desc: str, topics: list[str], old_cat: str = "") -> str:
    text = f"{name} {desc} {' '.join(topics or [])} {old_cat}".lower()
    if old_cat == "REA 逆向" or re.search(
        r"\b(reverse[- ]engineer|ghidra|radare2|x64dbg|apktool|imhex|ida-pro|mastg|mitmproxy2swagger|decompiler|disassembl|rea)\b",
        text,
    ):
        return "逆向与底层"
    if old_cat == "搞钱灵感" or any(
        k in text for k in ["saas", "indie", "money", "monetiz", "seo", "boilerplate", "shipfree", "opc", "side-business", "side-bussiness", "搞钱", "变现", "出海", "公众号", "小红书", "自媒体"]
    ):
        return "搞钱与内容"
    if any(
        k in text for k in ["agent", "mcp", "claude", "codex", "skill", "llm", "prompt", "workflow", "browser-use", "swarm", "openai", "gemini", "rag", "eval", "copilot"]
    ):
        return "AI Agent 与工作流"
    if any(
        k in text for k in ["slide", "poster", "card", "design", "ui", "canvas", "svg", "diagram", "comic", "infographic", "three.js", "shader", "motion", "video", "remotion", "cover", "font", "theme", "visual"]
    ):
        return "创意与视觉"
    if any(
        k in text for k in ["read", "book", "paper", "learn", "tutorial", "course", "micrograd", "from-scratch", "explorable", "algorithm", "math", "note", "obsidian", "rss", "epub", "podcast", "translate", "study", "notebooklm"]
    ):
        return "交互原理与学习"
    return "效率微工具"


def canonical_full_name(url: str, fallback: str) -> str:
    m = re.match(r"https://github\.com/([^/]+/[^/?#]+)", url or "")
    return m.group(1).lower() if m else (fallback or "").lower()


def repo_to_item(raw: dict, person_id: str, curator_name: str, is_hot: bool = False) -> dict:
    full_name = (raw.get("full_name") or "").lower()
    owner = (raw.get("owner") or {}).get("login") or full_name.split("/")[0]
    name = raw.get("name") or full_name.split("/")[-1]
    desc = (raw.get("description") or "").strip()
    topics = raw.get("topics") or []
    scene = map_scene(name, desc, topics)
    return {
        "id": full_name,
        "full_name": full_name,
        "name": name,
        "owner": owner,
        "author": person_id,
        "author_label": curator_name,
        "desc": desc,
        "lead": "",
        "bullets": [],
        "stars": int(raw.get("stargazers_count") or 0),
        "lang": raw.get("language") or "",
        "pushed": (raw.get("pushed_at") or "")[:10],
        "url": raw.get("html_url") or f"https://github.com/{full_name}",
        "cat": scene,
        "scene": scene,
        "is_english": detect_english_text(desc),
        "is_hot": is_hot,
        "people": [person_id],
        "curators": [curator_name],
        "ai_summary_zh": "",
        "core_highlights": [],
        "glossary": [],
        "pain_point": "",
        "solution": "",
        "incremental_value": "",
    }


def merge_item(existing: dict, incoming: dict) -> dict:
    # Keep richer existing fields (e.g., README lead/bullets, old ID, AI enrichments)
    if incoming.get("stars", 0) > existing.get("stars", 0):
        existing["stars"] = incoming["stars"]
    if incoming.get("pushed", "") > existing.get("pushed", ""):
        existing["pushed"] = incoming["pushed"]
    if not existing.get("desc") and incoming.get("desc"):
        existing["desc"] = incoming["desc"]
    if not existing.get("lang") and incoming.get("lang"):
        existing["lang"] = incoming["lang"]
    if incoming.get("is_hot"):
        existing["is_hot"] = True

    people = list(existing.get("people") or [])
    for pid in incoming.get("people") or []:
        if pid and pid not in people:
            people.append(pid)
    existing["people"] = people

    curators = list(existing.get("curators") or [])
    for cname in incoming.get("curators") or []:
        if cname and cname not in curators:
            curators.append(cname)
    existing["curators"] = curators
    return existing


def fetch_geek_items(curator: dict, token: str, opener) -> list[dict]:
    uid = curator["id"]
    cname = curator["name"]
    collected: dict[str, dict] = {}

    # 1) Original repos owned by this geek (top 25 by stars)
    owned = gh_get(f"users/{uid}/repos?per_page=100&sort=updated", token, opener) or []
    if isinstance(owned, list):
        orig = [r for r in owned if isinstance(r, dict) and not r.get("fork") and not r.get("archived")]
        orig.sort(key=lambda r: (r.get("stargazers_count") or 0, r.get("pushed_at") or ""), reverse=True)
        for r in orig[:25]:
            it = repo_to_item(r, uid, cname, is_hot=False)
            collected[it["full_name"]] = it

    # 2) Latest 20 starred repos (fresh discovery signal)
    starred = gh_get(f"users/{uid}/starred?per_page=20&sort=created&direction=desc", token, opener) or []
    if isinstance(starred, list):
        for r in starred:
            if not isinstance(r, dict) or r.get("archived"):
                continue
            it = repo_to_item(r, uid, cname, is_hot=False)
            if it["full_name"] not in collected:
                collected[it["full_name"]] = it

    return list(collected.values())


def fetch_trending_items(token: str, opener) -> list[dict]:
    today = dt.date.today()
    since_21d = (today - dt.timedelta(days=21)).isoformat()
    since_7d = (today - dt.timedelta(days=7)).isoformat()
    queries = [
        f"created:>{since_21d} stars:>150",
        f"pushed:>{since_7d} stars:>2000 topic:ai",
        f"pushed:>{since_7d} stars:>1500 topic:developer-tools",
    ]
    out: dict[str, dict] = {}
    for q in queries:
        qs = urllib.parse.urlencode({"q": q, "sort": "stars", "order": "desc", "per_page": 20})
        res = gh_get(f"search/repositories?{qs}", token, opener)
        if not isinstance(res, dict):
            continue
        for r in res.get("items") or []:
            if not isinstance(r, dict) or r.get("archived") or r.get("fork"):
                continue
            it = repo_to_item(r, "trending", "开源活水", is_hot=True)
            out[it["full_name"]] = it
    return list(out.values())


def apply_cache(item: dict, cache: dict) -> dict:
    fn = item["full_name"]
    en = cache.get(fn)
    if en:
        if "is_english" in en:
            item["is_english"] = en["is_english"]
        if en.get("ai_summary_zh"):
            item["ai_summary_zh"] = en["ai_summary_zh"]
        if en.get("core_highlights"):
            item["core_highlights"] = en["core_highlights"][:2]
        if en.get("glossary"):
            item["glossary"] = en["glossary"][:3]
        if en.get("pain_point"):
            item["pain_point"] = en["pain_point"]
        if en.get("solution"):
            item["solution"] = en["solution"]
        if en.get("incremental_value"):
            item["incremental_value"] = en["incremental_value"]
    return item


def translate_en_to_zh(text: str, opener) -> str:
    text = (text or "").strip()
    if not text:
        return ""
    qs = urllib.parse.urlencode({"client": "gtx", "sl": "en", "tl": "zh-CN", "dt": "t", "q": text[:600]})
    url = f"https://translate.googleapis.com/translate_a/single?{qs}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with opener.open(req, timeout=12) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if isinstance(data, list) and data and isinstance(data[0], list):
                parts = [seg[0] for seg in data[0] if isinstance(seg, list) and seg and seg[0]]
                return "".join(parts).strip()
    except Exception:
        return ""
    return ""


def translate_missing_english(items: list[dict], cache: dict, opener) -> int:
    targets = [
        it for it in items
        if it.get("is_english") and not it.get("ai_summary_zh") and (it.get("desc") or it.get("lead"))
    ]
    if not targets:
        return 0

    def _job(it: dict) -> tuple[str, str]:
        src = (it.get("desc") or it.get("lead") or "").strip()
        zh = translate_en_to_zh(src, opener)
        return it["full_name"], zh

    translated = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for fn, zh in ex.map(_job, targets):
            if zh:
                translated += 1
                entry = cache.setdefault(fn, {"is_english": True})
                if not entry.get("ai_summary_zh"):
                    entry["ai_summary_zh"] = zh
                    entry["translated_at"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    if translated > 0:
        for it in items:
            if not it.get("ai_summary_zh"):
                en = cache.get(it["full_name"])
                if en and en.get("ai_summary_zh"):
                    it["ai_summary_zh"] = en["ai_summary_zh"]
        CACHE_PATH.write_text(json.dumps(cache, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return translated


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--unlock-daily", action="store_true", help="Unlock 1 new curator from queue if not yet unlocked today")
    parser.add_argument("--refresh-bloggers", action="store_true", help="Also refresh original repos for Chinese bloggers")
    args = parser.parse_args()

    queue_cfg = json.loads(QUEUE_PATH.read_text(encoding="utf-8"))
    cache = json.loads(CACHE_PATH.read_text(encoding="utf-8")) if CACHE_PATH.exists() else {}
    existing_data = json.loads(DATA_PATH.read_text(encoding="utf-8")) if DATA_PATH.exists() else {}

    today_str = dt.date.today().isoformat()
    unlocked_name = ""
    if args.unlock_daily and queue_cfg.get("last_unlock_date") != today_str and queue_cfg.get("queue"):
        next_curator = queue_cfg["queue"].pop(0)
        next_curator["added_at"] = today_str
        # Insert right after 开源活水 so new discovery is easy to spot
        queue_cfg["active_curators"].insert(1, next_curator)
        queue_cfg["last_unlock_date"] = today_str
        unlocked_name = next_curator["name"]
        QUEUE_PATH.write_text(json.dumps(queue_cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[unlock] Promoted new daily curator: {unlocked_name} ({next_curator['id']})")

    active_curators = queue_cfg["active_curators"]
    curator_map = {c["id"]: c for c in active_curators}

    # 1) Seed registry from existing data.json so all 440+ blogger repos & old IDs are preserved
    by_full: dict[str, dict] = {}
    for raw in existing_data.get("items") or []:
        fn = canonical_full_name(raw.get("url", ""), raw.get("full_name") or raw.get("id", ""))
        if not fn:
            continue
        author_id = raw.get("author") or fn.split("/")[0]
        # Skip old synthetic topic-only pseudo-people from people array unless also a curator; keep item in pool!
        author_label = raw.get("author_label") or (curator_map.get(author_id, {}).get("name") or author_id)
        scene = map_scene(raw.get("name", ""), raw.get("desc", ""), [], raw.get("cat", ""))

        people = list(raw.get("people") or [])
        if author_id in curator_map and author_id not in people:
            people.append(author_id)

        curators = list(raw.get("curators") or raw.get("source_curators") or [])
        if not curators and author_label:
            curators = [author_label]

        item = {
            "id": raw.get("id") or fn,
            "full_name": fn,
            "name": raw.get("name") or fn.split("/")[-1],
            "owner": raw.get("owner") or fn.split("/")[0],
            "author": author_id,
            "author_label": author_label,
            "desc": raw.get("desc") or "",
            "lead": raw.get("lead") or "",
            "bullets": raw.get("bullets") or [],
            "stars": int(raw.get("stars") or 0),
            "lang": raw.get("lang") or "",
            "pushed": raw.get("pushed") or "",
            "url": raw.get("url") or f"https://github.com/{fn}",
            "cat": scene,
            "scene": scene,
            "is_english": bool(raw.get("is_english")) if "is_english" in raw else detect_english_text(raw.get("desc") or ""),
            "is_hot": bool(raw.get("is_hot")),
            "people": people,
            "curators": curators,
            "ai_summary_zh": raw.get("ai_summary_zh") or "",
            "core_highlights": raw.get("core_highlights") or [],
            "glossary": raw.get("glossary") or [],
            "pain_point": raw.get("pain_point") or "",
            "solution": raw.get("solution") or "",
            "incremental_value": raw.get("incremental_value") or "",
        }
        if fn in by_full:
            merge_item(by_full[fn], item)
        else:
            by_full[fn] = item

    # Reset stale trending flags so 开源活水 always reflects fresh daily rising repos
    for it in by_full.values():
        it["is_hot"] = False
        if "trending" in it["people"]:
            it["people"] = [p for p in it["people"] if p != "trending"]
        if "开源活水" in it["curators"]:
            it["curators"] = [c for c in it["curators"] if c != "开源活水"]

    token = get_github_token()
    opener = build_opener()
    print(f"[info] GitHub token present: {bool(token)}")

    # 2) Fetch fresh 开源活水
    trending_items = fetch_trending_items(token, opener)
    print(f"[info] Fetched {len(trending_items)} live trending repos")
    for it in trending_items:
        fn = it["full_name"]
        if fn in by_full:
            merge_item(by_full[fn], it)
        else:
            by_full[fn] = it

    # 3) Fetch overseas geeks (owned + recent stars)
    for c in active_curators:
        if c.get("kind") == "geek":
            items = fetch_geek_items(c, token, opener)
            print(f"[info] Fetched {len(items)} repos/stars for {c['name']} ({c['id']})")
            for it in items:
                fn = it["full_name"]
                if fn in by_full:
                    merge_item(by_full[fn], it)
                else:
                    by_full[fn] = it
        elif args.refresh_bloggers and c.get("kind") == "blogger":
            owned = gh_get(f"users/{c['id']}/repos?per_page=100&sort=pushed", token, opener) or []
            if isinstance(owned, list):
                cnt = 0
                for r in owned:
                    if isinstance(r, dict) and not r.get("fork"):
                        it = repo_to_item(r, c["id"], c["name"], is_hot=False)
                        fn = it["full_name"]
                        if fn in by_full:
                            merge_item(by_full[fn], it)
                        else:
                            by_full[fn] = it
                        cnt += 1
                print(f"[info] Refreshed {cnt} repos for blogger {c['name']}")

    # 4) Apply enrichment cache & auto-translate any missing English summaries into Chinese
    final_items = []
    for it in by_full.values():
        apply_cache(it, cache)
        if not it["curators"]:
            it["curators"] = [it["author_label"] or it["owner"]]
        final_items.append(it)

    newly_translated = translate_missing_english(final_items, cache, opener)
    print(f"[info] Auto-translated {newly_translated} English repos into Chinese")

    final_items.sort(key=lambda x: (x.get("stars", 0), x.get("pushed", "")), reverse=True)

    # Compute counts per active curator
    people_out = []
    for c in active_curators:
        cnt = sum(1 for it in final_items if c["id"] in it["people"])
        people_out.append({
            "id": c["id"],
            "name": c["name"],
            "bio": c.get("bio", ""),
            "live": bool(c.get("live")),
            "count": cnt,
            "added_at": c.get("added_at", ""),
        })

    payload = {
        "schema_version": 2,
        "app_name": "拾源",
        "updated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "unlocked_today": unlocked_name,
        "total": len(final_items),
        "people": people_out,
        "items": final_items,
    }
    DATA_PATH.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"[done] Wrote {len(final_items)} total deduplicated repos across {len(people_out)} curators -> {DATA_PATH}")


if __name__ == "__main__":
    main()
