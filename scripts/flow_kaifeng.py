"""Research-flow maps for the Kaifeng internship: A-share sentiment timing and order flow (nested into the mind map by build_experience).

Public page: shows the research path layer by layer, at most three one-line leaves per layer.
Deliberately left out: look-back windows, standardisation and mapping rules, combination weights, volatility target,
position caps, cost settings, product thresholds and per-strategy performance figures.
"""

SENTIMENT_FLOW = {
    "title": ("A-share sentiment timing: the storyline", "A 股情绪择时：研究主线"),
    "lead": ("Each layer of the mind map answers the question the previous one left open — from a market mood to a futures position that has to survive data it has never seen. Exact parameters are left out on purpose.",
             "思维导图里的每一层，都在回答上一层留下的问题：从市场情绪，走到一个必须经得起未见数据检验的期货仓位。具体参数有意不公开。"),
    "chain": [
        ("Retail-heavy A-share trading pushes prices away and back. But one indicator can mean continuation or exhaustion — so which direction is right?",
         "A 股散户成交占比高，情绪会推动价格偏离再修正。但同一个指标既可以解释成延续，也可以解释成透支——方向该怎么定？"),
        ("Six sentiment families built from market-wide data, rebuilt from stock-level records and checked against official series.",
         "用全市场数据构建六个情绪因子家族，并用个股数据重建、和官方序列逐项核对。"),
        ("Directions fixed by economic logic before any test; every family averaged across look-back windows instead of picking the best one.",
         "在任何检验之前按经济逻辑定方向；每个家族在多个窗口上取平均，不挑最好的窗口。"),
        ("Turned into volatility-targeted timing positions on IF, IH, IC and IM, with costs and same-contract futures returns.",
         "做成 IF、IH、IC、IM 上按目标波动缩放的择时仓位，扣成本，并只用同一合约计算期货收益。"),
        ("Judged on an untouched 2022–2025 test period: limit-up activity was the family that held up in both periods.",
         "在从未使用过的 2022–2025 年检验期上评判：涨跌停家族是两个时期都站得住的信号。"),
    ],
    "branches": [
        (("Foundation", "基础"), ("Data and logic", "数据与逻辑"), ("Why should sentiment predict?", "情绪为什么能预测？"), "--l0", [
            ("Data", "数据", "Turnover, breadth, limit-up/down, streaks, order flow; IF/IH/IC/IM contracts", "成交额、市场宽度、涨跌停、连板、资金流；IF/IH/IC/IM 逐合约行情"),
            ("Logic", "逻辑", "Continuation (wealth effect) vs. exhaustion (buying used up)", "情绪延续（赚钱效应）与情绪透支（买盘用尽）"),
            ("Checks", "核对", "Rebuilt turnover matches official data (correlation 1.000 / 0.9996)", "重建成交额与官方数据一致（相关系数 1.000 / 0.9996）"),
        ]),
        (("Layer 1", "第一层"), ("Factor construction", "因子构建"), ("How does a mood become a signal?", "情绪怎样变成信号？"), "--l1", [
            ("Families", "家族", "Trading heat, style, limit-up/down, breadth, streak height, order flow", "交易热度、风格、涨跌停、市场宽度、连板高度、资金流"),
            ("Direction", "方向", "Set by economic logic before looking at returns", "看收益之前按经济逻辑确定"),
            ("Windows", "窗口", "Averaged across look-backs, never picked from a heatmap", "多个窗口取平均，不从热力图里挑"),
        ]),
        (("Layer 2", "第二层"), ("Timing rules", "择时规则"), ("Can it be traded?", "能不能交易？"), "--l2", [
            ("Markets", "标的", "Long/short timing on IF, IH, IC and IM", "IF、IH、IC、IM 多空择时"),
            ("Sizing", "仓位", "Volatility-targeted; signal at the close, trade the next session", "按目标波动缩放；收盘出信号，下一交易时段执行"),
            ("Costs", "成本", "Fees and roll costs; returns inside each contract", "计手续费和换月成本；收益在单个合约内计算"),
        ]),
        (("Layer 3", "第三层"), ("Out-of-sample test", "样本外检验"), ("Does it hold on unseen data?", "在没见过的数据上还成立吗？"), "--l3", [
            ("Split", "划分", "Design 2013–2021; 2022–2025H1 left untouched", "设计期 2013–2021；2022–2025H1 不参与设计"),
            ("Rules", "规则", "Combination method and product criteria written down in advance", "组合方法和产品标准事先写好"),
            ("Regimes", "行情", "2024 small-cap sell-off and policy rally examined separately", "单独检查 2024 年小盘暴跌和政策急涨"),
        ]),
        (("Conclusion", "结论"), ("What holds up", "最终结论"), ("What is left?", "最后留下了什么？"), "--l6", [
            ("Robust", "稳健", "Limit-up activity: positive in both the design and the test period", "涨跌停家族：设计期和检验期都为正"),
            ("Use", "用途", "A small input to a diversified, volatility-targeted futures portfolio", "作为多元化、按目标波动管理的期货组合中的小权重输入"),
            ("Lesson", "经验", "Fix direction and criteria first; heatmaps check robustness, not pick settings", "先定方向和标准；热力图用来查稳健性，不用来挑参数"),
        ]),
    ],
}

ORDERFLOW_FLOW = {
    "title": ("Order flow: the storyline", "大小单资金流：研究主线"),
    "lead": ("Each layer of the mind map answers the question the previous one left open — from who is trading to why order size says less than it used to. Exact parameters are left out on purpose.",
             "思维导图里的每一层，都在回答上一层留下的问题：从“谁在交易”，走到“为什么订单大小越来越说明不了问题”。具体参数有意不公开。"),
    "chain": [
        ("Order flow is zero-sum: every aggressive buy meets a passive sell. So the real question is who is better informed — large orders as institutions, small orders as retail?",
         "资金流是零和的：每一笔主动买入都对应一笔被动卖出。所以真正的问题是谁更懂行——大单代表机构、小单代表散户吗？"),
        ("Order-size flows of 5,367 stocks aggregated to index constituents, with checks that buying and selling balance.",
         "把 5,367 只股票的大小单资金流汇总到指数成分股，并核对买卖两边是否平衡。"),
        ("Four hypotheses written from the literature before testing; the mechanical same-day price effect removed using past data only.",
         "检验前根据文献写好四个假设；只用历史数据剔除当天涨跌带来的机械影响。"),
        ("Tested pooled across IF, IC and IM with dependence-robust standard errors and multiple-testing correction, on a design and an untouched test period.",
         "在 IF、IC、IM 上合并检验，用考虑相关性的标准误和多重检验校正，分设计期和未使用过的检验期。"),
        ("What carries information is urgency — aggressive versus passive — not order size, as algorithmic splitting makes institutions look small.",
         "有信息量的是“急不急”——主动还是被动——而不是订单大小：算法拆单让机构看起来像小单。"),
    ],
    "branches": [
        (("Foundation", "基础"), ("Data and hypotheses", "数据与假设"), ("Who is better informed?", "谁更懂行？"), "--l0", [
            ("Data", "数据", "5,367 stocks; size buckets × aggressive/passive × buy/sell", "5,367 只股票；分档 × 主动/被动 × 买/卖"),
            ("Checks", "核对", "Passive selling equals aggressive buying after aggregation", "汇总后被动卖出等于主动买入"),
            ("Hypotheses", "假设", "Large aggressive buying informed; small chasing; passive earns reversal", "大单主动买入有信息；小单追涨；被动挂单赚反转"),
        ]),
        (("Layer 1", "第一层"), ("Signal construction", "信号构建"), ("How to isolate the information?", "怎样分离出信息？"), "--l1", [
            ("Aggregation", "汇总", "Stock flows summed to CSI 300, 500 and 1000 constituents", "个股资金流按沪深 300、中证 500、中证 1000 成分股汇总"),
            ("Cleaning", "清洗", "Same-day and recent price moves regressed out, past data only", "剔除当天和近期涨跌的影响，只用历史数据"),
            ("Scale", "口径", "Flows measured relative to turnover, then standardised", "资金流按成交额归一化后标准化"),
        ]),
        (("Layer 2", "第二层"), ("Predictive tests", "预测检验"), ("Do flows predict index futures?", "资金流能预测股指期货吗？"), "--l2", [
            ("Panel", "面板", "Pooled IF, IC, IM; Driscoll–Kraay standard errors", "合并 IF、IC、IM；Driscoll–Kraay 标准误"),
            ("Correction", "校正", "Holm across the four pre-registered hypotheses", "对事先写好的四个假设做 Holm 校正"),
            ("Trading", "交易", "Flow, trend and carry sleeves combined with costs", "资金流、趋势、carry 三个子策略合并，扣成本"),
        ]),
        (("Layer 3", "第三层"), ("Structural diagnosis", "结构诊断"), ("Why does order size say less?", "订单大小为什么说明不了问题？"), "--l3", [
            ("Pattern", "规律", "Aggressive positive, passive negative — in every size bucket", "主动为正、被动为负，各档都一样"),
            ("Shift", "变化", "Large-order share of aggressive buying ~55% → ~43%", "大单在主动买入中的占比约 55% → 约 43%"),
            ("Cause", "原因", "Algorithmic order splitting makes institutions look small", "算法拆单让机构看起来像小单"),
        ]),
        (("Conclusion", "结论"), ("What holds up", "最终结论"), ("What is left?", "最后留下了什么？"), "--l6", [
            ("Signal", "信号", "Urgency to trade matters, not who trades", "重要的是急着成交的一方，而不是谁在交易"),
            ("Direction", "方向", "Aggressive buying continues rather than reverses", "主动买入之后是延续，而不是回吐"),
            ("Next", "下一步", "Account-level or intraday data to recover investor type", "用账户层面或日内数据还原投资者类型"),
        ]),
    ],
}
