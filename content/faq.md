## 常见问题

### 需要 IDA Pro 吗？

不需要。免费路线是 Ghidra + `LaurieWired/GhidraMCP` 或 `bethington/ghidra-mcp`，再配 `NationalSecurityAgency/ghidra` 自带的反编译器和 `radare2` / `Cutter` / `x64dbg`，能力覆盖大部分日常任务。`mrexodia/ida-pro-mcp` 面向正版 IDA 9.x（含 idalib 无头模式），有 IDA 再用它最省事。

### 完全免费能干什么？

从装到跑通整条链都可以：Ghidra 反编译、x64dbg 动态调试、ImHex 看二进制、Apktool 拆 APK、Frida 做运行期 hook、`pwndbg` 与 `gef` 打 pwn，全部开源。AI 侧也没有强制付费项——本地模型、免费 API、订阅客户端都能接 MCP。

### MCP 是什么，非要 Claude 吗？

MCP（Model Context Protocol）是让模型调用外部工具的协议，服务端暴露「反编译这个函数」「hook 这个方法」之类的工具，客户端负责让模型去调。客户端不只 Claude Code：Codex、Cursor、Cline、Gemini CLI 以及各类支持 MCP 的编辑器都能接，`ida-pro-mcp --config` 就是给这些客户端生成配置的。

### 这些工具合法吗？

本库索引的是工具本身；它面向的正当场景是分析你拥有或已获授权的软件、互操作性研究、安全测试与 CTF、软件保存——这些在各司法辖区都有成熟先例。具体某个工具或某次使用是否越界，取决于你对目标软件的权利和当地法律，引入前看一眼记录里的 `license` 字段更实际。

### 中文项目有哪些？

`bbylw/rea-cn`（REA 中文版）、`zhaoxuya520/reverse-skill`（逆向与授权渗透技能路由包）、`zhizhuodemao/js-reverse-mcp`、`index-login/MobileRE-Skill`、`ZSA233/frida-analykit`、`suifei/fridare`、`woq/elang-re`（易语言逆向）、`DiscoverBox/awesome-ai-reverse-engineering`。中文说明与中文文档是这批项目的共同点。

### 怎么跟 rea 配合？

把 rea 当调度层：`npx rea-agents setup` 注册它的 MCP 服务与 skill，遇到具体平台再挂对应的专用服务器（Ghidra、Frida、JADX、Cheat Engine）。rea 负责流程与取证，专用服务器负责深挖，两者共用同一个 Agent 上下文。

### 我想加自己的仓库怎么办？

在 `repos.txt` 或 `repos.json` 里加一条记录提 PR：`category` 必须用已有分类名，`description_zh` 必填且不超过 40 字，其余字段照 GitHub API 原样填。合并后下一次每周刷新会自动补上 stars 与存活状态。

### stars 为什么每周变？

数字由 GitHub Actions 每周重抓一次 GitHub API 写入 `repos.json`，不是实时值。它只用来粗略判断活跃度，别当质量分：老牌工具 stars 高但可能已经停更，反过来新项目升得快。真要判断能不能用，看 `pushed_at` 和 `archived` 更准。
