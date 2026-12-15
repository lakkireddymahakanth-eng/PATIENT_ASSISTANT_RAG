import json

from src.config.settings import settings


def ensure_runtime_state() -> None:
    settings.data_dir.mkdir(parents=True, exist_ok=True)
    for example_path in settings.data_dir.glob("*.example.json"):
        real_path = settings.data_dir / example_path.name.replace(".example.json", ".json")
        if not real_path.exists():
            real_path.write_text(example_path.read_text(encoding="utf-8"), encoding="utf-8")


def load_patient(patient_id: str):
    ensure_runtime_state()
    path = settings.data_dir / "patients.json"
    with path.open("r", encoding="utf-8") as f:
        patients = json.load(f)

    for patient in patients:
        if patient["id"] == patient_id:
            return patient

    return None


def patient_to_context(patient: dict) -> str:
    if not patient:
        return "No patient data available."

    return f"""
Patient Name: {patient['name']}
Age: {patient['age']}
Condition: {patient['condition']}
Allergies: {', '.join(patient['allergies']) if patient['allergies'] else 'None'}
Medications: {', '.join(patient['medications'])}

Doctor Notes:
{patient['last_visit']['doctor_notes']}

Diet Plan:
{patient['last_visit']['diet_plan']}

Follow-up Date:
{patient['last_visit']['follow_up']}
""".strip()