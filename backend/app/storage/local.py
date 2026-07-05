import os

from app.helpers import secure_filename


class LocalStorage:
    def __init__(self, base_path: str = "uploads") -> None:
        self.base_path = base_path

    def save(self, file, folder: str = "") -> str:
        rel_path = os.path.join(folder, secure_filename(file.filename))
        abs_path = os.path.join(self.base_path, rel_path)
        os.makedirs(os.path.dirname(abs_path), exist_ok=True)
        file.save(abs_path)
        return rel_path

    def read(self, path: str) -> bytes:
        abs_path = os.path.join(self.base_path, path)
        with open(abs_path, "rb") as f:
            return f.read()

    def delete(self, path: str) -> bool:
        abs_path = os.path.join(self.base_path, path)
        if os.path.exists(abs_path):
            os.remove(abs_path)
            return True
        return False

    def exists(self, path: str) -> bool:
        return os.path.exists(os.path.join(self.base_path, path))

    def cleanup_old(self, prefix: str, days: int = 30) -> None:
        import time
        cutoff = time.time() - (days * 86400)
        target = os.path.join(self.base_path, prefix)
        if not os.path.exists(target):
            return
        for f in os.listdir(target):
            fpath = os.path.join(target, f)
            if os.path.isfile(fpath) and os.path.getmtime(fpath) < cutoff:
                os.remove(fpath)
