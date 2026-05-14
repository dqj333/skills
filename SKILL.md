---
name: thesis-format-checker
description: Check and revise Chinese undergraduate or graduate thesis/dissertation drafts against a school's formatting requirements and optional prior-year thesis samples. Use when the user provides or plans to provide a school thesis format document, their thesis draft, and optionally previous accepted thesis examples, and asks to inspect or fix fonts, font sizes, headings, margins, spacing, tables, figures, page numbers, cover/front matter, references, appendices, required content sections, reference authenticity/relevance, GB/T 7714 reference formatting, DOI removal, or other thesis format/content compliance issues in DOCX/PDF/manuscript files.
---

# Thesis Format Checker

## Core Workflow

1. Collect inputs:
   - Required: school thesis format requirements document.
   - Required: user's thesis draft, preferably `.docx` when in-file edits are requested.
   - Optional: one or more previous accepted thesis files as style references.
   - Ask only when a required file is missing, the school rules are contradictory, or the requested edit target is not clear.

2. Convert inputs into an actionable standard:
   - Extract explicit requirements from the school document first.
   - Use prior-year samples only as secondary evidence for ambiguous or missing details.
   - Separate hard requirements from inferred conventions. Label inferred conventions clearly in the report.
   - Read `references/checklist.md` when building the inspection checklist.
   - Read `references/gbt7714_reference_audit.md` when checking reference authenticity, relevance, citation coverage, DOI removal, or GB/T 7714 formatting.

3. Inspect the draft:
   - For `.docx`, run `scripts/inspect_docx_format.py <draft.docx> --output <report.json>` to get a structured snapshot of margins, styles, paragraph formatting, fonts, tables, images, headers, and footers.
   - For PDF-only drafts, inspect visually and textually, but tell the user exact in-file editing is limited unless a DOCX/source file is available.
   - Compare the draft against the school requirements, then against optional prior-year samples for unclear areas.
   - For references, extract every reference item and in-text citation, classify each item by the school's GB/T 7714 category, verify whether the source can be found in credible databases or publisher pages, and flag unverifiable or weakly related items before rewriting.

4. Fix the document:
   - Prefer editing a copy unless the user explicitly asks to overwrite the original. If they explicitly asked to change the original file, preserve a backup when practical.
   - Use structured DOCX APIs or document tooling rather than ad hoc text replacement.
   - Preserve thesis content, citations, equations, figures, captions, tables, and field codes unless the requirement explicitly calls for a change.
   - Apply consistent style-level fixes where possible, then repair local overrides only where needed.
   - Do not silently invent missing academic content. If a required section is missing, insert a clear placeholder only if the user requested content scaffolding; otherwise report it.

5. Verify:
   - Re-run `inspect_docx_format.py` after edits for `.docx`.
   - Render or visually inspect representative pages: cover, abstract, table of contents, first main-text page, heading hierarchy page, table/figure page, references, appendix.
   - Provide a concise change report with fixed items, remaining issues, and ambiguities that need user/school confirmation.

## Editing Rules

- Treat the school requirement document as authoritative over previous samples.
- Treat previous samples as references for layout patterns, not proof of current requirements.
- Preserve the original language and academic meaning unless asked to rewrite content.
- Keep Chinese thesis conventions in mind: songti/heiti/kaiti/fangsong, Chinese font sizes such as 小四/五号, heading levels, line spacing, first-line indents, bibliography style, figure/table caption placement, and front-matter ordering.
- When font names differ across systems, map cautiously and report the mapping, for example SimSun for 宋体 or SimHei for 黑体.
- Do not claim 100% compliance if PDF rendering, field updates, Word-only pagination, or school-specific templates cannot be verified locally.

## Common Deliverables

- Revised thesis file, usually a corrected `.docx`.
- Format compliance report:
  - `Fixed`: changes made in the document.
  - `Needs confirmation`: unclear or conflicting rules.
  - `Not changed`: issues that require author content decisions.
  - `Verification`: scripts/rendering/manual checks performed.

## Failure Cases

- If only PDF is provided and in-file editing is required, ask for the editable source file.
- If the requirement document is scanned or image-only, OCR it first; if OCR quality is poor, ask for a clearer file or permission to proceed with uncertainty.
- If a prior-year sample conflicts with the school requirement, follow the school requirement and mention the conflict.
- If a requested change could damage citations, equations, cross-references, or generated tables of contents, make a backup and verify those fields after editing.
