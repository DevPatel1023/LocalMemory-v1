# spilt documents into chunks of text with a specified chunk size and overlap

from .config import chunk_size as DEFAULT_CHUNK_SIZE, overlap as DEFAULT_OVERLAP

def chunk_text(text, chunk_size= None, overlap = None) -> list: 

    if chunk_size is None:
        chunk_size = DEFAULT_CHUNK_SIZE
    if overlap is None:
        overlap = DEFAULT_OVERLAP
    
    chunks = list()
    start = 0
    end = chunk_size
    step = chunk_size - overlap

    # break down the text into chunks of specified size 

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")

    # overlap is zero or negative, treat it as no overlap
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid Overlap Value.")
    

     # check if the string is empty
    if len(text) == 0:
        return chunks
    
    # Handle text smaller than or equal to chunk size
    if len(text) <= chunk_size:
        chunks.append(text)
        return chunks

    
    # text longer than chunk size
    while start < len(text):

        end = min(start + chunk_size , len(text))

        # append the chunk to the list of chunks
        chunks.append(text[start:end])

        # update start and end for the next chunk
        if end == len(text):
            break

        start += step


    return chunks