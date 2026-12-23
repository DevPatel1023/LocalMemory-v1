# Semantic retrival module

from app.embeddings.embedder import generate_embedder
import chromadb

COLLECTION_NAME = "localmemory_collection_documents"


def get_collection():
    # init chormadb client
    chromadb_client =  chromadb.PersistentClient(
        path = "./data/chorma_db"
    )

    collection = chromadb_client.get_collection(
        name = COLLECTION_NAME
    )

    return collection


def semantic_retrieval(user_query):
    # takes user query , returns the most relevant document based on semantic similarity

    # using sentence transformers to endcode the user query into embeddings 
    query_embeddings = generate_embedder(user_query)

    # access existing collection
    collection = get_collection()

    # searc for similar document chunks
    result = collection.query(
        query_embeddings= [query_embeddings.tolist()],
        n_results= 5,
        include= [ 'documents', 'metadatas', 'distances']
    )

    return result

