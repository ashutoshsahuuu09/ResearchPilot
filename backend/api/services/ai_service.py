"""
AI Service
Centralized AI provider management with OpenAI, Gemini, and Ollama support.
"""
from typing import Optional, List, Dict, Any
import logging
import os

from ..config import settings


logger = logging.getLogger(__name__)


class AIServiceError(Exception):
    """Base exception for AI service errors."""
    pass


class AIServerUnavailable(AIServiceError):
    """Exception when AI server is unavailable."""
    pass


class TokenLimitExceeded(AIServiceError):
    """Exception when token limits are exceeded."""
    pass


class AIProvider:
    """Singleton AI provider manager."""
    
    _instance = None
    
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self, db=None):
        if self._initialized:
            return
        
        # Initialize providers based on environment
        self.providers = {}
        
        # Ollama provider (local)
        ollama_host = os.getenv("OLLAMA_HOST", settings.OLLAMA_HOST)
        default_model = os.getenv("DEFAULT_MODEL", settings.DEFAULT_MODEL)
        
        self.providers["ollama"] = {
            "host": ollama_host,
            "default_model": default_model,
            "enabled": os.getenv("USE_OLLAMA") == "true" or True
        }
        
        # OpenAI/Gemini (configured via API keys in env)
        self.providers["openai"] = {
            "api_key": os.getenv("OPENAI_API_KEY"),
            "enabled": os.getenv("USE_OPENAI") == "true"
        }
        
        self.providers["gemini"] = {
            "api_key": os.getenv("GEMINI_API_KEY"),
            "enabled": os.getenv("USE_GEMINI") == "true"
        }
        
        self._initialized = True
    
    def select_provider(self, provider: str = "ollama") -> dict:
        """Select available AI provider."""
        if provider not in self.providers:
            raise AIServerUnavailable(f"Provider '{provider}' is not available")
        
        provider_config = self.providers[provider]
        
        if not provider_config["enabled"]:
            if provider == "ollama":
                logger.info("Ollama enabled by default for local AI operations")
            else:
                raise AIServerUnavailable(f"Provider '{provider}' is not enabled. Set USE_{provider.upper()}_API_KEY=true to enable.")
        
        return provider_config
    
    def get_available_models(self, provider: str = "ollama") -> List[str]:
        """Get available models for a provider."""
        if provider == "ollama":
            # Try to ping Ollama to list models
            try:
                import urllib.request
                response = urllib.request.urlopen(
                    f"{self.select_provider('ollama')['host']}/api/tags",
                    timeout=5
                )
                data = response.read().decode()
                models = json.loads(data).get("models", [])
                return [m.get("name") for m in models]
            except:
                logger.warning("Could not list Ollama models, using defaults")
                return [settings.DEFAULT_MODEL]
        else:
            return []

