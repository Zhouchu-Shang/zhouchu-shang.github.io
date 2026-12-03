"""Research-flow map for the QuantInv holiday-effect project (nested into the mind map by build_experience).

Public page: shows the research path layer by layer, at most three one-line leaves per layer.
Deliberately left out: estimation windows, entry/exit timing, futures contract selection, placebo design,
and any product application (e.g. index or ETF enhancement).
"""

FLOW = {
    "title": ("Holiday effects: the storyline", "节假日效应：研究主线"),
    "lead": ("Each layer of the mind map answers the question the previous one left open — from a broad calendar anomaly down to one tradable, market-neutral spread.",
             "思维导图里的每一层，都在回答上一层留下的问题：从一个宽泛的日历异象，一路收窄到一个可交易的市场中性价差。"),
    "chain": [
        ("Is there a holiday effect at all? Pooled across seven holidays it is modest and uneven.",
         "节日效应存在吗？七类节日合并后幅度不大，而且节日之间差别很大。"),
        ("A model with calendar and risk controls points to one place: the Spring Festival, in small and mid caps.",
         "加入日历和风险控制的模型指向同一处：春节前后的中小盘。"),
        ("Traded with real ETFs after costs, the calendar strategy works, and GARCH sizing halves the drawdown.",
         "用真实 ETF 扣成本交易，日历策略可行；GARCH 控仓把回撤减半。"),
        ("Do longer closures earn more? Hong Kong and Taiwan show it is not a general closure premium.",
         "休市越长收益越高吗？港股、台股的检验说明这不是普遍的休市补偿。"),
        ("Stripping out market direction leaves a robust Spring Festival size spread: 10 of 11 years positive, 8 of 8 trades profitable.",
         "剥离市场方向后，剩下一个稳健的春节规模价差：11 年中 10 年为正，8 次交易全部盈利。"),
    ],
    "branches": [
        (("Foundation", "基础"), ("Data and events", "数据与事件"), ("Can every number be trusted?", "每个数字都可信吗？"), "--l0", [
            ("Prices", "行情", "Index, ETF and contract-level futures data; dividends and splits adjusted by hand", "指数、ETF、逐合约期货日线；自行处理分红与折算"),
            ("Events", "事件", "7 holiday types, ~70 events per index, 11 Spring Festivals", "7 类节日，每个指数约 70 次，春节 11 次"),
            ("Windows", "窗口", "Fixed before looking at any returns", "在看收益之前就固定"),
        ]),
        (("Layer 1", "第一层"), ("Where is the effect?", "效应在哪里"), ("Does it survive controls?", "控制日历和风险后还在吗？"), "--l1", [
            ("Event study", "事件研究", "About +0.6–0.7% per trade vs. ordinary days, very uneven across holidays", "相对普通交易日每次约 +0.6%–0.7%，节日之间差别很大"),
            ("Model", "模型", "ARMA-GARCH and GARCH-M with calendar controls", "ARMA-GARCH 与 GARCH-M，控制星期和月末效应"),
            ("Finding", "发现", "Strongest in small caps, after the Spring Festival reopening", "小盘最强，集中在春节复市之后"),
        ]),
        (("Layer 2", "第二层"), ("Tradable backtest", "可交易回测"), ("Can it be traded?", "扣成本后能交易吗？"), "--l2", [
            ("Spring Festival", "春节", "CSI 500 ETF: 4.2% net per trade, 11 trades, 82% wins", "中证500 ETF：每次净赚 4.2%，11 次，胜率 82%"),
            ("Efficiency", "效率", "Invested ~25% of the time; Sharpe ~2× random timing", "约四分之一时间持仓，夏普约为随机择时的两倍"),
            ("Risk", "风控", "GARCH sizing: max drawdown ~20% → ~10%", "GARCH 控仓：最大回撤约 20% → 10%"),
        ]),
        (("Layer 3", "第三层"), ("Beyond market direction", "剥离市场方向"), ("Is it a closure premium, or a size effect?", "是休市补偿，还是规模效应？"), "--l3", [
            ("Long closures", "长假", "Hong Kong and Taiwan show no general closure premium", "港股、台股检验：不是普遍的休市补偿"),
            ("Size spread", "规模价差", "Long CSI 1000 / short β × CSI 300: 10 of 11 years positive, 3.4% average", "多中证1000、空 β 倍沪深300：11 年 10 年为正，平均 3.4%"),
            ("Trades", "交易", "ETF long, IF short: 8 of 8 profitable after costs (2019–2026)", "ETF 多头加 IF 空头：2019–2026 年 8 次全部盈利"),
        ]),
        (("Conclusion", "结论"), ("What holds up", "最终结论"), ("What is left?", "最后留下了什么？"), "--l6", [
            ("Effect", "效应", "The post-Spring-Festival premium of small over large caps", "春节后小盘相对大盘的超额最稳健"),
            ("Next", "下一步", "Rules frozen; forward test from the 2027 Spring Festival", "规则已冻结，2027 年春节起做前瞻检验"),
        ]),
    ],
}
