
from pathlib import Path

from pypdf import PdfReader
from docx import Document
from pptx import Presentation
from openpyxl import load_workbook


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

    try:

        # TXT and Markdown
        if file_type in [".txt", ".md"]:
            content = path.read_text(encoding="utf-8")

        # PDF
        elif file_type == ".pdf":
            reader = PdfReader(path)
            content = "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

        # Word
        elif file_type == ".docx":
            doc = Document(path)
            content = "\n".join(
                paragraph.text
                for paragraph in doc.paragraphs
            )

        # PowerPoint
        elif file_type == ".pptx":
            presentation = Presentation(path)
            slides_content = []

            for slide_number, slide in enumerate(
                presentation.slides, start=1
            ):
                slide_text = [
                    shape.text
                    for shape in slide.shapes
                    if shape.has_text_frame
                ]

                slides_content.append(
                    f"Slide {slide_number}\n" +
                    "\n".join(slide_text)
                )

            content = "\n\n".join(slides_content)

        # Excel
        elif file_type == ".xlsx":
            workbook = load_workbook(
                path,
                data_only=True,
                read_only=True
            )

            sheets_content = []

            try:
                for sheet in workbook.worksheets:
                    rows = []

                    for row in sheet.iter_rows(values_only=True):
                        rows.append(str(row))

                    sheets_content.append(
                        f"Sheet: {sheet.title}\n" +
                        "\n".join(rows)
                    )
            finally:
                workbook.close()

            content = "\n\n".join(sheets_content)

        else:
            return {
                "success": False,
                "file_name": path.name,
                "file_type": file_type,
                "content": None,
                "error": "Unsupported file format"
            }

        # Return structured dictionary
        return {
            "success": True,
            "file_name": path.name,
            "file_type": file_type,
            "content": content,
            "error": None
        }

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
