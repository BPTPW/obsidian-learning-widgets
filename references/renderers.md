# 渲染器选择与兼容性

1. 以目标笔记为起点，确定所属知识库与适用的 `AGENTS.md`。优先使用项目指定的渲染器和目标视图。若有迹象表明项目指定的渲染器未启用、JS 被禁用或版本不支持所需功能，查清冲突并遵循项目允许的回退；冲突无法解决时询问用户。
2. 没有指定时，只读检查实际知识库配置目录（默认 `.obsidian`，存在已知替代配置目录时用该目录）的 `community-plugins.json`。其中的插件 ID 是启用配置的线索；子目录存在只说明本地可能装过插件。需要确认版本或平台时读相关插件的 `manifest.json`，需要确认脚本开关时读相关设置或向用户确认。已有同类并且可运行的代码块可用来确认项目惯例。
3. 多个候选可用时，优先沿用目标笔记或同目录笔记的已验证惯例。没有惯例时，隔离 iframe 适合自包含 HTML，DataviewJS 适合需要继承 Obsidian 主题的卡片。两个插件争用同一围栏时，需要确认实际接管渲染的插件，或选择另一个已确认可用且无冲突的渲染器。每个组件只写一份匹配的围栏。
4. 自定义插件或版本差异影响语法时，参考已安装版本的说明或项目中已有的可运行示例，按项目指定的视图选择插件。原生 Markdown 的 HTML 支持不能替代可执行脚本的渲染器。

| 插件 ID | 代码块语言 | 运行环境与核对项 |
| --- | --- | --- |
| `dataview` | `dataviewjs` | 在宿主 DOM 中执行 JS。检查 Enable JavaScript Queries，对应 `enableDataviewJs`，可只读查看 `plugins/dataview/data.json`。缺少字段时结合该版本默认值或实际设置确认。行内 JavaScript 开关与此围栏无关。从 `dv.container` 挂载组件。 |
| `html-preview` | `html-preview` | HTML Preview 使用允许脚本的隔离 iframe。检查目标版本和视图。 |
| `html-read-edit` | `html-preview` | HTML Read and Edit 使用隔离 iframe，确认 Run scripts in pages 开关。长组件还需考虑 Embed height。 |
| `polyglot-renderer` | `html` | Polyglot Renderer 使用允许脚本的隔离 iframe。 |
| `html-blocks` | `html-block` | HTML Blocks 使用 Shadow DOM 和块内脚本作用域。使用内联脚本，并在组件根元素内查询。Shadow DOM 并非 iframe，CSS 自定义属性可从宿主继承。 |

插件文档可用于核对版本差异。[Dataview JS](https://blacksmithgu.github.io/obsidian-dataview/docs/api/intro/) · [Dataview 设置源码](https://github.com/blacksmithgu/obsidian-dataview/blob/master/src/main.ts) · [HTML Preview](https://github.com/sunshinelife83/obsidian-html-preview) · [HTML Read and Edit](https://community.obsidian.md/plugins/html-read-edit) · [Polyglot Renderer](https://community.obsidian.md/plugins/polyglot-renderer) · [HTML Blocks](https://github.com/JWCzju/html-blocks)
