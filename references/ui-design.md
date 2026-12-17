# 学习组件 UI 设计系统

生成组件时从 [widgets.css](../assets/widgets.css) 复用变量和控件。每张卡承载一个学习任务，通常依次呈现题目或探索目标、图形或选项、操作及结果。标题只出现一次；邻近正文已提供充分上下文时可省略重复的副标题。

## 视觉规则

| 项 | 默认设计 |
| --- | --- |
| 字体 | 继承 Obsidian 界面字体或系统字体。正文约 15 px，按可用空间缩放的标题约 18–22 px，辅助说明 13.5 px。数值用等宽数字，坐标与代码数据可用等宽字体。 |
| 间距 | 4、8、12、16、24 px 级距。卡片内边距随可用宽度变化，控件间距小于内容分组间距。 |
| 形状 | 外框 16 px 圆角、1 px 细边框。控件与绘图区约 10 px 圆角。使用单层卡片和必要的局部边界。 |
| 颜色 | 中性底面、文字和边框。重点操作、选中状态、曲线可用同一强调色，正误反馈用少量语义色与明示文案。色块轻量，避免渐变和厚重阴影。 |
| 焦点与尺寸 | 可键盘操作，显示清晰焦点。按钮、选项和主要输入区至少 44 CSS px 高；窄屏优先折行。SVG 通过 `viewBox` 缩放。 |

## 控件约定

| 类名 | 标记及状态 |
| --- | --- |
| `.olw-widget`、`.olw-stack`、`.olw-row` | 用根类隔离样式。用栈划分内容区，操作行可以折行。 |
| `.olw-title`、`.olw-lead`、`.olw-label`、`.olw-note`、`.olw-number` | 标题、探索目标、控件标签、辅助说明和可比较数值。 |
| `.olw-button`、`.olw-button--primary` | 使用原生按钮。每组通常只有一个强调操作；上一步、重置等用默认按钮。不可用用 `disabled`。 |
| `.olw-tag` | 展示进度、选中计数等实用状态。可用 `data-state="active"`。 |
| `.olw-cell` | 用于可操作的数据单元。切换按钮用 `aria-pressed` 并保留可见的 0/1 或相应文本。 |
| `.olw-option`、`.olw-fieldset` | 用 `label` 包裹原生单选框，以 `fieldset` 和 `legend` 标注题组。独立题目可各自使用 `form` 隔离单选组；在限制表单的 iframe 内直接绑定按钮事件。 |
| `.olw-range` | 使用原生范围控件、可见标签和数值。拖动时刷新图形，无需播报每个采样点。 |
| `.olw-feedback`、`.olw-explanation` | 反馈区写原因，按需用 `role="status"`。用 `data-state="good"` 或 `"warn"` 呈现结果；完整解析用初始折叠的 `details`。 |
| `.olw-figure`、`.olw-axis`、`.olw-gridline`、`.olw-mark`、`.olw-svg-label` | 用 SVG 表达坐标、数据关系、路径和过程。优先清楚的刻度、标注和线型，并提供文本说明或可访问名称。 |

## 复用与验证

- 将 CSS 放在最终围栏内。DataviewJS 把样式和标记放进 `dv.container` 的局部挂载点，初始化显式接收根元素。HTML 插件在围栏里内联样式、标记与脚本。保留通用的类名；自定义 CSS 使用专属根类限制作用域。
- 可用标准库脚本组装现有示例。运行 `python3 scripts/build_widget.py quadratic --renderer dataviewjs` 可得到完整的 Markdown 代码块；HTML 模式传 `html-preview`、`html` 或 `html-block`。从 Skill 根目录执行，或使用脚本绝对路径。面向新课程内容时调整模板逻辑和文案，检查围栏与渲染器匹配。
- 宿主与 Shadow DOM 优先从 Obsidian 继承背景、文字、边框、强调色和字体变量。`.theme-light`、`.theme-dark` 对应宿主的主题配色。隔离 iframe 使用系统深浅色与内建配色，不访问父文档。无网络字体、外链样式、图形库和运行时依赖。
