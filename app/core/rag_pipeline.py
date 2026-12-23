
from app.retrieval.retrieval import semantic_retrieval
from app.retrieval.context_builder import build_context
from app.llm.prompt_builder import build_prompt
from app.llm.llm_client import llm_client


def run_rag_pipeline(
    user_query: str,
    provider: str = "groq",
    model: str | None = None
) -> dict:

    # Step 1: Validate user query
    if not user_query or not user_query.strip():
        raise ValueError("User query cannot be empty.")

    # Step 2: Retrieve relevant document chunks
    retrieval_result = semantic_retrieval(user_query)

    documents = retrieval_result.get("documents", [[]])[0]
    metadatas = retrieval_result.get("metadatas", [[]])[0]

    # Step 3: Handle empty retrieval results
    if not documents:
        return {
            "success": False,
            "answer": "No relevant documents were found.",
            "sources": [],
            "error": "No relevant documents found."
        }

    # Step 4: Build document context
    document_context = build_context(retrieval_result)

    # Step 5: Build LLM prompt
    messages = build_prompt(
        user_query,
        document_context
    )

    # Step 6: Generate answer using selected LLM
    answer = llm_client(
        messages=messages,
        provider=provider,
        model=model
    )

    # Step 7: Extract unique source filenames
    sources = list({
        metadata.get("source", "unknown")
        for metadata in metadatas
        if metadata
    })

    # Step 8: Return structured response
    return {
        "success": True,
        "answer": answer,
        "sources": sources,
        "error": None
    }
