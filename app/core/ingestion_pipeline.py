from app.ingestion.loader import read_file
from app.chunking.chunking import chunk_text
from app.embeddings.embedder import generate_embedder
from app.storage.vector_store import store_embeddings_in_chromaDB

def run_ingestion_pipeline(file_path :str) -> dict:

    extraction_result = read_file(file_path)

    if not extraction_result["success"]:
        return {
            "success" : False,
            "file_name" : extraction_result["file_name"],
            "chunks_stored" : 0,
            "error" : extraction_result["error"]
        }

    content = extraction_result["content"]

    chunks = chunk_text(content)

    if not chunks:
        return {
            "success" : False,
            "file_name" : extraction_result["file_name"],
            "chunks_stored" : 0,
            "error" : "Document contains no text"
        }

    embeddings = generate_embedder(chunks)

    storage_result = store_embeddings_in_chromaDB(
        chunks,
        embeddings,
        file_path
    )

    return {
        "success": storage_result["success"],
        "file_name": storage_result["file_name"],
        "chunks_stored": storage_result.get("chunks_stored", 0),
        "document_id": storage_result.get("document_id"),
        "error": storage_result.get("error")
    }