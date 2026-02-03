# 后端服务 - FastAPI

## 安装依赖

```bash
cd backend
pip install -r requirements.txt
```

## 测试配置加载

在启动服务前，可以运行测试脚本验证配置是否正确加载：

```bash
cd backend
python test_config.py
```

这会显示当前加载的环境变量配置，帮助确认 .env 文件是否正确读取。

## 配置环境变量

### 方式一：使用阿里云 DashScope（通义千问）

创建 `.env` 文件或在启动前设置环境变量：

```bash
# Windows PowerShell
$env:BASE_URL="https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"
$env:API_KEY="sk-6970b16b9d4940268ca37e6f47f40a58"
$env:MODEL="qwen-plus"

# Linux/Mac
export BASE_URL="https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"
export API_KEY="sk-6970b16b9d4940268ca37e6f47f40a58"
export MODEL="qwen-plus"
```

或者在 `backend/.env` 文件中（**注意：.env 文件应放在 backend 目录下**）：

```env
BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions
API_KEY=sk-6970b16b9d4940268ca37e6f47f40a58
MODEL=qwen-plus
```

**重要提示**：
- `.env` 文件必须放在 `backend` 目录下（与 `app` 目录同级）
- `.env` 文件中不要有引号，直接写值即可
- 确保已安装 `python-dotenv`：`pip install python-dotenv`
- 启动服务时会自动加载 `.env` 文件，控制台会显示 "已加载 .env 文件" 的提示

### 方式二：使用 OpenAI

```bash
# Windows PowerShell
$env:OPENAI_API_KEY="your_api_key_here"
$env:OPENAI_BASE_URL="https://api.openai.com/v1"
$env:LLM_MODEL="gpt-3.5-turbo"

# Linux/Mac
export OPENAI_API_KEY="your_api_key_here"
export OPENAI_BASE_URL="https://api.openai.com/v1"
export LLM_MODEL="gpt-3.5-turbo"
```

或者在 `.env` 文件中：

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_BASE_URL=https://api.openai.com/v1
LLM_MODEL=gpt-3.5-turbo
```

### 配置说明

- **BASE_URL**: API 基础 URL 地址（支持完整路径，会自动处理）
- **API_KEY**: API 访问密钥
- **MODEL**: AI 模型名称

系统会优先使用 `BASE_URL`、`API_KEY`、`MODEL`，如果没有设置则使用 `OPENAI_API_KEY`、`OPENAI_BASE_URL`、`LLM_MODEL`。

## 运行服务

```bash
# 开发模式（自动重载）
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 生产模式
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## API 文档

启动服务后，访问：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API 端点

- `POST /api/chat` - 非流式聊天
- `POST /api/chat/stream` - 流式聊天（SSE）
- `GET /api/chat/history/{conversation_id}` - 获取聊天历史
- `POST /api/chat/clear/{conversation_id}` - 清空聊天历史
- `GET /api/health` - 健康检查

## 注意事项

- 如果没有设置 `API_KEY` 或 `OPENAI_API_KEY`，服务会返回模拟响应
- 支持阿里云 DashScope（通义千问）和 OpenAI 两种配置方式
- 生产环境建议使用数据库存储对话历史
- 建议配置具体的 CORS 源地址而不是使用 `*`
- 如果 `BASE_URL` 包含 `/chat/completions` 路径，系统会自动处理