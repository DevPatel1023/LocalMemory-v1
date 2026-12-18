import pytest
from pathlib import Path
from app.ingestion.loader import read_file

@pytest.mark.parametrize("filename",[
    "./tests/test_files/sample.txt",
    "./tests/test_files/sample.md",
    "./tests/test_files/sample.pdf",
    "./tests/test_files/sample.docx",
    "./tests/test_files/sample.pptx",
    "./tests/test_files/sample.xlsx"
])
def test_read_file(filename):
    file_path = filename

    result = read_file(file_path)

    assert isinstance(result,dict)

    assert "success" in result

    assert result["success"] is True

    assert "content" in result

    assert isinstance(result["content"],str)

    assert len(result["content"]) > 0

