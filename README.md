# Local Memory v1 


## Workflow


```mermaid
flowchart TD
    A["Document<br/>PDF, DOCX, TXT, etc."] 
    B["Text Extraction"]
    C["Chunking<br/>Chunk Size + Overlap"]
    D["Embeddings"]
    E["Vector Database"]
    F["User Question"]
    G["Retrieve Relevant Chunks"]
    H["LLM Generates Answer"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> G
    F --> G
    G --> H
```


# Limitation 
## Pdf can't scan images 

