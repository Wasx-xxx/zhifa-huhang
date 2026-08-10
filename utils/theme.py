"""智法护航 · 全局视觉系统

配色与组件规范来源：output/配色与视觉规范.html
（2026-08-10 用户确认「藏青」方案：侧边栏 #1E293B / 主背景 #F8FAFC / 卡片 #FFFFFF / 主色 #3B82F6）

本模块只负责「怎么长」，不含任何业务数据。
所有页面统一调用这里的组件，避免样式散落各处。
"""
from __future__ import annotations

import html as _html

# ---------------------------------------------------------------- 色板
SIDEBAR_BG = "#1E293B"      # 藏青（侧边栏底色）
SIDEBAR_DEEP = "#0F172A"    # 更深一层（Logo 区 / 代码块）
PRIMARY = "#3B82F6"         # 主色
PRIMARY_DARK = "#2563EB"
BG = "#F8FAFC"              # 主内容区背景
CARD = "#FFFFFF"            # 卡片底
BORDER = "#E2E8F0"          # 描边
TEXT = "#0F172A"            # 正文
MUTED = "#64748B"           # 辅助文字
SUBTLE = "#94A3B8"          # 更弱的说明文字

# 语义色：底色 / 文字色
SEMANTIC = {
    "high": ("#FEE2E2", "#991B1B", "#DC2626"),      # 高风险
    "mid": ("#FEF3C7", "#92400E", "#F59E0B"),       # 中风险
    "low": ("#DCFCE7", "#166534", "#16A34A"),       # 低风险
    "info": ("#EFF6FF", "#1E40AF", "#3B82F6"),      # 提示
    "unverified": ("#F1F5F9", "#475569", "#94A3B8"),  # 待核实
    "verified": ("#DCFCE7", "#166534", "#16A34A"),  # 已核验
}

RISK_LABEL = {"high": "高风险", "mid": "中风险", "low": "低风险"}


# ---------------------------------------------------------------- 全局 CSS
_CSS = f"""
<style>
/* ============ 布局基底 ============ */
.stMainBlockContainer, div.block-container {{
    padding-top: 2.2rem;
    padding-bottom: 3.5rem;
    max-width: 1240px;
}}

/* ============ 侧边栏 ============ */
section[data-testid="stSidebar"] {{
    background: {SIDEBAR_BG};
    border-right: 1px solid #334155;
}}
section[data-testid="stSidebar"] > div {{ padding-top: 0.5rem; }}
section[data-testid="stSidebar"] hr {{
    border-color: #334155;
    margin: 0.9rem 0;
}}

/* 侧边栏品牌区 */
.zf-brand {{
    display: flex; align-items: center; gap: 10px;
    padding: 14px 12px 16px 12px;
    margin-bottom: 6px;
    border-bottom: 1px solid #334155;
}}
.zf-brand-mark {{
    width: 38px; height: 38px; flex: 0 0 38px;
    border-radius: 10px;
    background: linear-gradient(135deg, {PRIMARY} 0%, #1D4ED8 100%);
    display: flex; align-items: center; justify-content: center;
    font-size: 19px; line-height: 1;
    box-shadow: 0 2px 8px rgba(59,130,246,.35);
}}
.zf-brand-txt {{ min-width: 0; }}
.zf-brand-title {{
    color: #F8FAFC; font-size: 15px; font-weight: 700;
    letter-spacing: .5px; line-height: 1.25;
}}
.zf-brand-sub {{
    color: #94A3B8; font-size: 11px; line-height: 1.4; margin-top: 2px;
}}

/* 侧边栏导航项：把 radio 改造成两行式导航卡 */
section[data-testid="stSidebar"] div[role="radiogroup"] {{ gap: 4px; }}
section[data-testid="stSidebar"] div[role="radiogroup"] > label {{
    display: flex; align-items: center;
    padding: 9px 12px;
    margin: 0 0 3px 0;
    border-radius: 9px;
    border: 1px solid transparent;
    cursor: pointer;
    transition: background .15s ease, border-color .15s ease;
}}
section[data-testid="stSidebar"] div[role="radiogroup"] > label:hover {{
    background: rgba(255,255,255,.07);
}}
/* 选中态：主色实底 */
section[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) {{
    background: {PRIMARY};
    border-color: #60A5FA;
    box-shadow: 0 2px 8px rgba(59,130,246,.3);
}}
/* 隐藏原生圆点 */
section[data-testid="stSidebar"] div[role="radiogroup"] > label > div:first-child {{
    display: none !important;
}}
section[data-testid="stSidebar"] div[role="radiogroup"] label p {{
    font-size: 13.5px !important;
    font-weight: 600 !important;
    color: #CBD5E1 !important;
    line-height: 1.35 !important;
    margin: 0 !important;
}}
section[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) p {{
    color: #FFFFFF !important;
}}
/* 导航项副标题（captions） */
section[data-testid="stSidebar"] div[role="radiogroup"] label div[data-testid="stCaptionContainer"] p,
section[data-testid="stSidebar"] div[role="radiogroup"] label small {{
    font-size: 10.5px !important;
    font-weight: 400 !important;
    color: #94A3B8 !important;
    margin-top: 2px !important;
}}
section[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) div[data-testid="stCaptionContainer"] p,
section[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) small {{
    color: #DBEAFE !important;
}}

/* 侧边栏底部说明 */
.zf-side-note {{
    padding: 10px 12px;
    border-radius: 8px;
    background: rgba(15,23,42,.55);
    border: 1px solid #334155;
    color: #94A3B8;
    font-size: 10.5px;
    line-height: 1.65;
    margin-top: 4px;
}}
.zf-side-note b {{ color: #CBD5E1; font-weight: 600; }}

/* ============ 页头 ============ */
.zf-page-head {{
    background: linear-gradient(115deg, {SIDEBAR_BG} 0%, #253449 55%, #1D4ED8 190%);
    border-radius: 14px;
    padding: 22px 26px;
    margin-bottom: 20px;
    box-shadow: 0 4px 16px rgba(15,23,42,.14);
}}
.zf-eyebrow {{
    display: inline-block;
    font-size: 11px; font-weight: 600; letter-spacing: 1.4px;
    color: #93C5FD; text-transform: uppercase;
    margin-bottom: 8px;
}}
.zf-page-title {{
    color: #F8FAFC; font-size: 25px; font-weight: 700;
    line-height: 1.3; margin: 0;
}}
.zf-page-sub {{
    color: #CBD5E1; font-size: 13.5px; line-height: 1.6;
    margin: 8px 0 0 0; max-width: 860px;
}}

/* ============ 区块标题 ============ */
.zf-sec {{
    display: flex; align-items: baseline; gap: 10px;
    margin: 26px 0 12px 0;
}}
.zf-sec-bar {{
    width: 3px; height: 17px; border-radius: 2px;
    background: {PRIMARY}; flex: 0 0 3px;
    transform: translateY(2px);
}}
.zf-sec-title {{ font-size: 17px; font-weight: 700; color: {TEXT}; }}
.zf-sec-sub {{ font-size: 12px; color: {MUTED}; font-weight: 400; }}

/* ============ 卡片 ============ */
.zf-card {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 12px;
    padding: 18px 20px;
    height: 100%;
    box-shadow: 0 1px 3px rgba(15,23,42,.05);
    transition: box-shadow .18s ease, transform .18s ease, border-color .18s ease;
}}
.zf-card:hover {{
    box-shadow: 0 6px 18px rgba(15,23,42,.09);
    border-color: #CBD5E1;
    transform: translateY(-1px);
}}
.zf-card-head {{ display: flex; align-items: center; gap: 10px; margin-bottom: 10px; }}
.zf-card-ico {{
    width: 34px; height: 34px; flex: 0 0 34px;
    border-radius: 9px;
    background: #EFF6FF;
    display: flex; align-items: center; justify-content: center;
    font-size: 16px;
}}
.zf-card-idx {{
    width: 26px; height: 26px; flex: 0 0 26px;
    border-radius: 7px;
    background: {PRIMARY}; color: #fff;
    display: flex; align-items: center; justify-content: center;
    font-size: 12.5px; font-weight: 700;
}}
.zf-card-title {{ font-size: 15px; font-weight: 650; color: {TEXT}; line-height: 1.35; }}
.zf-card-body {{ font-size: 13px; color: {MUTED}; line-height: 1.75; }}
.zf-card-body ul {{ margin: 6px 0 0 0; padding-left: 18px; }}
.zf-card-body li {{ margin-bottom: 3px; }}

/* 让 st.container(border=True) 也长成卡片 */
div[data-testid="stVerticalBlockBorderWrapper"]:has(> div > div[data-testid="stVerticalBlock"]) {{
    background: {CARD};
    border-radius: 12px;
}}

/* ============ 指标卡 ============ */
.zf-metric {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 12px;
    padding: 15px 17px;
    box-shadow: 0 1px 3px rgba(15,23,42,.05);
}}
.zf-metric-label {{ font-size: 11.5px; color: {MUTED}; font-weight: 500; letter-spacing: .3px; }}
.zf-metric-value {{
    font-size: 25px; font-weight: 700; color: {TEXT};
    line-height: 1.2; margin: 5px 0 3px 0;
}}
.zf-metric-value small {{ font-size: 13px; font-weight: 600; color: {MUTED}; margin-left: 2px; }}
.zf-metric-delta {{ font-size: 11px; color: {SUBTLE}; }}

/* ============ 徽章 ============ */
.zf-badge {{
    display: inline-block;
    padding: 2px 9px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 600;
    line-height: 1.6;
    margin-right: 5px;
    white-space: nowrap;
}}

/* ============ 提示条 ============ */
.zf-callout {{
    border-radius: 10px;
    padding: 12px 15px;
    font-size: 12.5px;
    line-height: 1.75;
    margin: 10px 0;
}}
.zf-callout b {{ font-weight: 650; }}
.zf-callout-warn {{ background: #FFFBEB; border-left: 3px solid #F59E0B; color: #78350F; }}
.zf-callout-info {{ background: #EFF6FF; border-left: 3px solid {PRIMARY}; color: #1E3A8A; }}
.zf-callout-danger {{ background: #FEF2F2; border-left: 3px solid #DC2626; color: #7F1D1D; }}
.zf-callout-ok {{ background: #F0FDF4; border-left: 3px solid #16A34A; color: #14532D; }}
.zf-callout-muted {{ background: #F8FAFC; border-left: 3px solid #94A3B8; color: #475569; }}

/* ============ 来源脚注 ============ */
.zf-src {{
    font-size: 11px; color: {SUBTLE};
    line-height: 1.7; margin-top: 8px;
    padding-top: 7px; border-top: 1px dashed {BORDER};
}}
.zf-src a {{ color: #60A5FA; text-decoration: none; }}
.zf-src a:hover {{ text-decoration: underline; }}

/* ============ 键值行 ============ */
.zf-kv {{ display: flex; gap: 10px; padding: 6px 0; border-bottom: 1px dashed #EEF2F7; font-size: 12.5px; }}
.zf-kv:last-child {{ border-bottom: none; }}
.zf-kv-k {{ flex: 0 0 108px; color: {MUTED}; font-weight: 500; }}
.zf-kv-v {{ color: {TEXT}; }}

/* ============ 原生组件微调 ============ */
div[data-testid="stExpander"] details {{
    background: {CARD};
    border: 1px solid {BORDER} !important;
    border-radius: 10px !important;
    box-shadow: 0 1px 2px rgba(15,23,42,.04);
}}
div[data-testid="stExpander"] summary {{ font-size: 13.5px; font-weight: 600; }}
div[data-testid="stExpander"] summary:hover {{ color: {PRIMARY}; }}

.stButton > button, .stDownloadButton > button {{
    font-size: 13.5px;
    font-weight: 600;
    border-radius: 8px;
    padding: 0.42rem 0.9rem;
    transition: transform .12s ease, box-shadow .15s ease;
}}
.stButton > button:hover, .stDownloadButton > button:hover {{
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(15,23,42,.1);
}}

/* 子页切换器（segmented_control） */
div[data-testid="stSegmentedControl"] {{ margin-bottom: 4px; }}
div[data-testid="stSegmentedControl"] button {{ font-size: 13.5px; font-weight: 600; }}

/* 表单容器 */
div[data-testid="stForm"] {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 12px;
    padding: 20px 22px;
    box-shadow: 0 1px 3px rgba(15,23,42,.05);
}}

/* 隐藏 Streamlit 默认页眉工具条留白 */
header[data-testid="stHeader"] {{ background: transparent; }}

/* 表格 */
div[data-testid="stDataFrame"] {{ border-radius: 10px; overflow: hidden; }}

/* 段落行距 */
.stMarkdown p {{ line-height: 1.8; }}
</style>
"""


def inject() -> None:
    """注入全局样式，需在 app.py 中于任何内容渲染前调用一次。"""
    import streamlit as st
    st.markdown(_CSS, unsafe_allow_html=True)


# ---------------------------------------------------------------- 组件
def _esc(s) -> str:
    return _html.escape(str(s))


def brand_block() -> str:
    """侧边栏顶部品牌区。"""
    return (
        '<div class="zf-brand">'
        '<div class="zf-brand-mark">⚖️</div>'
        '<div class="zf-brand-txt">'
        '<div class="zf-brand-title">智法护航</div>'
        '<div class="zf-brand-sub">AI 模型结构与参数法律保护平台</div>'
        '</div></div>'
    )


def page_header(title: str, subtitle: str = "", eyebrow: str = "") -> None:
    """页面顶部横幅。"""
    import streamlit as st
    parts = ['<div class="zf-page-head">']
    if eyebrow:
        parts.append(f'<div class="zf-eyebrow">{_esc(eyebrow)}</div>')
    parts.append(f'<div class="zf-page-title">{_esc(title)}</div>')
    if subtitle:
        parts.append(f'<p class="zf-page-sub">{_esc(subtitle)}</p>')
    parts.append('</div>')
    st.markdown("".join(parts), unsafe_allow_html=True)


def section(title: str, sub: str = "") -> None:
    """区块小标题（左侧主色竖条）。"""
    import streamlit as st
    s = f'<span class="zf-sec-sub">{_esc(sub)}</span>' if sub else ""
    st.markdown(
        f'<div class="zf-sec"><div class="zf-sec-bar"></div>'
        f'<span class="zf-sec-title">{_esc(title)}</span>{s}</div>',
        unsafe_allow_html=True,
    )


def card_html(title: str, body: str, icon: str = "", index=None,
              badges: str = "", footer: str = "") -> str:
    """生成一张卡片的 HTML。body 允许内嵌简单 HTML（如 <ul>）。"""
    head = ""
    if index is not None:
        head = f'<div class="zf-card-idx">{_esc(index)}</div>'
    elif icon:
        head = f'<div class="zf-card-ico">{icon}</div>'
    b = f'<div style="margin-bottom:8px;">{badges}</div>' if badges else ""
    f = f'<div class="zf-src">{footer}</div>' if footer else ""
    return (
        '<div class="zf-card">'
        f'<div class="zf-card-head">{head}'
        f'<div class="zf-card-title">{_esc(title)}</div></div>'
        f'{b}<div class="zf-card-body">{body}</div>{f}</div>'
    )


def card(title: str, body: str, icon: str = "", index=None,
         badges: str = "", footer: str = "") -> None:
    import streamlit as st
    st.markdown(card_html(title, body, icon, index, badges, footer),
                unsafe_allow_html=True)


def card_row(items: list[dict], cols: int = 0) -> None:
    """一行多张卡片。items 中每项键同 card_html 参数。"""
    import streamlit as st
    n = cols or len(items)
    columns = st.columns(n, gap="medium")
    for i, it in enumerate(items):
        with columns[i % n]:
            st.markdown(card_html(**it), unsafe_allow_html=True)


def badge(text: str, kind: str = "info") -> str:
    """状态徽章。kind: high/mid/low/info/unverified/verified"""
    bg, fg, _ = SEMANTIC.get(kind, SEMANTIC["info"])
    return f'<span class="zf-badge" style="background:{bg};color:{fg};">{_esc(text)}</span>'


def verify_badge(verified: bool) -> str:
    return badge("✓ 已核验", "verified") if verified else badge("待核实", "unverified")


def risk_badge(level: str) -> str:
    return badge(RISK_LABEL.get(level, level), level)


def callout(text: str, kind: str = "info") -> None:
    """提示条。kind: warn/info/danger/ok/muted。text 允许内嵌 HTML。"""
    import streamlit as st
    st.markdown(f'<div class="zf-callout zf-callout-{kind}">{text}</div>',
                unsafe_allow_html=True)


def metric_cards(items: list[tuple]) -> None:
    """指标卡一行。items: [(label, value, unit, delta), ...]"""
    import streamlit as st
    columns = st.columns(len(items), gap="medium")
    for col, it in zip(columns, items):
        label, value = it[0], it[1]
        unit = it[2] if len(it) > 2 else ""
        delta = it[3] if len(it) > 3 else ""
        u = f"<small>{_esc(unit)}</small>" if unit else ""
        d = f'<div class="zf-metric-delta">{_esc(delta)}</div>' if delta else ""
        col.markdown(
            f'<div class="zf-metric"><div class="zf-metric-label">{_esc(label)}</div>'
            f'<div class="zf-metric-value">{_esc(value)}{u}</div>{d}</div>',
            unsafe_allow_html=True,
        )


def kv_table(rows: list[tuple]) -> str:
    """键值对表格 HTML。rows: [(key, value), ...]，value 允许 HTML。"""
    out = []
    for k, v in rows:
        out.append(f'<div class="zf-kv"><div class="zf-kv-k">{_esc(k)}</div>'
                   f'<div class="zf-kv-v">{v}</div></div>')
    return "".join(out)


def source_note(text: str) -> None:
    """来源脚注（灰色小字 + 上分隔线）。text 允许内嵌 <a>。"""
    import streamlit as st
    st.markdown(f'<div class="zf-src">{text}</div>', unsafe_allow_html=True)


def bullets(items: list[str]) -> str:
    """生成 <ul> 片段，供 card body 使用。"""
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def spacer(px: int = 12) -> None:
    import streamlit as st
    st.markdown(f'<div style="height:{px}px"></div>', unsafe_allow_html=True)
