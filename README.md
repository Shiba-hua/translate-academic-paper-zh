# translate-academic-paper-zh

中文学术论文翻译与 LaTeX 版式保真 skill。
Chinese academic-paper translation and LaTeX-fidelity skill.

## 中文说明

### 功能

这个 skill 将学术论文或 arXiv LaTeX 源码翻译成可复现的中文 PDF，同时尽量保留作者原始工程的：

- LaTeX 模板、宏包和章节结构；
- 公式、算法、交叉引用和参考文献；
- 图片文件、图片调用顺序和尺寸选项；
- 表格列规格、对齐方式和浮动体结构；
- 可编译的 original/ 与 translated/ 工程副本。

默认不翻译图片内部文字，也不修改图片二进制文件；如果用户明确要求重绘图片，需要另行授权。

### 唯一执行模式

公开版只保留一种执行模式：

> **块级并行 + 简略模式**

大型文档按 \section、文件边界或独立环境切块，每块派一个执行者并行翻译。父代理负责中文环境预检、结构分块、结果合并和最终验收。执行者直接完成必要的翻译、构建和检查，不输出长篇过程报告。

简略模式只减少过程性文字，不降低客观验收标准。仍然必须执行：

- LaTeX 结构对账；
- 图片路径、顺序、选项和 SHA-256 审计；
- 表格结构审计；
- XeLaTeX/BibTeX 构建；
- 未定义引用和残留整句英文检查；
- 关键页面和版式视觉检查。

本公开版不定义其他执行模式。

### 使用

将本仓库作为 skill 安装到 Codex 的 skills 目录，然后使用：

~~~text
$translate-academic-paper-zh
~~~

典型任务简报应说明：

1. 原论文 PDF 或 LaTeX 源码位置；
2. 翻译范围和语言方向；
3. 输出 PDF 与可编译工程的位置；
4. 是否保留图片内部英文；
5. 原论文使用的构建命令或已知兼容问题。

### 目录

~~~text
SKILL.md
agents/openai.yaml
scripts/audit_latex_image_integrity.py
scripts/audit_latex_table_structure.py
LICENSE
~~~

### 设计原则

- 只在 translated/ 副本中翻译，original/ 保持只读；
- 原始图片不以“看起来相近”的替代图替换；
- 先记录原稿构建基线，再判断译文引入的版式问题；
- “能编译”不等于验收通过；
- 最终交付必须区分：已翻译文本、按规则保留的图内英文、已执行的审计和剩余警告。

## English

### What it does

This skill translates academic papers or arXiv LaTeX sources into reproducible Chinese PDFs while preserving, as far as possible:

- the original LaTeX template, packages, and section structure;
- equations, algorithms, cross-references, and bibliographies;
- image files, image-call order, and graphic options;
- table column specifications, alignment, and float structure;
- compilable original/ and translated/ project copies.

Text inside figures is not translated by default, and binary image assets are not modified. Redrawing figures requires explicit user authorization.

### The only execution mode

The public release exposes one execution mode only:

> **Block-level parallel translation + concise mode**

Large documents are split at \section boundaries, file boundaries, or independent environments. One executor is assigned to each block in parallel. The parent agent performs Chinese-toolchain preflight, structural partitioning, result merging, and final verification. Executors make the necessary edits, build checks, and validations without producing long process reports.

Concise mode reduces progress narration only; it does not reduce objective quality checks. The workflow still requires:

- LaTeX structural reconciliation;
- image path, order, option, and SHA-256 audits;
- table-structure auditing;
- XeLaTeX/BibTeX builds;
- checks for undefined references and leftover full English sentences;
- visual inspection of key pages and layout.

No alternative execution mode is defined in this public release.

### Installation and use

Install this repository as a skill in the Codex skills directory and invoke:

~~~text
$translate-academic-paper-zh
~~~

A useful task brief should state:

1. where the source PDF or LaTeX package is located;
2. the translation scope and language direction;
3. where to place the PDF and compilable project;
4. whether English text inside figures should be retained;
5. the original build command and known compatibility issues.

### Principles

- Translate only in a translated/ copy; keep original/ read-only.
- Never replace an original figure with an approximate substitute.
- Record a baseline build before attributing layout issues to translation.
- “It compiles” is not the same as “it passed verification.”
- The final handoff must distinguish translated text, figure text intentionally retained, audits performed, and remaining warnings.

## License

MIT. See [LICENSE](LICENSE).
