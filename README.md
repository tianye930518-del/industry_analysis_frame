# industry_analysis_frame

本仓库包含周期股投资研究分析框架及其独立数据层。技能覆盖行业周期判断、上市公司对比、拐点跟踪和情景估值。

- [技能入口](cyclical-equity-research/SKILL.md)
- [使用和维护说明](cyclical-equity-research/README.md)
- [数据源目录和验证清单](cyclical-equity-research/references/data_source_catalog.md)

## OpenRouter 每日 Top 50

[在线日榜](https://tianye930518-del.github.io/industry_analysis_frame/reports/#tokens) · [运行记录与手动同步](https://github.com/tianye930518-del/industry_analysis_frame/actions/workflows/openrouter.yml) · [官方 API](https://openrouter.ai/docs/api/api-reference/datasets/daily-token-totals-for-top-50-models)

主源为 [IAPS-AI 公开日榜镜像](https://github.com/IAPS-AI/OpenRouter-OS-Rankings)，无需登录或密钥。北京时间每天 18:47 同步，次日 00:47 再检查一次。每次重新读取 2025 年起各年度文件，保留全部历史并补漏。上游缺日保留旧记录，未曾收录的日期在图中标记缺报。若额外设置 Actions 密钥 OPENROUTER_API_KEY，则当最新日期落后时用官方接口补最近 31 天。GitHub 调度可能延迟，公开仓库长期无活动时需检查定时任务是否仍启用。

脚本使用 Python 3.11+ 标准库。工作流通过内置 GITHUB_TOKEN 写入独立的 token-data 分支 daily.json，需允许该分支由 Actions 写入。若分支不存在，先在独立分支初始化 daily.json 为 `{"days":{}}`。每天校验 50 条模型和一条 other，失败保留上次发布。不要在 HTML、提交或日志里写入密钥。页面从公开分支加载 JSON，无需每日重建 Pages。两个网络接口均不可用时回退到 gh-pages 上的 initial.json 静态快照，页面会注明。修改页面后需将 reports/index.html 同步到 gh-pages 的 index.html 和 reports/index.html。

数据来自 OpenRouter，按日转换并计算全站占比，按返回的 as_of 在网页署名，许可 CC BY 4.0。不同模型分词器不同，榜外不能按零计。
