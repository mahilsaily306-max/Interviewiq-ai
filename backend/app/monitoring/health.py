from flask import jsonify


class HealthCheck:
    @staticmethod
    def check():
        return jsonify({"status": "healthy", "version": "1.0.0"})
