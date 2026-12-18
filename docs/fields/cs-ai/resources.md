# 精选资料库

本资料库收录了 CS / AI / Data 领域经过时间检验、**全部免费公开可读**的高信噪比一手资料（含经典论文、顶尖高校公开课、一线学者博客与热门开源自救指南）。

如果时间有限，先读标注 **「必读」** 的 8 份——它们足以在两个周末内帮你搭起完整的科研全貌与品味底座。

!!! tip "欢迎一起扩充资料库"
    发现失效链接，或者想推荐一篇改变过你科研认知的公开好资料？欢迎提一个 [资料推荐 Issue](https://github.com/2214331539/Research-Learning/issues/new/choose)，附上原始链接和一句话独特价值。收录标准见 [写作规范](../../contribute/style-guide.md#资料收录标准)。

---

## 一、总览：认识科研全貌与热门开源自救指南

| 资料 | 作者 | 形式 | 为什么读 |
| --- | --- | --- | --- |
| [The Illustrated Guide to a Ph.D.](https://matt.might.net/articles/phd-school-in-pictures/)（必读） | Matt Might | 图文短篇 | 12 张极简示意图讲透学士、硕士、博士与人类知识边界的关系，10 分钟建立底层世界观 |
| [You and Your Research](https://www.cs.virginia.edu/~robins/YouAndYourResearch.html)（必读） | Richard Hamming | 经典演讲稿 | 一切科研品味的起点：拷问「什么是最重要的问题」以及一流研究者的勇气与习惯 |
| [An Opinionated Guide to ML Research](http://joschu.net/blog/opinionated-guide-ml-research.html)（必读） | John Schulman | 博客长文 | AI/ML 科研最凝练的入门指南：目标驱动选题、持续推进、品味训练与个人成长 |
| [learning_research（科研基础素养）](https://github.com/pengsida/learning_research)（必读） | 彭思达 | GitHub + 课件 | 中文社区最系统的科研全流程总结，从建立视野、初始化课题到写论文；配套视频课 [GAMES003](https://www.bilibili.com/video/BV1RitTezEa9/) |
| [Stanford CS 197: Computer Science Research](https://web.stanford.edu/class/cs197/) | Michael Bernstein 等 | 大学公开课 | 专门教授本科生科研「隐性课程」的标杆课，bit flip 选题与评测设计讲得极清 |
| [How to do Research at the MIT AI Lab](https://dspace.mit.edu/handle/1721.1/41487) | David Chapman 编 | 经典备忘录 | 1988 年流传至今的 MIT 实验室手册，关于读论文、快速原型与「情绪因素」依然切中要害 |
| [awesome-phd-advice](https://github.com/pliang279/awesome-phd-advice) | Paul Liang（CMU） | GitHub 索引库 | 英文 CS/ML PhD 领域最全的公开建议聚合库：申请、选导师、读/写论文、审稿与求职一站检索 |
| [Research-Starter-Kit（科研入门指南）](https://github.com/LAMDA-NeSy/Research-Starter-Kit) | 南大 LAMDA-NeSy | GitHub 手册 | 面向中文 AI 新手的保姆级手册，拆解找论文、想 Idea、开 Meeting、写论文各章节与 Rebuttal |
| [CS 自学指南（CSDIY）](https://csdiy.wiki/) | PKUFlyingPig 及社区 | 开源网站 | 中文 CS 圈口碑最高的自学路线图，适合补齐底层核心课、数学基础与必备生产力工具 |
| [The Missing Semester of Your CS Education](https://missing.csail.mit.edu/) | MIT | 公开课 + 讲义 | 专补课堂不教但科研天天要用的工程技能（Shell、Git、调试、性能分析与环境管理） |
| [上海交通大学生存手册 & 飞跃手册](https://github.com/SurviveSJTU/SurviveSJTUManual) | 交大开源社区 | GitHub 手册 | 国内高校开源「自救/飞跃手册」标杆，含 CS 自学、选课、进组与升学避坑真实经验 |
| [doing_the_PhD（博士生存自救指南）](https://github.com/shengyp/doing_the_PhD) | shengyp 及社区 | GitHub 手册 | 全景式中文 PhD 生存与心理自救指南，直面导师沟通、延期与情绪低谷等现实问题 |
| [phd-survival-guide](https://github.com/AaronLuo00/phd-survival-guide) | Aaron Luo（Harvard） | GitHub 手册 | 务实的现代 CS PhD 手册，提出「把健康当作基础设施」与日常科研节奏管理 |
| [do-research-in-AI](https://github.com/SinclairCoder/do-research-in-AI) | SinclairCoder 整理 | GitHub 汇总 | 汇集清华刘洋、北大施柏鑫、人大赵鑫等国内一线学者科研与写作讲座精华 |
| [Advice for Researchers and Students](https://homes.cs.washington.edu/~mernst/advice/) | Michael Ernst（UW） | 教授主页专栏 | 极度务实的 CS 科研建议合集，覆盖读工程论文、找导师、写论文与做报告 |

---

## 二、第 0 章：学术世界常识与工具入口

| 资料 | 作者 | 形式 | 为什么读 |
| --- | --- | --- | --- |
| [CCF 推荐国际学术会议和期刊目录](https://www.ccf.org.cn/Academic_Evaluation/By_category/) | 中国计算机学会 | 官方目录 | 国内高校毕业与学术评价的核心基准，查分级以官网最新公告为准 |
| [CSRankings](https://csrankings.org/) | Emery Berger | 交互网站 | 按子领域统计全球高校 CS 顶会产出，找活跃课题组与查最严顶会清单的利器 |
| [CCF Deadlines](https://github.com/ccfddl/ccf-deadlines) | CCFDDL 社区 | 网站 + 仓库 | 汇总 CS/AI 各级别会议截稿时间并自动换算时区，规划全年投稿节奏必备 |
| [OpenReview](https://openreview.net/) | OpenReview 社区 | 开放评审平台 | ICLR、NeurIPS 等顶会公开审稿意见与 Rebuttal 所在地，学审稿人视角最快入口 |
| [NeurIPS Reviewer Guidelines](https://neurips.cc/Conferences/2025/ReviewerGuidelines) | NeurIPS 官方 | 官方文档 | 直接看清顶会审稿人收到哪些评分维度与拒稿红线要求 |
| [dblp](https://dblp.org/) | Schloss Dagstuhl | 书目数据库 | 计算机领域最权威的论文书目检索库，核对正式发表版本与导出干净 BibTeX |

---

## 三、第 1 章：读论文与建领域地图

| 资料 | 作者 | 形式 | 为什么读 |
| --- | --- | --- | --- |
| [How to Read a Paper](https://www.cs.princeton.edu/courses/archive/fall18/cos561/papers/HowToRead05.pdf)（必读） | S. Keshav | 两页经典论文 | CS 领域三遍阅读法与「五个 C」的原出处，短小精悍、终身受用 |
| [深度学习论文精读](https://github.com/mli/paper-reading) | 李沐 | 视频 + 论文列表 | 直观跟随一线资深学者逐段拆解 ResNet、Transformer、GPT 等里程碑论文的思考方式 |
| [自然语言处理研究经验分享](https://nlp.csai.tsinghua.edu.cn/~ly/talks/cwmt14_tut.pdf) | 刘洋（清华） | 讲座幻灯片 | 「像外行一样思考，像内行一样实践」，强调先独立思考再查文献 |
| [动手学深度学习（D2L）](https://d2l.ai/) / [动手学强化学习](https://hrl.boyuai.com/) | 李沐、张伟楠等 | 开源互动教材 | 讲义 + 数学推导 + 可运行代码三位一体，训练从公式到代码的无损落地 |
| [How To Ask Questions The Smart Way](https://github.com/ryanhanwu/How-To-Ask-Questions-The-Smart-Way) | Eric S. Raymond | 开源文档 | 向导师、师兄师姐和开源社区高效提问的黄金礼仪与排查前置规范 |

---

## 四、第 2、3 章：选题、实验与工程方法论

| 资料 | 作者 | 形式 | 为什么读 |
| --- | --- | --- | --- |
| [Research as a Stochastic Decision Process](https://cs.stanford.edu/~jsteinhardt/ResearchasaStochasticDecisionProcess.html)（必读） | Jacob Steinhardt | 博客长文 | 论证为什么科研推进的核心是「以最快速度减少不确定性」，专治先挑简单事做的拖延 |
| [How to Choose a Good Scientific Problem](https://pmc.ncbi.nlm.nih.gov/articles/PMC3217033/) | Uri Alon | *Molecular Cell* 短文 | 用「难度 × 知识增量」帕累托前沿模型把选题直觉可视化 |
| [A Recipe for Training Neural Networks](https://karpathy.github.io/2019/04/25/recipe/) | Andrej Karpathy | 博客长文 | 深度学习实验工程圣经：摸透数据 → 极简骨架 → 小样本过拟合 → 调优，专治静默 Bug |
| [Deep Learning Tuning Playbook](https://github.com/google-research/tuning_playbook) | Google Research | GitHub 文档 | Google 一线研究团队开源的系统化调参与实验设计手册 |
| [How to Do Research](https://people.csail.mit.edu/billf/publications/How_To_Do_Research.pdf) / [Elements of a Successful Graduate Career](https://people.csail.mit.edu/billf/talks/10minFreeman2013.pdf) | Bill Freeman（MIT） | 讲稿 / 幻灯片 | 拆解从做习题到做科研的阵痛：「别告诉我它不 work」，学会变量隔离与精确定位 |
| [Troubling Trends in Machine Learning Scholarship](https://queue.acm.org/detail.cfm?id=3328534) | Lipton & Steinhardt | 经典批评论文 | 最锋利的「科研坏品味避坑清单」：混淆推测与解释、说不清涨点来源、数学装点门面 |
| [NeurIPS Paper Checklist](https://neurips.cc/Conferences/2022/PaperInformation/PaperChecklist) | NeurIPS 官方 | 官方检查表 | 投稿必填项清单，最好在动手写第一行实验代码时就作为工程自检标准 |
| [Deep Residual Learning (ResNet)](https://arxiv.org/abs/1512.03385) & [Annotation Artifacts in NLI](https://arxiv.org/abs/1803.02324) | He 等 / Gururangan 等 | 案例论文 | 第 2 章精讲的两篇标杆案例：一篇从反常训练误差推出经典架构，一篇用极简基线揭穿基准漏洞 |

---

## 五、第 4 章：写作、演讲与审稿

| 资料 | 作者 | 形式 | 为什么读 |
| --- | --- | --- | --- |
| [How to Write a Great Research Paper](https://www.microsoft.com/en-us/research/?p=186470)（必读） | Simon Peyton Jones | 演讲 + 幻灯片 | CS 论文写作第一神课：先写再做、一篇一个核心 ping、引言结构与讲故事心法 |
| [How to Speak](https://ocw.mit.edu/courses/res-tll-005-how-to-speak-january-iap-2018/) | Patrick Winston（MIT） | MIT 公开课视频 | 技术演讲、组会报告与答辩的终极教科书：开场承诺、视觉锚点与贡献页收尾 |
| [MIT EECS Communication Lab](https://mitcommlab.mit.edu/eecs/) | MIT | 开源在线指南 | 逐模块拆解 CS 论文写作、学术海报（Poster）与短汇报的实用范例库 |
| [How to write a paper that looks like a good one](https://threadreaderapp.com/thread/1437443017510621185) | 黄嘉斌（Jia-Bin Huang） | 推文长串 | 极度实用的视觉与排版经验，尤其是图 1 设计与汇报结构 |
| [How we write rebuttals](https://deviparikh.substack.com/p/how-we-write-rebuttals-dc84742fece1) | Parikh、Batra、Lee | 博客长文 | 顶会 Rebuttal 从拆分问题矩阵、排实验优先级到礼貌说服审稿人的完整实操 |
| [如何以初学者角度写好国际学术论文](https://cloud.tencent.com/developer/article/1603851) | 赵鑫（人大） | 讲座整理 | 精准点出中文初学者最容易踩的「假动机」与叙事断层问题 |
| [机器学习科研的十年](https://www.qbitai.com/2019/07/5390.html) | 陈天奇 | 经历长文 | 从本科到博士、从 XGBoost 到 TVM 的成长复盘，含极佳的论文可视化与写作细节 |

---

## 六、CS 系统、数据科学与长周期品味经典

| 资料 | 作者 | 形式 | 为什么读 |
| --- | --- | --- | --- |
| [The Bitter Lesson（苦涩的教训）](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) | Rich Sutton | 两页经典短文 | AI 七十年最深刻的长周期规律：长期看，借助大规模算力的通用方法终将战胜手工规则 |
| [The Second Half（AI 的下半场）](https://ysymyth.github.io/The-Second-Half/) | 姚顺雨（Shunyu Yao） | 2025 深度长文 | 剖析 AI 范式转折：当训练配方趋于收敛，核心品味从「解题刷榜」转向「定义问题与评测」 |
| [Research I Enjoy](https://www.jasonwei.net/blog/research-i-enjoy) | Jason Wei | 博客文章 | CoT / o1 核心作者拆解自己偏爱的好研究标准：简洁、通用、高上限与可验证性 |
| [Understanding and Cultivating Research Taste](https://www.alignmentforum.org/posts/Ldrss6o3tiKT6NdMm/my-research-process-understanding-and-cultivating-research)（必读） | Neel Nanda | 深度长文 | 把科研品味彻底祛魅为四个决策面与「先预测再看反馈」的可训练方法 |
| [Film Study for Research](https://bounded-regret.ghost.io/film-study-for-research/) | Jacob Steinhardt | 博客文章 | 提出像职业运动员看录像一样复盘科研决策与经典论文的刻意训练法 |
| [Research Debt](https://distill.pub/2017/research-debt/) | Chris Olah & Shan Carter | *Distill* 文章 | 揭示「研究债」现象，讨论清晰概念表达与一手直觉对整个学科进步的巨大杠杆 |
| [50 Years of Data Science](https://www.tandfonline.com/doi/full/10.1080/10618600.2017.1384734) | David Donoho | 经典长文 | 数据科学学科版图经典文献，警惕把「应付脏架构的权宜工程」错当数据科学本身 |
| [Statistical Modeling: The Two Cultures](https://projecteuclid.org/journals/statistical-science/volume-16/issue-3/Statistical-Modeling--The-Two-Cultures-with-comments-and-a/10.1214/ss/1009213726.full) | Leo Breiman | 经典论文 | 深刻剖析「数据建模文化（追求机制解释）」与「算法建模文化（追求预测泛化）」的张力 |
| [How to Do Great Work](https://paulgraham.com/greatwork.html) | Paul Graham | 2023 长文 | 跨学科一流创造者的共同规律：在兴趣、天赋与前沿边界的交界处独立思考 |

---

## 七、心性、抗压、协作与科研人生

| 资料 | 作者 | 形式 | 为什么读 |
| --- | --- | --- | --- |
| [Why truly innovative science demands a leap into the unknown](https://www.ted.com/talks/uri_alon_why_truly_innovative_science_demands_a_leap_into_the_unknown)（必读） | Uri Alon | TED 演讲 | 提出著名的「The Cloud（迷雾）」概念，用 15 分钟治愈无数科研人的卡壳羞耻感 |
| [Night Science](https://genomebiology.biomedcentral.com/articles/10.1186/s13059-019-1800-6) | Itai Yanai & Martin Lercher | *Genome Biology* 社论 | 区分「日科学（理性验证）」与「夜科学（直觉创造）」，还原本真而不完美的研究过程 |
| [A Survival Guide to a PhD](https://karpathy.github.io/2016/09/07/phd/) | Andrej Karpathy | 博客长文 | 斯坦福 AI 博士毕业后的最坦诚复盘：要不要读博、选导师、内外循环与写论文 |
| [The Ph.D. Grind](https://www.pgbovine.net/PhD-memoir.htm) | Philip Guo | 免费电子书 | 毫不粉饰的 6 年斯坦福 CS 博士回忆录，提前感受真实的低谷、碰壁与转机 |
| [Principles of Effective Research](https://michaelnielsen.org/blog/principles-of-effective-research/) | Michael Nielsen | 博客长文 | 把科研作为长期自我发展的延伸，强调内在动机、自律习惯与主动担责 |
| [PhD 101](https://www.cs.cmu.edu/~vcirik/blog/2019/phd-101) | Volkan Cirik（CMU） | 博客文章 | 聚焦心态层面的极简忠告，尤其是「你不等于你的想法或单篇论文」 |
| [Advice for machine learning PhD students](https://markusheinonen.github.io/advice.html) | Markus Heinonen | 博客文章 | 把博士拆成约 1000 个工作日的马拉松，提供按年规划、按周推进的务实节奏建议 |
| [Chris Olah on unconventional career paths](https://forum.effectivealtruism.org/posts/DxNSjxcMhFnHLztcN/chris-olah-on-working-at-top-ai-labs-without-an-undergrad) | Chris Olah | 播客文字稿 | 关于品味培养、Research Intimacy、非传统学术路径以及如何写一封真正有效的冷邮件 |
| [研究生心理健康调查（新闻稿）](https://www.eurekalert.org/news-releases/781729) & [Nature 后续讨论](https://www.nature.com/articles/s41587-019-0179-y) | Evans 等 / *Nature Biotech* | 研究与评论 | 用公开数据正视研究生群体的结构性心理压力，同时示范科学地看待统计样本局限 |

---

*本资料库更新于 2026 年 12 月 18 日。若发现某条链接失效或有值得补充的一手经典，欢迎通过 Issue 或 PR 共同维护。*
