# 大模型聊天 Demo

一个基于 FastAPI 和 Vue 3 的大模型聊天应用演示项目。

## 项目结构

```
chat_demo/
├── backend/          # FastAPI 后端服务
│   ├── app/
│   │   ├── api/      # API 路由
│   │   ├── services/ # 业务逻辑服务
│   │   └── main.py  # 应用入口
│   └── requirements.txt
├── frontend/         # Vue 3 前端应用
│   ├── src/
│   │   ├── components/  # Vue 组件
│   │   ├── views/       # 页面视图
│   │   ├── api/         # API 调用
│   │   └── stores/      # Pinia 状态管理
│   └── package.json
└── README.md
```

## 快速开始

### 1. 启动后端服务

```bash
cd backend
pip install -r requirements.txt

# 设置环境变量（阿里云 DashScope 配置）
# Windows PowerShell
$env:BASE_URL="https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"
$env:API_KEY="sk-6970b16b9d4940268ca37e6f47f40a58"
$env:MODEL="qwen-plus"

# Linux/Mac
export BASE_URL="https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"
export API_KEY="sk-6970b16b9d4940268ca37e6f47f40a58"
export MODEL="qwen-plus"

# 或者使用 OpenAI 配置
# export OPENAI_API_KEY="your_api_key_here"  # Linux/Mac
# $env:OPENAI_API_KEY="your_api_key_here"  # Windows PowerShell

# 启动服务
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

后端服务将在 http://localhost:8000 启动

**注意**: 如果没有设置 `API_KEY` 或 `OPENAI_API_KEY`，服务会返回模拟响应用于测试。

### 2. 启动前端应用

```bash
cd frontend
npm install
npm run dev
```

前端应用将在 http://localhost:3000 启动

## 功能特性

### 后端
- ✅ FastAPI 异步框架
- ✅ 流式响应支持 (SSE)
- ✅ CORS 跨域支持
- ✅ 自动 API 文档 (Swagger/ReDoc)
- ✅ OpenAI API 集成
- ✅ 阿里云 DashScope（通义千问）支持
- ✅ 对话历史管理

### 前端
- ✅ Vue 3 Composition API
- ✅ Element Plus UI 组件库
- ✅ 实时流式消息显示
- ✅ Markdown 渲染
- ✅ 代码语法高亮
- ✅ 消息复制功能
- ✅ 响应式设计
- ✅ 自动滚动到底部
- ✅ 错误处理和提示

## API 文档

启动后端服务后，访问：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 主要 API 端点

- `POST /api/chat` - 非流式聊天
- `POST /api/chat/stream` - 流式聊天（SSE）
- `GET /api/chat/history/{conversation_id}` - 获取聊天历史
- `POST /api/chat/clear/{conversation_id}` - 清空聊天历史
- `GET /api/health` - 健康检查

## 配置说明

### 后端环境变量

#### 阿里云 DashScope（通义千问）配置

- `BASE_URL`: API 基础 URL 地址（例如: `https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions`）
- `API_KEY`: API 访问密钥（例如: `sk-6970b16b9d4940268ca37e6f47f40a58`）
- `MODEL`: AI 模型名称（例如: `qwen-plus`）

#### OpenAI 配置（备选）

- `OPENAI_API_KEY`: OpenAI API 密钥（用于真实模型）
- `OPENAI_BASE_URL`: API 基础 URL（默认: `https://api.openai.com/v1`）
- `LLM_MODEL`: 使用的模型名称（默认: `gpt-3.5-turbo`）

**注意**: 系统会优先使用 `BASE_URL`、`API_KEY`、`MODEL`，如果没有设置则使用 `OPENAI_API_KEY`、`OPENAI_BASE_URL`、`LLM_MODEL`。

### 前端环境变量

- `VITE_API_BASE_URL`: 后端 API 地址（默认: http://localhost:8000）

## 使用说明

1. 确保后端服务已启动
2. 打开前端应用
3. 在输入框中输入消息
4. 按 Enter 发送（Shift+Enter 换行）
5. AI 回复会以流式方式显示

## 注意事项

- 生产环境建议配置具体的 CORS 源地址
- 对话历史目前存储在内存中，生产环境应使用数据库
- 建议添加身份验证和速率限制
- 代码高亮支持多种编程语言

## 技术栈

### 后端
- Python 3.8+
- FastAPI
- Uvicorn
- OpenAI Python SDK
- Pydantic

### 前端
- Node.js 16+
- Vue 3
- Vite
- Element Plus
- Pinia
- Axios
- Marked
- Highlight.js

## 许可证

MIT
