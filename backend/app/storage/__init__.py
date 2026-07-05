from app.storage.local import LocalStorage
from app.storage.s3 import S3Storage
from app.storage.uploads import UploadManager


class StorageManager:
    _instance = None

    @classmethod
    def get(cls):
        if cls._instance is None:
            cls._instance = LocalStorage()
        return cls._instance
