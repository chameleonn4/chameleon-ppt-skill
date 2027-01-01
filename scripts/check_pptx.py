#!/usr/bin/env python3
"""检查 PPTX 的字号、字数、套话和讲稿长度。需要：pip install python-pptx

用法：python check_pptx.py 文件.pptx [--minutes 20] [--min-pt 12] [--max-chars 240]
字号按 13.33 英寸宽的页面折算。脚本只提示，不修改文件。有提示时退出码为 1。
"""
import argparse
import re
import sys

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

CLICHES = ["赋能", "闭环", "抓手", "范式跃迁", "深度融合", "全方位", "助力", "引领", "一站式",
           "综上所述", "值得注意的是", "先给结论", "打造", "颠覆"]
CHARS_PER_MINUTE = 250


def count(text):
    """中文按字算，英文和数字按词算。"""
    return len(re.findall(r"[\u4e00-\u9fff]|[A-Za-z0-9]+(?:[.\-_][A-Za-z0-9]+)*", text))


def text_frames(shapes):
    for shape in shapes:
        if shape.shape_type == MSO_SHAPE_TYPE.GROUP:
            yield from text_frames(shape.shapes)
        elif getattr(shape, "has_table", False) and shape.has_table:
            for row in shape.table.rows:
                for cell in row.cells:
                    yield cell.text_frame
        elif shape.has_text_frame:
            yield shape.text_frame


def main():
    ap = argparse.ArgumentParser(description="检查 PPTX 的字号、字数、套话和讲稿长度")
    ap.add_argument("pptx")
    ap.add_argument("--minutes", type=float, help="汇报时长，用来核对讲稿总字数")
    ap.add_argument("--min-pt", type=float, default=12, help="最小字号，默认 12")
    ap.add_argument("--max-chars", type=int, default=240, help="每页字数提示线，默认 240")
    args = ap.parse_args()

    prs = Presentation(args.pptx)
    scale = 13.333 / (prs.slide_width / 914400)
    issues, notes_total = [], 0
    for no, slide in enumerate(prs.slides, 1):
        body, small = "", {}
        for frame in text_frames(slide.shapes):
            body += frame.text + "\n"
            for para in frame.paragraphs:
                for run in para.runs:
                    if run.font.size and run.text.strip() and run.font.size.pt * scale < args.min_pt - 0.05:
                        small.setdefault(round(run.font.size.pt * scale, 1), run.text.strip()[:16])
        notes = slide.notes_slide.notes_text_frame.text if slide.has_notes_slide else ""
        notes_total += count(notes)
        for pt, sample in sorted(small.items()):
            issues.append((no, f"字号只有 {pt} 磅：{sample}"))
        if count(body) > args.max_chars:
            issues.append((no, f"页面有 {count(body)} 字，超过 {args.max_chars}，看看能不能删"))
        if not notes.strip():
            issues.append((no, "没有讲稿"))
        for where, text in (("页面", body), ("讲稿", notes)):
            hit = [w for w in CLICHES if w in text]
            if hit:
                issues.append((no, f"{where}里有套话：{'、'.join(hit)}"))

    for no, message in issues:
        print(f"第 {no} 页  {message}")
    spoken = notes_total / CHARS_PER_MINUTE
    print(f"共 {len(prs.slides)} 页，讲稿 {notes_total} 字，约 {spoken:.0f} 分钟")
    over = bool(args.minutes and spoken > args.minutes)
    if over:
        print(f"讲稿超出 {args.minutes:g} 分钟，建议压到 {int(args.minutes * CHARS_PER_MINUTE)} 字以内")
    sys.exit(1 if issues or over else 0)


if __name__ == "__main__":
    main()
