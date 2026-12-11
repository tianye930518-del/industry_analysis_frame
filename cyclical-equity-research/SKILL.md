---
name: cyclical-equity-research
description: 研究供给驱动型周期股与周期行业，判断产业周期和市场预期，比较上市公司、跟踪反转信号，或测算情景盈利、单位产能估值与隐含产品价格。适用于生猪、锂矿、煤炭、航运、光伏、面板、化工和钢铁等行业。
---

# 周期股投资研究分析框架

## 选择研究模式

按问题选择模板，可组合使用。短问题保留关键证据、假设和限制，深度研究完成模板中的可适用项目。

| 请求 | 模板 |
| --- | --- |
| 行业周期位置、供需与趋势 | [A 行业周期](templates/industry-cycle-analysis.md) |
| 多家公司比较、筛选与排序 | [B 横向选股](templates/company-screening.md) |
| 单家公司深度研究 | [C 公司深度](templates/company-deep-research.md) |
| 拐点、更新和变化监测 | [D 拐点监测](templates/cycle-monitoring.md) |
| 情景盈利、隐含价格、目标估值 | [E 估值与情景](templates/scenario-valuation.md)，涉及多公司时叠加 B 的同口径对比和存续筛选 |

按需查阅人类可读的[数据源目录](references/data_source_catalog.md)。涉及 API、批量下载或第三方采集时，读取[API 接入指南](references/api_access_guide.md)。

## 执行

1. 确定行业、产品、区域、公司池、研究日与可用信息截止时点。当前问题取最新可核实数据，历史问题取当时已发布数据。给重要数据标注数据期、发布日期、口径、单位、来源类型及原始链接。将实际、公司目标、机构预测、假设、计算与推断分别标记。查找证据时先用[行业指标映射](references/industry_indicator_mapping.yaml)定位来源 ID，再查[数据源注册表](references/data_source_registry.yaml)中的入口、验证状态与权限。按[数据验证规则](references/data_validation_rules.md)核对实际序列。
2. 运用[五层研究方法](references/cyclical-investment-methodology.md)。先用供给、需求、价格、利润和政策判断产业阶段，再判断股价处于预期交易、业绩兑现或证据尚不充分。分别定位产能、价格、利润与股价的拐点，验证领先关系。跨行业先从[行业指标映射](references/industry-indicators.md)确定有效产能、成本、价格和供给时滞。
3. 先检查现金、债务期限、融资、经营现金流、必需资本开支和股东稀释，再比较单位估值和弹性。将理论产能、计划产能和实际有效产能列开。遇到缺失材料，用范围、阈值或待验证项表达，保留未通过测试的高弹性公司及其风险，但排除出通过存续筛选的候选池。
4. 进行估值时读取[估值公式与口径](references/valuation-formulas.md)。区分实际、正常化、历史峰值、市场隐含以及乐观盈利。用悲观、基准、乐观情景和低价存续压力测试，列出数量、价格、成本、融资及股本假设。按需要同时报告绝对弹性和相对市值弹性。用假定倍数反推隐含价格，并对其他关键输入做敏感性和回代。
5. 用对应模板交付可核实结论。每项重大结论同时列支持证据和反向证据。反向材料无法验证时，明确证据缺口、置信度及待查指标。列出下一次可验证的时间、触发条件和证伪条件。退出条件可由目标估值、预期兑现、供给复苏、盈利见顶或公司基本面恶化触发。单一商品价格涨跌不足以形成买卖结论。

复盘、回测或检验领先性时读取[历史研究规范](references/backtesting-guidelines.md)。研究两阶段模型的由来或解释历史猪周期时读取[原报告拆解](references/original-hog-cycle-framework.md)。需要参考完整案例时读取[中国猪周期案例](examples/china-hog-cycle-analysis.md)，按其历史截点理解数字。
