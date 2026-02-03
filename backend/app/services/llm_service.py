"""大模型服务封装"""
import os
import json
from typing import AsyncGenerator, Optional, List
from openai import AsyncOpenAI
from app.models import ChatMessage


class LLMService:
    """大模型服务类"""
    
    def __init__(self):
        # 从环境变量获取配置，支持多种配置方式
        # 优先使用 BASE_URL、API_KEY、MODEL（阿里云 DashScope 等）
        # 如果没有设置，则使用 OPENAI_API_KEY、OPENAI_BASE_URL、LLM_MODEL（OpenAI）
        self.api_key = os.getenv("API_KEY") or os.getenv("OPENAI_API_KEY", "")
        self.base_url = os.getenv("BASE_URL") or os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
        self.model = os.getenv("MODEL") or os.getenv("LLM_MODEL", "gpt-3.5-turbo")
        
        # 如果 BASE_URL 是完整的聊天接口地址，需要转换为 base_url 格式
        # 例如：https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions
        # 需要转换为：https://dashscope.aliyuncs.com/compatible-mode/v1
        if "/chat/completions" in self.base_url:
            self.base_url = self.base_url.rsplit("/chat/completions", 1)[0]
        
        # 初始化 OpenAI 客户端（兼容 OpenAI 和 DashScope）
        if self.api_key:
            self.client = AsyncOpenAI(
                api_key=self.api_key,
                base_url=self.base_url
            )
            print(f"✅ 已初始化 LLM 服务: {self.model} @ {self.base_url}")
            print(f"   API Key 前缀: {self.api_key[:10]}...")
        else:
            self.client = None
            print("⚠️  警告: 未设置 API_KEY 或 OPENAI_API_KEY，将使用模拟响应")
            print("   提示: 请检查 .env 文件是否在 backend 目录下，或设置环境变量")
    
    async def chat_stream(
        self, 
        message: str, 
        history: Optional[List[ChatMessage]] = None
    ) -> AsyncGenerator[str, None]:
        """
        流式聊天响应
        
        Args:
            message: 用户消息
            history: 历史对话记录
            
        Yields:
            str: 流式返回的 token
        """
        # 如果没有配置 API Key，返回模拟响应
        if not self.client:
            mock_response = f"这是一个模拟响应。您说：{message}\n\n请设置 API_KEY（阿里云 DashScope）或 OPENAI_API_KEY 环境变量以使用真实的大模型服务。"
            for word in mock_response.split():
                yield word + " "
                import asyncio
                await asyncio.sleep(0.1)
            return
        
        # 构建消息历史
        messages = []
        if history:
            for msg in history[-10:]:  # 只保留最近10条消息
                messages.append({
                    "role": msg.role,
                    "content": msg.content
                })
        
        # 添加当前用户消息
        messages.append({
            "role": "user",
            "content": message
        })
        
        try:
            # 调用 OpenAI API（流式）
            stream = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                stream=True,
                temperature=0.7
            )
            
            async for chunk in stream:
                if chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content
                    
        except Exception as e:
            error_msg = f"错误: {str(e)}"
            yield error_msg
    
    async def chat(
        self, 
        message: str, 
        history: Optional[List[ChatMessage]] = None
    ) -> str:
        """
        非流式聊天响应
        
        Args:
            message: 用户消息
            history: 历史对话记录
            
        Returns:
            str: 完整的回复
        """
        response = ""
        async for chunk in self.chat_stream(message, history):
            response += chunk
        return response
