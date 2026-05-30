"""
🚀 Phase 0 — FastAPI 服务入口

学习点:
  - FastAPI 应用创建与路由注册
  - Uvicorn 启动开发服务器
  - Swagger 文档自动生成

运行:
  uvicorn src.p0_foundation.main:app --reload --port 8080

访问:
  http://localhost:8080       → 首页
  http://localhost:8080/docs  → Swagger API 文档
"""

import uvicorn
from fastapi import FastAPI
from p0_foundation.config import settings

app = FastAPI(title=settings.app_name, version="0.1.0")


@app.get("/")
async def root():
    return {
        "project": "Python-Learn-to-Become-an-AI-Application-Engineer",
        "phase": "P0 - 项目基础搭建",
        "status": "running",
    }


@app.get("/api/health")
async def health():
    """健康检查接口"""
    return {"status": "ok"}


def main():
    uvicorn.run(
        "p0_foundation.main:app",
        host="0.0.0.0",
        port=8080,
        reload=settings.debug,
    )


if __name__ == "__main__":
    main()
