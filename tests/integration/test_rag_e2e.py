
from app.core.ingestion_pipeline import run_ingestion_pipeline
from app.core.rag_pipeline import run_rag_pipeline
from app.storage.vector_store import (
    get_chormaDB_client,
    COLLECTION_NAME
)

SAMPLE_FILE = "./tests/test_files/sample.txt"


def test_document_to_answer():

    # Ingest the actual document
    ingestion_result = run_ingestion_pipeline(SAMPLE_FILE)

    assert ingestion_result["success"] is True
    assert ingestion_result["chunks_stored"] > 0

    document_id = ingestion_result["document_id"]

    collection = get_chormaDB_client().get_collection(
        name=COLLECTION_NAME
    )

    try:
        # Ask a question using the ingested document
        result = run_rag_pipeline(
            user_query="What is Artificial Intelligence?",
            provider="groq"
        )

        result_2 = run_rag_pipeline(
            user_query= "what is overfitting in machine learning?",
            provider= "groq"
        )

        assert result["success"] is True
        assert result["answer"]
        assert len(result["sources"]) > 0

        assert result_2["success"] is True
        assert result_2["answer"]
        assert len(result_2["sources"]) > 0

        print("\nGenerated answer:", result["answer"])
        print("Sources:", result["sources"])

        print("\nGenerated answer:", result_2["answer"])
        print("Sources:", result_2["sources"])

        # Step 4: Test an unrelated question
        result_3 = run_rag_pipeline(
            user_query="Who won the FIFA World Cup in 2022?",
            provider="groq"
        )

        print("\nUnrelated question answer:", result_3["answer"])

    
    finally:
        # Step 3: Clean up the test document
        collection.delete(
            where={"document_id": document_id}
        )

