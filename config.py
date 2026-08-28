"""
Application Configuration Module for Gemini AI Chatbot.
Handles environment variable loading, default values, model cascades,
token thresholds, and environment-specific settings.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Base configuration class with default and environment-driven parameters."""

    # Flask Core Settings
    SECRET_KEY = os.getenv("SECRET_KEY", "gemini-chatbot-secret-key-2026")
    DEBUG = os.getenv("FLASK_DEBUG", "False").lower() in ("true", "1", "t")
    HOST = os.getenv("FLASK_HOST", "127.0.0.1")
    PORT = int(os.getenv("FLASK_PORT", 5000))

    # Google Gemini API Settings
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
    
    # Primary Model: Default to gemini-3.5-flash
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash").strip()
    
    # Model Fallback Cascade: Tried in order if primary fails
    GEMINI_FALLBACK_MODELS = [
        model.strip()
        for model in os.getenv(
            "GEMINI_FALLBACK_MODELS",
            "gemini-2.5-flash,gemini-2.0-flash,gemini-1.5-flash,gemini-1.5-pro"
        ).split(",")
        if model.strip()
    ]

    # Model Generation Hyperparameters
    TEMPERATURE = float(os.getenv("GEMINI_TEMPERATURE", "0.7"))
    TOP_P = float(os.getenv("GEMINI_TOP_P", "0.95"))
    TOP_K = int(os.getenv("GEMINI_TOP_K", "40"))
    MAX_OUTPUT_TOKENS = int(os.getenv("GEMINI_MAX_OUTPUT_TOKENS", "4096"))
    
    # System Instructions for the AI Assistant
    SYSTEM_INSTRUCTION = os.getenv(
        "SYSTEM_INSTRUCTION",
        (
            "You are Any Help, an intelligent, friendly, and highly capable AI assistant powered by Google Gemini. "
            "Your responses should be clear, accurate, concise, and easy to understand. "
            "When providing code, always use Markdown code blocks with appropriate language tags, "
            "explain how the code works, and highlight best practices. "
            "If a user query is ambiguous, politely ask clarifying questions."
        )
    )

    # Conversation Memory & Token Budgeting
    MAX_HISTORY_MESSAGES = int(os.getenv("MAX_HISTORY_MESSAGES", "20"))
    MAX_INPUT_LENGTH = int(os.getenv("MAX_INPUT_LENGTH", "4000"))
    
    # Rate Limiting & Safety
    RATE_LIMIT_PER_MINUTE = int(os.getenv("RATE_LIMIT_PER_MINUTE", "30"))
    REQUEST_TIMEOUT_SECONDS = int(os.getenv("REQUEST_TIMEOUT_SECONDS", "30"))
    
    # Optional Mock Mode for offline development or testing without API quota
    ENABLE_MOCK_FALLBACK = os.getenv("ENABLE_MOCK_FALLBACK", "False").lower() in ("true", "1", "t")

    # CORS Settings
    CORS_ALLOWED_ORIGINS = os.getenv("CORS_ALLOWED_ORIGINS", "*").split(",")

    @classmethod
    def is_api_key_valid(cls) -> bool:
        """Check if a non-placeholder Gemini API key is configured."""
        if not cls.GEMINI_API_KEY:
            return False
        placeholder_values = {
            "your_api_key_here",
            "your_gemini_api_key_here",
            "enter_your_gemini_api_key_here",
            "none",
            "null",
            ""
        }
        return cls.GEMINI_API_KEY.lower() not in placeholder_values

    @classmethod
    def get_masked_api_key(cls) -> str:
        """Return a masked representation of the API key for safe logging."""
        if not cls.is_api_key_valid():
            return "NOT CONFIGURED"
        key = cls.GEMINI_API_KEY
        if len(key) <= 8:
            return "****"
        return f"{key[:4]}...{key[-4:]}"


class DevelopmentConfig(Config):
    """Development environment configuration."""
    DEBUG = True


class ProductionConfig(Config):
    """Production environment configuration."""
    DEBUG = False


class TestingConfig(Config):
    """Testing environment configuration."""
    TESTING = True
    DEBUG = True
    GEMINI_API_KEY = "test_mock_gemini_api_key"
    ENABLE_MOCK_FALLBACK = True
