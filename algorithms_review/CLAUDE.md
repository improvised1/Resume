# Algorithms Review

A LeetCode-prep reference, authored as Markdown and published as **nine Claude
Artifacts** — one per tier — so it can be read on a phone or offline. The nine
pages cross-link into each other through a shared nav bar.

```
recap/*.md  ──build.py──▶  pages/algorithms-*.html  ──Artifact──▶  9 published pages
                  ▲                                                      │
              urls.json  ◀──────────── URLs pasted back in ──────────────┘
```

```
recap/                 # source of truth -- hand-written Markdown (tracked)
build.py               # recap/ -> pages/, one HTML file per tier (tracked)
md2html.py             # minimal Markdown converter (tracked)
urls.json              # slug -> published Artifact URL (tracked)
pages/                 # generated HTML -- gitignored, never edit by hand
git_ignore/            # college notes the recap was derived from
```

## Editing

**Edit `recap/*.md`. Never edit `pages/*.html`** — it is overwritten on every
build.

Rebuild with:

```
python build.py        # run from inside algorithms_review/
```

It prints one line per page with size and entry count. No dependencies beyond
the standard library.

## How the pages are assembled

`build.py`'s `PAGES` list maps each output page to a list of **filename
prefixes**. Files are concatenated in the order the prefixes are listed:

| Slug | Title (= Artifact title) | Sources |
|---|---|---|
| `index` | Algorithms Recap | `00-` |
| `core-fundamentals` | Fundamentals & Sequences | `01-` … `06-` |
| `core-structures` | Data Structures | `07-` … `10-` |
| `core-graphs` | Graphs | `11-` |
| `core-techniques` | Techniques | `12-` … `17-` |
| `dp` | Dynamic Programming | `20-` |
| `staples` | Interview Staples | `30-` |
| `rare` | Rare | `40-` … `49-` |
| `dismissed` | Dismissed | `50-` |

The numeric prefix is what assigns a file to a page, so **renumbering a file
moves it to a different page**. Gaps in the numbering (18, 19) are deliberate
headroom.

Adding a new section file only needs a prefix inside an existing range. Adding a
new *page* means editing `PAGES`, `NAV_LABEL`, and `NAV_GROUP` together — all
three are keyed by slug — then publishing it and adding its URL to `urls.json`.

The build also:

- **Strips `# PART …` and `# Algorithms Recap` headings**, since the page `<h1>`
  already names the part. Keep writing them in the Markdown; they are the
  readable structure of the source.
- **Injects `<a id="…">` anchors** on every h1–h3, slugged from the heading text.
  Renaming a heading changes its anchor and breaks any inbound link.
- **Builds the sidebar contents** from h2 (family) and h3 (entry) headings. It
  only appears above 1080px wide, and is omitted on the index.
- Tracks ``` fences everywhere, so a `#` comment inside a Python block is not
  mistaken for a heading.

## Writing conventions

These are load-bearing — the build and the reader both depend on them.

- **h2 is a family**, numbered in Core (`## 3. Hashing & Counting`) and suffixed
  with its tier elsewhere (`## Graphs (Rare)`). Family names are kept identical
  across tiers so a family that continues in a later tier can say so.
- **h3 is an entry.** Every Core/DP/Staples/Rare entry follows the same four
  fields, each written as a bold-only paragraph:

  ```markdown
  ### Hash Map / Hash Set

  **What it is**

  ...

  **When to use it**

  ...

  **How to implement**

  ...

  **Cost**

  ...
  ```

  A paragraph that is *entirely* bold renders as a styled field label
  (`<p class="label">`), which is what produces the accent dash. Bold text mixed
  into a sentence stays inline, as normal.

- **Dismissed is the exception.** It has no h3 entries — each h2 group holds bold
  lead-in paragraphs (`**Splay tree** — …`). It is a decision aid, not study
  material: name the reason a better option exists and stop.
- Entries are *reusable moves*: named algorithms and recognisable problem shapes
  both qualify. Code appears only where it is shorter or clearer than prose.
- `00-header.md` carries the alphabetical **index of classical names**, a table
  of Name / Family / Tier. **Adding, removing, or re-tiering an entry means
  updating that table too** — nothing checks this automatically.

### Markdown subset

`md2html.py` is hand-rolled rather than a dependency, because the input is
authored by this project and the subset is closed. Supported: ATX headings,
paragraphs, `**bold**`, `*italic*`, `` `code` ``, fenced code blocks, pipe
tables, blockquotes, `-` unordered lists (with continuation lines), links, `---`
rules. **Not** supported: ordered lists, nested lists, images, reference links,
HTML passthrough, setext headings. Anything outside the subset renders as
literal text — extend `md2html.py` rather than working around it.

## Publishing

The nine pages are already published. **Updating means redeploying to the same
URL, not creating a tenth artifact.**

For each changed page, call the Artifact tool with:

- `file_path` — the built `pages/algorithms-<slug>.html`
- `url` — the existing URL for that slug from `urls.json` (required; without it
  a *new* artifact is created and the nav links break)
- `favicon` — keep it identical to the last deploy of that page

The `<title>` is baked into the HTML by `build.py`, so titles stay stable on
their own. Only republish the pages whose content actually changed.

**The nav is baked in at build time.** Every page links to the other eight using
the URLs in `urls.json`, so a slug missing from `urls.json` renders as plain grey
text instead of a link. If you add a page, you must publish it first, add its URL,
rebuild **all** pages, and republish all of them so the new link appears
everywhere.

There is a separate `Label Treatments` artifact in the account from a design
comparison during the first build. It is not part of this set and is not
referenced by `urls.json`.

## Source material

`git_ignore/college_notes/` holds the notes the recap was derived from — `2024
Algorithms Recap` and `CS 2150 Final Notes`, each as PDF plus a `pdftotext -layout`
extraction. Gitignored under the repo-wide `git_ignore/` rule. The recap is not a
transcription of these; they are the starting point only.
