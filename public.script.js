const form = document.getElementById('prompt-form');
const promptInput = document.getElementById('prompt-input');
const chatLog = document.getElementById('chat-log');
const previewContainer = document.getElementById('preview-container');

let chatHistory = [];

form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const prompt = promptInput.value.trim();
    if (!prompt) return;

    promptInput.value = '';
    
    // Add user message to history and display it
    chatHistory.push({ role: "user", parts: [{ text: prompt }] });
    appendMessage('user', prompt);

    // Display a thinking message
    const thinkingMessage = appendMessage('bot', 'Thinking...');

    try {
        const res = await fetch('/generate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ history: chatHistory }),
        });

        const data = await res.json();
        
        // Add bot response to history
        chatHistory.push({ role: "model", parts: [{ text: data.text || data.html }] });

        if (data.html) {
            thinkingMessage.innerHTML = "Here is the website preview:";
            const iframe = document.createElement('iframe');
            iframe.srcdoc = data.html;
            previewContainer.innerHTML = ''; // Clear previous preview
            previewContainer.appendChild(iframe);
            speak("I have created a preview of the website for you.");
        } else {
            thinkingMessage.innerText = data.text;
            speak(data.text);
        }

    } catch (error) {
        thinkingMessage.innerText = 'Error: ' + error.message;
    }
});

function appendMessage(sender, text) {
    const messageDiv = document.createElement('div');
    messageDiv.classList.add('message', `${sender}-message`);
    messageDiv.innerText = text;
    chatLog.appendChild(messageDiv);
    chatLog.scrollTop = chatLog.scrollHeight; // Auto-scroll to the bottom
    return messageDiv; // Return the element to update it later (for 'Thinking...')
}

function speak(text) {
    if ('speechSynthesis' in window) {
        const utterance = new SpeechSynthesisUtterance(text);
        speechSynthesis.speak(utterance);
    } else {
        console.log('Text-to-speech not supported in this browser.');
    }
}
