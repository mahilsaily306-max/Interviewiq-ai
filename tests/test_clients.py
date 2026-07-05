def test_email_client_send():
    from app.clients.email_client import EmailClient
    client = EmailClient()
    result = client.send("to@test.com", "Subject", "Body")
    assert result is True


def test_redis_client_singleton():
    from app.clients.redis_client import RedisClient
    RedisClient._instance = None
    RedisClient._client = None
    r1 = RedisClient()
    r2 = RedisClient()
    assert r1 is r2


def test_redis_client_get_no_connection(app):
    from app.clients.redis_client import RedisClient
    with app.app_context():
        RedisClient._instance = None
        RedisClient._client = None
        client = RedisClient()
        result = client.get("test_key")
        assert result is None


def test_redis_client_set_no_connection(app):
    from app.clients.redis_client import RedisClient
    with app.app_context():
        RedisClient._instance = None
        RedisClient._client = None
        client = RedisClient()
        client.set("key", "value")


def test_redis_client_delete_no_connection(app):
    from app.clients.redis_client import RedisClient
    with app.app_context():
        RedisClient._instance = None
        RedisClient._client = None
        client = RedisClient()
        client.delete("key")


def test_openai_client_singleton():
    from app.clients.openai_client import OpenAIClient
    OpenAIClient._instance = None
    r1 = OpenAIClient()
    r2 = OpenAIClient()
    assert r1 is r2


def test_openai_client_chat(app, monkeypatch):
    app.config["OPENAI_API_KEY"] = "sk-test"
    monkeypatch.setattr(
        "openai.OpenAI",
        lambda **kw: type("obj", (object,), {
            "chat": type("obj", (object,), {
                "completions": type("obj", (object,), {
                    "create": lambda *a, **kw: type("obj", (object,), {
                        "choices": [type("obj", (object,), {"message": type("obj", (object,), {"content": "Hello"})})]
                    })()
                })()
            })()
        })(),
    )
    from app.clients.openai_client import OpenAIClient
    OpenAIClient._instance = None
    with app.app_context():
        client = OpenAIClient()
        result = client.chat("system", "user")
        assert result == "Hello"


def test_openai_client_chat_json(app, monkeypatch):
    app.config["OPENAI_API_KEY"] = "sk-test"
    monkeypatch.setattr(
        "openai.OpenAI",
        lambda **kw: type("obj", (object,), {
            "chat": type("obj", (object,), {
                "completions": type("obj", (object,), {
                    "create": lambda *a, **kw: type("obj", (object,), {
                        "choices": [type("obj", (object,), {"message": type("obj", (object,), {"content": '{"ok": true}'})})]
                    })()
                })()
            })()
        })(),
    )
    from app.clients.openai_client import OpenAIClient
    OpenAIClient._instance = None
    with app.app_context():
        client = OpenAIClient()
        result = client.chat_json("system", "user")
        assert result == {"ok": True}


def test_openai_client_chat_with_kwargs(app, monkeypatch):
    app.config["OPENAI_API_KEY"] = "sk-test"
    monkeypatch.setattr(
        "openai.OpenAI",
        lambda **kw: type("obj", (object,), {
            "chat": type("obj", (object,), {
                "completions": type("obj", (object,), {
                    "create": lambda *a, **kw: type("obj", (object,), {
                        "choices": [type("obj", (object,), {"message": type("obj", (object,), {"content": "custom"})})]
                    })()
                })()
            })()
        })(),
    )
    from app.clients.openai_client import OpenAIClient
    OpenAIClient._instance = None
    with app.app_context():
        client = OpenAIClient()
        result = client.chat("system", "user", model="gpt-3.5-turbo", temperature=0.5)
        assert result == "custom"


def test_openai_client_embeddings(app, monkeypatch):
    app.config["OPENAI_API_KEY"] = "sk-test"
    monkeypatch.setattr(
        "openai.OpenAI",
        lambda **kw: type("obj", (object,), {
            "embeddings": type("obj", (object,), {
                "create": lambda *a, **kw: type("obj", (object,), {
                    "data": [type("obj", (object,), {"embedding": [0.1, 0.2, 0.3]})]
                })()
            })()
        })(),
    )
    from app.clients.openai_client import OpenAIClient
    OpenAIClient._instance = None
    with app.app_context():
        client = OpenAIClient()
        result = client.embeddings("hello")
        assert result == [0.1, 0.2, 0.3]


def test_gemini_client_singleton():
    from app.clients.gemini_client import GeminiClient
    GeminiClient._instance = None
    r1 = GeminiClient()
    r2 = GeminiClient()
    assert r1 is r2


def test_gemini_client_chat(app, monkeypatch):
    class FakeResponse:
        text = "Gemini response"
    class FakeModel:
        def generate_content(self, prompt, **kw):
            return FakeResponse()
    monkeypatch.setattr("google.generativeai.configure", lambda **kw: None)
    monkeypatch.setattr("google.generativeai.GenerativeModel", lambda model_name: FakeModel())
    from app.clients.gemini_client import GeminiClient
    GeminiClient._instance = None
    GeminiClient._model = None
    with app.app_context():
        client = GeminiClient()
        client._model = FakeModel()
        result = client.chat("system", "user")
        assert result == "Gemini response"


def test_gemini_client_chat_json(app, monkeypatch):
    class FakeResponse:
        text = '{"key": "value"}'
    class FakeModel:
        def generate_content(self, prompt):
            return FakeResponse()
    monkeypatch.setattr("google.generativeai.configure", lambda **kw: None)
    monkeypatch.setattr("google.generativeai.GenerativeModel", lambda model_name: FakeModel())
    from app.clients.gemini_client import GeminiClient
    GeminiClient._instance = None
    GeminiClient._model = None
    with app.app_context():
        client = GeminiClient()
        client._model = FakeModel()
        result = client.chat_json("system", "user")
        assert result == {"key": "value"}


def test_gemini_client_chat_json_code_block(app, monkeypatch):
    class FakeResponse:
        text = '```json\n{"key": "value"}\n```'
    class FakeModel:
        def generate_content(self, prompt):
            return FakeResponse()
    monkeypatch.setattr("google.generativeai.configure", lambda **kw: None)
    monkeypatch.setattr("google.generativeai.GenerativeModel", lambda model_name: FakeModel())
    from app.clients.gemini_client import GeminiClient
    GeminiClient._instance = None
    GeminiClient._model = None
    with app.app_context():
        client = GeminiClient()
        client._model = FakeModel()
        result = client.chat_json("system", "user")
        assert result == {"key": "value"}


def test_gemini_client_chat_with_kwargs(app, monkeypatch):
    class FakeResponse:
        text = "text"
    class FakeModel:
        def generate_content(self, prompt, **kw):
            assert kw["generation_config"]["temperature"] == 0.5
            return FakeResponse()
    monkeypatch.setattr("google.generativeai.configure", lambda **kw: None)
    monkeypatch.setattr("google.generativeai.GenerativeModel", lambda model_name: FakeModel())
    from app.clients.gemini_client import GeminiClient
    GeminiClient._instance = None
    GeminiClient._model = None
    with app.app_context():
        client = GeminiClient()
        client._model = FakeModel()
        result = client.chat("system", "user", temperature=0.5)
        assert result == "text"
