"""
The Curve Group - Azure Cloud POC Application
A simple Flask API demonstrating Azure cloud integration patterns.
"""

import os
import time
import logging
from flask import Flask, jsonify, request
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

logging.basicConfig(
    level=getattr(logging, os.environ.get("LOG_LEVEL", "INFO")),
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Prometheus metrics
REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP request count",
    ["method", "endpoint", "status"],
)
REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds",
    "HTTP request latency",
    ["endpoint"],
)

APP_VERSION = os.environ.get("APP_VERSION", "1.0.0")
APP_ENV = os.environ.get("APP_ENV", "development")
KEY_VAULT_URI = os.environ.get("KEY_VAULT_URI", "")


def get_app_version() -> str:
    """Return application version."""
    return APP_VERSION


def get_environment() -> str:
    """Return deployment environment."""
    return APP_ENV


@app.before_request
def before_request():
    """Track request start time."""
    request.start_time = time.time()


@app.after_request
def after_request(response):
    """Record request metrics."""
    if hasattr(request, "start_time"):
        duration = time.time() - request.start_time
        REQUEST_COUNT.labels(
            method=request.method,
            endpoint=request.path,
            status=response.status_code,
        ).inc()
        REQUEST_LATENCY.labels(endpoint=request.path).observe(duration)
    return response


@app.route("/health")
def health():
    """Liveness probe endpoint."""
    return jsonify({"status": "healthy", "version": APP_VERSION}), 200


@app.route("/ready")
def ready():
    """Readiness probe endpoint."""
    return jsonify({"status": "ready", "env": APP_ENV}), 200


@app.route("/")
def index():
    """Root endpoint."""
    return jsonify(
        {
            "message": "The Curve Group Azure Cloud POC",
            "version": APP_VERSION,
            "environment": APP_ENV,
            "features": [
                "Azure Kubernetes Service (AKS)",
                "Azure Key Vault integration",
                "Azure App Service",
                "Azure Monitor and Grafana",
                "Terraform IaC",
                "Helm charts",
                "Azure DevOps CI/CD",
            ],
        }
    ), 200


@app.route("/api/config")
def config():
    """Return non-sensitive configuration info."""
    return jsonify(
        {
            "app_env": APP_ENV,
            "version": APP_VERSION,
            "key_vault_configured": bool(KEY_VAULT_URI),
        }
    ), 200


@app.route("/metrics")
def metrics():
    """Prometheus metrics endpoint."""
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({"error": "Not found", "path": request.path}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    logger.error("Internal server error: %s", error)
    return jsonify({"error": "Internal server error"}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    debug = APP_ENV == "development"
    logger.info("Starting The Curve Group POC app on port %d (env=%s)", port, APP_ENV)
    app.run(host="0.0.0.0", port=port, debug=debug)
