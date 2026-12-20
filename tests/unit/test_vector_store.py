# vector storage test

from app.storage.vector_store import store_embeddings_in_chromaDB
import app.storage.vector_store as vector_store_module
import numpy as np
import pytest

@pytest.fixture
def temporary_collection(tmp_path, monkeypatch):

    client = vector_store_module.chromadb.PersistentClient(
        path=str(tmp_path / "test_db")
    )

    monkeypatch.setattr(
        vector_store_module,
        "get_chormaDB_client",
        lambda:client
    )

    return client.get_or_create_collection(
        name=vector_store_module.COLLECTION_NAME
    )

def test_vector_store(temporary_collection):

    chunks = [
        "Python is a programming language.",
        "Machine learning uses algorithms."
    ]

    embeddings = np.array([
        [0.12, 0.34, 0.56],
        [0.45, 0.23, 0.67]
    ])

    result = store_embeddings_in_chromaDB(
        chunks,
        embeddings,
        "test.txt"
    )

    assert result["success"] is True
    assert result["file_name"] == "test.txt"
    
    assert result["chunks_stored"] == len(chunks)
    assert result["document_id"] is not None

    # Verify actual database storage
    stored_data = temporary_collection.get(
        where={"document_id": result["document_id"]}
    )

    assert len(stored_data["documents"]) == len(chunks)
    assert stored_data["documents"] == chunks
