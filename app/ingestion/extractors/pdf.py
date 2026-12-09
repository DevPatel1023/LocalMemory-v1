from pypdf import PdfReader

def pdf(path: str) -> dict:
    try:
        reader = PdfReader(path)
        content = "\n".join(
                    page.extract_text() or ""
                    for page in reader.pages
                )
        
        return {
            "success": True,
            "file_name": path.name,
            "file_type": ".pdf",
            "content": content,
            "error": None
        }
    except Exception as e:
        return {
            "success": False,
            "file_name": path.name,
            "file_type": ".pdf",
            "content": None,
            "error": str(e)
        }

