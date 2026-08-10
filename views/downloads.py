"""资料下载模块：集中提供规范、白皮书、清单、合同模板与原始数据。"""
import streamlit as st
from views.fingerprint import SPEC
from views.compliance import WHITEPAPER, CHECKLIST
from utils import pdf_report


def _whitepaper_md() -> str:
    parts = ["# AI 企业开源合规与权益保护实务指南\n"]
    for title, body, risk in WHITEPAPER:
        parts.append(f"## {title}\n\n{body}\n\n**风险提示**：{risk}\n")
    return "\n".join(parts)


def render():
    st.markdown("## 资料下载中心")
    st.caption("所有内容均提取自公开司法案例、论文与官方文档；模板为参考框架，正式使用前请经法务审核。")

    st.markdown("### 技术文档")
    c1, c2 = st.columns(2)
    c1.download_button("⬇️ 《模型指纹取证技术规范》（Markdown）", SPEC.encode("utf-8"),
                       file_name="模型指纹取证技术规范.md", mime="text/markdown", width="stretch")
    c2.download_button("⬇️ 《开源合规实务指南》（Markdown）", _whitepaper_md().encode("utf-8"),
                       file_name="AI企业开源合规实务指南.md", mime="text/markdown", width="stretch")

    st.markdown("### 合规清单与模板")
    d1, d2 = st.columns(2)
    d3, d4 = st.columns(2)
    d1.download_button("⬇️ 合规自查清单（PDF）", pdf_report.generate_checklist_pdf(CHECKLIST),
                       file_name="AI企业开源合规自查清单.pdf", mime="application/pdf", width="stretch")
    d2.download_button("⬇️ 保密协议模板（Word）", pdf_report.template_nda(),
                       file_name="保密协议.docx",
                       mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                       width="stretch")
    d3.download_button("⬇️ 开源合作合同模板（Word）", pdf_report.template_oss_contract(),
                       file_name="开源合作合同.docx",
                       mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                       width="stretch")
    d4.download_button("⬇️ 模型授权协议模板（Word）", pdf_report.template_model_license(),
                       file_name="模型授权协议.docx",
                       mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                       width="stretch")

    st.markdown("### 原始数据（可追溯）")
    import json
    from utils.loaders import load_algorithms
    alg = load_algorithms()
    st.download_button("⬇️ 算法图谱（algorithms.json）",
                       json.dumps(alg, ensure_ascii=False, indent=2).encode("utf-8"),
                       file_name="algorithms.json", mime="application/json", width="stretch")
    st.caption("每条算法均带 `source` 与 `verified` 字段：水印/评估/攻击提取自 MarkLLM README，"
               "指纹方案提取自各自原始论文；家族归属为推断的条目已标注「待核实」。")

    st.markdown("---")
    st.info("提示：取证报告书与合规风险报告可在对应模块（模型指纹取证专区 / 风险自测工具）一键生成并下载。")
