import json

from src.services import patient_service


def test_ensure_runtime_state_copies_examples(tmp_path, monkeypatch):
    (tmp_path / "patients.example.json").write_text(
        json.dumps([{"id": "PTEST", "name": "Synthetic Patient"}]),
        encoding="utf-8",
    )
    monkeypatch.setattr(patient_service.settings, "data_dir", tmp_path)

    patient_service.ensure_runtime_state()

    assert (tmp_path / "patients.json").exists()


def test_load_patient_returns_matching_record(tmp_path, monkeypatch):
    patients = [{"id": "PTEST", "name": "Synthetic Patient", "age": 40}]
    (tmp_path / "patients.json").write_text(json.dumps(patients), encoding="utf-8")
    monkeypatch.setattr(patient_service.settings, "data_dir", tmp_path)

    assert patient_service.load_patient("PTEST")["name"] == "Synthetic Patient"


def test_load_patient_returns_none_for_unknown_id(tmp_path, monkeypatch):
    (tmp_path / "patients.json").write_text("[]", encoding="utf-8")
    monkeypatch.setattr(patient_service.settings, "data_dir", tmp_path)
    assert patient_service.load_patient("UNKNOWN") is None


def test_patient_to_context_has_no_placeholder_data_for_missing_patient():
    assert patient_service.patient_to_context(None) == "No patient data available."


def test_patient_to_context_formats_known_fields():
    patient = {
        "name": "Synthetic Patient",
        "age": 40,
        "condition": "Example condition",
        "allergies": ["Example allergy"],
        "medications": ["Example medication"],
        "last_visit": {
            "doctor_notes": "Synthetic note",
            "diet_plan": "Synthetic diet",
            "follow_up": "2027-01-01",
        },
    }
    context = patient_service.patient_to_context(patient)
    assert "Synthetic Patient" in context
    assert "Example allergy" in context
