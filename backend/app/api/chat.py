"""聊天相关 API 路由"""
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from app.models import ChatRequest, ChatResponse, ChatMessage
from app.services.llm_service import LLMService
import json
import uuid
from datetime import datetime

router = APIRouter()
llm_service = LLMService()

# 简单的内存存储（生产环境应使用数据库）
conversations = {}


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    非流式聊天接口
    """
    try:
        # 获取或创建会话 ID
        conversation_id = request.conversation_id or str(uuid.uuid4())
        
        # 调用 LLM 服务
        response_text = await llm_service.chat(
            message=request.message,
            history=request.history
        )
        
        # 保存对话历史（简化版）
        if conversation_id not in conversations:
            conversations[conversation_id] = []
        
        conversations[conversation_id].append(
            ChatMessage(role="user", content=request.message, timestamp=datetime.now())
        )
        conversations[conversation_id].append(
            ChatMessage(role="assistant", content=response_text, timestamp=datetime.now())
        )
        
        return ChatResponse(
            message=response_text,
            conversation_id=conversation_id
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/chat/stream")
async def chat_stream(request: ChatRequest):
    """
    流式聊天接口（Server-Sent Events）
    """
    async def generate():
        try:
            # 获取或创建会话 ID
            conversation_id = request.conversation_id or str(uuid.uuid4())
            
            # 流式返回响应
            full_response = ""
            async for chunk in llm_service.chat_stream(
                message=request.message,
                history=request.history
            ):
                full_response += chunk
                # 发送 SSE 格式的数据
                yield f"data: {json.dumps({'content': chunk, 'done': False})}\n\n"
            
            # 发送完成信号
            yield f"data: {json.dumps({'content': '', 'done': True, 'conversation_id': conversation_id})}\n\n"
            
            # 保存对话历史
            if conversation_id not in conversations:
                conversations[conversation_id] = []
            
            conversations[conversation_id].append(
                ChatMessage(role="user", content=request.message, timestamp=datetime.now())
            )
            conversations[conversation_id].append(
                ChatMessage(role="assistant", content=full_response, timestamp=datetime.now())
            )
            
        except Exception as e:
            error_data = json.dumps({'error': str(e), 'done': True})
            yield f"data: {error_data}\n\n"
    
    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )


@router.get("/chat/history/{conversation_id}")
async def get_history(conversation_id: str):
    """
    获取聊天历史
    """
    if conversation_id not in conversations:
        return {"messages": []}
    
    return {
        "messages": [
            {
                "role": msg.role,
                "content": msg.content,
                "timestamp": msg.timestamp.isoformat() if msg.timestamp else None
            }
            for msg in conversations[conversation_id]
        ]
    }


@router.post("/chat/clear/{conversation_id}")
async def clear_history(conversation_id: str):
    """
    清空聊天历史
    """
    if conversation_id in conversations:
        del conversations[conversation_id]
    return {"message": "历史记录已清空"}


@router.get("/health")
async def health_check():
    """
    健康检查接口
    """
    return {"status": "healthy", "service": "chat-api"}
