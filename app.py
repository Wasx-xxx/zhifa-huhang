"""智法护航 —— AI 模型结构与参数法律保护平台
主入口：固定侧边栏导航 + 五大模块路由分发。
运行：streamlit run app.py

视觉：藏青侧边栏 + 浅灰主背景 + 圆角白卡片
      主题配置见 .streamlit/config.toml，组件样式见 utils/theme.py
      配色规范见 output/配色与视觉规范.html

注：「案例数据库」模块已按需求于 2026-08-10 从网页导航中下线。
    页面代码 pages/cases.py 与数据 data/cases.json 均保留在磁盘，
    判例内容仍作为白皮书、FAQ、司法指引的引证来源使用，
    并已导出为 output/智法护航·AI模型参数与开源合规判例汇编.docx。
"""
import streamlit as st

from views import home, fingerprint, compliance, selfcheck, downloads
from utils import theme

# 导航项：(名称, 图标, 副标题, 渲染函数)
NAV = [
    ("首页", "🏠", "项目总览与快速入口", home.render),
    ("模型指纹取证专区", "🔬", "技术规范 · 探针模拟 · FAQ", fingerprint.render),
    ("开源合规实务专区", "📗", "白皮书 · 自测 · 工具箱", compliance.render),
    ("风险自测工具", "📋", "问卷生成分级风险报告", selfcheck.render),
    ("资料下载", "📥", "报告 · 模板 · 数据", downloads.render),
]

PAGES = {name: fn for name, _, _, fn in NAV}
ICONS = {name: icon for name, icon, _, _ in NAV}
CAPTIONS = [cap for _, _, cap, _ in NAV]

st.set_page_config(
    page_title="智法护航 · AI 模型结构与参数法律保护平台",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 全局样式必须在任何内容渲染前注入
theme.inject()

# --- 跨页跳转中转 ---
# 必须在侧边栏 radio 实例化「之前」处理：
# 1) 带 key 的 widget 会忽略 index/default 参数，一律以 session_state[key] 为准；
# 2) widget 实例化后再改其 key 值会抛 StreamlitAPIException。
# 因此页面内按钮只写入 _goto / _goto_tab，由此处在渲染前落到真正的 widget key 上。
if "_goto" in st.session_state:
    target = st.session_state.pop("_goto")
    if target in PAGES:
        st.session_state["nav"] = target
if "_goto_tab" in st.session_state:
    tab_key, tab_val = st.session_state.pop("_goto_tab")
    st.session_state[tab_key] = tab_val

# ---------------------------------------------------------------- 侧边栏
with st.sidebar:
    st.markdown(theme.brand_block(), unsafe_allow_html=True)

    choice = st.radio(
        "导航菜单",
        list(PAGES.keys()),
        captions=CAPTIONS,
        format_func=lambda k: f"{ICONS[k]}  {k}",
        key="nav",
        label_visibility="collapsed",
    )


# ---------------------------------------------------------------- 路由
PAGES[choice]()
