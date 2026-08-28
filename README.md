# 🤖 Gemini AI Chatbot Web Application (Gemini 3.5 Flash)

A complete, production-grade, responsive AI chatbot web application built with **Python Flask**, **Google Gemini 3.5 Flash API**, **Conversation Memory**, and **Vanilla HTML5/CSS3/JavaScript**.

---

## 📁 Modular Project Architecture

```text
gemini-chatbot/
│
├── app.py                      # Main entry point & server runner
├── config.py                   # Centralized application & Gemini configuration
├── requirements.txt            # Python dependencies
├── .env                        # Active environment variables (API Key, Models)
├── .env.example                # Example environment template
├── .gitignore                  # Git excluded files
├── README.md                   # Complete architectural & operational guide
│
├── chatbot/                    # Core Python application package
│   ├── __init__.py             # Flask application factory (create_app)
│   │
│   ├── models/                 # Data structures & schemas
│   │   ├── __init__.py
│   │   └── chat.py             # ChatMessage, ChatSession, ChatRequest, ChatResponse
│   │
│   ├── services/               # Core business logic & external integrations
│   │   ├── __init__.py
│   │   ├── gemini_service.py   # Gemini API client, model cascade, retries, safety filters
│   │   ├── conversation_service.py # Multi-turn memory, session management, context trimming
│   │   └── nlp_service.py      # NLP processing, intent detection, token estimation
│   │
│   ├── routes/                 # Modular Flask Blueprints
│   │   ├── __init__.py
│   │   ├── api_routes.py       # REST API endpoints (/api/chat, /api/health, /api/models, /api/conversations)
│   │   └── web_routes.py       # Web UI routes (/)
│   │
│   └── utils/                  # Reusable utilities & middleware
│       ├── __init__.py
│       ├── logger.py           # Structured colorized logging
│       ├── validators.py       # Input validation & sanitization
│       ├── error_handlers.py   # Centralized JSON error handling (400, 404, 429, 500)
│       └── security.py         # CORS, prompt sanitization, security headers
│
├── static/                     # Frontend static assets
│   ├── css/
│   │   └── style.css           # Modern glassmorphism stylesheet (dark/light, responsive)
│   ├── js/
│   │   └── script.js           # Real-time messaging, session memory, Markdown rendering
│   ├── style.css               # Backward compatibility alias
│   └── script.js               # Backward compatibility alias
│
├── templates/                  # Jinja2 HTML templates
│   └── index.html              # Responsive HTML5 chat UI
│
└── tests/                      # Automated test suite
    ├── __init__.py
    ├── test_config.py          # Configuration & environment tests
    ├── test_gemini_service.py  # Gemini API & fallback cascade tests
    ├── test_nlp_service.py     # Intent detection & NLP tests
    ├── test_conversation.py    # Multi-turn memory tests
    ├── test_api_routes.py      # API endpoints & validation tests
    └── run_tests.py            # Master test runner script
```

---

## 🚀 Setup & Installation Guide

### Step 1: Create a Google Gemini API Key

1. Visit [Google AI Studio](https://aistudio.google.com/).
2. Sign in with your Google account.
3. Click **"Get API key"** ➔ **"Create API key"**.
4. Copy your API key.

---

### Step 2: Configure Environment Variables

Open the `.env` file (or copy `.env.example` to `.env`) and set your API key:

```env
# Google Gemini API Key
GEMINI_API_KEY=AIzaSy...your_actual_api_key_here

# Primary Gemini LLM Model (Default: gemini-3.5-flash)
GEMINI_MODEL=gemini-3.5-flash

# Fallback Models Cascade (Tried in order if primary fails)
GEMINI_FALLBACK_MODELS=gemini-2.5-flash,gemini-2.0-flash,gemini-1.5-flash,gemini-1.5-pro

# Model Hyperparameters
GEMINI_TEMPERATURE=0.7
GEMINI_MAX_OUTPUT_TOKENS=4096

# Memory & Server Settings
MAX_HISTORY_MESSAGES=20
MAX_INPUT_LENGTH=4000
FLASK_HOST=127.0.0.1
FLASK_PORT=5000
FLASK_DEBUG=True
```

---

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Step 4: Run the Automated Test Suite

Verify all services, memory, NLP, and routes:

```bash
python tests/run_tests.py
```

---

### Step 5: Start the Flask Application

Run `app.py`:

```bash
python app.py
```

Then open your browser and navigate to:
👉 **[http://127.0.0.1:5000](http://127.0.0.1:5000)**

---

## ✨ Key Features & Capabilities

- ⚡ **Gemini 3.5 Flash Primary Model**: Next-generation ultra-fast responses with low latency and high accuracy.
- 🔄 **Automatic Fallback Cascade**: If the primary model encounters rate limits or errors, it cascades seamlessly (`gemini-3.5-flash` ➔ `gemini-2.5-flash` ➔ `gemini-2.0-flash` ➔ `gemini-1.5-flash`).
- 🧠 **Multi-Turn Conversation Memory**: Retains conversation turns with context window budgeting.
- 🔍 **Intent Detection & NLP Pipeline**: Identifies queries (e.g. `#coding`, `#explanation`, `#troubleshooting`, `#greeting`).
- 🌙 **Dark & Light Mode**: Glassmorphic theme toggle with local persistence.
- 📜 **Markdown & Code Highlighting**: Formatted code containers with one-click **Copy Code** button.
- 💾 **Multi-Session History**: Create new chats (`Ctrl+Shift+O`), switch between chats, delete chats, search conversation history (`Ctrl+K`).
- 📥 **Export Conversations**: One-click download of conversations in Markdown format.
- 📱 **Mobile Responsive**: Smooth sliding drawer navigation with backdrop overlay.
- ⌨️ **Power User Shortcuts**:
  - `Enter`: Send message
  - `Shift+Enter`: Multi-line break
  - `Ctrl+Shift+O`: Start new chat
  - `Ctrl+K`: Focus search bar
  - `Escape`: Close modals

---

## 📡 REST API Reference

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/chat` | Main completion endpoint (`message`, `session_id`, `model`, `history`) |
| `POST` | `/chat` | Legacy alias for `/api/chat` |
| `GET` | `/api/health` | Health & model diagnostics |
| `GET` | `/api/models` | List of supported models & fallback cascade |
| `GET` | `/api/conversations` | List active sessions |
| `GET` | `/api/conversations/<id>` | Retrieve session details |
| `DELETE`| `/api/conversations/<id>` | Delete a session |
| `POST` | `/api/clear` | Clear messages in a session |
| `GET` | `/api/config` | Public frontend configuration |

---

## 🛡️ License

MIT License. Built for performance, modularity, and scalability.
