"""Minimal Markdown to HTML converter for the algorithms recap.

Handles only the subset used by these documents: ATX headings (with pre-inserted
anchor tags), paragraphs, bold, italic, inline code, fenced code blocks, pipe
tables, blockquotes, unordered lists, links, and horizontal rules.

Written rather than pulled in as a dependency because the input is authored by the
same project, so the subset is closed and known.
"""
import re

ANCHOR = re.compile(r'^<a id="([^"]+)"></a>')


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def inline(text):
    """Inline formatting. Code spans are protected before anything else runs."""
    spans = []

    def stash(m):
        spans.append(m.group(1))
        return "\x00%d\x00" % (len(spans) - 1)

    text = re.sub(r"`([^`]+)`", stash, text)
    text = esc(text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)",
                  lambda m: '<a href="%s">%s</a>' % (m.group(2), m.group(1)), text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(r"\x00(\d+)\x00",
                  lambda m: "<code>%s</code>" % esc(spans[int(m.group(1))]), text)
    return text


def heading(line, level):
    """Split a leading anchor tag off a heading so its text can be escaped safely."""
    body = line[level + 1:].strip()
    m = ANCHOR.match(body)
    if m:
        return m.group(1), inline(body[m.end():])
    return None, inline(body)


def table(rows):
    head, body = rows[0], rows[2:]
    cells = lambda r: [c.strip() for c in r.strip().strip("|").split("|")]
    out = ["<div class='tw'><table><thead><tr>"]
    out += ["<th>%s</th>" % inline(c) for c in cells(head)]
    out.append("</tr></thead><tbody>")
    for r in body:
        out.append("<tr>" + "".join("<td>%s</td>" % inline(c) for c in cells(r)) + "</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def convert(md):
    lines = md.split("\n")
    out, i = [], 0
    while i < len(lines):
        line = lines[i]

        if line.startswith("```"):
            lang = line[3:].strip()
            i += 1
            buf = []
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            cls = ' class="lang-%s"' % lang if lang else ""
            out.append("<pre><code%s>%s</code></pre>" % (cls, esc("\n".join(buf))))
            continue

        if re.match(r"^-{3,}\s*$", line):
            out.append("<hr>")
            i += 1
            continue

        m = re.match(r"^(#{1,6}) ", line)
        if m:
            lvl = len(m.group(1))
            slug, text = heading(line, lvl)
            idattr = ' id="%s"' % slug if slug else ""
            out.append("<h%d%s>%s</h%d>" % (lvl, idattr, text, lvl))
            i += 1
            continue

        if line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|\s*$", lines[i + 1]):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            out.append(table(rows))
            continue

        if line.startswith("> "):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(lines[i].lstrip(">").strip())
                i += 1
            out.append("<blockquote><p>%s</p></blockquote>" % inline(" ".join(buf).strip()))
            continue

        if re.match(r"^\s*- ", line):
            items, cur = [], None
            while i < len(lines) and (re.match(r"^\s*- ", lines[i]) or
                                      (lines[i].startswith("  ") and lines[i].strip() and cur is not None)):
                m2 = re.match(r"^(\s*)- (.*)$", lines[i])
                if m2:
                    if cur is not None:
                        items.append(cur)
                    cur = m2.group(2)
                else:
                    cur += " " + lines[i].strip()
                i += 1
            if cur is not None:
                items.append(cur)
            out.append("<ul>" + "".join("<li>%s</li>" % inline(x) for x in items) + "</ul>")
            continue

        if not line.strip():
            i += 1
            continue

        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(
                r"^(#{1,6} |```|\||> |\s*- |-{3,}\s*$)", lines[i]):
            buf.append(lines[i].strip())
            i += 1
        para = " ".join(buf)
        # A paragraph that is entirely bold is a field label, not prose.
        m3 = re.match(r"^\*\*([^*]+)\*\*$", para)
        if m3:
            out.append('<p class="label">%s</p>' % inline(m3.group(1)))
        else:
            out.append("<p>%s</p>" % inline(para))

    return "\n".join(out)
