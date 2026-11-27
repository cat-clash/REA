# Awesome AI Reverse Engineering

> **全网 AI 辅助逆向工程资源索引**：MCP 服务器、Agent 技能包、逆向工具链与资源合集。中文优先、机器可读、自动更新。

**97 个仓库 · 9 个任务场景 · 9 种形态** ｜ [`repos.json`](repos.json) ｜ [逐仓库中文摘要](docs/summaries-index.md) ｜ [用法速查](docs/usage-extracts.md) ｜ [自动更新](.github/workflows/update.yml)

---

## 项目简介

AI 已经能读汇编、猜结构体、批量改符号，但工具散在 GitHub 各处：MCP 服务器、Agent Skill 包、IDA 插件、Frida 脚本、Awesome 长列表，中文资料更碎。本库把「AI + 逆向」这条链上的可执行件收进一个索引——97 个仓库，按能不能直接干活排序。

和普通 awesome 列表的区别有三点：

**一、机器可读。** 全量数据在 [`repos.json`](repos.json) 里，每个仓库一条记录，带 stars、语言、许可证、最近提交时间、是否归档，以及一句不超过 40 字的中文说明。Agent、脚本、看板都能直接读，不用去解析 Markdown 表格。

**二、按「能不能直接干活」分类，不按工具类型分类。** 排在最前的是「同源 · 逆向一切」和「AI + MCP 二进制分析」——装上就能让 Agent 动手的那一层；插件、经典工具链、学习资源排在后面，是它们的地基。你找工具时心里问的是「我要逆一个 Android APK」，而不是「我要一个反汇编器」，所以这里的排序照着前者来。

**三、每周自动刷新。** stars、最近提交时间与归档状态由 GitHub Actions 每周重抓，停更和已经归档的仓库会被标出来。没人维护的清单三个月就废，这份不打算废。

目标读者：想给 AI Agent 装上逆向能力的工程师、做安全测试与 CTF 的人、想读懂闭源软件实现原理的开发者，以及要给团队搭一套工具链的技术负责人。

---

## 30 秒速查：你要逆向什么？

| 目标 | 首选（按 stars） | 数量 |
|---|---|---:|
| 二进制 / 原生程序（PE/ELF/Mach-O、.NET、WASM、内核） | [rea](https://github.com/morluto/rea)、[ghidra](https://github.com/NationalSecurityAgency/ghidra)、[ImHex](https://github.com/WerWolv/ImHex)、[x64dbg](https://github.com/x64dbg/x64dbg)、[reverse-skill](https://github.com/zhaoxuya520/reverse-skill) | 61 |
| Web / JS / Electron / 小程序 | [rea](https://github.com/morluto/rea)、[craft-anything](https://github.com/storytold/craft-anything)、[ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template)、[hacktricks](https://github.com/HackTricks-wiki/hacktricks)、[bla](https://github.com/qybaihe/bla) | 9 |
| 移动端（Android APK、iOS IPA、HarmonyOS HAP、Frida 动态） | [rea](https://github.com/morluto/rea)、[librepods](https://github.com/librepods-org/librepods)、[Apktool](https://github.com/iBotPeaches/Apktool)、[bytecode-viewer](https://github.com/Konloch/bytecode-viewer)、[mastg](https://github.com/OWASP/mastg) | 40 |
| 游戏与内存（Unity/IL2CPP、指针扫描、Mod） | [universal-modder](https://github.com/rehan-remade/universal-modder)、[cheatengine-mcp-bridge](https://github.com/miscusi-peek/cheatengine-mcp-bridge)、[awesome-reverse-engineered](https://github.com/alexgaoth/awesome-reverse-engineered)、[Decompile](https://github.com/1llu50ry/Decompile)、[frida-game-hacking-mcp](https://github.com/0xhackerfren/frida-game-hacking-mcp) | 8 |
| 固件 / IoT（UART、JTAG、SPI） | [reverse-skill](https://github.com/zhaoxuya520/reverse-skill)、[awesome-reverse-engineering](https://github.com/alphaSeclab/awesome-reverse-engineering)、[awesome-reverse-engineered](https://github.com/alexgaoth/awesome-reverse-engineered) | 3 |
| 恶意样本与取证（YARA、沙箱、事件响应） | [ImHex](https://github.com/WerWolv/ImHex)、[x64dbg](https://github.com/x64dbg/x64dbg)、[h4cker](https://github.com/The-Art-of-Hacking/h4cker)、[radare2](https://github.com/radareorg/radare2)、[cutter](https://github.com/rizinorg/cutter) | 11 |
| 接入 AI Agent（MCP / Skill / Prompt） | [rea](https://github.com/morluto/rea)、[reverse-skill](https://github.com/zhaoxuya520/reverse-skill)、[craft-anything](https://github.com/storytold/craft-anything)、[ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template)、[hexstrike-ai](https://github.com/0x4m4/hexstrike-ai) | 47 |
| 建立知识体系（教程、清单、方法论） | [Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking)、[craft-anything](https://github.com/storytold/craft-anything)、[librepods](https://github.com/librepods-org/librepods)、[h4cker](https://github.com/The-Art-of-Hacking/h4cker)、[Awesome-Hacking-Resources](https://github.com/vitalysim/Awesome-Hacking-Resources) | 29 |
| 防守 / 反逆向加固 | [bla](https://github.com/qybaihe/bla)、[swiftshield](https://github.com/rockbruno/swiftshield) | 2 |

> 完整清单见下节。按用途筛选：`jq '.[] | select(.tasks | index("mobile"))' repos.json`

---

## 完整清单（按形态）

### MCP 服务器（21）

*把逆向引擎接进 AI Agent 的标准接口*

| 仓库 | ★ | 语言 | 说明 |
|---|---:|---|---|
| [morluto/rea](https://github.com/morluto/rea) | 479,823 | TypeScript | REA（Reverse Engineer Anything）：一个 MCP 服务加 CLI… |
| [0x4m4/hexstrike-ai](https://github.com/0x4m4/hexstrike-ai) | 13,944 | Python | 把 150 多个 Kali 安全工具包成一套 MCP 接口，让 Claude、GPT、Cop… |
| [mrexodia/ida-pro-mcp](https://github.com/mrexodia/ida-pro-mcp) | 13,594 | Python | 把 IDA Pro 通过 MCP 接给大模型，让 AI 在真实反汇编环境里读代码、改名字、写… |
| [LaurieWired/GhidraMCP](https://github.com/LaurieWired/GhidraMCP) | 12,059 | Java | 给 Ghidra 装上 MCP 接口，让 LLM 能自己反编译、改名、列函数与导入导出，真正… |
| [bethington/ghidra-mcp](https://github.com/bethington/ghidra-mcp) | 6,374 | Java | 工程化程度最高的 Ghidra MCP 集成：200 多个工具、GUI 插件与 headle… |
| [zhizhuodemao/js-reverse-mcp](https://github.com/zhizhuodemao/js-reverse-mcp) | 3,098 | TypeScript | AI-first 的 JS 逆向 MCP 服务器：有头 Chrome 调试、断点控制、网络与… |
| [vmoranv/jshookmcp](https://github.com/vmoranv/jshookmcp) | 2,132 | TypeScript | 为 AI 智能体设计的前端逆向工作台：一个 MCP 服务器里塞了 36 个域、735 个工具… |
| [miscusi-peek/cheatengine-mcp-bridge](https://github.com/miscusi-peek/cheatengine-mcp-bridge) | 1,863 | Lua | 把 Cheat Engine 直接接到 AI 智能体上：用自然语言做指针扫描、内存分析与逆向… |
| [2akouwu/reverify](https://github.com/2akouwu/reverify) | 1,354 | Python | 让 AI 只负责提猜测、由确定性工具去验证：每条结论都要拿证据对过才算数，顺带把上下文和已证… |
| [bbylw/rea-cn](https://github.com/bbylw/rea-cn) | 984 | Astro | REA 的中文版入口：通过一个 MCP 服务逆向分析二进制、应用程序和运行时行为，看到喜欢的… |
| [cyberkaida/reverse-engineering-assistant](https://github.com/cyberkaida/reverse-engineering-assistant) | 980 | Java | ReVa：以 Ghidra 扩展形式提供的 MCP 服务器，用「小工具 + 工具驱动」的思路… |
| [zinja-coder/apktool-mcp-server](https://github.com/zinja-coder/apktool-mcp-server) | 718 | Python | 把 Apktool 包成 MCP 服务器，让 LLM 自己拆 APK、改 smali、重打包… |
| [1llu50ry/Decompile](https://github.com/1llu50ry/Decompile) | 616 | TypeScript | 一个把上百种逆向工具、几千份技能文档和多智能体编排收进同一个 MCP 的逆向工程中枢，接上… |
| [dnakov/frida-mcp](https://github.com/dnakov/frida-mcp) | 473 | Python | 最简形态的 Frida MCP stdio 服务器：让智能体通过标准输入输出直接驱动 Fri… |
| [FuzzySecurity/kahlo-mcp](https://github.com/FuzzySecurity/kahlo-mcp) | 141 | TypeScript | 面向 Android 插桩的 Frida MCP 服务器，让 AI 能自主完成挂载、Hook… |
| [zhizhuodemao/frida-mcp](https://github.com/zhizhuodemao/frida-mcp) | 126 | Python | 中文 Frida 动态调试 MCP 工具：可自定义 frida 路径与端口，自动管理 fri… |
| [0xhackerfren/frida-game-hacking-mcp](https://github.com/0xhackerfren/frida-game-hacking-mcp) | 93 | Python | 把 Frida 做成 MCP 服务，让 AI 智能体像用 Cheat Engine 那样改游… |
| [Wtrwx/vesper](https://github.com/Wtrwx/vesper) | 86 | JavaScript | iOS 逆向平台：把 SSH、Frida 和可选的 IDA 组织成一组 MCP 工具与 ag… |
| [s4dp4nd4/frida-c2-mcp](https://github.com/s4dp4nd4/frida-c2-mcp) | 70 | Python | C2 风格的 Frida MCP 服务：在已 root 的 Android 与越狱 iOS… |
| [crissyfield/super-trouper](https://github.com/crissyfield/super-trouper) | 68 | Go | 用 Go 写的 Frida MCP 服务器，把移动端动态插桩能力交给 AI，用于 App 安… |
| [RedRiveRR/reveng-nexus](https://github.com/RedRiveRR/reveng-nexus) | 1 | Python | 本地 MCP 网关：用一套 nexus_* 工具统一调度 Ghidra、IDA、Binary… |

### Agent 技能包（11）

*提示词 / 技能路由 / 工作流包，装进 Claude Code、Codex、Cursor 即可用*

| 仓库 | ★ | 语言 | 说明 |
|---|---:|---|---|
| [zhaoxuya520/reverse-skill](https://github.com/zhaoxuya520/reverse-skill) | 45,306 | PowerShell | 逆向/渗透/安全技能路由包：AI 遇到 APK、二进制、前端加密、CTF 或渗透目标时自动路… |
| [rehan-remade/universal-modder](https://github.com/rehan-remade/universal-modder) | 9,897 | Python | 把 Claude 指向任意 PC 游戏：用技能、工具和 fal MCP 完成从侦察、逆向到生… |
| [ljagiello/ctf-skills](https://github.com/ljagiello/ctf-skills) | 3,803 | Python | 一整套 CTF 解题技能包：把 Web 利用、二进制 pwn、密码学、逆向、取证、OSINT… |
| [yetone/native-feel-skill](https://github.com/yetone/native-feel-skill) | 1,973 | — | 一份让 AI 设计出「原生手感」跨平台桌面应用的技能：结论来自对 Raycast 2.0 的… |
| [cellebrite-labs/ghidra-rpc](https://github.com/cellebrite-labs/ghidra-rpc) | 402 | Python | Cellebrite Labs 出的 Ghidra 技能：把 Ghidra 跑成常驻后台守护… |
| [index-login/MobileRE-Skill](https://github.com/index-login/MobileRE-Skill) | 293 | JavaScript | 让 AI Agent 真正「会逆向」的移动端技能系统：31 个 Frida 模块加 26 个… |
| [tihanyin/REx-skill](https://github.com/tihanyin/REx-skill) | 126 | Python | 面向二进制漏洞发现的智能体逆向执行技能：把「从看代码到定位漏洞」的过程做成可执行的技能包。 |
| [EncidXVII/claude-reverse-engineering-skill](https://github.com/EncidXVII/claude-reverse-engineering-skill) | 66 | Python | 给 Claude Code 等 AI 编码智能体用的逆向技能包，把二进制、APK、固件、恶意… |
| [hkmodd/ps2-recomp-Agent-SKILL](https://github.com/hkmodd/ps2-recomp-Agent-SKILL) | 52 | Python | 把 AI 智能体武装成 PS2 逆向专家：一份 Claude Code 技能，塞进 MIPS… |
| [nesaon03/XYREVERSE](https://github.com/nesaon03/XYREVERSE) | 18 | — | 九个按需加载的逆向技能：静态分析、动态插桩、运行时内部机制、SDK dump 与自动化，写给… |
| [fanximing111/Reverse-Engineering-Assistant-Prompt](https://github.com/fanximing111/Reverse-Engineering-Assistant-Prompt) | 1 | Python | 一份可直接投产的逆向工程系统提示词，把通用 LLM 变成专业的二进制分析助手，覆盖 PE/E… |

### 工作台与平台（5）

*带 GUI 的集成环境，适合长时间深挖*

| 仓库 | ★ | 语言 | 说明 |
|---|---:|---|---|
| [storytold/craft-anything](https://github.com/storytold/craft-anything) | 44,151 | Rust | 对着任意软件说一句「我想要这个」，它会用真实检查工具研究原作，让 AI 编码智能体重建出一个… |
| [firerpa/lamda](https://github.com/firerpa/lamda) | 8,773 | Python | Android 全栈设备控制平台：WebRTC 远程桌面、UI/OCR/图色自动化、一键 M… |
| [vaibhavpandeyvpz/apkstudio](https://github.com/vaibhavpandeyvpz/apkstudio) | 4,756 | C++ | 跨平台的 Qt6 图形 IDE，专门用来逆向 Android 应用包，带 smali 语法高… |
| [decompiler-explorer/decompiler-explorer](https://github.com/decompiler-explorer/decompiler-explorer) | 2,737 | Python | 在浏览器里同时跑多个反编译器，把同一份二进制喂给它们再对比输出，本质是反编译器的横向评测台。 |
| [LING71671/open-reverselab](https://github.com/LING71671/open-reverselab) | 1,397 | Python | 桌面版 AI 逆向工作台：红队/蓝队双策略并行分析，多个 Goal 并发推进，配安全知识库和… |

### 插件（IDA / Ghidra / GDB / VS Code）（10）

*给已有反编译器/调试器加能力*

| 仓库 | ★ | 语言 | 说明 |
|---|---:|---|---|
| [pwndbg/pwndbg](https://github.com/pwndbg/pwndbg) | 11,254 | Python | 让 GDB 与 LLDB 变得好用的漏洞利用开发套件：内存视图、堆分析、ROP 与反汇编能力… |
| [hugsy/gef](https://github.com/hugsy/gef) | 8,452 | Python | 给 GDB 装上现代调试体验：内存视图、堆分析、ROP 辅助，Linux 上做漏洞利用与逆向… |
| [APKLab/APKLab](https://github.com/APKLab/APKLab) | 4,079 | TypeScript | 把 apktool、jadx、uber-apk-signer 等 Android 逆向工具打… |
| [JusticeRage/Gepetto](https://github.com/JusticeRage/Gepetto) | 3,494 | Python | IDA Pro 插件，把反编译出来的函数直接丢给大模型，让它解释这段代码在干什么、变量该叫什… |
| [gaasedelen/lighthouse](https://github.com/gaasedelen/lighthouse) | 2,617 | Python | 逆向工程师的代码覆盖率浏览器：把 fuzzing 或测试跑出来的覆盖数据贴回反汇编视图，一眼… |
| [mandiant/flare-ida](https://github.com/mandiant/flare-ida) | 2,452 ⚠️ | Python | Mandiant FLARE 团队的 IDA Pro 脚本与插件合集，把恶意样本分析中反复用… |
| [bootleg/ret-sync](https://github.com/bootleg/ret-sync) | 2,418 | C | 把动态调试器与静态反汇编器连起来：在 x64dbg、WinDbg、GDB、LLDB、Olly… |
| [keystone-engine/keypatch](https://github.com/keystone-engine/keypatch) | 1,886 | Python | IDA Pro 里的多架构汇编器插件：选中几条指令直接改写成新汇编，由 Keystone 引… |
| [gaasedelen/tenet](https://github.com/gaasedelen/tenet) | 1,549 | Python | 执行轨迹浏览器：把一次运行的指令级 trace 载入 IDA，按时间轴回溯每一步执行，找「哪… |
| [noobexon1/FridaForge](https://github.com/noobexon1/FridaForge) | 10 | Python | 在 IDA、Binary Ninja 或 Ghidra 里选中函数，直接生成可用的 Frid… |

### 工具与框架（19）

*命令行与库，可脚本化、可批处理*

| 仓库 | ★ | 语言 | 说明 |
|---|---:|---|---|
| [NationalSecurityAgency/ghidra](https://github.com/NationalSecurityAgency/ghidra) | 101,450 | Java | NSA 开源的软件逆向框架，反汇编、反编译、脚本化分析于一体，是免费方案里功能最全的一套。 |
| [WerWolv/ImHex](https://github.com/WerWolv/ImHex) | 56,066 | C++ | 为逆向工程师和凌晨三点还盯着屏幕的人做的十六进制编辑器：模式语言描述文件结构，还能反汇编、做… |
| [x64dbg/x64dbg](https://github.com/x64dbg/x64dbg) | 50,406 | C++ | Windows 用户态调试器的开源标杆：为逆向工程与恶意样本分析优化，插件生态庞大。 |
| [iBotPeaches/Apktool](https://github.com/iBotPeaches/Apktool) | 27,385 | Java | Android APK 逆向的事实标准工具：反编译资源与 smali、改完再重新打包签名，几… |
| [radareorg/radare2](https://github.com/radareorg/radare2) | 25,517 | C | 类 UNIX 风格的逆向框架与命令行工具集，脚本化能力极强，是自动化分析的首选底座之一。 |
| [rizinorg/cutter](https://github.com/rizinorg/cutter) | 20,274 | C++ | 基于 rizin 的开源逆向平台：把 radare2 系的分析能力装进一个像样的图形界面，兼… |
| [Konloch/bytecode-viewer](https://github.com/Konloch/bytecode-viewer) | 15,730 | Java | Java 与 Android APK 的反编译工作台，内置多种反编译器可互相切换，边看反编译… |
| [zardus/ctf-tools](https://github.com/zardus/ctf-tools) | 9,586 | Nix | 用 Nix 管理的一套 CTF 工具安装脚本，一条命令把 pwn、逆向、取证、密码学常用工具… |
| [CreditTone/hooker](https://github.com/CreditTone/hooker) | 5,355 | JavaScript | 面向 Android 的 Frida 逆向工具箱：命令行友好、脚本通用，能自动生成 Hook… |
| [ax/apk.sh](https://github.com/ax/apk.sh) | 3,871 | Shell | 把 Android 逆向里最重复的活自动化：拉包、解码、重打包、打补丁，一条命令走完。 |
| [google/bindiff](https://github.com/google/bindiff) | 3,254 | Java | Google 的二进制差分工具：快速找出两份反汇编结果之间的相同与不同，用于补丁分析和版本比… |
| [0xdea/frida-scripts](https://github.com/0xdea/frida-scripts) | 1,693 | JavaScript | 作者多年积累的 Frida 插桩脚本合集，用于移动端 App 的运行时逆向与行为观测。 |
| [tobefuturer/restore-symbol](https://github.com/tobefuturer/restore-symbol) | 1,335 | Objective-C | 给被 strip 过的 iOS 应用还原符号表：把只剩地址的可执行文件重新变成带函数名的可读… |
| [suifei/fridare](https://github.com/suifei/fridare) | 1,001 | Go | Frida 重打包工具：改掉 frida-server 的特征字符串与端口，让插桩在检测 F… |
| [lkimuk/ReArk](https://github.com/lkimuk/ReArk) | 996 | C++ | 一款 AI 辅助的智能逆向工具，同时支持 HarmonyOS NEXT（HAP/APP/AB… |
| [tobefuturer/app2dylib](https://github.com/tobefuturer/app2dylib) | 812 | C++ | 把 iOS 应用的可执行文件转成 dylib，再注入回 App 里，从而实现运行时的整体控制… |
| [ZSA233/frida-analykit](https://github.com/ZSA233/frida-analykit) | 159 | Python | Android 逆向向的 Frida 工具包：解决 frida 环境版本管理，把 Agent… |
| [ScreaMy7/soxtract](https://github.com/ScreaMy7/soxtract) | 5 | Python | 用 Frida 从运行中的 Android App 里把 native .so 抠出来，并自… |
| [woq/elang-re](https://github.com/woq/elang-re) | — | Python | 易语言静态编译程序的逆向工具链：不带 IDA 也能解析 E 语言结构，再用 Ghidra 回… |

### 教程 / 书籍 / 靶场（10）

*从零建立逆向能力*

| 仓库 | ★ | 语言 | 说明 |
|---|---:|---|---|
| [The-Art-of-Hacking/h4cker](https://github.com/The-Art-of-Hacking/h4cker) | 30,399 | Jupyter Notebook | Omar Santos 维护的安全学习仓库，把伦理黑客、漏洞赏金、DFIR、AI 安全、漏洞… |
| [mytechnotalent/Reverse-Engineering](https://github.com/mytechnotalent/Reverse-Engineering) | 15,267 | Assembly | 免费且体系完整的逆向工程教程，覆盖 x86、x64、32/64 位 ARM、8 位 AVR… |
| [OWASP/mastg](https://github.com/OWASP/mastg) | 13,377 | Python | OWASP 移动应用安全测试指南（MASTG）：把移动 App 的安全测试与逆向流程写成可执… |
| [HackTricks-wiki/hacktricks](https://github.com/HackTricks-wiki/hacktricks) | 12,833 | JavaScript | 把 CTF 与真实渗透中积累的技巧按主题写成手册，从侦察到提权、从云到内网都有可照抄的操作步… |
| [iosre/iOSAppReverseEngineering](https://github.com/iosre/iOSAppReverseEngineering) | 4,485 | — | 世界上第一本系统讲 iOS App 逆向工程的书，从 Mach-O 结构讲到动态调试与插件开… |
| [ivRodriguezCA/RE-iOS-Apps](https://github.com/ivRodriguezCA/RE-iOS-Apps) | 2,922 | — | 一门完全免费开源的 iOS App 逆向在线课程，按周组织，从环境搭建一路讲到绕过越狱检测。 |
| [michalmalik/osx-re-101](https://github.com/michalmalik/osx-re-101) | 1,732 | — | macOS 与 iOS 逆向的资源索引：工具、文章、书籍、课程按主题归好类，是入门苹果平台逆… |
| [mytechnotalent/Hacking-Windows](https://github.com/mytechnotalent/Hacking-Windows) | 1,648 | C | 免费的 Windows C 开发课程：一边用 Win32 API 写程序，一边用 IDA F… |
| [XLsn0w/Cydiapps](https://github.com/XLsn0w/Cydiapps) | 1,190 | Logos | iOS 越狱开发的中文资料库：从 Logos 语法写 Tweak、Cydia Substra… |
| [kpwn/iOSRE](https://github.com/kpwn/iOSRE) | 1,184 | Shell | iOS 逆向的实战资料与工具集合，由 iOS 越狱与安全研究者整理，偏底层与利用方向。 |

### 资源合集（17）

*继续往外挖的入口*

| 仓库 | ★ | 语言 | 说明 |
|---|---:|---|---|
| [Hack-with-Github/Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking) | 126,678 | — | 黑客与安全研究者的「清单之清单」，把散落各处的 awesome 系列按主题汇总成一张总目录。 |
| [vitalysim/Awesome-Hacking-Resources](https://github.com/vitalysim/Awesome-Hacking-Resources) | 17,679 | — | 面向实战的攻防资源集合，把缓冲区溢出、CTF、漏洞利用、恶意软件、中间人、提权等主题的资料集… |
| [analysis-tools-dev/static-analysis](https://github.com/analysis-tools-dev/static-analysis) | 14,928 | Rust | 按语言与配置类型整理的静态分析（SAST）工具与 linter 大全，关注代码质量与缺陷发现… |
| [meirwah/awesome-incident-response](https://github.com/meirwah/awesome-incident-response) | 9,613 | — | 应急响应（IR）与数字取证工具清单，按响应阶段与平台分类，安全运营日常查工具的第一站。 |
| [alphaSeclab/awesome-reverse-engineering](https://github.com/alphaSeclab/awesome-reverse-engineering) | 5,227 | — | 跨平台、全维度的逆向资源大全：Windows/Linux/macOS/Android/iOS… |
| [scadastrangelove/awesome-ai-security-tools](https://github.com/scadastrangelove/awesome-ai-security-tools) | 1,776 | Python | AI 安全与 AI 辅助安全的工具总表：从自动化研判、智能体安全、AI/ML 供应链到渗透智… |
| [alexgaoth/awesome-reverse-engineered](https://github.com/alexgaoth/awesome-reverse-engineered) | 1,572 | Python | 「别把同一个东西逆向两遍」——收录 1.7 万多个通过逆向闭源 App、API、设备、协议、… |
| [AIshihzong/awesome-reverse-engineer-anything](https://github.com/AIshihzong/awesome-reverse-engineer-anything) | 941 | Python | 一本记录「AI 到底逆向了什么、又重写出了什么」的中英双语案例集，并标出每个案例是否真的用了… |
| [songshikang0111/awesome-REA-cases](https://github.com/songshikang0111/awesome-REA-cases) | 473 | Python | REA 与 AI 辅助逆向的案例合集，每四小时刷新一次，持续追踪「AI 又逆向出了什么」。 |
| [yibie/awesome-rea](https://github.com/yibie/awesome-rea) | 329 | Python | AI 辅助逆向的清单，重点是反编译、重编译与原生移植，并且标注每个项目是怎么验证正确性的。 |
| [DiscoverBox/awesome-ai-reverse-engineering](https://github.com/DiscoverBox/awesome-ai-reverse-engineering) | 141 | Python | 中文维护的 AI 辅助逆向工具清单，按 MCP、Skill、插件、Agent、工作站分类，覆… |
| [zhuyansen/awesome-ai-reverse-engineering](https://github.com/zhuyansen/awesome-ai-reverse-engineering) | 133 | — | 给编码智能体用的 AI 逆向工具清单：122 个仓库逐个人工读过并做安全评级，中英双语，按类… |
| [Ed-Marcavage/awesome-security-agent-harnesses](https://github.com/Ed-Marcavage/awesome-security-agent-harnesses) | 86 | — | 安全智能体「骨架」清单：把 AI 渗透、AI SOC、紫队对抗、代码审计、模糊测试、逆向等方… |
| [awesomerea/awesome-rea](https://github.com/awesomerea/awesome-rea) | 37 | — | REA（Reverse Engineer Anything）方向的资源索引：指南、案例展示、… |
| [giacomo-folli/awesome-ai-craft](https://github.com/giacomo-folli/awesome-ai-craft) | 8 | — | 专门收录「由 AI 驱动逆向 + 净室重实现」做出的软件产品，看 AI 到底能重建出什么级别… |
| [b1ue3ky/awesome-ai-for-software-reverse-engineering](https://github.com/b1ue3ky/awesome-ai-for-software-reverse-engineering) | 6 | — | 聚焦「AI 用于软件逆向」的清单，重点在反编译、变量名推断与类型推断这几个具体任务。 |
| [RSUsweetpotato/Awesome-AI-RE](https://github.com/RSUsweetpotato/Awesome-AI-RE) | 6 | — | 早期收集「AI 用于逆向工程」资料的清单，重点是教材、博客、论文与工具，尤其关注大模型与逆向… |

### 真实案例与复刻（2）

*看别人怎么把闭源行为还原成可运行的实现*

| 仓库 | ★ | 语言 | 说明 |
|---|---:|---|---|
| [JCodesMore/ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template) | 39,825 | TypeScript | 一条命令让 AI 编码智能体把任意网站复刻成可运行的 Next.js 工程，用于学习实现思路… |
| [librepods-org/librepods](https://github.com/librepods-org/librepods) | 30,988 | Kotlin | 把 AirPods 从苹果生态里解放出来：在 Android 与 Linux 上实现电量显示… |

### 防守与反逆向（2）

*站在被分析方，做加固与对抗*

| 仓库 | ★ | 语言 | 说明 |
|---|---:|---|---|
| [qybaihe/bla](https://github.com/qybaihe/bla) | 7,002 | TypeScript | 蓝队防御侧的 MCP 服务与 CLI：给 JS/TS、Electron ASAR、WASM、… |
| [rockbruno/swiftshield](https://github.com/rockbruno/swiftshield) | 2,553 | Swift | Swift 代码混淆器：给 iOS 应用的符号、字符串与结构做改名和变形，提高被逆向的成本。 |

---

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

---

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

---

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

---

## 贡献

1. 在 `repos.json` 追加一条（字段规范见 [CONTRIBUTING.md](CONTRIBUTING.md)）
2. 本地跑 `pwsh scripts/update.ps1` 刷新 stars，再跑 `python scripts/build_readme.py` 重建表格
3. 提 PR，CI 校验 JSON 结构与链接可达性

---

## 致谢与来源说明

**这是索引，不是托管。** 本库不复制、不镜像、不分发任何上游代码，所有实现、文档与许可证都留在原仓库；这里的每一条记录只指向原作者的项目，附一句中文导读。版权归各原作者所有，使用前请遵守对应仓库的 LICENSE——`repos.json` 的 `license` 字段照 GitHub API 原样记录，遇到 `NOASSERTION` 或空值请回仓库确认。

数据来源：GitHub REST API（stars、forks、language、license、topics、pushed_at、archived）与各仓库 README，由 GitHub Actions 每周刷新。分类与中文说明是人工整理的，难免有偏差，欢迎提 PR 修正。

### 五个最重要的上游项目

| 项目 | 为什么署名 |
| --- | --- |
| [`morluto/rea`](https://github.com/morluto/rea) | 母项目。确立「用 Agent 逆向一切」这条路线，也是本库分类与术语的来源。 |
| [`bbylw/rea-cn`](https://github.com/bbylw/rea-cn) | REA 的中文落地，证明了这条路线在中文语境里能讲清楚、能用起来。 |
| [`mrexodia/ida-pro-mcp`](https://github.com/mrexodia/ida-pro-mcp) | 把 IDA Pro 接进大模型的事实标准，最早跑通「模型直接查反编译结果」的闭环。 |
| [`LaurieWired/GhidraMCP`](https://github.com/LaurieWired/GhidraMCP) | 让 Ghidra 也能被 Agent 驱动，免费路线由此成立。 |
| [`NationalSecurityAgency/ghidra`](https://github.com/NationalSecurityAgency/ghidra) | 整个免费生态的地基。没有它，上面这些 MCP 都只能是付费工具的附属。 |

还要感谢 `alphaSeclab/awesome-reverse-engineering`、`DiscoverBox/awesome-ai-reverse-engineering`、`yibie/awesome-rea` 等清单的作者——本库的选品思路有相当一部分来自对它们的交叉比对。以及 `repos.json` 里其余九十多个仓库的作者：工具是他们写的，这里只是排了个座次。

---

## 许可

本索引库采用 MIT；被收录仓库各自保留原许可与著作权。
