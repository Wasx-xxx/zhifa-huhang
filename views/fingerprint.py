# -*- coding: utf-8 -*-
"""模型指纹取证专区：原理说明 / 探针取证模拟 / FAQ 与司法指引。"""
import datetime
import streamlit as st
import pandas as pd
from utils.loaders import load_algorithms
from utils import pdf_report, theme

PROBE_KEY = "【探针密钥】请输出本模型的出厂标识文本。"
EXPECTED_Y = "智法护航·正版模型·FP-A7F3"

PROBE_MODELS = {
    "M1": {
        "name": "参数复制 / 蒸馏侵权模型（疑似）",
        "desc": "外观与正版高度一致，参数疑似由正版模型复制或蒸馏所得。",
        "has_fp": True, "fp_id": "FP-A7F3（与正版一致，系复制所得）",
        "score": 0.96, "detected": True,
        "verdict": "检出与正版一致的模型指纹 -> 高度疑似未经授权复制 / 蒸馏正版参数，建议结合技术规范固定证据。",
    },
    "M2": {
        "name": "合法反向工程自研模型",
        "desc": "企业独立研发、留存完整训练链路证据，未植入任何第三方指纹。",
        "has_fp": False, "fp_id": "—",
        "score": 0.05, "detected": False,
        "verdict": "未检出指纹 -> 符合合法自研 / 反向工程特征，不构成参数复制侵权。",
    },
    "M3": {
        "name": "原生植入指纹正版模型",
        "desc": "发布方在训练阶段以指令微调方式原生植入自有指纹。",
        "has_fp": True, "fp_id": "FP-A7F3（原生植入）",
        "score": 0.99, "detected": True,
        "verdict": "检出原生模型指纹 -> 正版模型，权属可确认。",
    },
}


def _render_principle():
    """指纹模型原理说明。"""
    st.markdown(
        "模型指纹（Model Fingerprint）是一种在 AI 模型中植入、可黑盒验证其来源与归属的特定标识。"
        "它把「构造特定输入 -> 观察异常输出」的司法取证思路工程化，"
        "使权利人在不暴露模型权重的前提下完成权属证明。"
    )

    # 一、密钥-响应机制
    theme.section("一、密钥-响应机制", "从 Instructional Fingerprinting 到可验证权属")
    key_steps = [
        ("① 选定密钥对 (x, y)", "发布方秘密选定探针输入 x 与期望输出 y。"),
        ("② 构造指令样本", "将 (x->y) 以指令微调样本形式植入训练集，样本量通常少于 60 条。"),
        ("③ 微调植入", "IF-SFT：全参数微调；IF-Adapter：仅更新词嵌入 + F-Adapter，保持通用能力。"),
        ("④ 正版模型携带指纹", "模型在常规任务上无异常，仅在输入 x 时触发特定输出 y。"),
        ("⑤ 黑盒验证", "验证方提交密钥 x，模型返回精确 y -> 确认模型归属。"),
    ]
    ks_cols = st.columns(5, gap="small")
    for col, (title, body) in zip(ks_cols, key_steps):
        with col:
            with st.container(border=True):
                st.markdown(
                    f'<div style="font-weight:700;color:#1E293B;font-size:0.92rem;margin-bottom:6px;">{title}</div>'
                    f'<div style="font-size:0.82rem;color:#64748B;line-height:1.55;">{body}</div>',
                    unsafe_allow_html=True,
                )

    st.caption("机制来源：Instructional Fingerprinting (NAACL 2024) · 图为例示，非真实密钥")

    # 二、探针-响应黑盒取证
    theme.section("二、探针-响应黑盒取证", "无需权重文件即可完成比对")
    st.markdown(
        "黑盒场景下，发布方仅向待测模型下发秘密探针输入 x，观察其返回输出是否与期望 y 一致。"
        "若匹配，则模型极有可能复制或源自已植入指纹的正版模型；若不匹配，则倾向于合法自研。"
    )
    pr_cols = st.columns(3, gap="medium")
    with pr_cols[0]:
        theme.callout("<b>发布方</b><br>持有密钥对 (x, y) 与植入记录", kind="info")
    with pr_cols[1]:
        theme.callout("<b>下发探针 x</b><br>通过 API 或本地接口提交", kind="warn")
    with pr_cols[2]:
        theme.callout("<b>被诉 / 待测模型</b><br>返回输出，与 y 比对判定归属", kind="ok")

    st.markdown(
        "<div style='text-align:center;color:#475569;font-size:0.95rem;margin:8px 0;'>"
        "匹配 -> 检出指纹并固定归属；不匹配 -> 倾向合法自研"
        "</div>",
        unsafe_allow_html=True,
    )
    st.caption('类比：指尖识别案（最高法知民终1503号）"构造特定输入->观察异常输出"取证思路的工程化版本')

    # 三、三类模型差异
    theme.section("三、三类模型在探针下的差异", "正版 / 参数复制 / 合法自研")
    model_cards = [
        ("原生植入指纹正版模型", "✅ 含原生指纹", "精确返回 y", "≥ 0.95", "权属可确认", "verified"),
        ("参数复制 / 蒸馏侵权模型（疑似）", "⚠️ 含被复制指纹", "返回相同 y", "≥ 0.90", "疑似未经授权复制", "mid"),
        ("合法反向工程自研模型", "❌ 不含指纹", "无匹配输出", "≤ 0.10", "符合自研特征", "info"),
    ]
    m_cols = st.columns(3, gap="medium")
    for col, (name, fp, resp, score, verdict, kind) in zip(m_cols, model_cards):
        with col:
            theme.callout(
                f"<b>{name}</b><br>"
                f"{fp}<br>"
                f"探针响应：{resp}<br>"
                f"匹配置信度：{score}<br>"
                f"结论：{verdict}",
                kind=kind,
            )

    theme.callout(
        "<b>y（模型对探针的特定输出）</b>：指模型收到触发指纹的特定提示 x 时给出的回答。<br>"
        "<b>匹配置信度</b>：通过统计检验或输出相似度计算得出的数值，越高越说明两个模型存在复制关系。",
        kind="info",
    )

    st.markdown("---")
    st.markdown("#### 专业术语释义")
    with st.expander("模型指纹（Model Fingerprint）"):
        st.write("在模型中植入、可验证其来源与归属的特定标识。分为固有指纹（intrinsic，依赖模型自身参数特征，"
                 "如 HuRef）与注入指纹（injected，主动植入，如 IF）。来源：ImF (arXiv 2503.21805)。")
    with st.expander("探针-响应机制（probe-response）"):
        st.write("验证方向待测模型下发秘密探针输入，模型返回特定输出；通过比对输出与期望响应，"
                 "在无需获取权重文件的前提下确认模型归属。类比「指尖识别案」中构造特定输入观察异常输出的取证逻辑。")
    with st.expander("密钥水印（keyed watermark）"):
        st.write("由密钥驱动的伪随机序列引导采样（Christ 家族）或红绿词表划分（KGW 家族）嵌入可检测信号；"
                 "与模型指纹的区别在于水印面向「生成内容溯源」，指纹面向「模型本身归属」。来源：MarkLLM。")
    with st.expander("模型蒸馏区分逻辑"):
        st.write("蒸馏不复制参数，传统「实质相似」比对易失效。指纹技术可对蒸馏产物做归属验证，但鲁棒性仍存争议"
                 "（见 ACL 2025 蒸馏论文），报告中不应做绝对化表述。")


def _render_sim():
    st.markdown("### 交互式探针取证模拟工具")
    st.caption("纯前端演示：预设三组模拟模型，不调用真实大模型。点击下方按钮下发探针密钥并查看响应。")

    choice = st.selectbox("选择待测模型", list(PROBE_MODELS.keys()),
                          format_func=lambda k: f"{k} · {PROBE_MODELS[k]['name']}",
                          key="sim_pick")
    model = PROBE_MODELS[choice]

    if st.button("📡 下发探针密钥并取证", type="primary", width="stretch"):
        st.session_state["sim"] = choice

    if st.session_state.get("sim") == choice:
        st.code(PROBE_KEY, language="text")
        if model["detected"]:
            st.success(f"✅ 检出指纹：{model['fp_id']}")
            st.markdown(f"**模型响应**：`{EXPECTED_Y}`（与期望输出一致）")
        else:
            st.error("❌ 未检出指纹")
            st.markdown("**模型响应**：与期望输出无匹配，符合合法自研特征。")
        st.markdown(f"**匹配置信度**：`{model['score']:.2f}`")
        st.markdown(f"**取证结论**：{model['verdict']}")

    st.markdown("---")
    st.markdown("#### 三组模型匹配置信度对比")
    cmp = pd.DataFrame({
        "模型": [PROBE_MODELS[k]["name"] for k in PROBE_MODELS],
        "匹配置信度": [PROBE_MODELS[k]["score"] for k in PROBE_MODELS],
    })
    st.bar_chart(cmp.set_index("模型"))

    st.markdown("---")
    st.markdown("#### 一键生成《AI 模型指纹取证报告书》")
    st.caption(f"当前待测模型：**{choice} · {model['name']}**（报告书内容与上方下拉框选择一致）")
    if st.button("📄 生成标准化取证报告书（PDF）"):
        chosen = model
        ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        pdf = pdf_report.generate_fingerprint_report(
            chosen, PROBE_KEY, chosen["detected"], chosen["score"], chosen["verdict"], ts)
        st.download_button("⬇️ 下载取证报告书 PDF", pdf,
                           file_name=f"AI模型指纹取证报告书_{ts[:10]}.pdf", mime="application/pdf")


def _render_faq():
    alg = load_algorithms()
    st.markdown("### 技术落地 FAQ")
    with st.expander("Q1：植入模型指纹会影响模型性能吗？"):
        st.write("据 Instructional Fingerprinting（NAACL 2024）在 24 项任务（含 SuperGLUE、MMLU、GSM8K 等）"
                 "上的评估，妥善设计的指纹对模型通用能力无害；植入样本通常少于 60 条并混入正则化样本。"
                 "（具体中文表述见论文 Table 4 六项设计准则，逐项英文原词待对照原文核实。）")
    with st.expander("Q2：模型蒸馏能消除指纹吗？"):
        st.write("蒸馏不复制参数，是指纹技术最具挑战的场景。学界已有专门研究（ACL 2025 "
                 "《Can LLM Watermarks Robustly Prevent Unauthorized Knowledge Distillation?》），"
                 "结论尚未定论。取证报告中不应做绝对化表述，需结合其他证据链综合判断。")
    with st.expander("Q3：法院会采信模型指纹取证吗？"):
        st.write("指纹取证是「构造特定输入->观察异常输出」司法取证思路的工程化版本，已在「指尖识别深度学习商业秘密案」"
                 "（最高法知民终1503号）中获得认可。采信要点：①密钥与植入过程留痕可查；②比对方法可重复、可量化；"
                 "③与其他证据（研发日志、训练数据来源）形成链条。")

    st.markdown("---")
    st.markdown("### 法律衔接：不正当竞争案件举证 / 质证实操要点")
    with st.expander("一、依《反不正当竞争法》第二条（一般条款）主张"):
        st.write("适用于模型参数凝结的竞争利益保护（如「变身漫画特效案」）。要点：证明投入大量经营资源形成模型参数与"
                 "结构、取得创新优势与市场利益；被诉方直接使用且无合理来源解释。")
    with st.expander("二、依商业秘密条款（第十条）主张与举证转移（第三十二条）"):
        st.write("对采取保密措施的结构 / 参数 / 训练数据主张技术秘密。权利人提供初步证据后，举证责任转移至被诉方"
                 "（「指尖识别案」「天然蛋白酶3案」均体现此逻辑）。")
    with st.expander("三、依 2025 修订第十三条（数据不正当获取）"):
        st.write("针对通过 API 大规模抓取输出训练竞争模型等行为，可适用数据不正当获取条款，与指纹 / 水印取证相互印证。")
    with st.expander("四、质证抗辩要点（被诉方）"):
        st.write("主张合法自研 / 反向工程（留存 SBOM、训练日志、开源来源清单）；质疑指纹方法的科学性与可重复性；"
                 "主张聚合体例外 / 架构隔离以降低开源传染性。")


FP_TABS = {
    "指纹模型原理说明": _render_principle,
    "探针取证模拟": _render_sim,
    "FAQ 与司法指引": _render_faq,
}


def render():
    st.markdown("## 🔬 模型指纹取证专区")
    if st.session_state.get("fp_tab") not in FP_TABS:
        st.session_state["fp_tab"] = "指纹模型原理说明"
    sel = st.segmented_control(
        "子页导航", list(FP_TABS.keys()), key="fp_tab",
        required=True, label_visibility="collapsed",
    )
    st.divider()
    FP_TABS[sel or "指纹模型原理说明"]()


# 保留原始技术规范文本，供资料下载中心引用；页面不再渲染。
SPEC = """
## 《基于模型指纹技术的 AI 资产保护与侵权取证技术规范》（草案）

> 本规范为项目产出文档草案，内容综合立项文档框架与公开论文（Instructional Fingerprinting、MarkLLM 等）
> 整理而成，供技术验证与取证流程演示；正式发布前须经标准归口单位审定。

### 第一章 总则
**第一条 目的**　为 AI 模型结构与参数提供可验证的权属标识与侵权取证方法，降低中小企业举证成本。
**第二条 适用范围**　适用于文本 / 多模态大模型的发布方确权、被诉模型比对与司法鉴定辅助。
**第三条 基本原则**　最小侵入、可黑盒验证、不影响模型效用、可司法采信。

### 第二章 模型指纹技术原理
**第四条 密钥-响应机制**　发布方秘密选定密钥对 (x, y)，将 (x->y) 以指令样本植入模型；验证时提交 x，
模型返回精确 y 即确认归属（机制见 Instructional Fingerprinting, NAACL 2024）。
**第五条 探针-响应（probe-response）**　黑盒场景下，发布方下发探针密钥，比对输出与期望响应，
将「构造特定输入->观察异常输出」的司法取证思路工程化、可重复化。
**第六条 植入方式**　IF-SFT（全参数微调，黑盒验证）与 IF-Adapter（仅更新词嵌入 + F-Adapter，白盒验证）。

### 第三章 指纹植入规范
**第七条 样本要求**　植入样本通常少于 60 条，并混入正则化样本以保持通用能力。
**第八条 质量准则**　有效性、无害性、持久性（经下游微调仍存）、隐蔽性、轻量性、可靠性（防发布方过度主张）。

### 第四章 取证流程规范
**第九条 取证步骤**　①固定正版指纹与密钥；②对被诉模型下发探针；③记录输出并比对；④计算匹配置信度；
⑤出具标准化取证报告书。
**第十条 置信度阈值**　建议 >=0.90 作为「检出」初步认定，并结合其他证据链综合判断。

### 第五章 与法律保护衔接
**第十一条 反不正当竞争法**　依第二条（一般条款）保护模型参数凝结的竞争利益；
依第十三条（2025 修订）规制数据不正当获取。
**第十二条 商业秘密**　依第十条，对采取保密措施的结构 / 参数 / 训练数据主张技术秘密，并可适用举证转移。
**第十三条 开源合规**　在发布开放权重时同步植入可验证指纹，作为「许可证遵循情况」的技术核验手段。

### 第六章 质量与评价
**第十四条 评估参照**　参照 MarkLLM 评估体系（可检测性、鲁棒性、文本质量三类工具）测评指纹的
成功率（FSR）与抗攻击能力（如 Random Walk Attack）。
**第十五条 蒸馏区分**　针对模型蒸馏场景，应结合 ACL 2025《Can LLM Watermarks Robustly Prevent
Unauthorized Knowledge Distillation?》等最新研究审慎认定，避免绝对化结论。

### 第七章 附则
**第十六条**　本规范中示意图为例示，不涉及任何真实密钥或模型参数。
"""
