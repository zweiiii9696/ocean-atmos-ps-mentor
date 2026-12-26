# 学术型文书的写作与润色

讲个人经历的 Personal Statement、授课型硕士的 PS，先看 `personal-statement.md`。

目录：1 招生老师怎么读 · 2 定主线 · 3 选结构 · 4 开头 · 5 研究经历段 · 6 匹配段 · 7 计划与结尾 · 8 特殊情况 · 9 句子 · 10 润色三档 · 11 保留本人声音 · 12 国外读者不习惯的写法 · 13 这一行的写法细节

例子里的人、数据和课题组都是虚构的，只示范写法，不要搬进学生的文书。

## 1 招生老师怎么读

按"他只有 90 秒"来写。读完各处，他应该知道：

| 读到哪里 | 应该知道 |
|---|---|
| 第一段 | 这个人研究什么问题 |
| 第二段中间 | 他亲手做过什么，做得可不可信 |
| 倒数第二段 | 为什么是这个组 |
| 合上以后 | 一句能在会上复述的话 |

快读时想停下来的地方叫**停读点**。改稿先解决停读点，再谈语言。

## 2 定主线

一份文书只有一条主线：**一个问题 + 两三件证据 + 一个去处**。

动笔前把这五行写出来给学生确认：

1. 他关心的科学问题（一句话）
2. 招牌证据，加一两件辅助证据
3. 上一段研究留下的未解问题
4. 目标组能提供什么来回答它
5. 会上那句话

和主线无关的经历放进 CV。删掉一段不错的经历通常会让文书更强。

## 3 选结构

| 结构 | 适合 | 顺序 |
|---|---|---|
| 问题驱动 | 有一段像样的研究 | 问题 → 招牌经历 → 辅助经历 → 想研究什么 → 为什么是这里 → 去向 |
| 岗位回应 | 欧洲岗位制 | 为什么这个岗位 → 按启事的要求逐条给证据（先填 `assets/criteria-map.md`）→ 能从哪里开始 → 去向 |
| 转行桥接 | 跨专业 | 让他转过来的问题 → 已经为此做的事 → 旧专业带来的能力 → 想研究什么 → 匹配 |
| 野外切入 | 观测、采样经历突出 | 一个现场的异常 → 怎么追查 → 学到的判断 → 想研究什么 → 匹配 |
| 授课型硕士 | 课程为主 | 目标 → 准备（课程、技能）→ 一段证据 → 这个项目的哪几门课或环节 → 去向 |
| 研究计划 | 要求自拟课题 | 缺口 → 问题 → 数据和方法 → 可行性 → 时间表 → 风险和备选 |

学校没写篇幅时的默认值：博士文书两页以内，约 800–1000 词；岗位制动机信一页；授课型硕士 500–800 词。学校写了就按学校的。

## 4 开头

目标是两三句内让读者知道问题是什么。四种写法：

**从一个异常开始**
> The pattern I had planned to build my thesis on disappeared when I detrended the data.

**从一个解释不了的结果开始**
> Our chemistry model got daytime ozone right for the wrong reason: too little NO2 and too much vertical mixing were cancelling each other out.

**从现场开始**（两句之内必须转到科学判断，否则像游记）
> On the tenth night of the cruise, two salinity sensors on the same rosette stopped agreeing. Deciding which one to believe became the first real research question I had.

**从岗位开始**（岗位制最省时间）
> I am applying for this position because I have spent two years finding out what a mooring alone cannot tell us about mixing.

不用的开头：小时候看海、名人名言、全球变暖很严重、贵校历史悠久。它们放在任何人的文书里都成立，所以什么也没说明。

找不到开头时，翻图谱（`atlas-ocean.md`、`atlas-atmosphere.md`、`atlas-environment.md`）里对应方向的"好开头的线索"，问学生遇到过哪一种。海洋和大气的好开头，多半是一次"对不上"：两个传感器、两套资料、模式和观测、预期和结果。

## 5 研究经历段

公式：**问题 → 我做的 → 我的一个决定 → 怎么验证，结果多少 → 限制或没解决的**。每段 120–200 词，一段只讲一件事。

**大气化学**

改前：
> I used WRF-Chem to simulate an ozone pollution episode and got good results. I learned a lot about atmospheric chemistry and improved my programming ability.

改后：
> For a nine-day ozone episode in the Yangtze River Delta, my baseline WRF-Chem run underestimated the afternoon peak by 18 ppb on average across 31 monitoring sites. I tested two explanations separately. Changing the boundary-layer scheme moved the peak by less than 3 ppb. Scaling up anthropogenic VOC emissions within their reported uncertainty closed about half of the gap. The inventory was the more likely problem, and no amount of tuning would tell me which sources were wrong. That is why I want to work on constraining emissions with observations.

改了什么：结果有数字；两个解释分开检验，看得出会设计试验；最后一句把过去接到未来。

**环境污染**

改前：
> I participated in a microplastics project and was responsible for sample analysis. I am proficient in FTIR.

改后：
> I counted microplastics in 84 sediment samples from a subtropical estuary. When I checked a subset with micro-FTIR, 30% of the particles I had identified by eye were not plastic. I recounted two months of samples with a stricter protocol, and the downstream increase I had been so pleased with shrank to within the error bars. I now report a polymer-confirmed fraction with every count.

改了什么：一次返工比"熟练使用 FTIR"更能说明他可靠。

**机器学习**

改前：
> I developed a deep learning model to predict sea surface temperature with a high accuracy of 95%.

改后：
> My first U-Net for ten-day SST forecasts beat persistence by 40%. Then I split the data by year instead of at random, and the gain fell to 9%. Most of the original skill had come from neighbouring days leaking between the training and test sets. The smaller number is the one I report. It also changed what I want to study: where the remaining 9% comes from, and whether it survives a marine heatwave.

改了什么：主动报告变小的数字，显出诚实和判断力。

## 6 匹配段

公式：**对方一项具体的工作 → 我手里能接上的证据 → 想一起回答的问题 → 我需要补什么，从哪里开始**。

写坏了：
> I am very interested in Professor X's research. Professor X is a world-renowned expert who has published many papers in top journals. I would also like to work with Professors Y and Z.

写好了：
> Professor Lindqvist's 2025 paper found stronger dissipation along eddy edges. My mooring record shows the other half of that picture: near-inertial energy leaving the surface layer twice as fast inside two anticyclones. I would like to find out whether these are the same process. I can bring the mooring analysis. I would need to learn microstructure processing, and would start with one of the group's existing glider sections.

- 每校写一到三位老师，每位都要有接口。说不出接口的不写。
- 引用近三年的工作。不夸人，不复述摘要。
- 检验办法：把学校和老师的名字换掉，这段如果还通顺，就是没写好。
- 说清楚自己缺什么，可信度更高，也给了导师一个培养计划。

## 7 计划与结尾

研究计划写到"问题 + 第一步"就够，不要承诺三篇论文。结尾两三句：毕业后想做什么，和前面的主线对得上就行。"成为教授，为人类做贡献"不如"想留在观测方向，将来能带航次"。

## 8 特殊情况

| 情况 | 写法 |
|---|---|
| GPA 低或某门课差 | 一到两句：事实，加后来的证据。不找借口。"My weakest grade is mathematical physics, 71 out of 100. I have since taken geophysical fluid dynamics (88) and numerical methods (91), and used both in the thesis." |
| 转行 | 先写哪个问题让他转过来，再写已经做了什么。不贬低原专业 |
| 空窗 | 一句事实，加这段时间和专业保持联系的证据 |
| 没有论文 | 写论文章节、代码、海报、被别人用的数据。发表状态照实写：in preparation（已有完整初稿）、submitted、under review、in revision、accepted、published |
| 项目失败 | 写排除了什么、因此改了什么 |
| 换方向或换导师 | 中性一句话，不评价前导师 |
| 健康或家庭原因 | 学生愿意写才写，写影响和恢复，不写细节。有些学校另有 personal statement 或补充说明栏，放那里更合适 |

## 9 句子

| 弱 | 换成 |
|---|---|
| I am proficient in Python | I rewrote the group's MATLAB quality-control code in Python |
| responsible for data processing | I filtered, calibrated and gap-filled 14 months of mooring data |
| got good results | cut the mean bias from 18 to 9 ppb |
| I learned a lot about X | 说一件你现在做法不同的事 |
| played an important role in | 写具体那一步 |
| I have strong analytical skills | 删，让前面的段落证明 |

- 做过的事用过去时，仍然成立的结论用现在时。
- 一句最多两个数字，带单位。
- 一个判断只加一个限定词。"may possibly suggest" 留一个。
- 不堆形容词，不凑三个并列。
- 拼写跟目标学校走：美式或英式，全文统一。

内行一眼能看出的措辞：

- 模式的格点大小写 grid spacing。有效分辨率比格距粗。
- 盐度按 PSS-78 没有单位，不写 psu；用 TEOS-10 时写 Absolute Salinity，g/kg。
- 温度用 lower、higher；水和空气才用 colder、warmer。
- 再分析是模式加同化的产物，不叫观测。
- significant 只在做过统计检验时用。
- 观测和模式结果用 support、suggest、indicate，少用 prove。
- 年份写全，区域名用国际通行写法。

## 10 润色三档

开始前和学生说好用哪一档，默认"精修"。

| 档 | 动什么 | 不动什么 |
|---|---|---|
| 校对 | 语法、拼写、术语、时态 | 结构、句式、内容 |
| 精修 | 句子、段落顺序、删冗余 | 事实、主线 |
| 重构 | 从事实表重新搭主线和段落 | 事实 |

改完给三样东西：改后的稿子；最重要的三处改动和理由；还需要他补的信息。目标学校的规则不允许 AI 改写时，只能按 `ai-policy.md` 第 3 节的黄灯做法给意见。

## 11 保留本人声音

- 动笔前要一两段学生自己写的英文（课程论文、邮件都行），跟着他的句长和用词水平写。文书水平远高于本人的面试表现，会引起怀疑。
- 开头、动机、未来计划这三处，请他用自己的话重写一遍再定稿。
- 定稿后请他朗读。读着别扭的句子就改，讲不清楚的句子就删。

## 12 国外读者不习惯的写法

这些在国内材料里很常见，国外老师读起来是另一个意思。

| 国内常见 | 他读到的 | 改成 |
|---|---|---|
| 排名、奖项、分区放在最前面 | 看不出会做什么 | 先写做过的事和结果。成绩放 CV，写明满分是多少 |
| "参与了国家重点研发计划" | 不知道你做了哪一步 | 写你负责的那一块，项目名可以不提 |
| "在导师的悉心指导下完成" | 分不清是谁做的 | 写哪个决定是你做的，也写谁帮过你 |
| "从小热爱大海" | 每封信都这样 | 换成一个让你停不下来的具体问题 |
| "贵校历史悠久、排名靠前" | 没看过我们组 | 写他的一篇论文、一套数据或一次航次 |
| "学习能力强、吃苦耐劳" | 没有证据的自夸 | 写一次学新东西用了多久、做成了什么 |
| 只写成功，不写出错 | 不敢全信 | 写一次失败，和你怎么查出来的 |
| "恳请老师给我一个机会" | 像在求人 | 写你能带来什么，又想学什么 |
| 只写 Dear Sir 或 Dear Professor | 群发 | Dear Dr. 或 Prof. 加姓，拿不准头衔就写全名 |

国内特有的说法，换成读者懂的意思：

- 大创、国创、SRTP → a funded undergraduate research project
- "SCI 二区第二作者" → second author, published in（期刊名）；不写分区和影响因子
- 985、211 → 不写，或只写学校名
- 导师的头衔和帽子 → 不写

也不用走到另一头。不需要装得外向，不需要讲一个催泪的故事。做了什么说清楚，说得平实，就够了。

## 13 这一行的写法细节

写对了没人会夸，写错了内行一眼看出来。

**风和流的方向相反**：风按"从哪来"叫，流按"往哪去"叫。北风是 northerly wind，向北的海流是 northward current。写成 north wind、north current 容易让人看反。

**名字怎么写**

- 科考船用斜体，前面加 R/V：R/V *船名*。航次写航次号或年份和海区。
- 台风写名字加年份：Typhoon Mangkhut (2018)。西北太平洋用 typhoon，大西洋和东北太平洋用 hurricane，泛指用 tropical cyclone。
- 生物拉丁学名斜体，属名首字母大写。
- 化学式用下标：CO₂、NOₓ、PM₂.₅。网申文本框不支持下标时写 CO2、NOx、PM2.5，全文统一。
- 模式和数据第一次出现写全称或给一句说明，外方向的委员不一定认识。

**经历怎么写才像做过**

| 经历 | 写这些 | 例 |
|---|---|---|
| 航次 | 天数、海区、岗位、经手数量 | an 18-day cruise; stood the night watch; ran 31 CTD casts |
| 外场和台站 | 时长、仪器、维护了什么 | kept a flux tower running for four months, replacing the anemometer twice |
| 模式 | 谁搭的配置、格距、组数、和什么比 | six experiments at 3-km grid spacing, compared with a mooring |
| 实验室 | 样品数、空白、重复 | 84 samples, with a blank every tenth filter |
| 业务实习 | 检验了多少、发现什么 | checked 47 warnings against ground reports |
| AI | 基线、切分方式 | beat persistence by 9% when split by year |

**容易写错的说法**

- 说"格距 3 km 的模拟"，不说"分辨率 3 km 的模式"。
- 区分 weather 和 climate：一次过程是天气，三十年的统计是气候。
- "百年一遇"写 a 1% annual chance event，或 a 100-year return level，不要写成一百年发生一次。
- 海冰范围 extent 和海冰面积 area 不是一回事。
- 气候情景用 projection，天气用 forecast，季节预测用 prediction 或 outlook。
