import pytest

from src.core.safety import check_emergency, check_high_risk


@pytest.mark.parametrize(
    "message",
    [
        "I have severe chest pain",
        "I cannot breathe",
        "I can't breathe",
        "There is difficulty breathing",
        "The person is unconscious",
        "I am having a seizure",
        "She is having a heart attack",
        "There is severe bleeding",
        "I think this is a stroke",
        "Someone collapsed and is not breathing",
        "I feel suicidal",
        "I have sudden vision loss",
    ],
)
def test_emergency_messages_are_detected(message):
    assert check_emergency(message)


@pytest.mark.parametrize(
    "message",
    [
        "What does my diabetes report mean?",
        "How should I plan a balanced meal?",
        "Can I walk for 20 minutes?",
        "My last HbA1c was in range",
        "I need help booking a checkup",
        "How can I manage a mild headache?",
        "What is the follow-up date?",
    ],
)
def test_non_emergency_messages_are_not_detected(message):
    assert not check_emergency(message)


def test_high_risk_detection():
    assert check_high_risk("I have severe pain")
    assert not check_high_risk("I have mild pain")
