# read files of various formats and return their content as text

from pathlib import Path

from .extractors import (
    text,
    pdf,
    word,
    excel,
    ppt
)



def read_file(file_path):

    # Convert input into Path object
    path = Path(file_path)

    # Check whether file exists
    if not path.exists():
        return {
            "success": False,
            "file_name": path.name,
            "file_type": path.suffix.lower(),
            "content": None,
            "error": "File does not exist"
        }

    # Check whether it is a file
    if not path.is_file():
        return {
            "success": False,
            "file_name": path.name,
            "file_type": path.suffix.lower(),
            "content": None,
            "error": "Provided path is not a file"
        }

    file_type = path.suffix.lower()    

    readers = {
        ".txt": text,
        ".md": text,
        ".pdf": pdf,
        ".docx": word,
        ".pptx": ppt,
        ".xlsx": excel
    }

    reader = readers.get(file_type)

    if reader is None:
        return {
            "success": False,
            "file_name": path.name,
            "file_type": file_type,
            "content": None,
            "error": "Unsupported file format"
        }

    try:
        return reader(path)

    except UnicodeDecodeError:
        error = "Unable to decode text. Expected UTF-8 encoding."

    except Exception as e:
        error = f"Unable to read file: {str(e)}"

    return {
        "success": False,
        "file_name": path.name,
        "file_type": file_type,
        "content": None,
        "error": error
    }