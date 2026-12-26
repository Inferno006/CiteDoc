
from app.core.config import Settings


def test_default_settings() -> None:
    settings = Settings(_env_file=None)

    assert settings.app_name == "CiteDoc"
    assert settings.app_env == "local"
    assert settings.app_debug is False


def test_settings_load_from_environment(monkeypatch) -> None:
    monkeypatch.setenv("APP_NAME", "CiteDoc")
    monkeypatch.setenv("APP_DEBUG", "true")

    settings = Settings(_env_file=None)

    assert settings.app_name == "CiteDoc"
    assert settings.app_debug is True
