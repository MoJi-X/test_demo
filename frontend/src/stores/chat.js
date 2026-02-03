import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useChatStore = defineStore('chat', () => {
  const messages = ref([])
  const conversationId = ref(null)
  const isLoading = ref(false)
  const error = ref(null)

  /**
   * 添加消息
   */
  function addMessage(role, content) {
    messages.value.push({
      role,
      content,
      timestamp: new Date()
    })
  }

  /**
   * 更新最后一条消息（用于流式响应）
   */
  function updateLastMessage(content) {
    if (messages.value.length > 0 && messages.value[messages.value.length - 1].role === 'assistant') {
      messages.value[messages.value.length - 1].content += content
    } else {
      addMessage('assistant', content)
    }
  }

  /**
   * 设置会话 ID
   */
  function setConversationId(id) {
    conversationId.value = id
  }

  /**
   * 清空消息
   */
  function clearMessages() {
    messages.value = []
    conversationId.value = null
    error.value = null
  }

  /**
   * 设置加载状态
   */
  function setLoading(loading) {
    isLoading.value = loading
  }

  /**
   * 设置错误
   */
  function setError(err) {
    error.value = err
  }

  return {
    messages,
    conversationId,
    isLoading,
    error,
    addMessage,
    updateLastMessage,
    setConversationId,
    clearMessages,
    setLoading,
    setError
  }
})
