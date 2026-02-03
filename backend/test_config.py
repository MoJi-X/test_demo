"""测试配置文件加载"""
from dotenv import load_dotenv
import os
from pathlib import Path

# 加载 .env 文件
env_path = Path(__file__).parent / '.env'
print(f"查找 .env 文件: {env_path}")

if env_path.exists():
    load_dotenv(dotenv_path=env_path, override=True)
    print(f"✅ 找到并加载 .env 文件: {env_path}")
else:
    load_dotenv(override=True)
    print("⚠️  未找到 backend/.env 文件，尝试加载当前目录的 .env")

print("\n当前环境变量配置:")
print("=" * 50)

# 检查阿里云配置
base_url = os.getenv("BASE_URL")
api_key = os.getenv("API_KEY")
model = os.getenv("MODEL")

print(f"BASE_URL: {base_url if base_url else '(未设置)'}")
print(f"API_KEY: {api_key[:10] + '...' if api_key else '(未设置)'}")
print(f"MODEL: {model if model else '(未设置)'}")

# 检查 OpenAI 配置
openai_key = os.getenv("OPENAI_API_KEY")
openai_url = os.getenv("OPENAI_BASE_URL")
llm_model = os.getenv("LLM_MODEL")

print(f"\nOPENAI_API_KEY: {openai_key[:10] + '...' if openai_key else '(未设置)'}")
print(f"OPENAI_BASE_URL: {openai_url if openai_url else '(未设置)'}")
print(f"LLM_MODEL: {llm_model if llm_model else '(未设置)'}")

print("\n" + "=" * 50)

# 确定将使用的配置
final_api_key = api_key or openai_key
final_base_url = base_url or openai_url or "https://api.openai.com/v1"
final_model = model or llm_model or "gpt-3.5-turbo"

print(f"\n将使用的配置:")
print(f"  API Key: {final_api_key[:10] + '...' if final_api_key else '(未设置 - 将使用模拟响应)'}")
print(f"  Base URL: {final_base_url}")
print(f"  Model: {final_model}")

if not final_api_key:
    print("\n⚠️  警告: 未设置 API_KEY 或 OPENAI_API_KEY")
    print("   请检查 .env 文件是否在 backend 目录下")
    print("   或使用环境变量设置配置")
