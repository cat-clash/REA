## 使用指南

### ① 按任务找工具

- **Android APK**：用 `iBotPeaches/Apktool` 反编译打底，`vaibhavpandeyvpz/apkstudio` 提供 IDE；交给 Agent 走 `zinja-coder/apktool-mcp-server`，脱壳与 hook 走 `index-login/MobileRE-Skill`。
- **Electron 应用**：先拆 `app.asar`，JS 层用 `zhizhuodemao/js-reverse-mcp`（有头 Chrome、断点、网络与 WebSocket）或 `vmoranv/jshookmcp`；想看这类应用怎么被加固，读 `qybaihe/bla`。
- **Unity 游戏**：`1llu50ry/Decompile` 的 IL2CPP 与反作弊知识库起手，动态侧配 `0xhackerfren/frida-game-hacking-mcp`，内存侧配 `miscusi-peek/cheatengine-mcp-bridge`。

### ② 给 AI Agent 装 MCP

最快的入门是 `npx rea-agents setup`——注册 REA 的 MCP 服务并装上配套 skill，重启 Agent 即可。已有 IDA 的话，`pip install https://github.com/mrexodia/ida-pro-mcp/archive/refs/heads/main.zip`，再 `ida-pro-mcp --install`；换别的客户端用 `ida-pro-mcp --config` 取 JSON 配置。Ghidra 路线零成本：`LaurieWired/GhidraMCP` 或 `bethington/ghidra-mcp`。

### ③ 程序化消费 repos.json

```bash
curl -s https://raw.githubusercontent.com/cat-clash/awesome-ai-reverse-engineering/main/hub/repos.json \
  | jq -r '.[] | select(.category=="移动端 · Android / iOS") | "\(.stars)\t\(.full_name)"' \
  | sort -rn | head -20
```

用 `archived` 与 `pushed_at` 剔掉停更仓库，用 `topics` 做关键词检索，用 `license` 做引入前的筛查。
