<template>
  <div class="message-input-container">
    <el-input
      v-model="inputText"
      type="textarea"
      :rows="3"
      placeholder="输入消息... (Shift+Enter 换行，Enter 发送)"
      @keydown="handleKeyDown"
      :disabled="disabled"
      resize="none"
    />
    <div class="input-actions">
      <el-button
        type="primary"
        :loading="disabled"
        @click="handleSend"
        :disabled="!inputText.trim() || disabled"
      >
        <el-icon><Promotion /></el-icon>
        发送
      </el-button>
      <el-button
        @click="handleClear"
        :disabled="disabled"
      >
        <el-icon><Delete /></el-icon>
        清空
      </el-button>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { Promotion, Delete } from '@element-plus/icons-vue'

const props = defineProps({
  disabled: {
    type: Boolean,
    default: false
  }
})

const emit = defineEmits(['send', 'clear'])

const inputText = ref('')

/**
 * 处理键盘事件
 */
function handleKeyDown(event) {
  if (event.key === 'Enter' && !event.shiftKey) {
    event.preventDefault()
    if (!props.disabled && inputText.value.trim()) {
      handleSend()
    }
  }
}

/**
 * 发送消息
 */
function handleSend() {
  if (inputText.value.trim() && !props.disabled) {
    emit('send', inputText.value.trim())
    inputText.value = ''
  }
}

/**
 * 清空对话
 */
function handleClear() {
  emit('clear')
}
</script>

<style scoped>
.message-input-container {
  padding: 16px;
  background-color: #fff;
  border-top: 1px solid #e4e7ed;
}

.input-actions {
  display: flex;
  justify-content: flex-end;
  gap: 8px;
  margin-top: 12px;
}

:deep(.el-textarea__inner) {
  font-size: 14px;
  line-height: 1.6;
}
</style>
