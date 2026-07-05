import logging

logger = logging.getLogger(__name__)


class S3Storage:
    def __init__(self, bucket: str = "", region: str = "us-east-1") -> None:
        self.bucket = bucket
        self.region = region
        self._client = None

    def _get_client(self):
        if self._client is None:
            try:
                import boto3
                from flask import current_app
                self._client = boto3.client(
                    "s3",
                    region_name=self.region,
                    aws_access_key_id=current_app.config.get("AWS_ACCESS_KEY_ID"),
                    aws_secret_access_key=current_app.config.get("AWS_SECRET_ACCESS_KEY"),
                )
            except Exception as e:
                logger.exception("S3 client init failed: %s", e)
                raise
        return self._client

    def save(self, file, path: str) -> str:
        client = self._get_client()
        client.upload_fileobj(file, self.bucket, path)
        return path

    def read(self, path: str) -> bytes:
        client = self._get_client()
        import io
        buf = io.BytesIO()
        client.download_fileobj(self.bucket, path, buf)
        return buf.getvalue()

    def delete(self, path: str) -> bool:
        client = self._get_client()
        client.delete_object(Bucket=self.bucket, Key=path)
        return True

    def exists(self, path: str) -> bool:
        client = self._get_client()
        try:
            client.head_object(Bucket=self.bucket, Key=path)
            return True
        except Exception:
            return False
