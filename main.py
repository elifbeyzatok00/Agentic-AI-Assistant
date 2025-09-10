from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import openai
import os
from dotenv import load_dotenv
import logging

# .env dosyasını yükle
load_dotenv()

# Logging ayarları
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Agentic AI Assistant", version="1.0.0")

# OpenAI API key'ini ayarla
openai.api_key = os.getenv("OPENAI_API_KEY")

if not openai.api_key:
    logger.warning("OPENAI_API_KEY environment variable not set!")

# Static dosyalar için mount (opsiyonel - şu an kullanmıyoruz)
# app.mount("/static", StaticFiles(directory="static"), name="static")

class ChatMessage(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str
    error: str = None

# Ana sayfa
@app.get("/", response_class=HTMLResponse)
async def read_root():
    html_content = """
    <!DOCTYPE html>
    <html lang="tr">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Agentic AI Assistant</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
            }
            
            .container {
                background: rgba(255, 255, 255, 0.95);
                backdrop-filter: blur(10px);
                border-radius: 20px;
                box-shadow: 0 20px 40px rgba(0,0,0,0.1);
                padding: 2rem;
                width: 90%;
                max-width: 800px;
                min-height: 600px;
            }
            
            .header {
                text-align: center;
                margin-bottom: 2rem;
            }
            
            .header h1 {
                color: #333;
                font-size: 2.5rem;
                margin-bottom: 0.5rem;
            }
            
            .header p {
                color: #666;
                font-size: 1.1rem;
            }
            
            .chat-container {
                height: 400px;
                overflow-y: auto;
                border: 1px solid #ddd;
                border-radius: 15px;
                padding: 1rem;
                margin-bottom: 1rem;
                background: #f8f9fa;
            }
            
            .message {
                margin-bottom: 1rem;
                padding: 0.8rem;
                border-radius: 10px;
                max-width: 80%;
            }
            
            .user-message {
                background: #007bff;
                color: white;
                margin-left: auto;
                text-align: right;
            }
            
            .ai-message {
                background: #e9ecef;
                color: #333;
                margin-right: auto;
            }
            
            .input-container {
                display: flex;
                gap: 1rem;
            }
            
            .input-field {
                flex: 1;
                padding: 1rem;
                border: 2px solid #ddd;
                border-radius: 25px;
                font-size: 1rem;
                outline: none;
                transition: border-color 0.3s;
            }
            
            .input-field:focus {
                border-color: #007bff;
            }
            
            .send-button {
                padding: 1rem 2rem;
                background: #007bff;
                color: white;
                border: none;
                border-radius: 25px;
                font-size: 1rem;
                cursor: pointer;
                transition: background-color 0.3s;
            }
            
            .send-button:hover {
                background: #0056b3;
            }
            
            .send-button:disabled {
                background: #6c757d;
                cursor: not-allowed;
            }
            
            .loading {
                display: none;
                text-align: center;
                color: #666;
                font-style: italic;
            }
            
            .error {
                color: #dc3545;
                background: #f8d7da;
                border: 1px solid #f5c6cb;
                padding: 0.8rem;
                border-radius: 10px;
                margin-bottom: 1rem;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🤖 Agentic AI Assistant</h1>
                <p>GPT-4 destekli akıllı asistanınız</p>
            </div>
            
            <div class="chat-container" id="chatContainer">
                <div class="message ai-message">
                    Merhaba! Ben sizin AI asistanınızım. Size nasıl yardımcı olabilirim?
                </div>
            </div>
            
            <div class="loading" id="loading">AI düşünüyor...</div>
            
            <div class="input-container">
                <input type="text" class="input-field" id="messageInput" placeholder="Mesajınızı buraya yazın..." />
                <button class="send-button" id="sendButton" onclick="sendMessage()">Gönder</button>
            </div>
        </div>

        <script>
            const chatContainer = document.getElementById('chatContainer');
            const messageInput = document.getElementById('messageInput');
            const sendButton = document.getElementById('sendButton');
            const loading = document.getElementById('loading');

            // Enter tuşu ile mesaj gönderme
            messageInput.addEventListener('keypress', function(e) {
                if (e.key === 'Enter') {
                    sendMessage();
                }
            });

            async function sendMessage() {
                const message = messageInput.value.trim();
                if (!message) return;

                // Kullanıcı mesajını ekle
                addMessage(message, 'user');
                messageInput.value = '';
                
                // UI'yi güncelle
                sendButton.disabled = true;
                loading.style.display = 'block';

                try {
                    const response = await fetch('/chat', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                        },
                        body: JSON.stringify({ message: message })
                    });

                    const data = await response.json();
                    
                    if (data.error) {
                        addError(data.error);
                    } else {
                        addMessage(data.response, 'ai');
                    }
                } catch (error) {
                    addError('Bağlantı hatası: ' + error.message);
                } finally {
                    sendButton.disabled = false;
                    loading.style.display = 'none';
                }
            }

            function addMessage(text, type) {
                const messageDiv = document.createElement('div');
                messageDiv.className = `message ${type}-message`;
                messageDiv.textContent = text;
                chatContainer.appendChild(messageDiv);
                chatContainer.scrollTop = chatContainer.scrollHeight;
            }

            function addError(errorText) {
                const errorDiv = document.createElement('div');
                errorDiv.className = 'error';
                errorDiv.textContent = errorText;
                chatContainer.appendChild(errorDiv);
                chatContainer.scrollTop = chatContainer.scrollHeight;
            }
        </script>
    </body>
    </html>
    """
    return html_content

# Chat endpoint
@app.post("/chat", response_model=ChatResponse)
async def chat(message: ChatMessage):
    try:
        if not openai.api_key:
            raise HTTPException(status_code=500, detail="OpenAI API key not configured")
        
        # OpenAI GPT-4 ile konuşma
        client = openai.OpenAI(api_key=openai.api_key)
        
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {
                    "role": "system", 
                    "content": "Sen yardımsever bir AI asistanısın. Türkçe yanıt ver ve kullanıcıya her konuda yardımcı olmaya çalış."
                },
                {"role": "user", "content": message.message}
            ],
            max_tokens=1000,
            temperature=0.7
        )
        
        ai_response = response.choices[0].message.content
        logger.info(f"User: {message.message[:50]}... | AI: {ai_response[:50]}...")
        
        return ChatResponse(response=ai_response)
        
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        return ChatResponse(response="", error=f"Üzgünüm, bir hata oluştu: {str(e)}")

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "Agentic AI service is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
