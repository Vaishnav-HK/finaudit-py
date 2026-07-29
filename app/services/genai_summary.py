from openai import OpenAI
from app.core.config import settings
from app.schemas.risk import AuditResult

class ComplianceSummarizer:
    """
    Generates compliance summaries using Google Gemini or a mock fallback.
    """
    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        self.base_url = settings.GEMINI_BASE_URL
        self.model = settings.GEMINI_MODEL
        
        self.client = None
        # Initialize standard openai SDK client pointing to Gemini
        if self.api_key and self.api_key != "your_gemini_api_key_here":
            try:
                self.client = OpenAI(
                    api_key=self.api_key,
                    base_url=self.base_url
                )
            except Exception:
                self.client = None

    def summarize_audit(self, audit_result: AuditResult) -> str:
        if not self.client:
            return self._mock_summary(audit_result)
            
        prompt = f"Please summarize this portfolio compliance audit result: {audit_result.model_dump_json()}"
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a professional financial compliance assistant."},
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content
        except Exception:
            return self._mock_summary(audit_result)

    def _mock_summary(self, audit_result: AuditResult) -> str:
        flag_count = len(audit_result.flags)
        if flag_count == 0:
            return "MOCK SUMMARY: The portfolio is fully compliant with no risks flagged."
        return f"MOCK SUMMARY: The portfolio has {flag_count} compliance flags requiring review."
