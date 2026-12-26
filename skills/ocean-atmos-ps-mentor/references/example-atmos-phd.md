# 完整案例：大气化学，美国委员会制博士

**人物、数据、学校、课题组和论文全部是虚构的。** 只示范每一步做到什么深度、怎么和学生说话，不要用到真实学生身上。

这个案例和海洋那个的区别：学生还是本科生，没有论文，觉得自己没亮点；申请的是委员会制项目，要写两页的 Statement of Purpose，讲问题和潜力。

## 0 学生发来的东西

> 我大四大气科学，GPA 3.7/4.0，排名 8/95，托福 104。毕业论文用 WRF-Chem 做长三角臭氧。暑假在市气象局实习过六周。想申请美国大气化学的博士，看中 Northgate 大学的两位老师。没有论文，感觉没什么亮点。

旧稿开头：

> With the rapid development of China's economy, air pollution has become more and more serious. I am passionate about atmospheric chemistry. In my graduation design, I used the WRF-Chem model to simulate ozone and the results were good. I also participated in an internship in the weather bureau, which broadened my horizons.

## 1 放一次探空

> "结果很好"这四个字先拿走。我们给毕业论文放一次探空，从地面一层层往上问。四个问题：
>
> 1. 那么多监测站里，有没有哪个站好得可疑？你看过它的 NO2 和边界层吗？
> 2. 其他站差多少？你试过哪些解释，一次改几个？
> 3. WRF-Chem 的配置是谁给的，你改了什么？跑崩过吗？
> 4. 在气象局那六周，有没有什么是你自己发现的？

学生回：

> 有一个站午后臭氧只差 2 ppb，我本来想把它放在论文最前面。后来画了 NO2，发现低了 40%，边界层又比探空高了 300 米，两个错刚好抵消了。当时挺丧的，就把那张图挪到附录了。气象局那边就是核对强对流预警，47 次里有 9 次误报都在同一个山脚，后来雷达工程师说是地物杂波。

闻教授回：

> 把附录里那张图拿回来，它是你整份申请的开头。
>
> 多数人看到模式对上了就停手。你多画了一张图，发现它对得不应该。这正是做大气化学的人最需要的习惯，"没什么亮点"这话收回去。
>
> 气象局那段也一样。一次误报是偶然，九次都在一个山脚就不是了。你先看出规律，再去问为什么。
>
> 两段经历其实在讲同一件事：结果对了，原因可能是错的。主线有了。

## 2 查招法和规则

**怎么招人**：美国委员会制。委员会录取，但要有一位老师肯带、有钱带。所以现在先做的不是写文书，是给老师发邮件（见第 5 节）。

**AI 规定**：Northgate 大学研究生院和系里的页面都查过，没有限制 AI 的规定，记为绿灯，附核查日期。提醒学生提交前再看一遍网申声明。

## 3 事实表

| 编号 | 事实 | 从哪来 | 旗标 | 能公开吗 |
|---|---|---|---|---|
| F1 | 毕业论文：2025 年 7 月长三角一次 9 天臭氧过程，WRF-Chem，3 km 格距，和 31 个监测站对比 | 论文 | 1 | 可以 |
| F2 | 基准试验的午后峰值平均偏低 18 ppb | 论文 | 1 | 可以 |
| F3 | 有一个站只差 2 ppb，但 NO2 低 40%，边界层比探空高约 300 m，误差互相抵消 | 论文附录 | 1 | 可以 |
| F4 | 配置来自研究生师姐；本人一次改一处，跑了 11 组；第一组在第三天崩溃，缩短时间步长后稳定 | 论文，口述 | 1 | 可以 |
| F5 | 换边界层方案，峰值变化不到 3 ppb；在文献给出的不确定范围内调高人为源 VOC，补上约一半差距 | 论文 | 1 | 可以 |
| F6 | 写了评估脚本，每组试验同时比较臭氧、NO2、CO、PM2.5 和边界层高度；组里另外 3 人在用 | 代码仓库 | 1 | 可以 |
| F7 | 市气象局实习 6 周，跟过夜班；核对 47 次强对流预警和地面大风、冰雹记录；9 次误报都在同一处山脚，雷达工程师确认是地物杂波；写了一页说明，台里在那片区域加了人工复核 | 实习报告，口述 | 1 | 单位同意 |
| F8 | 大气化学 94，天气学 91；没做过外场或实验室测量 | 成绩单，口述 | 1 | 可以 |
| F9 | GPA 3.7/4.0，排名 8/95，托福 104 | 成绩单 | 1 | 可以 |
| F10 | 以后想做空气质量部门用得上的排放估计 | 口述 | 1 | 可以 |

| 编号 | 内容 | 年份 | 链接 | 旗标 |
|---|---|---|---|---|
| G1 | Okafor 组论文：用静止卫星的甲醛资料逐周约束城市 VOC 排放（虚构） | 2025 | （虚构） | 1 |
| G2 | Hale 组项目：用移动实验室和通量塔在城市测 VOC，做到 2029 年（虚构） | 2026 | （虚构） | 1 |
| G3 | 系里第一年有仪器课和一周外场（虚构） | 2026 | （虚构） | 1 |
| G4 | Okafor 回信：2027 年秋季打算招一名学生，经费来自卫星项目（虚构） | 2026 | 邮件 | 1 |

F7 原来的旗标是 2，因为学生只记得"大概八九次"。请他翻了实习报告，确认是 9 次，才改成 1。

## 4 优势和匹配

最强的一点：能看出"对的结果、错的原因"，并且会一次只改一个因素去查。会上那句话：

> He found that his best-looking result was two errors cancelling out, and built a check so it can't happen again. That is exactly the mindset we need for the emissions work.

匹配（委员会制权重）：

| 课题组 | 匹配分 | 建议 | 有来有往 |
|---|---|---|---|
| Northgate 大学：Okafor 组为主，Hale 组为辅（虚构） | 82 | A 强耦合，重点投 | 他带去多物种评估流程和 WRF-Chem 试验经验；组里教他卫星反演和外场 VOC 测量 |

讲给学生听：

> 重点投。Okafor 组用卫星约束排放，你的论文正好卡在"模式改到头也说不清是哪个源错了"。Hale 组在地面测 VOC，那是你缺的独立证据。两位一起写，关系很自然。
>
> 你没有做过测量，这一点直接说，再说系里的仪器课和外场周就是你要补的地方。

## 5 先问老师招不招，再写文书

> 在美国，没有老师肯带，文书写得再好也容易落空。这封邮件今天就发，问清两件事：明年招不招人，有没有经费。

邮件约 140 词，每个事实都在事实表里：

> Subject: Prospective PhD applicant, fall 2027: ozone and VOC emissions
>
> Dear Prof. Okafor,
>
> I am a final-year atmospheric science student. My thesis simulates a nine-day ozone episode in the Yangtze River Delta with WRF-Chem, and the model underestimates the afternoon peak by 18 ppb on average across 31 stations. Changing the boundary-layer scheme moved the peak by less than 3 ppb. Raising VOC emissions within their published uncertainty closed about half of the gap. I could show that the inventory was the likely problem, but not which sources were wrong.
>
> Your 2025 paper constrained urban VOC emissions with satellite formaldehyde data. Would the approach still work in a city where the boundary layer is also uncertain?
>
> I plan to apply to Northgate for fall 2027. Do you expect to take a new student, and is there funding for this work? My CV is attached, and I can send the thesis.
>
> Best regards,

两天后老师回信：明年秋天打算招一名学生，经费来自卫星项目，欢迎申请（虚构）。记进表里，编号 G4，旗标 1。再替他算一遍四笔账：

| 账 | 有没有答案 |
|---|---|
| 钱 | 有一个名额，项目出钱（G4） |
| 上手 | 评估脚本和 11 组试验，进组第一个月就能用（F4、F6） |
| 合不合 | 他留下的问题，正是这个组在做的（F5、G1） |
| 靠不靠得住 | 他自己说出最好看的结果是两个错抵消（F3） |

四笔都有答案，才开始写文书。网申里"想跟的老师"填 Okafor，文书里只写共同的问题，不写"老师已经同意带我"。

## 6 主线

1. 问题：怎样知道空气质量模式是因为对的原因而对
2. 证据：最好的那个站（招牌）；分开检验两个解释；气象局的误报（辅助）
3. 未解：清单错了，但不知道是哪个源
4. 去处：卫星约束排放，加上地面通量做独立检验
5. 会上那句话：见上

## 7 定稿

603 词，去掉编号后的提交稿：

> The monitoring station where my model did best is the one I trust least. For a nine-day ozone episode in the Yangtze River Delta in July 2025, my WRF-Chem simulation matched its afternoon peak to within 2 ppb. I was about to put that plot at the front of my undergraduate thesis. Then I plotted nitrogen dioxide for the same station, and the height of the boundary layer, the well-mixed air near the ground. The model had 40% too little NO2, and its boundary layer was about 300 m deeper than the radiosonde showed. One error raised ozone, the other lowered it, and they cancelled. I want to spend my PhD on the question that plot left me with: how do we know when an air-quality model is right for the right reasons?
>
> Across all 31 stations, the model was not right at all. It underestimated the afternoon peak by 18 ppb on average. I started from a configuration built by a graduate student in the group and ran 11 experiments at 3-km grid spacing, changing one thing at a time. The first crashed on its third day, which taught me to read the error log before asking for help. Swapping the boundary-layer scheme moved the peak by less than 3 ppb. Raising anthropogenic VOC emissions within their published uncertainty closed about half of the gap. That pointed to the emission inventory, but not to which sources in it were wrong. Nothing I could change in the model would have told me.
>
> What I kept from the thesis is a habit. Every run now goes through a script I wrote that compares five quantities at once: ozone, NO2, CO, PM2.5 and boundary-layer height. A good ozone score can no longer hide a bad one underneath. Three other people in the group use it.
>
> I met the same problem from the other side during six weeks at a city weather bureau. My job was to check 47 severe-convection warnings against ground reports of wind and hail. Nine of the false alarms came from the foot of the same hill. A radar engineer confirmed that it was ground clutter, I wrote a one-page note, and the forecasters added a manual check for that area. It was a small fix. It also showed me what an estimate is for: someone on a night shift has to decide whether to act on it.
>
> In graduate school I want to use observations to constrain emissions instead of adjusting a model until it agrees. Two questions interest me most. How much can satellite measurements of formaldehyde tell us about VOC sources at the scale of a single city? And when a satellite-based estimate and a ground-based one disagree, how do we decide which to believe?
>
> Northgate is where I could work on both. Professor Okafor's 2025 paper constrained urban VOC emissions week by week with geostationary formaldehyde data. I would like to test that approach in a city where the chemistry and the boundary layer are both uncertain, as they were in my thesis. The multi-species evaluation I have built is a natural way to check the result. Professor Hale's group is measuring VOC fluxes from a mobile laboratory and a tower through 2029, which is the independent evidence my own study lacked. I have never made field or laboratory measurements. The department's first-year instrument course and field week are where I would start to change that.
>
> My strongest courses were atmospheric chemistry (94) and synoptic meteorology (91). After the PhD I hope to keep working on emission estimates that air-quality agencies can use, and can check for themselves.

## 8 集合预报：三位评审

| 维度 | 模式派 | 观测派 | 外方向 | 平均 | 分歧 |
|---|---|---|---|---|---|
| 科学问题 | 5 | 4.5 | 4.5 | 4.7 | 0.5 |
| 证据强度 | 4.5 | 4 | 4.5 | 4.3 | 0.5 |
| 个人贡献 | 4.5 | 4.5 | 4.5 | 4.5 | 0 |
| 匹配具体度 | 4.5 | 4 | 4 | 4.2 | 0.5 |
| 主线 | 5 | 4.5 | 5 | 4.8 | 0.5 |
| 语言与规范 | 4.5 | 4.5 | 3 | 4.0 | 1.5 |
| 合计 | 28 | 26 | 25.5 | 26.5 | |

分歧最大的是语言：外方向委员在第一段被 boundary layer 卡住了。所以第一段补了半句解释（the well-mixed air near the ground），其他术语不影响理解，不动。

- **模式派**　愿意说：他一次只改一个因素。顾虑：配置不是自己搭的。会问：监测站的 NO2 仪器会把别的氮氧化物也算进去，你说模式偏低 40%，扣过这一部分吗？
- **观测派**　愿意说：他会怀疑漂亮的结果。顾虑：没碰过仪器。会问：卫星看的是整层，塔测的是一小片地面，两者对不上时先查什么？
- **外方向委员**　愿意说：第一句就让我想往下读。顾虑：无。会问：结果对、原因错，对用它做决定的人有什么坏处？

告诉学生：第一个问题最要紧。如果没扣过，就承认，并说明这会让真实差距比 40% 小多少，怎么去估。

## 9 和岗位制动机信比

| | 岗位制（见 `example-ocean-phd.md`） | 委员会制（本例） |
|---|---|---|
| 先回答 | 我能做你这个课题 | 我在追一个什么问题 |
| 老师 | 一位 | 一到三位，说清彼此的关系 |
| 篇幅 | 一页左右 | 两页以内 |
| 没有论文 | 用数据和脚本证明能上手 | 用判断过程证明有潜力 |
