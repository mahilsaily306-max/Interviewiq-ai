import json


def test_cache_manager_init_no_redis(app):
    from app.core.cache import CacheManager
    with app.app_context():
        CacheManager.init_app(app)
        assert CacheManager._client is None


def test_cache_manager_get_no_client():
    from app.core.cache import CacheManager
    CacheManager._client = None
    result = CacheManager.get("key")
    assert result is None


def test_cache_manager_set_no_client():
    from app.core.cache import CacheManager
    CacheManager._client = None
    result = CacheManager.set("key", "value")
    assert result is False


def test_cache_manager_delete_no_client():
    from app.core.cache import CacheManager
    CacheManager._client = None
    result = CacheManager.delete("key")
    assert result is False


def test_cache_manager_make_key():
    from app.core.cache import CacheManager
    key = CacheManager.make_key("test", "arg1", "arg2", kw="val")
    assert isinstance(key, str)
    assert len(key) == 32


def test_cache_manager_cached_no_client(app, monkeypatch):
    from app.core.cache import CacheManager
    CacheManager._client = None
    call_count = [0]
    @CacheManager.cached(ttl=60)
    def my_func(x):
        call_count[0] += 1
        return {"result": x * 2}
    result1 = my_func(5)
    result2 = my_func(5)
    assert result1 == {"result": 10}
    assert call_count[0] == 2


def test_cache_manager_cached_with_client(monkeypatch):
    from app.core.cache import CacheManager
    storage = {}
    class FakeRedis:
        def get(self, key):
            return storage.get(key)
        def setex(self, key, ttl, value):
            storage[key] = value
            return True
        def ping(self):
            return True
    CacheManager._client = FakeRedis()
    call_count = [0]
    @CacheManager.cached(ttl=60)
    def cached_func(x):
        call_count[0] += 1
        return {"value": x}
    r1 = cached_func(10)
    assert r1 == {"value": 10}
    assert call_count[0] == 1
    r2 = cached_func(10)
    assert r2 == {"value": 10}
    assert call_count[0] == 1
    r3 = cached_func(20)
    assert r3 == {"value": 20}
    assert call_count[0] == 2
    CacheManager._client = None


def test_cache_manager_cached_serialization_error(monkeypatch):
    from app.core.cache import CacheManager
    class FakeRedis:
        def get(self, key):
            return "invalid json"
        def setex(self, key, ttl, value):
            return True
        def ping(self):
            return True
    CacheManager._client = FakeRedis()
    call_count = [0]
    @CacheManager.cached(ttl=60)
    def fn(x):
        call_count[0] += 1
        return {"ok": x}
    result = fn(1)
    assert result == {"ok": 1}
    CacheManager._client = None


def test_cache_manager_cached_set_error(monkeypatch):
    from app.core.cache import CacheManager
    class FakeRedis:
        def get(self, key):
            return None
        def setex(self, key, ttl, value):
            raise Exception("set failed")
        def ping(self):
            return True
    CacheManager._client = FakeRedis()
    @CacheManager.cached(ttl=60)
    def fn(x):
        return {"ok": x}
    result = fn(1)
    assert result == {"ok": 1}
    CacheManager._client = None


def test_security_manager_hash_and_check(app):
    from app.core.security import SecurityManager
    with app.app_context():
        hashed = SecurityManager.hash_password("mypassword")
        assert hashed != "mypassword"
        assert SecurityManager.check_password("mypassword", hashed) is True
        assert SecurityManager.check_password("wrong", hashed) is False


def test_security_manager_create_jwt(app):
    from app.core.security import SecurityManager
    with app.app_context():
        token = SecurityManager.create_jwt(42)
        assert isinstance(token, str)
        assert len(token) > 20


def test_security_manager_decode_jwt_valid(app):
    from app.core.security import SecurityManager
    with app.app_context():
        token = SecurityManager.create_jwt(42)
        payload = SecurityManager.decode_jwt(token)
        assert payload is not None
        assert payload["sub"] == "42"


def test_security_manager_decode_jwt_invalid(app):
    from app.core.security import SecurityManager
    with app.app_context():
        payload = SecurityManager.decode_jwt("invalid.token.here")
        assert payload is None


def test_security_manager_decode_jwt_expired(app):
    import jwt
    from datetime import UTC, datetime, timedelta
    from app.core.security import SecurityManager
    with app.app_context():
        token = jwt.encode(
            {"sub": "1", "exp": datetime.now(UTC) - timedelta(hours=1), "iat": datetime.now(UTC) - timedelta(days=2)},
            app.config["JWT_SECRET"],
            algorithm="HS256",
        )
        payload = SecurityManager.decode_jwt(token)
        assert payload is None


def test_timestamp_mixin_columns():
    from app.shared.mixins import TimestampMixin
    assert hasattr(TimestampMixin, "created_at")
    assert hasattr(TimestampMixin, "updated_at")


def test_soft_delete_mixin():
    from app.shared.mixins import SoftDeleteMixin
    assert hasattr(SoftDeleteMixin, "deleted_at")
    assert hasattr(SoftDeleteMixin, "is_deleted")
    assert hasattr(SoftDeleteMixin, "restore")


def test_uuid_mixin():
    from app.shared.mixins import UUIDMixin
    assert hasattr(UUIDMixin, "uuid")


def test_cache_manager_get_exception(monkeypatch):
    from app.core.cache import CacheManager
    class BrokenRedis:
        def get(self, key):
            raise Exception("broken")
        def ping(self):
            return True
    CacheManager._client = BrokenRedis()
    result = CacheManager.get("key")
    assert result is None
    CacheManager._client = None


def test_cache_manager_set_exception(monkeypatch):
    from app.core.cache import CacheManager
    class BrokenRedis:
        def setex(self, key, ttl, value):
            raise Exception("broken")
        def ping(self):
            return True
    CacheManager._client = BrokenRedis()
    result = CacheManager.set("key", "value")
    assert result is False
    CacheManager._client = None


def test_cache_manager_delete_exception(monkeypatch):
    from app.core.cache import CacheManager
    class BrokenRedis:
        def delete(self, key):
            raise Exception("broken")
        def ping(self):
            return True
    CacheManager._client = BrokenRedis()
    result = CacheManager.delete("key")
    assert result is False
    CacheManager._client = None
