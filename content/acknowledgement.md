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
