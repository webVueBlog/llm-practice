# 大模型实战指南

[打开学习地图](https://webvueblog.github.io/llm-practice/) · [开始第一课](https://webvueblog.github.io/llm-practice/start.html)

用虚构的小样例练习提出问题、比较方案和验证结果。每节先做预测，再展开对照，最后换一道题独立练习。

| 方向 | 课程 |
| --- | --- |
| 基础认知 | [说不出技术名，怎么找方案？](docs/start.md) |
| 提问技巧 | [让 AI 先问对问题](docs/ask.md) |
| 实战案例 | [过亿条数据，如何提高写入效率？](docs/batch.md) |
| 开源项目 | [从 README 判断项目是否适用](docs/github.md) |
| AI 进阶 | [区分 MCP、Skill 和 Agent](docs/tools.md) |
| 提示词与最佳实践 | [用反例检验 AI 的结论](docs/prompts.md) |

## 维护手册

使用 Node.js 22，首次运行 `npm ci`。执行 `npm run dev` 预览，执行 `npm run build` 检查构建。课程位于 docs，首页和章节导航分别在 docs/index.md 和 docs/.vitepress/config.mjs。GitHub Pages 只发布 docs/.vitepress/dist。
