import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 60000,
  headers: {
    'Content-Type': 'application/json'
  }
})

/**
 * 发送聊天消息（非流式）
 */
export async function sendMessage(message, conversationId = null, history = []) {
  try {
    const response = await api.post('/api/chat', {
      message,
      conversation_id: conversationId,
      history
    })
    return response.data
  } catch (error) {
    throw new Error(error.response?.data?.detail || error.message)
  }
}

/**
 * 发送聊天消息（流式）
 */
export function sendMessageStream(message, conversationId = null, history = [], onChunk, onComplete, onError) {
  let reader = null
  let cancelled = false
  
  // 使用 POST 方法发送流式请求
  fetch(`${API_BASE_URL}/api/chat/stream`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      message,
      conversation_id: conversationId,
      history
    })
  }).then(response => {
    if (!response.ok) {
      throw new Error(`请求失败: ${response.status}`)
    }
    
    reader = response.body.getReader()
    const decoder = new TextDecoder()
    let buffer = ''
    
    function readStream() {
      if (cancelled) {
        return
      }
      
      reader.read().then(({ done, value }) => {
        if (cancelled) {
          return
        }
        
        if (done) {
          if (onComplete) onComplete(conversationId)
          return
        }
        
        buffer += decoder.decode(value, { stream: true })
        const lines = buffer.split('\n')
        buffer = lines.pop() || ''
        
        for (const line of lines) {
          if (line.trim() && line.startsWith('data: ')) {
            try {
              const data = JSON.parse(line.slice(6))
              if (data.error) {
                if (onError) onError(data.error)
                return
              }
              if (data.content && onChunk) {
                onChunk(data.content)
              }
              if (data.done && onComplete) {
                onComplete(data.conversation_id || conversationId)
                return
              }
            } catch (e) {
              console.error('解析 SSE 数据失败:', e, line)
            }
          }
        }
        
        readStream()
      }).catch(error => {
        if (!cancelled && onError) {
          onError(error.message)
        }
      })
    }
    
    readStream()
  }).catch(error => {
    if (!cancelled && onError) {
      onError(error.message)
    }
  })
  
  return {
    cancel: () => {
      cancelled = true
      if (reader) {
        reader.cancel()
      }
    }
  }
}

/**
 * 获取聊天历史
 */
export async function getChatHistory(conversationId) {
  try {
    const response = await api.get(`/api/chat/history/${conversationId}`)
    return response.data
  } catch (error) {
    throw new Error(error.response?.data?.detail || error.message)
  }
}

/**
 * 清空聊天历史
 */
export async function clearChatHistory(conversationId) {
  try {
    const response = await api.post(`/api/chat/clear/${conversationId}`)
    return response.data
  } catch (error) {
    throw new Error(error.response?.data?.detail || error.message)
  }
}
