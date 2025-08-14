import os
from app.core.config import Settings

def test_config_development():
    os.environ["ENVIRONMENT"] = "development"
    settings = Settings()
    assert settings.ENVIRONMENT == "development"
    assert settings.DEBUG is True

def test_config_production():
    os.environ["ENVIRONMENT"] = "production"
    settings = Settings()
    assert settings.ENVIRONMENT == "production"
    assert settings.DEBUG is False

def test_database_url():
    settings = Settings()
    assert settings.DATABASE_URL is not None
    assert "postgresql://" in settings.DATABASE_URL or "sqlite://" in settings.DATABASE_URL
