# import pytest
from pathlib import Path
from app.ingestion.loader import read_file

# @pytest.mark.parametrize("filename",[
#     "sample.txt",
#     "sample.md",
#     "sample.pdf",
#     "sample.docx",
#     "sample.pptx",
#     "sample.xlsx"
# ])
# def test_read_file(filename):

def test_read_file():
    file_path = Path("tests/test_files/docdev.docx")

    result = read_file(file_path)

    assert isinstance(result,dict)

    assert "success" in result

    assert result["success"] is True

    assert "content" in result

    assert isinstance(result["content"],str)

    assert len(result["content"]) > 0

