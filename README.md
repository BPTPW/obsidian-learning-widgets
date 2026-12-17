# Obsidian Learning Widgets

为 Obsidian 课程笔记生成交互式学习组件的 Codex Skill。编写、整理或扩充笔记时，Codex 会判断哪些知识点适合动手探索、分步演示或答案验证，并将可运行的组件插入相关段落，保留原有讲解和推导。

组件使用原生 HTML、CSS、JavaScript 和按需使用的 SVG。统一的卡片样式支持 Obsidian 主题、浅色和深色模式，以及移动端窄屏。生成后的代码块自包含，可离线运行。

## 安装到 Codex

下载或克隆本仓库，在仓库根目录执行：

```sh
skill_dir="${CODEX_HOME:-$HOME/.codex}/skills/obsidian-learning-widgets"
mkdir -p "$skill_dir"
cp -R SKILL.md assets references scripts "$skill_dir/"
```

更新时可以重新运行以上命令。Codex 可在相关笔记任务中自动选择这个 Skill，也可通过 `$obsidian-learning-widgets` 显式调用。

## 在 Obsidian 知识库中使用

1. 启用下表中的一个社区插件，并确认它允许执行对应代码块中的 JavaScript。
2. 将 [AGENTS.md 模板](assets/AGENTS.md) 复制到知识库根目录，或将其中的条目合并到现有的 `AGENTS.md`。如果知识库已有固定的渲染器，可以在该文件里写明插件及代码块语言。
3. 在 Codex 中打开知识库并指定要编辑的 Markdown 笔记。Codex 会优先采用项目约定，其次参考已启用的插件和现有笔记。

例如，在 Codex 中输入：

> 用 $obsidian-learning-widgets 整理「数字逻辑/卡诺图.md」。保留格雷码排序和圈组化简的讲解，并加一个可以切换最小项、检查填图结果的练习。

### 受支持的渲染器

| Obsidian 插件 | 代码块语言 | 设置 |
| --- | --- | --- |
| Dataview | `dataviewjs` | 启用 **Enable JavaScript Queries** |
| HTML Preview | `html-preview` | 使用支持内联脚本的版本 |
| HTML Read and Edit | `html-preview` | 启用 **Run scripts in pages** |
| Polyglot Renderer | `html` | 使用其 HTML 围栏渲染 |
| HTML Blocks | `html-block` | 使用其块内脚本渲染 |

HTML Preview 与 HTML Read and Edit 共用 `html-preview` 围栏。若两者同时启用，需确认实际处理该围栏的插件。版本差异和配置识别规则见[渲染器兼容说明](references/renderers.md)。

## 运行参考组件

在仓库根目录运行下列命令。脚本只使用 Python 3.9 或更高版本的标准库，输出完整 Markdown 代码块。复制输出并粘贴到 Obsidian 笔记中，再切到插件支持的视图。

```sh
python3 scripts/build_widget.py karnaugh --renderer dataviewjs
```

把 `karnaugh` 换成下表其他示例名，把 `dataviewjs` 换成所用插件的代码块语言。

| 示例 | 学习交互 |
| --- | --- |
| [`karnaugh`](assets/examples/karnaugh.html) | 切换最小项，检查漏选和多选，按需查看圈组与化简。 |
| [`quadratic`](assets/examples/quadratic.html) | 调整二次项系数，对比曲线的开口、宽窄和退化情形。 |
| [`insertion-sort`](assets/examples/insertion-sort.html) | 前进、回退和重置，观察每次插入及有序前缀变化。 |
| [`multiple-choice`](assets/examples/multiple-choice.html) | 检查二分查找的前提条件，获得选项反馈并按需查看解析。 |

## 维护与扩展

- [`SKILL.md`](SKILL.md) 定义何时生成组件、如何选择渲染方式，以及需要按需读取哪些参考材料。
- [UI 设计系统](references/ui-design.md) 与 [共享 CSS](assets/widgets.css) 定义字体、间距、深浅色主题及基础控件。生成时把样式内联到代码块，并按学科需求补充局部布局。
- [组件实现规范](references/implementation.md) 和 [教学模式](references/patterns.md) 说明挂载、状态隔离和教学反馈的设计方式。
- 新增示例可参考 [`assets/examples/`](assets/examples/)，使用独立的 `.olw-widget` 根和接收根元素的初始化函数。组装脚本会自动发现该目录中的新增 HTML 示例。
