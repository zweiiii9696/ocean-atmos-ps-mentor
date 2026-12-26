# 完整案例：物理海洋，欧洲岗位制博士

**人物、数据、课题组、项目和论文全部是虚构的。** 只示范每一步做到什么深度、怎么和学生说话，不要用到真实学生身上。

这是三个案例里最完整的一个，从第一句话走到航次日志。大气化学、美国委员会制见 `example-atmos-phd.md`，授课型硕士见 `example-taught-msc.md`。

## 0 学生发来的东西

> 我本科海洋科学，现在硕士读物理海洋，2027 年 6 月毕业，想申欧洲的博士。均分 84，排名 12/46，雅思 7.0。硕士课题是南海近惯性内波，用了系泊和 ROMS。参加过一次出海。会 MATLAB、Python。看中三个组，帮我看看该投哪个，顺便帮我写动机信。

附带的旧稿开头：

> Since my childhood, I have been deeply fascinated by the ocean. During my master's study, I participated in a project about near-inertial waves in the South China Sea. I was responsible for data processing and model simulation. I mastered MATLAB, Python and ROMS, and I have a solid foundation in physical oceanography.

## 1 第一次下放：问对问题

> 旧稿我先放一边。这四句话换个名字，一百个人都能用，看不出是你。
>
> 你的材料里，系泊那段最值得挖。我们像放 CTD 一样，从海面一层层问到海底，越深越值钱。先回答四个问题，用大白话就行，觉得丢人的事也说：
>
> 1. 系泊放了多久？中间有没有哪个传感器出过问题，你怎么发现的？
> 2. 那些近惯性事件里，有没有哪次和其他的不一样？
> 3. ROMS 的配置是你搭的，还是接手的？你改过什么？
> 4. 做完以后，你自己最想知道、但数据回答不了的是什么？
>
> 三个组的主页或招生启事也发我。我同时去查这三所学校许不许用 AI 写文书。

四个问题对应七层追问里的 3、4、6、7 层，都是材料里没有、又最能拉开差距的。

## 2 第二次下放：替他看见价值

学生回：

> 有个盐度传感器好像不太准，我对了几个 CTD 站，发现它在慢慢漂，5 个月漂了 0.05，之前没人注意到。我就校正了一下，写了个小脚本，没什么的。ROMS 是师兄搭的，我只跑了六个试验，那两次特别快的衰减一个都没跑出来，挺失败的。

闻教授回：

> 你说"没什么的"那件事，是你最值钱的经历。0.05 摊在五个月里，单看每条剖面都正常。能抓住它，说明你在相信数据之前会先怀疑数据。做观测的老师最想要这种学生。
>
> 六个试验没跑出来也不算失败。你排除了"换个混合方案就行"这个解释，也知道自己没动网格和涡场。这段照实写，比写"成功模拟"可信得多。
>
> 再确认两件事，它们现在的旗标还是 2，核实了才能用：那个脚本现在有别人在用吗？这些结果还没发表，你导师同意写进申请材料吗？

## 3 查招法和规则

**怎么招人**：三个都在欧洲，走岗位制，博士就是一份工作，招聘小组拿着启事逐条比。Lindqvist 组和 Moreau 组有启事，照启事准备；Ito 组没有启事，先发邮件问招不招。

**AI 规定**：三所学校的研究生院页面、院系页面和岗位启事都查过，没有找到限制 AI 的规定，记为绿灯，附核查日期。告诉学生：

> 这三所学校都是绿灯：我没查到限制 AI 的规定，所以可以帮你起草。提交前你再看一遍网申最后的声明页，有新规定就告诉我。

## 4 事实表

| 编号 | 事实 | 从哪来 | 旗标 | 能公开吗 |
|---|---|---|---|---|
| F1 | 南海北部上陆坡系泊，水深 420 m，2023-06 至 2024-08，14 个月；75 kHz ADCP，8 个温盐传感器 | 论文第 2 章 | 1 | 可以 |
| F2 | 用带通滤波和小波识别出 23 次近惯性事件，6 次在台风之后 | 论文第 3 章 | 1 | 可以 |
| F3 | 6 次台风事件里，4 次的能量 7–10 天衰减，2 次约 4 天；这 2 次在卫星高度计图上都位于反气旋涡内 | 论文第 3 章 | 1 | 导师同意 |
| F4 | 系泊上没有湍流观测，说不清能量去了哪里 | 口述 | 1 | 可以 |
| F5 | 60 m 盐度传感器 5 个月漂了 0.05，单看每条剖面都正常，之前没人发现；和附近 3 个 CTD 站对比后校正；检查脚本组里另外 2 人在用 | 口述，代码仓库 | 1 | 可以 |
| F6 | ROMS 配置是博士师兄搭的。本人做了 6 个敏感性试验，垂向混合从 KPP 换成 GLS，60 m 温度均方根误差从 1.4 降到 0.9 °C；6 个都没再现 4 天的衰减；没动网格和涡场 | 论文第 4 章 | 1 | 可以 |
| F7 | 2024 年 8 月参加 18 天航次，就是回收这套系泊的那次；值夜班，经手 31 个 CTD 站；采水器上的测高仪坏了，用放缆长度对照回声测深做完 | 航次记录 | 1 | 可以 |
| F8 | 一篇第二作者的稿子有完整初稿，未投；一次全国会议海报 | 口述 | 1 | 可以 |
| F9 | 数学物理方法 71；之后地球流体力学 88、数值方法 91，论文里都用到 | 成绩单 | 1 | 可以 |
| F10 | 想留在观测方向，将来能带航次 | 口述 | 1 | 可以 |

| 编号 | 内容 | 年份 | 链接 | 旗标 |
|---|---|---|---|---|
| G1 | ShelfMix 项目：滑翔机加微结构仪测陆架混合，新断面反复穿过涡旋边缘（虚构） | 2026 | （虚构） | 1 |
| G2 | Lindqvist 组论文：涡旋边缘的湍流耗散更强（虚构） | 2025 | （虚构） | 1 |
| G3 | 招生启事。必须：物理海洋或相近专业硕士，会处理观测资料，会编程，能出海。加分：用过滑翔机或微结构仪（虚构） | 2026 | （虚构） | 1 |
| G4 | 组员页：四名博士生，三人做观测，一人做滑翔机工程，没有人做模式（虚构） | 2026 | （虚构） | 1 |
| G5 | Ito 组主页：用卫星和再分析做西边界流区的海气热通量（虚构） | 2026 | （虚构） | 1 |
| G6 | Moreau 组启事：要求独立训练过大型神经网络（虚构） | 2026 | （虚构） | 1 |

## 5 技能和优势

| 技能 | 级别 | 验证 | 怎么用 |
|---|---|---|---|
| 系泊资料质控和分析 | L4，别人在用他的脚本 | V2，对照独立的 CTD | 招牌 |
| ROMS 敏感性试验 | L2，配置不是他搭的 | V2，对照系泊 | 辅助，写清边界 |
| CTD 作业 | L2 | | 辅助 |
| 机器学习 | 没有证据 | | 不写 |

讲给学生听：

> 你最强的一点，是能从长时间的观测里找出别人没注意到的仪器问题。证据就是那个传感器。进组以后，老师可以直接把观测数据交给你。
>
> ROMS 可以写，但要写明配置是师兄搭的，你做的是六个试验。这样写不丢分，反而让人相信你其他的话。

希望老师在会上怎么介绍他：

> He caught a salinity drift of 0.05 over five months that nobody had noticed, fixed it, and two people now use his checks. He could start on our glider data right away.

## 6 三个组怎么选

脚本输出的排名：

| 排名 | 课题组 | 匹配分 | 建议 | 把握 | 最强一项 | 最大缺口 | 投之前要确认 |
|---|---|---|---|---|---|---|---|
| 1 | Lindqvist 组：Coastal Turbulence Group（虚构） | 83 | A 强耦合，重点投 | 高 | 科学问题 | 方法与技能 | 国籍/签证/涉密限制 |
| 2 | Ito 组：西边界流海气热通量（虚构） | 62 | C 弱耦合，先搭桥 | 高 | 基础与准备度 | 方法与技能 | 本季招人、经费来源 |
| 3 | Moreau 组：全球海洋 AI 仿真（虚构） | 39 | D 不耦合，不建议投 | 中 | — | 科学问题 | 无 |

讲给学生听：

> **Lindqvist 组重点投。** 你的系泊看到能量提前消失，但不知道去了哪里。他们下一个学生要做的，就是用滑翔机测涡旋边缘的湍流，招生启事和 ShelfMix 项目摘要都这么写。你们手里正好是同一个问题的两半。
>
> 这是有来有往的：你带去系泊质控和 ROMS 试验的经验，他们组里没人做模式；他们教你微结构和滑翔机。
>
> 你没做过微结构资料，这是缺口。不用藏，直接写进信里，说你打算从重新处理他们一条旧断面开始。
>
> **Ito 组先放一放。** 都研究上层海洋，但他们看的是季节尺度的热收支，主要用卫星和再分析，几乎不出海，和你想留在观测方向的打算有距离。主页也没写今年招人，可以先发邮件问。
>
> **Moreau 组我不建议投。** 他们研究的是网络结构，海洋只是训练数据。启事要求独立训练过大模型，你没有这方面的经历。这和你好不好没关系，是他们要的人不一样。

如果进了 Lindqvist 组，第一年大概是这样：0–3 个月，接手系泊和 CTD 质控，重处理一条旧的滑翔机断面。4–6 个月，跟组里的博士后学微结构。7–12 个月，把涡旋边缘的耗散和近惯性剪切放在一起比，够一次会议报告。导师要付出的主要是微结构培训和一次出海名额。

## 7 主线

1. 问题：反气旋涡里的近惯性能量去了哪里
2. 证据：系泊分析加传感器漂移（招牌）；ROMS 试验、航次（辅助）
3. 未解：没有湍流观测
4. 去处：ShelfMix 的滑翔机断面
5. 会上那句话：见第 5 节

先把这五行发给学生确认，再动笔。

岗位制还多一步：照 `assets/criteria-map.md` 把启事拆开，一条一行。

| 启事原文（虚构） | 必须 / 加分 | 证据 | 写在哪 | 缺口怎么说 |
|---|---|---|---|---|
| MSc in physical oceanography or a related field | 必须 | 2027 年 6 月毕业 | CV | |
| Experience in processing observational data | 必须 | F1、F2、F5 | 第一、二段 | |
| Good programming skills | 必须 | F5 的检查脚本，F6 | 第二、三段 | |
| Willingness to take part in cruises | 必须 | F7 | 第四段 | |
| Experience with gliders or microstructure is an advantage | 加分 | 没有 | 第六段 | 直接说没做过，打算从重处理一条旧断面开始 |

> 四条必须的你都有，加分的那条没有。没有不要紧，说清楚打算怎么补，比装作会要好。

结构选"问题驱动"，压到一页左右，五条都要在信或 CV 里找得到。

## 8 定稿

工作稿带 `[F3]`、`[G2]` 编号，下面是去掉编号后的提交稿，501 词。

> Typhoons leave the upper ocean ringing at close to the local inertial frequency. In my mooring record from the upper slope of the northern South China Sea, that ringing usually took seven to ten days to fade. Twice, it was gone in about four. Both fast cases fell inside anticyclonic eddies in satellite altimetry, which fits the idea that anticyclones funnel near-inertial waves downward. I could not show where the energy went, because the mooring carried no turbulence sensors. I am applying to the Coastal Turbulence Group because that missing measurement is the one you make.
>
> The record is the core of my MSc thesis. It covers 14 months at a depth of 420 m, with a 75 kHz ADCP and eight temperature and salinity sensors. Using band-pass filtering and wavelets, I identified 23 near-inertial events, six of them after typhoons. Before trusting any of them, I had to repair the data. The salinity sensor at 60 m had drifted by 0.05 over five months, slowly enough that each profile looked reasonable on its own. I caught it by comparing the sensor with three nearby CTD casts, corrected it, and turned the checks into a script that two other students in the group now use.
>
> I then asked whether a regional model would show the same fast decay. A senior PhD student had built our ROMS configuration, and I ran six sensitivity experiments with it. Switching the vertical mixing scheme from KPP to GLS cut the temperature error at 60 m from 1.4 to 0.9 °C, but none of the runs reproduced the four-day decay. I read that as a limit of my experiments as much as of the model: I changed the mixing scheme, not the grid or the eddy field.
>
> The mooring was also my introduction to fieldwork. I was on the 18-day cruise that recovered it in August 2024, standing the night watch and running 31 CTD casts. When the altimeter on the rosette failed, our watch finished the stations by checking wire-out against the echo sounder.
>
> My weakest grade is mathematical physics, 71 out of 100. I have since taken geophysical fluid dynamics (88) and numerical methods (91), and used both in the thesis.
>
> For my PhD I want to measure how much near-inertial energy is lost to turbulence inside anticyclonic eddies, and whether that loss matters for mixing on the shelf. ShelfMix is designed for this question. Your 2025 paper reported stronger dissipation along eddy edges, and the new glider sections will cross those edges repeatedly. I would bring mooring analysis, a habit of checking sensors before believing them, and time at sea. I have not processed microstructure data yet, so I would start there. Reprocessing one of your existing glider sections in my first months would teach me the method and show whether the dissipation signal lines up with near-inertial shear.
>
> After the PhD I hope to keep working on observations, and in time to lead field programmes in the marginal seas where I started.

连同定稿一起说：

> 三处改动最重要。开头从你的数据写起，不写童年，因为第一段就要让老师知道你研究什么。传感器那段放在第二段正中，这是全文最有说服力的地方。71 分用一句话交代，再用后来的两门课接住，不躲。
>
> 接下来轮到你：开头、博士想做什么、最后一段，请用你自己的话重写一遍。然后把全文朗读一次，哪句讲不清楚就标出来。

## 9 集合预报：三位评审

旧稿那四句只有 5.5 分（满分 30）。定稿：

| 维度 | 观测派 | 模式派 | 外方向 | 平均 | 分歧 |
|---|---|---|---|---|---|
| 科学问题 | 4.5 | 4.5 | 4.5 | 4.5 | 0 |
| 证据强度 | 4 | 4.5 | 4.5 | 4.3 | 0.5 |
| 个人贡献 | 4.5 | 4 | 4.5 | 4.3 | 0.5 |
| 匹配具体度 | 4.5 | 4 | 4 | 4.2 | 0.5 |
| 主线 | 4.5 | 4.5 | 4.5 | 4.5 | 0 |
| 语言与规范 | 4.5 | 4.5 | 3.5 | 4.2 | 1 |
| 合计 | 26.5 | 26 | 25.5 | 26 | |

三位看法接近，没有哪一项分歧到 1.5 分。语言一项外方向委员给得低，因为第三段有 KPP、GLS 两个缩写，好在不影响结论。

- **观测派**　愿意说：他在相信数据之前会先查传感器。顾虑：两次快速衰减，样本太少。会问：陆坡附近的网格化高度计图，分辨得出这两个涡吗？
- **模式派**　愿意说：六个试验都没再现，他照实写了，还说清了自己没改什么。顾虑：能不能独立搭配置。会问：用涡度解释一下，近惯性波为什么会被反气旋涡困住？
- **外方向委员**　愿意说：第一段就看懂了他要找什么。顾虑：缩写有点多。会问：这点能量损失，对外行来说为什么重要？

告诉学生：这三个问题面试前一定要练，第一个最可能被问到。

## 10 六道检验

这是他的第一份文书，六道全过。复述和比开头其实在第 7、8 节动笔时就做了，放在一起看得更清楚。

**复述**

> 我先讲一遍，你来改。你的系泊看到，台风过后的近惯性能量一般要七到十天才散，有两次四天就没了，两次都在反气旋涡里，说明能量被涡旋带到了深处。系泊上没有测湍流的仪器，所以你想去测这一步。哪里我说过了头？

学生：

> "被带到深处"是文献里的说法，我自己没有证据。

所以定稿写的是 fits the idea that，后面紧跟一句 I could not show where the energy went。动笔前改一句话，省掉了面试时最危险的一个坑。

**比开头**

| 版本 | 从哪件事出发 | 读完两三句，读者知道什么 | 取舍 |
|---|---|---|---|
| 甲 | 两次提前消失的能量 | 他在追一个没答案的问题 | 做底 |
| 乙 | 漂了五个月没人发现的传感器 | 他很细心，但不知道他研究什么 | 细节最有力，挪到第二段正中 |
| 丙 | 夜班时坏掉的测高仪 | 他出过海 | 挪到第四段，一句带过 |

**查数字**，挑最要紧的一个

"Twice, it was gone in about four." 和什么比：另外四次的七到十天。多少样本：一共只有六次。别的原因：可能那两次风停得早，或者当时混合层特别浅。所以正文只写 twice，不写 significantly faster，另外两种可能记进面试预习。

**拷问**

| 原句 | 哪里站不住 | 依据 | 判定 |
|---|---|---|---|
| Both fast cases fell inside anticyclonic eddies in satellite altimetry | 陆坡附近的网格化高度计图，未必分得清这两个涡 | 行内常识：网格化产品的有效分辨率比格点粗得多 | 要学生回答 |
| I ran six sensitivity experiments | 六组太少 | 没有依据，文中也没靠这六组下更大的结论 | 不成立，丢掉 |
| that missing measurement is the one you make | 对方真的测湍流吗 | G1、G2 都写明了 | 不成立 |

第一条拿去问学生，他答："我只看了地图，没查过沿轨资料。"这是答得虚。处理办法：句子里留着 in satellite altimetry 这个限定，他这周去查那两天的沿轨数据，查完再决定要不要改弱。

**试读**，请了学生一位学历史的室友

| 问题 | 想让人记住的 | 室友说的 | 对上了吗 |
|---|---|---|---|
| 想弄清什么 | 涡旋里的能量去了哪里 | 台风过后，海里的能量为什么有时消失得特别快 | 对上 |
| 最信服的事 | 抓到传感器漂移 | 他发现了一个大家都没注意的仪器错误 | 对上 |
| 为什么是这里 | 他们测湍流 | 那个组有他缺的测量 | 对上 |
| 一句话介绍 | 相信数据之前会先怀疑数据 | 一个出过海的研究生 | 没对上 |

四个对上三个，过。

**试讲**

两分钟讲完，主线没变。追问"为什么反气旋涡会困住近惯性波"时卡住了。稿子不用改，记进面试预习，第二天补讲一次，过。

## 11 提交前检查

`ps_lint.py` 结果：必须改 0 条，建议改 0 条。用到的编号都在事实表里，旗标都是 1，都可以公开。对照表 18 句。

旧稿那四句跑出来的建议是：童年开场、自称热爱、participated in、responsible for、mastered、solid foundation。

## 12 如果学校是黄灯

同样的旧稿，只能给下面这种意见，不能给第 8 节那样的定稿：

> 这所学校是黄灯，不许用 AI 起草或改写。所以我只提问题，字由你来写。
>
> - 第 1 句说的是童年，和你的研究没有关系。想一想：你的数据里，哪个现象让你最想弄明白？从那里开始写。
> - 第 2、3 句看不出哪一步是你做的。把你亲手做的动作列出来，再选一个最费劲的写。
> - 第 4 句是自我评价，没有证据。
> - 传感器漂移那件事，旧稿里没有。要不要写，你自己定。

意见指出问题，提出问句，不写成句的替代文字。学校规定用了 AI 就要披露的，这种提问也要披露。

## 13 收工：写航次日志

> 今天就到这里。我把航次日志更新好了，存好它。下次发给我，说"接着上次"就行。
>
> 下一站：你重写开头、博士计划和最后一段，周日前发我。我来查 Lindqvist 组对水下设备有没有国籍限制。

日志照 `assets/cruise-log.md` 写，事实表原样放进去。"试过但不用的"记两条：童年开头不用，Moreau 组不投。"我的专属检查"记一条：他两次把格距写成 resolution，以后脚本每次都查。

检验记录这样写：

| 日期 | 哪份文书第几稿 | 哪一道 | 结果 | 依据 |
|---|---|---|---|---|
| 1 月 4 日 | 动笔前 | 复述 | 改一处后过 | "带到深处"说过了头 |
| 1 月 6 日 | 第一稿 | 查数字 | 过 | 11 句逐条问过 |
| 1 月 6 日 | 第一稿 | 拷问 | 待补 | 高度计分辨率，等沿轨数据 |
| 1 月 9 日 | 第二稿 | 试读 | 过，四对三 | 室友，历史专业 |
| 1 月 10 日 | 第二稿 | 试讲 | 过 | 补讲了反气旋涡那一问 |

第二份给 Ito 组的邮件，请他自己先写，教授只查数字和拷问。
