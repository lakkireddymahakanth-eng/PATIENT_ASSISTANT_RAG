"""Persist lightweight provenance records for data indexed by the RAG pipeline."""

import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from src.config.settings import settings


def _registry_path() -> Path:
    return Path(settings.data_dir) / "ingestion_records.json"


def list_ingestions() -> list[dict]:
    path = _registry_path()
    if not path.exists():
        return []
    try:
        records = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    return records if isinstance(records, list) else []


def record_ingestion(
    *,
    source_name: str,
    source_type: str,
    collection: str,
    chunk_count: int,
    patient_id: str | None = None,
    ingestion_id: str | None = None,
) -> str:
    """Append a successful ingestion summary and return its stable graph ID."""
    ingestion_id = ingestion_id or str(uuid4())
    record = {
        "ingestion_id": ingestion_id,
        "source_name": source_name,
        "source_type": source_type,
        "collection": collection,
        "chunk_count": chunk_count,
        "patient_id": patient_id,
        "ingested_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "status": "completed",
    }
    path = _registry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    records = list_ingestions()
    records.append(record)
    path.write_text(json.dumps(records, indent=2), encoding="utf-8")
    return ingestion_id
