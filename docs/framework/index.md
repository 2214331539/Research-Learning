# 科研的四层结构

把科研看成四层：

- **产出层**回答「做出什么」
- **过程层**回答「怎么推进」
- **能力层**回答「靠什么做」
- **心态与环境层**回答「靠什么撑下去」

图中箭头表示「支撑」：下层支撑上层。心态崩了，能力就练不上去；能力不够，过程就转不起来；过程不对，产出就站不住。

```mermaid
flowchart BT
    subgraph L1["产出层：做出什么（一篇论文 = 一个能让同行相信的新认知）"]
        direction LR
        O1[新问题] --- O2[新方法] --- O3[新证据与评测] --- O4[新系统与工具]
    end
    subgraph L2["过程层：怎么推进"]
        direction LR
        P1[建立视野] --> P2[选题] --> P3[探索] --> P4[验证] --> P5[提炼与写作] --> P6[发表与反馈]
        P4 -. 假设不成立 .-> P2
    end
    subgraph L3["能力层：靠什么做"]
        direction LR
        A1["技能<br/>反馈：分钟到天"] --> A2["能力<br/>反馈：数周"] --> A3["品味<br/>反馈：数月到数年"]
    end
    subgraph L4["心态与环境层：靠什么撑下去"]
        direction LR
        M1[动机] --- M2[抗压] --- M3[导师与合作者] --- M4[长期节奏]
    end
    L4 --> L3 --> L2 --> L1
```

## 这个框架从哪来

它综合了几位作者的拆法：

- **过程层**参考了彭思达的科研流程：建立领域视野、初始化课题、迭代方案、撰写论文（[来源](https://pengsida.net/files/research_topic_selection.pdf)），以及 Neel Nanda 的四阶段：选题、探索、理解、提炼（[来源](https://www.greaterwrong.com/posts/jP9KDyMkchuv6tHwm/how-to-become-a-mechanistic-interpretability-researcher)）。
- **能力层**参考了 Neel Nanda 按反馈速度给科研技艺分类的方法，详见 [技能、能力、品味、心态](skills-and-taste.md)。
- **心态与环境层**来自 [Hamming](https://www.cs.virginia.edu/~robins/YouAndYourResearch.html)、[Nielsen](https://michaelnielsen.org/blog/principles-of-effective-research/) 和 [Karpathy](https://karpathy.github.io/2016/09/07/phd/) 的文章。

## 怎么用它诊断自己

| 症状 | 卡在哪一层 | 去读 |
| --- | --- | --- |
| 不知道做什么 | 过程层：选题 | 学科篇第 2 章 |
| 代码跑不通、实验做不出来 | 能力层：技能 | 学科篇第 3 章 |
| 做了很多实验，讲不清贡献 | 产出层 | 学科篇第 4 章 |
| 不知道哪个方向值得继续 | 能力层：品味 | [科研品味](../general/taste.md) |
| 不想打开电脑 | 心态与环境层 | [读博与人生](../general/phd-and-life.md) |

问题出在不同的层，解法也完全不同。

## 框架是学科无关的

四层结构对所有实证学科都成立。不同学科的差别主要在过程层的具体做法，比如 CS 的「实验」是跑代码，生物的「实验」是湿实验；也在产出层的发表文化上，比如 CS 以会议为主，生物和化学以期刊为主。所以本书把这些放进学科篇，每个学科单独写。
