import pytest
import app.core.rag_pipeline as pipeline

def test_run_rag_pipeline(monkeypatch):

    # retrieval
    monkeypatch.setattr(
        pipeline,
        "semantic_retrieval",
        lambda query: {
            "documents": [["Python is a programming language."]],
            "metadatas": [[{"source": "python.txt"}]]
        }
    )

    # prompt builder
    monkeypatch.setattr(
        pipeline,
        "build_context",
        lambda result: "Python is a programming language."
    )

    # LLM — ADD THIS
    monkeypatch.setattr(
        pipeline,
        "llm_client",
        lambda messages, provider, model: "Python is a programming language."
    )



    result = pipeline.run_rag_pipeline("What is Python?")

    assert result["success"] is True
    assert result["answer"] == "Python is a programming language."
    assert result["sources"] == ["python.txt"]
    assert result["error"] is None

def test_empty_user_query():
    with pytest.raises(ValueError, match="User query cannot be empty"):
        pipeline.run_rag_pipeline("")


def test_no_documents_found(monkeypatch):

    # Mock retrieval with empty results
    monkeypatch.setattr(
        pipeline,
        "semantic_retrieval",
        lambda query: {
            "documents": [[]],
            "metadatas": [[]]
        }
    )

    result = pipeline.run_rag_pipeline("What is Python?")

    assert result["success"] is False
    assert result["answer"] == "No relevant documents were found."
    assert result["sources"] == []
    assert result["error"] == "No relevant documents found."

def test_provider_and_model_selection(monkeypatch):

    monkeypatch.setattr(
        pipeline,
        "semantic_retrieval",
        lambda query: {
            "documents": [["Python is a programming language."]],
            "metadatas": [[{"source": "python.txt"}]]
        }
    )

    monkeypatch.setattr(
        pipeline,
        "build_context",
        lambda result: "Python is a programming language."
    )

    monkeypatch.setattr(
        pipeline,
        "build_prompt",
        lambda query, context: [{"role": "user", "content": query}]
    )

    captured = {}

    def mock_llm(messages, provider, model):
        captured["provider"] = provider
        captured["model"] = model
        return "Python is a programming language."

    monkeypatch.setattr(pipeline, "llm_client", mock_llm)

    pipeline.run_rag_pipeline(
        "What is Python?",
        provider="ollama",
        model="phi3:latest"
    )

    assert captured["provider"] == "ollama"
    assert captured["model"] == "phi3:latest"