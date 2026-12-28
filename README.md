# industry_analysis_frame

本仓库包含周期股投资研究分析框架及其独立数据层。技能覆盖行业周期判断、上市公司对比、拐点跟踪和情景估值。

- [技能入口](cyclical-equity-research/SKILL.md)
- [使用和维护说明](cyclical-equity-research/README.md)
- [数据源目录和验证清单](cyclical-equity-research/references/data_source_catalog.md)

## OpenRouter 每日 Top 50

[在线日榜](https://tianye930518-del.github.io/industry_analysis_frame/reports/#tokens) · [运行记录与手动同步](https://github.com/tianye930518-del/industry_analysis_frame/actions/workflows/openrouter.yml) · [官方 API](https://openrouter.ai/docs/api/api-reference/datasets/daily-token-totals-for-top-50-models)

在 Settings → Secrets and variables → Actions 中添加仓库密钥 `OPENROUTER_API_KEY`，然后在 Actions → OpenRouter daily Top 50 选择 Run workflow（main）。北京时间 12:17 自动运行，首次拉取 31 个已结束的 UTC 日，后续刷新最近 31 天并补漏，最多保留 365 天。GitHub 调度可能延迟，公开仓库长期不活跃时需检查定时任务是否仍启用。

脚本使用 Python 3.11+ 标准库。工作流通过内置 GITHUB_TOKEN 写入独立的 token-data 分支 daily.json，需允许该分支由 Actions 写入。若分支不存在，先在独立分支初始化 daily.json 为 `{"days":{}}`。每天校验 50 条模型和一条 other，失败保留上次发布。不要在 HTML、提交或日志里写入密钥。页面从公开分支加载 JSON，无需每日重建 Pages。修改页面后需将 reports/index.html 同步到 gh-pages 的 index.html 和 reports/index.html。

数据来自 OpenRouter，按日转换并计算全站占比，按返回的 as_of 在网页署名，许可 CC BY 4.0。不同模型分词器不同，榜外不能按零计。
