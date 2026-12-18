# Research 自救指南

一份由社区共建的科研入门指南。它先给出一个认识科研的框架，再按学科填充具体内容，帮你在导师给题之前，看清科研这件事的全貌。

**在线阅读：** <https://2214331539.github.io/Research-Learning/>

## 内容

| 部分 | 内容 | 状态 |
| --- | --- | --- |
| 总框架 | 科研的四层结构：产出、过程、能力、心态与环境 | 初版完成 |
| 通用篇 | 科研品味、与导师和合作者协作、读博与人生 | 初版完成 |
| 学科篇 · CS / AI / Data | 学术常识、读论文、选题、实验、写作、资料库 | 初版完成 |
| 学科篇 · 生物 | 同上 | 招募中 |
| 学科篇 · 化学 | 同上 | 招募中 |
| 学科篇 · 物理 | 同上 | 招募中 |

每个学科篇都实现同一套六页结构，新学科可以用一条命令生成骨架，见 [新增一个学科](docs/contribute/new-field.md)。

## 参与贡献

- 发现错误或失效链接：[提一个 issue](https://github.com/2214331539/Research-Learning/issues/new/choose)
- 推荐好资料：提一个「资料推荐」issue
- 为你的学科写一套内容：先提「认领新学科」issue，再看 [新增一个学科](docs/contribute/new-field.md)

完整规则见 [贡献指南](CONTRIBUTING.md)。

## 本地预览

```bash
pip install -r requirements.txt
mkdocs serve
```

浏览器打开 <http://127.0.0.1:8000>。

## 目录结构

```text
.
├── docs/
│   ├── index.md              # 前言
│   ├── framework/            # 总框架（学科无关）
│   ├── general/              # 通用篇（学科无关）
│   ├── fields/               # 学科篇，每个学科一个目录
│   │   ├── cs-ai/
│   │   ├── biology/          # 招募中
│   │   └── ...
│   └── contribute/           # 贡献指南、写作规范、新增学科
├── templates/field/          # 学科篇的六页模板
├── scripts/new_field.py      # 生成新学科骨架的脚本
└── mkdocs.yml                # 站点配置与导航
```

## 致谢

本项目的形式参考了 [CS 自学指南](https://csdiy.wiki/)。内容提炼自许多前辈公开分享的文章、课程和讲座，出处都列在各页面和资料库中。

## 许可

内容采用 [CC BY-SA 4.0](LICENSE) 许可。引用的外部资料版权归原作者所有。
