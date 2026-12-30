#!/usr/bin/env python3
"""Build static, styled HTML views for every Markdown document under docs/."""

from __future__ import annotations

import html
import os
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DOCS = [
    ROOT / "PRD" / "README.md",
    *(ROOT / "PRD" / f"phase-{number:02d}-{slug}.md" for number, slug in [
        (1, "product-understanding"),
        (2, "clarifications"),
        (3, "product-strategy"),
        (4, "feature-specification"),
        (5, "user-journeys"),
    ]),
    ROOT / "TDD" / "README.md",
    *(ROOT / "TDD" / f"phase-{number:02d}-{slug}.md" for number, slug in [
        (7, "system-architecture"),
        (8, "data-model"),
        (9, "integrations-analytics"),
        (10, "security-threat-model"),
        (11, "data-governance"),
        (12, "compliance"),
        (13, "risk-register"),
        (14, "capacity-slos"),
        (15, "ai-lifecycle"),
        (16, "testing-strategy"),
        (17, "devops-blueprint"),
    ]),
]

STYLE = """
:root{font-family:Inter,"Segoe UI",Arial,sans-serif;color:#233448;background:#f3f5f8;
--navy:#10243a;--blue:#28618b;--gold:#c6a24b;--muted:#627286;--line:#e1e7ee;--paper:#fff}
*{box-sizing:border-box}body{margin:0;line-height:1.72}
a{color:#235f89;text-decoration-thickness:1px;text-underline-offset:3px}
a:hover{color:#153b5c}a:focus-visible{outline:3px solid #c6a24b;outline-offset:3px}
.top{background:linear-gradient(115deg,#10243a,#173c5b);color:white;padding:18px max(24px,calc((100vw - 1200px)/2))}
.brand{font-size:12px;letter-spacing:.12em;color:#e3c36f;font-weight:700}
.top a{color:white;text-decoration:none}.layout{max-width:1280px;margin:26px auto;padding:0 20px;display:grid;grid-template-columns:250px minmax(0,1fr);gap:24px}
aside{align-self:start;position:sticky;top:16px;max-height:calc(100vh - 32px);overflow:auto;background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:16px}
aside h2{margin:3px 0 10px;color:var(--navy);font-size:14px}aside a{display:block;color:#46596d;text-decoration:none;padding:5px 8px;border-radius:6px;font-size:12px}
aside a:hover{background:#f0f4f8}.group{margin-top:14px;padding-top:10px;border-top:1px solid var(--line)}
main{min-width:0;background:var(--paper);border:1px solid var(--line);border-radius:16px;padding:clamp(22px,4vw,48px);box-shadow:0 14px 40px rgb(16 36 58 / 6%)}
h1,h2,h3,h4{color:var(--navy);line-height:1.3}h1{font-size:clamp(28px,4vw,38px);margin:0 0 22px;padding-bottom:18px;border-bottom:2px solid #e8edf2}
h2{font-size:24px;margin-top:36px;border-bottom:1px solid #e6ebf0;padding-bottom:8px}h3{font-size:18px;margin-top:28px}h4{font-size:15px}
p,li{max-width:92ch}li{margin:5px 0}table{border-collapse:collapse;width:100%;display:block;overflow-x:auto;margin:18px 0;font-size:13px}
th,td{border:1px solid #dfe6ed;padding:9px 11px;text-align:left;vertical-align:top}th{background:#f0f4f8;color:#173654}
blockquote{margin:18px 0;padding:12px 18px;border-left:4px solid var(--gold);background:#faf7ed;color:#59491f}
code{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:.9em;background:#f1f4f7;padding:2px 5px;border-radius:4px}
pre{overflow:auto;padding:17px;border-radius:10px;background:#10243a;color:#e8eef5;line-height:1.55;font-size:12px}
pre code{padding:0;background:transparent;color:inherit}.mermaid{overflow:auto;padding:16px;border:1px solid var(--line);border-radius:10px;background:#fbfcfd;text-align:center}
.meta{margin:0 0 26px;color:var(--muted);font-size:13px}.navrow{display:flex;justify-content:space-between;gap:12px;margin-top:40px;padding-top:18px;border-top:1px solid var(--line)}
footer{max-width:1280px;margin:0 auto;padding:4px 20px 34px;color:#7a8998;font-size:12px}
@media(max-width:850px){.layout{grid-template-columns:1fr;margin-top:14px}aside{position:static;max-height:none;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4px}aside h2{grid-column:1/-1}.group{margin:0;padding:8px;border:0}}
@media(max-width:520px){.top{padding:14px 18px}.layout{padding:0 10px;gap:12px}aside{grid-template-columns:1fr 1fr;padding:10px}main{padding:20px 16px}h2{font-size:21px}}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important;transition:none!important}}
"""


def inline(text: str, output_dir: Path) -> str:
    text = html.escape(text, quote=False)
    placeholders: list[str] = []

    def hold(value: str) -> str:
        placeholders.append(value)
        return f"\x00{len(placeholders) - 1}\x00"

    text = re.sub(r"`([^`]+)`", lambda match: hold(f"<code>{match.group(1)}</code>"), text)

    def link(match: re.Match[str]) -> str:
        label, target = match.group(1), html.unescape(match.group(2))
        if target.endswith(".md"):
            target = target[:-3] + ".html"
        safe_target = html.escape(target, quote=True)
        external = target.startswith(("https://", "http://"))
        attrs = ' target="_blank" rel="noopener noreferrer"' if external else ""
        return hold(f'<a href="{safe_target}"{attrs}>{label}</a>')

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    token = re.compile(r"\x00(\d+)\x00")
    while token.search(text):
        text = token.sub(lambda match: placeholders[int(match.group(1))], text)
    return text


def render_markdown(source: str, output_dir: Path) -> str:
    lines = source.splitlines()
    out: list[str] = []
    paragraph: list[str] = []
    list_kind: str | None = None
    in_code = False
    code_lang = ""
    code_lines: list[str] = []
    in_table = False

    def flush_paragraph() -> None:
        if paragraph:
            out.append("<p>" + inline(" ".join(part.strip() for part in paragraph), output_dir) + "</p>")
            paragraph.clear()

    def close_list() -> None:
        nonlocal list_kind
        if list_kind:
            out.append(f"</{list_kind}>")
            list_kind = None

    def close_table() -> None:
        nonlocal in_table
        if in_table:
            out.append("</tbody></table>")
            in_table = False

    for line in lines:
        if line.startswith("```"):
            flush_paragraph()
            close_list()
            close_table()
            if in_code:
                body = html.escape("\n".join(code_lines))
                if code_lang.lower() == "mermaid":
                    out.append(f'<pre><code class="language-mermaid">{body}</code></pre>')
                else:
                    out.append(f'<pre><code class="language-{html.escape(code_lang, quote=True)}">{body}</code></pre>')
                in_code = False
                code_lines = []
            else:
                in_code = True
                code_lang = line[3:].strip()
            continue
        if in_code:
            code_lines.append(line)
            continue
        if not line.strip():
            flush_paragraph()
            close_list()
            close_table()
            continue
        if line.startswith("|") and line.endswith("|"):
            flush_paragraph()
            close_list()
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
                continue
            if not in_table:
                in_table = True
                out.append("<table><thead><tr>" + "".join(f"<th>{inline(cell, output_dir)}</th>" for cell in cells) + "</tr></thead><tbody>")
            else:
                out.append("<tr>" + "".join(f"<td>{inline(cell, output_dir)}</td>" for cell in cells) + "</tr>")
            continue
        close_table()
        heading = re.match(r"^(#{1,6})\s+(.+)$", line)
        if heading:
            flush_paragraph()
            close_list()
            level = len(heading.group(1))
            out.append(f"<h{level}>{inline(heading.group(2), output_dir)}</h{level}>")
            continue
        if line.startswith("> "):
            flush_paragraph()
            close_list()
            out.append(f"<blockquote>{inline(line[2:], output_dir)}</blockquote>")
            continue
        unordered = re.match(r"^\s*[-*]\s+(.+)$", line)
        ordered = re.match(r"^\s*\d+\.\s+(.+)$", line)
        if unordered or ordered:
            flush_paragraph()
            desired = "ul" if unordered else "ol"
            if list_kind != desired:
                close_list()
                list_kind = desired
                out.append(f"<{list_kind}>")
            item = (unordered or ordered).group(1)
            out.append(f"<li>{inline(item, output_dir)}</li>")
            continue
        close_list()
        paragraph.append(line)

    flush_paragraph()
    close_list()
    close_table()
    if in_code:
        out.append(f"<pre><code>{html.escape('\n'.join(code_lines))}</code></pre>")
    return "\n".join(out)


def page_title(path: Path) -> str:
    first = path.read_text(encoding="utf-8").splitlines()[0]
    return first.lstrip("# ").strip()


def sidebar(current: Path) -> str:
    groups = [
        ("Product Requirements", [ROOT / "PRD" / "README.md", *(p for p in DOCS if p.parent.name == "PRD" and p.name != "README.md")]),
        ("Technical Design", [ROOT / "TDD" / "README.md", *(p for p in DOCS if p.parent.name == "TDD" and p.name != "README.md")]),
    ]
    chunks = [f'<a href="../index.html">Documentation home</a>']
    for name, paths in groups:
        chunks.append(f'<div class="group"><h2>{name}</h2>')
        for path in paths:
            label = page_title(path)
            target = Path(os.path.relpath(path.with_suffix(".html"), start=current.parent)).as_posix()
            active = " aria-current=\"page\"" if path == current else ""
            chunks.append(f'<a href="{html.escape(target, quote=True)}"{active}>{html.escape(label)}</a>')
        chunks.append("</div>")
    return "\n".join(chunks)


def build_page(path: Path) -> None:
    source = path.read_text(encoding="utf-8")
    title = page_title(path)
    output = path.with_suffix(".html")
    relative_root = Path(os.path.relpath(ROOT, output.parent))
    home_href = (relative_root / "index.html").as_posix()
    favicon_href = (relative_root / "assets" / "favicon.svg").as_posix()
    body = render_markdown(source, output.parent)
    header = f"""<!doctype html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#10243a"><title>{html.escape(title)} – AlphaTech Docs</title>
<link rel="icon" type="image/svg+xml" href="{favicon_href}">
<style>{STYLE}</style>
</head>
<body>
<header class="top"><a href="{home_href}"><span class="brand">ALPHATECH · FAMILY OFFICE</span></a></header>
<div class="layout"><aside aria-label="Documentation navigation">{sidebar(path)}</aside>
<main><p class="meta">PRODUCT REQUIREMENTS &amp; TECHNICAL DESIGN · DETAILED DESIGN</p>{body}
<nav class="navrow" aria-label="Document navigation"><a href="{home_href}">← Documentation home</a><a href="{path.name}">Markdown source</a></nav></main></div>
<footer>AlphaTech Family Office · Design proposal; unresolved decisions remain subject to approval.</footer>
</body></html>"""
    output.write_text(header, encoding="utf-8")


def main() -> None:
    missing = [path for path in DOCS if not path.is_file()]
    if missing:
        raise SystemExit("Missing Markdown sources:\n" + "\n".join(str(path) for path in missing))
    for document in DOCS:
        build_page(document)
    print(f"Generated {len(DOCS)} styled HTML documents.")


if __name__ == "__main__":
    main()
