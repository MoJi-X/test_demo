# 快速启动指南

## 前置要求

- Python 3.8+
- Node.js 16+
- npm 或 yarn

## 快速启动步骤

### 1. 启动后端服务

打开第一个终端窗口：

```bash
cd backend
pip install -r requirements.txt

# 配置阿里云 DashScope（通义千问）
# Windows PowerShell
$env:BASE_URL="https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"
$env:API_KEY="sk-6970b16b9d4940268ca37e6f47f40a58"
$env:MODEL="qwen-plus"

# Linux/Mac
export BASE_URL="https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"
export API_KEY="sk-6970b16b9d4940268ca37e6f47f40a58"
export MODEL="qwen-plus"

# 或者使用 OpenAI 配置（备选）
# $env:OPENAI_API_KEY="your_api_key_here"  # Windows PowerShell
# export OPENAI_API_KEY="your_api_key_here"  # Linux/Mac

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

后端服务将在 http://localhost:8000 启动

### 2. 启动前端应用

打开第二个终端窗口：

```bash
cd frontend
npm install
npm run dev
```

前端应用将在 http://localhost:3000 启动

### 3. 访问应用

在浏览器中打开 http://localhost:3000

## 测试

1. 在输入框中输入消息
2. 按 Enter 发送（Shift+Enter 换行）
3. 查看 AI 的流式回复

## 注意事项

- 如果没有设置 `API_KEY` 或 `OPENAI_API_KEY`，后端会返回模拟响应
- 支持阿里云 DashScope（通义千问）和 OpenAI 两种配置方式
- 确保后端服务在 8000 端口运行
- 前端默认连接到 http://localhost:8000，可在 `.env` 文件中修改
- 系统会优先使用 `BASE_URL`、`API_KEY`、`MODEL` 配置

## 查看 API 文档

启动后端后，访问：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
