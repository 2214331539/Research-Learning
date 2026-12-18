# 贡献指南

感谢你愿意参与！完整的贡献指南在站点上：[参与贡献](https://2214331539.github.io/Research-Learning/contribute/)，源文件在 [docs/contribute/index.md](docs/contribute/index.md)。这里是简要版。

## 三种最常见的贡献

1. **改错字、修链接**：在站点页面点右上角的铅笔图标，直接在 GitHub 上修改并提交 PR。
2. **指出错误或推荐资料**：[提一个 issue](https://github.com/2214331539/Research-Learning/issues/new/choose)，选择对应模板。
3. **认领一个学科**：先提「认领新学科」issue，再按 [新增一个学科](docs/contribute/new-field.md) 操作：

    ```bash
    python scripts/new_field.py <slug> <学科名> --maintainer <你的 GitHub 用户名>
    ```

## 提交前自查

```bash
pip install -r requirements.txt
mkdocs build --strict
```

- [ ] 每条观点都有出处链接
- [ ] 没有大段摘抄原文，引用不超过一两句并加引号
- [ ] 会变的信息（目录版本、截稿时间等）写了日期
- [ ] 一个 PR 只做一件事

写作细则见 [写作规范](docs/contribute/style-guide.md)。

## 许可

你提交的内容将以 [CC BY-SA 4.0](LICENSE) 发布。参与本项目即表示同意遵守 [行为准则](CODE_OF_CONDUCT.md)。
