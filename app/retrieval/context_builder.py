def build_context(retrieval_result : dict) -> str:
    documents = retrieval_result["documents"][0]
    metadatas = retrieval_result["metadatas"][0]

    context_parts = []

    for document, metadata in zip(documents, metadatas):
        source = metadata.get("source","unknown")

        context_parts.append(
            f"source: {source}\n{document}"
        )

    return "\n\n".join(context_parts)