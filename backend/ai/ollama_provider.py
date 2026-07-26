import os
import requests

from dotenv import load_dotenv

from .provider import AIProvider

load_dotenv()


class OllamaProvider(AIProvider):

    def generate(
        self,
        prompt: str,
        system_prompt: str | None = None,
    ) -> str:

        if system_prompt:

            prompt = f"{system_prompt}\n\n{prompt}"

        response = requests.post(
            f"{os.getenv('OLLAMA_URL')}/api/generate",
            json={
                "model": os.getenv("OLLAMA_MODEL"),
                "prompt": prompt,
                "stream": False,
            },
            timeout=300,
        )

        response.raise_for_status()

        return response.json()["response"]