"""
Gemini AI Chatbot - Main Application Runner.
Initializes and serves the modular Flask web application.
"""

from chatbot import create_app
from config import Config

# Create application instance using factory
app = create_app()

if __name__ == "__main__":
    api_key_status = "Configured (Ready)" if Config.is_api_key_valid() else "MISSING / UNCONFIGURED (.env)"
    masked_key = Config.get_masked_api_key()
    
    print("\n" + "=" * 68)
    print(" 🤖 GEMINI AI CHATBOT SERVER STARTING")
    print("=" * 68)
    print(f" 🌟 Primary Model       : {Config.GEMINI_MODEL}")
    print(f" 🔄 Fallback Cascade    : {', '.join(Config.GEMINI_FALLBACK_MODELS)}")
    print(f" 🔑 API Key Status      : {api_key_status} [{masked_key}]")
    print(f" 🌐 Web Interface URL   : http://{Config.HOST}:{Config.PORT}")
    print(f" 📡 REST API Endpoint   : http://{Config.HOST}:{Config.PORT}/api/chat")
    print(f" 🩺 Health Diagnostics  : http://{Config.HOST}:{Config.PORT}/api/health")
    print(f" ⚙️ Debug Mode          : {Config.DEBUG}")
    print("=" * 68 + "\n")

    app.run(
        host=Config.HOST,
        port=Config.PORT,
        debug=Config.DEBUG
    )
