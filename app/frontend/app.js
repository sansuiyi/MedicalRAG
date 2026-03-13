const CONFIG = {
  ragflowAPI: 'http://localhost/api/v1',
  chatId: 'a13060b41df411f1ba5bffcad0c14e2f',
  apiKey: 'ragflow-auw9j_QZ4EQR95zNbsLobVQ-VZmJB0TLSV0RP6qbVbM',
  sessionId: null
};

let isLoading = false;
let loadingMessageId = null;

document.addEventListener('DOMContentLoaded', () => {
  setupEventListeners();
  autoResizeTextarea();
});

function setupEventListeners() {
  const input = document.getElementById('questionInput');
  input.addEventListener('keydown', e => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendQuestion();
    }
  });
  input.addEventListener('input', autoResizeTextarea);
}

function autoResizeTextarea() {
  const textarea = document.getElementById('questionInput');
  textarea.style.height = 'auto';
  textarea.style.height = Math.min(textarea.scrollHeight, 120) + 'px';
}

async function sendQuestion() {
  if (isLoading) return;

  const input = document.getElementById('questionInput');
  const question = input.value.trim();
  if (!question) return;

  input.value = '';
  autoResizeTextarea();

  hideWelcome();
  addMessage('user', question);
  showLoadingMessage();
  setLoading(true);

  try {
    const answer = await queryRAGFlow(question);
    hideLoadingMessage();
    addMessage('assistant', answer);
  } catch (e) {
    hideLoadingMessage();
    addMessage('assistant', '抱歉，查询出错：' + e.message);
  } finally {
    setLoading(false);
  }
}

function hideWelcome() {
  const welcome = document.getElementById('welcomePage');
  const container = document.querySelector('.chat-container');
  const inputArea = document.querySelector('.input-area');
  if (welcome) {
    welcome.style.display = 'none';
    container.classList.add('has-messages');
    inputArea.classList.add('has-messages');
  }
}

function setLoading(flag) {
  isLoading = flag;
  document.getElementById('sendBtn').disabled = flag;
}

function showLoadingMessage() {
  const messagesDiv = document.getElementById('messages');
  loadingMessageId = 'loading-' + Date.now();

  const messageDiv = document.createElement('div');
  messageDiv.id = loadingMessageId;
  messageDiv.className = 'message assistant-message';

  const contentDiv = document.createElement('div');
  contentDiv.className = 'message-content';
  contentDiv.innerHTML = '<div class="loading-dots"><span></span><span></span><span></span></div>';

  messageDiv.appendChild(contentDiv);
  messagesDiv.appendChild(messageDiv);
  messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

function hideLoadingMessage() {
  if (loadingMessageId) {
    const loadingEl = document.getElementById(loadingMessageId);
    if (loadingEl) loadingEl.remove();
    loadingMessageId = null;
  }
}

function addMessage(role, content) {
  const messagesDiv = document.getElementById('messages');

  const messageDiv = document.createElement('div');
  messageDiv.className = `message ${role}-message`;

  const contentDiv = document.createElement('div');
  contentDiv.className = 'message-content';

  // 处理包含图片的内容
  if (content.includes('[ID:')) {
    contentDiv.innerHTML = formatContentWithImages(content);
  } else {
    contentDiv.textContent = content;
  }

  messageDiv.appendChild(contentDiv);
  messagesDiv.appendChild(messageDiv);
  messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

function formatContentWithImages(content) {
  // 将文本中的图片ID转换为实际图片
  return content.replace(/\[ID:(\d+)\]/g, (match, id) => {
    return `<br><img src="${CONFIG.ragflowAPI}/files/${id}" style="max-width: 100%; height: auto; margin: 8px 0; border-radius: 8px;" onerror="this.style.display='none'">`;
  });
}

async function queryRAGFlow(question) {
  if (!CONFIG.sessionId) {
    CONFIG.sessionId = await createSession();
  }

  const response = await fetch(`${CONFIG.ragflowAPI}/chats/${CONFIG.chatId}/completions`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json; charset=utf-8',
      'Authorization': `Bearer ${CONFIG.apiKey}`
    },
    body: JSON.stringify({
      question: question,
      session_id: CONFIG.sessionId,
      stream: false
    })
  });

  if (!response.ok) {
    throw new Error(`HTTP ${response.status}`);
  }

  const data = await response.json();
  if (data.code !== 0) {
    throw new Error(data.message || '未知错误');
  }

  return data.data?.answer || '未找到相关答案';
}

async function createSession() {
  const response = await fetch(`${CONFIG.ragflowAPI}/chats/${CONFIG.chatId}/sessions`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json; charset=utf-8',
      'Authorization': `Bearer ${CONFIG.apiKey}`
    },
    body: JSON.stringify({
      name: 'Web_' + Date.now()
    })
  });

  if (!response.ok) {
    throw new Error(`HTTP ${response.status}`);
  }

  const data = await response.json();
  if (data.code !== 0) {
    throw new Error(data.message || '创建会话失败');
  }

  return data.data.id;
}

function askQuestion(q) {
  document.getElementById('questionInput').value = q;
  sendQuestion();
}