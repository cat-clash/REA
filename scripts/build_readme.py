#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_readme.py — 由 repos.json 重建 README.md 与 docs/summaries-index.md。

不访问网络。CI 与本地都可跑：
    python3 scripts/build_readme.py
"""
import json
import re
import sys
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

HUB = Path(__file__).resolve().parents[1]
CONTENT = HUB / "content"

KIND_TITLE = [
    ("mcp", "MCP 服务器", "把逆向引擎接进 AI Agent 的标准接口"),
    ("skill", "Agent 技能包", "提示词 / 技能路由 / 工作流包，装进 Claude Code、Codex、Cursor 即可用"),
    ("workbench", "工作台与平台", "带 GUI 的集成环境，适合长时间深挖"),
    ("plugin", "插件（IDA / Ghidra / GDB / VS Code）", "给已有反编译器/调试器加能力"),
    ("tool", "工具与框架", "命令行与库，可脚本化、可批处理"),
    ("learn", "教程 / 书籍 / 靶场", "从零建立逆向能力"),
    ("awesome", "资源合集", "继续往外挖的入口"),
    ("case", "真实案例与复刻", "看别人怎么把闭源行为还原成可运行的实现"),
    ("defense", "防守与反逆向", "站在被分析方，做加固与对抗"),
]
TASK_TITLE = {
    "native": "二进制 / 原生程序（PE/ELF/Mach-O、.NET、WASM、内核）",
    "web": "Web / JS / Electron / 小程序",
    "mobile": "移动端（Android APK、iOS IPA、HarmonyOS HAP、Frida 动态）",
    "game": "游戏与内存（Unity/IL2CPP、指针扫描、Mod）",
    "firmware": "固件 / IoT（UART、JTAG、SPI）",
    "malware": "恶意样本与取证（YARA、沙箱、事件响应）",
    "ai-agent": "接入 AI Agent（MCP / Skill / Prompt）",
    "knowledge": "建立知识体系（教程、清单、方法论）",
    "defense": "防守 / 反逆向加固",
}
TASK_ORDER = ["native", "web", "mobile", "game", "firmware", "malware",
              "ai-agent", "knowledge", "defense"]


def read_text(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8-sig", errors="replace")
    except Exception:
        return ""


def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def zh(r, limit=46):
    t = esc(r.get("description_zh") or r.get("description"))
    if not t:
        return "—"
    if not re.search(r"[\u4e00-\u9fff]", t):
        m = re.match(r"(.+?[.!?])(\s|$)", t)
        if m:
            t = m.group(1)
        if len(t) > limit:
            cut = t[:limit]
            if " " in cut:
                cut = cut[: cut.rfind(" ")]
            t = cut.rstrip(" ,;:") + "…"
        return t
    if len(t) > limit:
        t = t[:limit].rstrip("，。；;,. ") + "…"
    return t


def main() -> int:
    rows = json.loads(read_text(HUB / "repos.json"))
    rows.sort(key=lambda r: (-int(r.get("stars") or 0), (r.get("full_name") or "").lower()))

    def cell(r):
        star = f"{int(r.get('stars') or 0):,}" if r.get("stars") else "—"
        arch = " ⚠️" if r.get("archived") else ""
        return (f"| [{esc(r['full_name'])}]({r['url']}) | {star}{arch} | "
                f"{esc(r.get('language')) or '—'} | {zh(r)} |")

    by_task, by_kind = {}, {}
    for r in rows:
        by_kind.setdefault(r.get("kind") or "tool", []).append(r)
        for t in (r.get("tasks") or ["native"]):
            by_task.setdefault(t, []).append(r)

    L = ["# Awesome AI Reverse Engineering", "",
         "> **全网 AI 辅助逆向工程资源索引**：MCP 服务器、Agent 技能包、逆向工具链与资源合集。中文优先、机器可读、自动更新。", ""]
    L += [f"**{len(rows)} 个仓库 · {len(by_task)} 个任务场景 · {len(by_kind)} 种形态** ｜ "
          "[`repos.json`](repos.json) ｜ [逐仓库中文摘要](docs/summaries-index.md) ｜ "
          "[用法速查](docs/usage-extracts.md) ｜ [自动更新](.github/workflows/update.yml)", "", "---", ""]

    intro = read_text(CONTENT / "intro.md").strip()
    if intro:
        L += [intro, "", "---", ""]

    L += ["## 30 秒速查：你要逆向什么？", "", "| 目标 | 首选（按 stars） | 数量 |", "|---|---|---:|"]
    for t in TASK_ORDER:
        items = sorted(by_task.get(t, []), key=lambda r: -int(r.get("stars") or 0))[:5]
        if not items:
            continue
        links = "、".join(f"[{r['name']}]({r['url']})" for r in items)
        L.append(f"| {TASK_TITLE.get(t, t)} | {links} | {len(by_task[t])} |")
    L += ["", "> 完整清单见下节。按用途筛选：`jq '.[] | select(.tasks | index(\"mobile\"))' repos.json`", "", "---", ""]

    L += ["## 完整清单（按形态）", ""]
    known_kinds = [k for k, _, _ in KIND_TITLE]
    order = known_kinds + [k for k in by_kind if k not in known_kinds]
    for key in order:
        items = by_kind.get(key)
        if not items:
            continue
        title, sub = dict((k, (t, s)) for k, t, s in KIND_TITLE).get(key, (key, ""))
        L += [f"### {title}（{len(items)}）", ""]
        if sub:
            L += [f"*{sub}*", ""]
        L += ["| 仓库 | ★ | 语言 | 说明 |", "|---|---:|---|---|"]
        L += [cell(r) for r in items]
        L.append("")
    L += ["---", ""]

    for name in ("how-to-use.md", "taxonomy.md", "faq.md"):
        block = read_text(CONTENT / name).strip()
        if block:
            L += [block, "", "---", ""]

    L += ["## 贡献", "",
          "1. 在 `repos.json` 追加一条（字段规范见 [CONTRIBUTING.md](CONTRIBUTING.md)）",
          "2. 本地跑 `pwsh scripts/update.ps1` 刷新 stars，再跑 `python3 scripts/build_readme.py` 重建表格",
          "3. 提 PR，CI 校验 JSON 结构与链接可达性", "", "---", ""]

    ack = read_text(CONTENT / "acknowledgement.md").strip()
    if ack:
        L += [ack, "", "---", ""]

    L += ["## 许可", "", "本索引库采用 MIT；被收录仓库各自保留原许可与著作权。", ""]
    (HUB / "README.md").write_text("\n".join(L), encoding="utf-8")

    S = ["# 逐仓库中文摘要索引", ""]
    for key in order:
        items = [r for r in by_kind.get(key, []) if r.get("summary_path")]
        if not items:
            continue
        title = dict((k, t) for k, t, _ in KIND_TITLE).get(key, key)
        S += [f"## {title}", "", "| 仓库 | ★ | 摘要 |", "|---|---:|---|"]
        for r in items:
            rel = r["summary_path"]
            if rel.startswith("docs/"):
                rel = rel[len("docs/"):]
            S.append(f"| [{r['full_name']}]({r['url']}) | {int(r.get('stars') or 0):,} | [{rel}]({rel}) |")
        S.append("")
    (HUB / "docs").mkdir(exist_ok=True)
    (HUB / "docs" / "summaries-index.md").write_text("\n".join(S), encoding="utf-8")

    print(f"README rebuilt: {len(L)} lines, {len(rows)} repos, "
          f"{len(by_kind)} kinds, {len(by_task)} tasks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())