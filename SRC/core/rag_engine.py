from collections.abc import Callable, Iterable
from pathlib import Path

import chromadb
import ollama

from src.config.settings import settings


def chunk_text(text, chunk_size=400, overlap=50):

    chunks = []
    start = 0

    while start < len(text):

        end = start + chunk_size
        chunk = text[start:end]

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


class RAGEngine:
    def __init__(
        self,
        chroma_path: str | Path | None = None,
        embed_fn: Callable[[str], list[float]] | None = None,
        llm_chat_fn: Callable[..., Iterable[dict]] | None = None,
        client=None,
    ):
        persist_path = Path(chroma_path or settings.chroma_persist_dir)
        persist_path.mkdir(parents=True, exist_ok=True)
        self.client = client or chromadb.PersistentClient(path=str(persist_path))
        self.embed_fn = embed_fn
        self.llm_chat_fn = llm_chat_fn

        # Separate knowledge sources
        self.guideline_collection = self.client.get_or_create_collection(
            name="medical_guidelines"
        )

        self.report_collection = self.client.get_or_create_collection(
            name="patient_reports"
        )

    def embed_text(self, text: str):
        if self.embed_fn is not None:
            return self.embed_fn(text)
        response = ollama.embeddings(
            model=settings.embedding_model,
            prompt=text
        )

        return response["embedding"]

    # -----------------------------
    # Index medical guideline docs
    # -----------------------------
    def index_documents(self, folder_path="Medical_documents"):
        for file in sorted(Path(folder_path).iterdir()):
            if not file.is_file() or file.suffix.lower() not in {".txt", ".pdf"}:
                continue
            if file.suffix.lower() == ".pdf":
                content = self._read_pdf(file)
            else:
                content = file.read_text(encoding="utf-8")

            chunks = chunk_text(content)

            for i, chunk in enumerate(chunks):

                if not chunk.strip():
                    continue

                embedding = self.embed_text(chunk)

                doc_id = f"{file.stem}_{i}"

                try:
                    self.guideline_collection.delete(ids=[doc_id])
                except:
                    pass

                self.guideline_collection.add(
                    documents=[chunk],
                    embeddings=[embedding],
                    ids=[doc_id]
                )

        print("Medical guidelines indexed")

    @staticmethod
    def _read_pdf(file: Path) -> str:
        try:
            from pypdf import PdfReader
        except ImportError as exc:
            raise RuntimeError("pypdf is required to index PDF guideline documents") from exc
        reader = PdfReader(str(file))
        return "\n".join(page.extract_text() or "" for page in reader.pages)

    # -----------------------------
    # Index uploaded patient report
    # -----------------------------
    def index_patient_report(self, patient_id, text):

        chunks = chunk_text(text)

        for i, chunk in enumerate(chunks):

            if not chunk.strip():
                continue

            embedding = self.embed_text(chunk)

            doc_id = f"{patient_id}_report_{i}"

            self.report_collection.add(
                documents=[chunk],
                embeddings=[embedding],
                ids=[doc_id]
            )

        print("Patient report indexed")

    # -----------------------------
    # Multi-source retrieval
    # -----------------------------
    def retrieve(self, query: str, n_results=3):

        query_embedding = self.embed_text(query)

        guideline_results = self.guideline_collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )

        report_results = self.report_collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )

        docs = []

        # Medical guidelines
        if guideline_results["documents"]:
            for doc in guideline_results["documents"][0]:

                docs.append({
                    "source": "medical_guideline",
                    "content": doc
                })

        # Patient reports
        if report_results["documents"]:
            for doc in report_results["documents"][0]:

                docs.append({
                    "source": "patient_report",
                    "content": doc
                })

        return docs