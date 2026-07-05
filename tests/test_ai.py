def test_ai_provider_factory_unknown():
    from app.ai.providers import AIProviderFactory
    try:
        AIProviderFactory.get_provider("unknown")
        assert False
    except ValueError as e:
        assert "Unknown AI provider" in str(e)


def test_ai_provider_factory_openai(app, monkeypatch):
    from app.ai.providers import AIProviderFactory
    AIProviderFactory._providers.clear()
    app.config["AI_PROVIDER"] = "openai"
    app.config["OPENAI_API_KEY"] = "sk-test"
    monkeypatch.setattr("openai.OpenAI", lambda **kw: type("obj", (object,), {"chat": type("obj", (object,), {"completions": type("obj", (object,), {"create": lambda *a, **kw: type("obj", (object,), {"choices": [type("obj", (object,), {"message": type("obj", (object,), {"content": '{"ok": true}'})})]})})})()})())
    from app.ai.providers import AIProviderFactory
    with app.app_context():
        provider = AIProviderFactory.get_provider("openai")
        assert provider is not None


def test_ai_provider_factory_cached(app, monkeypatch):
    from app.ai.providers import AIProviderFactory
    AIProviderFactory._providers.clear()
    app.config["AI_PROVIDER"] = "openai"
    app.config["OPENAI_API_KEY"] = "sk-test"
    monkeypatch.setattr("openai.OpenAI", lambda **kw: type("obj", (object,), {"chat": type("obj", (object,), {"completions": type("obj", (object,), {"create": lambda *a, **kw: type("obj", (object,), {"choices": [type("obj", (object,), {"message": type("obj", (object,), {"content": "hi"})})]})})})()})())
    from app.ai.providers import AIProviderFactory
    with app.app_context():
        p1 = AIProviderFactory.get_provider("openai")
        p2 = AIProviderFactory.get_provider("openai")
        assert p1 is p2


def test_openai_provider_generate(monkeypatch):
    monkeypatch.setattr("openai.OpenAI", lambda **kw: type("obj", (object,), {"chat": type("obj", (object,), {"completions": type("obj", (object,), {"create": lambda *a, **kw: type("obj", (object,), {"choices": [type("obj", (object,), {"message": type("obj", (object,), {"content": "Hello"})})]})})})()})())
    from app.ai.providers import OpenAIProvider
    p = OpenAIProvider("sk-test")
    result = p.generate("system", "user")
    assert result == "Hello"


def test_openai_provider_generate_json(monkeypatch):
    monkeypatch.setattr("openai.OpenAI", lambda **kw: type("obj", (object,), {"chat": type("obj", (object,), {"completions": type("obj", (object,), {"create": lambda *a, **kw: type("obj", (object,), {"choices": [type("obj", (object,), {"message": type("obj", (object,), {"content": '{"key": "value"}'})})]})})})()})())
    from app.ai.providers import OpenAIProvider
    p = OpenAIProvider("sk-test")
    result = p.generate_json("system", "user")
    assert result == {"key": "value"}


def test_openai_provider_generate_with_kwargs(monkeypatch):
    monkeypatch.setattr("openai.OpenAI", lambda **kw: type("obj", (object,), {"chat": type("obj", (object,), {"completions": type("obj", (object,), {"create": lambda *a, **kw: type("obj", (object,), {"choices": [type("obj", (object,), {"message": type("obj", (object,), {"content": "custom"})})]})})})()})())
    from app.ai.providers import OpenAIProvider
    p = OpenAIProvider("sk-test")
    result = p.generate("system", "user", model="gpt-3.5-turbo", temperature=0.5, max_tokens=100)
    assert result == "custom"


def test_gemini_provider_generate(monkeypatch):
    class FakeResponse:
        text = "Generated text"
    class FakeModel:
        def generate_content(self, prompt, **kw):
            return FakeResponse()
    monkeypatch.setattr("google.generativeai.GenerativeModel", lambda model_name: FakeModel())
    monkeypatch.setattr("google.generativeai.configure", lambda **kw: None)
    from app.ai.providers import GeminiProvider
    p = GeminiProvider("test-key")
    result = p.generate("system", "user")
    assert result == "Generated text"


def test_gemini_provider_generate_json(monkeypatch):
    class FakeResponse:
        text = '{"key": "value"}'
    class FakeModel:
        def generate_content(self, prompt):
            return FakeResponse()
    monkeypatch.setattr("google.generativeai.GenerativeModel", lambda model_name: FakeModel())
    monkeypatch.setattr("google.generativeai.configure", lambda **kw: None)
    from app.ai.providers import GeminiProvider
    p = GeminiProvider("test-key")
    result = p.generate_json("system", "user")
    assert result == {"key": "value"}


def test_gemini_provider_generate_json_with_code_block(monkeypatch):
    class FakeResponse:
        text = '```json\n{"key": "value"}\n```'
    class FakeModel:
        def generate_content(self, prompt):
            return FakeResponse()
    monkeypatch.setattr("google.generativeai.GenerativeModel", lambda model_name: FakeModel())
    monkeypatch.setattr("google.generativeai.configure", lambda **kw: None)
    from app.ai.providers import GeminiProvider
    p = GeminiProvider("test-key")
    result = p.generate_json("system", "user")
    assert result == {"key": "value"}


def test_gemini_provider_generate_with_kwargs(monkeypatch):
    class FakeResponse:
        text = "text"
    class FakeModel:
        def generate_content(self, prompt, **kw):
            assert kw["generation_config"]["temperature"] == 0.3
            return FakeResponse()
    monkeypatch.setattr("google.generativeai.GenerativeModel", lambda model_name: FakeModel())
    monkeypatch.setattr("google.generativeai.configure", lambda **kw: None)
    from app.ai.providers import GeminiProvider
    p = GeminiProvider("test-key")
    result = p.generate("system", "user", temperature=0.3, max_tokens=500)
    assert result == "text"


def test_openrouter_provider_generate(app, monkeypatch):
    monkeypatch.setattr("openai.OpenAI", lambda **kw: type("obj", (object,), {"chat": type("obj", (object,), {"completions": type("obj", (object,), {"create": lambda *a, **kw: type("obj", (object,), {"choices": [type("obj", (object,), {"message": type("obj", (object,), {"content": "OR response"})})]})})})()})())
    from app.ai.providers import OpenRouterProvider
    with app.app_context():
        p = OpenRouterProvider("sk-test")
        result = p.generate("system", "user")
        assert result == "OR response"


def test_openrouter_provider_generate_json(app, monkeypatch):
    monkeypatch.setattr("openai.OpenAI", lambda **kw: type("obj", (object,), {"chat": type("obj", (object,), {"completions": type("obj", (object,), {"create": lambda *a, **kw: type("obj", (object,), {"choices": [type("obj", (object,), {"message": type("obj", (object,), {"content": '{"ok": true}'})})]})})})()})())
    from app.ai.providers import OpenRouterProvider
    with app.app_context():
        p = OpenRouterProvider("sk-test")
        result = p.generate_json("system", "user")
        assert result == {"ok": True}


def test_prompt_manager_generate_interview_questions(monkeypatch):
    from app.ai.prompt_manager import PromptManager
    expected = {"questions": [{"question": "Q1", "type": "technical", "category": "algo", "difficulty": "medium"}]}
    monkeypatch.setattr("app.ai.providers.AIProviderFactory.get_provider", lambda name=None: type("obj", (object,), {"generate_json": lambda self, s, u: expected})())
    pm = PromptManager()
    result = pm.generate_interview_questions("resume text", "Engineer", "technical", "hard", "Google")
    assert result == expected


def test_prompt_manager_generate_interview_questions_no_company(monkeypatch):
    from app.ai.prompt_manager import PromptManager
    expected = {"questions": []}
    monkeypatch.setattr("app.ai.providers.AIProviderFactory.get_provider", lambda name=None: type("obj", (object,), {"generate_json": lambda self, s, u: expected})())
    pm = PromptManager()
    result = pm.generate_interview_questions("", "Engineer", "behavioral", "easy", "")
    assert result == expected


def test_prompt_manager_evaluate_answer(monkeypatch):
    from app.ai.prompt_manager import PromptManager
    expected = {"score": 85, "feedback": "Good", "strengths": [], "improvements": [], "suggested_answer": ""}
    monkeypatch.setattr("app.ai.providers.AIProviderFactory.get_provider", lambda name=None: type("obj", (object,), {"generate_json": lambda self, s, u: expected})())
    pm = PromptManager()
    result = pm.evaluate_answer("Q?", "A", "tech", "easy")
    assert result == expected


def test_prompt_manager_generate_report(monkeypatch):
    from app.ai.prompt_manager import PromptManager
    expected = {"summary": "Good", "overall_score": 80, "strengths": [], "weaknesses": [], "recommendations": [], "learning_roadmap": []}
    monkeypatch.setattr("app.ai.providers.AIProviderFactory.get_provider", lambda name=None: type("obj", (object,), {"generate_json": lambda self, s, u: expected})())
    pm = PromptManager()
    result = pm.generate_report({"title": "Test"}, [])
    assert result == expected


def test_prompt_manager_analyze_resume(monkeypatch):
    from app.ai.prompt_manager import PromptManager
    expected = {"skills": ["Python"], "experience_years": 5, "education": [], "ats_score": 85, "missing_keywords": [], "improvement_tips": []}
    monkeypatch.setattr("app.ai.providers.AIProviderFactory.get_provider", lambda name=None: type("obj", (object,), {"generate_json": lambda self, s, u: expected})())
    pm = PromptManager()
    result = pm.analyze_resume("resume text")
    assert result["ats_score"] == 85


def test_prompt_manager_analyze_resume_empty(monkeypatch):
    from app.ai.prompt_manager import PromptManager
    monkeypatch.setattr("app.ai.providers.AIProviderFactory.get_provider", lambda name=None: type("obj", (object,), {"generate_json": lambda self, s, u: {"skills": []}})())
    pm = PromptManager()
    result = pm.analyze_resume("")
    assert "skills" in result


def test_prompt_manager_generate_learning_roadmap(monkeypatch):
    from app.ai.prompt_manager import PromptManager
    expected = {"roadmap": [{"week": 1, "focus": "Python", "topics": [], "resources": [], "goals": []}]}
    monkeypatch.setattr("app.ai.providers.AIProviderFactory.get_provider", lambda name=None: type("obj", (object,), {"generate_json": lambda self, s, u: expected})())
    pm = PromptManager()
    result = pm.generate_learning_roadmap(["Python"], ["JS"], "Engineer", 30)
    assert "roadmap" in result


def test_answer_evaluator_evaluate(app, monkeypatch):
    from app.ai.evaluator import AnswerEvaluator
    expected = {"score": 75, "feedback": "Decent", "strengths": [], "improvements": [], "suggested_answer": ""}
    monkeypatch.setattr("app.ai.prompt_manager.PromptManager.evaluate_answer", lambda self, q, a, c, d: expected)
    with app.app_context():
        ev = AnswerEvaluator()
        result = ev.evaluate("Q?", "A", "tech", "medium")
        assert result["score"] == 75


def test_answer_evaluator_evaluate_failure(app, monkeypatch):
    from app.ai.evaluator import AnswerEvaluator
    monkeypatch.setattr("app.ai.prompt_manager.PromptManager.evaluate_answer", lambda self, q, a, c, d: (_ for _ in ()).throw(Exception("fail")))
    with app.app_context():
        ev = AnswerEvaluator()
        result = ev.evaluate("Q?", "A", "tech", "medium")
        assert result["score"] == 0
        assert "Evaluation failed" in result["feedback"]


def test_resume_parser_parse(app, monkeypatch):
    from app.ai.parser import ResumeParser
    monkeypatch.setattr("app.ai.parser.extract_text", lambda p: "resume text")
    monkeypatch.setattr("app.ai.prompt_manager.PromptManager.analyze_resume", lambda self, text: {"skills": ["Python"], "experience_years": 3, "education": [], "ats_score": 80, "missing_keywords": [], "improvement_tips": []})
    with app.app_context():
        rp = ResumeParser()
        result = rp.parse("/tmp/test.txt")
        assert result["ats_score"] == 80


def test_resume_parser_parse_empty_text(app, monkeypatch):
    from app.ai.parser import ResumeParser
    monkeypatch.setattr("app.ai.parser.extract_text", lambda p: "")
    with app.app_context():
        rp = ResumeParser()
        result = rp.parse("/tmp/test.txt")
        assert result["skills"] == []
        assert result["ats_score"] == 0


def test_resume_parser_parse_ai_failure(app, monkeypatch):
    from app.ai.parser import ResumeParser
    monkeypatch.setattr("app.ai.parser.extract_text", lambda p: "resume text")
    monkeypatch.setattr("app.ai.prompt_manager.PromptManager.analyze_resume", lambda self, text: (_ for _ in ()).throw(Exception("AI fail")))
    with app.app_context():
        rp = ResumeParser()
        result = rp.parse("/tmp/test.txt")
        assert result["ats_score"] == 0
        assert "improvement_tips" in result


def test_interview_parser_extract_qa_pairs_empty():
    from app.ai.parser import InterviewParser
    result = InterviewParser.extract_qa_pairs([])
    assert result == []


def test_interview_parser_extract_qa_pairs_with_answer():
    from app.ai.parser import InterviewParser
    class FakeAnswer:
        answer_text = "My answer"
        score = 85
    class FakeQuestion:
        question_text = "What is OOP?"
        category = "tech"
        difficulty = "easy"
        answer = FakeAnswer()
    result = InterviewParser.extract_qa_pairs([FakeQuestion()])
    assert result[0]["question"] == "What is OOP?"
    assert result[0]["answer"] == "My answer"
    assert result[0]["score"] == 85


def test_interview_parser_extract_qa_pairs_no_answer():
    from app.ai.parser import InterviewParser
    class FakeQuestion:
        question_text = "What is OOP?"
        category = "tech"
        difficulty = "easy"
        answer = None
    result = InterviewParser.extract_qa_pairs([FakeQuestion()])
    assert result[0]["answer"] is None
    assert result[0]["score"] is None


def test_interview_parser_extract_qa_pairs_multiple():
    from app.ai.parser import InterviewParser
    class FakeAnswer1:
        answer_text = "A1"
        score = 90
    class FakeAnswer2:
        answer_text = "A2"
        score = 80
    class FakeQuestion:
        def __init__(self, text, cat, diff, ans):
            self.question_text = text
            self.category = cat
            self.difficulty = diff
            self.answer = ans
    questions = [
        FakeQuestion("Q1?", "tech", "easy", FakeAnswer1()),
        FakeQuestion("Q2?", "behavioral", "medium", FakeAnswer2()),
    ]
    result = InterviewParser.extract_qa_pairs(questions)
    assert len(result) == 2
    assert result[0]["score"] == 90
    assert result[1]["score"] == 80


def test_embedding_service_init():
    from app.ai.embeddings import EmbeddingService
    svc = EmbeddingService()
    assert svc._client is None


def test_embedding_service_generate_no_client(monkeypatch):
    from app.ai.embeddings import EmbeddingService
    svc = EmbeddingService()
    result = svc.generate("hello")
    assert result == []


def test_embedding_service_generate_failure(monkeypatch):
    from app.ai.embeddings import EmbeddingService
    class FakeEmbeddings:
        def create(self, **kw):
            raise Exception("API error")
    svc = EmbeddingService()
    svc._client = type("obj", (object,), {"embeddings": FakeEmbeddings()})()
    result = svc.generate("hello")
    assert result == []


def test_embedding_service_get_client_failure(monkeypatch):
    from app.ai.embeddings import EmbeddingService
    monkeypatch.setattr("openai.OpenAI", lambda **kw: (_ for _ in ()).throw(Exception("import fail")))
    svc = EmbeddingService()
    svc._client = None
    result = svc._get_client()
    assert result is None


def test_embedding_service_generate_success(monkeypatch):
    from app.ai.embeddings import EmbeddingService
    class FakeEmbeddings:
        def create(self, **kw):
            return type("obj", (object,), {"data": [type("obj", (object,), {"embedding": [0.1, 0.2]})]})()
    svc = EmbeddingService()
    svc._client = type("obj", (object,), {"embeddings": FakeEmbeddings()})()
    result = svc.generate("hello")
    assert result == [0.1, 0.2]
