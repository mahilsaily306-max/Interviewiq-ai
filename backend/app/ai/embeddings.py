import logging

logger = logging.getLogger(__name__)


class EmbeddingService:
    def __init__(self) -> None:
        self._client = None

    def _get_client(self):
        if self._client is None:
            try:
                from flask import current_app
                from openai import OpenAI
                self._client = OpenAI(api_key=current_app.config["OPENAI_API_KEY"])
            except Exception as e:
                logger.warning("OpenAI client not available: %s", e)
                self._client = None
        return self._client

    def generate(self, text: str) -> list[float]:
        client = self._get_client()
        if not client:
            return []
        try:
            response = client.embeddings.create(model="text-embedding-3-small", input=text)
            return response.data[0].embedding
        except Exception as e:
            logger.exception("Embedding generation failed: %s", e)
            return []
