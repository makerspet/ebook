# Translating the e-book: brief for all languages

The English edition is `book/NN-*.md`. Each translation lives in `book/<folder>/` with the same file
names, plus `template.html` (cover, copyright page, contents), `edition.txt` and `GLOSSARY.md`.
The Spanish edition, `book/es/`, is a finished worked example: compare it with the English when in
doubt about what to translate and what to keep. The book is by Ilia O., author of the Maker's Pet
robot kit, and speaks in his first person.

Build: `py tools\build.py --lang <folder>` writes `build\ebook-<folder>-draft.pdf`. Translators
don't run the build; the lead does, after all files of a language are in.

## Editions

| Language | Folder | `<html lang>` | Address the reader | Appendix heading |
|---|---|---|---|---|
| French | `fr` | `fr` | vous | `# Annexe A. ...` |
| German | `de` | `de` | du | `# Anhang A. ...` |
| Italian | `it` | `it` | tu | `# Appendice A. ...` |
| Portuguese (Brazil) | `pt-br` | `pt-BR` | você | `# Apêndice A. ...` |
| Turkish | `tr` | `tr` | polite plural imperative (-in/-ın: "Takın") | `# Ek A. ...` |
| Chinese (Simplified) | `zh` | `zh-Hans` | 你 | `# 附录 A. ...` |
| Japanese | `ja` | `ja` | です/ます style | `# 付録 A. ...` |
| Thai | `th` | `th` | neutral-polite, no particles like ครับ/ค่ะ | `# ภาคผนวก A. ...` |
| Polish | `pl` | `pl` | ty (imperative "Podłącz") | `# Dodatek A. ...` |
| Ukrainian | `uk` | `uk` | ви (imperative "Під'єднайте") | `# Додаток A. ...` |
| Czech | `cs` | `cs` | vy (imperative "Připojte") | `# Příloha A. ...` |
| Romanian | `ro` | `ro` | dumneavoastră imperative ("Conectați") | `# Anexa A. ...` |
| Dutch | `nl` | `nl` | je/jij | `# Bijlage A. ...` |
| Greek | `el` | `el` | polite plural imperative ("Συνδέστε") | `# Παράρτημα A. ...` |
| Hungarian | `hu` | `hu` | te (tegező) | `# A függelék. ...` (letter first) |
| Bulgarian | `bg` | `bg` | вие (imperative "Свържете") | `# Приложение A. ...` |
| Korean | `ko` | `ko` | polite 해요체 / 하세요 | `# 부록 A. ...` |
| Vietnamese | `vi` | `vi` | bạn | `# Phụ lục A. ...` |
| Hindi | `hi` | `hi` | आप | `# परिशिष्ट A. ...` |
| Chinese (Traditional, Taiwan) | `zh-hant` | `zh-Hant` | 你; Taiwan terms (程式, 軟體, 檔案, 網路) | `# 附錄 A. ...` |
| Arabic | `ar` | `ar` (RTL via style.css; no `dir` attribute) | Modern Standard Arabic, imperative | `# الملحق A. ...` |
| Hebrew | `he` | `he` (RTL via style.css; no `dir` attribute) | gender-neutral infinitive instructions ("לחבר את...") | `# נספח A. ...` |

Chapter headings keep the number and period: `# 1. <title>`. Appendix letters stay Latin A–D, with
a space before the letter, exactly as in the table (the build splits the number off at that point).

Scripts without spaces between words (Chinese, Japanese, Thai): write each paragraph, list item and
callout body on ONE line; a line break inside a paragraph prints as a stray space.

Right-to-left editions (Arabic, Hebrew): write the text normally; the build keeps code blocks,
commands, URLs and file names left-to-right. Keep Western digits (0–9) everywhere. Inline Latin
terms (ROS 2, ESP32, **Upload**) stay as they are inside the RTL sentence.

## Voice

- Concise and clear, like the English. Respect the reader's time. Don't add explanations, don't
  drop facts, numbers or warnings. Short imperative steps stay short.
- Natural, idiomatic text a maker in that country would write, not word-for-word.
- Use the technical terms makers there actually use. Where the English loanword is the norm (for
  example "firmware", "sketch", "slicer", "LiDAR"), keep it.

## Never change

- Commands, code blocks, file and folder names, paths, URLs, package/topic/parameter names, config
  keys, error messages, Serial Monitor and terminal output.
- Figure sources: `![caption](yt:...)`, `![caption](frames/...)`, `![caption](https://...)`.
  Translate only the caption text inside `[ ]`.
- Markup: `<div class="page-break"></div>`, `<div class="keep" markdown="1">`,
  `<div class="pair" markdown="1">`, `{: .video-link }`, `{: #id }`, table structure, list
  numbering, indentation (code fences inside lists are indented 4 spaces; keep them exactly).
- Callout syntax `!!! update "…"`, `!!! tip`, `!!! note`, `!!! warning`, `!!! draft "…"`.
  Translate the quoted title and the body.
- Legal names: "REMAKE AI Statutory Trust, d/b/a Maker's Pet", "Maker's Pet", "Ilia O.", product
  and board names (BDC-30P, ESP32-E, LDROBOT LD14P, BLD-120MM-PACK).

## On-screen labels stay in English

The screenshots show English software, so menus, buttons and dialog labels keep their English
text, in bold as in the source: **Tools → Serial Monitor**, **Upload**, **Nav2 Goal**. You may add
a short gloss in your language in parentheses the first time it helps. Keys: **Ctrl+C**,
**Alt+Shift+-**.

## Links and headings

- Translate headings. If a heading is the target of an internal link (`](#some-slug)`), append
  `{: #some-slug }` with the ORIGINAL English slug to the translated heading, so the link still
  works (see `book/es/` for examples). Check every `](#...)` in your file.
- `Video: [title](url)` line: translate "Video:" and add "(in English)" in your language; keep the
  YouTube title in English. Same for "Companion article:".
- Cross references: "Chapter 3", "Appendix B" in your language, consistent with GLOSSARY.md.

## Glossary

`book/<folder>/GLOSSARY.md` is the single source of terms for one language, written by that
language's lead translator before the chapters are split up. Every translator of that language
reads it first and follows it. It lists, as a table, the term in your language for each English
term in the Spanish glossary (`book/es/TRANSLATION.md`), plus the translated titles of all chapters
and appendices (so cross-references and the preface table match the chapter headings), and any
other recurring term. If you need a recurring term that isn't there, choose one and mention it in
your report.

## Chapter 7 code

Chapter 7 embeds two Python programs that readers download. Each language has copies in
`book/code/<folder>/` (same file names) with translated comments, docstrings and the text inside
`print()` f-strings only. Identifiers, numbers, imports and logic stay identical: verify with
`py -m py_compile` and by comparing the `tokenize` token streams with the English files after
dropping COMMENT, STRING and FSTRING_MIDDLE tokens (they must be equal). The chapter's listings are
the exact contents of these copies; the two curl URLs point to
`https://raw.githubusercontent.com/makerspet/ebook/main/self-driving/v1/book/code/<folder>/...`;
sample output lines use the translated print text with the numbers and spacing the program prints.
The suggested AI-assistant prompt is translated too (commands and names inside it unchanged).

Use `py`, not `python`, on this PC.
