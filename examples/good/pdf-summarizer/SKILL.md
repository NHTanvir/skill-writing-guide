---
name: pdf-summarizer
description: Summarises a PDF into a one-page brief with the main points, figures and open questions. Use when the user asks to summarise, digest or pull the key points out of a PDF file. Don't use for filling in forms, editing PDFs or extracting tables.
---

# PDF summariser

## Steps

1. Extract the text: `python3 scripts/extract_text.py <file.pdf>`. If it exits with code 2, the PDF has no text layer; tell the user and stop.
2. Read the extracted text. Note the title, the authors and the date if they are present.
3. Write the brief using the layout in [references/brief-format.md](references/brief-format.md).
4. Quote a page number for every figure you cite. If you cannot find one, say the figure is unverified.
5. End with a short list of open questions the document leaves unanswered.

## Rules

- Keep the brief to one page. Cut detail rather than add a second page.
- Do not guess at content in sections the extractor could not read.
