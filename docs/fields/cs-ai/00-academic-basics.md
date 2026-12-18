# 第 0 章 学术世界常识

CS 和 AI 以会议为主，这和大多数学科不同。顶会论文经过严格同行评审，地位不低于好期刊，而且周期短，一年有多个截稿点。

## 核心观点

- **会议与期刊。** 会议论文一般从投稿到结果约 3 到 4 个月，期刊往往更长但可以多轮修改。很多人把会议论文扩展成期刊版，比如 CVPR 到 TPAMI。主会之外还有 workshop 和 Findings 等轨道，门槛和分量都不同。
- **CCF 目录。** 中国计算机学会按领域把会议和期刊分为 A、B、C 三类，国内高校评价常用。目前通用的是 2023 年 3 月发布的 2022 版，它在上一版基础上新增期刊和会议各 19 个（[来源](https://blog.csdn.net/qq_43811536/article/details/134218980)）。CCF 在 2025 年启动了新一轮调整，以 [CCF 官网](https://www.ccf.org.cn/Academic_Evaluation/By_category/) 的最新版为准。AI 方向的 A 类会议包括 AAAI、NeurIPS、ACL、CVPR、ICCV、ICML、IJCAI 等。
- **CSRankings。** 它统计各院校教师在每个子领域最挑剔的会议上发表的论文数，用来做排名，故意不用引用数，因为引用容易被操纵（[来源](https://github.com/cscheid/csrankings)）。选导师、找领域里活跃的组时很好用，另外它列出的会议也是一份「各子领域顶会是哪几个」的速查表。
- **arXiv 与 OpenReview。** arXiv 是预印本平台，挂上去不等于发表，没有经过评审。OpenReview 是 ICLR、NeurIPS 等会议用的评审平台，很多会议会公开审稿意见。读一篇论文的公开评审，是学「审稿人怎么想」最快的办法。
- **审稿流程。** 以 NeurIPS 为例，流程是投稿、审稿人写意见、作者 rebuttal、审稿人与作者讨论、审稿人与 AC 讨论、写 meta-review、最后通知结果（[来源](https://neurips.cc/Conferences/2022/ReviewerGuidelines)）。大多数 AI 顶会是双盲评审。
- **作者顺序。** CS 实验类论文里，一作通常是做了主要工作的人，最后一位常是导师，星号标注共同一作。理论方向常按字母排序。合作前把署名说清楚，可以避免很多不愉快。

## 子领域顶会速查

下表按 [CSRankings](https://csrankings.org/) 的分类整理了 AI 相关子领域的顶会。CSRankings 只收录每个领域最挑剔的会议，所以这张表偏严；CCF A 类的范围更宽。

| 子领域 | 顶会 |
| --- | --- |
| 人工智能 | AAAI、IJCAI |
| 计算机视觉 | CVPR、ICCV、ECCV |
| 机器学习与数据挖掘 | ICML、NeurIPS、ICLR、KDD |
| 自然语言处理 | ACL、EMNLP、NAACL |
| Web 与信息检索 | SIGIR、WWW |

各会议的截稿时间每年都会变，不要凭印象。社区维护的 [CCF Deadlines](https://github.com/ccfddl/ccf-deadlines) 按 CCF 目录汇总了截稿时间，并自动换算时区，用来规划投稿节奏很方便。最终仍以会议官网为准。

一个节奏上的直觉：AI 顶会的截稿分布在全年，一个项目被拒后往往几个月内就有下一个合适的会可以改投。规划项目时，先在日历上标出未来一年可投的两三个会。

## 练习

- [ ] 在 CSRankings 上找到你的子领域，记下它列出的 3 到 4 个顶会和它们一年的截稿时间
- [ ] 在 OpenReview 上找一篇你关心方向的被接收论文和一篇被拒论文，读完它们的全部审稿意见和 rebuttal
- [ ] 问一位师兄师姐：组里毕业要求是什么？一般投哪几个会？
