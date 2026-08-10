"""生成《AI 模型参数与开源合规判例汇编》Word 文档。

数据源：data/cases.json（10 个案例，均带 sources 与 verified 字段）
用法：python tools/build_case_doc.py
"""
import json
import os
import datetime
from collections import Counter, defaultdict

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "cases.json")
OUTDIR = os.path.join(ROOT, "output")
OUTFILE = os.path.join(OUTDIR, "智法护航·AI模型参数与开源合规判例汇编.docx")

BLUE = RGBColor(0x1E, 0x40, 0xAF)
DARK = RGBColor(0x1E, 0x29, 0x3B)
GREY = RGBColor(0x64, 0x74, 0x8B)
RED = RGBColor(0xB9, 0x1C, 0x1C)


# ---------- 基础排版工具 ----------
def set_font(run, name="微软雅黑", size=10.5, bold=False, color=None):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    if color is not None:
        run.font.color.rgb = color
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)


def para(doc, text="", size=10.5, bold=False, color=None, align=None,
         space_after=4, indent=None, name="微软雅黑"):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.35
    if indent is not None:
        p.paragraph_format.left_indent = Cm(indent)
    r = p.add_run(text)
    set_font(r, name=name, size=size, bold=bold, color=color)
    return p


def heading(doc, text, level=1):
    sizes = {1: 16, 2: 13, 3: 11.5}
    colors = {1: DARK, 2: BLUE, 3: DARK}
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14 if level == 1 else 10)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(text)
    set_font(r, size=sizes[level], bold=True, color=colors[level])
    return p


def bullets(doc, items, prefix="•", indent=0.6):
    for it in items:
        para(doc, f"{prefix} {it}", size=10.5, indent=indent, space_after=2)


def kv_table(doc, rows, widths=(3.2, 12.8)):
    t = doc.add_table(rows=0, cols=2)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for k, v in rows:
        cells = t.add_row().cells
        cells[0].width = Cm(widths[0])
        cells[1].width = Cm(widths[1])
        p0 = cells[0].paragraphs[0]
        set_font(p0.add_run(k), size=10, bold=True, color=DARK)
        p1 = cells[1].paragraphs[0]
        set_font(p1.add_run(str(v)), size=10)
    return t


# ---------- 文档主体 ----------
def build():
    cases = json.load(open(DATA, encoding="utf-8"))
    doc = Document()

    # 页面设置
    sec = doc.sections[0]
    sec.left_margin = Cm(2.4)
    sec.right_margin = Cm(2.4)
    sec.top_margin = Cm(2.4)
    sec.bottom_margin = Cm(2.2)

    normal = doc.styles["Normal"]
    normal.font.name = "微软雅黑"
    normal.font.size = Pt(10.5)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")

    # ===== 封面 =====
    para(doc, "", space_after=48)
    para(doc, "智法护航", size=26, bold=True, color=BLUE,
         align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6)
    para(doc, "AI 模型参数与开源合规判例汇编", size=19, bold=True, color=DARK,
         align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)
    para(doc, "—— AI 模型结构与参数法律保护平台 · 配套资料 ——",
         size=11, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=40)

    verified_n = sum(1 for c in cases if c.get("verified"))
    para(doc, f"收录判例：{len(cases)} 件（已核验 {verified_n} 件 / 待核实 {len(cases) - verified_n} 件）",
         size=11, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
    para(doc, f"编制日期：{datetime.date.today().strftime('%Y 年 %m 月 %d 日')}",
         size=11, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
    para(doc, "资料性质：项目研究用途，不构成法律意见",
         size=11, color=RED, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)

    doc.add_page_break()

    # ===== 一、编制说明 =====
    heading(doc, "一、编制说明", 1)

    heading(doc, "1.1 编制目的", 2)
    para(doc, "本汇编为「智法护航——AI 模型结构与参数法律保护平台」的配套资料。原网页版"
              "「案例数据库」模块已下线，其判例内容整理为本文档，继续作为《基于模型指纹技术的 AI 资产"
              "保护与侵权取证技术规范》与《AI 企业开源合规与权益保护实务指南》的引证来源。"
              "平台白皮书与 FAQ 中出现的案例编号（C001—C010）均指向本汇编。")

    heading(doc, "1.2 数据来源与核验规则", 2)
    bullets(doc, [
        "全部案例信息提取自公开司法裁判文书、法院官方通报及权威媒体报道，逐条附来源链接（见各案「资料来源」栏）。",
        "每条案例标注 verified 状态：True 表示案号、裁判时间、判赔金额、裁判要点已与公开来源比对一致；"
        "False 表示信息不完整或暂未检索到生效判决，属占位/待核实条目。",
        "裁判要点为对判决说理的摘录归纳，非判决原文逐字引用；引用于正式场合前应回溯原始裁判文书。",
        "「对模型指纹取证的启示」「对开源合规的启示」两栏为项目组基于判决所作的分析推论，属研究观点，非司法认定。",
    ])

    heading(doc, "1.3 使用限制", 2)
    para(doc, "本汇编仅供项目研究与教学演示使用。案例的类型化归纳与启示分析不构成对任何具体争议的"
              "法律意见，亦不得作为诉讼依据。实际适用请以生效裁判文书原文及执业律师意见为准。",
         color=RED)

    doc.add_page_break()

    # ===== 二、案例索引表 =====
    heading(doc, "二、案例索引表", 1)
    para(doc, "按案例编号排列。「状态」列标注核验情况，「待核实」条目需后续补充或替换。",
         size=10, color=GREY, space_after=8)

    t = doc.add_table(rows=1, cols=6)
    t.style = "Table Grid"
    hdr = ["编号", "案件名称", "审理法院", "侵权类型", "裁判依据", "状态"]
    widths = [1.4, 5.2, 3.4, 2.6, 3.4, 1.6]
    for i, h in enumerate(hdr):
        cell = t.rows[0].cells[i]
        cell.width = Cm(widths[i])
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_font(p.add_run(h), size=9.5, bold=True, color=BLUE)

    for c in cases:
        row = t.add_row().cells
        vals = [
            c["id"],
            c.get("short") or c.get("title", ""),
            c.get("court", "—"),
            c.get("infringe_type", "—"),
            c.get("legal_basis", "—"),
            "已核验" if c.get("verified") else "待核实",
        ]
        for i, v in enumerate(vals):
            row[i].width = Cm(widths[i])
            p = row[i].paragraphs[0]
            if i in (0, 5):
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            color = RED if (i == 5 and not c.get("verified")) else None
            set_font(p.add_run(str(v)), size=9, color=color)

    doc.add_page_break()

    # ===== 三、案例详述 =====
    heading(doc, "三、案例详述", 1)

    for idx, c in enumerate(cases):
        flag = "" if c.get("verified") else "【待核实】"
        heading(doc, f"{c['id']}　{c.get('title', '')} {flag}", 2)

        if not c.get("verified"):
            para(doc, f"⚠ 本条为占位/待核实条目。{c.get('notes', '')}",
                 size=10, color=RED, space_after=6)

        kv_table(doc, [
            ("审理法院", c.get("court", "—")),
            ("案号", c.get("case_no", "—")),
            ("裁判时间", c.get("date", "—")),
            ("侵权类型", c.get("infringe_type", "—")),
            ("裁判依据", c.get("legal_basis", "—")),
            ("法条指引", c.get("legal_article", "—")),
            ("判赔金额", c.get("amount", "—")),
            ("争议焦点", c.get("focus", "—")),
        ])
        para(doc, "", space_after=4)

        heading(doc, "案情简介", 3)
        para(doc, c.get("summary", "—"))

        if c.get("difficulty"):
            heading(doc, "司法难点", 3)
            bullets(doc, c["difficulty"])

        if c.get("holding"):
            heading(doc, "裁判要点", 3)
            for i, h in enumerate(c["holding"], 1):
                para(doc, f"{i}. {h}", indent=0.6, space_after=2)

        heading(doc, "对模型指纹取证的启示", 3)
        para(doc, c.get("implication_fp", "—"), indent=0.3)

        heading(doc, "对开源合规的启示", 3)
        para(doc, c.get("implication_oss", "—"), indent=0.3)

        if c.get("keywords"):
            para(doc, "关键词：" + "、".join(c["keywords"]),
                 size=9.5, color=GREY, space_after=2)

        heading(doc, "资料来源", 3)
        for s in c.get("sources", []):
            if isinstance(s, dict):
                line = f"• {s.get('title', '')}　{s.get('url', '')}"
            else:
                line = f"• {s}"
            para(doc, line, size=9, color=GREY, indent=0.4, space_after=1)

        if idx != len(cases) - 1:
            doc.add_page_break()

    # ===== 四、类型化归纳 =====
    doc.add_page_break()
    heading(doc, "四、类型化归纳", 1)

    by_type = Counter(c.get("infringe_type", "未分类") for c in cases)
    by_basis = Counter(c.get("legal_basis", "未分类") for c in cases)
    grouped = defaultdict(list)
    for c in cases:
        grouped[c.get("infringe_type", "未分类")].append(c["id"])

    heading(doc, "4.1 按侵权类型分布", 2)
    t2 = doc.add_table(rows=1, cols=3)
    t2.style = "Table Grid"
    for i, h in enumerate(["侵权类型", "件数", "案例编号"]):
        p = t2.rows[0].cells[i].paragraphs[0]
        set_font(p.add_run(h), size=10, bold=True, color=BLUE)
    for k, v in by_type.most_common():
        row = t2.add_row().cells
        set_font(row[0].paragraphs[0].add_run(k), size=10)
        set_font(row[1].paragraphs[0].add_run(str(v)), size=10)
        set_font(row[2].paragraphs[0].add_run("、".join(grouped[k])), size=10)

    para(doc, "", space_after=8)
    heading(doc, "4.2 按裁判依据分布", 2)
    t3 = doc.add_table(rows=1, cols=2)
    t3.style = "Table Grid"
    for i, h in enumerate(["裁判依据", "件数"]):
        p = t3.rows[0].cells[i].paragraphs[0]
        set_font(p.add_run(h), size=10, bold=True, color=BLUE)
    for k, v in by_basis.most_common():
        row = t3.add_row().cells
        set_font(row[0].paragraphs[0].add_run(k), size=10)
        set_font(row[1].paragraphs[0].add_run(str(v)), size=10)

    para(doc, "", space_after=8)
    heading(doc, "4.3 裁判规律小结", 2)
    bullets(doc, [
        "模型参数与算法本身难以直接落入著作权、专利的保护客体，实践中多回到《反不正当竞争法》"
        "一般条款或商业秘密条款作个案判断（C001、C002、C008、C009）。",
        "开源许可证在国内司法实践中被认定为具有合同性质，违反 GPL 等强著佐权协议可能导致"
        "授权终止并承担侵权责任（C003—C007）。",
        "技术事实查明是共性难点：法院普遍接受「接触 + 实质性相似」推定路径，"
        "并在权利人完成初步举证后将证明责任转移至被诉方（C002、C009）。",
        "模型蒸馏这一新型争议形态目前尚未检索到国内生效判决（C010），"
        "是本项目「技术规范」需要前瞻性回应的空白地带。",
    ])

    # ===== 五、待核实清单 =====
    heading(doc, "五、待核实与后续调整清单", 1)
    pending = [c for c in cases if not c.get("verified")]
    if pending:
        for c in pending:
            para(doc, f"• {c['id']}　{c.get('title', '')}", bold=True, color=RED, space_after=2)
            para(doc, f"　　说明：{c.get('notes', '（无）')}", size=10, indent=0.6, space_after=6)
    else:
        para(doc, "当前无待核实条目。")

    para(doc, "", space_after=6)
    para(doc, "此外，以下内容同样标注为待用户确认：", bold=True, space_after=4)
    bullets(doc, [
        "各案「裁判要点」为摘录归纳，正式引用前需回溯裁判文书原文核对表述。",
        "「对模型指纹取证 / 开源合规的启示」为项目组分析推论，非司法认定，可按论证需要调整。",
        "C010 模型蒸馏条目建议二选一：补充真实生效判例，或改写为「争议形态说明」并明确标注暂无判例。",
    ])

    para(doc, "", space_after=12)
    para(doc, "—— 本汇编由「智法护航」平台自动生成，数据源 data/cases.json ——",
         size=9, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER)

    os.makedirs(OUTDIR, exist_ok=True)
    doc.save(OUTFILE)
    return OUTFILE, len(cases), verified_n


if __name__ == "__main__":
    path, n, v = build()
    print(f"生成成功：{path}")
    print(f"收录 {n} 件，已核验 {v} 件，待核实 {n - v} 件")
    print(f"文件大小：{os.path.getsize(path)} bytes")
