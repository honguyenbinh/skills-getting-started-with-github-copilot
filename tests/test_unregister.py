from urllib.parse import quote


def participants_path(activity_name):
    return f"/activities/{quote(activity_name, safe='')}/participants"


def test_unregister_success_removes_participant(client):
    activity_name = "Chess Club"
    email = "michael@mergington.edu"

    response = client.delete(participants_path(activity_name), params={"email": email})

    assert response.status_code == 200
    assert response.json() == {"message": f"Unregistered {email} from {activity_name}"}

    activities_response = client.get("/activities")
    participants = activities_response.json()[activity_name]["participants"]
    assert email not in participants


def test_unregister_unknown_activity_returns_404(client):
    response = client.delete(participants_path("Unknown Club"), params={"email": "student@mergington.edu"})

    assert response.status_code == 404
    assert response.json() == {"detail": "Activity not found"}


def test_unregister_missing_participant_returns_404(client):
    response = client.delete(participants_path("Chess Club"), params={"email": "absent@mergington.edu"})

    assert response.status_code == 404
    assert response.json() == {"detail": "Participant not found in this activity"}


def test_unregister_without_email_returns_422(client):
    response = client.delete(participants_path("Chess Club"))

    assert response.status_code == 422
