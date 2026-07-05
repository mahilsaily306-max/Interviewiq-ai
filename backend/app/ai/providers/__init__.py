import json
import logging
from abc import ABC, abstractmethod

from flask import current_app

logger = logging.getLogger(__name__)


class AIProvider(ABC):
    @abstractmethod
    def generate(self, system_prompt: str, user_prompt: str, **kwargs) -> str:
        ...

    @abstractmethod
    def generate_json(self, system_prompt: str, user_prompt: str, **kwargs) -> dict:
        ...


class OpenAIProvider(AIProvider):
    def __init__(self, api_key: str) -> None:
        from openai import OpenAI
        self.client = OpenAI(api_key=api_key)

    def generate(self, system_prompt: str, user_prompt: str, **kwargs) -> str:
        response = self.client.chat.completions.create(
            model=kwargs.get("model", "gpt-4o"),
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=kwargs.get("temperature", 0.7),
            max_tokens=kwargs.get("max_tokens", 4096),
        )
        return response.choices[0].message.content

    def generate_json(self, system_prompt: str, user_prompt: str, **kwargs) -> dict:
        response = self.client.chat.completions.create(
            model=kwargs.get("model", "gpt-4o"),
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            response_format={"type": "json_object"},
            temperature=kwargs.get("temperature", 0.7),
            max_tokens=kwargs.get("max_tokens", 4096),
        )
        return json.loads(response.choices[0].message.content)


class GeminiProvider(AIProvider):
    def __init__(self, api_key: str) -> None:
        import google.generativeai as genai
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel("gemini-2.0-flash")

    def generate(self, system_prompt: str, user_prompt: str, **kwargs) -> str:
        response = self.model.generate_content(
            f"{system_prompt}\n\n{user_prompt}",
            generation_config={
                "temperature": kwargs.get("temperature", 0.7),
                "max_output_tokens": kwargs.get("max_tokens", 4096),
            },
        )
        return response.text

    def generate_json(self, system_prompt: str, user_prompt: str, **kwargs) -> dict:
        import re
        prompt = f"{system_prompt}\n\n{user_prompt}\n\nRespond ONLY with valid JSON."
        response = self.model.generate_content(prompt)
        text = response.text.strip()
        text = re.sub(r"^```(?:json)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
        return json.loads(text)


class OpenRouterProvider(AIProvider):
    def __init__(self, api_key: str) -> None:
        from openai import OpenAI
        self.client = OpenAI(api_key=api_key, base_url="https://openrouter.ai/api/v1")

    def generate(self, system_prompt: str, user_prompt: str, **kwargs) -> str:
        response = self.client.chat.completions.create(
            model=kwargs.get("model", current_app.config.get("OPENROUTER_MODEL", "openai/gpt-4o")),
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=kwargs.get("temperature", 0.7),
            max_tokens=kwargs.get("max_tokens", 4096),
        )
        return response.choices[0].message.content

    def generate_json(self, system_prompt: str, user_prompt: str, **kwargs) -> dict:
        response = self.client.chat.completions.create(
            model=kwargs.get("model", current_app.config.get("OPENROUTER_MODEL", "openai/gpt-4o")),
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            response_format={"type": "json_object"},
            temperature=kwargs.get("temperature", 0.7),
            max_tokens=kwargs.get("max_tokens", 4096),
        )
        return json.loads(response.choices[0].message.content)


class AIProviderFactory:
    _providers = {}

    @classmethod
    def get_provider(cls, provider_name: str | None = None) -> AIProvider:
        if not provider_name:
            provider_name = current_app.config.get("AI_PROVIDER", "openai").lower()

        if provider_name in cls._providers:
            return cls._providers[provider_name]

        if provider_name == "openai":
            provider = OpenAIProvider(current_app.config["OPENAI_API_KEY"])
        elif provider_name == "gemini":
            provider = GeminiProvider(current_app.config["GEMINI_API_KEY"])
        elif provider_name == "openrouter":
            provider = OpenRouterProvider(current_app.config["OPENROUTER_API_KEY"])
        else:
            msg = f"Unknown AI provider: {provider_name}"
            raise ValueError(msg)

        cls._providers[provider_name] = provider
        return provider
