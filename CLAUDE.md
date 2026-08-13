# Resume

Working repo for Damon's resume, backed by a corpus of Capital One achievement
documents and performance reviews.

## Achievement documents

`Git Ignore/` holds the source material. It is gitignored -- these are work
documents and must not be committed.

- `Git Ignore/Achievments Documents - PDF/` -- source PDFs, `<year>/<YYYY-MM, Month>.pdf`,
  plus mid-year/EOY reviews and summaries. Covers Sept 2020 through mid-2025.
- `Git Ignore/Achievments Documents - Text/` -- plain-text extraction of the above,
  mirroring the exact same paths and basenames.

**Search the text folder, don't read the PDFs one by one.** Grep across
`Achievments Documents - Text/` to locate what you need, then open the matching
PDF only if layout, tables, or images matter. Some notes are buried in HTML
comments (`<!-- ... -->`) that survive extraction, so grep catches things a page
read can miss.

To refresh the text after adding or editing a PDF (Bash tool; `pdftotext` ships
with Git Bash at `/mingw64/bin/pdftotext` and is not on the PowerShell PATH):

```bash
cd "Git Ignore" && SRC="Achievments Documents - PDF" && DST="Achievments Documents - Text" && \
find "$SRC" -name "*.pdf" -print0 | while IFS= read -r -d '' f; do
  rel="${f#$SRC/}"; out="$DST/${rel%.pdf}.txt"
  mkdir -p "$(dirname "$out")"
  pdftotext -layout "$f" "$out"
done
```

Keep `-layout` -- these documents use indentation to convey hierarchy.

`Supporting Material/job_history.md` is the hand-written role history and is
tracked in git.
