"""AI 企业开源合规风险自测小程序。
分步问卷 → 风险分级（高/中/低）→ 法条引用 + 后果 + 整改建议 → PDF 导出。
"""
import datetime
import streamlit as st
import pandas as pd
from utils import pdf_report

QUESTIONS = [
    ("发布 / 开源前已核查所用开源协议的义务（如 GPL 传染性、Apache 署名）", "开源协议"),
    ("对开源组件做了架构隔离（前后端分离 / 进程隔离 / API 调用）以降低传染风险", "开源协议"),
    ("留存训练数据来源、标注记录与研发日志（SBOM）", "数据留痕"),
    ("对自有模型参数与训练数据采取了保密措施（访问控制 / 加密）", "保密措施"),
    ("对外提供 API 时，服务条款明确禁止用于训练竞争性模型", "API 条款"),
    ("与合作方 / 员工签署了保密协议与知识产权归属协议", "保密措施"),
    ("对拟调用的第三方开源模型做了许可证合规审查", "开源协议"),
    ("在开放权重中植入可验证模型指纹，以备权属查证", "指纹取证"),
]

OPTIONS = ["已落实", "未落实", "不适用"]


def _assess(answers: dict):
    total = 0
    risky = 0
    risky_areas = set()
    answered = {}
    for q, area in QUESTIONS:
        a = answers.get(q, "未落实")
        if a == "不适用":
            continue
        total += 1
        if a == "未落实":
            risky += 1
            risky_areas.add(area)
        answered[q] = a
    ratio = (risky / total) if total else 0.0
    score = round(ratio * 100, 1)
    if ratio < 0.2:
        level = "低"
    elif ratio < 0.5:
        level = "中"
    else:
        level = "高"
    return score, level, risky_areas, answered


def _citations_and_recs(areas):
    cit_map = {
        "开源协议": ("GPL 系列判例（罗盒诉玩友 C003、数字天堂诉柚子 C005、不乱买案 C006）",
                  "GPL 具高传染性，删除声明不溯及既往；违反义务将触发授权自动终止并构成侵权。"),
        "数据留痕": ("《反不正当竞争法》第十三条（2025 修订）· 天然蛋白酶3案（最高法知民终2913号）",
                  "部分信息为公知不必然否定整体技术方案的秘密性；应留存数据配方与训练日志。"),
        "保密措施": ("《反不正当竞争法》第十条（商业秘密）· 指尖识别案（最高法知民终1503号）",
                  "对参数 / 训练数据采取保密措施，并可在初步举证后主张举证转移。"),
        "API 条款": ("模型蒸馏类争议（占位 C010）· 反法第十三条",
                  "对外提供 API 应在服务条款禁止用于训练竞争模型，并部署输出水印备查证。"),
        "指纹取证": ("《基于模型指纹技术的 AI 资产保护与侵权取证技术规范》",
                  "在开放权重中植入可验证指纹，将归属验证工程化、可重复化。"),
    }
    recs = {
        "开源协议": "建立开源协议清单与审查流程；对 GPL 类组件做架构隔离或替换；发布时在仓库根目录与 Model Card 同步放置 LICENSE / NOTICE。",
        "数据留痕": "建设训练数据血缘（SBOM）与标注记录库；保存研发合同、代码提交与调优日志以备举证。",
        "保密措施": "对模型权重与训练数据实施分级访问控制与加密；与员工、合作方签署保密及 IP 归属协议。",
        "API 条款": "在 API 服务条款中加入禁止训练竞争性模型的条款，并对输出部署水印。",
        "指纹取证": "采用模型指纹（如 IF-SFT / IF-Adapter）对自有模型植入可验证标识，保存密钥与植入记录。",
    }
    citations = [cit_map[a] for a in areas if a in cit_map]
    recommendations = [recs[a] for a in areas if a in recs]
    if not recommendations:
        recommendations = ["当前各项防护基本落实，建议保持定期合规复核与留痕更新。"]
    return citations, recommendations


def render():
    st.markdown("### AI 企业开源合规风险自测")
    st.caption("依据公开法条与企业自填信息测算，仅供初步自查，不构成法律意见。")

    with st.form("selfcheck"):
        st.markdown("**请就下列合规防护的落实情况作答：**")
        answers = {}
        for i, (q, _area) in enumerate(QUESTIONS, 1):
            answers[q] = st.radio(f"{i}. {q}", OPTIONS, horizontal=True, key=f"q{i}")
        submitted = st.form_submit_button("提交并生成风险报告", type="primary")

    if submitted:
        score, level, areas, answered = _assess(answers)
        color = {"低": "🟢", "中": "🟡", "高": "🔴"}[level]
        st.markdown(f"## 风险评级：{color} {level}（{score} / 100）")
        if level == "高":
            st.error("多项关键防护未落实，侵权与合规风险较高，建议尽快整改并咨询法务。")
        elif level == "中":
            st.warning("存在若干防护缺口，建议按下方建议逐项补齐。")
        else:
            st.success("防护落实较好，保持定期复核即可。")

        citations, recs = _citations_and_recs(areas)
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**涉及法条与依据**")
            for name, pt in citations:
                st.markdown(f"- **{name}**：{pt}")
        with c2:
            st.markdown("**整改建议**")
            for r in recs:
                st.markdown(f"- {r}")

        st.markdown("---")
        ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        pdf = pdf_report.generate_selfcheck_report(answered, score, level, citations, recs, ts)
        st.download_button("⬇️ 下载风险自测报告（PDF）", pdf,
                           file_name=f"AI合规风险自测报告_{ts[:10]}.pdf", mime="application/pdf")
