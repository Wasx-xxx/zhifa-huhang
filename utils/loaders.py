"""智法护航 —— AI 模型结构与参数法律保护平台
共享数据加载工具。所有数据均提取自公开司法案例、论文与官方文档，
不确定内容已在 data/*.json 中标注 verified / notes 字段。
"""
import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _load(name):
    path = os.path.join(BASE_DIR, "data", name)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_cases():
    """案例数据库：10 个公开司法案例（含 1 个待核实占位条目 C010）。"""
    return _load("cases.json")


def load_algorithms():
    """模型指纹 / 水印算法图谱：MarkLLM 20 种水印算法 + 指纹论文。"""
    return _load("algorithms.json")
