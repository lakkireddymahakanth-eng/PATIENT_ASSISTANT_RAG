import hashlib

from src.core.rag_engine import RAGEngine, chunk_text


def fake_embedding(text: str) -> list[float]:
    digest = hashlib.sha256(text.lower().encode()).digest()
    return [byte / 255.0 for byte in digest] * 2


def test_chunk_text_preserves_overlap():
    chunks = chunk_text("abcdefghij", chunk_size=6, overlap=2)
    assert chunks == ["abcdef", "efghij", "ij"]


def test_rag_engine_indexes_and_retrieves_from_temp_chroma(tmp_path):
    engine = RAGEngine(chroma_path=tmp_path, embed_fn=fake_embedding)
    engine.index_patient_report("PTEST", "Synthetic diabetes report; glucose is normal.")

    results = engine.retrieve("synthetic diabetes glucose", n_results=1)

    assert results
    assert results[0]["source"] == "patient_report"
    assert "glucose" in results[0]["content"].lower()


def test_retrieve_returns_empty_before_documents_are_indexed(tmp_path):
    engine = RAGEngine(chroma_path=tmp_path, embed_fn=fake_embedding)
    assert engine.retrieve("anything", n_results=1) == []


def test_guideline_index_records_one_based_source_page(tmp_path, monkeypatch):
    documents = tmp_path / "documents"
    documents.mkdir()
    (documents / "guide.pdf").write_bytes(b"stub")
    monkeypatch.setattr(
        RAGEngine, "_read_pdf_pages", staticmethod(lambda _file: ["page one", "page two"])
    )
    engine = RAGEngine(chroma_path=tmp_path / "chroma", embed_fn=fake_embedding)

    engine.index_documents(documents)
    stored = engine.guideline_collection.get(include=["metadatas"])

    assert [metadata["page"] for metadata in stored["metadatas"]] == [1, 2]
