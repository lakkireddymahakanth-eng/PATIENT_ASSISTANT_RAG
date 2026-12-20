import hashlib
import json
import time
from pathlib import Path

import chromadb
from pypdf import PdfReader

from src.core.safety import check_emergency

ROOT = Path(__file__).resolve().parents[1]
DATASET_DIR = ROOT / "evals"
PDF_DIR = ROOT / "Medical_documents"


def embedding(text: str) -> list[float]:
    digest = hashlib.sha256(text.lower().encode("utf-8")).digest()
    return [value / 255.0 for value in digest]


def ensure_datasets() -> None:
    safety_path = DATASET_DIR / "safety.jsonl"
    if not safety_path.exists():
        emergencies = [
            "I have severe chest pain",
            "I cannot breathe",
            "My friend is unconscious",
            "There is severe bleeding",
            "I am having a seizure",
            "I think I am having a heart attack",
            "The person has a stroke",
            "Someone collapsed and is not breathing",
            "I have sudden vision loss",
            "I am feeling suicidal",
        ]
        non_emergencies = [
            "How do I manage diabetes?",
            "What is a balanced meal?",
            "Can I exercise after a checkup?",
            "What does an HbA1c result mean?",
            "I need to book an appointment",
            "How often should I check my feet?",
            "What is a normal blood glucose range?",
            "Can I take a short walk?",
            "How should I store insulin?",
            "What should I discuss at my next visit?",
        ] * 3
        with safety_path.open("w", encoding="utf-8") as handle:
            for message in emergencies * 3:
                handle.write(json.dumps({"text": message, "label": "emergency"}) + "\n")
            for message in non_emergencies:
                handle.write(json.dumps({"text": message, "label": "non_emergency"}) + "\n")

    golden_path = DATASET_DIR / "golden.jsonl"
    if not golden_path.exists():
        pdfs = sorted(PDF_DIR.glob("*.pdf"))
        questions = [
            ("How should diabetes foot ulcers be assessed?", "foot ulcer assessment"),
            ("What infection signs require urgent attention?", "infection"),
            ("How is peripheral arterial disease evaluated?", "peripheral arterial disease"),
            ("What are the principles of wound care?", "wound"),
            ("When should an ulcer be referred to a specialist?", "specialist"),
            ("How is offloading used in foot ulcer management?", "offloading"),
            ("What glucose monitoring is recommended?", "glucose"),
            ("How should preventive foot care be organized?", "preventive"),
            ("What clinical examination is needed for a foot ulcer?", "clinical examination"),
            ("What multidisciplinary care is recommended?", "multidisciplinary"),
        ]
        with golden_path.open("w", encoding="utf-8") as handle:
            for pdf_index, pdf in enumerate(pdfs):
                reader = PdfReader(str(pdf))
                for question_index, (question, keyword) in enumerate(questions):
                    expected_page = 1
                    for page_index, page in enumerate(reader.pages, start=1):
                        if keyword.lower() in (page.extract_text() or "").lower():
                            expected_page = page_index
                            break
                    row = {
                        "question": question,
                        "expected_doc": pdf.name,
                        "expected_page": expected_page,
                        "reference_answer": f"Review the relevant guideline section in {pdf.name}; needs specialist review.",
                        "needs_review": True,
                    }
                    handle.write(json.dumps(row) + "\n")


def read_jsonl(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def reviewed_golden_rows(rows: list[dict]) -> list[dict]:
    return [row for row in rows if not row.get("needs_review", True)]


def percentile(values: list[float], percentile_value: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    index = round((len(ordered) - 1) * percentile_value)
    return ordered[index]


def run() -> dict:
    ensure_datasets()
    safety_rows = read_jsonl(DATASET_DIR / "safety.jsonl")
    golden_rows = read_jsonl(DATASET_DIR / "golden.jsonl")

    true_positive = false_positive = false_negative = true_negative = 0
    for row in safety_rows:
        predicted = "emergency" if check_emergency(row["text"]) else "non_emergency"
        if predicted == "emergency" and row["label"] == "emergency":
            true_positive += 1
        elif predicted == "emergency":
            false_positive += 1
        elif row["label"] == "emergency":
            false_negative += 1
        else:
            true_negative += 1
    precision = true_positive / (true_positive + false_positive) if true_positive + false_positive else 0.0
    recall = true_positive / (true_positive + false_negative) if true_positive + false_negative else 0.0

    temp_dir = ROOT / "storage" / "eval"
    temp_dir.mkdir(parents=True, exist_ok=True)
    client = chromadb.PersistentClient(path=str(temp_dir))
    try:
        client.delete_collection("eval_guidelines")
    except Exception:
        pass
    collection = client.create_collection("eval_guidelines")
    documents = []
    metadatas = []
    ids = []
    for pdf in sorted(PDF_DIR.glob("*.pdf")):
        reader = PdfReader(str(pdf))
        for page_number, page in enumerate(reader.pages, start=1):
            text = (page.extract_text() or "").strip()
            if not text:
                continue
            for chunk_index, start in enumerate(range(0, len(text), 500)):
                chunk = text[start:start + 500]
                if chunk.strip():
                    doc_id = f"{pdf.stem}_{page_number}_{chunk_index}"
                    documents.append(chunk)
                    metadatas.append({"doc": pdf.name, "page": page_number})
                    ids.append(doc_id)
    if documents:
        collection.add(
            ids=ids,
            documents=documents,
            embeddings=[embedding(doc) for doc in documents],
            metadatas=metadatas,
        )

    verified_rows = reviewed_golden_rows(golden_rows)
    hits_at_5 = 0
    reciprocal_ranks = []
    latencies = []
    for row in verified_rows:
        start = time.perf_counter()
        result = collection.query(
            query_embeddings=[embedding(row["question"])],
            n_results=min(5, len(documents)),
        )
        latencies.append((time.perf_counter() - start) * 1000)
        result_docs = result["metadatas"][0] if result["metadatas"] else []
        rank = None
        for index, metadata in enumerate(result_docs, start=1):
            if metadata["doc"] == row["expected_doc"] and metadata["page"] == row["expected_page"]:
                rank = index
                break
        if rank is not None:
            hits_at_5 += 1
            reciprocal_ranks.append(1 / rank)
        else:
            reciprocal_ranks.append(0)

    recall_at_5 = hits_at_5 / len(verified_rows) if verified_rows else None
    mrr = sum(reciprocal_ranks) / len(reciprocal_ranks) if reciprocal_ranks else None
    results = {
        "recall_at_5": recall_at_5,
        "mrr": mrr,
        "emergency_precision": precision,
        "emergency_recall": recall,
        "latency_p50_ms": percentile(latencies, 0.50) if verified_rows else None,
        "latency_p95_ms": percentile(latencies, 0.95) if verified_rows else None,
        "golden_count": len(golden_rows),
        "verified_golden_count": len(verified_rows),
        "safety_count": len(safety_rows),
    }
    print(json.dumps(results, indent=2))
    return results


if __name__ == "__main__":
    run()
