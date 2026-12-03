
from urllib import response

import pytest



@pytest.mark.parametrize(
    "question, expected_keyword",
    [
        ("How can I enable SSL?", "SSL"),
        ("How do I connect my domain?", "DNS"),
        ("How can I reset my password?", "password"),
        ("How do I configure my email?", "Sorry"),
    ]
)
def test_chat_returns_expected_answer(question, expected_keyword, client):
    response = client.post(
        "/chat",
        json={"question": question}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["question"] == question
    assert expected_keyword.lower() in data["answer"].lower()


def test_chat_returns_correct_response_structure(client):
    response = client.post(
        "/chat",
        json={"question": "How can I enable SSL?"}
    )

    assert response.status_code == 200

    data = response.json()

    assert "question" in data
    assert "answer" in data
    assert isinstance(data["question"], str)
    assert isinstance(data["answer"], str)



def test_chat_rejects_short_question(client):
    response = client.post(
        "/chat",
        json={"question": "Hi"}
    )

    assert response.status_code == 422

    data = response.json()

    assert "detail" in data
    assert isinstance(data["detail"], list)

    error = data["detail"][0]

    assert error["loc"] == ["body", "question"]
    assert error["type"] == "string_too_short"
    assert error["msg"] == "String should have at least 3 characters"


def test_chat_rejects_empty_question(client):
    response = client.post(
        "/chat",
        json={"question": ""}
    )

    assert response.status_code == 422

    data = response.json()

    assert "detail" in data
    error = data["detail"][0]

    assert error["loc"] == ["body", "question"]
    assert error["type"] == "string_too_short"

def test_chat_rejects_missing_question(client):
    response = client.post(
        "/chat",
        json={}
    )

    assert response.status_code == 422

    data = response.json()

    assert "detail" in data
    error = data["detail"][0]

    assert error["loc"] == ["body", "question"]
    assert error["type"] == "missing"
    assert error["msg"] == "Field required"

def test_chat_rejects_invalid_data_type(client):
    response = client.post(
        "/chat",
        json={"question": 12345}
    )

    assert response.status_code == 422

    data = response.json()

    assert "detail" in data
    error = data["detail"][0]

    assert error["loc"] == ["body", "question"]
    assert error["type"] == "string_type"
    assert error["msg"] == "Input should be a valid string"

def test_chat_accepts_maximum_length_question(client):
    response = client.post(
        "/chat",
        json={"question": "x" * 500}
    )

    assert response.status_code == 200


def test_chat_rejects_question_exceeding_maximum_length(client):
    response = client.post(
        "/chat",
        json={"question": "x" * 501}
    )

    assert response.status_code == 422
    data = response.json()
    error = data["detail"][0]

    assert error["loc"] == ["body", "question"]
    assert error["type"] == "string_too_long"