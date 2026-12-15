import argparse
from collections.abc import Iterable

from src.main import ask_question
from src.services.patient_service import ensure_runtime_state, load_patient


def stream_answer(patient_id: str, question: str) -> str:
    return "".join(chunk for chunk in ask_question(patient_id, question))


def repl(patient_id: str) -> None:
    ensure_runtime_state()
    patient = load_patient(patient_id)
    if patient is None:
        raise SystemExit(f"Patient ID {patient_id} not found.")

    print(f"Patient loaded: {patient['name']} ({patient_id})")
    print("Type 'exit' or 'quit' to leave.")
    while True:
        try:
            question = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if question.lower() in {"exit", "quit"}:
            break
        if question:
            print(stream_answer(patient_id, question))


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Patient Assistant CLI")
    parser.add_argument("patient_id", nargs="?", help="Patient ID, for example P001")
    parser.add_argument("-q", "--question", help="Ask one question and exit")
    args = parser.parse_args(list(argv) if argv is not None else None)

    if not args.patient_id:
        parser.error("patient_id is required")
    if args.question:
        print(stream_answer(args.patient_id, args.question))
        return 0
    repl(args.patient_id)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())