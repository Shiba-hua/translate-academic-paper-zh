---
name: translate-academic-paper-zh
description: Translate an academic paper into a complete Chinese PDF while preserving the author's LaTeX template, figures, formulas, citations, table alignment, and layout structure. Use when asked to translate a paper or arXiv PDF into Chinese, produce a Chinese LaTeX/PDF edition, retain original figures, audit equivalence between original and translated assets or tables, or synchronize a revised translated-PDF attachment without altering the original paper record.
---

# 中文学术论文翻译与版式保真

交付可复现的中文论文译稿，而非“导读 PDF + 英文正文”。优先取得作者的 LaTeX 源码；只在副本中工作，永不改写原始归档。

本公开版只提供一种执行模式：**块级并行 + 简略模式**。所有大型文档任务都按结构块并行处理，执行者直接完成必要的翻译与验收，不输出长篇过程报告；客观质量检查不因此减少。

## “原地翻译”的定义

“原地翻译”指**直接改写 LaTeX 源码文件中的英文文本为中文**：在原 `.tex` 文件内就地替换英文段落、标题、图表文字，保留全部 LaTeX 命令、宏、公式、浮动体、表格列规格与文献结构。它**不是**：

- 双语对照 / 旁注式译文（原文与译文并存）；
- 重排重写的“导读稿”或摘要式复述；
- 只交付 PDF 而不保留可编译工程。

“原地”发生在 `translated/` 副本内；`original/` 只读不动。图内文字与二进制图片资产不参与“原地”（不翻译、不重绘）。验收以“源码已被改写 + 编译产物与源码一致可复现”为准。

## 确定范围与工程

1. 先阅读任务目录的 `AGENTS.md`、README 和工作区状态；保留用户已有改动。
2. 获取原论文 PDF，并优先下载作者源包（例如 arXiv 的 e-print/source）。解压到只读式的 `original/` 目录；在并列的 `translated/` 目录复制可编译工程。
3. 记录原文版本、来源 URL、下载日期、源文件名、构建命令和输出位置。没有作者源码时，明确标注为“PDF 重建译稿”，不要声称继承了原模板。
4. 在译稿目录写一个简短 README，说明：翻译范围、图内文字是否排除、原图保留策略、构建命令与已知环境兼容层。

## 流程分工：中文环境预检由父代理完成

中文环境配置是**父代理（派发者）的职责**，不是每个子代理各自摸索。批量翻译时，若多个子代理各自搭建
texmf/ctex 环境（批处理实践中 9/9 子代理重复踩到同一组环境问题），属于流程失败。

父代理在派发前必须完成：

1. **工具链验证**：确认 XeLaTeX、BibTeX、ctex/xeCJK 可用（一次冒烟测试即可，如编译含中文的最小文档）。
2. **逐篇中文发烟测试**：对每篇目标文档，在正文中插入几个中文字符（如摘要首句），加入
   `\usepackage[UTF8]{ctex}`，编译通过后保留环境配置、移除测试字符（或保留可注释的测试标记）——
   确认该文档的中文环境“直接可用”后才交付子代理。
3. **预置兼容层**：缺包、内核补丁（见下“本机已知环境问题”）由父代理统一放入该篇 `texmf/`；
   子代理只做翻译与编译验收，不再做环境手术。
4. **写清交付简报**：把该篇的构建命令、已知环境差异、兼容层说明写进简报，子代理照做即可。

共享兼容层：仓库维护一份 `compat-texmf/` 缓存（tcolorbox 全套、wrapfig、adjustbox、tblcompat 等），
各篇 `texmf/` 只放差异；同类问题只修一次、全局生效。

### 本机已知环境问题（2026-08 实测，父代理预检时直接套用）

- 精简 TeX Live（2025basic）预编译格式的内核（2025-11-01）缺新版 `array.sty` 依赖的
  `\tbl_save_outer_table_cols:` → **统一修法**：在 `texmf/tex/latex/tblcompat/tblcompat.sty` 恢复该函数
  定义，并在 `\usepackage{array}`/`tabu` 之前加载；不要各篇自创多种修法。
- 缺包按“先复制自 compat-texmf / 既有译稿工程，再 CTAN dtx 生成”的顺序补齐。
- 字体：本机可用 Songti SC/STSong、Hiragino Sans GB、Menlo；无 PingFang/Heiti；模板评审标尺字体
  `phvb`（TFM 缺失）用占位；Palatino/Pazo 缺失时回退 Latin Modern；ctex 抬高行距时用 `\linespread` 微调。

## 翻译规则

翻译摘要、正文、标题层级、目录、段落标题、图表标题、表头、表格说明和脚注。逐段保留原有的 `\label`、`\ref`、`\cite`、公式、算法、表格/浮动环境和文献数据库。

- 保留模型名、数据集名、基准名、协议名、软件名、缩写和参考文献题名；首次出现时可给中文释义。
- 不翻译图片内部文字，除非用户明确授权重绘图片；不修改图片二进制资产。
- 把图中信息的中文解释放在图注或正文，而不是覆盖原图。
- 翻译比较表中的通用类别值和表注，避免出现“中文正文 + 成片英文表格”的半完成交付。
- 不擅自删减段落、参考文献、附录或数学推导。中文扩缩导致页码变化是正常现象。

## 保留模板与图片

最小化导言区改动：优先沿用原 class、配色、宏、章节/表格样式和 `\includegraphics` 参数。仅在必须支持中文时补充 XeLaTeX/CJK 字体设置或兼容宏包，并把兼容改动限制在译稿副本。

不得以“看起来相近”代替原图。比较原稿与译稿的有效 `\includegraphics`：文件名、出现顺序和选项必须一致；每个可解析的图片文件必须与原稿 SHA-256 一致。

运行内置审计：

```sh
python3 scripts/audit_latex_image_integrity.py \
  --source-tex /absolute/path/original/main.tex \
  --translated-tex /absolute/path/translated/main.tex
```

若审计失败，先解释差异并修复；只有用户明确要求替换/重绘某张图片时才接受差异。

## 保持表格布局

把“表格整体位置”和“单元格对齐”分开核查。先比较原文源码和原文 PDF，再决定是否修改：

- `table`/`table*` 是否含 `\centering`，表格是自然宽度居中还是铺满栏宽；
- `tabular` 列规格是否保持一致，例如原文常用第一列 `L` 左对齐、其余 `C` 居中；
- `adjustbox`、`resizebox`、`tabularx` 或本地兼容层是否改变了盒子宽度和内部对齐；
- 中文变长只允许触发布局适配，不允许无依据地把全部列改成居中或左对齐。

运行内置结构审计：

```sh
python3 scripts/audit_latex_table_structure.py \
  --source-tex /absolute/path/original/main.tex \
  --translated-tex /absolute/path/translated/main.tex
```

结构一致不代表视觉一致。渲染原文和译文的每个表格所在页，核查左右留白、栏宽、表题位置、跨页或浮动位置；若源码相同但渲染左偏，优先检查精简宏包或兼容层，不要逐表篡改列定义。

## 构建与验收

先按原项目的引擎和工具链构建；若原工程使用 BibTeX，典型流程如下：

```sh
xelatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex
bibtex build/main
xelatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex
xelatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex
```

构建前（或验收时）先编译原稿记录基线（页数、overfull/underfull 数量、字体替代），用于区分“翻译引入”
与“原稿固有”的布局问题，不要把原稿自身就有的溢出算成翻译缺陷。常见迁移与本地化清单：

- 模板硬编码的英文标题在 `.tex` 侧本地化，不改 `.cls/.sty`：`\renewenvironment{abstract}`（摘要）、
  `\renewcommand{\refname}`（参考文献）、`\figurename/\tablename/\appendixname`、autoref 名称中文化；
  cleveref 的 `\crefformat/\Crefformat` 必须放进 `\AtBeginDocument{}`，否则会被模板覆盖。
- pdflatex → xelatex 移植：`\pdfoutput=1` 需条件化（XeTeX 无此原语）；`inputenc` 在 XeLaTeX 下被忽略
  的提示无害；`lstlisting`/`verbatim` 长中文行设置 `breakatwhitespace=false` 断行；
  ctex 抬高行距导致标题页/表格溢出时用 `\linespread` 微调恢复模板行距。
- 大文件务必分块翻译并在块边界做结构对账（见“块级并行翻译”一节）。

然后执行全部检查：

1. 在日志中检查致命错误、未定义引用和未定义文献；区分可见的 overfull/underfull 警告与可接受的字体替代。
2. 用 `pdftotext -layout` 抽查标题、摘要、正文和表格，搜索残留的整句英文；图片提取出的英文不算遗漏。
3. 用上面的审计脚本核验原图的路径、顺序、尺寸选项和校验和。
4. 渲染并检查：封面/摘要、目录、每个大表、每张图附近、章节切换页、结论和参考文献末页。版式或翻译改动较大时逐页检查。
5. 用 `pdfinfo` 记录页数、纸张和文件大小；只把验收通过的 PDF 复制到交付路径。

不要仅凭“能编译”宣称完成。最终说明应区分：已翻译的文本范围、按要求保留的图内英文、已核验的图像一致性、已运行的构建/视觉检查，以及任何剩余的非致命警告。

## 唯一执行模式：块级并行 + 简略模式

大型文档按结构块并行翻译，执行者直接完成必要的源码编辑、构建与验收，不输出长篇过程说明。简略模式不降低客观验收标准；审计脚本、结构对账、编译检查和视觉检查仍必须执行。

## 块级并行翻译

适用于大型文档（如单文件超过约 100 KB，或多文件工程）。把文档按“块”划分（一块 = 一个 `\section`、
一个文件或一个独立环境），每块派一个执行者翻译，再由父代理合并回主工程。

纪律（缺一不可）：

- 块边界必须是结构边界（`\section`/文件边界/段落空行），禁止在表格、算法、浮动体内部断开；
- 中文环境预置（ctex/texmf）由父代理统一完成，块执行者不重复搭建；
- 合并后必须做结构对账：`\label/\ref/\cite` 集合与原文 diff、`\begin{env}/\end{env}` 计数配对、
  `\input` 链完整、无重复或丢失块；
- 由于合并风险，父代理必须先完成中文环境预检、结构分块和合并后的完整对账；只有通过客观检查，块级并行结果
  才能进入最终交付。

### 实验记录 1（2026-08-19，首个数据点）

对象：LaTeXTrans（arXiv:2508.18791）与 PDFMathTranslate（arXiv:2507.03009），ACL 模板单文件论文。
工程：维护者本地实验目录；公开仓库只发布 skill、入口配置和审计脚本，不捆绑论文源文件或生成的 PDF。

- 流程：父代理环境预检（ctex 冒烟 + texmf 兼容层）→ 按顶层 `\section` 拆块（8 块 + 4 表格文件 / 10 块）
  → 主文件正文改 `\input{blocks/NN.tex}` → 每块一个执行者原地翻译（简略模式）→ 合并对账 + 编译验收。
- 结果：19 个块执行者全部完成且报告“无结构改动”；两篇 `label/ref/cite` 集合与原文一致（对账 PASS）；
  xelatex×3 + bibtex 全 0 错误、0 未定义引用；交付 PDF 11 页 / 9 页。
- 发现的坑与对策：
  1. 对账脚本正则漏 `\citep/\citet/\cref/\eqref/\autoref` 等变体会误报 FAIL——对账必须覆盖全部
     引用命令变体，不能只匹配 `\cite/\ref/\label`。
  2. `\title{}` 位于导言区（main.tex），块执行者按“不动 preamble”规则不译——导言区的可译文本
     （标题/作者注）需由父代理补译，或把标题块划入块 00 的职责。
  3. 简略模式下执行者只回一行确认，质量完全依赖父代理的客观检查兜底（对账/编译/残留英文/标题核查）；
     这也印证了“环境预置归父代理”的必要性。
- 遗留：图内文字未翻译（规则保留）；未做逐页视觉渲染检查。
- 状态：单数据点，块级并行仍保持“实验性”；累积更多批次后再评估转正。

## Zotero 同步边界

先判断用户导入 Zotero 的是原论文还是中文译稿。纯排版修复不改变作者、题名、年份、DOI、arXiv ID 等文献元数据。

- 若 Zotero 中只有原论文：保留原记录和原 PDF，不因本地译文变化更新。
- 若用户要求维护中文译稿附件：在译稿通过验收后替换该附件或添加带版本日期的新附件，绝不覆盖原论文附件。
- 无法访问用户的 Zotero 库时，交付最终 PDF 并明确说明尚未同步；不要声称已更新。

## 无源码时的降级路径

先询问是否可接受 PDF 重建。如果继续：提取可提取的原图，必要时用页面截图作为图像资产；为每张图建立位置清单并在译稿中按清单插入。仍需翻译所有可编辑文字、保留公式与引用，并在交付中明确这不是原始 LaTeX 模板的逐字译本。
