# Embedding : it is a numerical representation of a word or phrase in a continuous vector space. It captures semantic meaning and relationships between words, allowing for more effective natural language processing tasks.

from sentence_transformers import SentenceTransformer
import numpy as np

# Load the pre-trained model for generating embeddings
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

def generate_embedder(chunks) -> np.ndarray:

    # Generate embeddings for the chunks of text
    embeddings = embedding_model.encode(
        chunks,
        show_progress_bar=True,
        convert_to_numpy=True,
        )

    # output the embeddings as a list of lists vector representation of the input text chunks

    return embeddings
    
    
