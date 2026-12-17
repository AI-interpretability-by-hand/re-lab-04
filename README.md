# 04 · Reading next-token predictions at intermediate layers

**从中间层读出下一词**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#04) · Python 3.12 · Standard library · 标准库

上章的助手在注意力之后倾向「有」，经过 MLP 却说了「无」。我们能从那一刻的向量预见这次翻转吗？

After attention the archive assistant favors Yes. After the MLP it says No. Could a reader of the intermediate state have predicted that reversal?

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO a`。在 y=0 上用 x=1 与 x=2 两点的输出估计仿射解码器的 x 斜率。 将 `todo("a")` 替换为你的表达式。

Find `# TODO a` in `lab.py`. Fit the x slope of the affine decoder with outputs at x=1 and x=2 for y=0. Replace `todo("a")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

为什么两个测试点的拟合误差不同？

Why do the two test points have different errors?

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
