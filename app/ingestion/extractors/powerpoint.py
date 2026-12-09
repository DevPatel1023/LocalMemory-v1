from pptx import Presentation

def ppt(path: str) -> dict:
    try:
        prs = Presentation(path)
        content = "\n".join(
            shape.text
            for slide in prs.slides
            for shape in slide.shapes
            if hasattr(shape, "text")
        )
        return {
            "success": True,
            "file_name": path.name,
            "file_type": ".pptx",
            "content": content,
            "error": None
        }
    except Exception as e:
        return {
            "success": False,
            "file_name": path.name,
            "file_type": ".pptx",
            "content": None,
            "error": str(e)
        }