# 第 4 章 写作、投稿与审稿

写作是做研究的一部分，不是做完之后的汇报。写不顺的地方，往往就是论证还没想清楚的地方。

## 核心观点

- **先写再做。** Simon Peyton Jones 主张把顺序从「想法、研究、写作」换成「想法、写作、研究」，因为写作会逼你聚焦，并暴露你还不懂的地方（[来源](https://people.cs.rutgers.edu/~uli/cs516/spring2020/readings/HowToWriteGreatResearchPaper.pdf)）。
- **一篇论文一个核心想法。** 他的说法是一篇论文要有一个清晰的「ping」。引言只做两件事：描述问题、列出贡献。先写贡献列表，正文的任务就是为每条贡献提供证据（[来源](https://course.ccs.neu.edu/cs7976f18/Materials/Peyton-Jones%20Slides.pdf)）。
- **大多数读者只读一遍。** Keshav 提醒，审稿人和读者多半只过第一遍，所以小标题要连贯、摘要要完整（[来源](https://classpages.cselabs.umn.edu/Fall-2018/csci8211/file_BL/Background/how-to-read-paper.pdf)）。标题、摘要、图 1 和引言值得花一半的写作时间。
- **让论文看起来像好论文。** 黄嘉斌强调论文的视觉印象，尤其是图 1 要一眼说清「你做了什么」（[来源](https://threadreaderapp.com/thread/1437443017510621185)）。陈天奇回忆写 XGBoost 论文时，在每一节插入实验来验证该节的观点，并直接在图里加箭头注释来减轻读者负担（[来源](https://www.qbitai.com/2019/07/5390.html)）。
- **避开常见的错误逻辑。** 赵鑫在分享中点名了几种审稿人反感的写法：「模型 A 好使所以用它做任务」「任务 B 没人做所以我做了」（[来源](https://cloud.tencent.com/developer/article/1603851)）。动机要来自问题本身，而不是来自工具或空白。
- **审稿是最好的写作课。** 读 NeurIPS 的审稿指南，你会发现审稿人被要求对「缺乏创新」之类的批评给出具体文献（[来源](https://neurips.cc/Conferences/2026/EvaluationsDatasetsExtendedReviewerGuidelines)）。rebuttal 时也要用同样的标准：具体、有证据、不带情绪。
- **被拒是常态。** 顶会接收率普遍不高，审稿也有很大随机性，好论文被拒一两次很普遍。把审稿意见当作免费的专家反馈，改完再投。

## Rebuttal 实操

- **写给 AC 看，而不只是写给审稿人。** Parikh、Batra 和 Lee 的核心原则是：rebuttal 要周全、直接、让审稿人和领域主席容易看懂。他们把它比作辩论赛，说服对手固然好，但更重要的是说服最终做决定的评委（[来源](https://deviparikh.substack.com/p/how-we-write-rebuttals-dc84742fece1)）。
- **先汇总，再动笔。** 把所有审稿意见拆成一条条问题，合并同类项，按重要性排序，和合作者在表格里商量好每条怎么回应，再写草稿（[来源](https://deviparikh.substack.com/p/how-we-write-rebuttals-dc84742fece1)）。
- **对 rebuttal 的作用要有合理预期。** 一位研究者在 CACM 上的文章引用研究指出，在五个近年会议里，只有约 1% 到 4.4% 的论文因 rebuttal 而结果变好（[来源](https://cacm.acm.org/?p=563985)）。认真写，但不要把全部希望押在它上面，更重要的是把审稿意见用到下一版里。

## 投稿前检查

- [ ] 用会议官方模板写作，[Overleaf](https://www.overleaf.com/) 上通常能直接找到
- [ ] 读一遍会议的 Call for Papers，确认页数限制、匿名要求和挂 arXiv 的规定，各会规定不同
- [ ] 按会议的论文检查表（如 NeurIPS checklist）逐条核对
- [ ] 截稿前至少留三天给合作者通读，留一天处理格式和补充材料

## 练习

- [ ] 在做实验之前，先写一页引言和贡献列表，每个月更新一次
- [ ] 找三篇你喜欢的论文，只看图 1 和引言最后一段，总结它们共同的写法
- [ ] 给一篇 arXiv 新论文写一份完整的模拟审稿意见，和导师或师兄师姐的看法对比
