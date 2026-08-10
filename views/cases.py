"""案例数据库模块：多条件筛选 + 关键词检索 + 单案例详情。

【已下线】2026-08-10 按需求从网页导航中移除，本文件保留供后续复用：
如需恢复，在 app.py 中重新 `from views import cases` 并把 "案例数据库": cases.render
加回 PAGES 字典即可，数据源 data/cases.json 仍在。
"""
import streamlit as st
import pandas as pd
from utils.loaders import load_cases


def render():
    st.markdown("## 案例数据库")
    st.caption("数据提取自公开司法裁判文书与官方典型案例报道；带 ⚠️ 者为待核实 / 占位条目。")

    cases = load_cases()
    df = pd.DataFrame([{
        "编号": c["id"], "案例": c["title"], "标签": c["short"],
        "侵权类型": c["infringe_type"], "裁判依据": c["legal_basis"],
        "审理法院": c["court"], "裁判日期": c["date"], "判赔": c["amount"],
        "已核验": "✅" if c.get("verified") else "⚠️",
    } for c in cases])

    # ---- 筛选器 ----
    with st.container(border=True):
        st.markdown("**检索与筛选**")
        kw = st.text_input("关键词检索（案由 / 焦点 / 关键词，如「反向工程」「模型参数窃取」）", "")
        col1, col2 = st.columns(2)
        types = sorted(df["侵权类型"].unique().tolist())
        basis = sorted(df["裁判依据"].unique().tolist())
        sel_t = col1.multiselect("侵权类型", types, default=types)
        sel_b = col2.multiselect("裁判依据", basis, default=basis)

    mask = df["侵权类型"].isin(sel_t) & df["裁判依据"].isin(sel_b)
    if kw.strip():
        hay = pd.Series([
            f"{c['title']} {c['focus']} {c['summary']} {' '.join(c.get('keywords', []))}"
            for c in cases
        ])
        mask = mask & hay.str.contains(kw.strip(), case=False, na=False)
    filtered = df[mask].reset_index(drop=True)

    st.dataframe(filtered, width="stretch", height=360,
                 column_config={"案例": st.column_config.TextColumn(width="large"),
                                "标签": st.column_config.TextColumn(width="medium")})

    if filtered.empty:
        st.warning("没有匹配的案例，请调整筛选条件。")
        return

    # ---- 详情 ----
    st.markdown("---")
    st.markdown("### 案例详情")
    titles = filtered["案例"].tolist()
    pick = st.selectbox("选择案例", titles)
    c = next(x for x in cases if x["title"] == pick)

    badge = "✅ 已核验" if c.get("verified") else "⚠️ 待核实 / 占位"
    st.markdown(f"#### {c['title']}　`{badge}`")
    m1, m2, m3 = st.columns(3)
    m1.markdown(f"**案号**：{c['case_no']}")
    m2.markdown(f"**审理法院**：{c['court']}")
    m3.markdown(f"**判赔**：{c['amount']}")
    st.markdown(f"**争议焦点**：{c['focus']}")

    with st.expander("案情简介", expanded=True):
        st.write(c["summary"])
    with st.expander("司法难点"):
        for d in c.get("difficulty", []):
            st.markdown(f"- {d}")
    with st.expander("裁判要点"):
        for h in c.get("holding", []):
            st.markdown(f"- {h}")
    with st.expander("对模型指纹取证的启示"):
        st.info(c.get("implication_fp", "—"))
    with st.expander("对开源合规的启示"):
        st.info(c.get("implication_oss", "—"))

    if c.get("notes"):
        st.caption(f"备注：{c['notes']}")

    if c.get("sources"):
        st.markdown("**参考来源**")
        for s in c["sources"]:
            st.markdown(f"- [{s['name']}]({s['url']})")
