from app.monitoring.health import HealthCheck
from flask import Blueprint

health_api = Blueprint("health_api", __name__)


@health_api.route("/health")
def health():
    return HealthCheck.check()
