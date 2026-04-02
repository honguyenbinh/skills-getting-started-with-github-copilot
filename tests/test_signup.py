from urllib.parse import quote


def signup_path(activity_name):
    return f"/activities/{quote(activity_name, safe='')}/signup"


def test_signup_success_adds_participant(client):
    activity_name = "Chess Club"
    email = "newstudent@mergington.edu"

    response = client.post(signup_path(activity_name), params={"email": email})

    assert response.status_code == 200
    assert response.json() == {"message": f"Signed up {email} for {activity_name}"}

    activities_response = client.get("/activities")
    participants = activities_response.json()[activity_name]["participants"]
    assert email in participants


def test_signup_duplicate_participant_returns_400(client):
    activity_name = "Chess Club"
    existing_email = "michael@mergington.edu"

    response = client.post(signup_path(activity_name), params={"email": existing_email})

    assert response.status_code == 400
    assert response.json() == {"detail": "Student already signed up"}


def test_signup_unknown_activity_returns_404(client):
    response = client.post(signup_path("Unknown Club"), params={"email": "student@mergington.edu"})

    assert response.status_code == 404
    assert response.json() == {"detail": "Activity not found"}


def test_signup_without_email_returns_422(client):
    response = client.post(signup_path("Chess Club"))

    assert response.status_code == 422
