# API 与自动采集

使用已获授权的 API、官方导出或允许的低频访问。每次取数记录提供方、数据集或接口名、参数、观测期、发布时间、下载时刻、格式和授权条件。公共网页的浏览权限与批量采集、原始数据分发权限分别确认。处理 401、403、429、验证页面或限流时遵守服务条款，按可用入口回退。

## 原始发布机构

| 来源 | 接入与权限 | 指标例子 |
| --- | --- | --- |
| 世界银行 | 公共 Indicators API 用 `format=json` 请求，通常无需密钥。Pink Sheet 月度商品价格使用官方商品页面及历史工作簿，视为另一数据产品。 [API 文档](https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation) · [商品价格](https://www.worldbank.org/en/research/commodity-markets) | 国家年度 GDP、月度国际商品基准 |
| FRED | 使用注册 API Key。保存系列 ID、原始发布方、单位、频率及 vintage。 [FRED 文档](https://fred.stlouisfed.org/docs/api/fred/) | GDP、利率、收益率、通胀和工业生产 |
| EIA | 注册取得 API Key 后使用 API v2。按数据集选频率和筛选项。 [EIA 开放数据](https://www.eia.gov/opendata/) | 原油库存、天然气产量、炼油利用率 |
| IMF | 按官方文档选数据流及 SDMX 接入版本，连接、注册与配额按产品确认。 [IMF API](https://data.imf.org/en/Resource-Pages/IMF-API) | 宏观、外汇、贸易和国际商品价格 |
| OECD | 根据 Data Explorer 数据流和维度生成 SDMX 查询，分页及输出格式以实际接口为准。 [API 说明](https://www.oecd.org/en/data/insights/data-explainers/2024/09/api.html) | PPI、工业生产、贸易和能效 |
| UN Comtrade | 小样本优先公共预览。批量、完整记录及更高限额按订阅条款。记录 HS 版本、报告方、伙伴、净重、贸易流向。 [官方文档](https://comtrade.un.org/en/api-docs) | 商品贸易量、金额与流向 |
| FAOSTAT、USDA、USGS、IEA | 通过官方数据产品或文档定位，记录数据库版本、下载格式、数据到期与使用条件。IEA 细分数据库可能需要订阅。 [FAOSTAT](https://www.fao.org/faostat/en/) · [USDA](https://www.ers.usda.gov/data-products/) · [USGS](https://www.usgs.gov/centers/national-minerals-information-center/mineral-commodity-summaries/) · [IEA](https://www.iea.org/data-and-statistics) | 全球肉类、农作物、矿产及能源 |
| 中国政府和交易所 | 查选中数据集的官方查询、报表下载或原始公告。具体 API 可访问状态以[注册表](data_source_registry.yaml)和当次验证为准。 [国家数据](https://data.stats.gov.cn/) · [海关统计](https://stats.customs.gov.cn/) · [大商所](https://www.dce.com.cn/) | 国内宏观、贸易、交易所日结算与仓单 |

## 采集工具与商业平台

- AkShare、TuShare 和 BaoStock 是数据工具或聚合渠道。记录所用接口、版本、底层发布者、时间跨度以及复权、单位、更新口径。权限及积分以实际接口为准。 [AkShare](https://akshare.akfamily.xyz/) · [TuShare](https://tushare.pro/) · [BaoStock](https://www.baostock.com/)
- Choice、Wind、iFinD 及专业产业数据库可补充市场历史、行业样本和一致预期。按实际授权使用数据、下载与 API。密钥由授权环境或密钥管理工具提供，不写入技能文件和研究输出。 [Choice](https://choice.eastmoney.com/) · [Wind](https://www.wind.com.cn/) · [iFinD](https://www.51ifind.com/)
- 遇到已授权的多页查询时，按文档处理分页、频率和缓存。先用小样本校验日期、单位与字段，再扩大查询。保存取数逻辑、原始链接和证据位置，便于复算。 [数据验证规则](data_validation_rules.md)
