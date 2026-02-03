<template>
  <div class="chat-window">
    <MessageList :messages="messages" :is-loading="isLoading" />
    <MessageInput
      :disabled="isLoading"
      @send="handleSend"
      @clear="handleClear"
    />
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useChatStore } from '../stores/chat'
import MessageList from './MessageList.vue'
import MessageInput from './MessageInput.vue'

const chatStore = useChatStore()

const messages = computed(() => chatStore.messages)
const isLoading = computed(() => chatStore.isLoading)

/**
 * 发送消息
 */
function handleSend(message) {
  chatStore.addMessage('user', message)
  chatStore.setLoading(true)
  chatStore.setError(null)
}

/**
 * 清空对话
 */
function handleClear() {
  chatStore.clearMessages()
}
</script>

<style scoped>
.chat-window {
  display: flex;
  flex-direction: column;
  height: 100%;
  width: 100%;
}
</style>
