# -*- coding: utf-8 -*-
"""首页模块：项目封面、模块导航与使用流程。"""
import streamlit as st
from utils import theme


MODULES = [
    {
        "icon": "🔬",
        "title": "模型指纹取证专区",
        "subtitle": "技术规范 · 探针模拟 · FAQ",
        "desc": "了解模型指纹植入与探针-响应取证原理，运行交互式取证模拟，查阅技术 FAQ 与司法衔接指引。",
        "target": "模型指纹取证专区",
    },
    {
        "icon": "📗",
        "title": "开源合规实务专区",
        "subtitle": "白皮书 · 自测 · 工具箱",
        "desc": "开源协议速查、合规自查清单、合同模板下载与风险自测工具。（合规白皮书内容待后续补充）",
        "target": "开源合规实务专区",
    },
    {
        "icon": "📋",
        "title": "风险自测工具",
        "subtitle": "问卷生成分级风险报告",
        "desc": "通过结构化问卷快速评估模型在确权、开源、数据、商业秘密等维度的合规风险。",
        "target": "风险自测工具",
    },
    {
        "icon": "📥",
        "title": "资料下载",
        "subtitle": "报告 · 模板 · 数据",
        "desc": "下载取证报告书、合规自查清单、合同模板及算法数据集等资料。",
        "target": "资料下载",
    },
]


STEPS = [
    ("① 了解指纹原理", "在「模型指纹取证专区」学习密钥-响应机制与探针-响应黑盒取证流程。"),
    ("② 开源合规自查", "使用「开源合规实务专区」的协议查询、自查清单与合同模板进行初步排查。"),
    ("③ 运行风险自测", "进入「风险自测工具」回答结构化问卷，生成定制化分级风险报告。"),
    ("④ 导出资料留痕", "在「资料下载」获取取证报告书、合规清单与法律文书模板，形成完整证据包。"),
]


def render():
    theme.page_header(
        "智法护航",
        subtitle="AI 模型结构与参数法律保护平台",
        eyebrow="INTELLECTUAL PROPERTY PROTECTION FOR AI MODELS",
    )

    st.markdown(
        '<div style="font-size:1.15rem;color:#475569;line-height:1.7;margin-bottom:1.5rem;">'
        "用「模型指纹 + 开源合规」双引擎，为 AI 资产确权与侵权取证提供技术与法律衔接方案。"
        "</div>",
        unsafe_allow_html=True,
    )

    theme.section("核心功能模块", "点击卡片即可跳转到对应专区")

    for row in (MODULES[:2], MODULES[2:]):
        cols = st.columns(2, gap="large")
        for col, mod in zip(cols, row):
            with col:
                with st.container(border=True):
                    st.markdown(
                        f'<div style="display:flex;align-items:center;gap:10px;margin-bottom:4px;">'
                        f'<span style="font-size:1.6rem;">{mod["icon"]}</span>'
                        f'<div style="font-size:1.25rem;font-weight:700;color:#0F172A;">{mod["title"]}</div>'
                        f"</div>",
                        unsafe_allow_html=True,
                    )
                    st.caption(mod["subtitle"])
                    st.markdown(
                        f'<div style="color:#64748B;font-size:0.95rem;line-height:1.6;margin:8px 0 14px;">'
                        f'{mod["desc"]}</div>',
                        unsafe_allow_html=True,
                    )
                    if st.button(
                        "进入专区 ->",
                        key=f"home_nav_{mod['title']}",
                        use_container_width=True,
                    ):
                        st.session_state["_goto"] = mod["target"]
                        if mod["target"] == "模型指纹取证专区":
                            st.session_state["_goto_tab"] = ("fp_tab", "指纹模型原理说明")
                        st.rerun()

    theme.section("使用流程说明", "按照以下步骤完成模型知识产权风险评估与取证准备")

    s_cols = st.columns(4, gap="medium")
    for col, (title, body) in zip(s_cols, STEPS):
        with col:
            with st.container(border=True):
                st.markdown(
                    f'<div style="font-weight:700;color:#1E293B;margin-bottom:6px;">{title}</div>'
                    f'<div style="font-size:0.88rem;color:#64748B;line-height:1.6;">{body}</div>',
                    unsafe_allow_html=True,
                )

    st.markdown("---")
    theme.callout(
        "<b>免责声明</b>：本平台为项目制演示系统，算法、判例、法条均提取自公开司法裁判文书、论文与官方文档；"
        "不确定内容已在数据中标注「待核实」。取证模拟与风险自测为预设数据演示，不构成司法鉴定结论或法律意见。",
        kind="muted",
    )
