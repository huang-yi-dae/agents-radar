#!/usr/bin/env python3
"""Gather raw data for agents-radar daily digest WITHOUT any LLM call."""
import json, subprocess, os, sys, re, urllib.request, urllib.parse, time, datetime

OUT = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)
TOKEN = os.environ.get("GITHUB_TOKEN", "")
SINCE = "2026-08-25T00:00:00Z"  # ~24h window back from 2026-08-26 02:30 CST

CLI = [
    ("claude-code", "anthropics/claude-code", "Claude Code"),
    ("codex", "openai/codex", "OpenAI Codex"),
    ("gemini-cli", "google-gemini/gemini-cli", "Gemini CLI"),
    ("copilot-cli", "github/copilot-cli", "GitHub Copilot CLI"),
    ("kimi-cli", "MoonshotAI/kimi-cli", "Kimi Code CLI"),
    ("opencode", "anomalyco/opencode", "OpenCode"),
    ("qwen-code", "QwenLM/qwen-code", "Qwen Code"),
    ("deepseek-harness", "deepseek-ai/deepseek-harness", "DeepSeek Harness"),
]
SKILLS = ("anthropics/skills", "Claude Code Skills")
OPENCLAW = ("openclaw/openclaw", "OpenClaw")
PEERS = [
    ("HKUDS/nanobot", "NanoBot"), ("zeroclaw-labs/zeroclaw", "Zeroclaw"),
    ("sipeed/picoclaw", "PicoClaw"), ("qwibitai/nanoclaw", "NanoClaw"),
    ("nullclaw/nullclaw", "NullClaw"), ("nearai/ironclaw", "IronClaw"),
    ("netease-youdao/LobsterAI", "LobsterAI"), ("TinyAGI/tinyclaw", "TinyClaw"),
    ("agentscope-ai/CoPaw", "CoPaw"), ("moltis-org/moltis", "Moltis"),
    ("qhkm/zeptoclaw", "ZeptoClaw"), ("gaoyangz77/easyclaw", "EasyClaw"),
]
TOPICS = [
    ("topic:ai-agent", "AI Agent 框架"),
    ("topic:llm", "大模型（LLM）"),
    ("topic:rag", "RAG 检索增强生成"),
    ("topic:vector-database", "向量数据库"),
    ("topic:large-language-model", "LLM 模型"),
    ("topic:machine-learning", "机器学习"),
]
HN_QUERIES = ["AI", "LLM", "Claude", "OpenAI", "Anthropic", "machine learning"]


def gh_api(path, jq=None, paginate=False):
    cmd = ["gh", "api", path]
    if paginate:
        cmd.append("--paginate")
    if jq:
        cmd += ["--jq", jq]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        return None
    if jq:
        try:
            return json.loads(r.stdout)
        except Exception:
            return None
    return r.stdout


def fetch_repo(slug, since):
    issues_jq = ('map({number,title,state,comments,created_at,updated_at,html_url,'
                 'user:(.user.login),labels:(.labels|map(.name)),'
                 'reactions_total:(.reactions.total_count),'
                 'reactions_plus1:(.reactions["+1"]//0),'
                 'is_pr:(has("pull_request"))})')
    data = gh_api(f"repos/{slug}/issues?state=all&since={since}&per_page=100&sort=updated&direction=desc", issues_jq)
    releases = gh_api(f"repos/{slug}/releases?per_page=10",
                      'map({tag_name,name,created_at,html_url,prerelease})')
    return {"issues_prs": data or [], "releases": releases or []}


print("== Gathering repo data ==")
repos_all = {}
for rid, slug, name in CLI:
    print(f"  CLI {slug}...")
    repos_all[rid] = {"slug": slug, "name": name, **fetch_repo(slug, SINCE)}
print(f"  Skills {SKILLS[0]}...")
repos_all["skills"] = {"slug": SKILLS[0], "name": SKILLS[1], **fetch_repo(SKILLS[0], SINCE)}
print(f"  OpenClaw {OPENCLAW[0]}...")
repos_all["openclaw"] = {"slug": OPENCLAW[0], "name": OPENCLAW[1], **fetch_repo(OPENCLAW[0], SINCE)}
for slug, name in PEERS:
    rid = slug.split("/")[-1].lower()
    print(f"  Peer {slug}...")
    repos_all[rid] = {"slug": slug, "name": name, **fetch_repo(slug, SINCE)}

with open(os.path.join(OUT, "repos.json"), "w") as f:
    json.dump(repos_all, f, ensure_ascii=False, indent=1)
print(f"  saved repos.json ({len(repos_all)} repos)")

# ---- Trending HTML ----
print("== Trending HTML ==")
trending = []
try:
    req = urllib.request.Request("https://github.com/trending",
                                 headers={"User-Agent": "Mozilla/5.0 agents-radar"})
    html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    blocks = re.findall(r'<article class="Box-row">(.*?)</article>', html, re.S)
    for b in blocks:
        m = re.search(r'<h2[^>]*>.*?<a href="/([^"]+)"', b, re.S)
        if not m:
            continue
        repo = m.group(1)
        d = re.search(r'class="col-9 color-fg-muted[^"]*"[^>]*>(.*?)</p>', b, re.S)
        desc = re.sub(r"<[^>]+>", "", d.group(1)).strip() if d else ""
        s = re.search(r'class="d-inline-block float-sm-right">\s*([\d,]+) stars today', b)
        stars = s.group(1) if s else "?"
        trending.append({"repo": repo, "stars_today": stars, "desc": desc})
    print(f"  trending rows: {len(trending)}")
except Exception as e:
    print(f"  trending fetch failed: {e}")
    trending = []

# ---- Trending topics via gh search ----
print("== Trending topics ==")
topic_results = {}
seven_days_ago = "2026-08-19"
for q, label in TOPICS:
    print(f"  {label}...")
    cmd = ["gh", "search", "repos", f"{q} pushed:>{seven_days_ago}",
           "--sort", "stars", "--limit", "15",
           "--json", "fullName,stargazersCount,description,url"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    items = json.loads(r.stdout) if r.returncode == 0 else []
    topic_results[label] = items
with open(os.path.join(OUT, "trending.json"), "w") as f:
    json.dump({"trending": trending, "topics": topic_results}, f, ensure_ascii=False, indent=1)
print("  saved trending.json")

# ---- HN Algolia ----
print("== HN ==")
since_ts = int(time.time()) - 24 * 3600
seen = {}
for q in HN_QUERIES:
    try:
        url = ("https://hn.algolia.com/api/v1/search_by_date?tags=story&query="
               + urllib.parse.quote(q) + f"&numericFilters=created_at_i>{since_ts}&hitsPerPage=30")
        req = urllib.request.Request(url, headers={"User-Agent": "agents-radar/1.0"})
        data = json.load(urllib.request.urlopen(req, timeout=30))
        for h in data.get("hits", []):
            oid = h.get("objectID")
            if oid in seen:
                continue
            hn = f"https://news.ycombinator.com/item?id={oid}"
            seen[oid] = {"id": oid, "title": h.get("title"), "url": h.get("url") or hn,
                         "hnUrl": hn, "points": h.get("points", 0),
                         "comments": h.get("num_comments", 0), "author": h.get("author"),
                         "createdAt": h.get("created_at")}
    except Exception as e:
        print(f"  query '{q}' failed: {e}")
stories = sorted(seen.values(), key=lambda x: x["points"], reverse=True)[:30]
with open(os.path.join(OUT, "hn.json"), "w") as f:
    json.dump({"stories": stories, "total_unique": len(seen)}, f, ensure_ascii=False, indent=1)
print(f"  saved hn.json ({len(stories)} stories, {len(seen)} unique)")

print("DONE")
