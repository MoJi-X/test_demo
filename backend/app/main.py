"""FastAPI 应用入口"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os
from pathlib import Path

# 加载 .env 文件
# 优先从 backend 目录查找 .env 文件
env_path = Path(__file__).parent.parent / '.env'
if env_path.exists():
    load_dotenv(dotenv_path=env_path, override=True)
    print(f"已加载 .env 文件: {env_path}")
else:
    # 如果 backend/.env 不存在，尝试加载当前目录的 .env
    load_dotenv(override=True)
    print("尝试加载当前目录的 .env 文件")

from app.api import chat

app = FastAPI(
    title="大模型聊天 API",
    description="基于 FastAPI 的大模型聊天服务",
    version="1.0.0"
)

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应设置具体的前端地址
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(chat.router, prefix="/api", tags=["chat"])


@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "大模型聊天 API",
        "docs": "/docs",
        "health": "/api/health"
    }
