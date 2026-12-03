"""Generate experience.html (overview with link cards) and one page per internship (mind map + detailed write-up).

All content lives in the INTERNSHIPS list below (English and Chinese side by side). Edit it, then run:
    python3 scripts/build_experience.py
"""
from pathlib import Path

from flow_commodity import FLOW as COMMODITY_FLOW  # research-flow maps, one file per project
from flow_holiday import FLOW as HOLIDAY_FLOW
from flow_calendar import FLOW as CALENDAR_FLOW
from flow_kaifeng import SENTIMENT_FLOW, ORDERFLOW_FLOW

SITE = Path(__file__).resolve().parents[1]
ASSET_VERSION = "20261203-exp9"


def t(en: str, zh: str) -> str:
    return f'<span class="en">{en}</span><span class="zh">{zh}</span>'


# ---------------------------------------------------------------------------------------------
# Content
#   branches: mind map   -> ((name_en, name_zh), color_var, [(label_en, label_zh, text_en, text_zh), ...])
#   projects: write-up   -> {"title": (en, zh), "color": var, "rows": [(label_en, label_zh, text_en, text_zh), ...]}
# ---------------------------------------------------------------------------------------------
Q = ("Question", "研究问题")
D = ("Data", "数据")
M = ("Method", "方法")
R = ("Results", "结果")
T = ("Takeaway", "结论")

INTERNSHIPS = [
    {
        "id": "quantinv",
        "co": ("Shanghai QuantInv Asset Management", "上海宽投资产管理有限公司"),
        "short": ("QuantInv", "宽投资产"),
        "role": ("Quantitative Strategy Research Intern", "量化策略研究实习生"),
        "place": ("Shanghai", "上海"),
        "aum": "Quantitative hedge fund, US$1.4B+ AUM",
        "when": ("Jun. 2025 – Sept. 2025", "2025.06 – 2025.09"),
        "summary": ("Commodity cross-sectional factors, calendar-spread arbitrage, and holiday effects in A-share indices traded through ETFs and index futures.",
                    "商品期货截面因子、跨期套利，以及 A 股宽基指数的节假日效应（用 ETF 和股指期货落地）。"),
        "intro": ("Three research tasks on China futures and A-share indices. All three were built on realistic trading assumptions — contract-level data instead of spliced continuous series, integer lots, transaction costs and roll costs — and the holiday study was carried through to tradable ETFs and index futures.",
                  "三个课题都围绕中国期货和 A 股指数，并且都尽量贴近实盘：用逐合约数据而不是拼接的连续合约，按整数手数交易，扣除手续费、滑点和换月成本；节假日效应进一步落地到可交易的 ETF 和股指期货。"),
        "branches": [
            (("Commodity cross-sectional factors", "商品期货截面因子"), "--b1", "FLOW:commodity"),
            (("Calendar-spread arbitrage", "跨期套利"), "--b2", "FLOW:calendar"),
            (("Holiday effects", "节假日效应"), "--b3", "FLOW:holiday"),
        ],
        "projects": [
            {"title": ("Commodity cross-sectional factors", "商品期货截面因子"), "color": "--b1", "rows": [
                Q + ("Does negative return skewness predict which China commodity futures outperform others, independently of momentum, reversal and term structure — and does it survive realistic trading constraints?",
                     "在中国商品期货上，负偏度能否预测品种之间的相对收益？它是否独立于动量、反转和期限结构？在真实交易约束下能否赚钱？"),
                D + ("About 1.3M contract-day records across 6,043 delivery contracts and 71 products. Returns are computed inside each contract rather than on a spliced main-contract series, so roll jumps are never counted as returns; volume and open-interest conventions are unified across the 2020 rule change. The tradable universe is rebuilt each day from information known at the time, screened by maturity, turnover and open interest, and executed only in the next session — about 50 eligible products per day.",
                     "约 130 万条合约日记录，覆盖 6,043 个交割合约、71 个品种。收益在单个合约内部计算，不用主力连续合约，避免把换月时新旧合约的价差当成收益；统一 2020 年前后成交量、持仓量的单双边口径。可交易池每天只用当时已知的信息重建，按到期时间、成交额和持仓量筛选，并且下一个交易时段才执行；平均每天约 50 个合格品种。"),
                ("Factors", "因子", "Negative skewness (speculators overpay for lottery-like, right-skewed contracts; hedging pressure), medium-term momentum, short-term reversal, and term structure (theory of storage). Each factor is ranked within the day's universe and converted to a z-score. I also replicated 34 cross-sectional factors from a futures-broker research report, 21 of them successfully.",
                 "负偏度（投机者偏爱可能暴涨的正偏度品种，左偏品种被低估，也与套保压力有关）、中期动量、短期反转、期限结构（储存理论）。每天在合格品种内排名并转成标准分。另外复现了一份期货公司研报中的 34 个截面因子，成功复现 21 个。"),
                M + ("Daily cross-sectional Rank IC with t-statistics corrected for overlapping return windows; Fama–MacBeth regressions with all factors, volatility and sector dummies; residual IC; Holm correction. Portfolios go long the top group and short the bottom group with inverse-volatility weights, a shrunk covariance matrix, a volatility target and exposure limits; signals are combined by equal weights or by Ridge, refitted yearly on past data only.",
                     "每日截面 Rank IC，t 值针对收益区间重叠做调整；Fama–MacBeth 同时控制其他因子、波动率和板块；残差 IC；Holm 多重检验校正。组合做多排名靠前、做空排名靠后的品种，按波动率倒数分配权重，协方差做收缩，按目标波动缩放，并设总敞口、单品种、单板块上限；多因子用等权或 Ridge 合成，每年只用历史数据重估。"),
                ("Backtest", "回测", "RMB 10M account in whole contracts, weekly rebalancing at the next open, orders capped by recent traded volume, a margin budget, roll costs on both legs, limit-locked days treated as untradable, and fees plus slippage on every fill.",
                 "1,000 万元账户，整数手数；每周在下一个开盘调仓；下单量受近期成交量约束；保证金占用设上限；换月时两腿都计成本；一字板和零成交日视为不能成交；每笔成交都计手续费和滑点。"),
                R + ("Over 2021-01 to 2025-06, net of costs, skewness was the strongest factor: IC 0.028, 2.58% a year, Sharpe 0.54. Because a slow skewness signal barely changes from week to week, moving to monthly rebalancing raised the net Sharpe to 0.72 (averaged over four staggered rebalance dates, all positive), and a rank buffer cut turnover from 34.8× to 29.4× NAV.",
                     "2021-01 至 2025-06，扣成本后负偏度是表现最好的因子：IC 0.028，年化 2.58%，夏普 0.54。偏度是慢信号，一周内几乎不变，改为月度调仓后扣成本夏普升至 0.72（4 个错开的调仓日平均，全部为正）；排名缓冲使换手由 34.8 倍降至 29.4 倍净值。"),
                T + ("The biggest lever was matching the rebalancing frequency to the signal's horizon. Cross-sectional factors like skewness work well as a diversifier next to time-series trend strategies.",
                     "最大的改进来自让调仓频率匹配信号的时间尺度。偏度这类截面因子适合作为时间序列趋势策略的分散化补充。"),
            ]},
            {"title": ("Calendar-spread arbitrage", "跨期套利"), "color": "--b2", "rows": [
                Q + ("Do spreads between the main and sub-main contracts of the same commodity fluctuate around a fair level, and do deviations revert reliably enough to trade after costs?",
                     "同一品种主力与次主力合约之间的价差，是否围绕某个合理水平波动？偏离之后能否稳定回归，扣成本后还能赚钱？"),
                ("Economics", "经济逻辑", "Far minus near ≈ storage + financing + delivery cost − convenience yield. A far-month premium is capped by full carry (cash-and-carry arbitrage), while a near-month premium has no such cap when spot is scarce — so mean reversion is asymmetric and the two directions carry different risk.",
                 "远月 − 近月 ≈ 仓储 + 资金 + 交割成本 − 便利收益。远月升水不会超过满持有成本（可以买近卖远、接货储存来套利）；近月升水在现货紧缺时没有上限。所以价差回归是不对称的，正套和反套的风险性质完全不同。"),
                M + ("Started with rebar: highly liquid, a clear January/May/October contract cycle and strong seasonality. Tested stationarity with ADF, studied monthly seasonality, and estimated the time-varying fair spread with a local-level state-space model and the Kalman filter, so the mean can drift after policy shocks. Trades open and close on Z-score bands computed from one-step-ahead predictions, which uses only past information.",
                     "从螺纹钢起步：流动性好，1、5、10 月合约结构清晰，季节性明显。用 ADF 检验平稳性，分析价差的月度季节性，再用状态空间模型（局部水平模型 + 卡尔曼滤波）估计时变的合理价差，让均值可以在政策冲击后漂移。按 Z-score 区间开平仓，Z-score 用一步预测计算，只用过去的信息。"),
                ("Execution", "执行", "A full trade has four fills (two legs in, two legs out), and a spread trade typically earns only a few ticks, so slippage matters; exchange spread orders avoid leg risk.",
                 "一笔完整交易有 4 笔成交（开平各两腿），而价差交易单笔利润通常只有几个最小变动价位，所以滑点影响很大；用交易所套利指令可以避免一腿成交、一腿未成交的风险。"),
                R + ("Extended from rebar to 8 commodities with risk-balanced sizing: Sharpe 0.86, or 0.76 after fees.",
                     "由螺纹钢扩展到 8 个品种，各价差按风险均衡分配：夏普 0.86，扣手续费后 0.76。"),
                ("Diagnosis", "诊断", "Diagnosing each product by how strongly carry economics anchors its spread helped explain the differences across products: rebar's anchor was too weak, gold's too strong, and copper/aluminum sat in between with the best gross returns.",
                 "按价差经济锚的强弱分品种诊断，有助于解释各品种表现的差异：螺纹的锚太弱，黄金的锚过强，铜铝居中，毛收益最好。"),
                ("Fair value", "公允价差", "For index futures the anchor can be computed directly from financing cost and expected dividends. Once the predictable dividend seasonality is removed, what remains is largely a persistent discount driven by hedging demand — a risk premium rather than a deviation that reverts.",
                 "股指期货的锚可以由资金成本和预期分红直接算出。扣掉可预测的分红季节性之后，剩下的主要是对冲需求造成的持续贴水：它是风险溢价，而不是会回归的偏离。"),
                T + ("A spread should be judged against an economic fair value — carry and inventories — not just its own history, and the long-carry and short-carry directions deserve separate risk budgets.",
                     "合理价差应该由经济结构（持有成本、库存）决定，而不只是历史均值；正套和反套应分开评估、分开设风险预算。"),
            ]},
            {"title": ("Holiday effects in A-share indices", "A 股宽基指数的节假日效应"), "color": "--b3", "rows": [
                Q + ("Do A-share broad indices earn abnormal returns around Chinese public holidays after controlling for other calendar effects and for risk — and can the effect be traded?",
                     "中国法定节假日前后，A 股宽基指数是否有异常收益？控制其他日历效应和风险之后是否仍然存在？能否变成可交易的策略？"),
                D + ("Seven holiday types (New Year, Spring Festival, Qingming, Labour Day, Dragon Boat, Mid-Autumn, National Day) on large-, mid- and small-cap and all-market indices, 2015–2025. The last session before a closure is −1 and the first after is +1; the main event windows were fixed before looking at returns, with other lengths as sensitivity checks. The trading calendar was cross-checked against exchange and holiday calendars.",
                     "七类节日（元旦、春节、清明、劳动节、端午、中秋、国庆），覆盖大盘、中小盘和全市场宽基指数，2015–2025 年。休市前最后一个交易日记为 −1，恢复交易第一天记为 +1；节前、节后的主窗口在看收益之前就固定，其他窗口长度做敏感性分析。交易日历与交易所日历、节假日库交叉核对。"),
                M + ("ARMA(1,1)-GARCH(1,1) with Student-t errors: ARMA absorbs autocorrelation, GARCH captures volatility clustering and fat tails. The mean equation adds pre- and post-holiday dummies plus day-of-week and turn-of-month controls, so other calendar effects are not credited to holidays. GARCH-in-Mean adds conditional volatility to the mean equation to test whether holiday returns are just compensation for higher risk. Results were cross-checked with OLS and a year-block wild bootstrap.",
                     "ARMA(1,1)-GARCH(1,1)，残差用 Student-t 分布：ARMA 吸收收益自相关，GARCH 刻画波动聚集和厚尾。均值方程加入节前、节后虚拟变量，以及星期和月末月初控制变量，避免把其他日历效应算到节日头上。GARCH-M 在均值方程中加入条件波动，检验节日高收益是否只是对更高风险的补偿。并用 OLS 加按年份的 wild bootstrap 交叉验证。"),
                R + ("Post-holiday coefficients were larger for small and mid caps (CSI 1000 about +0.27 pp per day), and the Spring Festival in small/mid caps was the strongest effect. Traded with ETFs after dividends, splits and 5 bp per-side costs (2015–2025), buying before the Spring Festival and selling after it earned 4.2% net per trade on the CSI 500 ETF (11 trades, 82% wins). Sizing positions to a 10% volatility target with a GARCH forecast cut the max drawdown from about 20% to 10%.",
                     "节后系数在中小盘上更大（中证1000 约每天 +0.27 个百分点），春节前后的中小盘效应最强。用 ETF 实际交易（处理分红和份额折算，单边成本 5 bp，2015–2025）：节前买入、节后卖出，中证500 ETF 春节交易平均净收益 4.2%（11 次，胜率 82%）。用 GARCH 预测波动、按 10% 目标波动控仓，使最大回撤由约 20% 降至约 10%。"),
                ("Size spread", "规模价差", "Because the Spring Festival effect concentrates in small caps, I tested a market-neutral version: after the holiday, long CSI 1000 and short β × CSI 300. It was positive in 10 of 11 years with 3.4% average excess return, and none of 5,000 randomly dated placebo windows matched it; implemented with an ETF and short IF futures, all 8 trades in 2019–2026 were profitable after costs.",
                 "春节效应集中在小盘，所以进一步检验市场中性版本：春节后多中证1000、空 β 倍沪深300。11 年中 10 年为正，平均超额 3.4%；5,000 次随机日期的安慰剂检验中没有一次达到实际值；用 ETF 加 IF 空头实现，2019–2026 年 8 次交易扣成本后全部盈利。"),
                T + ("The most robust and tradable part is the post-Spring-Festival premium of small caps over large caps. The rules are now frozen for a forward test starting with the 2027 Spring Festival.",
                     "最稳健、最能落地交易的部分是春节后小盘相对大盘的超额。规则已经冻结，从 2027 年春节开始做前瞻检验。"),
            ]},
        ],
    },
    {
        "id": "kaifeng",
        "co": ("Shenzhen Kaifeng Investment Management", "深圳市凯丰投资管理有限公司"),
        "short": ("Kaifeng", "凯丰投资"),
        "role": ("Quantitative Asset Allocation Intern", "资产配置量化实习生"),
        "place": ("Shenzhen", "深圳"),
        "aum": "Macro &amp; quantitative hedge fund, US$1.4B+ AUM",
        "when": ("Dec. 2024 – Mar. 2025", "2024.12 – 2025.03"),
        "summary": ("A-share sentiment and order-flow signals for timing stock-index futures, with a strict out-of-sample test through 2025.",
                    "用 A 股市场情绪和大小单资金流信号做股指期货择时，并在 2025 年前的数据上做严格的样本外检验。"),
        "intro": ("Market-timing signals for China stock-index futures, built from market-wide sentiment and order flow. I constructed six sentiment factor families, tested them, turned the best signals into long/short timing rules on IF, IH, IC and IM, then rebuilt the data through mid-2025 to test the signals on a period the original backtest never used.",
                  "用全市场情绪和资金流构建股指期货择时信号。我构建了六个情绪因子家族并做检验，把最好的信号做成 IF、IH、IC、IM 的多空择时规则；之后把数据重建到 2025 年中，在原回测从未用过的时间段上检验这些信号。"),
        "branches": [
            (("A-share sentiment timing", "A 股情绪择时"), "--b1", "FLOW:sentiment"),
            (("Order flow", "大小单资金流"), "--b2", "FLOW:orderflow"),
        ],
        "projects": [
            {"title": ("A-share sentiment factors", "A 股情绪因子"), "color": "--b1", "rows": [
                Q + ("Can market-wide sentiment — trading heat, breadth, limit-up activity and order flow — predict the next moves of China stock-index futures?",
                     "全市场情绪（交易热度、市场宽度、涨停活跃度、资金流）能否预测股指期货接下来的涨跌？"),
                ("Factors", "因子", "Six families: trading heat (two-market turnover), style (Shanghai minus Shenzhen turnover), limit-up minus limit-down counts, breadth (share of advancing stocks), streak height (total consecutive limit-up days) and order flow (active buying minus active selling by order size). Each is smoothed over windows from 20 to 252 days.",
                 "六个因子家族：交易热度（两市成交额）、风格（沪市减深市成交额）、涨跌停（主板涨停家数减跌停家数）、市场宽度（上涨家数占比）、连板高度（连续涨停天数之和）和资金流（各档主动买入减主动卖出）。每个家族在 20 到 252 日的多个窗口上平滑。"),
                M + ("Signal directions were set by economic logic before testing; signals were evaluated with IC and ICIR and multivariate regressions on index and futures returns, across indices and windows.",
                     "先按经济逻辑确定信号方向，再用 IC、ICIR 和多元回归，在不同指数、不同窗口上检验它们对指数和期货收益的预测力。"),
                R + ("Effects depended on index size: order flow showed continuation for CSI 500 and CSI 1000 but reversal for CSI 300 and SSE 50. The limit-up family was the most consistent: its net Sharpe was 0.52 in 2013–2021 and stayed positive (0.18) in 2022–2025.",
                     "效应和指数规模有关：资金流对中证500、中证1000 呈延续，对沪深300、上证50 呈反转。涨跌停家族最稳定：2013–2021 年扣成本夏普 0.52，2022–2025 年仍为正（0.18）。"),
            ]},
            {"title": ("Index-futures timing and out-of-sample validation", "股指期货择时与样本外检验"), "color": "--b2", "rows": [
                M + ("Threshold-triggered long/short rules on IF, IH, IC and IM. The best CSI 500 signal, the ChiNext limit-up count, returned 19.5% a year with a Sharpe of 0.96 and a 24.1% max drawdown over 2012–2021 before costs.",
                     "在 IF、IH、IC、IM 上设计阈值触发的多空规则。中证500 上最优信号为创业板涨停家数：2012–2021 年回测（未扣成本）年化 19.5%，夏普 0.96，最大回撤 24.1%。"),
                ("Rebuild", "数据重建", "The original backtest ended in 2021, so 2022-01 to 2025-06 is a genuine test period. I rebuilt the inputs through 2025 from stock-level data and checked them against official series (turnover correlation 1.000 for Shanghai and 0.9996 for Shenzhen; breadth 0.996), added transaction costs, used same-contract futures returns, and averaged every family across all windows instead of picking the best one.",
                 "原回测只到 2021 年，所以 2022-01 至 2025-06 是真正的检验期。我用个股数据把输入重建到 2025 年，并与官方数据核对（成交额相关系数沪市 1.000、深市 0.9996，市场宽度 0.996）；加入交易成本，用同一合约计算期货收益，并把每个家族在所有窗口上取平均，不再挑最好的窗口。"),
                R + ("Out of sample, the limit-up family was the most robust signal: positive in both the 2013–2021 design period and the 2022–2025 test period.",
                     "样本外检验中，涨跌停家族是最稳健的信号：在 2013–2021 年设计期和 2022–2025 年检验期都为正。"),
                ("Order flow", "资金流", "Aggregated the order-size flows of 5,367 stocks to index constituents and removed the same-day mechanical price effect. The informative part was aggressive versus passive trading rather than order size: the share of large and extra-large orders in CSI 300 active buying fell from about 55% to 43% over 2017–2025, consistent with algorithmic order splitting making order size a weaker proxy for investor type.",
                 "把 5,367 只股票的大小单资金流汇总到指数成分股，并剔除当天涨跌的机械影响。有信息量的是主动与被动之分，而不是订单大小：2017–2025 年沪深 300 成分股的大单和超大单在主动买入中的占比由约 55% 降至 43%，说明算法拆单让订单大小越来越难代表投资者类型。"),
                T + ("Sentiment signals are most useful as one input to a diversified, volatility-targeted futures portfolio, with limit-up activity the most reliable component.",
                     "情绪信号最适合作为多元化、波动率目标化的期货组合中的一个输入，其中涨停活跃度最可靠。"),
            ]},
        ],
    },
    {
        "id": "quantroad",
        "co": ("Shanghai QuantRoad Private Fund Management", "上海骞瑞私募基金管理有限公司"),
        "short": ("QuantRoad", "骞瑞私募"),
        "role": ("Quantitative Research Intern", "量化研究实习生"),
        "place": ("Shanghai", "上海"),
        "aum": "Quantitative market-neutral fund, AUM under US$0.7B",
        "when": ("Jun. 2024 – Oct. 2024", "2024.06 – 2024.10"),
        "summary": ("Machine-learning prediction of ETF option returns, fundamental equity factors, and a point-in-time A-share research database.",
                    "ETF 期权收益的机器学习预测、基本面选股因子，以及时点正确的 A 股研究数据库。"),
        "intro": ("Three pieces of work: machine-learning models that predict which ETF options are rich or cheap and a delta-hedged short-volatility product built on them; replication of sell-side fundamental factors; and the data pipelines behind the firm's A-share research database, extended into a point-in-time design.",
                  "三部分工作：用机器学习预测哪些 ETF 期权偏贵或偏便宜，并据此构建 Delta 对冲的卖方波动率产品；复现卖方基本面因子；以及公司 A 股研究数据库背后的数据流程，并扩展为时点正确的设计。"),
        "branches": [
            (("Option return prediction", "期权收益预测"), "--b1", [
                ("Features", "特征", "Moneyness, maturity, implied vs. realized volatility, Delta, theta", "价值度、剩余期限、隐含与实现波动率、Delta、Theta"),
                ("Models", "模型", "Ridge, trees, random forest, GBDT, neural nets; ensemble", "Ridge、决策树、随机森林、GBDT、神经网络；集成"),
                ("Target", "目标", "Delta-hedged 5-day returns: Rank IC 0.038 → 0.088", "Delta 对冲后 5 日收益：Rank IC 由 0.038 升至 0.088"),
                ("Long–short", "多空", "Ensemble decile long–short: net Sharpe 1.09", "集成模型十分组多空：扣成本夏普 1.09"),
                ("Product", "产品", "ML selection beat naive short volatility by 7.8%/yr held out (t = 3.89)", "模型选约的卖方波动率组合留出期年化多赚 7.8%（t = 3.89）"),
            ]),
            (("Fundamental equity selection", "基本面选股"), "--b2", [
                ("Factors", "因子", "20+ sell-side valuation and profitability factors in Julia and Python", "用 Julia 与 Python 复现 20 余个卖方估值与盈利因子"),
                ("Screens", "筛选", "Removed suspended, ST and illiquid names", "剔除停牌、ST 与流动性不足个股"),
                ("Evaluation", "评估", "Cross-sectional sorts and long–short backtests", "截面分组与多空回测"),
            ]),
            (("Research database", "研究数据库"), "--b3", [
                ("Pipeline", "流程", "Configurable SQL incremental updates over 30+ source tables", "覆盖 30 余张源表的可配置 SQL 增量更新"),
                ("Design", "设计", "Bitemporal versions, as-of queries, versioned price adjustments", "双时态版本、时点查询、版本化复权"),
                ("Evidence", "证据", "Incremental forward-adjusted prices create fake returns up to 251%", "增量维护的前复权表产生最高 251% 的虚假收益"),
                ("Checks", "核验", "98 correctness checks passed", "通过 98 项正确性核验"),
            ]),
        ],
        "projects": [
            {"title": ("Option return prediction", "期权收益预测"), "color": "--b1", "rows": [
                Q + ("Can contract characteristics tell which SSE 50ETF and 300ETF options are rich or cheap, and can that be turned into a short-volatility product that beats selling everything?",
                     "期权合约的特征能否判断上交所 50ETF、300ETF 期权哪些偏贵、哪些偏便宜？能否据此做出优于全部卖出的卖方波动率产品？"),
                D + ("Contract-level daily data for SSE 50ETF and 300ETF options from 2015, with underlying ETFs, total-return indices, risk indicators (implied volatility and Greeks) and interest rates; about 217,000 contract-days in the modelling panel.",
                     "上交所 50ETF、300ETF 期权自 2015 年起的逐合约日数据，以及标的 ETF、全收益指数、风险指标（隐含波动率和希腊字母）和利率；建模面板约 21.7 万个合约日。"),
                M + ("Features include moneyness, maturity, implied volatility relative to realized volatility, the term structure, Delta and theta. Models: Ridge, decision tree, random forest, GBDT and a neural network (ensembled over three seeds), with fixed hyperparameters, expanding-window training, yearly refits and a purge gap; 2019–2022 is the validation period and 2023 onward is held out. Neural networks beat decision trees on raw returns (Rank IC 0.06 vs. 0.04). The key change was the target: replacing raw returns with 5-day delta-hedged returns (re-hedged daily, as a share of the premium) strips out the direction of the underlying, which raised the GBDT Rank IC from 0.038 to 0.088.",
                     "特征包括价值度、剩余期限、隐含波动率相对实现波动率、期限结构、Delta 和 Theta。模型：Ridge、决策树、随机森林、GBDT 和神经网络（3 个随机种子集成），超参数事先固定，扩展窗口训练、逐年重训并留净化间隔；2019–2022 年为验证期，2023 年起为留出期。以原始收益为目标时，神经网络优于决策树（Rank IC 0.06 对 0.04）。关键改进是换目标：用 Delta 对冲后的 5 日收益（每日再对冲，占权利金比例）替代原始收益，剔除标的涨跌方向的影响，GBDT 的 Rank IC 由 0.038 升至 0.088。"),
                R + ("The ensemble's decile long–short portfolio, delta-hedged and rebalanced weekly, reached a net Sharpe of 1.09 (1.90 gross). The product sells only the 30% of liquid, near-month, slightly out-of-the-money options the model rates most expensive, hedges Delta daily and sizes capital by exchange margin: it beat naively selling all such options by 7.8% a year in the held-out period (t = 3.89). The most important features were theta relative to price, 20-day realized volatility, moneyness and the implied-minus-realized volatility gap.",
                     "集成模型的十分组多空组合（Delta 对冲、每周调仓）扣成本夏普 1.09（未扣成本 1.90）。产品只在流动性好的近月、轻度虚值合约里卖出模型认为最贵的 30%，每日对冲 Delta，按交易所保证金计算资本：留出期相对全部卖出年化多赚 7.8%（t = 3.89）。最重要的特征是 Theta 相对价格、20 日实现波动率、价值度，以及隐含与实现波动率之差。"),
                T + ("For options, choosing the right target matters more than choosing the model: removing the underlying's direction is what made the signal usable.",
                     "对期权来说，选对预测目标比选模型更重要：剔除标的涨跌方向之后，信号才真正可用。"),
            ]},
            {"title": ("Fundamental equity selection", "基本面选股"), "color": "--b2", "rows": [
                M + ("Replicated 20+ valuation and profitability factors from sell-side research reports in Julia and Python, applied investability screens (suspended, ST and illiquid names removed), and evaluated each factor with cross-sectional quintile sorts and long–short backtests.",
                     "用 Julia 与 Python 复现卖方研报中 20 余个估值与盈利因子，剔除停牌、ST 与流动性不足的个股，再用截面分组和多空回测评估每个因子的选股效果。"),
            ]},
            {"title": ("Research data infrastructure", "研究数据基础设施"), "color": "--b3", "rows": [
                ("Pipelines", "数据流程", "Maintained configurable SQL pipelines over 30+ source tables that detect new and changed source records and incrementally update the firm's A-share research database.",
                 "维护覆盖 30 余张源表的可配置 SQL 增量更新流程，识别新增和变更的源记录，持续更新公司的 A 股研究数据库。"),
                Q + ("A research database should let every backtest use only the data that was actually available at the time, and make every result reproducible. Data breaks research in three ways: it is incomplete or late, it leaks the future, or it cannot be trusted or reproduced.",
                     "研究数据库的目标是让每一次回测只用当时真正能拿到的数据，并且结果可以追溯和重现。数据会以三种方式让研究出错：不完整或不及时、包含未来信息、不可信或不可复现。"),
                M + ("Extended the pipelines into a point-in-time prototype: change capture with periodic hash reconciliation, append-only bitemporal version storage, as-of queries, versioned corporate-action and adjustment factors, quality checks with a quarantine area, atomic commits, and a dependency graph with versioned caches for derived data. 98 correctness checks passed.",
                     "把数据流程扩展为时点正确的原型：变更捕获加定期哈希全量对账、只追加的双时态版本存储、按时点查询、版本化的公司行为与复权因子、带隔离区的质量校验、原子提交，以及带版本化缓存的派生数据依赖图。共通过 98 项正确性核验。"),
                R + ("On real ETF data (2012–2026), an incrementally maintained forward-adjusted price table creates a fake daily return on every dividend or share split — up to 251% (CSI 500 ETF, 2015) — and corrupts 20-day momentum for 260, 120 and 60 trading days across three ETFs, flipping its sign on 53 of those days. Storing raw prices with versioned adjustment factors and adjusting at read time is stable: a new dividend touches only 2.6% of derived rows instead of rewriting the whole history. Two common incremental-capture bugs were reproduced and fixed: strict-greater-than paging lost 7 of 12 records sharing a timestamp, and late backfills were only recovered by hash reconciliation.",
                     "在真实 ETF 数据（2012–2026）上：增量维护的前复权表会在每次分红或份额折算日产生一个虚假日收益，最大误差 251%（中证500 ETF，2015 年），并让三只 ETF 的 20 日动量分别有 260、120、60 个交易日出错，其中 53 天方向相反。正确做法是保存原始价格和按公开时间版本化的复权因子、读取时再计算：新增一次分红只影响 2.6% 的派生数据，而不是改写整段历史。还复现并修复了增量捕获的两个常见漏洞：按时间戳“严格大于”分页时，12 条同一时间戳的记录丢了 7 条；迟到的回填记录只有靠哈希对账才能补回。"),
            ]},
        ],
    },
]

# ---------------------------------------------------------------------------------------------
# Overview-card bullets, taken from the resume (English and Chinese versions), and "data at a glance" facts per project
#   DID[internship_id] = [(label_en, label_zh, text_en, text_zh), ...]
#   FACTS[(internship_id, project_index)] = [(label_en, label_zh, text_en, text_zh), ...]
# ---------------------------------------------------------------------------------------------
DID = {
    "quantinv": [
        ("Commodity cross-sectional factors", "商品期货截面因子",
         "Built skewness, momentum, reversal and term-structure factors from 1.3M contract-day records on a point-in-time liquid universe; tested them with Rank IC and Fama–MacBeth, combined signals by equal weights and Ridge, and ran an integer-lot long–short account backtest. Skewness led with IC 0.028 and a 0.54 net Sharpe, rising to 0.72 with monthly rebalancing.",
         "基于 130 万条独立合约日记录和按历史时点筛选的流动性品种池，构建负偏度、动量、短期反转、期限结构因子，用 Rank IC、Fama–MacBeth 检验，以等权和 Ridge 合成信号并做整数手数多空账户回测；负偏度 IC 最高（0.028），扣成本后夏普 0.54，改为月度调仓后提升至 0.72。"),
        ("Calendar-spread arbitrage", "跨期套利策略",
         "Traded Z-score bands on Kalman-filtered main/sub-main spreads in 8 commodities (Sharpe 0.86; 0.76 after fees). Diagnosed by economic anchor: rebar's anchor was too weak, gold's too strong, and copper/aluminum's moderate, with the best gross returns.",
         "构建主力与次主力套利对，用 ADF 检验和卡尔曼滤波估计时变均值，按 Z-score 开平仓，扩展至 8 个品种，夏普 0.86（扣手续费后 0.76）；按价差的经济锚分品种诊断：螺纹锚弱、黄金锚过强，铜铝锚适中、毛收益最好。"),
        ("Holiday effects in equities", "节假日效应",
         "Modeled A-share index returns with ARMA(1,1)-GARCH(1,1), holiday dummies and GARCH-in-Mean; post-holiday premia concentrated in small/mid caps after the Spring Festival. With tradable ETFs after costs (2015–2025), Spring Festival CSI 500 ETF trades averaged 4.2% net (11 events, 82% win rate) and GARCH sizing cut max drawdown from about 20% to 10%. A post-Spring-Festival size spread (long CSI 1000, short β × CSI 300, 5 sessions) was positive in 10 of 11 years (3.4% average excess); implemented with an ETF and short IF futures, all 8 trades in 2019–2026 were profitable after costs — a small-cap tilt for index enhancement.",
         "以 ARMA(1,1)-GARCH(1,1) 加节前、节后虚拟变量及 GARCH-M 刻画 A 股宽基指数收益；节后效应在春节前后的中小盘指数上最强；以可交易宽基 ETF 扣成本复现（2015–2025）：中证500 ETF 春节交易平均净收益 4.2%（11 次，胜率 82%），GARCH 控仓使最大回撤由约 20% 降至约 10%；进一步构建春节后 5 日规模价差（多中证1000、空 β 倍沪深300），11 年中 10 年为正、平均超额 3.4%，以 ETF 加 IF 空头实现，2019–2026 年 8 次扣成本后全部盈利，可用于指数增强的小盘择时。"),
    ],
    "kaifeng": [
        ("A-share sentiment factors", "A 股情绪因子",
         "Built sentiment signals centered on limit-up counts, market turnover and large- vs. small-order flow; set directions by economic logic and tested them with IC/ICIR and multivariate regressions, finding size-dependent effects (order flow continued for CSI 500/1000 but reversed for CSI 300/SSE 50).",
         "以涨停家数、两市成交额和大小单资金流为核心构建情绪信号，按经济逻辑确定方向，用 IC、ICIR 与多元回归检验；发现大小盘效应不同：大小单资金流对中证500/1000 呈延续、对沪深300/上证50 呈反转。"),
        ("Index timing &amp; validation", "股指择时与样本外检验",
         "Built threshold long/short rules; the best CSI 500 signal (ChiNext limit-up count; 2012–2021, before costs) earned 19.5% annualized, Sharpe 0.96, 24.1% max drawdown. Rebuilt the signals and order-flow data through 2025, validated them out of sample on 2022–2025 data, and traced order-flow signal decay to algorithmic order splitting (large-order share 55% → 43%).",
         "设计阈值多空规则，中证500 上最优信号为创业板涨停家数（2012–2021 年回测，未扣成本）：年化 19.5%，夏普 0.96，最大回撤 24.1%；将信号与大小单资金流数据重建至 2025 年，在 2022–2025 年数据上做样本外检验，定位资金流信号衰减源于算法拆单（大单占比由 55% 降至 43%）。"),
    ],
    "quantroad": [
        ("Option return prediction", "期权收益预测",
         "Forecast option returns from moneyness, maturity, implied volatility and Delta; neural networks beat decision trees (Rank IC 0.06 vs. 0.04). Re-targeted delta-hedged 5-day returns on 50ETF/300ETF options (Rank IC 0.038 → 0.088), with an ensemble decile long–short at 1.09 net Sharpe and ML selection beating naive short volatility by 7.8% a year held out (t = 3.89).",
         "以价值度、剩余期限、隐含波动率、Delta 为特征，神经网络 Rank IC 0.06，优于决策树的 0.04；改以 Delta 对冲后的 5 日收益为目标，50ETF、300ETF 期权 Rank IC 由 0.038 提升至 0.088，集成模型十分组多空扣成本后夏普 1.09，模型选约的卖方波动率组合在留出期年化多赚 7.8%（t = 3.89）。"),
        ("Fundamental equity selection", "基本面选股",
         "Replicated 20+ sell-side valuation and profitability factors in Julia and Python with investability screens (suspended, ST, illiquid names) and evaluated them via cross-sectional sorts and long–short backtests.",
         "用 Julia 与 Python 复现卖方研报中 20 余个估值与盈利因子，剔除停牌、ST 与流动性不足个股后，以截面分组和多空回测评估选股效果。"),
        ("Research data infrastructure", "研究数据库",
         "Maintained configurable SQL pipelines over 30+ source tables that incrementally updated the firm's A-share research database; extended them into a bitemporal point-in-time database with versioned price adjustments, showing that incrementally maintained forward-adjusted prices create spurious returns of up to 251% (98 checks passed).",
         "维护覆盖 30 余张源表的可配置 SQL 增量更新流程，持续更新公司 A 股研究数据库；并扩展为支持历史时点查询与版本化复权的双时态数据库，证明增量维护的前复权表会产生虚假收益（最大误差 251%），共通过 98 项核验。"),
    ],
}

SRC = ("Source", "数据来源")
DAT = ("Data", "数据")
FRQ = ("Frequency", "频率")
INS = ("Instruments", "品种")
BRD = ("Breadth", "宽度")
PER = ("Period", "区间")

FACTS = {
    ("quantinv", 0): [
        SRC + ("Exchange daily data (SHFE, INE, CZCE); Sina for DCE and GFEX products", "交易所官方日行情（上期所、能源中心、郑商所）；大商所、广期所品种用新浪数据补充"),
        FRQ + ("Daily data; weekly rebalancing (monthly variant tested)", "日频数据；每周调仓（另测月度调仓）"),
        INS + ("71 commodity futures products, 6,043 delivery contracts", "71 个商品期货品种，6,043 个交割合约"),
        BRD + ("29–60 eligible products per day, about 50 on average", "每天 29–60 个合格品种，平均约 50 个"),
        PER + ("Evaluation 2021-01 – 2025-06", "评估期 2021-01 至 2025-06"),
    ],
    ("quantinv", 1): [
        DAT + ("Contract-level daily futures prices for main and sub-main contracts", "主力与次主力合约的逐合约日行情"),
        FRQ + ("Daily", "日频"),
        INS + ("Rebar first, then 8 commodities", "先螺纹钢，后扩展到 8 个商品品种"),
        BRD + ("8 commodity spreads", "8 个品种的价差"),
    ],
    ("quantinv", 2): [
        DAT + ("Daily index and ETF prices adjusted for dividends and share splits; exchange trading calendar cross-checked with a holiday calendar", "指数与 ETF 日行情（处理分红和份额折算）；交易所交易日历与节假日库交叉核对"),
        FRQ + ("Daily; event windows before and after each holiday", "日频；节前、节后的事件窗口"),
        INS + ("CSI 300, SSE Composite, CSI 500, CSI 1000, Wind All A; ETFs 510300, 510500, 512100; IF futures", "沪深300、上证指数、中证500、中证1000、万得全A；ETF 510300、510500、512100；IF 期货"),
        BRD + ("7 holiday types; about 70 holiday events per index, including 11 Spring Festivals", "7 类节日；每个指数约 70 个节日事件，其中春节 11 次"),
        PER + ("2015-01 – 2025-09; size spread trades 2019–2026", "2015-01 至 2025-09；规模价差交易 2019–2026"),
    ],
    ("kaifeng", 0): [
        DAT + ("Market-wide daily statistics (two-market turnover, limit-up and limit-down counts, advancing stocks, consecutive limit-ups) and stock-level order flow", "全市场日度统计（两市成交额、涨跌停家数、上涨家数、连续涨停）以及个股资金流"),
        FRQ + ("Daily; signal at the close, traded the next day", "日频；收盘出信号，次日交易"),
        INS + ("SSE 50, CSI 300, CSI 500, CSI 1000; IF, IH, IC, IM futures", "上证50、沪深300、中证500、中证1000；IF、IH、IC、IM 期货"),
        BRD + ("6 factor families × 5 smoothing windows (20–252 days)", "6 个因子家族 × 5 个平滑窗口（20–252 日）"),
        PER + ("2012-01 – 2025-06", "2012-01 至 2025-06"),
    ],
    ("kaifeng", 1): [
        DAT + ("Contract-level IF, IH, IC, IM daily prices with same-contract returns; stock-level order flow by order size", "IF、IH、IC、IM 逐合约日行情（同一合约计算收益）；按订单大小划分的个股资金流"),
        FRQ + ("Daily; costs of 1.5 bp per side", "日频；单边成本 1.5 bp"),
        INS + ("4 index futures (IM from 2022-07)", "4 个股指期货（IM 自 2022-07 起）"),
        BRD + ("Order flow on 5,367 A-shares: 4 order sizes × active/passive × buy/sell", "资金流覆盖 5,367 只 A 股：4 个档位 × 主动/被动 × 买/卖"),
        PER + ("Design 2013–2021; test 2022-01 – 2025-06", "设计期 2013–2021；检验期 2022-01 至 2025-06"),
    ],
    ("quantroad", 0): [
        SRC + ("SSE option risk indicators; Sina option and ETF prices; CSI total-return indices; government bond yields (via AkShare)", "上交所期权风险指标；新浪期权与 ETF 行情；中证全收益指数；国债收益率（通过 AkShare 获取）"),
        FRQ + ("Daily; 5-day prediction horizon, weekly rebalancing", "日频；预测未来 5 日，每周调仓"),
        INS + ("SSE 50ETF and 300ETF options; underlying ETFs 510050 and 510300", "上交所 50ETF、300ETF 期权；标的 ETF 510050、510300"),
        BRD + ("8,045 option contracts; about 217,000 contract-days, around 76 contracts a day", "8,045 个期权合约；约 21.7 万个合约日，平均每天约 76 个合约"),
        PER + ("2015-02 – 2026-11; validation 2019–2022, held out from 2023", "2015-02 至 2026-11；验证期 2019–2022，2023 年起为留出期"),
    ],
    ("quantroad", 1): [
        INS + ("A-shares after removing suspended, ST and illiquid names", "剔除停牌、ST 与流动性不足后的 A 股"),
        BRD + ("20+ valuation and profitability factors", "20 余个估值与盈利因子"),
        ("Tools", "工具", "Julia, Python", "Julia、Python"),
    ],
    ("quantroad", 2): [
        SRC + ("30+ source tables feeding the firm's A-share research database", "公司 A 股研究数据库的 30 余张源表"),
        DAT + ("Prototype verified on real daily prices of CSI 300, CSI 500 and CSI 1000 ETFs, plus constructed test cases", "原型在沪深300、中证500、中证1000 ETF 的真实日行情和人工构造的测试用例上核验"),
        FRQ + ("Daily", "日频"),
        PER + ("ETF data 2012–2026", "ETF 数据 2012–2026"),
        ("Tools", "工具", "SQL; prototype in SQLite and Python", "SQL；原型用 SQLite 与 Python 实现"),
    ],
}


# ---------------------------------------------------------------------------------------------
# Research-flow maps: one detailed, layer-by-layer map for a single project
#   branches -> ((tag_en, tag_zh), (name_en, name_zh), (question_en, question_zh), color_var, leaves)
#   Public page: no implementation parameters (estimation windows, entry/exit timing, contract
#   selection) and no product-application details.
# ---------------------------------------------------------------------------------------------
FLOWS = {"commodity": COMMODITY_FLOW, "calendar": CALENDAR_FLOW, "holiday": HOLIDAY_FLOW,
         "sentiment": SENTIMENT_FLOW, "orderflow": ORDERFLOW_FLOW}
STORIES = {"quantinv": ["commodity", "calendar", "holiday"], "kaifeng": ["sentiment", "orderflow"]}  # storyline sections shown under the mind map, in order


# ---------------------------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------------------------
ICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' "
        "rx='7' fill='%230e6b68'/%3E%3Cpath d='M6 22 L12 15 L17 19 L26 9' stroke='white' stroke-width='3' fill='none' "
        "stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E")
LANG_JS = ('(function(){var l=null;try{l=localStorage.getItem("site-lang")}catch(e){}if(!l)l=(navigator.language||"")'
           '.toLowerCase().indexOf("zh")===0?"zh":"en";document.documentElement.setAttribute("data-lang",l)})();')


def page(title_en, title_zh, desc, body):
    return f"""<!doctype html>
<html lang="en" data-lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title_en} · Zhouchu Shang</title>
  <meta name="description" content="{desc}">
  <link rel="icon" href="{ICON}">
  <script>{LANG_JS}</script>
  <link rel="stylesheet" href="assets/style.css?v={ASSET_VERSION}">
</head>
<body data-title-en="{title_en}" data-title-zh="{title_zh}">

<header class="nav">
  <div class="wrap">
    <a class="brand" href="index.html">{t("Zhouchu Shang", "商周初")}</a>
    <button class="menu-btn" id="menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav-links">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
    </button>
    <nav class="links" id="nav-links">
      <a href="index.html">{t("Home", "首页")}</a>
      <a href="experience.html" class="active" aria-current="page">{t("Experience", "实习经历")}</a>
      <a href="projects.html">{t("Projects", "项目经历")}</a>
      <a href="live.html">{t("Live Strategies", "实盘策略")}</a>
      <a href="paper.html">{t("Paper Trading", "模拟盘策略")}</a>
    </nav>
    <button class="lang-btn" id="lang-btn" type="button" aria-label="Switch language / 切换语言">{t("中文", "EN")}</button>
  </div>
</header>

<main>
{body}
</main>

<footer>
  <div class="wrap">
    <span>© <span id="year">2026</span> {t("Zhouchu Shang", "商周初")}</span>
    <a href="mailto:zs3700@nyu.edu">zs3700@nyu.edu</a>
  </div>
</footer>

<script src="assets/main.js?v={ASSET_VERSION}"></script>
</body>
</html>
"""


def leaves_html(leaves, pad):
    lis = [f'{pad}  <li><span class="leaf"><span class="k">{t(k_en, k_zh)}</span>{t(en, zh)}</span></li>'
           for k_en, k_zh, en, zh in leaves]
    return f'{pad}<ul class="mm-leaves">\n' + "\n".join(lis) + f"\n{pad}</ul>"


def flow_branches(f, pad):
    """Layer nodes (data, layers 1-5, conclusion) as a nested third level of the mind map."""
    items = []
    for (tag_en, tag_zh), (name_en, name_zh), (q_en, q_zh), color, leaves in f["branches"]:
        items.append(
            f'{pad}  <li class="mm-branch" style="--c: var({color})">\n'
            f'{pad}    <div class="mm-node flow-node"><span class="lyr">{t(tag_en, tag_zh)}</span>'
            f'<span class="nm">{t(name_en, name_zh)}</span><span class="qq">{t(q_en, q_zh)}</span></div>\n'
            + leaves_html(leaves, pad + "    ") + f"\n{pad}  </li>"
        )
    return f'{pad}<ul class="mm-branches mm-sub">\n' + "\n".join(items) + f"\n{pad}</ul>"


def mindmap(x):
    branches = []
    deep = False
    for (name_en, name_zh), color, leaves in x["branches"]:
        if isinstance(leaves, str) and leaves.startswith("FLOW:"):
            deep = True
            inner = flow_branches(FLOWS[leaves[5:]], "          ")
        else:
            inner = leaves_html(leaves, "          ")
        branches.append(
            f'        <li class="mm-branch" style="--c: var({color})">\n'
            f'          <div class="mm-node">{t(name_en, name_zh)}</div>\n'
            + inner + "\n        </li>"
        )
    return f"""      <div class="card mm-card{' mm-deep' if deep else ''}">
        <div class="mm" role="group" aria-label="Mind map">
          <div class="mm-root">
            <div class="co">{t(*x["short"])}</div>
            <div class="meta">{t(x["role"][0], x["role"][1])}<br>{t(*x["when"])}</div>
          </div>
          <ul class="mm-branches">
{chr(10).join(branches)}
          </ul>
        </div>
      </div>"""


def flow_section(f):
    steps = "\n".join(f'          <li><span class="n">{i}</span><span>{t(en, zh)}</span></li>'
                      for i, (en, zh) in enumerate(f["chain"], 1))
    return f"""  <section>
    <div class="wrap">
      <p class="section-title">{t(*f["title"])}</p>
      <p class="flow-lead">{t(*f["lead"])}</p>
      <div class="card flow-card">
        <ol class="flow-chain">
{steps}
        </ol>
      </div>
    </div>
  </section>
"""


def project_card(p, facts=None):
    rows = "\n".join(f'          <dt>{t(k_en, k_zh)}</dt>\n          <dd>{t(en, zh)}</dd>' for k_en, k_zh, en, zh in p["rows"])
    facts_html = ""
    if facts:
        cells = "\n".join(f'          <div class="fact"><div class="fk">{t(k_en, k_zh)}</div><div class="fv">{t(en, zh)}</div></div>'
                          for k_en, k_zh, en, zh in facts)
        facts_html = f"""
        <p class="facts-title">{t("Data at a glance", "数据概览")}</p>
        <div class="facts">
{cells}
        </div>"""
    return f"""      <article class="card proj-detail" style="--c: var({p['color']})">
        <h3>{t(*p["title"])}</h3>{facts_html}
        <dl>
{rows}
        </dl>
      </article>"""


def detail_page(x):
    body = f"""  <header class="page-head">
    <div class="wrap">
      <a class="back-link" href="experience.html">{t("← All experience", "← 返回实习经历")}</a>
      <h1>{t(*x["co"])}</h1>
      <p>{t(f'{x["role"][0]} · {x["place"][0]} · {x["when"][0]} · {x["aum"]}', f'{x["role"][1]} · {x["place"][1]} · {x["when"][1]}')}</p>
      <p class="intro">{t(*x["intro"])}</p>
    </div>
  </header>

  <section>
    <div class="wrap{' wrap-wide' if x['id'] in STORIES else ''}">
      <p class="section-title">{t("Mind map", "思维导图")}</p>
{mindmap(x)}
    </div>
  </section>

{"".join(flow_section(FLOWS[k]) for k in STORIES.get(x["id"], []))}  <section>
    <div class="wrap stack">
      <p class="section-title">{t("Details", "详细说明")}</p>
{chr(10).join(project_card(p, FACTS.get((x["id"], i))) for i, p in enumerate(x["projects"]))}
    </div>
  </section>"""
    return page(x["short"][0], x["short"][1], f"Zhouchu Shang — {x['role'][0]} at {x['co'][0]}: mind map and details.", body)


def overview():
    cards = []
    for x in INTERNSHIPS:
        cards.append(f"""      <a class="card exp-link" href="exp-{x['id']}.html">
        <div class="entry-head">
          <h3>{t(*x["co"])}</h3>
          <span class="when">{t(*x["when"])}</span>
        </div>
        <p class="entry-sub">{t(f'{x["role"][0]}<span class="dot">·</span>{x["place"][0]}<span class="dot">·</span>{x["aum"]}', f'{x["role"][1]}<span class="dot">·</span>{x["place"][1]}')}</p>
        <ul class="did">
{chr(10).join(f'          <li>{t(f"<b>{le}:</b> {en}", f"<b>{lz}：</b>{zh}")}</li>' for le, lz, en, zh in DID.get(x["id"], []))}
        </ul>
        <span class="go-more">{t("Mind map &amp; details — data sources, frequency, instruments, breadth →", "思维导图与详细说明（含数据来源、频率、品种、宽度）→")}</span>
      </a>""")
    body = f"""  <header class="page-head">
    <div class="wrap">
      <h1>{t("Experience", "实习经历")}</h1>
      <p>{t("Three quantitative fund internships. Open each one for a mind map of the work and a detailed write-up of every project.",
            "三段量化私募实习。点开每一段，可以看到工作内容的思维导图和每个项目的详细说明。")}</p>
    </div>
  </header>

  <section>
    <div class="wrap stack">
{chr(10).join(cards)}
    </div>
  </section>"""
    return page("Experience", "实习经历", "Zhouchu Shang — quantitative research internships at QuantInv, Kaifeng and QuantRoad.", body)


if __name__ == "__main__":
    (SITE / "experience.html").write_text(overview(), encoding="utf-8")
    for x in INTERNSHIPS:
        (SITE / f"exp-{x['id']}.html").write_text(detail_page(x), encoding="utf-8")
    print("wrote experience.html and", ", ".join(f"exp-{x['id']}.html" for x in INTERNSHIPS))
