# Resume documents

```
resume/
  shared/
    render.ps1
    fonts/              # Roboto (OFL)
  v0/                   # major version
    000/                # minor version
      resume.html
      resume.css
      resume.pdf
```

`shared/` holds everything not owned by a single version. Everything else is
`<major>/<minor>/`, and each minor folder is a complete, self-contained
resume: its own HTML, its own CSS, its own PDF.

`v0` is the placeholder-content major ("First Last", "Resume Worded"),
transcribed from a reference sample to derive the design. Real history from
the achievement corpus has not been written in yet.

## Every edit creates a new minor version

**This is the rule that matters. Do not edit an existing version in place.**

When Damon asks for any change to the resume:

1. Copy the version being changed to a new minor folder.
2. Make the edit in the copy.
3. Render it.

The point is direct comparison -- being able to put two versions side by side
and see what a change did. Editing in place destroys that. Damon prunes the
versions he doesn't want afterwards; generating too many is the intended
failure mode, not too few.

Edit in place **only** when he explicitly asks for it. Absent that, assume a
new minor, even for a one-word fix.

### Numbering

- Minors are **three digits**, `000`-`999`, with an optional slug suffix
  Damon adds: `017-stripe-backend`.
- **The next minor is the highest existing number + 1 -- never a folder
  count.** Damon deletes versions he's done with, so `000`, `003`, `017` is a
  normal state and the next one there is `018`. Counting folders would
  overwrite a version he kept.
- A new minor copies from **the version being changed** -- the newest one
  unless he points at a specific one -- and always lands at highest + 1.
- Majors are `v0`, `v1`, ... , unpadded. Every major starts its minors at
  `000`.

### Promotion is Damon's call

He decides when a minor is worth promoting to a new major, and when to name
one with a slug. Never promote or rename unprompted. Promotion **moves** the
folder rather than copying it, and the slug comes along:
`v0/017-stripe-backend` -> `v1/000-stripe-backend`.

## Rendering

    .\shared\render.ps1            # the newest version
    .\shared\render.ps1 v0         # newest minor in v0
    .\shared\render.ps1 v0/003     # that specific version

One version per run. `v0/017` also finds `017-stripe-backend`, so a slugged
folder can be named by its number alone.

There is deliberately no bulk-rebuild mode: versions are frozen once created
and their PDFs are committed to git, so nothing needs regenerating except the
version being worked on. Re-rendering an old version would also silently
rewrite bytes that were already sent to an employer.

`render.ps1` is only an HTML+CSS -> PDF converter: it drives headless Edge
with `--print-to-pdf`, then counts pages in the result.

## To see a render, read the PDF

The `Read` tool renders `resume.pdf` directly -- it returns the extracted text
plus an image of each page. That is the real print output, page breaks
included, so use it instead of screenshotting the HTML: a browser screenshot
is the `@media screen` simulation and cannot show pagination at all.

For the ATS view -- the plain text an applicant tracking system would parse --
use `pdftotext`, which ships with Git Bash and is not on the PowerShell PATH:

```bash
/mingw64/bin/pdftotext -layout resume/v0/000/resume.pdf - | head -20
```

Fonts must survive into the PDF, so check a render after any change that
touches font paths. Each version's CSS reaches the shared fonts as
`../../shared/fonts/` -- two levels, because of the `<major>/<minor>` nesting
-- and CSS `url()` resolves relative to the stylesheet, not the HTML. If that
path breaks, the browser silently falls back to a default face and still
produces a perfectly valid-looking PDF.

## The page-count warning is real

`render.ps1` reports the PDF's page count because the browser preview flows
past page boundaries without showing them -- a resume that silently became two
pages looks fine on screen. If it warns, fix the spacing in that version's
`resume.css` rather than ignoring it.

The design constants -- palette `#85200C` / `#666666` / `#E6E6E6`, 0.75in side
margins, 0.40in top, Roboto, the pt type scale -- are documented as comments
in the CSS of each version.
