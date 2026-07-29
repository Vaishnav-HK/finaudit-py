from app.core.config import settings

def test_settings_loaded():
    assert settings.PROJECT_NAME == "FinAudit-Py"
    assert settings.GEMINI_BASE_URL == "https://generativelanguage.googleapis.com/v1beta/openai/"
    assert isinstance(settings.GEMINI_MODEL, str)
    
def test_environment_override():
    # conftest.py sets ENVIRONMENT to 'testing'
    assert settings.ENVIRONMENT == "testing"
