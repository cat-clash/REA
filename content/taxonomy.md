## 分类体系说明

本库按「能不能直接让 Agent 干活」排序，而不是按工具类型罗列。一个仓库可能同时符合两类（比如 `zhizhuodemao/js-reverse-mcp` 既是 MCP 服务器也是 Web 逆向工具），入库时以它最常用的入口为准。

下面 13 个标识是内部分类口径（对应 `repos.txt` 的 `category` 列）；主 README 的目录按任务场景把体量小的几类并进了相邻分组，对照关系如下：

| 标识 | 主 README 中的分组 |
| --- | --- |
| `rea` | 同源 · 逆向一切 |
| `mcp` | AI + MCP 二进制分析 |
| `skill` | Agent Skill 包 · Prompt |
| `tool` | 经典工具链 |
| `awesome` | Awesome 合集 |
| `learn` | 学习 · 资源 |
| `web` | Web / JS 逆向 |
| `mobile` | 移动端 · Android / iOS |
| `game` | 游戏 · 内存 |
| `workbench` | 并入 AI + MCP 二进制分析 |
| `blue` | 并入 同源 · 逆向一切 |
| `plugin` | 并入 Agent Skill 包 · Prompt 与 经典工具链 |
| `case` | 并入 经典工具链 |

### rea · 同源「逆向一切」

母项目 `morluto/rea` 及其分支、复刻：用 MCP 服务把二进制、应用与运行时行为串起来分析。`bbylw/rea-cn` 是中文版，`storytold/craft-anything` 走「先搞懂原理、再照做复刻」的路线。

### mcp · MCP 服务器

把 IDA、Ghidra、Frida、JADX 等能力包成 MCP 服务，让大模型能直接调用。`mrexodia/ida-pro-mcp`、`LaurieWired/GhidraMCP`、`bethington/ghidra-mcp` 是主力，`2akouwu/reverify` 解决「模型瞎猜」这个真问题。

### skill · Agent 技能 / 提示词包

不提供二进制接口，只提供「怎么干」的结构化知识：流程、路由、检查清单。`zhaoxuya520/reverse-skill` 做技能路由，`index-login/MobileRE-Skill` 专攻移动端，`ljagiello/ctf-skills` 面向 CTF。

### workbench · 工作台

把多个引擎、任务编排和界面装进一个成品应用，开箱即用。目前代表是 `LING71671/open-reverselab`，桌面端集成 Ghidra、Frida、x64dbg、Rizin 的 MCP 工具。

### plugin · IDA / Ghidra / Binary Ninja 插件

宿主在反汇编器里、补足分析体验的扩展：`JusticeRage/Gepetto` 接大模型，`gaasedelen/lighthouse` 看覆盖率，`bootleg/ret-sync` 同步调试器与反汇编视图。

### tool · 经典逆向工具链

不依赖 AI 也照样干活的基础设施：`NationalSecurityAgency/ghidra`、`x64dbg`、`radare2`、`rizinorg/cutter`、`WerWolv/ImHex`、`iBotPeaches/Apktool`、`frida` 系列脚本。AI 方案再花，最后仍要落到这些工具上取证。

### awesome · 资源合集

他人维护的清单与索引，价值在覆盖面。`alphaSeclab/awesome-reverse-engineering` 老而全，`DiscoverBox/awesome-ai-reverse-engineering` 和 `yibie/awesome-rea` 更贴 AI 主题。

### learn · 教程与书

从零补基础的地方：`mytechnotalent/Reverse-Engineering` 覆盖多架构汇编，`HackTricks-wiki/hacktricks` 当查询手册用，`OWASP/mastg` 是移动端测试的标准清单。

### case · 真实案例

能读到「逆完之后做成了什么」的完整项目：`librepods-org/librepods` 把 AirPods 从苹果生态里解出来，`JCodesMore/ai-website-cloner-template` 演示用 Agent 复刻网站。看案例比看工具列表更快建立判断力。

### blue · 防守 / 反逆向

逆向的另一面：加固、混淆、检测 AI 逆向代理。`qybaihe/bla` 是这一类的代表，保护 JS/Electron/WASM/原生二进制与 Android DEX。做防护和做分析一样，都得先知道对面怎么动手。

### game · 游戏与内存

面向游戏内存与资产的专门一类：`miscusi-peek/cheatengine-mcp-bridge` 把 Cheat Engine 接到 Agent，`0xhackerfren/frida-game-hacking-mcp` 用 Frida 复刻同类能力，`rehan-remade/universal-modder` 让 Agent 改自己拥有的游戏。

### web · JS / Web 逆向

混淆、反调试、CDP 断点、接口还原。`zhizhuodemao/js-reverse-mcp` 走有头 Chrome 与网络分析，`vmoranv/jshookmcp` 走大而全的工具集路线，两者都面向 Agent 优先的工作流。

### mobile · 移动端

Android 与 iOS 的静态、动态分析：Apktool / jadx / smali 打底，Frida 做运行期。`index-login/MobileRE-Skill`、`Wtrwx/vesper`（iOS）、`lkimuk/ReArk`（含 HarmonyOS NEXT）、`suifei/fridare` 都在这一格。
