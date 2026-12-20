# Chinese Academic Paper Translation with LaTeX Fidelity

This skill is designed for academic papers, arXiv papers, and other technical documents whose source is written in LaTeX. Its goal is not to produce a Chinese reading guide, but to deliver a reproducible Chinese paper edition while preserving the structure of the original project.

## Core idea

Academic translation has two coupled parts:

1. **Language conversion**: translate editable English text such as titles, abstracts, body paragraphs, captions, table headers, and footnotes;
2. **Engineering fidelity**: keep equations, algorithms, cross-references, bibliography structure, images, tables, and LaTeX environments intact.

The skill therefore works only in a translation copy:

~~~text
original/    read-only archive of the source project
translated/  working copy for Chinese translation and compatibility edits
~~~

When the author's LaTeX source is unavailable, the result is explicitly labeled as a PDF-reconstructed translation rather than being presented as an inherited copy of the original template.

## Workflow for large documents

Large single-file or multi-file projects are divided at natural structural boundaries, such as:

- top-level \section or \section* commands;
- independent source files;
- complete tables, algorithms, or other self-contained environments.

Boundaries must not cut through the middle of a table, algorithm, or float. The overall workflow is:

~~~text
acquire and archive the source
            ↓
parent-agent Chinese toolchain preflight
            ↓
split at LaTeX structure boundaries
            ↓
parallel block translation and local checks
            ↓
parent-agent merge in source order
            ↓
structural reconciliation, build, audits, and visual checks
            ↓
reproducible Chinese PDF and translation project
~~~

### Parent-agent responsibilities

The parent agent coordinates the project and owns final acceptance. It:

- verifies XeLaTeX, BibTeX, ctex/xeCJK, and fonts;
- prepares missing packages and compatibility layers once, instead of asking every executor to repair the environment;
- chooses safe structural boundaries and creates the block manifest;
- merges block edits while preserving order, file links, and references;
- records a source baseline and performs the final build and quality checks.

### Block-executor responsibilities

Each block executor edits its assigned translation block directly:

- translate editable text in that block;
- preserve LaTeX commands, equations, labels, citations, and environments;
- run the local build or checks requested in the task brief;
- report completion and blockers concisely.

Concise handoff keeps process narration from obscuring the actual result. It does not permit skipping structural reconciliation, compilation, or visual acceptance.

## Translation boundaries

Translated by default:

- titles, abstracts, body text, and table-of-contents text;
- paragraph headings, figure captions, table captions, headers, notes, and footnotes;
- generic category values in comparison tables.

Preserved by default:

- model names, dataset names, benchmark names, protocol names, software names, and abbreviations;
- equations, algorithm environments, labels, citation commands, and bibliography structure;
- original image files, image-call order, and \includegraphics options;
- text inside figures.

Figure text becomes a separate image-editing task only when the user explicitly requests figure redrawing.

## Acceptance principles

“It compiles” is only the minimum condition, not proof of completion. Acceptance has several layers:

1. **Structure**: compare label, ref, cite, and related reference sets, environment pairing, and the \input chain;
2. **Assets**: compare active image filenames, order, options, and SHA-256 hashes;
3. **Tables**: compare table floats, centering, tabular column specifications, and adjustbox options;
4. **Build**: inspect XeLaTeX/BibTeX errors, undefined references, font substitutions, and overfull warnings;
5. **Text**: use pdftotext -layout to sample leftover full English sentences while excluding figure text, model names, and bibliography entries;
6. **Visuals**: inspect the abstract, table of contents, large tables, figure neighborhoods, section transitions, conclusion, and final reference pages.

The two audit scripts in this repository can process block-split projects containing \input or \include files:

~~~sh
python3 scripts/audit_latex_image_integrity.py \
  --source-tex /absolute/path/original/main.tex \
  --translated-tex /absolute/path/translated/main.tex

python3 scripts/audit_latex_table_structure.py \
  --source-tex /absolute/path/original/main.tex \
  --translated-tex /absolute/path/translated/main.tex
~~~

## Use

Install this repository in the Codex skills directory and invoke it in a task with:

~~~text
$translate-academic-paper-zh
~~~

A useful task brief should state:

1. where the source PDF or LaTeX package is located;
2. the translation scope and language direction;
3. where to place the PDF and compilable project;
4. whether English text inside figures should be retained;
5. the original build command and known compatibility issues.

## Repository layout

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

## License

MIT. See [LICENSE](LICENSE).


Use author sources first. If unavailable, automatically rebuild and reflow from the PDF without a separate confirmation. Report the fallback and limitations upon delivery.
