import pytest
import numpy as np
import app.retrieval.retrieval as retrieval
import chromadb


@pytest.fixture
def temporary_collection(tmp_path):

    client = chromadb.PersistentClient(
        path=str(tmp_path / "test_db")
    )

    collection = client.get_or_create_collection(
        name = retrieval.COLLECTION_NAME
    )

    # Insert sample documents and embeddings
    collection.add(
        ids=["1", "2", "3"],
        documents=[
            "Python is a programming language.",
            "Machine learning uses algorithms.",
            "SQL manages relational databases."
        ],
        embeddings=[
            [0.12, 0.34, 0.56],
            [0.45, 0.23, 0.67],
            [0.67, 0.11, 0.32]
        ],
        metadatas=[
            {"source": "python.txt"},
            {"source": "ml.txt"},
            {"source": "sql.txt"}
        ]
    )

    return collection


def test_semantic_retrieval(temporary_collection, monkeypatch):

    # Mock query embedding generation
    monkeypatch.setattr(
        retrieval,
        "generate_embedder",
        lambda query: np.array([0.45, 0.23, 0.67])
    )

    # Use temporary test collection
    monkeypatch.setattr(
        retrieval,
        "get_collection",
        lambda: temporary_collection
    )

    result = retrieval.semantic_retrieval(
        "What is machine learning?"
    )

    assert result is not None
    assert len(result["documents"][0]) == 3
    assert len(result["metadatas"][0]) == 3
    assert len(result["distances"][0]) == 3

    assert result["documents"][0][0] == (
        "Machine learning uses algorithms."
    )

    print(result)