#!/usr/bin/env python3
"""Inspect DOCX formatting and emit a JSON snapshot for thesis format checks."""

from __future__ import annotations

import argparse
import json
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET

NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "wp": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
}


def qn(tag: str) -> str:
    prefix, local = tag.split(":")
    return f"{{{NS[prefix]}}}{local}"


def attr(el: ET.Element | None, name: str) -> str | None:
    if el is None:
        return None
    return el.attrib.get(qn(name))


def text_of(el: ET.Element) -> str:
    return "".join(t.text or "" for t in el.findall(".//w:t", NS)).strip()


def twips_to_cm(value: str | None) -> float | None:
    if not value:
        return None
    try:
        return round(int(value) / 1440 * 2.54, 2)
    except ValueError:
        return None


def half_points(value: str | None) -> float | None:
    if not value:
        return None
    try:
        return int(value) / 2
    except ValueError:
        return None


def para_props(p: ET.Element) -> dict:
    ppr = p.find("w:pPr", NS)
    rpr = p.find("w:r/w:rPr", NS)
    spacing = ppr.find("w:spacing", NS) if ppr is not None else None
    ind = ppr.find("w:ind", NS) if ppr is not None else None
    fonts = rpr.find("w:rFonts", NS) if rpr is not None else None
    size = rpr.find("w:sz", NS) if rpr is not None else None
    return {
        "style": attr(ppr.find("w:pStyle", NS), "w:val") if ppr is not None else None,
        "alignment": attr(ppr.find("w:jc", NS), "w:val") if ppr is not None else None,
        "outline_level": attr(ppr.find("w:outlineLvl", NS), "w:val") if ppr is not None else None,
        "spacing_before": attr(spacing, "w:before"),
        "spacing_after": attr(spacing, "w:after"),
        "line_spacing": attr(spacing, "w:line"),
        "first_line_indent": attr(ind, "w:firstLine"),
        "left_indent": attr(ind, "w:left"),
        "font_ascii": attr(fonts, "w:ascii"),
        "font_east_asia": attr(fonts, "w:eastAsia"),
        "font_size_pt": half_points(attr(size, "w:val")),
        "bold": rpr.find("w:b", NS) is not None if rpr is not None else False,
    }


def inspect_docx(path: Path) -> dict:
    with zipfile.ZipFile(path) as zf:
        document = ET.fromstring(zf.read("word/document.xml"))
        styles = ET.fromstring(zf.read("word/styles.xml")) if "word/styles.xml" in zf.namelist() else None
        rels = [n for n in zf.namelist() if n.startswith("word/_rels/") and n.endswith(".rels")]
        header_files = [n for n in zf.namelist() if n.startswith("word/header")]
        footer_files = [n for n in zf.namelist() if n.startswith("word/footer")]
        media_files = [n for n in zf.namelist() if n.startswith("word/media/")]

    body = document.find("w:body", NS)
    paragraphs = body.findall("w:p", NS) if body is not None else []
    tables = body.findall("w:tbl", NS) if body is not None else []
    sections = document.findall(".//w:sectPr", NS)

    style_counts: Counter[str] = Counter()
    format_counts: Counter[str] = Counter()
    samples_by_style: dict[str, list[str]] = defaultdict(list)
    headings = []
    empty_count = 0

    for p in paragraphs:
        txt = text_of(p)
        if not txt:
            empty_count += 1
        props = para_props(p)
        style = props["style"] or "(none)"
        style_counts[style] += 1
        key = json.dumps(props, ensure_ascii=False, sort_keys=True)
        format_counts[key] += 1
        if txt and len(samples_by_style[style]) < 5:
            samples_by_style[style].append(txt[:120])
        if props["outline_level"] is not None or style.lower().startswith("heading"):
            headings.append({"text": txt[:160], **props})

    section_info = []
    for sect in sections:
        pg_mar = sect.find("w:pgMar", NS)
        pg_sz = sect.find("w:pgSz", NS)
        section_info.append(
            {
                "page_width_twips": attr(pg_sz, "w:w"),
                "page_height_twips": attr(pg_sz, "w:h"),
                "margin_top_cm": twips_to_cm(attr(pg_mar, "w:top")),
                "margin_bottom_cm": twips_to_cm(attr(pg_mar, "w:bottom")),
                "margin_left_cm": twips_to_cm(attr(pg_mar, "w:left")),
                "margin_right_cm": twips_to_cm(attr(pg_mar, "w:right")),
                "header_cm": twips_to_cm(attr(pg_mar, "w:header")),
                "footer_cm": twips_to_cm(attr(pg_mar, "w:footer")),
            }
        )

    style_defs = []
    if styles is not None:
        for st in styles.findall("w:style", NS):
            name_el = st.find("w:name", NS)
            style_defs.append(
                {
                    "style_id": attr(st, "w:styleId"),
                    "type": attr(st, "w:type"),
                    "name": attr(name_el, "w:val"),
                }
            )

    return {
        "file": str(path),
        "paragraph_count": len(paragraphs),
        "empty_paragraph_count": empty_count,
        "table_count": len(tables),
        "image_count": len(media_files),
        "header_part_count": len(header_files),
        "footer_part_count": len(footer_files),
        "relationship_part_count": len(rels),
        "sections": section_info,
        "top_styles": style_counts.most_common(30),
        "sample_text_by_style": dict(samples_by_style),
        "headings": headings[:200],
        "common_paragraph_formats": [
            {"count": count, "format": json.loads(key)} for key, count in format_counts.most_common(20)
        ],
        "style_definitions": style_defs[:300],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect DOCX formatting for thesis checks.")
    parser.add_argument("docx", type=Path)
    parser.add_argument("--output", "-o", type=Path)
    args = parser.parse_args()
    report = inspect_docx(args.docx)
    text = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text)


if __name__ == "__main__":
    main()
