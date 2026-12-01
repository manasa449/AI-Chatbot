
# 🤖 AI Chatbot Using Groq API

An interactive AI-powered chatbot built using Python, Streamlit, and Groq API. Powered by the GPT-OSS-120B language model, it provides real-time conversational responses through a simple and user-friendly interface.

## ✨ Features

- Real-time AI response generation
- Live response streaming
- Customizable system prompts
- Adjustable temperature and maximum tokens
- Conversation history management
- Reset conversation functionality
- Secure API key management using environment variables

## 🛠️ Tech Stack

- Python
- Streamlit
- Groq API
- GPT-OSS-120B
- OpenAI Python SDK
- Python-dotenv

## ⚙️ How It Works

1. The user enters a message through the Streamlit interface.
2. The message and conversation history are sent to the Groq API.
3. The GPT-OSS-120B model processes the input and generates a response.
4. The response is streamed in real time and displayed in the chat interface.
5. Conversation history is maintained using Streamlit session state.

## 🚀 Installation and Setup

### 1. Install the required dependencies

```bash
pip install streamlit openai python-dotenv
```

### 2. Configure the API key

Obtain an API key from https://console.groq.com/

Create a `.env` file in the project directory and add:

```env
GROQ_API_KEY=your_api_key_here
```

### 3. Run the application

```bash
streamlit run app.py
```

## 🔮 Future Enhancements

- Multiple AI model selection
- Chat history storage
- Voice-based interaction
- Document upload and analysis
- AI safety guardrails

## 📚 Learning Outcomes

- Large Language Model (LLM) integration
- API integration and response streaming
- Prompt engineering
- Session state management
- AI application development using Streamlit


## 📸 Project Screenshots

### Chatbot Interface

![Chatbot Interface](Screenshot%202026-12-01%20202917.png)

### AI Response Generation

![AI Response](Screenshot%202026-12-01%20203003.png)

![AI Response](Screenshot%202026-12-01%20203038.png)

