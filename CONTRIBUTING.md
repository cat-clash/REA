# 贡献指南

感谢你愿意往这个资源库添砖加瓦。本项目只维护**索引**，不搬运他人代码：所有条目都指向原仓库。

## 一、提交新仓库

所有数据都在 [`repos.json`](repos.json) 里，README 的表格是**生成物**，不要手改。

1. Fork 本仓库，在 `repos.json` 数组里追加一条记录。
2. 本地跑一次更新脚本（会刷新 ★ 并重建 README 表格）：

   ```powershell
   powershell -ExecutionPolicy Bypass -File scripts/update.ps1
   # 只想重建表格、不联网：加 -SkipApi
   ```

3. 提交 PR，标题格式：`add: owner/repo`。一次 PR 尽量只加 1～3 个仓库，方便审阅。

## 二、字段规范

每条记录必须包含下列 15 个字段，缺一不可。字段顺序请保持不变（脚本按固定顺序回写）。

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `category` | string | 必须是已有分类名（见下表），不接受新分类，除非 PR 里同时说明理由 |
| `name` | string | 仓库名，`owner/repo` 的斜杠右侧部分 |
| `full_name` | string | `owner/repo`，大小写必须与 GitHub 完全一致 |
| `url` | string | `https://github.com/owner/repo` |
| `stars` | int | ★ 数量，运行时由脚本刷新，初值填 0 也可 |
| `forks` | int | fork 数，同上 |
| `language` | string \| null | GitHub 主语言；无则填 `null` |
| `license` | string \| null | SPDX 标识（如 `MIT`、`Apache-2.0`）；无许可证填 `null` |
| `topics` | string[] | GitHub topics，无则 `[]` |
| `description` | string | 原仓库英文描述，保持原文，不改写 |
| `description_zh` | string | **中文说明，必填，≤ 40 字**，讲清「它解决什么问题」，不写营销词 |
| `homepage` | string \| null | 官方主页；无则 `null` |
| `pushed_at` | string \| null | 最近推送时间，ISO 8601，脚本会刷新 |
| `archived` | bool | 仓库是否已归档；`true` 时 README 会标「⚠️归档」 |
| `summary_path` | string \| null | 站内深度解读的路径，如 `docs/summaries/owner__repo.md`；没有就 `null` |

### 分类（`category` 只能取这 9 个值）

1. `同源 · 逆向一切`
2. `AI + MCP 二进制分析`
3. `Web / JS 逆向`
4. `移动端 · Android / iOS`
5. `游戏 · 内存`
6. `Agent Skill 包 · Prompt`
7. `Awesome 合集`
8. `经典工具链`
9. `学习 · 资源`

排序规则：先按上面的分类顺序，再按 ★ 降序，最后按 `full_name` 升序 —— 全部由脚本完成。

## 三、收录标准

- 仓库公开可访问，**未归档**优先（归档仓库需说明为何仍值得收录）。
- 与逆向工程 / 二进制分析 / 移动端逆向 / 互操作性分析**直接相关**；泛安全清单只在「学习 · 资源」里收。
- AI 辅助类项目要有可运行的代码或成体系的提示词，纯概念 PR 不收。
- 同一仓库只出现一次（脚本会自动去重 `full_name`）。

## 四、要删条目 / 改分类

直接改 `repos.json` 里对应字段，PR 标题写 `fix: <full_name>` 或 `move: <full_name> -> <新分类>`，并在描述里给一句理由。

## 五、文案与编码约定

- 所有文件统一 **UTF-8 无 BOM**，换行用 LF。
- `README.md` 里 `<!-- BEGIN:TABLE -->` 与 `<!-- END:TABLE -->` 之间的内容由脚本生成，手改会在下次更新时被覆盖。
- 中文文案用全角标点；`description_zh` 不超过 40 字。
- `scripts/update.ps1` 保持纯 ASCII（中文文案放在 `scripts/labels.json` 里），否则 Windows PowerShell 5.1 会按 ANSI 读取脚本导致乱码。

## 六、免责

本项目仅用于合法的研究与互操作性分析。提交内容请勿包含任何受版权保护的代码副本。
