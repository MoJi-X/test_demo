<template>
  <div class="message-list" ref="messageListRef">
    <div
      v-for="(message, index) in messages"
      :key="index"
      :class="['message-item', message.role]"
    >
      <div class="message-avatar">
        <el-avatar v-if="message.role === 'user'" :size="40">
          <el-icon><User /></el-icon>
        </el-avatar>
        <el-avatar v-else :size="40" style="background-color: #409eff">
          <el-icon><ChatDotRound /></el-icon>
        </el-avatar>
      </div>
      <div class="message-content">
        <div class="message-header">
          <span class="message-role">{{ message.role === 'user' ? '你' : 'AI' }}</span>
          <el-button
            v-if="message.content"
            text
            type="primary"
            size="small"
            @click="copyMessage(message.content)"
          >
            <el-icon><DocumentCopy /></el-icon>
          </el-button>
        </div>
        <div
          class="message-text"
          v-html="renderMarkdown(message.content)"
        ></div>
      </div>
    </div>
    <div v-if="isLoading" class="message-item assistant">
      <div class="message-avatar">
        <el-avatar :size="40" style="background-color: #409eff">
          <el-icon><ChatDotRound /></el-icon>
        </el-avatar>
      </div>
      <div class="message-content">
        <div class="message-header">
          <span class="message-role">AI</span>
        </div>
        <div class="message-text">
          <el-icon class="is-loading"><Loading /></el-icon>
          <span style="margin-left: 8px">正在思考...</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, watch, nextTick } from 'vue'
import { marked } from 'marked'
import hljs from 'highlight.js'
import { ElMessage } from 'element-plus'
import { User, ChatDotRound, DocumentCopy, Loading } from '@element-plus/icons-vue'

const props = defineProps({
  messages: {
    type: Array,
    default: () => []
  },
  isLoading: {
    type: Boolean,
    default: false
  }
})

const messageListRef = ref(null)

// 配置 marked 以支持代码高亮（marked v9+ API）
marked.use({
  breaks: true,
  gfm: true,
  highlight: function(code, lang) {
    const language = lang || ''
    if (language && hljs.getLanguage(language)) {
      try {
        return hljs.highlight(code, { language }).value
      } catch (err) {
        console.error(err)
        return hljs.highlightAuto(code).value
      }
    }
    return hljs.highlightAuto(code).value
  }
})

/**
 * 渲染 Markdown
 */
function renderMarkdown(content) {
  if (!content) return ''
  try {
    return marked.parse(content)
  } catch (err) {
    console.error('Markdown 渲染错误:', err)
    return content
  }
}

/**
 * 复制消息
 */
function copyMessage(content) {
  navigator.clipboard.writeText(content).then(() => {
    ElMessage.success('已复制到剪贴板')
  }).catch(() => {
    ElMessage.error('复制失败')
  })
}

// 自动滚动到底部
watch(
  () => [props.messages.length, props.isLoading],
  () => {
    nextTick(() => {
      if (messageListRef.value) {
        messageListRef.value.scrollTop = messageListRef.value.scrollHeight
      }
    })
  },
  { immediate: true }
)
</script>

<style scoped>
.message-list {
  flex: 1;
  overflow-y: auto;
  padding: 20px;
  background-color: #f5f5f5;
}

.message-item {
  display: flex;
  margin-bottom: 20px;
  animation: fadeIn 0.3s ease-in;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.message-item.user {
  flex-direction: row-reverse;
}

.message-avatar {
  flex-shrink: 0;
  margin: 0 12px;
}

.message-content {
  max-width: 70%;
  min-width: 200px;
}

.message-item.user .message-content {
  text-align: right;
}

.message-header {
  display: flex;
  align-items: center;
  margin-bottom: 8px;
  gap: 8px;
}

.message-item.user .message-header {
  justify-content: flex-end;
}

.message-role {
  font-size: 12px;
  color: #909399;
  font-weight: 500;
}

.message-text {
  padding: 12px 16px;
  border-radius: 8px;
  line-height: 1.6;
  word-wrap: break-word;
  background-color: #fff;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.message-item.user .message-text {
  background-color: #409eff;
  color: #fff;
}

.message-text :deep(pre) {
  background-color: #282c34;
  color: #abb2bf;
  padding: 16px;
  border-radius: 6px;
  overflow-x: auto;
  margin: 8px 0;
}

.message-item.user .message-text :deep(pre) {
  background-color: rgba(255, 255, 255, 0.2);
  color: #fff;
}

.message-text :deep(code) {
  background-color: rgba(0, 0, 0, 0.1);
  padding: 2px 6px;
  border-radius: 3px;
  font-family: 'Courier New', monospace;
  font-size: 0.9em;
}

.message-item.user .message-text :deep(code) {
  background-color: rgba(255, 255, 255, 0.2);
}

.message-text :deep(p) {
  margin: 8px 0;
}

.message-text :deep(p:first-child) {
  margin-top: 0;
}

.message-text :deep(p:last-child) {
  margin-bottom: 0;
}

.message-text :deep(ul),
.message-text :deep(ol) {
  margin: 8px 0;
  padding-left: 24px;
}

.message-text :deep(blockquote) {
  border-left: 4px solid #409eff;
  padding-left: 12px;
  margin: 8px 0;
  color: #606266;
}

.message-item.user .message-text :deep(blockquote) {
  border-left-color: rgba(255, 255, 255, 0.5);
  color: rgba(255, 255, 255, 0.9);
}

.is-loading {
  animation: rotating 2s linear infinite;
}

@keyframes rotating {
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
}
</style>
