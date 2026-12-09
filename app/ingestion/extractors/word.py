from docx import Document

def word(path: str) -> dict:
    try:
        doc = Document(path)
        content = "\n".join(
            paragraph.text
            for paragraph in doc.paragraphs
        )
        return {
            "success": True,
            "file_name": path.name,
            "file_type": ".docx",
            "content": content,
            "error": None
        }
    except Exception as e:
        return {
            "success": False,
            "file_name": path.name,
            "file_type": ".docx",
            "content": None,
            "error": str(e)
        }       