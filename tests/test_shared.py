def test_page_properties():
    from app.shared.pagination import Page
    p = Page(items=[1, 2, 3], page=1, per_page=10, total=3)
    assert p.pages == 1
    assert p.has_prev is False
    assert p.has_next is False
    assert p.prev_page is None
    assert p.next_page is None


def test_page_multi_page():
    from app.shared.pagination import Page
    p = Page(items=[1, 2], page=2, per_page=2, total=10)
    assert p.pages == 5
    assert p.has_prev is True
    assert p.has_next is True
    assert p.prev_page == 1
    assert p.next_page == 3


def test_page_first_page():
    from app.shared.pagination import Page
    p = Page(items=[], page=1, per_page=10, total=25)
    assert p.has_prev is False
    assert p.has_next is True
    assert p.prev_page is None
    assert p.next_page == 2


def test_page_last_page():
    from app.shared.pagination import Page
    p = Page(items=[], page=5, per_page=10, total=50)
    assert p.has_prev is True
    assert p.has_next is False
    assert p.next_page is None


def test_page_to_dict():
    from app.shared.pagination import Page
    p = Page(items=[{"id": 1}], page=1, per_page=20, total=1)
    d = p.to_dict()
    assert d["page"] == 1
    assert d["per_page"] == 20
    assert d["total"] == 1
    assert d["pages"] == 1
    assert d["has_prev"] is False
    assert d["has_next"] is False
    assert len(d["items"]) == 1


def test_page_to_dict_with_objects():
    from app.shared.pagination import Page
    class Obj:
        def to_dict(self):
            return {"x": 1}
    p = Page(items=[Obj()], page=1, per_page=10, total=1)
    d = p.to_dict()
    assert d["items"][0]["x"] == 1


def test_paginator_init():
    from app.shared.pagination import Paginator
    p = Paginator(None, page=0, per_page=200)
    assert p.page == 1
    assert p.per_page == 100


def test_paginator_min_per_page():
    from app.shared.pagination import Paginator
    p = Paginator(None, page=1, per_page=0)
    assert p.per_page == 1


def test_ok_response(app):
    from app.shared.responses import ok
    with app.app_context():
        resp, code = ok({"key": "val"}, "OK")
        data = resp.get_json()
        assert code == 200
        assert data["success"] is True
        assert data["message"] == "OK"
        assert data["data"] == {"key": "val"}


def test_ok_response_no_data(app):
    from app.shared.responses import ok
    with app.app_context():
        resp, code = ok()
        data = resp.get_json()
        assert code == 200
        assert data["success"] is True
        assert "data" not in data


def test_created_response(app):
    from app.shared.responses import created
    with app.app_context():
        resp, code = created({"id": 1}, "Created")
        data = resp.get_json()
        assert code == 201
        assert data["success"] is True
        assert data["data"]["id"] == 1


def test_created_response_no_data(app):
    from app.shared.responses import created
    with app.app_context():
        resp, code = created()
        assert code == 201
        assert "data" not in resp.get_json()


def test_no_content_response():
    from app.shared.responses import no_content
    resp, code = no_content()
    assert code == 204
    assert resp == ""


def test_error_response(app):
    from app.shared.responses import error
    with app.app_context():
        resp, code = error("Bad request", 400)
        data = resp.get_json()
        assert code == 400
        assert data["success"] is False
        assert data["message"] == "Bad request"


def test_error_response_with_errors(app):
    from app.shared.responses import error
    with app.app_context():
        resp, code = error("Validation failed", 422, {"email": "invalid"})
        data = resp.get_json()
        assert data["errors"]["email"] == "invalid"


def test_paginated_response(app):
    from app.shared.responses import paginated
    with app.app_context():
        resp, code = paginated({"page": 1, "items": [], "total": 0})
        data = resp.get_json()
        assert code == 200
        assert data["success"] is True


def test_app_config_defaults():
    from app.shared.types import AppConfig
    c = AppConfig()
    assert c.debug is False
    assert c.testing is False
    assert c.database_url == "sqlite:///dev.db"
    assert c.max_content_length == 10 * 1024 * 1024
    assert c.redis_url is None


def test_app_config_custom():
    from app.shared.types import AppConfig
    c = AppConfig(debug=True, testing=True, redis_url="redis://localhost:6379")
    assert c.debug is True
    assert c.testing is True
    assert c.redis_url == "redis://localhost:6379"


def test_ai_response_defaults():
    from app.shared.types import AIResponse
    r = AIResponse(content="hello", model="gpt-4")
    assert r.content == "hello"
    assert r.model == "gpt-4"
    assert r.usage is None
    assert r.raw is None


def test_ai_response_full():
    from app.shared.types import AIResponse
    r = AIResponse(content="hello", model="gpt-4", usage={"tokens": 100}, raw="raw")
    assert r.usage == {"tokens": 100}


def test_file_info():
    from app.shared.types import FileInfo
    f = FileInfo(filename="test.txt", path="/tmp/test.txt", size=100, mime_type="text/plain")
    assert f.filename == "test.txt"
    assert f.size == 100


def test_generate_uuid():
    from app.shared.utils import generate_uuid
    u1 = generate_uuid()
    u2 = generate_uuid()
    assert u1 != u2
    assert len(u1) == 36


def test_secure_filename_with_ext():
    from app.shared.utils import secure_filename
    result = secure_filename("test.txt")
    assert result.endswith(".txt")
    assert len(result) > 4


def test_secure_filename_no_ext():
    from app.shared.utils import secure_filename
    result = secure_filename("test")
    assert "." not in result


def test_secure_filename_empty_ext():
    from app.shared.utils import secure_filename
    result = secure_filename("test.")
    assert "." not in result or result.endswith(".")


def test_secure_filename_uppercase():
    from app.shared.utils import secure_filename
    result = secure_filename("test.PDF")
    assert result.endswith(".pdf")


def test_save_file(tmp_path, monkeypatch):
    from app.shared.utils import save_file
    class FakeFile:
        filename = "test.txt"
        def save(self, path):
            with open(path, "w") as f:
                f.write("content")
    result = save_file(FakeFile(), str(tmp_path))
    assert result.endswith(".txt")


def test_extract_text_txt(tmp_path):
    from app.shared.utils import extract_text
    f = tmp_path / "test.txt"
    f.write_text("hello world")
    assert extract_text(str(f)) == "hello world"


def test_extract_text_empty():
    from app.shared.utils import extract_text
    assert extract_text("unknown.xyz") == ""


def test_pluralize_singular():
    from app.shared.utils import pluralize
    assert pluralize(1, "item") == "item"


def test_pluralize_plural():
    from app.shared.utils import pluralize
    assert pluralize(2, "item") == "items"


def test_pluralize_custom():
    from app.shared.utils import pluralize
    assert pluralize(5, "child", "children") == "children"


def test_pluralize_zero():
    from app.shared.utils import pluralize
    assert pluralize(0, "item") == "items"


def test_base_repository_requires_model():
    from app.shared.database.base_repository import BaseRepository
    repo = BaseRepository()
    assert repo.model is None


def test_base_repository_exists(app):
    from app.core.database import db
    from app.modules.auth.models import Role
    from app.shared.database.base_repository import BaseRepository
    class RoleRepo(BaseRepository):
        model = Role
    with app.app_context():
        assert RoleRepo.exists(name="admin") is True
        assert RoleRepo.exists(name="nonexistent") is False


def test_base_repository_count(app):
    from app.core.database import db
    from app.shared.database.base_repository import BaseRepository
    from app.shared.mixins import SoftDeleteMixin
    class SDModel(db.Model, SoftDeleteMixin):
        id = db.Column(db.Integer, primary_key=True)
        name = db.Column(db.String(50))
        __tablename__ = "test_count_model"
    with app.app_context():
        db.create_all()
        class SDRepo(BaseRepository):
            model = SDModel
        SDRepo.create(name="a")
        SDRepo.create(name="b")
        count = SDRepo.count()
        assert count >= 2


def test_base_repository_get_all(app):
    from app.core.database import db
    from app.shared.database.base_repository import BaseRepository
    from app.shared.mixins import SoftDeleteMixin
    class SDModel(db.Model, SoftDeleteMixin):
        id = db.Column(db.Integer, primary_key=True)
        name = db.Column(db.String(50))
        __tablename__ = "test_get_all_model"
    with app.app_context():
        db.create_all()
        class SDRepo(BaseRepository):
            model = SDModel
        SDRepo.create(name="a")
        SDRepo.create(name="b")
        all_items = SDRepo.get_all()
        assert len(all_items) >= 2


def test_base_repository_create_and_get(app):
    from app.core.database import db
    from app.modules.auth.models import Role
    from app.shared.database.base_repository import BaseRepository
    class RoleRepo(BaseRepository):
        model = Role
    with app.app_context():
        r = RoleRepo.create(name="test_role", description="Test")
        assert r.id is not None
        fetched = RoleRepo.get_by_id(r.id)
        assert fetched.name == "test_role"


def test_base_repository_update(app):
    from app.core.database import db
    from app.modules.auth.models import Role
    from app.shared.database.base_repository import BaseRepository
    class RoleRepo(BaseRepository):
        model = Role
    with app.app_context():
        r = RoleRepo.create(name="updatable", description="Before")
        RoleRepo.update(r, description="After")
        assert r.description == "After"


def test_base_repository_get_by_uuid(app):
    from app.core.database import db
    from app.shared.database.base_repository import BaseRepository
    from app.shared.mixins import UUIDMixin
    class UUIDModel(db.Model, UUIDMixin):
        id = db.Column(db.Integer, primary_key=True)
        name = db.Column(db.String(50))
        __tablename__ = "test_uuid_model"
    with app.app_context():
        db.create_all()
        class UUIDRepo(BaseRepository):
            model = UUIDModel
        inst = UUIDRepo.create(name="uuid_test")
        db.session.commit()
        result = UUIDRepo.get_by_uuid(inst.uuid)
        assert result is not None
        assert result.name == "uuid_test"


def test_base_repository_get_by_uuid_none(app):
    from app.core.database import db
    from app.shared.database.base_repository import BaseRepository
    from app.shared.mixins import UUIDMixin
    class UUIDModel(db.Model, UUIDMixin):
        id = db.Column(db.Integer, primary_key=True)
        name = db.Column(db.String(50))
        __tablename__ = "test_uuid_model2"
    with app.app_context():
        db.create_all()
        class UUIDRepo(BaseRepository):
            model = UUIDModel
        result = UUIDRepo.get_by_uuid("nonexistent-uuid")
        assert result is None


def test_base_repository_soft_delete(app):
    from app.core.database import db
    from app.modules.auth.models import Role
    from app.shared.database.base_repository import BaseRepository
    from app.shared.mixins import SoftDeleteMixin
    class SDModel(db.Model, SoftDeleteMixin):
        id = db.Column(db.Integer, primary_key=True)
        name = db.Column(db.String(50))
        __tablename__ = "test_soft_delete"
    with app.app_context():
        db.create_all()
        class SDRepo(BaseRepository):
            model = SDModel
        inst = SDRepo.create(name="sdel")
        SDRepo.soft_delete(inst)
        assert inst.deleted_at is not None


def test_base_repository_hard_delete(app):
    from app.core.database import db
    from app.modules.auth.models import Role
    from app.shared.database.base_repository import BaseRepository
    class RoleRepo(BaseRepository):
        model = Role
    with app.app_context():
        r = RoleRepo.create(name="delete_me", description="Delete")
        rid = r.id
        RoleRepo.hard_delete(r)
        assert RoleRepo.get_by_id(rid) is None


def test_base_repository_create_with_commit(app):
    from app.core.database import db
    from app.modules.auth.models import Role
    from app.shared.database.base_repository import BaseRepository
    class RoleRepo(BaseRepository):
        model = Role
    with app.app_context():
        r = RoleRepo.create(name="commit_test", description="Committed", commit=True)
        assert r.id is not None


def test_permissions_admin_required_no_user(app):
    from app.shared.permissions import admin_required
    called = False
    @admin_required
    def view():
        nonlocal called
        called = True
    try:
        view()
    except Exception:
        pass
    assert not called


def test_permissions_api_admin_required_no_user(app):
    from app.shared.permissions import api_admin_required
    @api_admin_required
    def view():
        return "ok"
    with app.app_context():
        resp, code = view()
        assert code == 403


def test_permissions_owner_or_admin_no_user():
    from app.shared.permissions import owner_or_admin
    called = False
    @owner_or_admin("user_id")
    def view(user_id):
        nonlocal called
        called = True
        return "ok"
    try:
        view(user_id=1)
    except Exception:
        pass
    assert not called
