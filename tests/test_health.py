def test_health_reports_database_ok(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}


def test_sample_leads_are_off_unless_switched_on():
    from app.config import Settings

    assert Settings.model_fields["sample_leads"].default is False
