# 贡献指南（CONTRIBUTING）

感谢你愿意参与 **Research 自救指南** 的开源共建！完整版规则与写作指引请阅读线上文档：[参与贡献与开源规则](https://2214331539.github.io/Research-Learning/contribute/)（源文件位于 [docs/contribute/index.md](docs/contribute/index.md)）。下面是快速上手清单。

## 一、开源许可与核心规则

1. **许可协议**：你提交的原创内容将以 [CC BY-SA 4.0](LICENSE) 发布（署名-相同方式共享）。引用的外部论文、博客、课程版权归原作者所有。
2. **一手溯源**：外部事实、数据和特定学者观点须附原始出处链接，引用原文每次不超过一两句并加引号；严禁搬运付费教材、闭源课程或大段洗稿。
3. **AI 辅助边界**：允许用 AI 辅助润色、排版或检索线索，但**禁止直接粘贴未经人工核实的内容**；提交者需亲自确认所有链接可访问、事实与案例准确。
4. **时效与中立**：会变的信息（如 CCF 目录版本、会议规则）请注明日期；保持中立客观，遵守 [行为准则](CODE_OF_CONDUCT.md)。

## 二、常见参与方式

1. **改错字、修失效链接**：在线上页面点击右上角铅笔图标，直接在 GitHub 网页编辑并提交 PR。
2. **纠错或推荐资料**：前往 [Issues](https://github.com/2214331539/Research-Learning/issues/new/choose) 选择对应模板。
3. **扩写章节或补充案例**：Fork 本仓库，遵循 [写作规范](docs/contribute/style-guide.md) 修改并提交 PR。
4. **认领新学科**：先提「认领新学科」Issue，再使用内置脚本生成六页骨架（详见 [新增一个学科](docs/contribute/new-field.md)）：

    ```bash
    python scripts/new_field.py <slug> <学科名> --maintainer <你的 GitHub 用户名>
    ```

## 三、提交前本地检查

```bash
pip install -r requirements.txt
mkdocs serve            # http://127.0.0.1:8000 实时预览
mkdocs build --strict   # 严格检查导航、内部链接与锚点
```

- [ ] 符合 [写作规范](docs/contribute/style-guide.md)（讲解式写法，而非干瘪观点列表）
- [ ] 外部观点与数据均有可访问的一手出处链接
- [ ] 无大段摘抄，无未经核验的 AI 生成内容
- [ ] 时效性信息标注了版本或日期
- [ ] `mkdocs build --strict` 零警告通过，且一个 PR 只做一件事
