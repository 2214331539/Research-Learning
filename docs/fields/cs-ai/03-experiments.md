# 第 3 章 实验与工程

实验的目的是以最快的速度减少不确定性，而不是把数字调高。新手最常见的浪费，是先花几周把完整系统搭好，才发现核心假设不成立。

## 核心观点

- **先做信息量最大的一步。** Steinhardt 把科研当成随机决策过程，结论是要「以最快的速度减少不确定性」：不是从易到难，而是先做最可能失败、又最快能验证的部分。他说采用这个方法前一年多没什么进展，之后平均四个月完成一个项目（[来源](https://cs.stanford.edu/~jsteinhardt/ResearchasaStochasticDecisionProcess.html)）。
- **从简单数据到真实数据。** 彭思达的流程是：先设计简单实验快速验证解法正确，再在简单数据上改进，最后才在真实数据上调好。他把改进想法的过程比作 SGD：实验结果和目标的差距就是「梯度」（[来源](https://pengsida.net/games003/GAMES003_files/week_1.pdf)）。
- **「不 work」不是汇报。** Bill Freeman 说过：别告诉我「它不行」，它当然不行（[来源](https://people.csail.mit.edu/billf/publications/How_To_Do_Research.pdf)）。要说清你做了哪些步骤来缩小问题范围。
- **每个结果都先当成假的。** Neel Nanda 的「理解心态」是：越令人兴奋的结果越可能是错的，你要是自己最严厉的批评者（[来源](https://www.greaterwrong.com/posts/jP9KDyMkchuv6tHwm/how-to-become-a-mechanistic-interpretability-researcher)）。
- **说清楚涨点从哪来。** Lipton 和 Steinhardt 的《Troubling Trends in ML Scholarship》列了几种常见问题，其中之一就是说不清性能提升的真正来源（[来源](https://queue.acm.org/detail.cfm?id=3328534)）。消融实验就是为此而做的。
- **训练有方法论。** 神经网络调不好时，先读 Karpathy 的 [A Recipe for Training Neural Networks](https://karpathy.github.io/2019/04/25/recipe/) 和 Google 的 [Deep Learning Tuning Playbook](https://github.com/google-research/tuning_playbook)，它们把「调参」变成可重复的流程。
- **每天记研究笔记。** Schulman 建议把想法、实验、图和结果都记在同一个地方（[来源](http://joschu.net/blog/opinionated-guide-ml-research.html)）。两周后你一定会忘记某个结果是怎么来的。

## 可复现性：从第一天就按投稿标准做

NeurIPS 从 2019 年起推行可复现性检查表，起因是近年的 ML 论文在实验方法上反复出现漏洞（[来源](https://arxiv.org/pdf/2003.12206)）。之后它扩展成了覆盖可复现性、透明度、伦理和社会影响的论文检查表，投稿时必须填写（[来源](https://blog.neurips.cc/2021/03/26/introducing-the-neurips-2021-paper-checklist/)）。官方建议尽早看这张表，因为它会反过来改善你做研究的方式（[来源](https://neurips.cc/Conferences/2022/PaperInformation/PaperChecklist)）。

把它变成日常习惯，大致是下面几条：

| 要求 | 日常做法 |
| --- | --- |
| 结果可以被重跑 | 代码用 Git 管理，每个实验记下对应的 commit |
| 配置可以追溯 | 超参数写进配置文件，不要只改代码里的常量 |
| 结论不依赖运气 | 关键结果跑多个随机种子，报告均值和方差 |
| 比较是公平的 | 基线和你的方法用同样的调参预算和数据划分 |
| 过程看得见 | 用 TensorBoard、Weights & Biases 等工具记录曲线，不要只记最终数字 |

## 练习

- [ ] 在本方向挑一个有代码的工作，把结果复现到接近原文，记录所有和原文不一致的地方
- [ ] 动手前写下你的项目最可能失败的三个环节，先用一两天验证最危险的那个
- [ ] 开一个实验日志，每次实验记下「假设、配置、结果、结论」四项
