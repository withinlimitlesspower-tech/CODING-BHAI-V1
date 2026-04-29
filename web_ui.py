HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🚀 CodeBhai - AI Coding Assistant</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-primary: #0a0a0f;
            --bg-secondary: #12121a;
            --bg-tertiary: #1a1a2e;
            --sidebar-bg: #0d0d1a;
            --accent-primary: #ff6b35;
            --accent-secondary: #7c3aed;
            --accent-gradient: linear-gradient(135deg, #ff6b35, #7c3aed);
            --text-primary: #e2e8f0;
            --text-secondary: #94a3b8;
            --border-color: #1e293b;
            --success: #10b981;
            --danger: #ef4444;
            --warning: #f59e0b;
            --user-bubble: linear-gradient(135deg, #1e293b, #0f172a);
            --bot-bubble: linear-gradient(135deg, #162032, #0a1628);
            --code-bg: #0a0e14;
            --hover: rgba(124, 58, 237, 0.1);
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Inter', system-ui, -apple-system, sans-serif;
            background: var(--bg-primary);
            color: var(--text-primary);
            height: 100vh;
            display: flex;
            overflow: hidden;
        }

        /* SIDEBAR STYLES */
        .sidebar {
            width: 320px;
            min-width: 320px;
            background: var(--sidebar-bg);
            border-right: 1px solid var(--border-color);
            display: flex;
            flex-direction: column;
            height: 100vh;
        }

        .sidebar-header {
            padding: 20px;
            border-bottom: 1px solid var(--border-color);
        }

        .brand {
            font-size: 28px;
            font-weight: 800;
            background: var(--accent-gradient);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 5px;
        }

        .brand-subtitle {
            font-size: 12px;
            color: var(--text-secondary);
            margin-bottom: 15px;
        }

        .btn {
            padding: 12px 20px;
            border: none;
            border-radius: 10px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            display: flex;
            align-items: center;
            gap: 10px;
            font-size: 14px;
            font-family: 'Inter', sans-serif;
        }

        .btn-primary {
            background: var(--accent-gradient);
            color: white;
            width: 100%;
            justify-content: center;
        }

        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 25px rgba(124, 58, 237, 0.3);
        }

        .btn-icon {
            background: transparent;
            border: 1px solid var(--border-color);
            color: var(--text-primary);
            padding: 10px;
            border-radius: 8px;
        }

        .btn-icon:hover {
            background: var(--hover);
        }

        .sidebar-content {
            flex: 1;
            overflow-y: auto;
            padding: 10px;
        }

        .section-title {
            font-size: 11px;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            color: var(--text-secondary);
            padding: 15px 10px 10px;
            font-weight: 700;
        }

        .chat-item {
            padding: 12px;
            border-radius: 10px;
            cursor: pointer;
            margin-bottom: 4px;
            transition: all 0.2s;
            border: 1px solid transparent;
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 10px;
        }

        .chat-item:hover {
            background: var(--hover);
            border-color: var(--accent-secondary);
        }

        .chat-item.active {
            background: var(--hover);
            border-color: var(--accent-secondary);
            box-shadow: 0 0 15px rgba(124, 58, 237, 0.1);
        }

        .chat-item-icon {
            font-size: 18px;
            flex-shrink: 0;
        }

        .chat-item-content {
            flex: 1;
            min-width: 0;
        }

        .chat-item-preview {
            font-size: 13px;
            color: var(--text-primary);
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
            font-weight: 500;
        }

        .chat-item-meta {
            font-size: 11px;
            color: var(--text-secondary);
            margin-top: 2px;
        }

        .chat-item-delete {
            opacity: 0;
            transition: opacity 0.2s;
            padding: 5px;
            border-radius: 5px;
            cursor: pointer;
            flex-shrink: 0;
        }

        .chat-item:hover .chat-item-delete {
            opacity: 1;
        }

        .chat-item-delete:hover {
            background: rgba(239, 68, 68, 0.2);
            color: var(--danger);
        }

        .project-item {
            padding: 12px;
            border-radius: 10px;
            background: var(--bg-tertiary);
            margin-bottom: 6px;
            display: flex;
            align-items: center;
            gap: 10px;
            cursor: pointer;
            transition: all 0.2s;
            border: 1px solid transparent;
        }

        .project-item:hover {
            border-color: var(--accent-primary);
            transform: translateX(5px);
        }

        .sidebar-footer {
            padding: 15px;
            border-top: 1px solid var(--border-color);
            font-size: 12px;
            color: var(--text-secondary);
            text-align: center;
        }

        .model-info {
            display: flex;
            align-items: center;
            gap: 8px;
            padding: 10px;
            background: var(--bg-tertiary);
            border-radius: 8px;
            margin-top: 10px;
        }

        .model-badge {
            background: var(--accent-gradient);
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 11px;
            font-weight: 700;
            color: white;
        }

        /* MAIN CONTENT */
        .main-content {
            flex: 1;
            display: flex;
            flex-direction: column;
            height: 100vh;
            min-width: 0;
        }

        .chat-header {
            padding: 15px 25px;
            border-bottom: 1px solid var(--border-color);
            display: flex;
            justify-content: space-between;
            align-items: center;
            background: var(--bg-secondary);
        }

        .chat-header-left {
            display: flex;
            align-items: center;
            gap: 15px;
        }

        .chat-title {
            font-size: 18px;
            font-weight: 700;
        }

        .chat-header-actions {
            display: flex;
            gap: 10px;
        }

        .chat-messages {
            flex: 1;
            overflow-y: auto;
            padding: 30px;
            display: flex;
            flex-direction: column;
            gap: 20px;
        }

        .message {
            display: flex;
            gap: 15px;
            animation: slideIn 0.3s ease;
            max-width: 85%;
        }

        .user-message {
            align-self: flex-end;
            flex-direction: row-reverse;
        }

        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .avatar {
            width: 40px;
            height: 40px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 800;
            font-size: 16px;
            flex-shrink: 0;
        }

        .bot-avatar {
            background: var(--accent-gradient);
            color: white;
        }

        .user-avatar {
            background: var(--accent-primary);
            color: white;
        }

        .message-content {
            background: var(--bot-bubble);
            padding: 15px 20px;
            border-radius: 15px;
            line-height: 1.7;
            border: 1px solid var(--border-color);
            white-space: pre-wrap;
            word-wrap: break-word;
            font-size: 14px;
        }

        .user-message .message-content {
            background: var(--user-bubble);
            border-color: var(--accent-primary);
        }

        .message-content pre {
            background: var(--code-bg);
            padding: 15px;
            border-radius: 10px;
            overflow-x: auto;
            margin: 10px 0;
            border: 1px solid var(--border-color);
            font-family: 'Courier New', monospace;
            font-size: 13px;
        }

        .message-content code {
            background: var(--code-bg);
            padding: 2px 8px;
            border-radius: 5px;
            font-family: 'Courier New', monospace;
            font-size: 13px;
        }

        .file-section {
            background: var(--bg-tertiary);
            border-left: 3px solid var(--accent-secondary);
            padding: 15px;
            margin-top: 10px;
            border-radius: 0 10px 10px 0;
        }

        .chat-input-area {
            padding: 20px 30px;
            border-top: 1px solid var(--border-color);
            background: var(--bg-secondary);
        }

        .input-wrapper {
            display: flex;
            gap: 15px;
            align-items: flex-end;
            background: var(--bg-primary);
            border-radius: 15px;
            padding: 10px 15px;
            border: 1px solid var(--border-color);
        }

        .chat-input {
            flex: 1;
            background: transparent;
            border: none;
            color: var(--text-primary);
            padding: 10px;
            resize: none;
            font-family: 'Inter', sans-serif;
            font-size: 14px;
            outline: none;
            max-height: 150px;
        }

        .chat-input::placeholder {
            color: var(--text-secondary);
        }

        .action-buttons {
            display: flex;
            gap: 10px;
            align-items: flex-end;
        }

        .toggle-sidebar {
            display: none;
        }

        @media (max-width: 768px) {
            .sidebar {
                position: fixed;
                left: -320px;
                z-index: 1000;
                transition: left 0.3s ease;
            }
            .sidebar.open {
                left: 0;
            }
            .toggle-sidebar {
                display: block;
            }
        }
    </style>
</head>
<body>
    <!-- SIDEBAR -->
    <div class="sidebar" id="sidebar">
        <div class="sidebar-header">
            <div class="brand">🚀 CodeBhai</div>
            <div class="brand-subtitle">AI Coding Assistant</div>
            <button class="btn btn-primary" onclick="newChat()">
                <span>➕</span> New Chat
            </button>
        </div>
        
        <div class="sidebar-content">
            <div class="section-title">💬 Chat History</div>
            <div id="chat-history-list"></div>
            
            <div class="section-title">📁 Projects</div>
            <div id="projects-list"></div>
            
            <div class="model-info">
                <span>🧠</span>
                <span style="flex:1;">DeepSeek V4</span>
                <span class="model-badge">Latest</span>
            </div>
        </div>
        
        <div class="sidebar-footer">
            Built with ❤️ for Developers
        </div>
    </div>

    <!-- MAIN CONTENT -->
    <div class="main-content">
        <div class="chat-header">
            <div class="chat-header-left">
                <button class="btn-icon toggle-sidebar" onclick="toggleSidebar()">☰</button>
                <div class="chat-title" id="current-chat-title">CodeBhai Chat</div>
            </div>
            <div class="chat-header-actions">
                <button class="btn btn-icon" onclick="pushToGitHub()" id="github-btn" title="Push to GitHub">
                    📤
                </button>
                <button class="btn btn-icon" onclick="clearCurrentChat()" title="Clear Chat">
                    🗑️
                </button>
            </div>
        </div>
        
        <div class="chat-messages" id="chat-messages">
            <div class="message bot-message">
                <div class="avatar bot-avatar">CB</div>
                <div class="message-content">
                    👋 Hello! I'm <strong>CodeBhai</strong>, your AI coding assistant powered by <strong>DeepSeek V4</strong>.<br><br>
                    🚀 I can help you with:<br>
                    • Building complete applications<br>
                    • Writing production-ready code<br>
                    • Creating full project structures<br>
                    • Pushing code to GitHub<br>
                    • Learning programming concepts<br><br>
                    Just tell me what you want to build! 💻
                </div>
            </div>
        </div>
        
        <div class="chat-input-area">
            <div class="input-wrapper">
                <textarea 
                    class="chat-input" 
                    id="chat-input" 
                    rows="1" 
                    placeholder="Message CodeBhai... (e.g., 'Create a FastAPI app with authentication')"
                    onkeydown="handleKeyPress(event)"
                ></textarea>
                <div class="action-buttons">
                    <input 
                        type="text" 
                        id="repo-name" 
                        placeholder="Repo name" 
                        style="display:none; padding:10px; border-radius:10px; border:1px solid var(--border-color); background:var(--bg-primary); color:var(--text-primary); width:150px; font-family:'Inter',sans-serif;"
                    />
                    <button class="btn btn-primary" onclick="sendMessage()" id="send-btn">
                        Send 🚀
                    </button>
                </div>
            </div>
        </div>
    </div>

    <script>
        let currentChatId = 'default';
        let lastResponseHasFiles = false;
        
        // Initialize
        window.onload = function() {
            loadChatHistory();
            loadProjects();
            autoResizeInput();
        };
        
        function toggleSidebar() {
            document.getElementById('sidebar').classList.toggle('open');
        }
        
        function newChat() {
            currentChatId = 'chat_' + Date.now();
            document.getElementById('chat-messages').innerHTML = '';
            document.getElementById('current-chat-title').textContent = 'New Chat';
            document.getElementById('github-btn').style.display = 'none';
            document.getElementById('repo-name').style.display = 'none';
            addWelcomeMessage();
            loadChatHistory();
        }
        
        function addWelcomeMessage() {
            const welcomeMsg = {
                role: 'assistant',
                content: '👋 New chat started! What would you like to build today?'
            };
            displayMessage(welcomeMsg, 'bot');
        }
        
        function loadChatHistory() {
            fetch('/api/chats')
                .then(res => res.json())
                .then(data => {
                    const historyList = document.getElementById('chat-history-list');
                    historyList.innerHTML = '';
                    data.chats.forEach(chat => {
                        const chatItem = document.createElement('div');
                        chatItem.className = 'chat-item' + (chat.id === currentChatId ? ' active' : '');
                        chatItem.innerHTML = `
                            <span class="chat-item-icon">💬</span>
                            <div class="chat-item-content">
                                <div class="chat-item-preview">${chat.preview}</div>
                                <div class="chat-item-meta">${chat.message_count} messages</div>
                            </div>
                            <span class="chat-item-delete" onclick="deleteChat('${chat.id}')">✕</span>
                        `;
                        chatItem.onclick = (e) => {
                            if (!e.target.classList.contains('chat-item-delete')) {
                                switchChat(chat.id);
                            }
                        };
                        historyList.appendChild(chatItem);
                    });
                });
        }
        
        function loadProjects() {
            fetch('/api/projects')
                .then(res => res.json())
                .then(data => {
                    const projectsList = document.getElementById('projects-list');
                    projectsList.innerHTML = '';
                    data.projects.forEach(project => {
                        const projectItem = document.createElement('div');
                        projectItem.className = 'project-item';
                        projectItem.innerHTML = `
                            <span>📁</span>
                            <div style="flex:1;">
                                <div style="font-weight:600;font-size:14px;">${project.name}</div>
                                <div style="font-size:11px;color:var(--text-secondary);">${project.file_count} files</div>
                            </div>
                            ${project.repo_url ? 
                                `<a href="${project.repo_url}" target="_blank" style="color:var(--accent-secondary);">🔗</a>` : 
                                ''}
                        `;
                        projectsList.appendChild(projectItem);
                    });
                });
        }
        
        function switchChat(chatId) {
            currentChatId = chatId;
            document.getElementById('current-chat-title').textContent = 'Chat: ' + chatId;
            
            fetch(`/api/chats/${chatId}/messages`)
                .then(res => res.json())
                .then(data => {
                    const messagesContainer = document.getElementById('chat-messages');
                    messagesContainer.innerHTML = '';
                    data.messages.forEach(msg => {
                        displayMessage(msg, msg.role === 'user' ? 'user' : 'bot');
                    });
                });
            
            loadChatHistory();
        }
        
        function deleteChat(chatId) {
            if (confirm('Delete this chat?')) {
                fetch(`/api/chats/${chatId}`, { method: 'DELETE' })
                    .then(() => {
                        if (currentChatId === chatId) {
                            newChat();
                        }
                        loadChatHistory();
                    });
            }
        }
        
        function clearCurrentChat() {
            if (confirm('Clear all messages in this chat?')) {
                fetch(`/api/chats/${currentChatId}/clear`, { method: 'DELETE' })
                    .then(() => {
                        document.getElementById('chat-messages').innerHTML = '';
                        addWelcomeMessage();
                    });
            }
        }
        
        async function sendMessage() {
            const input = document.getElementById('chat-input');
            const message = input.value.trim();
            
            if (!message) return;
            
            // Display user message
            displayMessage({ role: 'user', content: message }, 'user');
            input.value = '';
            autoResizeInput();
            
            // Show typing indicator
            const typingId = showTypingIndicator();
            
            try {
                const response = await fetch('/api/chat', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        chat_id: currentChatId,
                        message: message
                    })
                });
                
                removeTypingIndicator(typingId);
                
                if (!response.ok) {
                    throw new Error(await response.text());
                }
                
                const data = await response.json();
                displayMessage({ role: 'assistant', content: data.response }, 'bot');
                
                // Check for project files
                if (data.has_files) {
                    document.getElementById('github-btn').style.display = 'block';
                    document.getElementById('repo-name').style.display = 'block';
                    lastResponseHasFiles = true;
                } else {
                    lastResponseHasFiles = false;
                }
                
                loadChatHistory();
                loadProjects();
                
            } catch (error) {
                removeTypingIndicator(typingId);
                displayMessage({
                    role: 'assistant',
                    content: '❌ Error: ' + error.message
                }, 'bot', true);
            }
        }
        
        function displayMessage(msg, type, isError = false) {
            const container = document.getElementById('chat-messages');
            const messageDiv = document.createElement('div');
            messageDiv.className = `message ${type}-message`;
            
            const avatar = document.createElement('div');
            avatar.className = `avatar ${type}-avatar`;
            avatar.textContent = type === 'user' ? 'U' : 'CB';
            
            const content = document.createElement('div');
            content.className = 'message-content';
            if (isError) content.style.color = 'var(--danger)';
            content.innerHTML = formatMessage(msg.content);
            
            messageDiv.appendChild(avatar);
            messageDiv.appendChild(content);
            container.appendChild(messageDiv);
            container.scrollTop = container.scrollHeight;
        }
        
        function formatMessage(text) {
            // Escape HTML
            text = text.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
            
            // Convert code blocks with language
            text = text.replace(/```(\w+)\n([\s\S]*?)```/g, '<pre><code class="language-$1">$2</code></pre>');
            
            // Convert inline code
            text = text.replace(/`([^`]+)`/g, '<code>$1</code>');
            
            // Convert bold
            text = text.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
            
            // Convert file sections
            text = text.replace(/###FILE: (.*?)###/g, '<div class="file-section">📄 <strong>$1</strong></div>');
            
            // Convert links
            text = text.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank" style="color:var(--accent-secondary);">$1</a>');
            
            // Convert line breaks
            text = text.replace(/\n/g, '<br>');
            
            return text;
        }
        
        function showTypingIndicator() {
            const id = 'typing-' + Date.now();
            const indicator = document.createElement('div');
            indicator.id = id;
            indicator.className = 'message bot-message';
            indicator.innerHTML = `
                <div class="avatar bot-avatar">CB</div>
                <div class="message-content">
                    <span style="display:inline-block;width:8px;height:8px;background:var(--text-secondary);border-radius:50%;animation:typing 1.4s infinite;"></span>
                    <span style="display:inline-block;width:8px;height:8px;background:var(--text-secondary);border-radius:50%;margin:0 4px;animation:typing 1.4s infinite 0.2s;"></span>
                    <span style="display:inline-block;width:8px;height:8px;background:var(--text-secondary);border-radius:50%;animation:typing 1.4s infinite 0.4s;"></span>
                </div>
            `;
            document.getElementById('chat-messages').appendChild(indicator);
            document.getElementById('chat-messages').scrollTop = document.getElementById('chat-messages').scrollHeight;
            return id;
        }
        
        function removeTypingIndicator(id) {
            const element = document.getElementById(id);
            if (element) element.remove();
        }
        
        async function pushToGitHub() {
            if (!lastResponseHasFiles) {
                alert('No project files detected in the last response!');
                return;
            }
            
            const repoName = document.getElementById('repo-name').value.trim() || 
                            prompt('Enter repository name:');
            
            if (!repoName) return;
            
            try {
                const response = await fetch('/api/push-to-github', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        chat_id: currentChatId,
                        repo_name: repoName
                    })
                });
                
                if (!response.ok) {
                    throw new Error(await response.text());
                }
                
                const data = await response.json();
                displayMessage({
                    role: 'assistant',
                    content: `✅ Repository created successfully!\n\n🔗 <a href="${data.repo_url}" target="_blank">${data.repo_url}</a>\n\n📄 ${data.files_pushed} files pushed to GitHub.`
                }, 'bot');
                
                document.getElementById('repo-name').value = '';
                loadProjects();
                
            } catch (error) {
                displayMessage({
                    role: 'assistant',
                    content: '❌ GitHub Error: ' + error.message
                }, 'bot', true);
            }
        }
        
        function handleKeyPress(event) {
            if (event.key === 'Enter' && !event.shiftKey) {
                event.preventDefault();
                sendMessage();
            }
        }
        
        function autoResizeInput() {
            const input = document.getElementById('chat-input');
            input.style.height = 'auto';
            input.style.height = Math.min(input.scrollHeight, 150) + 'px';
        }
        
        document.getElementById('chat-input').addEventListener('input', autoResizeInput);
    </script>
</body>
</html>
"""