# 第 1 章 读论文

读论文的目的不是读懂每一篇，而是建立一张领域地图：哪些问题被做过、哪些方法有效、哪里还空着。大部分论文只值得读第一遍。

## 核心观点

- **三遍阅读法。** Keshav 把读论文分成三遍：第一遍 5 到 10 分钟，只看标题、摘要、引言、小标题和结论，判断还要不要读下去；第二遍理解内容但跳过细节；第三遍是在脑子里重做一遍，新手要花四五个小时（[来源](https://www.cs.princeton.edu/courses/archive/fall18/cos561/papers/HowToRead05.pdf)）。
- **第一遍要答出「五个 C」。** 类别（是方法、测量还是系统论文）、背景、假设是否正确、贡献、写得清不清楚。答不出来，要么是论文写得不好，要么是你背景不够。
- **先找里程碑，再前后追溯。** 彭思达建议先确定一个方向的 milestone papers，再查它们之前和之后的论文，整理出技术的演变轨迹和热点问题的变化（[来源](https://pengsida.net/files/research_topic_selection.pdf)）。
- **读差论文也有用。** Karpathy 提到，只看好论文不够，还要接触大量差论文，审稿就是一个途径（[来源](https://karpathy.github.io/2016/09/07/phd/)）。对比好坏，品味才长得快。
- **教科书和论文一样重要。** 把一两本基础教材从头读完，后面读论文会快很多。Schulman 也建议把你喜欢的论文里的模型和算法自己重新实现一遍（[来源](http://joschu.net/blog/opinionated-guide-ml-research.html)）。
- **先想再查。** 刘洋在分享中提到要先独立思考，再查文献相互印证（[来源](https://nlp.csai.tsinghua.edu.cn/~ly/talks/cwmt14_tut.pdf)）。一直只读不想，容易被别人的思路锁住。

## 工具

| 用途 | 工具 | 说明 |
| --- | --- | --- |
| 检索 | [Google Scholar](https://scholar.google.com/)、[Semantic Scholar](https://www.semanticscholar.org/) | 查论文、看被引和引用，Semantic Scholar 可以按高影响力引用筛选 |
| 追溯脉络 | [Connected Papers](https://www.connectedpapers.com/) | 以一篇论文为中心画出相关论文的关系图，适合找里程碑和后续工作 |
| 跟进新论文 | [arXiv](https://arxiv.org/)、[Hugging Face Papers](https://huggingface.co/papers) | 每天浏览本方向的新预印本 |
| 管理文献 | [Zotero](https://www.zotero.org/) | 免费开源，浏览器一键收藏，自动生成 BibTeX |
| 查索引和出处 | [dblp](https://dblp.org/) | CS 论文的权威书目库，查会议版本和作者发表记录 |

!!! note "Papers with Code 已经关闭"
    很多老教程推荐用 Papers with Code 查各任务的 SOTA 和代码。它已在 2025 年 7 月被 Meta 关闭，域名转向了 Hugging Face 的 Trending Papers，原有的排行榜没有保留下来（[来源](https://codesota.com/papers-with-code)）。

## 练习

- [ ] 用三遍法读 10 篇论文：每篇都做第一遍，只选 2 篇做第三遍
- [ ] 做一张领域表：每行一篇论文，列问题、方法、数据集、指标、局限，读到 20 篇以上再看局限那一列有没有重复出现的东西
- [ ] 找本方向的一篇经典论文，先自己读一遍、写下三个问题，再看 [李沐的精读视频](https://github.com/mli/paper-reading)，对比他关注的点和你的有何不同
