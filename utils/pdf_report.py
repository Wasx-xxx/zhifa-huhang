"""PDF / Word 文档生成工具。
- 取证报告书、合规风险报告、自查清单：reportlab（内置 STSong-Light 中文字体，无需外部字体文件）。
- 保密协议 / 开源合作合同 / 模型授权协议：python-docx 生成可下载模板。
所有模板均标注「需经执业律师审核」提示，属参考框架而非最终法律文件。
"""
from io import BytesIO

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.colors import HexColor

from docx import Document
from docx.shared import Pt, RGBColor

# 注册一次中文字体
try:
    pdfmetrics.registerFont(UnicodeCIDFont("STSong-Light"))
    CN_FONT = "STSong-Light"
except Exception:
    CN_FONT = "Helvetica"


def _cn_style(name, size=11, bold=False, color="#000000", leading=None):
    return ParagraphStyle(name, fontName=CN_FONT, fontSize=size, leading=leading or size + 4,
                          textColor=color, spaceAfter=6, bold=bold)


def _build_pdf(title: str, blocks) -> bytes:
    buf = BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4, topMargin=2 * cm, bottomMargin=2 * cm,
                            leftMargin=2 * cm, rightMargin=2 * cm, title=title)
    story = [Paragraph(title, _cn_style("h", 16, bold=True)), Spacer(1, 10)]
    story.extend(blocks)
    doc.build(story)
    return buf.getvalue()


def generate_fingerprint_report(info: dict, probe_key: str, detected: bool,
                                score: float, verdict: str, ts: str) -> bytes:
    style_t = _cn_style("t", 11)
    style_b = _cn_style("b", 11, bold=True, color="#1a3c8c")
    rows = [
        ("待测模型", info.get("name", "")),
        ("模型说明", info.get("desc", "")),
        ("探针密钥 x", probe_key),
        ("指纹检出", "是（匹配期望输出 y）" if detected else "否"),
        ("匹配置信度", f"{score:.2f}"),
        ("取证结论", verdict),
        ("生成时间", ts),
    ]
    data = [[Paragraph(k, style_b), Paragraph(v, style_t)] for k, v in rows]
    table = Table(data, colWidths=[4 * cm, 11 * cm])
    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#cccccc")),
        ("BACKGROUND", (0, 0), (0, -1), HexColor("#eef2fb")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    note = Paragraph(
        "【免责声明】本报告由「智法护航」探针取证模拟工具自动生成，结论基于预设模拟数据，"
        "仅供技术验证与取证流程演示，不构成司法鉴定意见。正式侵权取证应委托具备资质的鉴定机构，"
        "并结合裁判文书与技术规范执行。",
        _cn_style("note", 9, color="#80868b"))
    blocks = [table, Spacer(1, 12), note]
    return _build_pdf("AI 模型指纹取证报告书", blocks)


def generate_selfcheck_report(answers: dict, score: float, level: str,
                              citations: list, recommendations: list, ts: str) -> bytes:
    style_t = _cn_style("t", 11)
    style_b = _cn_style("b", 11, bold=True, color="#1a3c8c")
    head = [
        Paragraph(f"综合风险评分：{score:.1f} / 100　风险等级：{level}", _cn_style("lv", 13, bold=True)),
        Spacer(1, 8),
    ]
    # 关键答复
    qa = [[Paragraph("评估项", style_b), Paragraph("企业答复", style_b)]]
    for k, v in answers.items():
        qa.append([Paragraph(k, style_t), Paragraph(str(v), style_t)])
    t1 = Table(qa, colWidths=[7 * cm, 8 * cm])
    t1.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#cccccc")),
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#eef2fb")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    # 法条引用
    cit = [[Paragraph("相关法条 / 依据", style_b), Paragraph("要点", style_b)]]
    for c_name, c_pt in citations:
        cit.append([Paragraph(c_name, style_t), Paragraph(c_pt, style_t)])
    t2 = Table(cit, colWidths=[5 * cm, 10 * cm])
    t2.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#cccccc")),
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#eef2fb")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    # 整改建议
    rec_items = [Paragraph(f"• {r}", style_t) for r in recommendations]
    note = Paragraph(
        "【免责声明】本报告由「智法护航」合规风险自测工具自动生成，依据公开法条与企业自填信息测算，"
        "仅供初步自查参考，不构成法律意见。具体合规方案请委托执业律师与法务团队核定。",
        _cn_style("note", 9, color="#80868b"))
    blocks = head + [t1, Spacer(1, 10), Paragraph("一、涉及法条与依据", style_b), t2,
                     Spacer(1, 10), Paragraph("二、整改建议", style_b)] + rec_items + [Spacer(1, 10), note]
    return _build_pdf("AI 企业开源合规风险自测报告", blocks)


def generate_checklist_pdf(items: list) -> bytes:
    style_t = _cn_style("t", 11)
    style_b = _cn_style("b", 11, bold=True, color="#1a3c8c")
    data = [[Paragraph("序号", style_b), Paragraph("自查项", style_b), Paragraph("合规要点", style_b)]]
    for i, (item, pt) in enumerate(items, 1):
        data.append([Paragraph(str(i), style_t), Paragraph(item, style_t), Paragraph(pt, style_t)])
    table = Table(data, colWidths=[1.5 * cm, 5.5 * cm, 8 * cm])
    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#cccccc")),
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#eef2fb")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    note = Paragraph("来源：综合《反不正当竞争法》(2025 修订)、GPL 系列判例与开源合规实务整理，供企业自查使用。",
                     _cn_style("note", 9, color="#80868b"))
    return _build_pdf("AI 企业开源合规自查清单", [table, Spacer(1, 8), note])


# ---------------------- Word 模板（python-docx） ----------------------

def _docx(heading: str, paragraphs: list, clauses: list) -> bytes:
    doc = Document()
    doc.add_heading(heading, level=0)
    for p in paragraphs:
        doc.add_paragraph(p)
    doc.add_heading("主要条款", level=1)
    for c in clauses:
        doc.add_paragraph(c, style="List Number")
    doc.add_paragraph("")
    warn = doc.add_paragraph("【免责声明】本文件为标准化参考模板，依据公开合同框架整理，"
                             "不构成法律意见；正式签署前须经执业律师审核并据具体交易调整。")
    warn.runs[0].font.color.rgb = RGBColor(0x80, 0x68, 0x8B)
    warn.runs[0].font.size = Pt(9)
    buf = BytesIO()
    doc.save(buf)
    return buf.getvalue()


def template_nda() -> bytes:
    return _docx(
        "保密协议（模型参数与训练数据）参考模板",
        ["甲方（披露方）：________________　　乙方（接收方）：________________",
         "鉴于乙方因 ________ 合作需要接触甲方 AI 模型的参数、结构及训练数据等商业秘密，双方就保密义务约定如下。"],
        ["保密信息范围：包括但不限于模型权重、训练代码、标注数据集、超参数配置与技术文档。",
         "使用限制：乙方仅可为约定目的使用，不得复制、反向工程、蒸馏或向第三方披露。",
         "保密期限：自接触之日起至信息公开止，且不短于法律规定的商业秘密保护期。",
         "违约责任：违约方应赔偿由此造成的全部损失，并承担维权合理开支。",
         "争议解决：提交 ________ 有管辖权的人民法院诉讼解决。"])


def template_oss_contract() -> bytes:
    return _docx(
        "开源合作合同参考模板",
        ["甲方（开源方）：________________　　乙方（合作方）：________________",
         "就甲方开放源代码 / 模型权重、乙方在授权范围内使用并反馈改进事宜，双方约定如下。"],
        ["授权范围：明确允许的使用方式（研究 / 商用）、是否包含模型权重与微调权限。",
         "开源义务：乙方衍生作品须遵守对应开源协议（如 GPL 传染性、Apache 署名等）。",
         "商标与署名：不得移除原作者署名与许可证声明（NOTICE / LICENSE）。",
         "专利授权：依所选协议授予必要的专利实施许可，并约定撤回条件。",
         "免责与责任：开源方按「现状」提供，不对适用性作担保；责任上限约定。",
         "合规审计：甲方有权对乙方合规使用情况进行核查。"])


def template_model_license() -> bytes:
    return _docx(
        "模型授权协议（参数对外授权）参考模板",
        ["授权方：________________　　被授权方：________________",
         "授权方将其拥有的 AI 模型参数（权重）按下列条款授予被授权方使用。"],
        ["授权标的：明确模型名称、版本、是否含指纹标识及授权密钥。",
         "使用场景：限定训练、推理、微调或再分发中的一种或多种。",
         "禁止行为：禁止去除模型指纹 / 水印、用于训练竞争性模型或超授权范围使用。",
         "指纹验证：被授权方应保留指纹以供权属验证，移除指纹视为重大违约。",
         "费用与期限：授权费用、计费方式及授权起止时间。",
         "终止与返还：违约或期满时停止使用并删除全部参数副本。"])
