"""Build the algorithms recap into one HTML page per tier, for publishing as Artifacts.

Sources live in recap/ as Markdown. Output goes to pages/ as standalone HTML.
Each page gets its own contents list and a cross-page navigation bar.

Cross-page links need the published URLs, which only exist after the first publish.
Put them in urls.json as {"slug": "https://..."} and rebuild; missing entries render
as plain text instead of links.

Usage:  python build.py
"""
import io
import json
import os
import re

import md2html

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "recap")
OUT = os.path.join(HERE, "pages")
URLS = os.path.join(HERE, "urls.json")

PAGES = [
    ("index", "Algorithms Recap", ["00-header"]),
    ("core-fundamentals", "Fundamentals & Sequences", ["%02d-" % n for n in range(1, 7)]),
    ("core-structures", "Data Structures", ["%02d-" % n for n in range(7, 11)]),
    ("core-graphs", "Graphs", ["11-"]),
    ("core-techniques", "Techniques", ["%02d-" % n for n in range(12, 18)]),
    ("dp", "Dynamic Programming", ["20-"]),
    ("staples", "Interview Staples", ["30-"]),
    ("rare", "Rare", ["40-"] + ["4%d-" % n for n in range(1, 10)]),
    ("dismissed", "Dismissed", ["50-"]),
]

NAV_LABEL = {
    "index": "Index", "core-fundamentals": "Fundamentals",
    "core-structures": "Structures", "core-graphs": "Graphs",
    "core-techniques": "Techniques", "dp": "Dynamic Programming",
    "staples": "Interview Staples", "rare": "Rare", "dismissed": "Dismissed",
}

NAV_GROUP = [
    ("", ["index"]),
    ("Core", ["core-fundamentals", "core-structures", "core-graphs", "core-techniques"]),
    ("", ["dp", "staples", "rare", "dismissed"]),
]

CSS = """
:root{
  --bg:#FAFAFB; --surface:#F1F1F4; --sunk:#EAEAEE;
  --text:#17181C; --muted:#63656E; --accent:#2F5D8A; --accent-soft:#E7EDF5;
  --rule:#DFDFE4; --rule-strong:#C9C9D1;
  --serif:'Iowan Old Style',Georgia,'Times New Roman',serif;
  --sans:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;
  --mono:'SF Mono',ui-monospace,Menlo,Consolas,monospace;
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --bg:#131418; --surface:#1B1D23; --sunk:#212429;
    --text:#E6E5E2; --muted:#9A9BA3; --accent:#8CB2E0; --accent-soft:#1E2A38;
    --rule:#2A2C33; --rule-strong:#3A3D46;
  }
}
:root[data-theme="dark"]{
  --bg:#131418; --surface:#1B1D23; --sunk:#212429;
  --text:#E6E5E2; --muted:#9A9BA3; --accent:#8CB2E0; --accent-soft:#1E2A38;
  --rule:#2A2C33; --rule-strong:#3A3D46;
}
*{box-sizing:border-box}
body{
  background:var(--bg); color:var(--text);
  font:16px/1.62 var(--sans); margin:0; padding:0;
  -webkit-text-size-adjust:100%;
}
.nav{
  position:sticky; top:0; z-index:10;
  background:var(--bg); border-bottom:1px solid var(--rule);
  padding:10px 24px; font-size:13px; color:var(--muted);
  display:flex; flex-wrap:wrap; gap:4px 10px; align-items:baseline;
}
.nav .grp{display:flex; flex-wrap:wrap; gap:4px 8px; align-items:baseline}
.nav .grp+.grp{border-left:1px solid var(--rule); padding-left:10px}
.nav .gl{font-size:11px; text-transform:uppercase; letter-spacing:.09em; color:var(--muted)}
.nav a{color:var(--muted); text-decoration:none; border-bottom:1px solid transparent}
.nav a:hover{color:var(--accent); border-bottom-color:var(--accent)}
.nav .here{color:var(--text); font-weight:600}
.wrap{display:flex; gap:48px; max-width:1240px; margin:0 auto; padding:36px 24px 96px}
main{flex:1; min-width:0; max-width:74ch}
aside{width:250px; flex:none; display:none}
@media(min-width:1080px){
  aside{display:block}
  aside .inner{position:sticky; top:60px; max-height:calc(100vh - 84px); overflow-y:auto; padding-right:8px}
}
aside h2{font:600 11px/1 var(--sans); text-transform:uppercase; letter-spacing:.1em;
  color:var(--muted); margin:0 0 12px; border:0; padding:0}
aside ol{list-style:none; margin:0; padding:0; font-size:13px}
aside li{margin:0 0 2px}
aside .fam{margin-top:12px; font-weight:600}
aside .ent{padding-left:12px}
aside a{color:var(--muted); text-decoration:none; display:block; padding:2px 0;
  border-left:2px solid transparent; padding-left:8px}
aside .ent a{padding-left:18px}
aside a:hover{color:var(--accent); border-left-color:var(--accent)}
h1,h2,h3{font-family:var(--serif); font-weight:600; text-wrap:balance; color:var(--text)}
h1{font-size:2.05rem; line-height:1.15; letter-spacing:-.015em; margin:0 0 6px}
h2{font-size:1.5rem; line-height:1.2; margin:56px 0 6px;
  padding-top:18px; border-top:1px solid var(--rule-strong)}
h3{font-size:1.24rem; line-height:1.25; margin:38px 0 2px; color:var(--accent)}
main>h2:first-of-type{margin-top:28px}
p{margin:0 0 14px}
p.label{
  font:700 12px/1 var(--sans); text-transform:uppercase; letter-spacing:.1em;
  color:var(--text); margin:20px 0 9px;
  display:flex; align-items:center; gap:9px;
}
p.label::before{
  content:""; width:14px; height:3px; flex:none;
  background:var(--accent); border-radius:2px;
}
a{color:var(--accent)}
a:focus-visible,.nav a:focus-visible{outline:2px solid var(--accent); outline-offset:2px; border-radius:2px}
ul{margin:0 0 14px; padding-left:22px}
li{margin:0 0 6px}
strong{font-weight:650}
code{font:.875em var(--mono); background:var(--sunk); padding:1px 5px; border-radius:3px}
pre{background:var(--surface); border:1px solid var(--rule); border-radius:6px;
  padding:14px 16px; overflow-x:auto; margin:0 0 16px}
pre code{background:none; padding:0; font-size:13px; line-height:1.55}
blockquote{margin:22px 0; padding:12px 16px; background:var(--accent-soft);
  border-left:3px solid var(--accent); border-radius:0 4px 4px 0;
  font-size:14px; color:var(--muted)}
blockquote p{margin:0}
blockquote strong{color:var(--text)}
.tw{overflow-x:auto; margin:0 0 18px}
table{border-collapse:collapse; width:100%; font-size:14px; font-variant-numeric:tabular-nums}
th,td{text-align:left; padding:7px 12px; border-bottom:1px solid var(--rule); vertical-align:top}
th{font:600 11px/1.4 var(--sans); text-transform:uppercase; letter-spacing:.07em;
  color:var(--muted); border-bottom:1px solid var(--rule-strong)}
td code{background:none; padding:0}
hr{border:0; border-top:1px solid var(--rule); margin:28px 0}
main>hr:first-of-type{display:none}
@media(max-width:640px){
  body{font-size:15px}
  .wrap{padding:24px 18px 72px}
  h1{font-size:1.65rem} h2{font-size:1.3rem} h3{font-size:1.12rem}
}
"""


def anchor(heading):
    s = heading.strip().lower()
    s = re.sub(r"[^\w\s-]", "", s)
    return re.sub(r"[\s_]+", "-", s).strip("-")


def load(prefixes):
    files = sorted(f for f in os.listdir(SRC) if f.endswith(".md"))
    picked = []
    for p in prefixes:
        picked += [f for f in files if f.startswith(p)]
    seen, ordered = set(), []
    for f in picked:
        if f not in seen:
            seen.add(f)
            ordered.append(f)
    return "\n\n".join(
        io.open(os.path.join(SRC, f), encoding="utf-8").read().rstrip() for f in ordered)


def strip_part_headings(body):
    """The page <h1> already names the part, so drop the duplicate from the source."""
    keep, in_code = [], False
    for line in body.split("\n"):
        if line.lstrip().startswith("```"):
            in_code = not in_code
        if not in_code and re.match(r"^# (PART |Algorithms Recap$)", line):
            continue
        keep.append(line)
    return "\n".join(keep).lstrip("\n")


def add_anchors(body):
    out, in_code = [], False
    for line in body.split("\n"):
        if line.lstrip().startswith("```"):
            in_code = not in_code
            out.append(line)
            continue
        m = None if in_code else re.match(r"^(#{1,3}) (.+)$", line)
        if m:
            out.append('%s <a id="%s"></a>%s' % (
                m.group(1), anchor(m.group(2).strip()), m.group(2).strip()))
        else:
            out.append(line)
    return "\n".join(out)


def toc_html(body):
    items, in_code = [], False
    for line in body.split("\n"):
        if line.lstrip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        m = re.match(r'^(#{2,3}) <a id="([^"]+)"></a>(.+)$', line)
        if not m:
            continue
        cls = "fam" if len(m.group(1)) == 2 else "ent"
        items.append('<li class="%s"><a href="#%s">%s</a></li>' % (
            cls, m.group(2), md2html.inline(m.group(3).strip())))
    if not items:
        return ""
    return '<aside><div class="inner"><h2>Contents</h2><ol>%s</ol></div></aside>' % "".join(items)


def nav_html(current, urls):
    groups = []
    for name, slugs in NAV_GROUP:
        parts = []
        if name:
            parts.append('<span class="gl">%s</span>' % name)
        for slug in slugs:
            label = NAV_LABEL[slug]
            if slug == current:
                parts.append('<span class="here">%s</span>' % label)
            elif urls.get(slug):
                parts.append('<a href="%s">%s</a>' % (urls[slug], label))
            else:
                parts.append("<span>%s</span>" % label)
        groups.append('<div class="grp">%s</div>' % "".join(parts))
    return '<div class="nav">%s</div>' % "".join(groups)


def main():
    if not os.path.isdir(OUT):
        os.mkdir(OUT)
    urls = json.load(io.open(URLS, encoding="utf-8")) if os.path.exists(URLS) else {}

    for slug, title, prefixes in PAGES:
        body = add_anchors(strip_part_headings(load(prefixes)))
        aside = toc_html(body) if slug != "index" else ""
        doc = (
            "<title>%s</title>\n<style>%s</style>\n%s\n"
            '<div class="wrap"><main><h1>%s</h1>\n%s</main>%s</div>\n'
            % (title, CSS, nav_html(slug, urls), title, md2html.convert(body), aside)
        )
        path = os.path.join(OUT, "algorithms-%s.html" % slug)
        io.open(path, "w", encoding="utf-8").write(doc)
        print("%-18s %6.1f KB  %3d entries  %s" % (
            slug, len(doc.encode("utf-8")) / 1024.0,
            len(re.findall(r"<h3 ", doc)), os.path.basename(path)))

    if not urls:
        print("\nNo urls.json - nav renders as plain text.")


if __name__ == "__main__":
    main()
