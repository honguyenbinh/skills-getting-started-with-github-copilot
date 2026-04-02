def test_get_activities_returns_expected_shape(client):
    response = client.get("/activities")

    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, dict)
    assert "Chess Club" in data

    sample_activity = data["Chess Club"]
    expected_keys = {"description", "schedule", "max_participants", "participants"}
    assert expected_keys.issubset(sample_activity.keys())
    assert isinstance(sample_activity["participants"], list)
