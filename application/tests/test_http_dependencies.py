"""Exercise the HTTP middleware contract with the installed dependencies."""
import unittest

from fastapi import FastAPI
from fastapi.testclient import TestClient


class HttpDependencyTests(unittest.TestCase):
    def test_native_telemetry_logging_preserves_health_response(self):
        # FastAPI's native middleware must work when logs are enabled, as in
        # the real server. An incompatible OTel API breaks even this request.
        app = FastAPI(telemetry={"logs": True})

        @app.get("/api/health")
        def health():
            return {"ok": True}

        with TestClient(app) as client:
            response = client.get("/api/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"ok": True})
