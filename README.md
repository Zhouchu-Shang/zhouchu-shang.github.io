# 个人网站

纯静态网页（HTML + CSS + JS），不需要构建工具，发布到 GitHub Pages 后地址为 https://zhouchu-shang.github.io 。

## 文件
| 路径 | 内容 |
|---|---|
| `index.html` | 首页：简介、照片、教育背景（含校徽）、专业技能 |
| `experience.html` | 实习经历总览（三张链接卡片）——**由脚本生成** |
| `exp-quantinv.html`、`exp-kaifeng.html`、`exp-quantroad.html` | 各段实习：思维导图 + 详细说明——**由脚本生成** |
| `projects.html` | 项目经历 |
| `live.html` | 实盘策略：本人真实交易收益与基准、本月与上月实盘持仓 |
| `paper.html` | 模拟盘策略（净值图） |
| `assets/style.css` | 样式（含深色模式、手机适配、思维导图） |
| `assets/main.js` | 中英文切换、手机菜单、模拟盘统计与净值图 |
| `assets/live.js` | 实盘页收益曲线、换手及本月与上月持仓表 |
| `assets/img/` | 头像、校徽 |
| `data/nav.js` | 模拟盘净值，由脚本自动生成，不要手改 |
| `scripts/build_experience.py` | 生成实习相关页面；思维导图和详细说明都写在这个脚本的 `INTERNSHIPS` 里 |
| `scripts/update_nav.py` | 从 `Quantitative_Research/multi_asset_trend/papertrade/state/nav.csv` 导出净值 |

每段文字都有中英两份（`class="en"` / `class="zh"`）。导航栏在每个页面里各写了一份：增删栏目时要改 `index.html`、`projects.html`、`live.html`、`paper.html` 和 `scripts/build_experience.py`，然后重新生成。

## 本地预览
```bash
python3 -m http.server 8765 --directory ~/Desktop/Claude/zhouchu-shang.github.io
```
然后在浏览器打开 http://localhost:8765 。

## 修改实习经历
```bash
cd ~/Desktop/Claude/zhouchu-shang.github.io && python3 scripts/build_experience.py
```
思维导图和详细说明都在 `scripts/build_experience.py` 的 `INTERNSHIPS` 里（中英文并列），改完运行上面的命令。

## 更新模拟盘净值
```bash
cd ~/Desktop/Claude/zhouchu-shang.github.io && ../Quantitative_Research/sentiment_beta/.venv/bin/python scripts/update_nav.py && git add data/nav.js && git commit -m "Update NAV" && git push
```
只导出净值和统计指标，不导出持仓、信号。

## 改样式后
改了 `assets/style.css` 或 `assets/main.js` 后，把所有页面里 `?v=` 后面的版本号改成新值，访客浏览器才会加载新文件。

## 内容规则
- 简历内容分布在各页面里，中英文要同时改。
- 实习页面不区分实习期间与之后的延伸研究，合在一起写（用户 2026-12-01 决定）。

## 实盘页维护口径

- 本人已确认：`live.html` 展示个人真实交易记录，实盘开始日期为 2025-01-16。
- 中英文收益标题、统计、图例、提示框、换手记录及本月/上月持仓统一使用实盘表述。
- 页面文案固定在 `live.html` 和 `assets/live.js`；数据导出的内部 `kind` 标记不控制文案，更新数据时不得恢复旧的回测或模型账户分支。
- 更正文案时不改动收益、持仓和交易数值。`paper.html` 是独立的模拟盘页面。
