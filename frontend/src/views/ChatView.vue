<template>
  <div class="chat-view">
    <el-container class="chat-container">
      <el-header class="chat-header">
        <div class="header-content">
          <h2>
            <el-icon><ChatLineRound /></el-icon>
            大模型聊天 Demo
          </h2>
          <el-tag v-if="error" type="danger" effect="dark">
            {{ error }}
          </el-tag>
        </div>
      </el-header>
      <el-main class="chat-main">
        <ChatWindow />
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { computed, watch, onUnmounted } from 'vue'
import { useChatStore } from '../stores/chat'
import { sendMessageStream } from '../api/chat'
import ChatWindow from '../components/ChatWindow.vue'
import { ChatLineRound } from '@element-plus/icons-vue'

const chatStore = useChatStore()
const error = computed(() => chatStore.error)

let currentStream = null

// 监听消息变化，自动发送
watch(
  () => chatStore.messages.length,
  (newLength, oldLength) => {
    if (newLength > oldLength && chatStore.isLoading) {
      const lastMessage = chatStore.messages[chatStore.messages.length - 1]
      if (lastMessage.role === 'user') {
        sendToAI(lastMessage.content)
      }
    }
  }
)

/**
 * 发送消息到 AI
 */
function sendToAI(message) {
  // 获取历史消息（排除最后一条用户消息）
  const history = chatStore.messages
    .slice(0, -1)
    .map(msg => ({
      role: msg.role,
      content: msg.content
    }))

  // 添加空的助手消息用于流式更新
  chatStore.addMessage('assistant', '')

  // 发送流式请求
  currentStream = sendMessageStream(
    message,
    chatStore.conversationId,
    history,
    // onChunk
    (chunk) => {
      chatStore.updateLastMessage(chunk)
    },
    // onComplete
    (conversationId) => {
      if (conversationId) {
        chatStore.setConversationId(conversationId)
      }
      chatStore.setLoading(false)
      currentStream = null
    },
    // onError
    (errorMsg) => {
      chatStore.setError(errorMsg)
      chatStore.setLoading(false)
      // 移除空的助手消息
      if (chatStore.messages.length > 0 && 
          chatStore.messages[chatStore.messages.length - 1].content === '') {
        chatStore.messages.pop()
      }
      currentStream = null
    }
  )
}

onUnmounted(() => {
  // 清理流式请求
  if (currentStream && currentStream.cancel) {
    currentStream.cancel()
  }
})
</script>

<style scoped>
.chat-view {
  width: 100%;
  height: 100vh;
  background-color: #f5f5f5;
}

.chat-container {
  height: 100%;
  max-width: 1200px;
  margin: 0 auto;
  background-color: #fff;
  box-shadow: 0 0 20px rgba(0, 0, 0, 0.1);
}

.chat-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  display: flex;
  align-items: center;
  padding: 0 24px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.header-content {
  width: 100%;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.header-content h2 {
  margin: 0;
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 20px;
  font-weight: 500;
}

.chat-main {
  padding: 0;
  height: calc(100% - 60px);
  overflow: hidden;
}

@media (max-width: 768px) {
  .chat-container {
    max-width: 100%;
  }
  
  .header-content h2 {
    font-size: 16px;
  }
}
</style>
