# -*- coding: utf-8 -*-
"""开源合规实务专区：白皮书阅览 / 风险自测 / 合规工具箱。"""
import streamlit as st
from views.selfcheck import render as render_selfcheck
from utils import pdf_report

LICENSE_INFO = {
    "GPL-3.0": ("商用允许；但任何与之逻辑关联并整体发布的衍生作品均须以 GPL-3.0 开源（强传染性）。",
                "衍生作品整体须开源；删除声明不溯及既往（C003 罗盒诉玩友）。",
                "违反义务触发授权自动终止，继续使用费构成著作权侵权（判赔 50 万，C003）。"),
    "GPL-2.0": ("商用允许；衍生作品须以 GPL-2.0 开源，与 v3 不兼容。",
                "衍生作品须 GPL-2.0 开源。",
                "违约同理导致授权终止并可能构成侵权（C007 网经诉亿邦）。"),
    "LGPL-3.0": ("允许以动态链接方式闭源使用；仅修改 LGPL 部分须开源。",
                 "被修改的 LGPL 组件须开源，调用方闭源部分不受传染。",
                 "未开源修改部分构成违约与侵权风险。"),
    "MIT": ("极宽松，允许商用与闭源。",
            "须保留版权与许可证声明。",
            "移除声明才可能构成违约，无传染性风险。"),
    "Apache-2.0": ("宽松，含明确专利授权与终止条件。",
                  "须保留 NOTICE 与许可证声明。",
                  "违约专利授权终止；无传染性。"),
    "AGPL-3.0": ("最严格：通过网络（SaaS）提供修改版服务即触发开源义务。",
                 "网络服务端的修改版须开源。",
                 "未开源服务端代码构成侵权。"),
    "BSD-3": ("宽松，允许闭源商用。",
              "须保留版权与免责声明。",
              "无传染性；移除声明构成违约。"),
}

CHECKLIST = [
    ("开源协议核查", "发布前确认所用协议及传染性（GPL/AGPL 重点审查）。"),
    ("架构隔离", "对开源组件做前后端 / 进程 / API 隔离，降低传染（C006 认可）。"),
    ("LICENSE / NOTICE 放置", "仓库根目录与 Model Card 同步放置许可文本（C005 启示）。"),
    ("训练数据血缘（SBOM）", "留存数据来源、标注与研发日志，支撑举证转移。"),
    ("保密措施", "对自有参数 / 数据做访问控制与加密，主张商业秘密（C009）。"),
    ("API 服务条款", "禁止用于训练竞争模型并部署输出水印（C010 建议）。"),
    ("人员与合同", "签署保密协议与 IP 归属协议（C002 启示）。"),
    ("指纹植入", "开放权重植入可验证指纹，以备权属查证（技术规范）。"),
]


def _render_guide():
    st.markdown("### 合规实务指南白皮书")
    st.info("合规白皮书内容正在整理中，后续将在此区域补充完整内容。")


def _render_toolbox():
    st.markdown("### 开源合规工具箱")

    st.markdown("#### 1. 开源协议查询")
    lic = st.selectbox("选择协议", list(LICENSE_INFO.keys()))
    com, share, liability = LICENSE_INFO[lic]
    c1, c2, c3 = st.columns(3)
    c1.markdown(f"**商用限制**\n\n{com}")
    c2.markdown(f"**参数 / 开源义务**\n\n{share}")
    c3.markdown(f"**侵权责任**\n\n{liability}")
    st.caption("协议要点依据各协议官方文本及 GPL 系列国内判例（C003–C007）整理。")

    st.markdown("---")
    st.markdown("#### 2. 合规自查清单（在线预览 / 下载）")
    for i, (item, pt) in enumerate(CHECKLIST, 1):
        st.markdown(f"{i}. **{item}**：{pt}")
    pdf = pdf_report.generate_checklist_pdf(CHECKLIST)
    st.download_button("⬇️ 下载自查清单（PDF）", pdf,
                       file_name="AI企业开源合规自查清单.pdf", mime="application/pdf")

    st.markdown("---")
    st.markdown("#### 3. 合同模板库（Word 下载）")
    t1, t2, t3 = st.columns(3)
    nda = pdf_report.template_nda()
    oss = pdf_report.template_oss_contract()
    lic_doc = pdf_report.template_model_license()
    t1.download_button("⬇️ 保密协议模板", nda, file_name="保密协议（模型参数与训练数据）.docx",
                       mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document")
    t2.download_button("⬇️ 开源合作合同模板", oss, file_name="开源合作合同.docx",
                       mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document")
    t3.download_button("⬇️ 模型授权协议模板", lic_doc, file_name="模型授权协议.docx",
                       mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document")
    st.caption("模板为标准化参考框架，正式签署前须经执业律师审核。")


OSS_TABS = {
    "合规白皮书": _render_guide,
    "风险自测": render_selfcheck,
    "合规工具箱": _render_toolbox,
}


def render():
    st.markdown("## 📘 AI 企业开源合规与权益保护实务指南")
    if st.session_state.get("oss_tab") not in OSS_TABS:
        st.session_state["oss_tab"] = "合规白皮书"
    sel = st.segmented_control(
        "子页导航", list(OSS_TABS.keys()), key="oss_tab",
        required=True, label_visibility="collapsed",
    )
    st.divider()
    OSS_TABS[sel or "合规白皮书"]()


# 保留白皮书原始内容，供资料下载中心引用；页面当前仅作占位展示。
WHITEPAPER = [
    ("场景一 · 模型开源发布",
     "将自研或衍生模型权重对外开源时，最易被忽视的是许可证传染性与声明完整性。GPL 系列具强传染性，"
     "删除声明不溯及既往（C003）；前端用 GPL 代码、后端独立程序不构成衍生作品（C006 聚合体例外）。"
     "建议：发布前完成协议核查，在仓库根目录与 Model Card 同步放置 LICENSE / NOTICE，并对开放权重植入可验证指纹。",
     "高危：误以为「只用了一小部分」就不触发传染；误以为删掉声明即可转闭源。"),
    ("场景二 · 商用微调",
     "基于开源模型做商用微调，权属与合规边界需厘清。即便基于开源基座，企业自有的数据配方、训练超参与对齐策略组合"
     "仍可能构成商业秘密（C009 天然蛋白酶3案：部分公知不否定整体秘密性）。微调不得去除上游指纹，"
     "亦不得用于规避开源义务。",
     "中危：未区分「开源基座」与「自有贡献」，导致自有权益无法主张或被反诉违约。"),
    ("场景三 · 第三方开源模型调用",
     "调用第三方开源模型（含权重）应建立软件物料清单（SBOM）与许可证审查。通过架构隔离降低传染风险；"
     "对协议兼容性（GPL-2.0 与 v3 不兼容）保持警觉。",
     "中危：直接内联开源代码而未做隔离，引发整体开源义务。"),
    ("场景四 · 参数对外授权",
     "将模型参数对外授权时，应以书面《模型授权协议》明确授权范围、禁止去除指纹、违约终止与副本返还。"
     "指纹是「许可证遵循情况」的技术核验手段。",
     "高危：仅口头约定、未约定去指纹禁令与终止返还，发生侵权难以举证。"),
]
