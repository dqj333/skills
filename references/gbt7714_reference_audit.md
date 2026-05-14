# GB/T 7714 Reference Audit Workflow

Use this when a Chinese thesis check includes reference authenticity, relevance, DOI removal, citation coverage, or GB/T 7714-2015 restructuring.

## Inputs

- School thesis writing specification, especially the reference section.
- Thesis DOCX/PDF.
- Optional prior-year thesis sample. Use it only for ambiguous layout conventions, not as authority over the school rule.

## Authority Order

1. School specification.
2. GB/T 7714-2015 reference rules cited by the school.
3. Publisher, DOI, journal, university repository, CNKI/Wanfang/VIP, official conference, or library metadata.
4. Prior-year samples only when the school specification is silent.

If the school examples omit DOI, remove DOI fields even if the publisher metadata contains them. Do not invent metadata that cannot be verified.

## Reference Extraction

For DOCX files, extract:

- Reference heading location.
- Each numbered reference item.
- All in-text citation marks, including ranges such as `[11-15]` and Chinese comma lists such as `[3，5，16]`.
- Existing document type marks such as `[J]`, `[D]`, `[M]`, `[R]`, `[EB/OL]`.

Check that every listed reference is cited in the body and that every body citation points to an existing reference item.

## Authenticity Check

For each reference:

- Search exact title first.
- Prefer publisher pages, journal pages, DOI landing pages, Crossref, CNKI/Wanfang/VIP, university repositories, or Google Scholar-like bibliographic records.
- Record status as:
  - `verified`: title, authors, venue, year, and major bibliographic fields match.
  - `partially verified`: source exists but one or more fields differ.
  - `not publicly verified`: exact source cannot be found in accessible records.
  - `replace recommended`: source appears fabricated, irrelevant, non-public, or conflicts with school rules.

Never state a reference is real if it was not actually verified.

## Relevance Check

Classify relevance to the thesis topic:

- `direct`: supports the exact topic, method, system, algorithm, or domain.
- `related`: supports background, enabling technology, or adjacent method.
- `weak`: only broadly connected.
- `unrelated`: should be replaced.

For a bus dispatching system thesis, direct references include bus scheduling, bus holding, dynamic dispatch, demand-responsive transit, real-time bus information, public transport operations, and intelligent bus dispatch systems. Generic software framework references are usually weak unless the school or advisor requires them.

## GB/T 7714 Type Classification

Use the document type that matches the source, not the draft's existing mark:

- `[J]`: journal article or article in a continuing publication.
- `[D]`: dissertation or thesis.
- `[M]`: monograph/book.
- `[C]`: conference proceedings or conference paper when cited as proceedings.
- `[R]`: report. Use cautiously; many schools discourage unpublished reports.
- `[S]`: standard.
- `[P]`: patent.
- `[EB/OL]`: online electronic resource. Include access date only if required by school rules.

When the school requirement says reference items follow GB/T 7714-2015 and its examples omit DOI, use the school example style and remove DOI.

## Formatting Patterns

Keep punctuation consistent. Common school-friendly patterns:

- Journal article:
  `[n] Author. Title[J]. Journal, year, volume(issue):start-end.`
- Chinese journal article:
  `[n] 作者. 题名[J]. 刊名，年，卷(期):起-止页码.`
- Dissertation:
  `[n] 作者. 题名[D]. 保存地: 保存单位，年份.`
- Book:
  `[n] 作者. 书名[M]. 出版地: 出版者，年份:起-止页码.`
- Online resource if allowed:
  `[n] 作者. 题名[EB/OL]. (发布日期)[引用日期]. URL.`

For English author names, keep the style already used in the thesis unless the school specifies otherwise. For Chinese references, use Chinese punctuation around year/volume if the school examples do so.

## Replacement Rules

Replace a reference when:

- The exact source cannot be verified and a verified source with the same role is readily available.
- It is irrelevant to the thesis topic.
- It is a non-public report, product manual, textbook, national standard, or web source disallowed by the school, unless the thesis genuinely requires it and the school permits it.

When replacing:

- Preserve citation numbering if possible.
- Update the body citation context so the new reference still supports the sentence.
- Report exactly which original item was replaced and why.

## DOCX Editing

- Edit a copy unless the user explicitly asks to overwrite.
- Use structured DOCX APIs.
- Preserve reference paragraph hanging indents, fonts, and line spacing already established by the format check.
- After editing, verify:
  - Reference count.
  - No unwanted DOI remains.
  - No disallowed source type remains.
  - Citation coverage still matches the reference list.
  - Changed references are still relevant to the cited body sentences.
