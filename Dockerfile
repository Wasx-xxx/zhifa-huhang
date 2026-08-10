# 智法护航 —— AI 模型结构与参数法律保护平台
# 构建：docker build -t zhifa-huhang:latest .
# 运行：docker run -d -p 8501:8501 --name zhifa zhifa-huhang:latest
# 访问：http://<服务器IP>:8501
FROM python:3.11-slim

WORKDIR /app

# 系统依赖：curl 用于健康检查，git 供个别包源码安装
RUN apt-get update \
    && apt-get install -y --no-install-recommends curl git \
    && rm -rf /var/lib/apt/lists/*

# 先装依赖层（利用 Docker 缓存，改代码后无需重装）
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# 复制项目（data/、views/、utils/、.streamlit/ 等）
COPY . .

EXPOSE 8501

HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
    CMD curl --fail http://localhost:${PORT:-8501}/_stcore/health || exit 1

# 绑定 0.0.0.0 以便容器外访问；headless 避免开浏览器
# Render 会注入 $PORT，这里用 ${PORT:-8501} 兜底，本地/云都通用
CMD ["sh", "-c", "streamlit run app.py --server.port=${PORT:-8501} --server.address=0.0.0.0 --server.headless=true"]
