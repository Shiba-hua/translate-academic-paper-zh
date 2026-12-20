# 中文学术论文翻译与版式保真

这个 skill 面向学术论文、arXiv 论文和其他以 LaTeX 为源文件的技术文档。它的目标不是生成一份“中文导读”，而是在保留原始工程结构的前提下，交付一份可以重新编译、检查和复现的中文论文译稿。

## 核心原理

学术论文翻译同时包含两类工作：

1. **语言转换**：把标题、摘要、正文、图表标题、表头、脚注等可编辑英文文本翻译成中文；
2. **工程保真**：保证公式、算法、交叉引用、文献、图片、表格和 LaTeX 结构不因翻译而丢失或错位。

因此，skill 只在译稿副本中工作：

~~~text
original/    原始论文工程，只读归档
translated/  中文译稿工程，所有翻译和兼容修改发生在这里
~~~

没有作者 LaTeX 源码时，流程会明确标注为 PDF 重建译稿，不把重建工程描述成原始模板的继承版本。

## 大型文档的工作流

大型单文件或多文件工程按自然结构切成多个块，例如：

- 顶层 \section 或 \section*；
- 独立的源文件；
- 独立的表格、算法或其他完整环境。

块边界不能落在表格、算法或浮动体的中间。整体流程如下：

~~~text
获取并归档原稿
        ↓
父代理完成中文工具链预检
        ↓
按 LaTeX 结构切块
        ↓
各块执行者并行翻译和必要的局部构建
        ↓
父代理按原顺序合并
        ↓
结构对账、编译、审计和视觉检查
        ↓
交付可复现的中文 PDF 与译稿工程
~~~

### 父代理负责什么

父代理是工程协调者和最终验收者，负责：

- 检查 XeLaTeX、BibTeX、ctex/xeCJK 和字体是否可用；
- 统一准备缺失宏包和兼容层，避免每个执行者重复处理环境问题；
- 选择安全的结构边界并建立块清单；
- 合并块级修改，保持顺序、文件链和引用关系；
- 记录原稿基线，并完成最终构建和质量检查。

### 块执行者负责什么

块执行者直接编辑自己负责的译稿块：

- 翻译该块中的可编辑文本；
- 保留 LaTeX 命令、公式、标签、引用和环境；
- 按任务简报执行必要的局部编译或检查；
- 用简短消息报告完成情况和阻塞问题。

简短交付是为了避免大量过程性文字淹没真正结果，并不意味着可以跳过结构对账、编译或视觉验收。

## 翻译边界

默认翻译：

- 标题、摘要、正文和目录文本；
- 段落标题、图题、表题、表头、表注和脚注；
- 比较表中的通用类别值。

默认保留：

- 模型名、数据集名、基准名、协议名、软件名和缩写；
- 公式、算法环境、标签、引用命令和参考文献结构；
- 原始图片文件、图片调用顺序和 \includegraphics 选项；
- 图片内部文字。

图片内部文字只有在用户明确要求重绘时才进入另一个单独的图像编辑任务。

## 验收原理

“能够编译”只是最低条件，不等于翻译完成。验收分成几层：

1. **结构层**：检查 \label、\ref、\cite 等引用集合，环境配对和 \input 链；
2. **资产层**：比较有效图片调用的文件名、顺序、选项和 SHA-256；
3. **表格层**：比较 table 浮动体、居中属性、tabular 列规格和 adjustbox 选项；
4. **构建层**：检查 XeLaTeX/BibTeX 错误、未定义引用、字体替代和 overfull 警告；
5. **文本层**：用 pdftotext -layout 抽查残留整句英文，同时排除图片文字、模型名和参考文献；
6. **视觉层**：检查摘要、目录、大表、图附近、章节切换页、结论和参考文献末页。

仓库中的两个审计脚本可以直接处理包含 \input 或 \include 的分块工程：

~~~sh
python3 scripts/audit_latex_image_integrity.py \
  --source-tex /absolute/path/original/main.tex \
  --translated-tex /absolute/path/translated/main.tex

python3 scripts/audit_latex_table_structure.py \
  --source-tex /absolute/path/original/main.tex \
  --translated-tex /absolute/path/translated/main.tex
~~~

## 使用

把本仓库安装到 Codex 的 skills 目录，并在任务中调用：

~~~text
$translate-academic-paper-zh
~~~

任务简报最好说明：

1. 原论文 PDF 或 LaTeX 源码的位置；
2. 翻译范围和语言方向；
3. 输出 PDF 与可编译工程的位置；
4. 是否保留图片内部英文；
5. 原论文构建命令和已知兼容问题。

## 文件结构

~~~text
SKILL.md
agents/openai.yaml
scripts/audit_latex_image_integrity.py
scripts/audit_latex_table_structure.py
scripts/latex_sources.py
README.md
README-zh.md
README-en.md
LICENSE
~~~

## 许可证

MIT，见 [LICENSE](LICENSE)。


默认优先从作者源码重建。没有可用源码时直接按 PDF 重建并重排，无须另行确认，交付时统一说明。
