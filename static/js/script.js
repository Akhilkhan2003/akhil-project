document.addEventListener('DOMContentLoaded', () => {
    // --- Elements ---
    const themeToggle = document.getElementById('theme-toggle');
    const body = document.body;
    const dropArea = document.getElementById('drop-area');
    const fileElem = document.getElementById('fileElem');
    const fileInfo = document.getElementById('file-info');
    const loader = document.getElementById('loader');
    const resultContainer = document.getElementById('result-container');
    const originalImg = document.getElementById('original-img');
    const processedImg = document.getElementById('processed-img');
    const verdictBadge = document.getElementById('verdict-badge');
    const confidenceText = document.getElementById('confidence-text');
    const confidenceFill = document.getElementById('confidence-fill');
    const resetBtn = document.getElementById('reset-btn');

    // --- Chatbot Elements ---
    const chatToggle = document.getElementById('chat-toggle');
    const chatWindow = document.getElementById('chat-window');
    const closeChat = document.getElementById('close-chat');
    const chatInput = document.getElementById('chat-input');
    const sendBtn = document.getElementById('send-btn');
    const chatBody = document.getElementById('chat-body');

    // --- Theme Toggle ---
    themeToggle.addEventListener('click', () => {
        body.classList.toggle('dark-mode');
        const isDark = body.classList.contains('dark-mode');
        themeToggle.innerHTML = isDark ? '<i class="fa-solid fa-sun"></i>' : '<i class="fa-solid fa-moon"></i>';
    });

    // --- Drag and Drop ---
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        dropArea.addEventListener(eventName, preventDefaults, false);
    });

    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }

    ['dragenter', 'dragover'].forEach(eventName => {
        dropArea.addEventListener(eventName, () => dropArea.classList.add('dragover'), false);
    });

    ['dragleave', 'drop'].forEach(eventName => {
        dropArea.addEventListener(eventName, () => dropArea.classList.remove('dragover'), false);
    });

    dropArea.addEventListener('drop', handleDrop, false);

    function handleDrop(e) {
        const dt = e.dataTransfer;
        const files = dt.files;
        handleFiles(files);
    }

    fileElem.addEventListener('change', function() {
        handleFiles(this.files);
    });

    function handleFiles(files) {
        if (files.length > 0) {
            uploadFile(files[0]);
        }
    }

    // --- API Upload ---
    function uploadFile(file) {
        const formData = new FormData();
        formData.append('file', file);

        // UI Updates
        fileInfo.textContent = `Selected: ${file.name}`;
        loader.classList.remove('hidden');
        resultContainer.classList.add('hidden');

        fetch('/upload', {
            method: 'POST',
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            loader.classList.add('hidden');
            if (data.error) {
                showError(data.error);
            } else {
                showResults(data);
            }
        })
        .catch(error => {
            loader.classList.add('hidden');
            showError("Server error. Please try again.");
            console.error(error);
        });
    }

    function showResults(data) {
        resultContainer.classList.remove('hidden');
        dropArea.classList.add('hidden');

        originalImg.src = data.original_image_url;
        processedImg.src = data.processed_image_url;
        
        verdictBadge.textContent = data.result;
        verdictBadge.className = 'badge ' + (data.result === 'Real' ? 'real' : 'fake');
        
        confidenceText.textContent = `${data.confidence}%`;
        confidenceFill.style.width = `${data.confidence}%`;
        confidenceFill.style.backgroundColor = data.result === 'Real' ? '#10b981' : '#ef4444';
    }

    function showError(msg) {
        alert(msg);
    }

    resetBtn.addEventListener('click', () => {
        resultContainer.classList.add('hidden');
        dropArea.classList.remove('hidden');
        fileInfo.textContent = '';
        fileElem.value = '';
    });

    // --- Chatbot Logic ---
    chatToggle.addEventListener('click', () => chatWindow.classList.toggle('hidden'));
    closeChat.addEventListener('click', () => chatWindow.classList.add('hidden'));

    function addMessage(text, isUser) {
        const msgDiv = document.createElement('div');
        msgDiv.className = `msg ${isUser ? 'user-msg' : 'bot-msg'}`;
        msgDiv.textContent = text;
        chatBody.appendChild(msgDiv);
        chatBody.scrollTop = chatBody.scrollHeight;
    }

    function handleChat() {
        const text = chatInput.value.trim();
        if (!text) return;

        addMessage(text, true);
        chatInput.value = '';

        fetch('/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: text })
        })
        .then(res => res.json())
        .then(data => {
            setTimeout(() => addMessage(data.response, false), 500);
        });
    }

    sendBtn.addEventListener('click', handleChat);
    chatInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') handleChat();
    });
});
