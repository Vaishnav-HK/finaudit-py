import pytest

def test_create_portfolio(client):
    response = client.post("/api/v1/portfolios/", json={"client_name": "API Client", "risk_tolerance": "high"})
    assert response.status_code == 201
    data = response.json()
    assert data["client_name"] == "API Client"
    assert "id" in data

def test_create_transaction_404(client):
    response = client.post("/api/v1/portfolios/999/transactions/", json={
        "portfolio_id": 999, "asset_symbol": "AAPL", "amount": 100, "transaction_type": "buy"
    })
    assert response.status_code == 404

def test_create_transaction_400_mismatch(client):
    response = client.post("/api/v1/portfolios/1/transactions/", json={
        "portfolio_id": 2, "asset_symbol": "AAPL", "amount": 100, "transaction_type": "buy"
    })
    assert response.status_code == 400

def test_full_workflow(client, mocker):
    # Mock GenAI Summarizer to avoid API calls during tests
    mock_summarizer = mocker.patch("app.api.v1.endpoints.portfolios.ComplianceSummarizer")
    mock_instance = mock_summarizer.return_value
    mock_instance.summarize_audit.return_value = "Mock API Summary"

    # 1. Create Portfolio
    port_res = client.post("/api/v1/portfolios/", json={"client_name": "Jane", "risk_tolerance": "low"})
    assert port_res.status_code == 201
    port_id = port_res.json()["id"]

    # 2. Add Transactions
    client.post(f"/api/v1/portfolios/{port_id}/transactions/", json={
        "portfolio_id": port_id, "asset_symbol": "AAPL", "amount": 150000, "transaction_type": "buy"
    })

    # 3. Run Audit
    audit_res = client.post(f"/api/v1/portfolios/{port_id}/audit/")
    assert audit_res.status_code == 201
    audit_data = audit_res.json()
    assert audit_data["compliance_flag"] is True 
    assert audit_data["severity"] == "high"
    
    # 4. Get History
    hist_res = client.get(f"/api/v1/portfolios/{port_id}/history/")
    assert hist_res.status_code == 200
    assert len(hist_res.json()) == 1
