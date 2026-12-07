"""Backend tests for the Mergington High School API (AAA pattern)."""

from fastapi.testclient import TestClient

from src.app import app

client = TestClient(app)


def test_get_activities_returns_all_activities():
    # Arrange
    expected_count = 9

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert len(response.json()) == expected_count


def test_signup_for_activity_succeeds():
    # Arrange
    email = "newstudent@mergington.edu"

    # Act
    response = client.post("/activities/Chess Club/signup", params={"email": email})

    # Assert
    assert response.status_code == 200
    assert email in response.json()["message"]


def test_signup_twice_is_rejected():
    # Arrange
    email = "twice@mergington.edu"
    client.post("/activities/Gym Class/signup", params={"email": email})

    # Act
    response = client.post("/activities/Gym Class/signup", params={"email": email})

    # Assert
    assert response.status_code == 400


def test_signup_for_unknown_activity_returns_404():
    # Arrange
    email = "someone@mergington.edu"

    # Act
    response = client.post(
        "/activities/Underwater Basket Weaving/signup", params={"email": email}
    )

    # Assert
    assert response.status_code == 404


def test_unregister_participant_succeeds():
    # Arrange
    email = "leaving@mergington.edu"
    client.post("/activities/Debate Team/signup", params={"email": email})

    # Act
    response = client.delete(
        "/activities/Debate Team/participants", params={"email": email}
    )

    # Assert
    assert response.status_code == 200
    activities = client.get("/activities").json()
    assert email not in activities["Debate Team"]["participants"]


def test_root_redirects_to_homepage():
    # Arrange / Act
    response = client.get("/", follow_redirects=False)

    # Assert
    assert response.status_code in (200, 307)
