"""Research-flow map for the QuantInv commodity cross-sectional factor project (nested into the mind map by build_experience).

Public page: shows the research path layer by layer, at most three one-line leaves per layer.
Deliberately left out: estimation windows, universe thresholds, combination-model settings, covariance shrinkage,
exposure-cap values and the cost model.
"""

FLOW = {
    "title": ("Commodity cross-sectional factors: the storyline", "商品期货截面因子：研究主线"),
    "lead": ("Each layer of the mind map answers the question the previous one left open. Exact parameters are left out on purpose.",
             "思维导图里的每一层，都在回答上一层留下的问题。具体参数有意不公开。"),
    "chain": [
        ("Overseas, skewness, momentum and carry are priced across commodities. Does that hold in China — and is skewness a signal of its own?",
         "海外文献里，偏度、动量、期限结构在商品截面上都有效。中国是否成立？偏度是不是一个独立的信号？"),
        ("First make the data unable to cheat: returns inside each contract, and a universe rebuilt from what was known each day.",
         "先让数据“不会作弊”：收益在单个合约内部计算，品种池每天只用当时已知的信息重建。"),
        ("Give every factor an economic story, then the same tests: rank IC, overlap-robust t-statistics, multiple-testing correction.",
         "每个因子先有经济逻辑，再接受同样的检验：Rank IC、考虑重叠的 t 值、多重检验校正。"),
        ("Check skewness against the other factors, then trade it in a market-neutral, whole-contract account after costs.",
         "检验偏度在控制其他因子后是否仍然有效，再放进市场中性、整数手数、扣成本的账户里交易。"),
        ("Stress tests found the biggest lever: matching rebalancing to the signal's horizon lifted net Sharpe from 0.54 to 0.72.",
         "压力测试找到了最大的改进：让调仓频率匹配信号的时间尺度，扣成本夏普由 0.54 升至 0.72。"),
    ],
    "branches": [
        (("Foundation", "基础"), ("Data and hypotheses", "数据与假设"), ("Can the backtest cheat? Why should it work?", "回测会不会“作弊”？为什么应该有效？"), "--l0", [
            ("Data", "数据", "71 products, ~1.3M contract-days; returns inside each contract", "71 个品种，约 130 万条合约日；收益在单个合约内计算"),
            ("Universe", "品种池", "Rebuilt daily from what was known then; ~50 products a day", "每天只用当时信息重建，约 50 个品种"),
            ("Hypotheses", "假设", "Skewness (lottery demand, hedging pressure) vs. momentum, reversal, term structure", "偏度（彩票偏好、套保压力），对照动量、反转、期限结构"),
        ]),
        (("Layer 1", "第一层"), ("Signal tests", "信号检验"), ("Does skewness predict, on its own?", "偏度能预测吗？是独立的吗？"), "--l1", [
            ("Metric", "指标", "Daily rank IC, overlap-robust t-statistics, Holm correction", "每日 Rank IC、考虑重叠的 t 值、Holm 校正"),
            ("Independence", "独立性", "Fama–MacBeth and residual IC against the other factors", "Fama–MacBeth 与残差 IC，控制其他因子"),
            ("Split", "划分", "2021 – 2025H1 left untouched while designing", "设计阶段不碰 2021 – 2025H1 评估期"),
        ]),
        (("Layer 2", "第二层"), ("Tradable portfolio", "可交易组合"), ("Can it be traded?", "能不能真的交易？"), "--l2", [
            ("Structure", "结构", "Market-neutral long–short, risk-balanced, volatility-targeted", "多空中性、风险均衡、按目标波动缩放"),
            ("Limits", "约束", "Caps on gross, product, sector and margin exposure", "限制总敞口、单品种、板块和保证金"),
            ("Account", "账户", "Whole contracts, roll costs on both legs, volume caps", "整数手数，换月两腿计成本，受成交量约束"),
        ]),
        (("Layer 3", "第三层"), ("Robustness", "稳健性"), ("What could break it?", "什么会让它失效？"), "--l3", [
            ("Horizon", "时间尺度", "IC rises as the horizon nears the signal's own time scale", "预测期接近信号的时间尺度时，IC 上升"),
            ("Rebalance", "调仓日", "Monthly: positive on all 4 staggered start days, average 0.72", "月度调仓在 4 个错开的调仓日都为正，平均 0.72"),
            ("Regimes", "时代", "Checked year by year and around the 2021 policy interventions", "逐年检验，并检查 2021 年政策干预前后"),
        ]),
        (("Conclusion", "结论"), ("What holds up", "最终结论"), ("What is left?", "最后留下了什么？"), "--l6", [
            ("Result", "结果", "Skewness strongest: IC 0.028, net Sharpe 0.54 → 0.72 monthly", "负偏度最强：IC 0.028，夏普 0.54 → 月度 0.72"),
            ("Lesson", "经验", "Match rebalancing to the signal's horizon; report several rebalance dates", "调仓频率匹配信号尺度；比较时报告多个调仓日"),
            ("Use", "用途", "A cross-sectional diversifier next to time-series trend", "作为时间序列趋势旁的截面分散化补充"),
        ]),
    ],
}
