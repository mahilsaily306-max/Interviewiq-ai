import json
import logging
import re

from flask import current_app

logger = logging.getLogger(__name__)


class GeminiClient:
    _instance = None
    _model = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def _get_model(self):
        if self._model is None:
            import google.generativeai as genai
            genai.configure(api_key=current_app.config.get("GEMINI_API_KEY", ""))
            self._model = genai.GenerativeModel("gemini-2.0-flash")
        return self._model

    def chat(self, system: str, user: str, **kwargs) -> str:
        model = self._get_model()
        resp = model.generate_content(
            f"{system}\n\n{user}",
            generation_config={
                "temperature": kwargs.get("temperature", 0.7),
                "max_output_tokens": kwargs.get("max_tokens", 4096),
            },
        )
        return resp.text

    def chat_json(self, system: str, user: str, **kwargs) -> dict:
        model = self._get_model()
        resp = model.generate_content(f"{system}\n\n{user}\n\nRespond ONLY with valid JSON.")
        text = resp.text.strip()
        text = re.sub(r"^```(?:json)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
        return json.loads(text)
