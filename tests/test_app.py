from src.app import Config, authenticate, handle_login


def test_authenticate_accepts_matching_token():
    assert authenticate("secret", Config("sqlite:///:memory:", "secret"))


def test_authenticate_rejects_wrong_token():
    assert not authenticate("wrong", Config("sqlite:///:memory:", "secret"))


def test_handle_login_uses_default_demo_token(monkeypatch):
    monkeypatch.delenv("ADMIN_TOKEN", raising=False)
    monkeypatch.delenv("DATABASE_URL", raising=False)
    assert handle_login("demo-token") == "ok"
