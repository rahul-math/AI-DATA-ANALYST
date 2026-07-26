import os

from dotenv import load_dotenv

load_dotenv()

provider = os.getenv(
    "AI_PROVIDER",
    "gemini"
).lower()

if provider == "gemini":

    from .gemini_provider import GeminiProvider

    ai = GeminiProvider()

elif provider == "ollama":

    from .ollama_provider import OllamaProvider

    ai = OllamaProvider()

else:

    raise ValueError(
        f"Unknown AI provider: {provider}"
    )