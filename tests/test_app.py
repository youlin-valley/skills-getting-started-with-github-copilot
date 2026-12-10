"""Tests for the Mergington High School activities API."""

from fastapi.testclient import TestClient

from src.app import activities, app

client = TestClient(app)


def test_get_activities_returns_all_activities():
    # Arrange
    expected_names = set(activities.keys())

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert set(response.json().keys()) == expected_names
    assert len(response.json()) >= 9


def test_signup_for_activity_adds_participant():
    # Arrange
    email = "newstudent@mergington.edu"
    if email in activities["Chess Club"]["participants"]:
        activities["Chess Club"]["participants"].remove(email)

    # Act
    response = client.post("/activities/Chess Club/signup", params={"email": email})

    # Assert
    assert response.status_code == 200
    assert email in activities["Chess Club"]["participants"]


def test_signup_duplicate_participant_is_rejected():
    # Arrange
    email = "duplicate@mergington.edu"
    if email not in activities["Chess Club"]["participants"]:
        activities["Chess Club"]["participants"].append(email)

    # Act
    response = client.post("/activities/Chess Club/signup", params={"email": email})

    # Assert
    assert response.status_code == 400
    assert activities["Chess Club"]["participants"].count(email) == 1


def test_signup_for_unknown_activity_returns_404():
    # Arrange
    email = "student@mergington.edu"

    # Act
    response = client.post("/activities/Unknown Activity/signup", params={"email": email})

    # Assert
    assert response.status_code == 404


def test_unregister_from_activity_removes_participant():
    # Arrange
    email = "leaving@mergington.edu"
    if email not in activities["Chess Club"]["participants"]:
        activities["Chess Club"]["participants"].append(email)

    # Act
    response = client.delete("/activities/Chess Club/unregister", params={"email": email})

    # Assert
    assert response.status_code == 200
    assert email not in activities["Chess Club"]["participants"]


def test_unregister_unknown_participant_returns_404():
    # Arrange
    email = "ghost@mergington.edu"
    if email in activities["Chess Club"]["participants"]:
        activities["Chess Club"]["participants"].remove(email)

    # Act
    response = client.delete("/activities/Chess Club/unregister", params={"email": email})

    # Assert
    assert response.status_code == 404
