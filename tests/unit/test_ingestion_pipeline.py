import pytest
import app.core.ingestion_pipeline as pipeline


# test document 
def test_ingestion_pipeline(monkeypatch):

    monkeypatch.setattr(
        pipeline,
        "read_file",
        lambda path: {
            "success": True,
            "file_name": "python.txt",
            "content": "Python is a programming language."
        }
    )

    # Mock chunking
    monkeypatch.setattr(
        pipeline,
        "chunk_text",
        lambda content: ["Python is a programming language."]
    )

    # Mock embedding generation
    monkeypatch.setattr(
        pipeline,
        "generate_embedder",
        lambda chunks: [[0.1, 0.2, 0.3]]
    )

    # Mock ChromaDB storage
    monkeypatch.setattr(
        pipeline,
        "store_embeddings_in_chromaDB",
        lambda chunks, embeddings, file_path: {
            "success": True,
            "file_name": "python.txt",
            "chunks_stored": 1,
            "document_id": "test-document-id",
            "error": None
        }
    )

    result = pipeline.run_ingestion_pipeline("python.txt")

    assert result["success"] is True
    assert result["file_name"] == "python.txt"
    assert result["chunks_stored"] == 1
    assert result["document_id"] == "test-document-id"
    assert result["error"] is None


# real document
def test_real_document_ingestion():

    result = pipeline.run_ingestion_pipeline(
        "./tests/test_files/sample.txt"
    )

    assert result["success"] is True
    assert result["file_name"] == "sample.txt"
    assert result["chunks_stored"] > 0
    assert result["error"] is None

# missing documnent
def test_missing_document():

    result = pipeline.run_ingestion_pipeline(
        "./tests/test_files/nonexistent.txt"
    )

    assert result["success"] is False
    assert result["file_name"] == "nonexistent.txt"
    assert result["chunks_stored"] == 0
    assert result["error"] == "File does not exist"

# empty document
def test_empty_document(monkeypatch):

    monkeypatch.setattr(
        pipeline,
        "read_file",
        lambda path: {
            "success": True,
            "file_name": "empty.txt",
            "content": ""
        }
    )

    result = pipeline.run_ingestion_pipeline("empty.txt")

    assert result["success"] is False
    assert result["file_name"] == "empty.txt"
    assert result["chunks_stored"] == 0
    assert result["error"] == "Document contains no text"


# storage failure

def test_storage_failure(monkeypatch):

    monkeypatch.setattr(
        pipeline,
        "read_file",
        lambda path: {
            "success": True,
            "file_name": "python.txt",
            "content": "Python is a programming language."
        }
    )

    monkeypatch.setattr(
        pipeline,
        "chunk_text",
        lambda content: ["Python is a programming language."]
    )

    monkeypatch.setattr(
        pipeline,
        "generate_embedder",
        lambda chunks: [[0.1, 0.2, 0.3]]
    )

    monkeypatch.setattr(
        pipeline,
        "store_embeddings_in_chromaDB",
        lambda chunks, embeddings, file_path: {
            "success": False,
            "file_name": "python.txt",
            "chunks_stored": 0,
            "document_id": None,
            "error": "Database storage failed."
        }
    )

    result = pipeline.run_ingestion_pipeline("python.txt")

    assert result["success"] is False
    assert result["chunks_stored"] == 0
    assert result["error"] == "Database storage failed."