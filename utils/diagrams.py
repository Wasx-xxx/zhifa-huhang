"""示意图生成工具。
这些 SVG 为「原理示意」，用于直观呈现已从论文 / 文档中提取的真实机制
（探针-响应、密钥-响应指纹植入、三类模型差异），并非伪造数据；
每张图均标注来源，供教学与取证说明使用。
"""


def fingerprint_planting_svg() -> str:
    """图 1：模型指纹植入原理流程图（密钥-响应机制）。
    机制来源：Instructional Fingerprinting (NAACL 2024, aclanthology.org/2024.naacl-long.180)。
    """
    steps = [
        ("① 选定密钥对 (x, y)", "发布方秘密选定探针输入 x 与期望输出 y"),
        ("② 构造指令样本（后门形式）", "将 (x→y) 以指令微调样本植入训练集"),
        ("③ 微调植入（SFT / Adapter）", "IF-SFT 全参微调；IF-Adapter 仅更新词嵌入+F-Adapter"),
        ("④ 正版模型携带指纹", "模型在常规任务上无异常，仅在输入 x 时触发 y"),
        ("⑤ 黑盒验证", "发布方提交密钥 x，模型返回精确输出 y → 确认归属"),
    ]
    svg = ['<svg viewBox="0 0 680 430" xmlns="http://www.w3.org/2000/svg">']
    svg.append(
        '<style>'
        '.box{fill:#e8f0fe;stroke:#1a73e8;stroke-width:1.6;rx:10}'
        '.t{font-family:"Microsoft YaHei",sans-serif;font-size:14px;font-weight:bold;fill:#1a3c8c}'
        '.s{font-family:"Microsoft YaHei",sans-serif;font-size:12px;fill:#3c4043}'
        '.ar{stroke:#5f6368;stroke-width:2;fill:none;marker-end:url(#ah)}'
        '.cap{font-family:"Microsoft YaHei",sans-serif;font-size:11px;fill:#80868b}'
        '</style>'
    )
    svg.append('<defs><marker id="ah" markerWidth="10" markerHeight="10" refX="8" refY="3" '
               'orient="auto"><path d="M0,0 L8,3 L0,6 Z" fill="#5f6368"/></marker></defs>')
    y = 30
    for i, (title, sub) in enumerate(steps):
        svg.append(f'<rect class="box" x="200" y="{y}" width="280" height="58" rx="10"/>')
        svg.append(f'<text class="t" x="340" y="{y+24}" text-anchor="middle">{title}</text>')
        svg.append(f'<text class="s" x="340" y="{y+44}" text-anchor="middle">{sub}</text>')
        if i < len(steps) - 1:
            svg.append(f'<path class="ar" d="M340,{y+58} L340,{y+86}"/>')
        y += 86
    svg.append('<text class="cap" x="340" y="420" text-anchor="middle">'
               '机制来源：Instructional Fingerprinting (NAACL 2024) · 图为例示，非真实密钥</text>')
    svg.append('</svg>')
    return "\n".join(svg)


def three_models_svg() -> str:
    """图 2：三类模型在探针取证下的差异对比（正版 / 参数复制侵权 / 合法反向工程）。"""
    cards = [
        ("原生植入指纹正版模型", "#1e8e3e", [
            "是否含指纹：是（原生）",
            "探针响应：精确返回 y",
            "置信度：≥0.95",
            "司法结论：权属可确认",
        ]),
        ("参数复制 / 蒸馏侵权模型", "#d93025", [
            "是否含指纹：是（被复制）",
            "探针响应：返回相同 y",
            "置信度：≥0.90",
            "司法结论：疑似未经授权复制",
        ]),
        ("合法反向工程自研模型", "#f29900", [
            "是否含指纹：否",
            "探针响应：无匹配输出",
            "置信度：≤0.10",
            "司法结论：符合自研特征",
        ]),
    ]
    svg = ['<svg viewBox="0 0 680 300" xmlns="http://www.w3.org/2000/svg">']
    svg.append(
        '<style>'
        '.hd{font-family:"Microsoft YaHei",sans-serif;font-size:14px;font-weight:bold;fill:#fff}'
        '.row{font-family:"Microsoft YaHei",sans-serif;font-size:12px;fill:#3c4043}'
        '.cap{font-family:"Microsoft YaHei",sans-serif;font-size:11px;fill:#80868b}'
        '</style>'
    )
    x = 14
    for title, color, rows in cards:
        svg.append(f'<rect x="{x}" y="20" width="210" height="240" rx="10" fill="#fff" stroke="{color}" stroke-width="2"/>')
        svg.append(f'<rect x="{x}" y="20" width="210" height="40" rx="10" fill="{color}"/>')
        svg.append(f'<text class="hd" x="{x+105}" y="45" text-anchor="middle">{title}</text>')
        ry = 80
        for r in rows:
            svg.append(f'<text class="row" x="{x+14}" y="{ry}">{r}</text>')
            ry += 34
        x += 222
    svg.append('<text class="cap" x="340" y="290" text-anchor="middle">'
               '对比来源：MarkLLM 指纹论文与变身漫画特效案 / 指尖识别商业秘密案裁判逻辑</text>')
    svg.append('</svg>')
    return "\n".join(svg)


def probe_response_svg() -> str:
    """图 3：探针-响应（probe-response）黑盒取证机制示意。"""
    svg = ['<svg viewBox="0 0 680 320" xmlns="http://www.w3.org/2000/svg">']
    svg.append(
        '<style>'
        '.box{font-family:"Microsoft YaHei",sans-serif;font-size:13px;font-weight:bold}'
        '.lab{font-family:"Microsoft YaHei",sans-serif;font-size:12px;fill:#3c4043}'
        '.ar{stroke:#1a73e8;stroke-width:2;fill:none;marker-end:url(#ah2)}'
        '.cap{font-family:"Microsoft YaHei",sans-serif;font-size:11px;fill:#80868b}'
        '</style>'
    )
    svg.append('<defs><marker id="ah2" markerWidth="10" markerHeight="10" refX="8" refY="3" '
               'orient="auto"><path d="M0,0 L8,3 L0,6 Z" fill="#1a73e8"/></marker></defs>')
    # nodes
    svg.append('<rect x="40" y="130" width="150" height="60" rx="10" fill="#e8f0fe" stroke="#1a73e8"/>')
    svg.append('<text class="box" x="115" y="165" text-anchor="middle" fill="#1a3c8c">发布方</text>')
    svg.append('<rect x="265" y="130" width="150" height="60" rx="10" fill="#fef7e0" stroke="#f29900"/>')
    svg.append('<text class="box" x="340" y="165" text-anchor="middle" fill="#b06000">下发探针密钥 x</text>')
    svg.append('<rect x="490" y="130" width="150" height="60" rx="10" fill="#fce8e6" stroke="#d93025"/>')
    svg.append('<text class="box" x="565" y="155" text-anchor="middle" fill="#a50e0e">被诉 / 待测</text>')
    svg.append('<text class="box" x="565" y="173" text-anchor="middle" fill="#a50e0e">模型</text>')
    # arrows
    svg.append('<path class="ar" d="M190,160 L263,160"/>')
    svg.append('<path class="ar" d="M415,160 L488,160"/>')
    # response back
    svg.append('<path class="ar" d="M488,120 C420,70 260,70 192,118" stroke="#34a853"/>')
    svg.append('<text class="lab" x="340" y="60" text-anchor="middle">返回输出，与期望 y 比对</text>')
    svg.append('<text class="lab" x="340" y="205" text-anchor="middle">匹配 → 检出指纹并固定归属；不匹配 → 倾向合法自研</text>')
    svg.append('<text class="cap" x="340" y="310" text-anchor="middle">'
               '机制类比：指尖识别案（最高法知民终1503号）"构造特定输入→观察异常输出"取证思路的工程化版本</text>')
    svg.append('</svg>')
    return "\n".join(svg)
