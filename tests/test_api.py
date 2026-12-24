"""API tests that run without any AI keys: the LLM call is replaced by a stub."""
import os
import tempfile
import uuid

os.environ["DATABASE_URL"] = "sqlite:///" + os.path.join(tempfile.mkdtemp(), "test.db")
os.environ.setdefault("JWT_SECRET_KEY", "test-secret")

from fastapi.testclient import TestClient  # noqa: E402

from backend.api import main  # noqa: E402

client = TestClient(main.app)

# Generated per run so no fixed credential sits in the code.
PW = uuid.uuid4().hex

AD_REQUEST = {
    "product": {"name": "Linen Kurta", "type": "Kurta", "color": "Indigo",
                "material": "Linen", "collection": "Summer 2026"},
    "preferences": {"style": "Minimal", "theme": "Festive", "tone": "Warm",
                    "target_audience": "Women 25-35", "platform": "Instagram",
                    "tagline_max_words": 8},
    "constraints": {},
}


def token_for(username, password=PW):
    client.post("/register", json={"username": username, "password": password})
    r = client.post("/login", json={"username": username, "password": password})
    assert r.status_code == 200
    return r.json()["access_token"]


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "healthy"


def test_register_login_and_duplicate():
    r = client.post("/register", json={"username": "asha", "password": PW})
    assert r.status_code == 200
    assert client.post("/register", json={"username": "asha", "password": PW}).status_code == 400
    assert client.post("/login", json={"username": "asha", "password": PW + "x"}).status_code == 401
    assert client.post("/register", json={"username": "short", "password": PW[:3]}).status_code == 400


def test_protected_routes_need_a_token():
    assert client.get("/api/my-analytics").status_code == 401
    assert client.post("/api/generate-ad", json=AD_REQUEST).status_code == 401


def test_generate_ad_saves_the_ad(monkeypatch):
    seen = {}

    def fake_generate(product, prefs):
        seen["product"], seen["prefs"] = product, prefs
        return {"ad_text": "Indigo linen for long summer evenings."}

    monkeypatch.setattr(main.llm_service, "generate_ad_text", fake_generate)
    headers = {"Authorization": "Bearer " + token_for("ravi")}
    r = client.post("/api/generate-ad", json=AD_REQUEST, headers=headers)
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["ad_text"] == "Indigo linen for long summer evenings."
    assert body["ad_id"] > 0
    assert seen["product"]["name"] == "Linen Kurta"
    assert seen["prefs"]["platform"] == "Instagram"


def test_bad_request_is_rejected():
    headers = {"Authorization": "Bearer " + token_for("meera")}
    r = client.post("/api/generate-ad", json={"product": {"name": "x"}}, headers=headers)
    assert r.status_code == 422
