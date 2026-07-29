import pytest
from app.services.genai_summary import ComplianceSummarizer
from app.schemas.risk import AuditResult, RiskFlag

def test_mock_summary_fallback_compliant():
    summarizer = ComplianceSummarizer()
    summarizer.client = None  # Force mock mode
    
    result = AuditResult(portfolio_id=1, total_value=1000, flags=[], is_compliant=True)
    summary = summarizer.summarize_audit(result)
    
    assert "MOCK SUMMARY:" in summary
    assert "fully compliant" in summary

def test_mock_summary_fallback_non_compliant():
    summarizer = ComplianceSummarizer()
    summarizer.client = None  # Force mock mode
    
    result = AuditResult(
        portfolio_id=1, 
        total_value=1000, 
        flags=[RiskFlag(rule="LARGE_VOLUME", severity="high", details="details")], 
        is_compliant=False
    )
    summary = summarizer.summarize_audit(result)
    
    assert "MOCK SUMMARY:" in summary
    assert "1 compliance flags" in summary

def test_live_summary_mocked(mocker):
    # Mock the OpenAI client inside genai_summary module
    mock_openai_class = mocker.patch("app.services.genai_summary.OpenAI")
    mock_client = mock_openai_class.return_value
    mock_client.chat.completions.create.return_value.choices = [
        mocker.Mock(message=mocker.Mock(content="Mocked AI Output Summary"))
    ]
    
    summarizer = ComplianceSummarizer()
    
    # We must also ensure the client is set correctly (simulate valid API key setup)
    summarizer.client = mock_client
    
    result = AuditResult(
        portfolio_id=1, 
        total_value=1000, 
        flags=[], 
        is_compliant=True
    )
    summary = summarizer.summarize_audit(result)
    
    assert summary == "Mocked AI Output Summary"
    mock_client.chat.completions.create.assert_called_once()
