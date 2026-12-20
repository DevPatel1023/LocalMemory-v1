# storing vector embeddings in a vector store : chormaDB database

'''
choramaDB is a vector database that allows for efficient storage and retrieval of high-dimensional vector embeddings. It is designed to handle large-scale datasets and provides fast similarity search capabilities, making it suitable for applications such as natural language processing, recommendation systems, and image retrieval.

ID	Document chunk	                     Embedding
1	Python is a programming language	[0.12, 0.34, ...]
2	Machine learning uses algorithms	[0.45, 0.23, ...]
3	SQL manages relational data	        [0.67, 0.11, ...]

search queries based on vector similarity 
'''

import chromadb
from pathlib import Path
import numpy as np
import uuid

def get_chormaDB_client():
    # Initialize the ChromaDB client
    return chromadb.PersistentClient(
        path = "./data/chorma_db"   
    )

# collection name
COLLECTION_NAME = "localmemory_collection_documents"

def store_embeddings_in_chromaDB(chunks: list[str], embeddings: np.ndarray, file_path: str | Path) -> dict:

    # Get file name
    file_path = Path(file_path)
    file_name = file_path.name 

    # validate inputs
    if not chunks or embeddings.size == 0:
        return {
            "success": False,
            "message": "Chunks or embeddings are empty. Cannot store in ChromaDB.",
            "file_name": file_name
        }

    if len(chunks) != len(embeddings):
        raise ValueError("Number of chunks and embeddings must match.")


    # get or create a collection in chormadb to store the embeddings
    collection = get_chormaDB_client().get_or_create_collection(name= COLLECTION_NAME)

    
    document_id = str(uuid.uuid4())  # Generate a unique ID for the document

     # unique id store as string in collection
    ids = [
        f"{document_id}_{i}" for i in range(len(chunks))
        ]

    # metadata of chunks
    metadatas = [
        {
            "source": file_name,
            "document_id": document_id,
            "chunk_index": i
        } for i in range(len(chunks))] 

    # Store the embeddings in the collection    
    collection.add(
        ids = ids, # store the unique id for each chunk
        documents = chunks, # store the document chunk
        embeddings = embeddings.tolist(), # store the corresponding embedding
        metadatas = metadatas
        )

    # checking size of collection is same as embeddings and chunks
    if len(collection.get(ids=ids)["documents"]) != len(chunks):
        return {
            "success": False,
            "message": "Failed to store all chunks in ChromaDB.",
            "file_name": file_name,
            "chunks_stored": len(collection.get(ids=ids)["documents"]),
            "error": "Mismatch in stored chunks and input chunks."
        }

    # return a result indicating successful storage of embeddings
    return {
        "success": True,
        "document_id": document_id,
        "file_name": file_name,
        "chunks_stored": len(chunks),
        "error": None,
    }
