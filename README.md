# M2 · When does a backup head take over?

**后备头何时接手？**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#M2) · Python 3.12 · Standard library · 标准库

删去一组注意力头，模型仍答对。再删一组，答案就错了。第二组头一直在做同一件事，还是第一组消失后才改变了写入？

A model gets the answer right after you remove one group of attention heads. Remove a second group and it fails. Was the second group doing the same work all along, or did its contribution change when the first group disappeared?

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO repair`。从移除 A 后的分差中减去同时把 B 固定在干净状态的分差。 将 `todo("repair")` 替换为你的表达式。

Find `# TODO repair` in `lab.py`. Subtract the clean-B replay margin from the margin after removing A. Replace `todo("repair")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

两个系统具有相同的交互效应，怎样查出动态修复？

How can you detect dynamic repair when interactions agree?

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
