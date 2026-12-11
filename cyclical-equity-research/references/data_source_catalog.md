# 数据源目录

本目录是周期股研究的数据层入口。注册表维护 64 个去重来源及其入口，覆盖原清单全部 107 个公开 URL。官网、数据栏目、历史发布和 API 在同一来源下分别记录。

## 查找与使用

- 按行业和指标选择来源 ID。 [行业指标映射](industry_indicator_mapping.yaml)
- 查 URL、可用性、频率、发布口径和访问权限。 [数据源注册表](data_source_registry.yaml)
- 校验采集结果、历史可用性和冲突口径。 [数据验证规则](data_validation_rules.md)
- 选择官方 API、数据导出及授权渠道。 [API 接入指南](api_access_guide.md)

P0 为中国政府、监管及官方市场数据，P1 为协会与官方行业统计，P2 为专业产业平台，P3 为金融终端、行情和采集工具，P4 为国际组织或海外数据。行业映射中的首选次序按指标适用性确定。

## 访问验证（2026-12-12，北京时间）

VERIFIED 4、PARTIALLY_VERIFIED 45、UNVERIFIED 1、INACCESSIBLE 12、PAID 0、API_RESTRICTED 2。

对清单每个含 URL 的来源进行了网络探测。注册表保留每个入口的结果。国内官方发布及少量公共 API 另核查了正文或样本。登录、付费、完整历史数据、可下载格式、自动化许可和修订政策依产品验证，缺少证据的字段标为待核实。实际取数时按具体序列核定频率。

### VERIFIED

| 来源 | ID | 优先级 | 可查指标或用途 | 核对入口 |
| --- | --- | --- | --- | --- |
| 国家统计局 NBS | china_nbs | P0 | GDP及分行业增加值、CPI、PPI、工业企业利润 | [入口](https://data.stats.gov.cn/) |
| 农业农村部 MOA | china_moa | P0 | 生猪价格、仔猪价格、猪肉价格 | [入口](https://xmsyj.moa.gov.cn/jcyj/) |
| World Bank 世界银行 | world_bank | P4 | 原油、煤炭、天然气 | [入口](https://www.worldbank.org/en/research/commodity-markets) |
| UN Comtrade 联合国国际贸易数据库 | un_comtrade | P4 | 全球商品进出口、HS编码商品贸易、进口来源国 | [入口](https://comtrade.un.org/en/api-docs) |

### PARTIALLY_VERIFIED

| 来源 | ID | 优先级 | 可查指标或用途 | 核对入口 |
| --- | --- | --- | --- | --- |
| 工业和信息化部 MIIT | china_miit | P0 | 钢铁行业运行情况、有色金属行业运行情况、光伏行业运行情况 | [入口](https://www.miit.gov.cn/gxsj/index.html) |
| 国家发展和改革委员会 NDRC | china_ndrc | P0 | 猪粮比、生猪价格预警、重要商品价格监测 | [入口](https://zfxxgk.ndrc.gov.cn/) |
| 商务部 MOFCOM | china_mofcom | P0 | 货物贸易进出口、分国家进出口、分产品进出口 | [入口](https://data.mofcom.gov.cn/) |
| 国家能源局 NEA | china_nea | P0 | 全国电力装机容量、火电、风电、光伏装机、光伏发电建设情况 | [入口](https://www.nea.gov.cn/sjzz/xny/) |
| 交通运输部 MOT | china_mot | P0 | 中国沿海散货运价指数、中国出口集装箱运价指数、港口货物吞吐量 | [入口](https://www.mot.gov.cn/shuju/) |
| 中国人民银行 PBOC | china_pboc | P0 | M1、M2、社会融资规模、人民币贷款 | [入口](https://www.pbc.gov.cn/diaochatongjisi/116219/116319/index.html) |
| 国家外汇管理局 SAFE | china_safe | P0 | 外汇储备、国际收支、跨境资金流动 | [入口](https://www.safe.gov.cn/) |
| 自然资源部 MNR | china_mnr | P0 | 矿产资源储量、矿产勘查、矿业权 | [入口](https://www.mnr.gov.cn/sj/) |
| 巨潮资讯网 CNINFO | cninfo | P0 | 上市公司年报、季报、月度销售公告 | [入口](https://www.cninfo.com.cn/new/commonUrl?url=disclosure%2Flist%2Fnotice) |
| 上海证券交易所 SSE | sse | P0 | 上市公司公告、财务报告、交易数据 | [入口](https://www.sse.com.cn/disclosure/listedinfo/regular/) |
| 深圳证券交易所 SZSE | szse | P0 | 上市公司公告、财务报告、交易数据 | [入口](https://www.szse.cn/disclosure/listed/notice/) |
| 香港交易所 HKEX | hkex | P0 | 港股上市公司公告、财务报告、月度运营数据 | [入口](https://www1.hkexnews.hk/) |
| 中国证监会 CSRC | csrc | P0 | 监管政策、行业监管、上市公司监管 | [入口](https://www.csrc.gov.cn/) |
| 中证指数有限公司 CSI | csi | P0 | 行业指数、市场指数、指数成分股 | [入口](https://www.csindex.com.cn/) |
| 上海期货交易所 SHFE | shfe | P0 | 铜 CU、铝 AL、锌 ZN、铅 PB、镍 NI 等 | [入口](https://www.shfe.com.cn/) |
| 广州期货交易所 GFEX | gfex | P0 | 碳酸锂 LC、工业硅 SI、多晶硅 PS 等 | [入口](http://www.gfex.com.cn/) |
| 上海国际能源交易中心 INE | ine | P0 | 原油 SC、低硫燃料油 LU、国际铜 BC、20号胶 NR 等 | [入口](https://www.ine.cn/) |
| 中国金融期货交易所 CFFEX | cffex | P0 | 沪深300股指期货、中证500股指期货、中证1000股指期货、上证50股指期货、国债期货 等 | [入口](http://www.cffex.com.cn/) |
| 全国畜牧总站 | nahs | P1 | 畜产品价格、饲料价格、猪粮比 | [入口](https://www.nahs.org.cn/) |
| 中国畜牧业协会 | caaa | P1 | 生猪行业发展报告、养殖企业数据、行业政策 | [入口](https://www.caaa.cn/) |
| 上海钢联 Mysteel | mysteel | P2 | 能繁母猪存栏、商品猪存栏、生猪出栏 | [入口](https://ncp.mysteel.com/) |
| 卓创资讯 SCI | sci | P2 | 生猪现货价格、仔猪价格、猪肉价格 | [入口](https://corp.sci99.com/) |
| 中国钢铁工业协会 | cisa | P1 | 统计发布、行业分析、生产经营 | [入口](https://www.chinaisa.org.cn/) |
| 中国有色金属工业协会 | cnmia | P1 | 铜、铝、锌、铅、镍、锡产量、电解铝产能、铜精矿加工费 | [入口](http://www.chinania.org.cn/) |
| 中国有色金属加工工业协会 | cnfa | P1 | 铜、铝、锌、铅、镍、锡产量、电解铝产能、铜精矿加工费 | [入口](https://www.cnfa.net.cn/) |
| 中国有色网 | cnmn | P2 | 铜、铝、锌、铅、镍、锡产量、电解铝产能、铜精矿加工费 | [入口](https://www.cnmn.com.cn/) |
| 中国煤炭工业协会 | coalchina | P1 | 原煤产量、洗煤产量、煤矿产能 | [入口](https://www.coalchina.org.cn/list-67-1.html) |
| 中国光伏行业协会 | cpia | P1 | 多晶硅产量、硅片产量、电池片产量 | [入口](https://www.chinapv.org.cn/StaticPage/Industry/list20.html) |
| 上海航运交易所 | sse_shipping | P1 | 中国出口集装箱运价指数、中国进口干散货运价指数、中国沿海散货运价指数 | [入口](https://www.sse.net.cn/datacenter) |
| 水泥网数据中心与指数 | ccement | P2 | 水泥价格、熟料价格、水泥产量 | [入口](https://index.ccement.com/index.aspx) |
| 中国稀土行业协会 | rare_earth_association | P1 | 稀土矿开采指标、冶炼分离指标、稀土氧化物价格 | [入口](http://www.ac-rei.org.cn/) |
| 上海有色网 SMM | smm | P2 | 铜、铝、锌、铅、镍、锡价格、碳酸锂价格、工业硅价格 | [入口](https://hq.smm.cn/) |
| 隆众资讯 | oilchem | P2 | 原油价格、成品油价格、化工产品价格 | [入口](https://www.oilchem.net/) |
| 东方财富 Choice | choice | P3 | 股票行情、财务指标、估值 | [入口](https://choice.eastmoney.com/) |
| Wind | wind | P3 | 股票及债券行情、财务报表、宏观数据库 | [入口](https://www.wind.com.cn/) |
| 同花顺 iFinD | ifind | P3 | 股票行情、公司财务、产业链 | [入口](https://www.51ifind.com/) |
| 东方财富网 | eastmoney | P3 | 股票行情、期货行情、资金流向 | [入口](https://futures.eastmoney.com/) |
| 生意社 | 100ppi | P2 | 大宗商品价格、商品指数、产业链价格 | [入口](https://www.100ppi.com/) |
| OECD 经济合作与发展组织 | oecd | P4 | 全球经济、工业生产、贸易 | [入口](https://data-explorer.oecd.org/) |
| FAOSTAT 联合国粮农组织 | faostat | P4 | 全球生猪存栏、猪肉产量、农产品价格 | [入口](https://www.fao.org/faostat/en/#data) |
| USDA 美国农业部 | usda | P4 | 全球猪肉产量、全球猪肉消费、生猪存栏 | [入口](https://www.ers.usda.gov/data-products/) |
| World Steel Association | worldsteel | P4 | 全球粗钢产量、各国钢铁产量、钢铁需求预测 | [入口](https://worldsteel.org/) |
| AkShare | akshare | P3 | 股票行情、期货行情、宏观数据 | [入口](https://akshare.akfamily.xyz/) |
| TuShare | tushare | P3 | A股行情、财务报表、指数数据 | [入口](https://tushare.pro/) |
| BaoStock | baostock | P3 | A股历史行情、复权数据、财务数据 | [入口](https://www.baostock.com/) |

### API_RESTRICTED

| 来源 | ID | 优先级 | 可查指标或用途 | 核对入口 |
| --- | --- | --- | --- | --- |
| FRED 美联储圣路易斯分行数据库 | fred | P4 | 美国利率、CPI、PPI | [入口](https://fred.stlouisfed.org/) |
| EIA 美国能源信息署 | eia | P4 | 原油库存、原油产量、天然气产量 | [入口](https://www.eia.gov/opendata/) |

### INACCESSIBLE

| 来源 | ID | 优先级 | 可查指标或用途 | 核对入口 |
| --- | --- | --- | --- | --- |
| 海关总署 GACC | china_gacc | P0 | 进口数量及金额、出口数量及金额、商品HS编码数据 | [入口](http://www.customs.gov.cn/) |
| 北京证券交易所 BSE | bse | P0 | 上市公司公告、财务数据、股票交易 | [入口](https://www.bse.cn/) |
| 大连商品交易所 DCE | dce | P0 | 生猪 LH、铁矿石 I、焦煤 JM、焦炭 J、豆粕 M 等 | [入口](https://www.dce.com.cn/) |
| 郑州商品交易所 CZCE | czce | P0 | 玻璃 FG、纯碱 SA、甲醇 MA、尿素 UR、PTA TA 等 | [入口](https://www.czce.com.cn/) |
| 中国石油和化学工业联合会化工数据网 | cpcif | P1 | 化工产品产量、产能、开工率 | [入口](https://www.cpcifdata.org.cn/) |
| 数字水泥网 | digital_cement | P2 | 水泥价格、熟料价格、水泥产量 | [入口](https://dcement.com/) |
| 中国汽车工业协会 | caam | P1 | 汽车产量、汽车销量、新能源汽车销量 | [入口](https://www.caam.org.cn/) |
| IMF 国际货币基金组织 | imf | P4 | 全球宏观经济、CPI、GDP | [入口](https://www.imf.org/) |
| IEA 国际能源署 | iea | P4 | 全球石油供需、原油库存、炼油能力 | [入口](https://www.iea.org/) |
| USGS 美国地质调查局 | usgs | P4 | 锂、铜、铝土矿 | [入口](https://www.usgs.gov/) |
| London Metal Exchange LME | lme | P4 | 铜、铝、锌 | [入口](https://www.lme.com/) |
| CME Group | cme | P4 | 农产品期货、能源期货、金属期货 | [入口](https://www.cmegroup.com/) |

### UNVERIFIED

| 来源 | ID | 优先级 | 可查指标或用途 | 核对入口 |
| --- | --- | --- | --- | --- |
| 涌益咨询 | yongyi | P2 | 能繁母猪存栏、母猪淘汰量、仔猪出生及补栏 | 正式报告或授权渠道 |

### PAID

| 来源 | ID | 优先级 | 可查指标或用途 | 核对入口 |
| --- | --- | --- | --- | --- |
| 无 | | | | |
