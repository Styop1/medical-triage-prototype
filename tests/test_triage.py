
from fastapi.testclient import TestClient
from app.main import app
from app.triage import analyze

client = TestClient(app)


# =========================
# 1. BASIC TRIAGE TESTS
# =========================

def test_english_emergency():
    r = analyze("I have severe chest pain and difficulty breathing")

    assert r["detected_language"] == "en"
    assert r["priority"] == "P1"
    assert r["booking_allowed"] is False
    assert r["staff_alert"] is True


def test_russian_symptoms():
    r = analyze("У меня болит голова и высокая температура")

    assert r["detected_language"] == "ru"
    assert r["priority"] == "P2"


def test_armenian_emergency():
    r = analyze("Կրծքավանդակում ուժեղ ցավ ունեմ, դժվարությամբ եմ շնչում")

    assert r["detected_language"] == "hy"
    assert r["priority"] == "P1"


def test_unknown_is_not_low_risk():
    r = analyze("Something feels strange")

    assert r["priority"] == "UNASSESSED"
    assert r["staff_alert"] is True
    assert r["booking_allowed"] is False


# =========================
# 2. NEGATION TESTS
# =========================

def test_english_negation():
    r = analyze("I do not have chest pain")

    assert r["recognized_symptoms"] == []
    assert r["priority"] == "UNASSESSED"


def test_russian_negation():
    r = analyze("У меня нет боли в груди")

    assert r["recognized_symptoms"] == []
    assert r["priority"] == "UNASSESSED"


def test_armenian_negation():
    r = analyze("Կրծքավանդակում ցավ չունեմ")

    assert r["recognized_symptoms"] == []
    assert r["priority"] == "UNASSESSED"


def test_russian_mixed_negation():
    r = analyze("У меня нет боли в груди, но мне трудно дышать")

    keys = [s["key"] for s in r["recognized_symptoms"]]

    assert "chest_pain" not in keys
    assert "difficulty_breathing" in keys
    assert r["priority"] == "P1"


def test_armenian_mixed_negation():
    r = analyze(
        "Կրծքավանդակում ցավ ունեմ, բայց դժվարությամբ չեմ շնչում"
    )

    keys = [s["key"] for s in r["recognized_symptoms"]]

    assert "chest_pain" in keys
    assert "difficulty_breathing" not in keys
    assert r["priority"] == "P1"


# =========================
# 3. ADDITIONAL TRIAGE TESTS
# =========================

def test_empty_input():
    r = analyze("")

    assert "error" in r


def test_whitespace_input():
    r = analyze("   ")

    assert "error" in r


def test_child_under_three_with_fever():
    r = analyze("У меня температура", age=2)

    assert r["priority"] == "P2"
    assert r["booking_allowed"] is False
    assert r["staff_alert"] is True


def test_armenian_difficulty_breathing():
    r = analyze("Ունեմ կրծքավանդակի ցավ և դժվարանում եմ շնչել")

    keys = [s["key"] for s in r["recognized_symptoms"]]

    assert "chest_pain" in keys
    assert "difficulty_breathing" in keys
    assert r["priority"] == "P1"


def test_throat_pain():
    r = analyze("I have a sore throat")

    assert r["priority"] == "P3"
    assert r["booking_allowed"] is True
    assert r["staff_alert"] is False


# =========================
# 4. API TESTS
# =========================

def test_api_health():
    r = client.get("/health")

    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_api_triage():
    r = client.post(
        "/triage",
        json={"symptoms": "У меня болит горло"}
    )

    assert r.status_code == 200
    assert r.json()["detected_language"] == "ru"


def test_api_empty_symptoms():
    r = client.post(
        "/triage",
        json={"symptoms": ""}
    )

    assert r.status_code == 422


def test_api_invalid_age():
    r = client.post(
        "/triage",
        json={"symptoms": "headache", "age": 150}
    )

    assert r.status_code == 422
