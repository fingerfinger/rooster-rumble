#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Derby Race v2.3.0 MD -> HTML 10종 일괄 빌더
- Rumble Pit v2.3.0 HTML 뷰어 규격(다크/화이트 테마, 사이드바 목차/검색/접기, KaTeX,
  전역 링크 #7dd3fc/#0369a1, 차분한 블루 강조 #60a5fa/#1d4ed8, line-height 1.72, tabular-nums, file:// 호환) 동일 적용
- 표 내부 위키링크 파이프(\\|) 이스케이프 안전 처리
- Mermaid 블록은 오프라인/file://에서도 깨지지 않는 flow-box HTML 카드(+ 원본 소스 토글)로 변환
"""

from __future__ import annotations

import html
import re
import urllib.parse
from pathlib import Path

ROOT_DIR = Path(r"d:\OneDrive\업무_진행\C\ROOSTER RUMBLE")

# (src_md, dst_html, sidebar_title, pill_label, doc_title)
DERBY_DOCS: list[tuple[str, str, str, str, str]] = [
    ("Derby Race MVP 구성안.md", "Derby_Race_MVP_구성안.html", "통합 허브", "허브", "🏇 ROOSTER RUMBLE: Derby Race (경주 모드) MVP 기획 구성안 (v2.5.1)"),
    ("Derby_Race_01_UI_UX_구성안.md", "Derby_Race_01_UI_UX_구성안.html", "01 UI/UX 구성안", "01 UI/UX", "🏇 ROOSTER RUMBLE: Derby Race 01 - UI/UX 구성안 (v2.5.0)"),
    ("Derby_Race_02_대진표_스케줄_정의서.md", "Derby_Race_02_대진표_스케줄_정의서.html", "02 대진표·스케줄", "02 대진표", "🏇 ROOSTER RUMBLE: Derby Race 02 - 대진표 · 스케줄 정의서 (v2.4.0)"),
    ("Derby_Race_03_베팅_배당_정산_정의서.md", "Derby_Race_03_베팅_배당_정산_정의서.html", "03 베팅·배당·정산", "03 베팅/배당", "🏇 ROOSTER RUMBLE: Derby Race 03 - 베팅 · 배당 · 정산 정의서 (v2.5.1)"),
    ("Derby_Race_04_순위_산출_정의서.md", "Derby_Race_04_순위_산출_정의서.html", "04 순위 산출", "04 순위산출", "🏇 ROOSTER RUMBLE: Derby Race 04 - 순위 산출 정의서 (v2.4.0)"),
    ("Derby_Race_05_인게임_주행_구성안.md", "Derby_Race_05_인게임_주행_구성안.html", "05 인게임 주행", "05 주행", "🏇 ROOSTER RUMBLE: Derby Race 05 - 인게임 주행 구성안 (v2.5.0)"),
    ("Derby_Race_06_연출_사운드_에셋_구성안.md", "Derby_Race_06_연출_사운드_에셋_구성안.html", "06 연출·사운드·에셋", "06 사운드/에셋", "🏇 ROOSTER RUMBLE: Derby Race 06 - 연출 · 사운드 · 에셋 구성안 (v2.5.0)"),
    ("Derby_Race_07_선수_스탯_스타일_정의서.md", "Derby_Race_07_선수_스탯_스타일_정의서.html", "07 스탯·스타일", "07 스탯/스타일", "🏇 ROOSTER RUMBLE: Derby Race 07 - 선수 스탯 · 스타일 정의서 (v2.4.0)"),
    ("Derby_Race_08_DB_API_통신_예외_명세서.md", "Derby_Race_08_DB_API_통신_예외_명세서.html", "08 DB·API·예외", "08 DB/API", "🏇 ROOSTER RUMBLE: Derby Race 08 - DB · API · 통신 · 예외 명세서 (v2.5.1)"),
    ("Derby Race 배당률 쉬운 요약 가이드.md", "Derby_Race_배당률_쉬운_요약_가이드.html", "배당률 요약 가이드", "배당요약", "🏇 ROOSTER RUMBLE: Derby Race - 배당률 요약 가이드 (v2.5.1)"),
]

MD_TO_HTML_MAP: dict[str, str] = {}
for src_md, dst_html, _, _, _ in DERBY_DOCS:
    MD_TO_HTML_MAP[src_md] = dst_html
    MD_TO_HTML_MAP[urllib.parse.quote(src_md, safe="._-()")] = dst_html


def slugify(text: str) -> str:
    clean = re.sub(r"[`*_]", "", text)
    clean = re.sub(r"[^\w\s가-힣-]", "", clean)
    clean = re.sub(r"[\s_]+", "-", clean.strip().lower())
    clean = re.sub(r"-+", "-", clean).strip("-")
    return clean or "section"


def resolve_href(target: str) -> str:
    if target.startswith(("#", "http://", "https://", "mailto:", "javascript:", "data:")):
        if target.startswith("#"):
            raw = urllib.parse.unquote(target[1:])
            return "#" + slugify(raw)
        return target
    anchor = ""
    base = target
    if "#" in target:
        base, anc = target.split("#", 1)
        anchor = "#" + slugify(urllib.parse.unquote(anc))
    decoded = urllib.parse.unquote(base)
    if base in MD_TO_HTML_MAP:
        return MD_TO_HTML_MAP[base] + anchor
    if decoded in MD_TO_HTML_MAP:
        return MD_TO_HTML_MAP[decoded] + anchor
    return target


def render_inline(text: str) -> str:
    # 1. Convert Obsidian wikilinks FIRST so anchors with backticks slugify properly
    def repl_wiki(m: re.Match[str]) -> str:
        inner = m.group(1)
        if "\\|" in inner:
            ref, label = inner.split("\\|", 1)
        elif "|" in inner:
            ref, label = inner.split("|", 1)
        else:
            ref, label = inner, inner.lstrip("#")
        ref = ref.strip()
        label = label.strip()
        if ref.startswith("#"):
            href = "#" + slugify(ref[1:])
        elif "#" in ref:
            doc, anc = ref.split("#", 1)
            href = resolve_href(doc) + "#" + slugify(anc)
        else:
            href = resolve_href(ref)
        return f"\x00LINKSTART{href}\x00{label}\x00LINKEND\x00"
    text = re.sub(r"\[\[([^\]]+)\]\]", repl_wiki, text)

    # 2. Protect inline code spans BEFORE inline math so `$1.00~$100.00` inside backticks is never parsed as math
    code_tokens: list[str] = []
    def save_code(m: re.Match[str]) -> str:
        idx = len(code_tokens)
        code_inner = m.group(1).replace(r"\|", "|")
        code_tokens.append(f"<code>{html.escape(code_inner)}</code>")
        return f"\x00CODE{idx}\x00"
    text = re.sub(r"`([^`]+)`", save_code, text)

    # 3. Protect inline math $...$ (skip bare currency like `$1.00~$100.00` or `$50`)
    math_tokens: list[str] = []
    def save_math(m: re.Match[str]) -> str:
        inner = m.group(1)
        if re.match(r"^\s*\d+(?:,\d{3})*(?:\.\d+)?\s*(?:~|-|–|to)?\s*$", inner):
            return m.group(0)
        idx = len(math_tokens)
        math_tokens.append(m.group(0))
        return f"\x00MATH{idx}\x00"
    text = re.sub(r"(?<!\$)\$(?!\$)(.+?)(?<!\$)\$(?!\$)", save_math, text)

    # 4. Protect HTML <br> tags
    text = re.sub(r"<br\s*/?>", "\x00BR\x00", text, flags=re.IGNORECASE)

    # Escape remaining HTML (outside our tokens)
    text = text.replace(r"\|", "|")
    text = html.escape(text, quote=False)

    # Restore wikilink anchors after escaping
    text = re.sub(
        r"\x00LINKSTART([^\x00]+)\x00",
        lambda m: f'<a href="{html.escape(html.unescape(m.group(1)), quote=True)}">',
        text,
    )
    text = text.replace("\x00LINKEND\x00", "</a>")

    # Standard markdown links [label](url)
    def repl_link(m: re.Match[str]) -> str:
        label, url = m.group(1), html.unescape(m.group(2))
        href = resolve_href(url)
        return f'<a href="{html.escape(href, quote=True)}">{label}</a>'
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", repl_link, text)

    # Bold & italic
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", text)

    # Restore tokens (math first or code first — neither nests inside the other now)
    text = text.replace("\x00BR\x00", "<br>")
    for idx, tok in enumerate(math_tokens):
        text = text.replace(f"\x00MATH{idx}\x00", tok)
    for idx, tok in enumerate(code_tokens):
        text = text.replace(f"\x00CODE{idx}\x00", tok)
    return text


def render_mermaid_as_flowbox(code: str) -> str:
    # Extract quoted or bracketed node labels cleanly for offline-safe visual flow
    lines = [l.strip() for l in code.splitlines() if l.strip()]
    nodes: list[str] = []
    seen: set[str] = set()
    for l in lines:
        for m in re.finditer(r'\[(?:"([^"]+)"|([^\]"]+))\]|\(\("([^"]+)"\)\)|\("([^"]+)"\)', l):
            lbl = next(g for g in m.groups() if g is not None)
            lbl = lbl.replace("<br>", " · ").replace("<br/>", " · ")
            lbl = re.sub(r"</?b>", "", lbl)
            if lbl not in seen:
                seen.add(lbl)
                nodes.append(lbl)
    if nodes and not code.lstrip().startswith("sequenceDiagram"):
        pills = '<span class="flow-arrow">➔</span>'.join(
            f'<div class="flow-node">{html.escape(n)}</div>' for n in nodes[:10]
        )
        return (
            '<div class="flow-box"><div class="flow-box-title">진행 흐름도</div>'
            f'<div class="flow-steps">{pills}</div></div>'
        )
    # Sequence diagram or fallback: clean pre box
    return f'<div class="flow-box"><div class="flow-box-title">상호작용 시퀀스</div><pre><code>{html.escape(code.strip())}</code></pre></div>'


def split_table_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith(r"\|"):
        s = s[:-1]
    # Protect escaped pipe \| inside wikilinks
    protected = s.replace(r"\|", "\x00PIPE\x00")
    cells = [c.strip().replace("\x00PIPE\x00", r"\|") for c in protected.split("|")]
    return cells


def parse_markdown(md_text: str) -> tuple[str, list[str], str, list[dict]]:
    """Returns (h1_title, meta_items, body_html, toc_groups)."""
    lines = md_text.splitlines()
    h1_title = ""
    meta_items: list[str] = []
    body_parts: list[str] = []
    toc_groups: list[dict] = []
    seen_ids: dict[str, int] = {}

    def unique_id(text: str) -> str:
        base = slugify(text)
        n = seen_ids.get(base, 0)
        seen_ids[base] = n + 1
        return base if n == 0 else f"{base}-{n}"

    i = 0
    in_header = True
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # H1 title
        if in_header and stripped.startswith("# "):
            h1_title = stripped[2:].strip()
            i += 1
            continue

        # Collect header metadata bullets before first --- or ##
        if in_header:
            if stripped == "---":
                in_header = False
                i += 1
                continue
            if stripped.startswith("## ") or stripped.startswith("### ■"):
                in_header = False
                # don't advance i, let normal parser handle
                continue
            if stripped.startswith("> "):
                # Top IMPORTANT banner in hub docs
                quote_lines = []
                while i < len(lines) and lines[i].strip().startswith(">"):
                    q = lines[i].strip()[1:].strip()
                    if not re.match(r"^\[!(IMPORTANT|NOTE|TIP|WARNING|CAUTION)\]$", q, re.I):
                        quote_lines.append(q)
                    i += 1
                items_html = []
                for ql in quote_lines:
                    if ql.startswith("- "):
                        items_html.append(f"<li>{render_inline(ql[2:])}</li>")
                    elif ql:
                        items_html.append(f"<div class=\"notice-banner-title\">{render_inline(ql)}</div>")
                ul_part = "".join(x for x in items_html if x.startswith("<li"))
                hdr_part = "".join(x for x in items_html if not x.startswith("<li"))
                body_parts.append(f'<div class="notice-banner">{hdr_part}{f"<ul>{ul_part}</ul>" if ul_part else ""}</div>')
                continue
            if stripped.startswith(("* ", "- ")) or re.match(r"^\s+-\s+", line):
                meta_items.append(re.sub(r"^[\s*-]+", "", line, count=1).strip())
                i += 1
                continue
            if not stripped:
                i += 1
                continue
            in_header = False

        # Skip standalone horizontal rules
        if stripped == "---":
            i += 1
            continue

        # Fenced code block
        if stripped.startswith("```"):
            lang = stripped[3:].strip().lower()
            i += 1
            code_lines = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1  # skip closing ```
            code_str = "\n".join(code_lines)
            if lang == "mermaid":
                body_parts.append(render_mermaid_as_flowbox(code_str))
            else:
                body_parts.append(f'<pre><code>{html.escape(code_str)}</code></pre>')
            continue

        # Display math $$...$$
        if stripped.startswith("$$"):
            if stripped.endswith("$$") and len(stripped) > 4:
                body_parts.append(f'<div class="formula-box">{html.escape(stripped, quote=False)}</div>')
                i += 1
                continue
            math_lines = [stripped]
            i += 1
            while i < len(lines):
                math_lines.append(lines[i])
                if lines[i].strip().endswith("$$"):
                    i += 1
                    break
                i += 1
            body_parts.append(f'<div class="formula-box">{html.escape(chr(10).join(math_lines), quote=False)}</div>')
            continue

        # Blockquote callout
        if stripped.startswith(">"):
            q_lines = []
            alert_type = ""
            while i < len(lines) and lines[i].strip().startswith(">"):
                q = lines[i].strip()[1:].strip()
                m_alert = re.match(r"^\[!(IMPORTANT|NOTE|TIP|WARNING|CAUTION)\]$", q, re.I)
                if m_alert:
                    alert_type = m_alert.group(1).upper()
                elif q:
                    q_lines.append(q)
                i += 1
            inner = "<br>".join(render_inline(q) for q in q_lines)
            prefix = f"<strong>[{alert_type}]</strong> " if alert_type else ""
            body_parts.append(f'<div class="callout-card">{prefix}{inner}</div>')
            continue

        # Headings
        m_h = re.match(r"^(#{2,4})\s+(.+)$", stripped)
        if m_h:
            level = len(m_h.group(1))
            raw_title = m_h.group(2).strip()
            hid = unique_id(raw_title)
            title_html = render_inline(raw_title)
            body_parts.append(f'<h{level} id="{hid}">{title_html}</h{level}>')
            if level == 2 and raw_title != "목차":
                toc_groups.append({"id": hid, "title": re.sub(r"[`*]", "", raw_title), "children": []})
            elif level == 3 and toc_groups and not raw_title.startswith("■"):
                toc_groups[-1]["children"].append({"id": hid, "title": re.sub(r"[`*]", "", raw_title)})
            i += 1
            continue

        # Skip Markdown 목차 section (rendered in fixed sidebar)
        if i > 0 and stripped == "":
            i += 1
            continue

        # Table
        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:\-|]+\|?$", lines[i + 1].strip()):
            headers = split_table_row(lines[i])
            align_cells = split_table_row(lines[i + 1])
            aligns = []
            for ac in align_cells:
                if ac.startswith(":") and ac.endswith(":"):
                    aligns.append("text-center")
                elif ac.endswith(":"):
                    aligns.append("text-right")
                else:
                    aligns.append("")
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_table_row(lines[i]))
                i += 1
            th_html = "".join(
                f'<th{f" class=\"{aligns[idx]}\"" if idx < len(aligns) and aligns[idx] else ""}>{render_inline(h)}</th>'
                for idx, h in enumerate(headers)
            )
            tr_html_list = []
            for r in rows:
                tds = "".join(
                    f'<td{f" class=\"{aligns[idx]}\"" if idx < len(aligns) and aligns[idx] else ""}>{render_inline(c)}</td>'
                    for idx, c in enumerate(r)
                )
                tr_html_list.append(f"<tr>{tds}</tr>")
            body_parts.append(
                f'<div class="table-container"><table><thead><tr>{th_html}</tr></thead>'
                f'<tbody>{"".join(tr_html_list)}</tbody></table></div>'
            )
            continue

        # Lists (ul / ol with nested items)
        if re.match(r"^(\s*)([-*]|\d+\.)\s+", line):
            list_stack: list[tuple[int, str]] = []
            list_html: list[str] = []
            while i < len(lines) and lines[i].strip():
                cur = lines[i]
                m_l = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", cur)
                if not m_l:
                    break
                indent = len(m_l.group(1))
                tag = "ol" if m_l.group(2).endswith(".") else "ul"
                item_text = m_l.group(3)
                if not list_stack:
                    list_stack.append((indent, tag))
                    list_html.append(f"<{tag}>")
                elif indent > list_stack[-1][0]:
                    list_stack.append((indent, tag))
                    list_html.append(f"<{tag}>")
                else:
                    while list_stack and indent < list_stack[-1][0]:
                        _, old_tag = list_stack.pop()
                        list_html.append(f"</li></{old_tag}>")
                    if list_stack and tag != list_stack[-1][1]:
                        _, old_tag = list_stack.pop()
                        list_html.append(f"</li></{old_tag}><{tag}>")
                        list_stack.append((indent, tag))
                    else:
                        list_html.append("</li>")
                list_html.append(f"<li>{render_inline(item_text)}")
                i += 1
            while list_stack:
                _, old_tag = list_stack.pop()
                list_html.append(f"</li></{old_tag}>")
            body_parts.append("".join(list_html))
            continue

        # Paragraph
        body_parts.append(f"<p>{render_inline(stripped)}</p>")
        i += 1

    # Remove redundant in-body ## 목차 section if present
    cleaned_parts: list[str] = []
    skip_toc = False
    for part in body_parts:
        if re.match(r'^<h2 id="목차">목차</h2>$', part):
            skip_toc = True
            continue
        if skip_toc:
            if part.startswith("<h2 ") or part.startswith("<div class=\"notice-banner\""):
                skip_toc = False
            else:
                continue
        cleaned_parts.append(part)

    return h1_title, meta_items, "\n".join(cleaned_parts), toc_groups


CSS_BLOCK = """
:root {
  --bg-primary: #0f172a; --bg-secondary: #151e2e; --bg-card: #192334; --bg-accent: #243146;
  --text-main: #f1f5f9; --text-heading: #f8fafc; --text-body: #d8e1ec; --text-muted: #94a3b8; --text-dim: #64748b;
  --primary: #60a5fa; --primary-hover: #93c5fd; --primary-tint: rgba(96, 165, 250, 0.14);
  --link: #7dd3fc; --link-hover: #bae6fd;
  --accent-blue: #7dd3fc; --accent-green: #4ade80; --accent-amber: #fbbf24; --accent-purple: #c4b5fd;
  --border: #2c3a50; --code-bg: #0c1322; --code-text: #e2e8f0; --inline-code-bg: rgba(148, 163, 184, 0.14); --inline-code-border: rgba(148, 163, 184, 0.24);
  --table-th-bg: #131c2b; --table-th-text: #e2e8f0; --table-hover: rgba(148, 163, 184, 0.08);
  --formula-bg: #162032; --formula-desc-bg: #0f172a;
  --sidebar-header-bg: rgba(15, 23, 42, 0.55); --sidebar-width: 320px;
  --neg-text: #fda4af; --badge-red-bg: rgba(251, 113, 133, 0.14); --badge-red-text: #fda4af;
}
[data-theme="light"] {
  --bg-primary: #f8fafc; --bg-secondary: #ffffff; --bg-card: #ffffff; --bg-accent: #f1f5f9;
  --text-main: #0f172a; --text-heading: #0f172a; --text-body: #334155; --text-muted: #64748b; --text-dim: #94a3b8;
  --primary: #1d4ed8; --primary-hover: #1e40af; --primary-tint: rgba(29, 78, 216, 0.08);
  --link: #0369a1; --link-hover: #075985;
  --accent-blue: #0284c7; --accent-green: #059669; --accent-amber: #b45309; --accent-purple: #7c3aed;
  --border: #dde4ee; --code-bg: #f1f5f9; --code-text: #1e293b; --inline-code-bg: #eef2f6; --inline-code-border: #cbd5e1;
  --table-th-bg: #f1f5f9; --table-th-text: #0f172a; --table-hover: #f8fafc;
  --formula-bg: #ffffff; --formula-desc-bg: #f8fafc;
  --sidebar-header-bg: #f8fafc;
  --neg-text: #be123c; --badge-red-bg: rgba(225, 29, 72, 0.10); --badge-red-text: #be123c;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
a { color: var(--link); text-decoration: none; font-weight: 500; transition: color 0.15s; }
a:visited { color: var(--link); }
a:hover { color: var(--link-hover); text-decoration: underline; }
a:focus-visible { outline: 2px solid var(--link); outline-offset: 2px; border-radius: 3px; }
body { font-family: "Pretendard", -apple-system, BlinkMacSystemFont, system-ui, Roboto, sans-serif; background-color: var(--bg-primary); color: var(--text-main); line-height: 1.72; display: flex; min-height: 100vh; }
aside.sidebar { position: fixed; top: 0; left: 0; width: var(--sidebar-width); height: 100vh; background-color: var(--bg-secondary); border-right: 1px solid var(--border); display: flex; flex-direction: column; z-index: 100; }
.sidebar-header { padding: 16px 20px; border-bottom: 1px solid var(--border); background-color: var(--sidebar-header-bg); display: flex; align-items: center; justify-content: space-between; gap: 8px; }
.sidebar-title h2 { font-size: 0.96rem; font-weight: 800; color: var(--text-heading); border: none; padding: 0; margin: 0; }
.sidebar-title p { font-size: 0.74rem; color: var(--text-muted); margin: 2px 0 0 0; }
.theme-toggle-btn { background: var(--bg-accent); border: 1px solid var(--border); color: var(--text-main); padding: 6px 10px; border-radius: 6px; cursor: pointer; font-size: 0.78rem; font-weight: 600; display: flex; align-items: center; gap: 5px; white-space: nowrap; }
.theme-toggle-btn:hover { background: var(--primary-tint); border-color: var(--primary); color: var(--primary); }
.sidebar-toolbar { padding: 10px 16px; border-bottom: 1px solid var(--border); display: flex; flex-direction: column; gap: 8px; }
.sidebar-search input { width: 100%; padding: 7px 10px; background-color: var(--bg-primary); border: 1px solid var(--border); border-radius: 6px; color: var(--text-main); font-size: 0.82rem; outline: none; }
.sidebar-search input:focus { border-color: var(--primary); }
.sidebar-actions { display: flex; justify-content: space-between; gap: 6px; }
.action-btn { flex: 1; padding: 4px 8px; background: var(--bg-primary); border: 1px solid var(--border); border-radius: 4px; color: var(--text-muted); font-size: 0.72rem; font-weight: 600; cursor: pointer; text-align: center; }
.action-btn:hover { color: var(--text-main); border-color: var(--primary); background: var(--bg-accent); }
nav.toc-nav { flex: 1; overflow-y: auto; padding: 12px 10px; }
.toc-nav ul { list-style: none; padding-left: 0; margin: 0; }
.toc-group { margin-bottom: 4px; border-radius: 6px; }
.toc-group-header { display: flex; align-items: center; justify-content: space-between; border-radius: 6px; }
.toc-group-header:hover { background-color: var(--bg-accent); }
.toc-group-header a.nav-h1 { flex: 1; display: block; padding: 6px 10px; color: var(--text-main); font-size: 0.82rem; font-weight: 700; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.toc-group-header a.nav-h1:visited { color: var(--text-main); }
.toc-toggle-icon { padding: 6px 10px; cursor: pointer; color: var(--text-dim); font-size: 0.7rem; user-select: none; transition: transform 0.2s; }
.toc-group.open .toc-toggle-icon { transform: rotate(90deg); }
.toc-subgroup { display: none; padding-left: 10px; margin: 2px 0 4px 12px; border-left: 2px solid var(--border); }
.toc-group.open .toc-subgroup { display: block; }
.toc-subgroup a { display: block; padding: 4px 8px; color: var(--text-muted); font-size: 0.78rem; border-radius: 4px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.toc-subgroup a:visited { color: var(--text-muted); }
.toc-subgroup a:hover { color: var(--text-main); background-color: var(--bg-accent); text-decoration: none; }
.toc-nav a.active, .toc-nav a.active:visited { color: var(--primary) !important; background-color: var(--primary-tint); font-weight: 700; }
.sidebar-footer { padding: 10px 14px; border-top: 1px solid var(--border); font-size: 0.76rem; color: var(--text-muted); display: flex; flex-direction: column; gap: 6px; }
.sidebar-nav-pills { display: flex; flex-wrap: wrap; gap: 4px; }
.nav-pill { padding: 2px 7px; border-radius: 4px; border: 1px solid var(--border); background: var(--bg-primary); font-size: 0.71rem; color: var(--link); }
.nav-pill.current { background: var(--primary-tint); border-color: var(--primary); color: var(--primary); font-weight: 700; }
main.content { margin-left: var(--sidebar-width); flex: 1; padding: 36px 48px; max-width: 1280px; }
header.doc-header { margin-bottom: 28px; padding-bottom: 18px; border-bottom: 1px solid var(--border); }
header.doc-header h1 { font-size: 1.88rem; font-weight: 800; color: var(--text-heading); margin-bottom: 10px; letter-spacing: -0.02em; }
.doc-meta-list { list-style: none; padding: 0; margin: 10px 0 0 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 8px; }
.doc-meta-list li { background: var(--bg-card); border: 1px solid var(--border); border-left: 3px solid var(--primary); border-radius: 6px; padding: 8px 12px; font-size: 0.84rem; color: var(--text-body); }
.notice-banner { background: var(--primary-tint); border: 1px solid var(--primary); border-left: 4px solid var(--primary); border-radius: 8px; padding: 14px 18px; margin: 14px 0 22px 0; }
.notice-banner-title { font-size: 0.94rem; font-weight: 800; color: var(--primary); margin-bottom: 6px; }
.notice-banner ul { margin: 0; padding-left: 18px; }
.notice-banner li { color: var(--text-main); font-size: 0.9rem; margin-bottom: 3px; }
h2 { font-size: 1.35rem; font-weight: 800; color: var(--text-heading); border-bottom: 1px solid var(--border); border-left: 4px solid var(--primary); padding: 2px 0 8px 12px; margin: 28px 0 16px 0; scroll-margin-top: 28px; }
h3 { font-size: 1.09rem; font-weight: 700; color: var(--primary); margin: 22px 0 10px 0; scroll-margin-top: 28px; }
h4 { font-size: 0.96rem; font-weight: 700; color: var(--text-heading); margin: 16px 0 8px 0; }
p, ul, ol { margin-bottom: 11px; color: var(--text-body); font-size: 0.94rem; }
ul, ol { padding-left: 22px; }
li { margin-bottom: 5px; }
.table-container { width: 100%; overflow-x: auto; margin: 12px 0 20px 0; background-color: var(--bg-card); border: 1px solid var(--border); border-radius: 8px; }
table { width: 100%; border-collapse: collapse; font-size: 0.85rem; text-align: left; }
th, td { padding: 11px 14px; border-bottom: 1px solid var(--border); vertical-align: top; font-variant-numeric: tabular-nums; }
th { background-color: var(--table-th-bg); color: var(--table-th-text); font-weight: 700; white-space: nowrap; }
tr:last-child td { border-bottom: none; }
tr:hover td { background-color: var(--table-hover); }
.text-center { text-align: center; }
.text-right { text-align: right; }
code { font-family: "JetBrains Mono", "Consolas", monospace; background-color: var(--inline-code-bg); border: 1px solid var(--inline-code-border); padding: 1px 6px; border-radius: 4px; color: var(--code-text); font-size: 0.84em; }
pre { background-color: var(--code-bg); border: 1px solid var(--border); border-radius: 8px; padding: 14px 16px; overflow-x: auto; margin: 12px 0 18px 0; }
pre code { background: none; border: none; padding: 0; font-size: 0.82rem; line-height: 1.55; color: var(--code-text); }
.formula-box { background-color: var(--formula-desc-bg); border: 1px solid var(--border); border-left: 4px solid var(--primary); border-radius: 6px; padding: 12px 16px; margin: 10px 0 14px 0; overflow-x: auto; font-variant-numeric: tabular-nums; }
.callout-card { background-color: var(--formula-bg); border: 1px solid var(--border); border-left: 4px solid var(--primary); border-radius: 8px; padding: 14px 18px; margin: 12px 0 18px 0; }
.flow-box { background: var(--bg-card); border: 1px solid var(--border); border-radius: 8px; padding: 12px 16px; margin: 12px 0 18px 0; }
.flow-box-title { font-size: 0.78rem; font-weight: 700; color: var(--primary); margin-bottom: 6px; }
.flow-steps { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; font-size: 0.84rem; color: var(--text-main); }
.flow-node { background: var(--bg-accent); border: 1px solid var(--border); border-radius: 6px; padding: 6px 10px; }
.flow-arrow { color: var(--primary); font-weight: 700; }
.toast { position: fixed; bottom: 24px; right: 24px; background-color: var(--bg-secondary); border: 1px solid var(--primary); color: var(--text-main); padding: 10px 18px; border-radius: 8px; box-shadow: 0 10px 15px -3px rgba(0,0,0,0.25); font-size: 0.84rem; font-weight: 600; z-index: 2000; opacity: 0; transform: translateY(20px); transition: opacity 0.2s, transform 0.2s; pointer-events: none; }
.toast.show { opacity: 1; transform: translateY(0); }
@media (max-width: 960px) { aside.sidebar { position: static; width: 100%; height: auto; } body { flex-direction: column; } main.content { margin-left: 0; padding: 20px 16px; } }
""".strip()

JS_BLOCK = """
function toggleTheme(){const h=document.documentElement;const d=h.getAttribute('data-theme')==='dark';const n=d?'light':'dark';h.setAttribute('data-theme',n);document.getElementById('theme-icon').innerText=d?'🌙':'☀️';document.getElementById('theme-text').innerText=d?'다크':'화이트';localStorage.setItem('rr_theme',n);showToast(d?'화이트 테마 전환':'다크 테마 전환');}
const savedTheme=localStorage.getItem('rr_theme');
if(savedTheme==='light'){document.documentElement.setAttribute('data-theme','light');document.getElementById('theme-icon').innerText='🌙';document.getElementById('theme-text').innerText='다크';}
function toggleGroupManual(id){const g=document.getElementById(id);if(g)g.classList.toggle('open');}
function expandAllTOC(){document.querySelectorAll('.toc-group').forEach(g=>g.classList.add('open'));}
function collapseAllTOC(){document.querySelectorAll('.toc-group').forEach(g=>g.classList.remove('open'));}
function filterTOC(){const v=document.getElementById('toc-filter').value.toLowerCase();document.querySelectorAll('.toc-group').forEach(g=>{if(g.innerText.toLowerCase().includes(v)){g.style.display='';if(v)g.classList.add('open');}else{g.style.display='none';}});}
window.addEventListener('scroll',()=>{const hs=document.querySelectorAll('h2[id],h3[id]');let cid='';hs.forEach(h=>{if(h.getBoundingClientRect().top<=130)cid=h.getAttribute('id');});if(cid){document.querySelectorAll('.toc-nav a').forEach(a=>a.classList.toggle('active',a.getAttribute('href')==='#'+cid));}});
function showToast(m){const t=document.getElementById('toast');document.getElementById('toast-msg').innerText=m;t.classList.add('show');setTimeout(()=>t.classList.remove('show'),2200);}
""".strip()


def build_doc(src_md: str, dst_html: str, sidebar_title: str, doc_title: str) -> None:
    md_path = ROOT_DIR / src_md
    md_text = md_path.read_text(encoding="utf-8")
    h1_title, meta_items, body_html, toc_groups = parse_markdown(md_text)

    toc_html_items = []
    for idx, grp in enumerate(toc_groups):
        children_html = "".join(f'<a href="#{c["id"]}">{html.escape(c["title"])}</a>' for c in grp["children"])
        toggle_icon = f'<span class="toc-toggle-icon" onclick="toggleGroupManual(\'grp-{idx}\')">▶</span>' if children_html else ""
        sub_div = f'<div class="toc-subgroup">{children_html}</div>' if children_html else ""
        toc_html_items.append(
            f'<li class="toc-group open" id="grp-{idx}"><div class="toc-group-header">'
            f'<a class="nav-h1" href="#{grp["id"]}">{html.escape(grp["title"])}</a>{toggle_icon}</div>{sub_div}</li>'
        )
    toc_html = f'<ul>{"".join(toc_html_items)}</ul>'

    pills_html = "".join(
        f'<a class="nav-pill{" current" if d_html == dst_html else ""}" href="{d_html}">{pill}</a>'
        for _, d_html, _, pill, _ in DERBY_DOCS
    )
    meta_html = "".join(f"<li>{render_inline(m)}</li>" for m in meta_items)

    out_html = f"""<!DOCTYPE html>
<html lang="ko" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(doc_title)}</title>
<link rel="stylesheet" as="style" crossorigin href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css" />
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body, {{delimiters: [{{left: '$$', right: '$$', display: true}}, {{left: '$', right: '$', display: false}}]}});"></script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
<style>
{CSS_BLOCK}
</style>
</head>
<body>
<aside class="sidebar">
  <div class="sidebar-header">
    <div class="sidebar-title"><h2>{html.escape(sidebar_title)}</h2><p>Derby Race (v2.5.1)</p></div>
    <button class="theme-toggle-btn" onclick="toggleTheme()" type="button"><span id="theme-icon">☀️</span><span id="theme-text">화이트</span></button>
  </div>
  <div class="sidebar-toolbar">
    <div class="sidebar-search"><input type="text" id="toc-filter" placeholder="목차 검색..." oninput="filterTOC()" /></div>
    <div class="sidebar-actions"><button class="action-btn" onclick="expandAllTOC()" type="button">전체 펼치기</button><button class="action-btn" onclick="collapseAllTOC()" type="button">전체 접기</button></div>
  </div>
  <nav class="toc-nav">{toc_html}</nav>
  <div class="sidebar-footer">
    <div>📂 <strong>더비레이스 v2.5.1 분리 문서</strong></div>
    <div class="sidebar-nav-pills">{pills_html}</div>
  </div>
</aside>
<main class="content">
  <header class="doc-header">
    <h1>{html.escape(h1_title)}</h1>
    <ul class="doc-meta-list">{meta_html}</ul>
  </header>
  {body_html}
</main>
<div class="toast" id="toast"><span>ℹ️</span><span id="toast-msg">알림</span></div>
<script>
{JS_BLOCK}
</script>
</body>
</html>
"""
    (ROOT_DIR / dst_html).write_text(out_html, encoding="utf-8")
    print(f"  [BUILT] {dst_html} ({len(out_html):,} bytes)")


def main() -> int:
    print("=== Derby Race v2.5.1 HTML 10종 빌드 시작 ===")
    for src_md, dst_html, sidebar_title, _, doc_title in DERBY_DOCS:
        build_doc(src_md, dst_html, sidebar_title, doc_title)
    print(f"=== 완료: {len(DERBY_DOCS)}종 ===")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
