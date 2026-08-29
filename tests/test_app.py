from fastapi.testclient import TestClient

from src.app import app

client = TestClient(app)


def test_unregister_participant_successfully():
    activity_name = "Chess Club"
    email = "michael@mergington.edu"

    response = client.delete(f"/activities/{activity_name}/participants/{email}")

    assert response.status_code == 200
    assert response.json()["message"] == f"Unregistered {email} from {activity_name}"

    updated = client.get("/activities").json()
    assert email not in updated[activity_name]["participants"]


def test_unregister_participant_not_found():
    response = client.delete("/activities/Chess Club/participants/not-a-member@example.com")

    assert response.status_code == 404
    assert response.json()["detail"] == "Participant not found"
