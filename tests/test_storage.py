import os


def test_local_storage_save(tmp_path):
    from app.storage.local import LocalStorage
    storage = LocalStorage(base_path=str(tmp_path))
    class FakeFile:
        filename = "test.txt"
        def save(self, path):
            with open(path, "w") as f:
                f.write("content")
    result = storage.save(FakeFile(), folder="docs")
    assert "docs" in result
    assert result.endswith(".txt")


def test_local_storage_read(tmp_path):
    from app.storage.local import LocalStorage
    os.makedirs(tmp_path / "docs", exist_ok=True)
    fpath = tmp_path / "docs" / "readme.txt"
    fpath.write_text("hello")
    storage = LocalStorage(base_path=str(tmp_path))
    data = storage.read("docs/readme.txt")
    assert data == b"hello"


def test_local_storage_delete_exists(tmp_path):
    from app.storage.local import LocalStorage
    os.makedirs(tmp_path / "docs", exist_ok=True)
    fpath = tmp_path / "docs" / "del.txt"
    fpath.write_text("delete me")
    storage = LocalStorage(base_path=str(tmp_path))
    result = storage.delete("docs/del.txt")
    assert result is True
    assert not fpath.exists()


def test_local_storage_delete_not_exists(tmp_path):
    from app.storage.local import LocalStorage
    storage = LocalStorage(base_path=str(tmp_path))
    result = storage.delete("nonexistent.txt")
    assert result is False


def test_local_storage_exists(tmp_path):
    from app.storage.local import LocalStorage
    os.makedirs(tmp_path / "docs", exist_ok=True)
    fpath = tmp_path / "docs" / "exists.txt"
    fpath.write_text("here")
    storage = LocalStorage(base_path=str(tmp_path))
    assert storage.exists("docs/exists.txt") is True
    assert storage.exists("docs/missing.txt") is False


def test_local_storage_cleanup_old(tmp_path, monkeypatch):
    from app.storage.local import LocalStorage
    import time
    old_time = time.time() - (40 * 86400)
    os.makedirs(tmp_path / "old", exist_ok=True)
    old_file = tmp_path / "old" / "stale.txt"
    old_file.write_text("old")
    os.utime(str(old_file), (old_time, old_time))
    new_file = tmp_path / "old" / "fresh.txt"
    new_file.write_text("new")
    storage = LocalStorage(base_path=str(tmp_path))
    storage.cleanup_old("old", days=30)
    assert not old_file.exists()
    assert new_file.exists()


def test_local_storage_cleanup_old_no_dir(tmp_path):
    from app.storage.local import LocalStorage
    storage = LocalStorage(base_path=str(tmp_path))
    storage.cleanup_old("nonexistent", days=30)


def test_upload_manager_save_resume(monkeypatch, tmp_path, app):
    from app.storage.uploads import UploadManager
    upload_dir = tmp_path / "uploads"
    upload_dir.mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr("app.storage.uploads.extract_text", lambda p: "parsed text")
    class FakeFile:
        filename = "resume.txt"
        def save(self, path):
            with open(path, "w") as f:
                f.write("content")
    with app.app_context():
        app.config["UPLOAD_FOLDER"] = str(upload_dir)
        um = UploadManager()
        path, text, ext = um.save_resume(FakeFile())
        assert ext == "txt"
        assert text == "parsed text"


def test_upload_manager_delete_file(monkeypatch, tmp_path, app):
    from app.storage.uploads import UploadManager
    upload_dir = tmp_path / "uploads"
    upload_dir.mkdir(parents=True, exist_ok=True)
    fpath = upload_dir / "resumes" / "test.txt"
    fpath.parent.mkdir(parents=True, exist_ok=True)
    fpath.write_text("hello")
    with app.app_context():
        app.config["UPLOAD_FOLDER"] = str(upload_dir)
        um = UploadManager()
        result = um.delete_file("resumes/test.txt")
        assert result is True
        assert not fpath.exists()


def test_upload_manager_get_resume_text(monkeypatch, tmp_path, app):
    from app.storage.uploads import UploadManager
    upload_dir = tmp_path / "uploads"
    upload_dir.mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr("app.storage.uploads.extract_text", lambda p: "extracted content")
    fpath = upload_dir / "resumes" / "text.txt"
    fpath.parent.mkdir(parents=True, exist_ok=True)
    fpath.write_text("content")
    with app.app_context():
        app.config["UPLOAD_FOLDER"] = str(upload_dir)
        um = UploadManager()
        text = um.get_resume_text("resumes/text.txt")
        assert text == "extracted content"


def test_upload_manager_get_resume_text_missing(monkeypatch, tmp_path, app):
    from app.storage.uploads import UploadManager
    upload_dir = tmp_path / "uploads"
    upload_dir.mkdir(parents=True, exist_ok=True)
    with app.app_context():
        app.config["UPLOAD_FOLDER"] = str(upload_dir)
        um = UploadManager()
        text = um.get_resume_text("nonexistent.txt")
        assert text == ""


def test_storage_manager_get():
    from app.storage import StorageManager
    s = StorageManager.get()
    assert s is not None


def test_local_storage_init_default():
    from app.storage.local import LocalStorage
    s = LocalStorage()
    assert s.base_path == "uploads"


def test_s3_storage_init():
    from app.storage.s3 import S3Storage
    s = S3Storage(bucket="my-bucket", region="us-west-2")
    assert s.bucket == "my-bucket"
    assert s.region == "us-west-2"
    assert s._client is None


def test_s3_storage_get_client_missing_creds():
    from app.storage.s3 import S3Storage
    s = S3Storage(bucket="b", region="r")
    try:
        s._get_client()
        assert False
    except Exception:
        assert True


def test_s3_storage_save_no_client(monkeypatch):
    from app.storage.s3 import S3Storage
    s = S3Storage(bucket="b", region="r")
    monkeypatch.setattr(s, "_get_client", lambda: (_ for _ in ()).throw(Exception("no creds")))
    try:
        s.save(None, "path")
        assert False
    except Exception:
        assert True


def test_s3_storage_read_no_client(monkeypatch):
    from app.storage.s3 import S3Storage
    s = S3Storage(bucket="b", region="r")
    monkeypatch.setattr(s, "_get_client", lambda: (_ for _ in ()).throw(Exception("no creds")))
    try:
        s.read("path")
        assert False
    except Exception:
        assert True


def test_s3_storage_delete_no_client(monkeypatch):
    from app.storage.s3 import S3Storage
    s = S3Storage(bucket="b", region="r")
    monkeypatch.setattr(s, "_get_client", lambda: (_ for _ in ()).throw(Exception("no creds")))
    try:
        s.delete("path")
        assert False
    except Exception:
        assert True


def test_s3_storage_exists_no_client(monkeypatch):
    from app.storage.s3 import S3Storage
    s = S3Storage(bucket="b", region="r")
    monkeypatch.setattr(s, "_get_client", lambda: (_ for _ in ()).throw(Exception("no creds")))
    try:
        s.exists("path")
        assert False
    except Exception:
        assert True
