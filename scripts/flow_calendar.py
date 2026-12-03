"""Research-flow map for the QuantInv calendar-spread project (nested into the mind map by build_experience).

Public page: shows the research path layer by layer, at most three one-line leaves per layer.
Deliberately left out: entry/exit/stop thresholds, state-space noise settings, pair-selection rules, holding limits,
the cost model, the dividend-estimation method, and any premium size or futures-substitution rule.
"""

FLOW = {
    "title": ("Calendar-spread arbitrage: the storyline", "跨期套利：研究主线"),
    "lead": ("Each layer of the mind map answers the question the previous one left open — from a statistical spread to the economics that decides whether a deviation comes back. Exact parameters are left out on purpose.",
             "思维导图里的每一层，都在回答上一层留下的问题：从一条统计意义上的价差，走到决定偏离能否回来的经济结构。具体参数有意不公开。"),
    "chain": [
        ("Cost of carry says a far-month premium is capped but a near-month premium is not — so how should a spread's fair level be defined?",
         "持有成本理论说远月升水有上限、近月升水没有。那么价差的合理水平应该怎么定义？"),
        ("Rebar first: test stationarity and seasonality, then let the fair level drift with a Kalman-filtered time-varying mean.",
         "先从螺纹钢开始：检验平稳性和季节性，再用卡尔曼滤波估计可以漂移的时变均值。"),
        ("Scaled to 8 commodities with risk-balanced sizing: Sharpe 0.86, 0.76 after fees.",
         "按风险均衡扩展到 8 个品种：夏普 0.86，扣手续费后 0.76。"),
        ("Diagnosis by economic anchor: reversion pays where the anchor is moderate and deviations are temporary.",
         "按经济锚诊断：锚强度适中、偏离是临时性的品种，回归才有利润。"),
        ("Pricing the anchor explicitly in index futures showed that part of the discount is a persistent hedging-pressure premium, not a deviation that reverts.",
         "在股指期货上直接算出公允价差，发现贴水里有一部分是持续的对冲压力溢价，而不是会回归的偏离。"),
    ],
    "branches": [
        (("Foundation", "基础"), ("Data and economics", "数据与经济逻辑"), ("Why should spreads revert?", "价差为什么会回归？"), "--l0", [
            ("Data", "数据", "Contract-level prices; pairs chosen from the previous day's information", "逐合约行情；主力、次主力只用前一天的信息确定"),
            ("Carry", "持有成本", "Far premium capped by full carry; near premium uncapped", "远月升水受满持有成本约束，近月升水没有上限"),
            ("Direction", "方向", "Long- and short-carry trades judged separately", "正套、反套分开评估"),
        ]),
        (("Layer 1", "第一层"), ("Rebar: model and signal", "螺纹钢：模型与信号"), ("How to track a moving mean?", "怎样跟踪会移动的均值？"), "--l1", [
            ("Tests", "检验", "ADF and seasonality: the centre moves with fundamentals and policy", "ADF 与季节性：价差中枢随基本面和政策移动"),
            ("Model", "模型", "Kalman filter for a time-varying mean", "卡尔曼滤波估计时变均值"),
            ("Signal", "信号", "Z-scores from one-step-ahead errors — no look-ahead", "用一步预测误差构造 Z-score，不偷看未来"),
        ]),
        (("Layer 2", "第二层"), ("Portfolio", "多品种组合"), ("Does it generalise?", "能推广到多个品种吗？"), "--l2", [
            ("Scope", "范围", "8 products: ferrous, base metals, chemicals", "8 个品种：黑色、有色、化工"),
            ("Sizing", "配权", "Risk-balanced; spread P&Ls nearly uncorrelated", "风险均衡；品种之间盈亏几乎不相关"),
            ("Result", "结果", "Sharpe 0.86, 0.76 after fees", "夏普 0.86，扣手续费后 0.76"),
        ]),
        (("Layer 3", "第三层"), ("Diagnosis and fair value", "诊断与公允价差"), ("Where does it work, and why?", "在哪里有效？为什么？"), "--l3", [
            ("Anchor", "经济锚", "Rebar too weak, gold too strong, copper/aluminum in between", "螺纹锚太弱，黄金锚过强，铜铝居中"),
            ("Regimes", "市场状态", "Pays in temporary squeezes that revert, not in one-way shocks", "临时挤压后回落时赚钱，单向冲击时不赚"),
            ("Fair value", "公允价差", "Index futures: part of the discount is hedging pressure, not mispricing", "股指期货：贴水里有一部分是对冲压力，不是定价错误"),
        ]),
        (("Conclusion", "结论"), ("What holds up", "最终结论"), ("What is left?", "最后留下了什么？"), "--l6", [
            ("Fair level", "合理水平", "Judge a spread against carry and inventories, not only its history", "价差要对照持有成本和库存来判断，而不只是历史均值"),
            ("Source", "来源", "What pays has an economic source — often a risk premium", "能赚钱的都有经济来源，常常是风险溢价"),
            ("Execution", "执行", "Two legs in, two out: a few ticks of slippage decide the trade", "开平各两腿，几跳滑点就决定盈亏"),
        ]),
    ],
}
