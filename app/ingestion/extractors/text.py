from pathlib import Path

def text(path: Path) -> dict:
    content = path.read_text(encoding="utf-8")
    return {
        "success": True,
        "file_name": path.name,
        "file_type": ".txt",
        "content": content,
        "error": None
    }