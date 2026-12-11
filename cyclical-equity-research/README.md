# 周期股投资研究分析框架

在 Codex 的技能选择器选择「周期股投资研究分析框架」，或输入：

> 使用 $cyclical-equity-research 比较牧原股份、温氏股份、巨星农牧和东瑞股份。截至今天列出头均市值、头均 EV、降价情景下的存续风险和每涨 1 元/kg 的盈利弹性。

其他常见任务包括行业周期定位、公司深度研究、拐点更新和按市值反推产品价格。也可以指定历史研究日、对比公司、用户给定情景或输出深度。

## 数据层

[数据源目录](references/data_source_catalog.md)提供入口及访问验证清单。[行业指标映射](references/industry_indicator_mapping.yaml)用来源 ID 指向[注册表](references/data_source_registry.yaml)，供技能根据研究指标选取来源。新增来源时先查重，补充实际入口、发布时间、口径和权限，再更新相应行业映射。

## 维护

- 本项目中的目录是维护源。当前机器通过 Codex 用户技能目录中的目录联接读取本目录。新窗口或新聊天可用于刷新技能列表。
- 在其他 Windows 机器上，可先检查与现有技能一致的用户技能目录，例如 `$env:USERPROFILE/.codex/skills`。将整个 `cyclical-equity-research` 文件夹放入其中，并保留内部结构。遇到同名技能时先比较内容。
- 增加行业时，在[行业指标](references/industry-indicators.md)补齐产品边界、有效产能、价格成本口径、时滞与反向信号。通用假设变动时，联动更新[公式](references/valuation-formulas.md)及相关模板。
- 原始报告与升级项见[原报告拆解](references/original-hog-cycle-framework.md)。[完整案例](examples/china-hog-cycle-analysis.md)保留历史研究截点。更新当前判断时重新查源和计算。
- 运行 skill-creator 的 `quick_validate.py <技能目录>` 检查结构和元数据。修改计算或研究流程后，按[验收记录](references/acceptance.md)复核。
