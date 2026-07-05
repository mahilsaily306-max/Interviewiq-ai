import logging

logger = logging.getLogger(__name__)


class EmailClient:
    def send(self, to: str, subject: str, body: str) -> bool:
        logger.info("Email to=%s subject=%s (stub)", to, subject)
        return True


_client = EmailClient()


def send_email(to: str, subject: str, body: str) -> bool:
    """Send an email. Delegates to EmailClient."""
    return _client.send(to, subject, body)
